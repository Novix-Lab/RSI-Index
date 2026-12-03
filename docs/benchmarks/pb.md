# PaperBench

Paper replication through implementation, experimentation and analysis.

**5 questions · 35 model–task mappings · 35 distinct archives.**

PaperBench weights rubric leaves into a replication score.

The selected packages depend on the PaperBench runtime image, reproduction environment and judge routing. A local runtime image tag replaces the private registry reference. Provide dataset credentials to the sandbox at runtime when required.

| Task | Study title | Upstream task | Public archive revisions |
|---|---|---|---:|
| [pinn](../../tasks/ai-for-ai-research/PaperBench/pinn) · PB-05 | PINN训练：损失景观与二阶优化 | [pinn](https://github.com/openai/frontier-evals/tree/51052cede8cc608f95bb00346635e03759013e5a/project/paperbench/data/papers/pinn) | 7 |
| [rice](../../tasks/ai-for-ai-research/PaperBench/rice) · PB-06 | 用解释缓解强化学习训练瓶颈 | [rice](https://github.com/openai/frontier-evals/tree/main/project/paperbench) | 7 |
| [adaptive-pruning](../../tasks/ai-for-ai-research/PaperBench/adaptive-pruning) · PB-08 | 预训练语言模型自适应剪枝与调优 | [adaptive-pruning](https://github.com/openai/frontier-evals/tree/main/project/paperbench) | 7 |
| [test-time-model-adaptation](../../tasks/ai-for-ai-research/PaperBench/test-time-model-adaptation) · PB-09 | 仅前向传播的测试时模型适应 | [test-time-model-adaptation](https://github.com/openai/frontier-evals/tree/main/project/paperbench) | 7 |
| [all-in-one](../../tasks/ai-for-ai-research/PaperBench/all-in-one) · PB-10 | 统一的基于模拟的统计推断 | [all-in-one](https://arxiv.org/abs/2609.24972) | 7 |

~~~bash
python scripts/tasks.py list --bench PB
python scripts/tasks.py show PB-05 --model "Opus 5.5"
~~~

[Runtime requirements](../running.md)
