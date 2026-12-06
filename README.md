<p align="right"><sub><b>English</b> · <a href="README.zh-CN.md">简体中文</a></sub></p>

<p align="center">
  <picture>
    <source media="(max-width: 480px)" srcset="assets/identity/puzzle-mobile.svg" width="340" height="192">
    <img src="assets/identity/puzzle.svg" width="600" alt="RSI-Index puzzle: General Long-Horizon Tasks, AI for Engineering, AI for Science, AI for AI Research, AI for AI Infrastructure.">
  </picture>
</p>

<h1 align="center">RSI-Index</h1>

<p align="center"><strong>Large-Scale Evaluation Infrastructure for Recursive Self-Improvement</strong></p>

<p align="center">
  <a href="docs/taxonomy.md"><img alt="13 benchmarks" src="assets/badges/suites.svg" height="25"></a>
  <a href="docs/taxonomy.md"><img alt="104 tasks" src="assets/badges/tasks.svg" height="25"></a>
  <img alt="7 models" src="assets/badges/models.svg" height="25">
</p>
<p align="center">
  <a href="docs/running.md"><img alt="Harbor task format" src="assets/badges/harbor.svg" height="25"></a>
  <a href="#quick-start"><img alt="Python 3.11 or later" src="assets/badges/python.svg" height="25"></a>
  <a href="docs/running.md"><img alt="CPU or GPU, depending on task" src="assets/badges/compute.svg" height="25"></a>
</p>

<p align="center"><a href="tasks/">Browse tasks</a> &nbsp; / &nbsp; <a href="#quick-start">Run an example</a> &nbsp; / &nbsp; <a href="assets/overview.png">Study overview</a></p>

How far can an agent improve its first attempt within a fixed research budget? This release provides [48 Harbor packages](manifests/packages.json) across six suites, one per task. Choose the research model when launching the run.

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/workflow/novix-en-mobile.svg">
    <img src="assets/workflow/novix-en.svg" alt="Task package, Novix execution, isolated verification, normalization, RSI-Index">
  </picture>
</p>

The diagram shows the Novix evaluation design.

## Benchmark coverage

The full design covers **13 benchmarks and 104 questions**. Six benchmarks provide the 48 original task packages. Each of the other seven has a directory for contributions.

| Capability category | In this release |
|---|---|
| <img src="assets/identity/horizon.svg" width="24" height="24" align="absmiddle" alt=""> [General Long-Horizon Tasks](tasks/general-long-horizon-tasks/) | [Terminal-Bench 2.1](docs/benchmarks/tb2.md), [RSI-Exam](tasks/general-long-horizon-tasks/RSI-Exam/) |
| <img src="assets/identity/engineering.svg" width="24" height="24" align="absmiddle" alt=""> [AI for Engineering](tasks/ai-for-engineering/) | [OPT-Bench](docs/benchmarks/opt.md), [Frontier-Eng](tasks/ai-for-engineering/Frontier-Eng/) |
| <img src="assets/identity/science.svg" width="24" height="24" align="absmiddle" alt=""> [AI for Science](tasks/ai-for-science/) | [Terminal-Bench-Science](docs/benchmarks/tbs.md), [ASI-Bench](tasks/ai-for-science/ASI-Bench/), [NatureBench](tasks/ai-for-science/NatureBench/) |
| <img src="assets/identity/research.svg" width="24" height="24" align="absmiddle" alt=""> [AI for AI Research](tasks/ai-for-ai-research/) | [PaperBench](docs/benchmarks/pb.md), [PostTrainBench](tasks/ai-for-ai-research/PostTrainBench/), [MLS-Bench](tasks/ai-for-ai-research/MLS-Bench/) |
| <img src="assets/identity/infrastructure.svg" width="24" height="24" align="absmiddle" alt=""> [AI for AI Infrastructure](tasks/ai-for-ai-infrastructure/) | [KernelBench-Verified](docs/benchmarks/kbv.md), [FlashInfer-Bench](docs/benchmarks/fib.md), [KernelGenBench](tasks/ai-for-ai-infrastructure/KernelGenBench/) |

The [full task inventory](docs/taxonomy.md) gives the selected question count, hardware and research time for all 13 benchmarks.

## Quick start

From the repository root, use Python 3.11 or later. The following commands need only the standard library.

~~~bash
python scripts/tasks.py show OPT-01
python scripts/tasks.py unpack OPT-01 --out work --require-assets
python scripts/smoke.py --full
~~~

The demonstration checks that the original OPT-01 scorer completes all five instances using a one-vertex candidate.

## Task packages

Download the `.tgz` named for the paper’s task from its question directory or unpack it by study ID or task name. The [package catalog](manifests/packages.json) records the chosen revision and its source. See [runtime requirements](docs/running.md) for external assets and hardware.

[Contributed packages](manifests/contributed-packages.json) are registered
separately from the 48 original-study packages. They include 36 Harbor bundles
from MLS-Bench (5), Frontier-Eng (6), ASI-Bench (10), PostTrainBench (8) and
NatureBench (7). Browse their benchmark directories above, or use
`python scripts/tasks.py list-extra` and `unpack-extra` as described in the
[runtime guide](docs/running.md#contributed-harbor-bundles).

## Repository

| Location | Contents |
|---|---|
| [tasks](tasks/) | Harbor packages organized by category, benchmark and question |
| [manifests](manifests/) | Package catalogs, archive checksums and benchmark classification |
| [docs/benchmarks](docs/benchmarks/) | Question directories and benchmark-specific scoring notes |
| [scripts](scripts/) | Package inspection, verification, extraction and the OPT-01 scoring example |

See [licensing and upstream credits](THIRD_PARTY.md) and [citation metadata](CITATION.cff).

[Contribute a benchmark package](docs/add-benchmark.md)
