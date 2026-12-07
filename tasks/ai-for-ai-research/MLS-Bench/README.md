# MLS-Bench

[AI for AI Research](../) · [Study design](../../../docs/taxonomy.md)

Five tasks are available below, with one canonical Harbor bundle
per question. They retain the native time-series evaluator and build from
public-base Docker recipes. Each archive includes a standalone runtime handout;
dataset transport and GPU requirements vary by task. See
[runtime requirements](../../../docs/running.md#task-runtime-handouts) and
[upstream credits](../../../THIRD_PARTY.md).

From the repository root, register a Harbor task under MLS-Bench with its public title and source directory.

~~~shell
python scripts/add_package.py --bench "MLS-Bench" --task "<task title>" --source "../incoming/<task directory>"
~~~

[Contribution guide](../../../docs/add-benchmark.md) · [中文登记指南](../../../docs/add-benchmark.zh-CN.md)

## Tasks

- [Imputation](Imputation/)

- [Exogenous forecast](Exogenous%20forecast/)

- [Long-term forecast](Long-term%20forecast/)

- [Classification](Classification/)

- [Anomaly detection](Anomaly%20detection/)
