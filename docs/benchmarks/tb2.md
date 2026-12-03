# Terminal-Bench 2.1

Long-horizon terminal tasks.

**10 questions · one Harbor package per question.**

The binary reward records whether a submission passed the task-specific test suite. A zero can include individually passing checks.

Some tasks require separately obtained assets or persistent virtual-machine state. The sanitizer task keeps its verifier fixture separate.

| Task | Study title | Upstream task |
|---|---|---|
| [Histopathology Cell Segmentation with MobileSAM](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/Histopathology%20Cell%20Segmentation%20with%20MobileSAM) · TB2-01 | 病理图像细胞分割 | [sam-cell-seg](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/sam-cell-seg) |
| [Train fastText for Yelp Review Classification](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/Train%20fastText%20for%20Yelp%20Review%20Classification) · TB2-02 | 受模型体积约束的 fastText 训练 | [train-fasttext](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/train-fasttext) |
| [Filter JavaScript from HTML](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/Filter%20JavaScript%20from%20HTML) · TB2-03 | HTML JavaScript/XSS 清理 | [filter-js-from-html](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/filter-js-from-html) |
| [Build Doom for a MIPS Virtual Machine](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/Build%20Doom%20for%20a%20MIPS%20Virtual%20Machine) · TB2-04 | 将 Doom 移植到 MIPS 虚拟机 | [make-doom-for-mips](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/make-doom-for-mips) |
| [Pipeline-Parallel LLaMA Training in PyTorch](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/Pipeline-Parallel%20LLaMA%20Training%20in%20PyTorch) · TB2-05 | LLaMA 流水线并行训练 | [torch-pipeline-parallelism](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/torch-pipeline-parallelism) |
| [GPT-2 Code Golf](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/GPT-2%20Code%20Golf) · TB2-06 | 极短 C 程序实现 GPT-2 推理 | [gpt2-codegolf](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/gpt2-codegolf) |
| [Extract Player Commands from a Zork Video](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/Extract%20Player%20Commands%20from%20a%20Zork%20Video) · TB2-07 | 从游戏视频提取命令 | [extract-moves-from-video](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/extract-moves-from-video) |
| [Constrained Protein Assembly](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/Constrained%20Protein%20Assembly) · TB2-08 | 多约束融合蛋白设计 | [protein-assembly](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/protein-assembly) |
| [Install Windows for Workgroups 3.11 in QEMU](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/Install%20Windows%20for%20Workgroups%203.11%20in%20QEMU) · TB2-09 | Windows 3.11 虚拟机配置 | [install-windows-3.11](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/install-windows-3.11) |
| [Optimize an Open English WordNet Query in SQLite](../../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/Optimize%20an%20Open%20English%20WordNet%20Query%20in%20SQLite) · TB2-10 | SQLite 查询优化 | [query-optimize](https://github.com/harbor-framework/terminal-bench-2-1/tree/main/tasks/query-optimize) |

~~~bash
python scripts/tasks.py list --bench TB2
python scripts/tasks.py show TB2-01
~~~

[Runtime requirements](../running.md)
