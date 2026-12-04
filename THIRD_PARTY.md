# Licensing and upstream credits

The repository's original release tooling and documentation are licensed under Apache License 2.0. Upstream material keeps its own license and attribution. Dataset, paper, container image and model-provider access terms apply separately.

| Component | Source and revision | License |
|---|---|---|
| OPT-Bench | [Hugging Face dataset](https://huggingface.co/datasets/OPT-Bench/OPT-Bench/tree/c6b713f78f66af3ee675bbe6e872adfd4449be97) | Apache-2.0 dataset metadata. Original competition inputs have separate access terms. |
| Terminal-Bench 2.1 | [Pinned source](https://github.com/harbor-framework/terminal-bench-2-1/tree/7131e4375048a0e408a8fb404b5f499d726b695b) | [Apache-2.0](licenses/terminal-bench-2-1.txt) |
| Terminal-Bench-Science | [Pinned source](https://github.com/harbor-framework/terminal-bench-science/tree/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce) | [Apache-2.0](licenses/terminal-bench-science.txt) |
| KernelBench-Verified | [Pinned source](https://github.com/facebookresearch/kernel_bench_verified/tree/3fdf6fec7372a4d0cb682635f00e7bdcbc55d50e) | [MIT](licenses/kernel_bench_verified.txt) |
| FlashInfer-Bench | [Official repository](https://github.com/flashinfer-ai/flashinfer-bench) and [trace revision](https://huggingface.co/datasets/flashinfer-ai/flashinfer-trace/tree/da915083d4c7c5e61aa3005e3d17ae488e0fc71c) | Apache-2.0. Included vendor notices are retained in the relevant packages. |
| PaperBench | [Pinned source](https://github.com/openai/frontier-evals/tree/51052cede8cc608f95bb00346635e03759013e5a/project/paperbench) | [MIT](licenses/frontier-evals.txt) for the upstream code. Individual papers and assets retain their respective terms. |
| RSI-Exam | [Pinned Hugging Face task source](https://huggingface.co/datasets/RSI-Exam/RSI-Exam/tree/66f54935eaa576e27dae446f74c2ce17875c14da) and Novix cleanVerify adaptations | [MIT](licenses/rsi-exam.txt) for upstream task material. The TDD archive retains its GPLv3 runtime source and component notices. Underlying document and conversation data are inventoried as external assets. |

The archives retain the original task canaries where present. Do not use benchmark evaluation content as training data. Privately provisioned grading materials and licensed third-party assets can be supplied separately using the package asset lock.
