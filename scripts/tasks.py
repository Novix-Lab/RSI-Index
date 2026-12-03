"""Verify, look up or extract RSI-Index Harbor tasks. Requires Python 3.11+."""
import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
import tarfile
import tempfile
import tomllib
from collections import Counter
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]


def file_hash(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def relative(name):
    path = PurePosixPath(name)
    if path.is_absolute() or "\\" in name or ":" in name or any(
        part in ("", ".", "..") for part in name.split("/")
    ):
        raise ValueError(f"Invalid package path: {name}")
    return path


def load():
    with (ROOT / "manifests/package-lookup.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    entries = json.loads((ROOT / "manifests/packages.json").read_text(encoding="utf-8"))
    packages = {p["package_id"]: p for p in entries}
    if len(entries) != len(packages):
        raise ValueError("Duplicate package identifier")
    return rows, packages


def find(rows, task, model):
    for row in rows:
        if row["task"] == task.upper() and row["model"].casefold() == model.casefold():
            return row
    raise ValueError(f"No run for {task} and {model}")


def inspect(package, target=None, archive_path=None):
    path = archive_path if archive_path is not None else ROOT / relative(package["path"])
    if path.stat().st_size != package["bytes"] or file_hash(path) != package["sha256"]:
        raise ValueError(f"Archive digest mismatch: {path}")
    files, assets, total = set(), [], 0
    with tarfile.open(path, "r:gz") as archive:
        for member in archive:
            full = relative(member.name)
            if len(full.parts) < 2 or full.parts[0] != "task" or not member.isfile():
                raise ValueError(f"Unexpected member: {member.name}")
            name = str(PurePosixPath(*full.parts[1:]))
            total += member.size
            if name in files or member.size > 128 * 1024**2 or total > 512 * 1024**2:
                raise ValueError(f"Duplicate or oversized file: {name}")
            files.add(name)
            content = archive.extractfile(member).read()
            if name == "task.toml":
                tomllib.loads(content.decode("utf-8-sig"))
            if name == "assets.lock.json":
                assets = json.loads(content)["files"]
            if target:
                dst = target / name
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(content)
                dst.chmod(member.mode & 0o777)
    if len(files) != package["included_files"] or not {
        "instruction.md", "task.toml", "environment/Dockerfile", "tests/test.sh"
    } <= files:
        raise ValueError("Incomplete Harbor layout")
    locked = set()
    for a in assets:
        n = str(relative(a["path"]))
        if n in files or n in locked or not re.fullmatch("[a-f0-9]{64}", a["sha256"]):
            raise ValueError(f"Invalid asset manifest: {n}")
        locked.add(n)
    if len(locked) != package["external_assets"]:
        raise ValueError("Asset count mismatch")
    return assets


def restore(asset, target, source, fetch):
    rel = relative(asset["path"])
    dest = target / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    if source:
        for path in (source / rel, source / asset["sha256"]):
            if path.is_file() and path.stat().st_size == asset["bytes"] and file_hash(path) == asset["sha256"]:
                shutil.copyfile(path, dest)
                dest.chmod(asset["mode"])
                return True
    if not fetch or "url" not in asset:
        return False
    url = urlsplit(asset["url"])
    if url.scheme != "https" or url.hostname not in ("raw.githubusercontent.com", "huggingface.co") or url.username:
        raise ValueError("Unexpected asset source")
    with urlopen(asset["url"], timeout=60) as stream, dest.open("wb") as out:
        remaining = asset["bytes"]
        while remaining:
            block = stream.read(min(1024**2, remaining))
            if not block:
                break
            out.write(block)
            remaining -= len(block)
        if remaining or stream.read(1):
            raise ValueError(f"Asset size mismatch: {rel}")
    if file_hash(dest) != asset["sha256"]:
        raise ValueError(f"Asset checksum mismatch: {rel}")
    dest.chmod(asset["mode"])
    return True


def unpack(row, package, out, source=None, fetch=False, require=False):
    name = relative(row["extract_as"])
    if len(name.parts) != 1:
        raise ValueError("Invalid task root")
    out.mkdir(exist_ok=True, parents=True)
    final = out / name
    if final.exists() or final.is_symlink():
        raise FileExistsError(f"Output already exists: {final}")
    staging = Path(tempfile.mkdtemp(prefix=".rsi-", dir=out))
    try:
        assets = inspect(package, staging)
        missing = [a["path"] for a in assets if not restore(a, staging, source, fetch)]
        if missing and require:
            raise ValueError(f"{len(missing)} unresolved assets. First: {missing[0]}")
        staging.rename(final)
        if missing:
            print(f"{len(missing)} external assets pending. See assets.lock.json.", file=sys.stderr)
    finally:
        if staging.exists():
            shutil.rmtree(staging)
    return final


def additions():
    return json.loads((ROOT / "manifests/contributed-packages.json").read_text(encoding="utf-8"))


def verify(rows, packages):
    cells = {(r["task"], r["model"]) for r in rows}
    counts = Counter(r["benchmark"] for r in rows)
    if len(rows) != len(cells) or counts != {"OPT":70,"TB2":70,"TBS":56,"PB":35,"KBV":70,"FIB":35}:
        raise ValueError("Release matrix mismatch")
    if set(r["package_id"] for r in rows) != set(packages):
        raise ValueError("Unbound package or missing package index")
    taxonomy = json.loads((ROOT / "manifests/taxonomy.json").read_text(encoding="utf-8"))
    suites = [b for c in taxonomy for b in c["benchmarks"]]
    categories = {b["code"]: c["directory"] for c in taxonomy for b in c["benchmarks"] if b["packages_in_this_release"]}
    if (len(taxonomy), len(suites), sum(b["tasks"] for b in suites)) != (5, 13, 104):
        raise ValueError("Benchmark taxonomy mismatch")
    expected = {b["code"]: b["tasks"] for b in suites if b["packages_in_this_release"]}
    suite_names = {b["code"]: b["name"] for b in suites if b["packages_in_this_release"]}
    if counts != {bench: 7 * n for bench, n in expected.items()}:
        raise ValueError("Release coverage differs from taxonomy")
    models = {r["model"] for r in rows}
    if len(models) != 7 or any({m for t, m in cells if t == task} != models for task, _ in cells):
        raise ValueError("Incomplete model coverage")
    extra = additions()
    base_paths = {p["path"] for p in packages.values()}
    extra_paths = {p["path"] for p in extra}
    if len(extra_paths) != len(extra) or base_paths & extra_paths:
        raise ValueError("Duplicate archive registration")
    if {p.relative_to(ROOT).as_posix() for p in (ROOT / "tasks").rglob("*.tgz")} != base_paths | extra_paths:
        raise ValueError("Archive directory differs from the package catalog")
    owners = {b["name"].casefold(): c["directory"] for c in taxonomy for b in c["benchmarks"]}
    for p in extra:
        parts = relative(p["path"]).parts
        c, b, t = p["category"], p["benchmark"], p["task_name"]
        if (c not in {x["directory"] for x in taxonomy} or owners.setdefault(b.casefold(), c) != c
                or parts != ("tasks", c, b, t, p["sha256"][:16] + ".tgz")
                or len(relative(p["extract_as"]).parts) != 1):
            raise ValueError("Invalid contributed package registration")
        for depth in (2, 3, 4):
            if not ROOT.joinpath(*parts[:depth], "README.md").is_file():
                raise ValueError("Missing contributed package directory index")
        inspect(p)
    task_dirs = {}
    for p in packages.values():
        name = p["task_name"]
        if len(relative(name).parts) != 1 or re.fullmatch(r"[A-Za-z0-9]+-[0-9]+", name):
            raise ValueError("Expected a task name for the directory")
        folder = Path("tasks", categories[p["benchmark"]], suite_names[p["benchmark"]], name)
        if p["path"] != (folder / (p["sha256"][:16] + ".tgz")).as_posix():
            raise ValueError("Archive path does not match task name")
        if task_dirs.setdefault(p["task"], folder) != folder:
            raise ValueError("Task has multiple directory names")
    directories = set(task_dirs.values())
    if len(directories) != 48:
        raise ValueError("Expected 48 named task directories")
    for folder in directories | {d.parent for d in directories} | {d.parent.parent for d in directories}:
        if not (ROOT / folder / "README.md").is_file():
            raise ValueError(f"Missing directory index at {folder}")
    for row in rows:
        p = packages[row["package_id"]]
        expected_id = "/".join((categories[row["benchmark"]], row["benchmark"], row["task"], p["sha256"][:16]))
        if p["package_id"] != expected_id or row["category"] != categories[row["benchmark"]]:
            raise ValueError("Archive taxonomy or digest prefix mismatch")
        if (p["benchmark"], p["task"]) != (row["benchmark"], row["task"]):
            raise ValueError(f"Task binding mismatch: {row['task']}")
    for p in packages.values():
        inspect(p)
    print(f"Verified {len(rows)} model-task mappings and {len(packages)} public package revisions.")
    if extra:
        print(f"Verified {len(extra)} additional package revisions outside the original study.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("verify")
    sub.add_parser("list-extra")
    extra_cmd = sub.add_parser("unpack-extra")
    extra_cmd.add_argument("path", help="Archive path printed by list-extra")
    extra_cmd.add_argument("--out", type=Path, required=True)
    extra_cmd.add_argument("--asset-dir", type=Path)
    extra_cmd.add_argument("--fetch", action="store_true")
    extra_cmd.add_argument("--require-assets", action="store_true")
    ls = sub.add_parser("list")
    ls.add_argument("--bench", type=str.upper)
    for action in ("show", "unpack"):
        cmd = sub.add_parser(action)
        cmd.add_argument("task")
        cmd.add_argument("--model", required=True)
        if action == "unpack":
            cmd.add_argument("--out", type=Path, required=True)
            cmd.add_argument("--asset-dir", type=Path)
            cmd.add_argument("--fetch", action="store_true")
            cmd.add_argument("--require-assets", action="store_true")
    args = parser.parse_args()
    rows, packages = load()
    if args.command == "verify":
        verify(rows, packages)
    elif args.command == "list-extra":
        for p in additions():
            print(p["path"])
    elif args.command == "unpack-extra":
        p = next((x for x in additions() if x["path"] == args.path), None)
        if p is None:
            parser.error("Unknown additional package. Use list-extra to see registered paths.")
        print(unpack(p, p, args.out, args.asset_dir, args.fetch, args.require_assets))
    elif args.command == "list":
        for row in rows:
            if not args.bench or args.bench == row["benchmark"]:
                print(row["task"],row["model"],row["package_id"],sep="\t")
    else:
        row = find(rows, args.task, args.model)
        package = packages[row["package_id"]]
        if args.command == "show":
            print(json.dumps({"lookup":row,"package":package},indent=2,ensure_ascii=False))
        else:
            print(unpack(row,package,args.out,args.asset_dir,args.fetch,args.require_assets))


if __name__ == "__main__":
    main()
