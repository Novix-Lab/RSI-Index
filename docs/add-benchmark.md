# Contribute a Harbor task package

[完整中文步骤](add-benchmark.zh-CN.md)

Contributions can ship before model evaluation. Keep run logs, score tables and grading receipts outside the repository.

1. Select a benchmark from [the taxonomy](../manifests/taxonomy.json) and use its public task title. All 13 benchmarks have directories. The helper infers the category from `--bench`. Supply `--category` when registering a previously unknown benchmark.
2. Prepare a clean directory containing `instruction.md`, `task.toml`, `environment/Dockerfile` and `tests/test.sh`. Include every required helper, upstream attribution and any applicable redistribution license. For external data, see [asset restoration](running.md). Review all files for secrets and private material before packing.
3. Register one task per command. For example, from the repository root:

~~~shell
git switch -c add-rsi-exam
python scripts/add_package.py --bench "RSI-Exam" --task "DiscoveryWorld" --source "../incoming/DiscoveryWorld"
python scripts/tasks.py verify
python scripts/tasks.py list-extra
~~~

An existing release-format archive can be supplied with `--archive` instead of `--source`. It must contain regular file entries under `task/`. Use `--extract-as` if the adapter expects a specific directory name. A source directory is packaged with all its regular files.

The helper writes `tasks/<category>/<benchmark>/<task>/task.tgz`, updates the three directory indexes and registers its digest in `manifests/contributed-packages.json`. Add upstream details to the benchmark README and to [third-party notices](../THIRD_PARTY.md) when applicable. Each task has one download for all research models. To update a contributed task, run the same command with `--replace`. Git retains earlier revisions. The study package catalog stays unchanged.

4. Test extraction with the complete path printed by `list-extra`. Provide an authorized `--asset-dir` if needed. Run the task's own verifier on a known candidate in its declared environment before reporting a successful run.

~~~shell
python scripts/tasks.py unpack-extra "<archive path from list-extra>" --out work/check --require-assets
git add -- "tasks/general-long-horizon-tasks" manifests/contributed-packages.json
git diff --cached --stat
git commit -m "Add DiscoveryWorld to RSI-Exam"
git push -u origin add-rsi-exam
~~~

Include any updated license files in the commit. Open a pull request against `main`. File validation alone does not establish scorer completion.
