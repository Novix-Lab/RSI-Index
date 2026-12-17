<p align="center">
  <picture>
    <source media="(max-width: 480px)" srcset="assets/identity/puzzle-zh-mobile.svg">
    <img src="assets/identity/puzzle-zh.svg" width="100%" alt="RSI-Index：评估研究型 agent 的五类能力领域。">
  </picture>
</p>

<p align="center"><sub><a href="README.md">English</a> · <b>简体中文</b></sub></p>

<h1 align="center">
  <a href="https://rsi-index.sh/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/identity/rsi-index-dark.svg">
    <img src="assets/identity/rsi-index.svg" alt="RSI INDEX" width="173" height="36">
  </picture></a>
</h1>
<p align="center"><strong>面向递归自我改进的大规模评测基础设施</strong></p>

<p align="center">📄 <a href="https://arxiv.org/pdf/2612.23623"><b>arXiv 论文</b></a> &nbsp; · &nbsp; 🌐 <a href="https://rsi-index.sh/"><b>项目网站</b></a></p>

<p align="center">
  <a href="#domains"><img alt="13 个 benchmark" src="assets/badges/suites.svg" height="25"></a>
  <a href="#task-packages"><img alt="104 个任务" src="assets/badges/tasks.svg" height="25"></a>
  <a href="#run-a-task"><img alt="Harbor 任务格式" src="assets/badges/harbor.svg" height="25"></a>
</p>

研究型 agent 的能力不止于给出一个好的初始答案：它还需要开展实验、从反馈中学习，并在数小时的工作中持续改进。不同 benchmark 使用不同的环境、硬件、预算和指标，让这种能力难以衡量。**RSI-Index 将 13 个 benchmark 的 104 个任务整合为统一评测套件**，覆盖通用问题求解、工程、科学研究、AI 研究和 AI 基础设施。

- 🧩 **广泛的能力覆盖**

  在五类能力领域中，评估持续开展研究和工程工作的能力。

- 🛠️ **可复用的任务包**

  提供兼容 Harbor 的任务说明、环境构建配置、资源预算和原生任务评估器。

- 📊 **可比较的评测结果**

  配套评分协议将原生指标归一化，并将各 benchmark 的分数汇总为一个指数。

**选择任务、准备环境，让你的 agent 接受检验。**

**目录**

