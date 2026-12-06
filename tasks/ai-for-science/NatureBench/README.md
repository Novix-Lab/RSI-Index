# NatureBench

[AI for Science](../) · [Study design](../../../docs/taxonomy.md)

Seven contributed scientific tasks are available below. Each archive retains
the native numerical evaluator, source/data manifests, public-base scientific
build recipe and task-specific attribution. No cached task image ID is needed;
some tasks still require external asset downloads. See
[runtime requirements](../../../docs/running.md#contributed-harbor-bundles) and
[upstream credits](../../../THIRD_PARTY.md).

From the repository root, register a Harbor task under NatureBench with its public title and source directory.

~~~shell
python scripts/add_package.py --bench "NatureBench" --task "<task title>" --source "../incoming/<task directory>"
~~~

[Contribution guide](../../../docs/add-benchmark.md) · [中文登记指南](../../../docs/add-benchmark.zh-CN.md)

## Additional packages

- [Protein–DNA binding](Protein%E2%80%93DNA%20binding/)

- [Temporal sequence modeling](Temporal%20sequence%20modeling/)

- [Transition states](Transition%20states/)

- [Inverse protein folding](Inverse%20protein%20folding/)

- [Electronic energies](Electronic%20energies/)

- [Molecular property prediction](Molecular%20property%20prediction/)

- [Clinical drug response](Clinical%20drug%20response/)
