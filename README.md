<p align="right"><sub><b>English</b> · <a href="README.zh-CN.md">简体中文</a></sub></p>

<p align="center"><img src="assets/identity/iris.svg" width="590" alt="RSI-Index five-colour project mark"></p>

<h1 align="center">RSI-Index</h1>

<p align="center"><strong>Large-Scale Evaluation Infrastructure for Recursive Self-Improvement</strong></p>

<p align="center"><strong>6</strong> benchmarks &nbsp;·&nbsp; <strong>48</strong> tasks &nbsp;·&nbsp; <strong>7</strong> models &nbsp;·&nbsp; <strong>336</strong> model–task pairs</p>

<p align="center"><a href="tasks/">Browse tasks</a> &nbsp; / &nbsp; <a href="#quick-start">Run an example</a> &nbsp; / &nbsp; <a href="assets/overview.png">Study overview</a></p>

[Package catalog](manifests/packages.json)

<p align="center"><code>Implement</code> &rarr; <code>Self-check</code> &rarr; <code>Revise</code> &rarr; <code>Verify</code></p>

## Benchmark coverage

The full design covers **13 benchmarks and 104 questions**. The six linked suites below have task packages in this release. The other seven are included in the taxonomy for context.

| Capability category | Packaged benchmarks | Other benchmarks in the design |
|---|---|---|
| <img src="assets/identity/horizon.svg" width="48" height="48" align="absmiddle" alt=""> [General Long-Horizon Tasks](tasks/general-long-horizon-tasks/) | [Terminal-Bench 2.1](docs/benchmarks/tb2.md) | RSI-Exam |
| <img src="assets/identity/engineering.svg" width="48" height="48" align="absmiddle" alt=""> [AI for Engineering](tasks/ai-for-engineering/) | [OPT-Bench](docs/benchmarks/opt.md) | Frontier-Eng |
| <img src="assets/identity/science.svg" width="48" height="48" align="absmiddle" alt=""> [AI for Science](tasks/ai-for-science/) | [Terminal-Bench-Science](docs/benchmarks/tbs.md) | ASI-Bench, NatureBench |
| <img src="assets/identity/research.svg" width="48" height="48" align="absmiddle" alt=""> [AI for AI Research](tasks/ai-for-ai-research/) | [PaperBench](docs/benchmarks/pb.md) | PostTrainBench, MLS-Bench |
| <img src="assets/identity/infrastructure.svg" width="48" height="48" align="absmiddle" alt=""> [AI for AI Infrastructure](tasks/ai-for-ai-infrastructure/) | [KernelBench-Verified](docs/benchmarks/kbv.md), [FlashInfer-Bench](docs/benchmarks/fib.md) | KernelGenBench |

The [full task inventory](docs/taxonomy.md) gives the selected question count, hardware and research time for all 13 benchmarks.

## Quick start

From the repository root, use Python 3.11 or later. The following commands need only the standard library.

~~~bash
python scripts/tasks.py show OPT-01 --model "Opus 5.5"
python scripts/tasks.py unpack OPT-01 --model "Opus 5.5" --out work --require-assets
python scripts/smoke.py --full
~~~

The demonstration checks that the original OPT-01 scorer completes all five instances using a one-vertex candidate.

## Repository

| Location | Contents |
|---|---|
| [tasks](tasks/) | Harbor packages organized by category, benchmark, question and revision |
| [manifests](manifests/) | Package catalogs, archive checksums and benchmark classification |
| [docs/benchmarks](docs/benchmarks/) | Question directories and benchmark-specific scoring notes |
| [scripts](scripts/) | Package inspection, verification, extraction and the OPT-01 scoring example |

See [licensing and upstream credits](THIRD_PARTY.md) and [citation metadata](CITATION.cff).
