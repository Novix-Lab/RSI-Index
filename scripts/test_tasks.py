"""Regression checks for the unified catalog and package registration."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import add_package
import tasks


class PackageCatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "manifests").mkdir()
        taxonomy = [{"directory": "ai-for-engineering", "category": "AI for Engineering",
                     "benchmarks": [{"name": "OPT-Bench", "code": "OPT"},
                                    {"name": "Frontier-Eng", "code": None}]}]
        (self.root / "manifests/taxonomy.json").write_text(json.dumps(taxonomy))
        self.source = self.root / "incoming"
        for name, text in {"instruction.md": "Solve the task.", "task.toml": 'version = "1.0"\n',
                           "environment/Dockerfile": "FROM scratch\n", "tests/test.sh": "#!/bin/sh\nexit 0\n"}.items():
            target = self.source / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text)
        self.records = [self.seed("OPT-Bench", "Solver", "Solver.tgz", "OPT-01"),
                        self.seed("Frontier-Eng", "Design", "task.tgz")]
        self.write_catalog(self.records)
        self.enterContext(patch.object(tasks, "ROOT", self.root))
        self.enterContext(patch.object(add_package, "ROOT", self.root))

    def seed(self, benchmark, title, filename, study_id=None):
        folder = self.root / "tasks/ai-for-engineering" / benchmark / title
        folder.mkdir(parents=True)
        archive = folder / filename
        add_package.source_archive(self.source, archive)
        digest = tasks.file_hash(archive)
        record = dict(category="ai-for-engineering", benchmark=benchmark, task_name=title,
                      path=archive.relative_to(self.root).as_posix(), extract_as=title.lower(),
                      sha256=digest, bytes=archive.stat().st_size, included_files=4, external_assets=0)
        record["package_id"] = f"ai-for-engineering/{benchmark}/{title}/{digest[:16]}"
        if study_id:
            record.update(task=study_id, aliases=["Legacy Solver"], source="https://example.org/source")
        return record

    def write_catalog(self, rows):
        (self.root / "manifests/packages.json").write_text(json.dumps(rows))

    def register(self, title, *extra):
        argv = ["add_package.py", "--bench", "OPT-Bench", "--task", title,
                "--source", str(self.source), *extra]
        with patch.object(sys, "argv", argv), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            add_package.main()

    def test_all_packages_support_the_same_lookup_and_extraction(self):
        catalog = tasks.load()
        for record in self.records:
            keys = [record["task_name"].upper(), record["path"], record["package_id"], record["extract_as"]]
            if "task" in record:
                keys += [record["task"], *record["aliases"]]
            for key in keys:
                self.assertEqual(tasks.find(catalog, key), record)
            output = tasks.unpack(record, self.root / "work", require=True)
            self.assertTrue((output / "instruction.md").is_file())
            with self.assertRaises(FileExistsError):
                tasks.unpack(record, self.root / "work", require=True)

    def test_benchmark_names_and_codes_filter_one_catalog(self):
        for name in ["OPT", "opt-bench", "Frontier-Eng"]:
            with patch.object(sys, "argv", ["tasks.py", "list", "--bench", name]), contextlib.redirect_stdout(io.StringIO()) as out:
                tasks.main()
            self.assertEqual(len(out.getvalue().splitlines()), 1)
        with patch.object(sys, "argv", ["tasks.py", "list"]), contextlib.redirect_stdout(io.StringIO()) as out:
            tasks.main()
        self.assertEqual(len(out.getvalue().splitlines()), 2)

    def test_ambiguous_names_require_a_unique_selector(self):
        duplicate = dict(self.records[0], package_id="other", task_name="Design")
        catalog = dict(tasks.load(), other=duplicate)
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            tasks.find(catalog, "Design")
        self.assertEqual(tasks.find(catalog, self.records[1]["path"]), self.records[1])

    def test_registration_adds_to_the_same_catalog(self):
        self.register("New Solver", "--extract-as", "new-solver")
        catalog = tasks.load()
        self.assertEqual(len(catalog), 3)
        added = tasks.find(catalog, "New Solver")
        self.assertEqual(added["extract_as"], "new-solver")
        self.assertTrue((self.root / added["path"]).is_file())
        self.register("New Solver")  # An identical registration is a no-op.
        self.assertEqual(len(tasks.load()), 3)
        self.assertEqual(len(list((self.root / "manifests").glob("*packages.json"))), 1)

    def test_replacement_preserves_paths_ids_and_provenance(self):
        original = self.records[0]
        (self.source / "instruction.md").write_text("Revised instructions.")
        self.register("Solver", "--replace")
        catalog = tasks.load()
        self.assertEqual(len(catalog), 2)
        updated = tasks.find(catalog, "OPT-01")
        for key in ["path", "extract_as", "task", "aliases", "source"]:
            self.assertEqual(updated[key], original[key])
        self.assertNotEqual(updated["sha256"], original["sha256"])
        self.assertEqual(updated["package_id"].rsplit("/", 1)[0], original["package_id"].rsplit("/", 1)[0])
        tasks.inspect(updated)
        self.assertFalse((self.root / original["path"]).with_name("task.tgz").exists())

    def test_replacement_requires_flag_and_intact_archive(self):
        original = self.records[0]
        archive = self.root / original["path"]
        before = archive.read_bytes()
        (self.source / "instruction.md").write_text("Revised instructions.")
        with self.assertRaises(SystemExit):
            self.register("Solver")
        self.assertEqual(archive.read_bytes(), before)
        archive.write_bytes(b"corrupt archive")
        with self.assertRaises(SystemExit):
            self.register("Solver", "--replace")
        self.assertEqual(tasks.find(tasks.load(), "OPT-01"), original)

    def test_replacement_keeps_encoded_download_links_and_checksum_current(self):
        record = self.seed("OPT-Bench", "Spaced Solver", "Spaced Solver.tgz", "OPT-02")
        self.write_catalog([*self.records, record])
        index = (self.root / record["path"]).parent / "README.md"
        index.write_text(f"# Spaced Solver\n\n[Download](Spaced%20Solver.tgz)\n\nSHA-256: `{record['sha256']}`\n")
        (self.source / "instruction.md").write_text("Revised instructions.")
        self.register("Spaced Solver", "--replace")
        updated = tasks.find(tasks.load(), "OPT-02")
        self.assertEqual(index.read_text().count("](Spaced%20Solver.tgz)"), 1)
        self.assertIn(f"SHA-256: `{updated['sha256']}`", index.read_text())
        self.assertNotIn(record["sha256"], index.read_text())

    def test_duplicate_identifiers_and_tampered_archives_are_rejected(self):
        self.write_catalog([self.records[0], self.records[0]])
        with self.assertRaisesRegex(ValueError, "Duplicate package identifier"):
            tasks.load()
        record = self.records[1]
        (self.root / record["path"]).write_bytes(b"corrupt archive")
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            tasks.unpack(record, self.root / "work")
        self.assertFalse((self.root / "work" / record["extract_as"]).exists())
        self.assertEqual(list((self.root / "work").iterdir()), [])


if __name__ == "__main__":
    unittest.main()
