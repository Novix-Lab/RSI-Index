<p align="right"><a href="README.md">English</a> · <b>简体中文</b></p>

![RSI-Index 五类评测任务](assets/overview.png)

# RSI-Index

**面向递归自我改进的大规模评测基础设施**

RSI-Index 研究智能体在固定研究预算内实现方法、获取反馈、继续迭代后能达到的表现。本仓库把每道题的历史成绩关联到对应的 Harbor 题包，保留模型、版本及选包依据。

**48 道题 · 7 个模型 · 336 项映射 · 317 份不同版本的题包**

## 五类评测能力

完整设计有 **13 个 benchmark、104 道题**。本次发布其中 6 个 benchmark 的题包。

| 能力类别 | 本次已发布 | 同类中的其他 benchmark |
|---|---|---|
| General Long-Horizon Tasks · 通用长程任务 | [Terminal-Bench 2.1](docs/benchmarks/tb2.md) | RSI-Exam |
| AI for Engineering · 工程 | [OPT-Bench](docs/benchmarks/opt.md) | Frontier-Eng |
| AI for Science · 科学研究 | [Terminal-Bench-Science](docs/benchmarks/tbs.md) | ASI-Bench、NatureBench |
| AI for AI Research · AI 研究 | [PaperBench](docs/benchmarks/pb.md) | PostTrainBench、MLS-Bench |
| AI for AI Infrastructure · AI 基础设施 | [KernelBench-Verified](docs/benchmarks/kbv.md)、[FlashInfer-Bench](docs/benchmarks/fib.md) | KernelGenBench |

## 本地验证一个题包

在仓库根目录运行以下命令。示例使用 Python 3.11 及以上版本的标准库。

~~~bash
python scripts/tasks.py show OPT-01 --model "Opus 5.5"
python scripts/tasks.py unpack OPT-01 --model "Opus 5.5" --out work --require-assets
python scripts/smoke.py --full
~~~

示例向 OPT-01 的五个实例分别提交一个单顶点候选解，检查原评分器能否完成验证。
