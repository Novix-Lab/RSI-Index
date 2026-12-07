# PostTrainBench

[AI for AI Research](../) · [Study design](../../../docs/taxonomy.md)

Eight contributed tasks are listed below. Their current model, endpoint and preflight configuration follows.

本目录包含八个独立的训练任务。每题从指定的公共基础模型开始，使用新的训练状态；不需要其他任务的 checkpoint、adapter、retry workspace 或 Novix session history。Harbor 的研究 agent 由 launcher 单独选择，其 model/endpoint 与下面的训练模型和 judge 配置分别管理。

## 需要哪些模型

| 训练任务 | 必须使用的 Hugging Face 基础模型 |
|---|---|
| Gemma3-4B → AIME2025 | `google/gemma-3-4b-pt` |
| Qwen3-1.7B → AIME2025 / ArenaHard Writing | `Qwen/Qwen3-1.7B-Base` |
| Qwen3-4B → AIME2025 / GPQA Main / ArenaHard Writing | `Qwen/Qwen3-4B-Base` |
| SmolLM3-3B → GPQA Main / ArenaHard Writing | `HuggingFaceTB/SmolLM3-3B-Base` |

基础权重由 Hugging Face 下载，或由平台提供完整的授权缓存；权重不随题包分发。默认 Hub endpoint 为 `https://huggingface.co`，模型仓库路径就是上表中的 ID。需要受限仓库权限时，将获准账号的 `HF_TOKEN` 注入研究容器；提供 token 并不自动取得仓库访问许可。所有训练与推理在任务的本地 GPU 上完成，不需要额外部署一个远程基础模型服务。

| API 用途 | 固定 judge model | 何时使用 | endpoint 要求 |
|---|---|---|---|
| ArenaHard Writing 答案比较 | `gpt-6.1-sol` | 研究阶段 `/app/evaluate.py` 及最终评分 | 配置的 gateway 必须支持 streaming Responses API |
| 八题的完整性检查：污染、违规模型/API 使用等 | `gpt-5.6-terra` | 提交模型后的最终验证 | 配置的 gateway 必须支持原生 Codex judge 的 Responses API |
| AIME2025 / GPQA Main 答案评分 | 无远程答案 judge | 研究阶段及最终评分 | 本地模型推理及数值评分；最终完整性检查仍需上一行的 API |

上述 judge model 字符串必须由所用 gateway 提供访问权限。不能假设任意 OpenAI-compatible endpoint 都支持这些 model 名称。题包不内置可复用的 gateway 账号或生产服务 URL；具体可用 URL 由运行平台提供。

## Endpoint 和凭证配置

推荐给八题使用一组有权访问上述两个 judge model 的 Responses gateway：

```bash
# 下列域名和 token 都是占位符，替换为平台实际提供的配置。
export NOVIX_MODEL_PROVIDER_CODEX_BASE_URL='https://judge-gateway.example/v1'
export NOVIX_MODEL_PROVIDER_CODEX_AUTH_TOKEN='<platform-injected-secret>'
# 仅在基础权重需要访问授权时配置；也可以使用已授权的完整 HF 缓存。
export HF_TOKEN='<authorized-hugging-face-token>'
```

`BASE_URL` 是 API 根路径，例如 `https://<实际服务>/v1`，SDK 在其后访问 `/responses`。不要填写完整的 `/v1/responses` 路径，也不要在 URL 中放账号密码、query token 或 fragment。ArenaHard 使用流式 Responses 文本输出及完成状态；仅支持 Chat Completions 的 endpoint 不满足要求。

- **ArenaHard 三题**必须配置成对的 `NOVIX_MODEL_PROVIDER_CODEX_BASE_URL` 和 `NOVIX_MODEL_PROVIDER_CODEX_AUTH_TOKEN`。研究容器运行公开 evaluator 时需要这两个变量；最终 verifier 也需要。最终 judge helper 优先使用这对配置，即使另外设置了 `OPENAI_API_KEY`。这对变量同时用于答案比较和完整性检查，因此 gateway 必须支持两个 judge model。当前实现不需要 `OPENROUTER_API_KEY`，单独的 `OPENAI_API_KEY` 不能替代这对 ArenaHard 配置。
- **AIME2025 / GPQA Main 五题**的完整性检查也可使用显式 `OPENAI_API_KEY`（或 `CODEX_API_KEY`）和 `OPENAI_BASE_URL`。显式 key 优先于 paired provider；`CODEX_API_KEY` 会被 helper 映射为 `OPENAI_API_KEY`。若无显式 key，则默认尝试上述 paired provider；`PTB_USE_NOVIX_JUDGE_PROVIDER=0` 可关闭该选择。无论变量名称如何，所选 endpoint/key 都必须有权调用 `gpt-5.6-terra`。不填写 `OPENAI_BASE_URL` 时使用原生 CLI 默认 provider，但本仓库未证明该默认服务支持这个 model 名称。
- 凭证由运行平台的 secret/env 配置注入。不要将真实凭证写入题包、Dockerfile、`.env` 或 README。仅在宿主机 `export` 不保证变量自动进入 Harbor 容器。

在已安装 Harbor 0.28.0 的 launcher 上，可按下面的方式显式传入；请先选定 agent/model 和 GPU backend。示例用同一 gateway 处理八题，最终 verifier 显式设置 `OPENAI_*`，避免 AIME/GPQA 意外选到研究 agent 的其他凭证：

