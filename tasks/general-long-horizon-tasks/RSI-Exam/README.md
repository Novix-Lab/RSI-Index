# RSI-Exam

[General Long-Horizon Tasks](../) · [Study design](../../../docs/taxonomy.md)

From the repository root, register a Harbor task under RSI-Exam with its public title and source directory.

~~~shell
python scripts/add_package.py --bench "RSI-Exam" --task "<task title>" --source "../incoming/<task directory>"
~~~

[Contribution guide](../../../docs/add-benchmark.md) · [中文登记指南](../../../docs/add-benchmark.zh-CN.md)

## Runtime requirements

These packages use Novix cleanVerify with separate exploration and verifier images. Provide the matching sealed hidden pack, platform staging and runtime model credentials described in each archive's RUNTIME_REQUIREMENTS.md.

Legal and LoCoMo use assets.lock.json for separately provisioned document, conversation and protected-grader files. Restore and verify these assets before image construction. Each archive includes upstream attribution and applicable license texts.

## Additional packages

- [City-Scale Traffic Signal Control Optimization](City-Scale%20Traffic%20Signal%20Control%20Optimization/)

- [Device I-V Regime Extrapolation](Device%20I-V%20Regime%20Extrapolation/)

- [DiscoveryWorld](DiscoveryWorld/)

- [EDA Standard-Cell Gate Sizing Optimization](EDA%20Standard-Cell%20Gate%20Sizing%20Optimization/)

- [Distribution Feeder Model Calibration from Smart-Meter Data](Distribution%20Feeder%20Model%20Calibration%20from%20Smart-Meter%20Data/)

- [FinScope DCF Valuation](FinScope%20DCF%20Valuation/)

- [Multi-Matter Legal Research and Analysis Agent](Multi-Matter%20Legal%20Research%20and%20Analysis%20Agent/)

- [LLM Agent Memory Architecture Design](LLM%20Agent%20Memory%20Architecture%20Design/)

- [Unsupervised PBMC scATAC Batch Integration](Unsupervised%20PBMC%20scATAC%20Batch%20Integration/)

- [TDD Network Contraction Planning](TDD%20Network%20Contraction%20Planning/)
