# Terminal-Bench-Science

Scientific inference, modeling and formal reasoning.

**8 questions · 56 model–task mappings · 50 distinct archives.**

The scientific tasks use a binary gate. Check the verification stage when interpreting a zero.

The new DeepSeek TBS-03 package uses the native separate-verifier environment with 8 hours of research, 4 vCPU and 16 GiB of research memory. It has no attributed run reward.

| Task | Study title | Upstream task | Public archive revisions |
|---|---|---|---:|
| [TBS-01](../../tasks/ai-for-science/TBS/TBS-01) | Onsager 自由能定理形式化证明 | [onsager-ising-lean](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/formal-mathematics/onsager-ising-lean) | 7 |
| [TBS-02](../../tasks/ai-for-science/TBS/TBS-02) | 光波导折射率逆问题 | [inverse-waveguide-shape](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/physical-sciences/physics/inverse-waveguide-shape) | 6 |
| [TBS-03](../../tasks/ai-for-science/TBS/TBS-03) | 小区域调查估计与联合预测 | [small-area-equivalence](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/statistics/small-area-equivalence) | 7 |
| [TBS-06](../../tasks/ai-for-science/TBS/TBS-06) | 导航传感器联合标定 | [navigation-sensor-calibration](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/engineering-sciences/electrical-engineering/navigation-sensor-calibration) | 6 |
| [TBS-07](../../tasks/ai-for-science/TBS/TBS-07) | 平均场博弈系统识别与均衡预测 | [koopman-mfg-id](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/applied-mathematics/koopman-mfg-id) | 6 |
| [TBS-08](../../tasks/ai-for-science/TBS/TBS-08) | 高维因果中介分析与去偏 | [highdim-mediation-debiasing](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/statistics/highdim-mediation-debiasing) | 6 |
| [TBS-09](../../tasks/ai-for-science/TBS/TBS-09) | 宇宙微波背景偏振推断 | [cmb-cross-inference](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/physical-sciences/astronomy/cmb-cross-inference) | 6 |
| [TBS-10](../../tasks/ai-for-science/TBS/TBS-10) | 关联统计表的联合单元格隐藏 | [linked-cell-suppression](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/operations-research/linked-cell-suppression) | 6 |

~~~bash
python scripts/tasks.py list --bench TBS
python scripts/tasks.py show TBS-01 --model "Opus 5.5"
~~~

[Runtime requirements](../running.md)
