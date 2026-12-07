"""Register a redistributable Harbor task."""
import argparse
import gzip
import json
from pathlib import Path, PureWindowsPath
import re
import shutil
import tarfile
import tempfile
from urllib.parse import quote

from tasks import ROOT, file_hash, inspect, load, relative


def component(name):
    if (len(relative(name).parts) != 1 or re.search(r'[<>|?*"\x00-\x1f]', name)
            or PureWindowsPath(name).is_reserved() or name.endswith((" ", "."))):
        raise ValueError(f"Invalid directory name: {name!r}")
    return name


def source_archive(source, destination):
    if not source.is_dir():
        raise ValueError("Source must be a clean Harbor directory")
    files = []
    for p in sorted(source.rglob("*")):
        n = p.relative_to(source).as_posix()
        if p.is_symlink() or (hasattr(p, "is_junction") and p.is_junction()):
            raise ValueError(f"Remove links from the source: {n}")
        if p.name in {".git", ".env", "__pycache__", "runtime-credentials"} or p.name.startswith(".env."):
            raise ValueError(f"Remove private or generated material: {n}")
        if p.is_file():
            files.append((p, relative(n)))
        elif not p.is_dir():
            raise ValueError(f"Not a regular file: {n}")
    with destination.open("wb") as f, gzip.GzipFile(filename="", fileobj=f, mode="wb", mtime=0) as gz:
        with tarfile.open(fileobj=gz, mode="w|") as archive:
            for p, n in files:
                info = tarfile.TarInfo("task/" + str(n))
                info.size = p.stat().st_size
                info.mode = 0o755 if p.suffix == ".sh" or (p.stat().st_mode & 0o111) else 0o644
                with p.open("rb") as stream:
                    archive.addfile(info, stream)


def append_index(path, title, label, link, section="Tasks"):
    text = path.read_text(encoding="utf-8") if path.exists() else f"# {title}\n"
    if f"]({link})" not in text:
        if f"\n## {section}\n" not in text:
            text = text.rstrip() + f"\n\n## {section}\n"
        label = label.replace("[", r"\[").replace("]", r"\]")
        text = text.rstrip() + f"\n\n- [{label}]({link})\n"
        path.write_text(text, encoding="utf-8", newline="\n")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--category", help="Category directory. Inferred for known benchmarks.")
    cli.add_argument("--bench", required=True, help="Full benchmark name")
    cli.add_argument("--task", required=True, help="Task name in the directory browser")
    inp = cli.add_mutually_exclusive_group(required=True)
    inp.add_argument("--source", type=Path, help="Directory containing task.toml")
    inp.add_argument("--archive", type=Path, help="Existing release-format .tgz with regular files under task/")
    cli.add_argument("--replace", action="store_true", help="Replace an intact registered package in place")
    cli.add_argument("--extract-as", help="Extraction directory (defaults to task, or the registered directory when replacing)")
    args = cli.parse_args()
    bench, title = map(component, (args.bench, args.task))
    slug = component(args.extract_as) if args.extract_as is not None else None
    tax = json.loads((ROOT / "manifests/taxonomy.json").read_text(encoding="utf-8"))
    categories = {c["directory"]: c["category"] for c in tax}
    catalog = list(load().values())
    names = [(c["directory"], b["name"]) for c in tax for b in c["benchmarks"]]
    names += [(p["category"], p["benchmark"]) for p in catalog]
    matches = {(c, b) for c, b in names if b.casefold() == bench.casefold()}
    if len(matches) > 1:
        cli.error("Ambiguous benchmark in catalog: " + bench)
    if matches:
        cat, bench = matches.pop()
        if args.category is not None and args.category != cat:
            cli.error(f"{bench} belongs to {cat}")
    else:
        cat = args.category
        if cat not in categories:
            cli.error("For a new benchmark, specify --category from: " + ", ".join(categories))
    folder = ROOT / "tasks" / cat / bench / title
    prior = next((p for p in catalog if Path(p["path"]).parent.as_posix().casefold()
                  == folder.relative_to(ROOT).as_posix().casefold()), None)
    if prior and Path(prior["path"]).parent != folder.relative_to(ROOT):
        cli.error("Use the registered task title and capitalization")
    if not prior and any(p["category"] == cat and p["benchmark"] == bench and
                         title.casefold() in {n.casefold() for n in p.get("aliases", ())} for p in catalog):
        cli.error("This task title is already an alias for a registered task")
    with tempfile.TemporaryDirectory() as tmp:
        if args.source is not None:
            archive = Path(tmp) / "package.tgz"
            source_archive(args.source, archive)
        else:
            archive = args.archive
        digest = file_hash(archive)
        dst = ROOT / prior["path"] if prior else folder / "task.tgz"
        rel = dst.relative_to(ROOT).as_posix()
        with tarfile.open(archive, "r:gz") as tar:
            members = tar.getmembers()
            if any(not m.isfile() for m in members):
                cli.error("Archive must have only regular file entries. Use --source with the reviewed unpacked directory instead.")
            locks = []
            if "task/assets.lock.json" in tar.getnames():
                locks = json.load(tar.extractfile("task/assets.lock.json"))["files"]
        p = dict(prior or {})
        p.update(category=cat, benchmark=bench, task_name=prior["task_name"] if prior else title,
                 extract_as=prior["extract_as"] if prior and args.extract_as is None else (slug or "task"), path=rel,
                 sha256=digest, bytes=archive.stat().st_size, included_files=len(members), external_assets=len(locks))
        identity = prior["package_id"].rsplit("/", 1)[0] if prior else "/".join((cat, bench, title))
        p["package_id"] = identity + "/" + digest[:16]
        if "fetchable_assets" in p:
            p["fetchable_assets"] = sum("url" in asset for asset in locks)
        inspect(p, archive_path=archive)
        for entry in catalog:
            if entry["path"] == rel and entry == p and dst.is_file() and file_hash(dst) == digest:
                print("Already registered:", rel)
                return
        if prior or dst.exists():
            if not (args.replace and prior and prior["path"] == rel and dst.is_file() and file_hash(dst) == prior["sha256"]):
                cli.error("Use --replace to update an intact registered package")
        folder.mkdir(parents=True, exist_ok=True)
        if prior:
            with tempfile.TemporaryDirectory(dir=folder) as stage:
                tmpfile = Path(stage) / "task.tgz"
                shutil.copyfile(archive, tmpfile)
                tmpfile.replace(dst)
            catalog.remove(prior)
        else:
            with archive.open("rb") as src, dst.open("xb") as target:
                shutil.copyfileobj(src, target)
        append_index(folder.parent.parent / "README.md", categories[cat], bench, quote(bench, safe="") + "/")
        append_index(folder.parent / "README.md", bench, title, quote(title, safe="") + "/")
        append_index(folder / "README.md", title, "Download the Harbor task", quote(dst.name, safe=""), section="Package")
        if prior:
            index = folder / "README.md"
            text = index.read_text(encoding="utf-8")
            text = text.replace(f"SHA-256: `{prior['sha256']}`", f"SHA-256: `{digest}`")
            index.write_text(text, encoding="utf-8", newline="\n")
        catalog.append(p)
        dest = ROOT / "manifests/packages.json"
        updated = json.dumps(sorted(catalog, key=lambda x: x["path"]), indent=2, ensure_ascii=False) + "\n"
        temp = dest.with_suffix(".json.tmp")
        temp.write_text(updated, encoding="utf-8", newline="\n")
        temp.replace(dest)
        print(rel)


if __name__ == "__main__":
    main()
