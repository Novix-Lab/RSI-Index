# Contribute a Harbor task package

[完整中文步骤](add-benchmark.zh-CN.md)

Contributions can ship before model evaluation. Keep run logs, score tables and grading receipts outside the repository.

1. Select a benchmark from [the taxonomy](../manifests/taxonomy.json) and use its public task title. All 13 benchmarks have directories. The helper infers the category from `--bench`. Supply `--category` when registering a previously unknown benchmark.
2. Prepare a clean directory containing `instruction.md`, `task.toml`, `environment/Dockerfile` and `tests/test.sh`. If you have a reference solution, you can include it in an optional `solution/` directory. On Linux, Harbor’s Oracle agent runs it via `solution/solve.sh`. Include every required helper, upstream attribution and any applicable redistribution license. For external data, see [asset restoration](running.md). Review all files for secrets and private material before packing.
3. Register and submit the package. From the repository root, substitute your benchmark, task title and source directory in the example below. For a batch, run the Python command once per task before `git add`.

~~~shell
git switch -c add-rsi-exam
python scripts/add_package.py --bench "RSI-Exam" --task "DiscoveryWorld" --source "../incoming/DiscoveryWorld"
git add -- tasks/ manifests/contributed-packages.json
git commit -m "Add DiscoveryWorld to RSI-Exam"
git push -u origin HEAD
~~~

After pushing, open one pull request against `main`. The helper creates the package, updates the directory links and records its SHA-256 in `manifests/contributed-packages.json`. CI checks the package layout and checksum automatically.

For an existing release-format `.tgz`, replace `--source` with `--archive "../incoming/task.tgz"`. Use `--replace` to update a registered contribution. Include any new third-party attribution and license files in the same commit.
