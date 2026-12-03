# 把新的 Harbor 题包加入仓库

本指南用于向五个能力分类添加题包。只提交题包；运行日志、成绩表和评分回执请保留在仓库外。脚本只写本地文件，执行 Git 推送后 GitHub 才会更新。

## 1. 选分类和文件夹名

| 新题包所属领域 | `--category` 的值 | 已登记的 benchmark（`--bench` 的值） |
|---|---|---|
| 通用长程任务 | `general-long-horizon-tasks` | [Terminal-Bench 2.1](../tasks/general-long-horizon-tasks/Terminal-Bench%202.1/)、[RSI-Exam](../tasks/general-long-horizon-tasks/RSI-Exam/) |
| 工程 | `ai-for-engineering` | [OPT-Bench](../tasks/ai-for-engineering/OPT-Bench/)、[Frontier-Eng](../tasks/ai-for-engineering/Frontier-Eng/) |
| 科学研究 | `ai-for-science` | [Terminal-Bench-Science](../tasks/ai-for-science/Terminal-Bench-Science/)、[ASI-Bench](../tasks/ai-for-science/ASI-Bench/)、[NatureBench](../tasks/ai-for-science/NatureBench/) |
| AI 研究 | `ai-for-ai-research` | [PaperBench](../tasks/ai-for-ai-research/PaperBench/)、[PostTrainBench](../tasks/ai-for-ai-research/PostTrainBench/)、[MLS-Bench](../tasks/ai-for-ai-research/MLS-Bench/) |
| AI 基础设施 | `ai-for-ai-infrastructure` | [KernelGenBench](../tasks/ai-for-ai-infrastructure/KernelGenBench/)、[KernelBench-Verified](../tasks/ai-for-ai-infrastructure/KernelBench-Verified/)、[FlashInfer-Bench](../tasks/ai-for-ai-infrastructure/FlashInfer-Bench/) |

已列入[研究设计](../manifests/taxonomy.json)的 13 个 benchmark 都已有目录。用 `--bench` 指定名称，脚本会自动找到所属分类。首次添加清单之外的 benchmark 时，另填 `--category`。题目文件夹用公开题目名，例如 `DiscoveryWorld`。新 benchmark 也可以挂在现有五类下。只添加题包不用调整原研究设计。

## 2. 准备一份干净的题目目录

传给 `--source` 的目录里应该直接看到 `task.toml`。下面列出四个必需文件，以及可选的参考解目录。题目依赖的其他代码也要保留。

~~~text
DiscoveryWorld/
├── instruction.md          给 Agent 的题面、交付物和限制
├── task.toml               Harbor 配置、研究和验证预算、计算资源
├── environment/
│   └── Dockerfile          构建解题环境，其 COPY 引用的文件也要附齐
├── tests/
│   └── test.sh             评分入口，以及它所调用的验证器和依赖
└── solution/               可选。没有参考解时可省略整个目录
    └── solve.sh            供 Harbor 的 Oracle agent 运行参考解（Linux）
~~~

如果某些数据须另行获取，可按[现有外置资产格式](running.md)提供 `assets.lock.json`。它的 `files` 数组逐个记录 `path`、`bytes`、`sha256` 和整数 `mode`，可公开下载的文件可再给固定版本的 `url`。保留适用的许可证和上游版本说明。打包器会收录源目录内所有普通文件，请事先排除令牌、私钥、私有数据和无再分发权的文件。历史运行日志或评分回执也不需要放进题包。

## 3. 登记并提交题包

在仓库根目录操作。下面以 RSI-Exam 的 DiscoveryWorld 为例，把 benchmark、题名和源目录换成自己的即可。同一批有多道题，就在 `git add` 之前每题执行一次 Python 登记命令。

~~~shell
git switch -c add-rsi-exam
python scripts/add_package.py --bench "RSI-Exam" --task "DiscoveryWorld" --source "../incoming/DiscoveryWorld"
git add -- tasks/ manifests/contributed-packages.json
git commit -m "Add DiscoveryWorld to RSI-Exam"
git push -u origin HEAD
~~~

推送后，在 GitHub 向 `main` 发起一个 PR 即可。登记脚本会生成题包、更新目录链接，并把 SHA-256 写入 `manifests/contributed-packages.json`。CI 自动校验题包结构和哈希。

已有符合仓库格式的 `.tgz` 时，可把 `--source` 换成 `--archive "../incoming/task.tgz"`。更新已登记的贡献题包时加 `--replace`。若引入新的第三方来源或许可证，将对应说明和许可文件一并提交。
