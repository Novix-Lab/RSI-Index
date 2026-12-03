# PaperBench

Paper replication through implementation, experimentation and analysis.

**5 questions · one Harbor package per question.**

PaperBench weights rubric leaves into a replication score.

The selected packages depend on the PaperBench runtime image, reproduction environment and judge routing. A local runtime image tag replaces the private registry reference. Provide dataset credentials to the sandbox at runtime when required.

| Task | Study title | Upstream task |
|---|---|---|
| [Challenges in Training PINNs: A Loss Landscape Perspective](../../tasks/ai-for-ai-research/PaperBench/Challenges%20in%20Training%20PINNs%20-%20A%20Loss%20Landscape%20Perspective) · PB-05 | PINN训练：损失景观与二阶优化 | [pinn](https://github.com/openai/frontier-evals/tree/51052cede8cc608f95bb00346635e03759013e5a/project/paperbench/data/papers/pinn) |
| [RICE: Breaking Through the Training Bottlenecks of Reinforcement Learning with Explanation](../../tasks/ai-for-ai-research/PaperBench/RICE%20-%20Breaking%20Through%20the%20Training%20Bottlenecks%20of%20Reinforcement%20Learning%20with%20Explanation) · PB-06 | 用解释缓解强化学习训练瓶颈 | [rice](https://github.com/openai/frontier-evals/tree/main/project/paperbench) |
| [APT: Adaptive Pruning and Tuning Pretrained Language Models for Efficient Training and Inference](../../tasks/ai-for-ai-research/PaperBench/APT%20-%20Adaptive%20Pruning%20and%20Tuning%20Pretrained%20Language%20Models%20for%20Efficient%20Training%20and%20Inference) · PB-08 | 预训练语言模型自适应剪枝与调优 | [adaptive-pruning](https://github.com/openai/frontier-evals/tree/main/project/paperbench) |
| [Test-Time Model Adaptation with Only Forward Passes](../../tasks/ai-for-ai-research/PaperBench/Test-Time%20Model%20Adaptation%20with%20Only%20Forward%20Passes) · PB-09 | 仅前向传播的测试时模型适应 | [test-time-model-adaptation](https://github.com/openai/frontier-evals/tree/main/project/paperbench) |
| [All-in-one simulation-based inference](../../tasks/ai-for-ai-research/PaperBench/All-in-one%20simulation-based%20inference) · PB-10 | 统一的基于模拟的统计推断 | [all-in-one](https://arxiv.org/abs/2609.24972) |

~~~bash
python scripts/tasks.py list --bench PB
python scripts/tasks.py show PB-05
~~~

[Runtime requirements](../running.md)
