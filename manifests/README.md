# Package catalog

`packages.json` registers every task in the suite. `taxonomy.json` groups the benchmarks into the five capability domains and records the study's task counts and resource allocations.

| Field | Meaning |
|---|---|
| `package_id` | Revision identifier ending in the archive's SHA-256 prefix |
| `category`, `benchmark`, `task_name` | Capability directory, benchmark name, and public task title |
| `path`, `extract_as` | Archive path relative to the repository and required extraction directory |
| `sha256`, `bytes`, `included_files` | Archive integrity and size metadata |
| `external_assets` | Number of files declared in the archive's asset lock |
| `task`, `aliases` | Optional study ID and alternate task names |
| `source`, `changes`, `runtime_images`, `runtime_secret` | Additional source and runtime metadata where recorded |
| `fetchable_assets` | Number of asset-lock files with download URLs, where recorded |

All packages use `scripts/tasks.py list`, `show`, and `unpack`. Select tasks by public title, registered archive path, package ID, extraction name, or an available study ID or alias. Preserve extraction names because task instructions may depend on them. Benchmark filters accept the full name or an available short code from the taxonomy.

Run `python scripts/tasks.py verify` to check the complete catalog. Register or replace packages with `scripts/add_package.py` so their checksums and directory indexes stay synchronized. Archive checks do not establish that external services, downloaded build inputs, or runtime credentials are available.
