<p align="right"><sub><a href="README.md">English</a> · <b>简体中文</b></sub></p>

<p align="center">
  <picture>
    <source media="(max-width: 480px)" srcset="assets/identity/puzzle-zh-mobile.svg" width="340" height="192">
    <img src="assets/identity/puzzle-zh.svg" width="600" alt="RSI-Index 五色拼图：通用长程任务、工程、科学研究、AI 研究和 AI 基础设施。">
  </picture>
</p>

<h1 align="center">RSI-Index</h1>

<p align="center"><strong>面向递归自我改进的大规模评测基础设施</strong></p>

<p align="center">
  <a href="docs/taxonomy.md"><img alt="13 个 benchmark" src="assets/badges/suites.svg" height="25"></a>
  <a href="docs/taxonomy.md"><img alt="104 道题" src="assets/badges/tasks.svg" height="25"></a>
  <img alt="7 个模型" src="assets/badges/models.svg" height="25">
</p>
<p align="center">
  <a href="docs/running.md"><img alt="Harbor task format" src="assets/badges/harbor.svg" height="25"></a>
  <a href="#本地验证一个题包"><img alt="Python 3.11 or later" src="assets/badges/python.svg" height="25"></a>
  <a href="docs/running.md"><img alt="CPU or GPU, depending on task" src="assets/badges/compute.svg" height="25"></a>
</p>

<p align="center"><a href="tasks/">浏览题包</a> &nbsp;·&nbsp; <a href="#本地验证一个题包">运行示例</a> &nbsp;·&nbsp; <a href="assets/overview.png">设计全图</a></p>

在固定研究预算内，智能体能怎样改进自己的第一版解法？本次发布六个 benchmark 的 [48 份题包](manifests/packages.json)，每道题一份。启动任务时自行指定研究模型。

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/workflow/novix-zh-mobile.svg">
    <img src="assets/workflow/novix-zh.svg" alt="题包、Novix 执行、隔离验证、分数归一化、RSI-Index">
  </picture>
</p>

图示为 Novix 的评测设计。

## 五类评测能力

完整设计有 **13 个 benchmark、104 道题**。其中 6 个收录了原研究的 48 份题包，另 7 个已建好目录，可分别添加题包。

| 能力类别 | 本次已发布 |
|---|---|
| <img src="assets/identity/horizon.svg" width="24" height="24" align="absmiddle" alt=""> [General Long-Horizon Tasks · 通用长程任务](tasks/general-long-horizon-tasks/) | [Terminal-Bench 2.1](docs/benchmarks/tb2.md)、[RSI-Exam](tasks/general-long-horizon-tasks/RSI-Exam/) |
| <img src="assets/identity/engineering.svg" width="24" height="24" align="absmiddle" alt=""> [AI for Engineering · 工程](tasks/ai-for-engineering/) | [OPT-Bench](docs/benchmarks/opt.md)、[Frontier-Eng](tasks/ai-for-engineering/Frontier-Eng/) |
| <img src="assets/identity/science.svg" width="24" height="24" align="absmiddle" alt=""> [AI for Science · 科学研究](tasks/ai-for-science/) | [Terminal-Bench-Science](docs/benchmarks/tbs.md)、[ASI-Bench](tasks/ai-for-science/ASI-Bench/)、[NatureBench](tasks/ai-for-science/NatureBench/) |
| <img src="assets/identity/research.svg" width="24" height="24" align="absmiddle" alt=""> [AI for AI Research · AI 研究](tasks/ai-for-ai-research/) | [PaperBench](docs/benchmarks/pb.md)、[PostTrainBench](tasks/ai-for-ai-research/PostTrainBench/)、[MLS-Bench](tasks/ai-for-ai-research/MLS-Bench/) |
| <img src="assets/identity/infrastructure.svg" width="24" height="24" align="absmiddle" alt=""> [AI for AI Infrastructure · AI 基础设施](tasks/ai-for-ai-infrastructure/) | [KernelBench-Verified](docs/benchmarks/kbv.md)、[FlashInfer-Bench](docs/benchmarks/fib.md)、[KernelGenBench](tasks/ai-for-ai-infrastructure/KernelGenBench/) |

## 本地验证一个题包

在仓库根目录运行以下命令。示例使用 Python 3.11 及以上版本的标准库。

~~~bash
python scripts/tasks.py show OPT-01
python scripts/tasks.py unpack OPT-01 --out work --require-assets
python scripts/smoke.py --full
~~~

示例向 OPT-01 的五个实例分别提交一个单顶点候选解，检查原评分器能否完成验证。

## 题包

在题目目录中下载以论文题名命名的 `.tgz` 文件，或用题号、题目名解包。评分所需资源见[运行条件](docs/running.md)。每道题当前选用的版本和来源列在[题包清单](manifests/packages.json)中。

[贡献题包清单](manifests/contributed-packages.json) 与原研究的 48 份题包分开登记。
贡献题包包括 MLS-Bench（5）、Frontier-Eng（6）、ASI-Bench（10）、PostTrainBench（8）
和 NatureBench（7）的 36 份 Harbor bundles。可从上方 benchmark 目录浏览，或按
[运行指南](docs/running.md#contributed-harbor-bundles) 使用
`python scripts/tasks.py list-extra` 和 `unpack-extra`。

[第三方来源与许可](THIRD_PARTY.md) · [如何贡献新的 benchmark 题包](docs/add-benchmark.zh-CN.md)
