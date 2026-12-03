# Terminal-Bench-Science

Scientific inference, modeling and formal reasoning.

**8 questions · 56 model–task mappings · 50 distinct archives.**

The scientific tasks use a binary gate. Check the verification stage when interpreting a zero.

The new DeepSeek TBS-03 package uses the native separate-verifier environment with 8 hours of research, 4 vCPU and 16 GiB of research memory. It has no attributed run reward.

| Task | Study title | Upstream task | Public archive revisions |
|---|---|---|---:|
| [onsager-ising-lean](../../tasks/ai-for-science/Terminal-Bench-Science/onsager-ising-lean) · TBS-01 | Onsager 自由能定理形式化证明 | [onsager-ising-lean](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/formal-mathematics/onsager-ising-lean) | 7 |
| [inverse-waveguide-shape](../../tasks/ai-for-science/Terminal-Bench-Science/inverse-waveguide-shape) · TBS-02 | 光波导折射率逆问题 | [inverse-waveguide-shape](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/physical-sciences/physics/inverse-waveguide-shape) | 6 |
| [small-area-equivalence](../../tasks/ai-for-science/Terminal-Bench-Science/small-area-equivalence) · TBS-03 | 小区域调查估计与联合预测 | [small-area-equivalence](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/statistics/small-area-equivalence) | 7 |
| [navigation-sensor-calibration](../../tasks/ai-for-science/Terminal-Bench-Science/navigation-sensor-calibration) · TBS-06 | 导航传感器联合标定 | [navigation-sensor-calibration](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/engineering-sciences/electrical-engineering/navigation-sensor-calibration) | 6 |
| [koopman-mfg-id](../../tasks/ai-for-science/Terminal-Bench-Science/koopman-mfg-id) · TBS-07 | 平均场博弈系统识别与均衡预测 | [koopman-mfg-id](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/applied-mathematics/koopman-mfg-id) | 6 |
| [highdim-mediation-debiasing](../../tasks/ai-for-science/Terminal-Bench-Science/highdim-mediation-debiasing) · TBS-08 | 高维因果中介分析与去偏 | [highdim-mediation-debiasing](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/statistics/highdim-mediation-debiasing) | 6 |
| [cmb-cross-inference](../../tasks/ai-for-science/Terminal-Bench-Science/cmb-cross-inference) · TBS-09 | 宇宙微波背景偏振推断 | [cmb-cross-inference](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/physical-sciences/astronomy/cmb-cross-inference) | 6 |
| [linked-cell-suppression](../../tasks/ai-for-science/Terminal-Bench-Science/linked-cell-suppression) · TBS-10 | 关联统计表的联合单元格隐藏 | [linked-cell-suppression](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/operations-research/linked-cell-suppression) | 6 |

~~~bash
python scripts/tasks.py list --bench TBS
python scripts/tasks.py show TBS-01 --model "Opus 5.5"
~~~

[Runtime requirements](../running.md)
