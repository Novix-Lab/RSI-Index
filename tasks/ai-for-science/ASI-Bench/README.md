# ASI-Bench

[AI for Science](../) · [Study design](../../../docs/taxonomy.md)

Ten contributed scientific tasks are available below. Each archive retains
the native numerical evaluator, pinned ASI wheel and task sources. These author
bundles have no optional oracle implementation. See
[runtime requirements](../../../docs/running.md#contributed-harbor-bundles) and
[upstream credits](../../../THIRD_PARTY.md).

From the repository root, register a Harbor task under ASI-Bench with its public title and source directory.

~~~shell
python scripts/add_package.py --bench "ASI-Bench" --task "<task title>" --source "../incoming/<task directory>"
~~~

[Contribution guide](../../../docs/add-benchmark.md) · [中文登记指南](../../../docs/add-benchmark.zh-CN.md)

## Additional packages

- [N-body close encounters](N-body%20close%20encounters/)

- [Planet activity separation](Planet%20activity%20separation/)

- [Gillespie Michaelis–Menten](Gillespie%20Michaelis%E2%80%93Menten/)

- [Implicit solvent PB-GB](Implicit%20solvent%20PB-GB/)

- [Marcus ET reorganization energy](Marcus%20ET%20reorganization%20energy/)

- [Reaction-path bifurcation](Reaction-path%20bifurcation/)

- [HMC Neal funnel](HMC%20Neal%20funnel/)

- [Multiply connected conformal mapping](Multiply%20connected%20conformal%20mapping/)

- [Sparse nonlinear interaction recovery](Sparse%20nonlinear%20interaction%20recovery/)

- [KT transition, 2D XY model](KT%20transition%2C%202D%20XY%20model/)
