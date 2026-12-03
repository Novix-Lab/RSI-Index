# Terminal-Bench 2.1

Long-horizon terminal tasks.

**10 questions · 70 model–task mappings · 60 distinct archives.**

The binary reward records whether a submission passed the task-specific test suite. A zero can include individually passing checks.

Some tasks require separately obtained assets or persistent virtual-machine state. The sanitizer task keeps its verifier fixture separate.

| Task | Study title | Upstream task | Public archive revisions |
|---|---|---|---:|
| [sam-cell-seg](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/sam-cell-seg) · TB2-01 | 病理图像细胞分割 | [sam-cell-seg](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/sam-cell-seg) | 6 |
| [train-fasttext](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/train-fasttext) · TB2-02 | 受模型体积约束的 fastText 训练 | [train-fasttext](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/train-fasttext) | 6 |
| [filter-js-from-html](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/filter-js-from-html) · TB2-03 | HTML JavaScript/XSS 清理 | [filter-js-from-html](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/filter-js-from-html) | 6 |
| [make-doom-for-mips](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/make-doom-for-mips) · TB2-04 | 将 Doom 移植到 MIPS 虚拟机 | [make-doom-for-mips](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/make-doom-for-mips) | 6 |
| [torch-pipeline-parallelism](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/torch-pipeline-parallelism) · TB2-05 | LLaMA 流水线并行训练 | [torch-pipeline-parallelism](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/torch-pipeline-parallelism) | 6 |
| [gpt2-codegolf](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/gpt2-codegolf) · TB2-06 | 极短 C 程序实现 GPT-2 推理 | [gpt2-codegolf](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/gpt2-codegolf) | 6 |
| [extract-moves-from-video](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/extract-moves-from-video) · TB2-07 | 从游戏视频提取命令 | [extract-moves-from-video](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/extract-moves-from-video) | 6 |
| [protein-assembly](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/protein-assembly) · TB2-08 | 多约束融合蛋白设计 | [protein-assembly](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/protein-assembly) | 6 |
| [install-windows-3.11](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/install-windows-3.11) · TB2-09 | Windows 3.11 虚拟机配置 | [install-windows-3.11](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/install-windows-3.11) | 6 |
| [query-optimize](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/query-optimize) · TB2-10 | SQLite 查询优化 | [query-optimize](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/query-optimize) | 6 |

~~~bash
python scripts/tasks.py list --bench TB2
python scripts/tasks.py show TB2-01 --model "Opus 5.5"
~~~

[Runtime requirements](../running.md)
