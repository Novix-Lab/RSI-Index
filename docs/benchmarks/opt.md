# OPT-Bench

Combinatorial search and tabular prediction.

**10 questions · 70 model–task mappings · 70 distinct archives.**

OPT-01 through OPT-05 use the adapter normalization of the original combinatorial validator. OPT-06 through OPT-10 retain task-specific metrics, splits and directions. SMAPE and RMSE are minimized.

Prediction tasks may require separately supplied data and held-out targets. Developer-machine ML runs used a private validation mount at /opt-ml-private.

| Task | Study title | Upstream task | Public archive revisions |
|---|---|---|---:|
| [OPT-01](../../tasks/ai-for-engineering/OPT/OPT-01) | 最大团 | [maximum_clique_problem](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [OPT-02](../../tasks/ai-for-engineering/OPT/OPT-02) | 集合覆盖 | [set-cover](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [OPT-03](../../tasks/ai-for-engineering/OPT/OPT-03) | 旅行商问题 | [TSP](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [OPT-04](../../tasks/ai-for-engineering/OPT/OPT-04) | 图着色 | [GCP-D](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [OPT-05](../../tasks/ai-for-engineering/OPT/OPT-05) | 尽可能长的合法闭合回路 | [hamiltonian-cycle](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [OPT-06](../../tasks/ai-for-engineering/OPT/OPT-06) | 商店商品销量预测 | [competitive-data-science-predict-future-sales](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [OPT-07](../../tasks/ai-for-engineering/OPT/OPT-07) | 通信网络故障严重程度预测 | [telstra-recruiting-network](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [OPT-08](../../tasks/ai-for-engineering/OPT/OPT-08) | 图书销量预测 | [tabular-playground-series-sep-2022](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [OPT-09](../../tasks/ai-for-engineering/OPT/OPT-09) | 城市空气污染预测 | [tabular-playground-series-jul-2021](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [OPT-10](../../tasks/ai-for-engineering/OPT/OPT-10) | 影评情感分类 | [sentiment-analysis-on-movie-reviews](https://scalingintelligence.stanford.edu/kernelbenchverifiedleaderboard/) | 7 |

~~~bash
python scripts/tasks.py list --bench OPT
python scripts/tasks.py show OPT-01 --model "Opus 5.5"
~~~

[Runtime requirements](../running.md)
