<p align="right"><sub><a href="README.md">English</a> · <b>简体中文</b></sub></p>

<p align="center"><img src="assets/identity/iris.svg" width="590" alt="RSI-Index 五色项目标识"></p>

<h1 align="center">RSI-Index</h1>

<p align="center"><strong>面向递归自我改进的大规模评测基础设施</strong></p>

<p align="center"><strong>6</strong> 套评测 &nbsp;·&nbsp; <strong>48</strong> 道题 &nbsp;·&nbsp; <strong>7</strong> 个模型 &nbsp;·&nbsp; <strong>336</strong> 项运行记录</p>

<p align="center"><a href="tasks/">浏览题包</a> &nbsp;·&nbsp; <a href="#本地验证一个题包">运行示例</a> &nbsp;·&nbsp; <a href="assets/overview.png">设计全图</a></p>

[题包清单](manifests/packages.json)

<p align="center"><code>实现候选</code> &rarr; <code>自检</code> &rarr; <code>修订</code> &rarr; <code>验证</code></p>

## 五类评测能力

完整设计有 **13 个 benchmark、104 道题**。本次发布其中 6 个 benchmark 的题包。

| 能力类别 | 本次已发布 | 同类中的其他 benchmark |
|---|---|---|
| <img src="assets/identity/horizon.svg" width="48" height="48" align="absmiddle" alt=""> [General Long-Horizon Tasks · 通用长程任务](tasks/general-long-horizon-tasks/) | [Terminal-Bench 2.1](docs/benchmarks/tb2.md) | RSI-Exam |
| <img src="assets/identity/engineering.svg" width="48" height="48" align="absmiddle" alt=""> [AI for Engineering · 工程](tasks/ai-for-engineering/) | [OPT-Bench](docs/benchmarks/opt.md) | Frontier-Eng |
| <img src="assets/identity/science.svg" width="48" height="48" align="absmiddle" alt=""> [AI for Science · 科学研究](tasks/ai-for-science/) | [Terminal-Bench-Science](docs/benchmarks/tbs.md) | ASI-Bench、NatureBench |
| <img src="assets/identity/research.svg" width="48" height="48" align="absmiddle" alt=""> [AI for AI Research · AI 研究](tasks/ai-for-ai-research/) | [PaperBench](docs/benchmarks/pb.md) | PostTrainBench、MLS-Bench |
| <img src="assets/identity/infrastructure.svg" width="48" height="48" align="absmiddle" alt=""> [AI for AI Infrastructure · AI 基础设施](tasks/ai-for-ai-infrastructure/) | [KernelBench-Verified](docs/benchmarks/kbv.md)、[FlashInfer-Bench](docs/benchmarks/fib.md) | KernelGenBench |

## 本地验证一个题包

在仓库根目录运行以下命令。示例使用 Python 3.11 及以上版本的标准库。

~~~bash
python scripts/tasks.py show OPT-01 --model "Opus 5.5"
python scripts/tasks.py unpack OPT-01 --model "Opus 5.5" --out work --require-assets
python scripts/smoke.py --full
~~~

示例向 OPT-01 的五个实例分别提交一个单顶点候选解，检查原评分器能否完成验证。
