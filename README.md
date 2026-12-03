<p align="right"><b>English</b> · <a href="README.zh-CN.md">简体中文</a></p>

![RSI-Index — five benchmark categories](assets/overview.png)

# RSI-Index

**Large-Scale Evaluation Infrastructure for Recursive Self-Improvement**

RSI-Index studies what agents can accomplish when they can implement a method, inspect feedback and revise it within a fixed research budget. This release connects the study’s recorded results to the Harbor tasks used to obtain them.

**48 questions · 7 models · 336 run mappings · 317 package revisions**

[Package catalog](manifests/packages.json)

## Benchmark coverage

The full design covers **13 benchmarks and 104 questions**. The six linked suites below have task packages in this release. The other seven are included in the taxonomy for context.

| Capability category | Packaged benchmarks | Other benchmarks in the design |
|---|---|---|
| General Long-Horizon Tasks | [Terminal-Bench 2.1](docs/benchmarks/tb2.md) | RSI-Exam |
| AI for Engineering | [OPT-Bench](docs/benchmarks/opt.md) | Frontier-Eng |
| AI for Science | [Terminal-Bench-Science](docs/benchmarks/tbs.md) | ASI-Bench, NatureBench |
| AI for AI Research | [PaperBench](docs/benchmarks/pb.md) | PostTrainBench, MLS-Bench |
| AI for AI Infrastructure | [KernelBench-Verified](docs/benchmarks/kbv.md), [FlashInfer-Bench](docs/benchmarks/fib.md) | KernelGenBench |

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
