# Frontier-Eng

[AI for Engineering](../) · [Study design](../../../docs/taxonomy.md)

Six contributed engineering tasks are available below. Each archive retains
its native evaluator, starter assets and public-base build recipe. SingleCell
data is downloaded and verified during construction. See
[runtime requirements](../../../docs/running.md#contributed-harbor-bundles) and
[upstream credits and retained component notices](../../../THIRD_PARTY.md).

From the repository root, register a Harbor task under Frontier-Eng with its public title and source directory.

~~~shell
python scripts/add_package.py --bench "Frontier-Eng" --task "<task title>" --source "../incoming/<task directory>"
~~~

[Contribution guide](../../../docs/add-benchmark.md) · [中文登记指南](../../../docs/add-benchmark.zh-CN.md)

## Additional packages

- [MallocLab](MallocLab/)

- [AES-128](AES-128/)

- [SHA3-256](SHA3-256/)

- [Quadruped Gait Optimization](Quadruped%20Gait%20Optimization/)

- [SingleCell Predict Modality](SingleCell%20Predict%20Modality/)

- [Topology Optimization](Topology%20Optimization/)