[🧩 能力领域](#domains) · [🔁 RSI 与评测](#rsi) · [🚀 运行任务](#run-a-task) · [➕ 添加任务包](#add-task-package) · [📦 任务包](#task-packages) · [🗂️ 仓库结构](#repository-structure) · [📚 引用](#citation) · [⚖️ 许可](#license)

<a id="domains"></a>

## 🧩 能力领域

| 领域 | Benchmark | 任务数 | Agent 改进的对象 |
|---|---|---:|---|
| General Long-Horizon Tasks | [Terminal-Bench 2.1](tasks/general-long-horizon-tasks/Terminal-Bench%202.1/), [RSI-Exam](tasks/general-long-horizon-tasks/RSI-Exam/) | 20 | 多阶段终端工作流和跨领域问题的解决方案 |
| AI for Engineering | [OPT-Bench](tasks/ai-for-engineering/OPT-Bench/), [Frontier-Eng](tasks/ai-for-engineering/Frontier-Eng/) | 16 | 组合优化求解器、预测流程和工程设计 |
| AI for Science | [Terminal-Bench-Science](tasks/ai-for-science/Terminal-Bench-Science/), [ASI-Bench](tasks/ai-for-science/ASI-Bench/), [NatureBench](tasks/ai-for-science/NatureBench/) | 25 | 科学推断、模拟，以及分子和临床预测 |
| AI for AI Research | [PaperBench](tasks/ai-for-ai-research/PaperBench/), [PostTrainBench](tasks/ai-for-ai-research/PostTrainBench/), [MLS-Bench](tasks/ai-for-ai-research/MLS-Bench/) | 18 | 论文复现、后训练方法和时间序列学习 |
| AI for AI Infrastructure | [KernelBench-Verified](tasks/ai-for-ai-infrastructure/KernelBench-Verified/), [FlashInfer-Bench](tasks/ai-for-ai-infrastructure/FlashInfer-Bench/), [KernelGenBench](tasks/ai-for-ai-infrastructure/KernelGenBench/) | 25 | 用于模型训练和推理的 GPU 算子与 kernel |

<a id="rsi"></a>

## 🔁 RSI 与评测

**递归自我改进（Recursive self-improvement，RSI）**关注 AI 系统如何改进支撑其进一步改进的能力。本套件评估其中的一个核心环节：在固定资源预算内构建候选方案、衡量其表现，并根据反馈进行修订。

| 能力 | 任务考察的内容 |
|---|---|
| 实验能力 | 提出假设、执行测试并解读反馈 |
| 方案改进 | 排查失败原因，提升正确性或性能 |
| 研究判断力 | 分配时间和算力、比较候选方案，并选择最终交付物 |

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/workflow/novix-zh-mobile.svg">
    <img src="assets/workflow/novix-zh.svg" width="100%" alt="评测设计：任务包、Novix 研究执行、冻结提交物的隔离验证、指标归一化和 RSI-Index。">
  </picture>
</p>

上图展示了配套研究中描述的 Novix 评测设计。RSI-Index 对任务指标进行归一化，在每个 benchmark 内按任务难度加权，再对 13 个 benchmark 的分数取平均，得到 **0–100 的指数**。最终交付物的分数衡量结果，执行轨迹则为改进过程提供证据。仅凭分数无法证明递归改进或持久学习。

<a id="run-a-task"></a>

## 🚀 运行任务

运行你的 agent 完成一个任务，涵盖环境准备到最终评估的完整流程。将命令占位符替换为你的实际参数；下方示例使用 Frontier-Eng 的 AES-128 任务。

### 1. 配置评测环境

克隆仓库，使用 [uv](https://docs.astral.sh/uv/getting-started/installation/) 创建 Python 3.12 环境，并安装 Harbor。最后一条命令检查本地执行所需的 Docker 访问权限。

```bash
command -v uv >/dev/null || { echo "Install uv first: https://docs.astral.sh/uv/getting-started/installation/" >&2; exit 1; }
git clone https://github.com/Novix-Lab/RSI-Index.git
cd RSI-Index
uv venv --python 3.12
source .venv/bin/activate
uv pip install harbor
harbor --version
docker info
```

### 2. 为 agent 选择任务

在目标 benchmark 中查找任务。将 `<benchmark>` 替换为 `Frontier-Eng` 等 benchmark 名称；也支持 `OPT` 等简写。

```bash
python scripts/tasks.py list --bench "<benchmark>"
```

准备运行前，先查看所选任务包的元数据。将 `<task>` 替换为列表中的任务名称，例如 `AES-128`。

```bash
python scripts/tasks.py show "<task>"
```

### 3. 准备任务工作区

解包任务，例如将 `<task>` 替换为 `AES-128`。

```bash
python scripts/tasks.py unpack "<task>" --out work --require-assets
```

| 参数 | 用途 |
|---|---|
| `--out work` | 将任务解包到 `work/` 下。 |
| `--require-assets` | 若资产锁定清单中的文件缺失，则报错退出。 |
| `--fetch` | 下载资产锁定清单中支持的公开文件。 |
| `--asset-dir ./authorized-assets` | 从此本地目录恢复已准备好的资产。 |

运行前，查看 `task.toml` 中的 CPU/GPU、内存和时间限制，以及运行说明中要求的数据、服务和凭据。若任务需要 Novix 专用工作区挂载或独立验证容器，请在运行器中配置这些环境。详见[运行指南](docs/running.md)。

### 4. 运行 agent 评测

配置好任务环境和模型服务凭据后，启动选定的 agent 与模型。

```bash
harbor run \
  --path "<task-directory>" \
  --agent "<agent>" \
  --model "<provider/model>"
```

下表给出占位符的示例值。该 agent 与模型组合也用于 [Harbor 的示例](https://github.com/harbor-framework/harbor)。

| 占位符 | 示例 |
|---|---|
| `<task-directory>` | `work/Cryptographic_AES-128-passed`，即解包 `AES-128` 后输出的目录 |
| `<agent>` | `claude-code` |
| `<provider/model>` | `anthropic/claude-opus-5-5` |

Harbor 按任务限制运行 agent，并在其退出后执行最终验证。

### 5. 查看评测结果

打开 job viewer，查看任务 reward、执行日志和 agent 轨迹。

```bash
harbor view ./jobs
```

任务 reward 遵循各自的原生评分约定。计算完整 RSI-Index 还需要按研究协议对各 benchmark 的分数进行归一化和汇总。

### 可选的本地检查

以下检查在仓库根目录运行，仅需 Python 3.11+ 和标准库，无需 Docker、GPU 或模型 API。

**校验任务包目录**

批量评测前，检查全部归档校验和与目录条目。预期输出：`Verified 104 task packages across 13 benchmarks.`

```bash
python3 scripts/tasks.py verify
```

**运行本地 smoke 示例**

使用简单的内置候选方案执行 OPT-01 流程：先执行一次公开检查，再对五个实例进行最终评分。该示例独立于你选择的任务，也不会启动 agent。成功时最后会输出 `OPT-01 public smoke passed`。

```bash
python3 scripts/smoke.py --full
```

<a id="add-task-package"></a>

### 添加任务包

按“任务包”一节中的核心 Harbor 目录结构准备任务，附上依赖、来源版本和适用许可证。例如，在解包目录中准备一个 AES-128 变体，并使用以下参数：

| 占位符 | 示例 |
|---|---|
| `<benchmark>` | `Frontier-Eng` |
| `<task-title>` | `AES-128 Variant`，作为新任务名称 |
| `<source-directory>` | `./work/Cryptographic_AES-128-passed`，先在该目录中准备好你的变体 |

登记干净的源目录，并在发起 pull request 前校验目录：

```bash
python scripts/add_package.py \
  --bench "<benchmark>" --task "<task-title>" --source "<source-directory>"
python scripts/tasks.py verify
```

使用 `--replace` 更新完整且已登记的任务包。实验输出请保留在仓库外。反馈环境配置问题时，请在 GitHub issue 中附上任务名称、命令和诊断输出。[贡献指南](docs/add-benchmark.md)介绍了打包和资产约定。

<a id="task-packages"></a>

## 📦 任务包

全部 **104 个任务包**统一登记在 `manifests/packages.json`。浏览下方 benchmark；每个任务页面都提供其 `.tgz` 归档链接。

| Benchmark | 任务数 | 领域 |
|---|---:|---|
| [Terminal-Bench 2.1](tasks/general-long-horizon-tasks/Terminal-Bench%202.1/) | 10 | General Long-Horizon Tasks |
| [RSI-Exam](tasks/general-long-horizon-tasks/RSI-Exam/) | 10 | General Long-Horizon Tasks |
| [OPT-Bench](tasks/ai-for-engineering/OPT-Bench/) | 10 | AI for Engineering |
| [Frontier-Eng](tasks/ai-for-engineering/Frontier-Eng/) | 6 | AI for Engineering |
| [Terminal-Bench-Science](tasks/ai-for-science/Terminal-Bench-Science/) | 8 | AI for Science |
| [ASI-Bench](tasks/ai-for-science/ASI-Bench/) | 10 | AI for Science |
| [NatureBench](tasks/ai-for-science/NatureBench/) | 7 | AI for Science |
| [PaperBench](tasks/ai-for-ai-research/PaperBench/) | 5 | AI for AI Research |
| [PostTrainBench](tasks/ai-for-ai-research/PostTrainBench/) | 8 | AI for AI Research |
| [MLS-Bench](tasks/ai-for-ai-research/MLS-Bench/) | 5 | AI for AI Research |
| [KernelBench-Verified](tasks/ai-for-ai-infrastructure/KernelBench-Verified/) | 10 | AI for AI Infrastructure |
| [FlashInfer-Bench](tasks/ai-for-ai-infrastructure/FlashInfer-Bench/) | 5 | AI for AI Infrastructure |
| [KernelGenBench](tasks/ai-for-ai-infrastructure/KernelGenBench/) | 10 | AI for AI Infrastructure |

每个任务包采用以下核心 Harbor 目录结构：

```text
task/
├── instruction.md          # Objective, constraints, and submission contract
├── task.toml               # Resources and execution limits
├── environment/
│   └── Dockerfile          # Task environment
└── tests/
    └── test.sh             # Verification entry point
```

任务包还可能包含参考解、运行说明、许可证、来源记录，以及列出外部文件的 `assets.lock.json`。请遵循各任务包的提交和验证约定；适配后的任务 reward 可能不同于上游官方排行榜分数。

<a id="repository-structure"></a>

## 🗂️ 仓库结构

| 位置 | 内容 |
|---|---|
| `tasks/` | 任务包。按领域 → benchmark → 任务包组织，同时包含各 benchmark 的专用说明。 |
| `manifests/packages.json` | 统一任务包目录、校验和与来源记录 |
| `manifests/taxonomy.json` | 五类能力领域的 benchmark 分类与研究资源配置 |
| `scripts/` | 任务包查询、校验、解包、登记，以及本地 smoke check |
| `docs/` | 运行要求、贡献指南和 benchmark 评分说明 |
| `assets/` | 总览图、工作流图、图标和徽章 |
| `licenses/` | 上游许可证文本与声明 |

<a id="citation"></a>

## 📚 引用

如果在研究中使用这些任务包，请引用本软件发布：

```bibtex
@software{novix_rsi_index,
  author = {{Novix Lab}},
  title = {{RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement}},
  url = {https://github.com/Novix-Lab/RSI-Index}
}
```

<a id="license"></a>

## ⚖️ 许可与致谢

原创工具和文档采用 **Apache-2.0** 许可。Benchmark 代码、数据集、论文和模型保留各自的上游许可与访问条款。任务归档保留适用的署名和声明；`THIRD_PARTY.md` 记录来源版本与许可范围，`licenses/` 包含对应文本。引用 RSI-Index 时，也请引用你使用的上游 benchmark。
