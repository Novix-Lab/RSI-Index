# Terminal-Bench-Science

Scientific inference, modeling and formal reasoning.

**8 questions · one Harbor package per question.**

The scientific tasks use a binary gate. Check the verification stage when interpreting a zero.

| Task | Study title | Upstream task |
|---|---|---|
| [Formalize Onsager’s Free Energy for the Two-Dimensional Ising Model in Lean](../../tasks/ai-for-science/Terminal-Bench-Science/Formalize%20Onsager%E2%80%99s%20Free%20Energy%20for%20the%20Two-Dimensional%20Ising%20Model%20in%20Lean) · TBS-01 | Onsager 自由能定理形式化证明 | [onsager-ising-lean](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/formal-mathematics/onsager-ising-lean) |
| [Recover the Axial Refractive-Index Profile of an Optical Waveguide](../../tasks/ai-for-science/Terminal-Bench-Science/Recover%20the%20Axial%20Refractive-Index%20Profile%20of%20an%20Optical%20Waveguide) · TBS-02 | 光波导折射率逆问题 | [inverse-waveguide-shape](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/physical-sciences/physics/inverse-waveguide-shape) |
| [Small-Area Survey Estimation and Joint Prediction](../../tasks/ai-for-science/Terminal-Bench-Science/Small-Area%20Survey%20Estimation%20and%20Joint%20Prediction) · TBS-03 | 小区域调查估计与联合预测 | [small-area-equivalence](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/statistics/small-area-equivalence) |
| [Off-Road Navigation Sensor Calibration and Trajectory Estimation](../../tasks/ai-for-science/Terminal-Bench-Science/Off-Road%20Navigation%20Sensor%20Calibration%20and%20Trajectory%20Estimation) · TBS-06 | 导航传感器联合标定 | [navigation-sensor-calibration](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/engineering-sciences/electrical-engineering/navigation-sensor-calibration) |
| [Koopman Mean Field Game Identification and Equilibrium Prediction](../../tasks/ai-for-science/Terminal-Bench-Science/Koopman%20Mean%20Field%20Game%20Identification%20and%20Equilibrium%20Prediction) · TBS-07 | 平均场博弈系统识别与均衡预测 | [koopman-mfg-id](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/applied-mathematics/koopman-mfg-id) |
| [High-Dimensional Causal Mediation and Debiasing](../../tasks/ai-for-science/Terminal-Bench-Science/High-Dimensional%20Causal%20Mediation%20and%20Debiasing) · TBS-08 | 高维因果中介分析与去偏 | [highdim-mediation-debiasing](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/statistics/highdim-mediation-debiasing) |
| [Multifrequency Cosmic Microwave Background Polarization Inference](../../tasks/ai-for-science/Terminal-Bench-Science/Multifrequency%20Cosmic%20Microwave%20Background%20Polarization%20Inference) · TBS-09 | 宇宙微波背景偏振推断 | [cmb-cross-inference](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/physical-sciences/astronomy/cmb-cross-inference) |
| [Complementary Cell Suppression Across Linked Statistical Tables](../../tasks/ai-for-science/Terminal-Bench-Science/Complementary%20Cell%20Suppression%20Across%20Linked%20Statistical%20Tables) · TBS-10 | 关联统计表的联合单元格隐藏 | [linked-cell-suppression](https://github.com/harbor-framework/terminal-bench-science/tree/v0.1.0/tasks/mathematical-sciences/operations-research/linked-cell-suppression) |

~~~bash
python scripts/tasks.py list --bench TBS
python scripts/tasks.py show TBS-01
~~~

[Runtime requirements](../running.md)
