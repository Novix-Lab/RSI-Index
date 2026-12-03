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

传给 `--source` 的目录里应该直接看到 `task.toml`。四个必需文件如下，题目依赖的其他代码也要保留。

~~~text
DiscoveryWorld/
├── instruction.md          给 Agent 的题面、交付物和限制
├── task.toml               Harbor 配置、研究和验证预算、计算资源
├── environment/
│   └── Dockerfile          构建解题环境，其 COPY 引用的文件也要附齐
└── tests/
    └── test.sh             评分入口，以及它所调用的验证器和依赖
~~~

如果某些数据须另行获取，可按[现有外置资产格式](running.md)提供 `assets.lock.json`。它的 `files` 数组逐个记录 `path`、`bytes`、`sha256` 和整数 `mode`，可公开下载的文件可再给固定版本的 `url`。保留适用的许可证和上游版本说明。打包器会收录源目录内所有普通文件，请事先排除令牌、私钥、私有数据和无再分发权的文件。历史运行日志或评分回执也不需要放进题包。

## 3. 在仓库根目录登记

下面以 RSI-Exam 的 DiscoveryWorld 演示路径。请替换为自己的实际源目录。

~~~shell
git switch -c add-rsi-exam
python scripts/add_package.py --bench "RSI-Exam" --task "DiscoveryWorld" --source "../incoming/DiscoveryWorld"
~~~

手里已有本仓库格式的归档时，把最后的 `--source "..."` 替换为 `--archive "../incoming/task.tgz"`。此方式保留原归档的字节。归档内每个成员都应是 `task/` 下的普通文件。已有归档如果带有显式目录条目或不同的顶层名，可把审核过的题目目录交给 `--source` 重新封装。适配层如依赖固定的解包目录名，可增加 `--extract-as "原运行要求的目录名"`。

| 路径 | 谁来填写 |
|---|---|
| `tasks/<分类>/<benchmark 全名>/<题目名>/task.tgz` | 脚本写入题包 |
| 上述分类、benchmark、题目目录下各自的 `README.md` | 脚本添加导航链接。你可以在 benchmark 页补充来源、硬件和评分方法 |
| `manifests/contributed-packages.json` | 脚本登记文件路径、完整 SHA-256、大小、文件数、外置资产数和解包目录名 |
| `THIRD_PARTY.md`、`licenses/` | 引入新上游或新许可时，由贡献者补充来源和适用的许可文件 |

每题只有一个 `task.tgz`。运行时由用户指定研究模型。相同归档重复登记不会增加一行。更新已登记的贡献题包时，同一命令加 `--replace`，Git 会保留旧版历史。一个 benchmark 有多道题时，每题执行一次。原题包清单 `manifests/packages.json` 保持不变。

## 4. 校验、试解包并推送

~~~shell
python scripts/tasks.py verify
python scripts/tasks.py list-extra
~~~

复制 `list-extra` 输出的一行完整仓库相对路径，将其作为下面命令的第一个参数。输出目录须允许创建一个新任务子目录。若存在外置资产，可加 `--asset-dir` 指向已获授权的本地文件。

~~~shell
python scripts/tasks.py unpack-extra "<上一步输出的归档路径>" --out work/check --require-assets
~~~

`verify` 会检查目录、哈希、配置语法及文件清单。要声明新题已实跑通过，还应在其声明的 CPU 或 GPU 环境里用已知候选跑这道题自己的评分器，并核对回执。仓库自带的 OPT-01 演示不能证明其他题的评分器可用。

~~~shell
git status --short
git add -- "tasks/general-long-horizon-tasks" manifests/contributed-packages.json
git diff --cached --stat
git commit -m "Add DiscoveryWorld to RSI-Exam"
git push -u origin add-rsi-exam
~~~

若本次还改了许可证或 benchmark 说明，一并暂存。推送后从该分支向 `main` 发起 PR，合并后即可在首页对应分类中找到题包。