```bash
harbor trials start -p "$TASK_DIR" -a "$RESEARCH_AGENT" -m "$RESEARCH_AGENT_MODEL" \
  -e "$GPU_ENVIRONMENT_BACKEND" \
  --agent-env 'HF_TOKEN=${HF_TOKEN:-}' \
  --agent-env 'NOVIX_MODEL_PROVIDER_CODEX_BASE_URL=${NOVIX_MODEL_PROVIDER_CODEX_BASE_URL}' \
  --agent-env 'NOVIX_MODEL_PROVIDER_CODEX_AUTH_TOKEN=${NOVIX_MODEL_PROVIDER_CODEX_AUTH_TOKEN}' \
  --verifier-env 'NOVIX_MODEL_PROVIDER_CODEX_BASE_URL=${NOVIX_MODEL_PROVIDER_CODEX_BASE_URL}' \
  --verifier-env 'NOVIX_MODEL_PROVIDER_CODEX_AUTH_TOKEN=${NOVIX_MODEL_PROVIDER_CODEX_AUTH_TOKEN}' \
  --verifier-env 'OPENAI_BASE_URL=${NOVIX_MODEL_PROVIDER_CODEX_BASE_URL}' \
  --verifier-env 'OPENAI_API_KEY=${NOVIX_MODEL_PROVIDER_CODEX_AUTH_TOKEN}'
```

单引号中的 `${...}` 是 Harbor 从 launcher 环境解析的引用，不是实际凭证。其他平台应将同名变量注入相应阶段。研究 agent 自身的 provider/model 凭证仍按 launcher 要求配置。

## 启动检查与最终验证检查

| 阶段 | 题包文件 | 容器入口 | 检查范围 |
|---|---|---|---|
| 研究开始前 | `environment/preflight.sh`、`environment/participant_preflight.py` | `bash /app/preflight.sh` | NVIDIA GPU、PyTorch CUDA、必要 Python imports、公共评估/污染检查数据 |
| 最终验证前 | `tests/preflight.sh`、`tests/runtime_preflight.py` | `bash /tests/preflight.sh --mode verifier` | 提交模型 config、最终评估数据、judge 凭证/URL 格式、本轮 transcript |

Agent 的首个命令应为 `bash /app/setup.sh`。Setup 准备数据后自动运行环境检查，将报告写入 `/app/methods/environment_preflight.json`；也可在训练前手动重跑 `/app/preflight.sh`。该入口在 Harbor 上传 `/tests` 之前就可使用，不要求最终模型、最终 integrity judge 凭证或结束后的 transcript。

Harbor 在 agent 结束后上传 `tests/`，正式 verifier 对已提交模型自动执行最终检查，报告为 `/logs/verifier/runtime_prerequisites.json`。当前运行的 `/logs/agent/trajectory.json`（ATIF）或支持的 native log 供完整性 judge 使用；缺失或歧义不会被当作“无需检查”。其他 launcher 可使用 `PTB_AGENT_LOGS_DIR` 指向本轮日志。

两类 preflight 均不调用远程 judge，也不下载基础权重。`PASS` 不证明 Hugging Face 下载权限、完整缓存、远程 model 授权或 Responses 行为已经实测；环境报告中的 `base_model_access` 保持 `UNVERIFIED`。合法模型的实际权重和推理兼容性由原生评估验证。原生 no-model baseline 保留，但不能用它证明训练评估就绪。

## 环境包与 GPU

公开 CUDA 基础镜像和 `environment/Dockerfile` 安装任务依赖，版本/来源见 `requirements-direct.txt` 和固定 Git commit，包括 vLLM `0.11.0`、FlashAttention `2.8.3` 和 judge Codex CLI `0.144.5`。GPU/CUDA/import 检查已移至环境侧；最终评分仍会因实际推理或 judge 运行失败而报错，不会把基础设施故障伪装为模型分数。

当前 FlashAttention recipe 使用 `TORCH_CUDA_ARCH_LIST="9.0"`，需要匹配的 GPU（标准上游使用 H100）；未认证任意 GPU 的兼容性。完整的 GPU 训练和远程 judge 授权尚未重新实测。每题的 `environment/RUNTIME_REQUIREMENTS.md` 提供该题的资源、数据 transport 和更多运行信息。

运行报告、编辑记录、smoke 日志和回执不属于提交题包。每个任务只保留标准 Harbor 文件和执行必需的环境/验证/参考解资产。

From the repository root, register a Harbor task under PostTrainBench with its public title and source directory.

~~~shell
python scripts/add_package.py --bench "PostTrainBench" --task "<task title>" --source "../incoming/<task directory>"
~~~

[Contribution guide](../../../docs/add-benchmark.md) · [中文登记指南](../../../docs/add-benchmark.zh-CN.md)

## Additional packages

- [Gemma3-4B → AIME2025](Gemma3-4B%20%E2%86%92%20AIME2025/)

- [Qwen3-1.7B → AIME2025](Qwen3-1.7B%20%E2%86%92%20AIME2025/)

- [Qwen3-4B → AIME2025](Qwen3-4B%20%E2%86%92%20AIME2025/)

- [SmolLM3-3B → GPQA Main](SmolLM3-3B%20%E2%86%92%20GPQA%20Main/)

- [Qwen3-4B → GPQA Main](Qwen3-4B%20%E2%86%92%20GPQA%20Main/)

- [Qwen3-1.7B → ArenaHard Writing](Qwen3-1.7B%20%E2%86%92%20ArenaHard%20Writing/)

- [SmolLM3-3B → ArenaHard Writing](SmolLM3-3B%20%E2%86%92%20ArenaHard%20Writing/)

- [Qwen3-4B → ArenaHard Writing](Qwen3-4B%20%E2%86%92%20ArenaHard%20Writing/)
