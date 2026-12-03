# OPT-Bench

Combinatorial search and tabular prediction.

**10 questions · 70 model–task mappings · 70 distinct archives.**

OPT-01 through OPT-05 use the adapter normalization of the original combinatorial validator. OPT-06 through OPT-10 retain task-specific metrics, splits and directions. SMAPE and RMSE are minimized.

Prediction tasks may require separately supplied data and held-out targets. Developer-machine ML runs used a private validation mount at /opt-ml-private.

| Task | Study title | Upstream task | Public archive revisions |
|---|---|---|---:|
| [Maximum Clique](../../tasks/ai-for-engineering/OPT-Bench/Maximum%20Clique) · OPT-01 | 最大团 | [maximum_clique_problem](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [Set Cover](../../tasks/ai-for-engineering/OPT-Bench/Set%20Cover) · OPT-02 | 集合覆盖 | [set-cover](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [Traveling Salesman Problem](../../tasks/ai-for-engineering/OPT-Bench/Traveling%20Salesman%20Problem) · OPT-03 | 旅行商问题 | [TSP](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [Graph Coloring](../../tasks/ai-for-engineering/OPT-Bench/Graph%20Coloring) · OPT-04 | 图着色 | [GCP-D](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [Hamiltonian Cycle](../../tasks/ai-for-engineering/OPT-Bench/Hamiltonian%20Cycle) · OPT-05 | 尽可能长的合法闭合回路 | [hamiltonian-cycle](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [Predict Future Sales](../../tasks/ai-for-engineering/OPT-Bench/Predict%20Future%20Sales) · OPT-06 | 商店商品销量预测 | [competitive-data-science-predict-future-sales](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [Telstra Network Disruptions](../../tasks/ai-for-engineering/OPT-Bench/Telstra%20Network%20Disruptions) · OPT-07 | 通信网络故障严重程度预测 | [telstra-recruiting-network](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [Book Sales Forecasting](../../tasks/ai-for-engineering/OPT-Bench/Book%20Sales%20Forecasting) · OPT-08 | 图书销量预测 | [tabular-playground-series-sep-2022](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [Air Pollution Prediction](../../tasks/ai-for-engineering/OPT-Bench/Air%20Pollution%20Prediction) · OPT-09 | 城市空气污染预测 | [tabular-playground-series-jul-2021](https://huggingface.co/datasets/OPT-Bench/OPT-Bench) | 7 |
| [Sentiment Analysis on Movie Reviews](../../tasks/ai-for-engineering/OPT-Bench/Sentiment%20Analysis%20on%20Movie%20Reviews) · OPT-10 | 影评情感分类 | [sentiment-analysis-on-movie-reviews](https://scalingintelligence.stanford.edu/kernelbenchverifiedleaderboard/) | 7 |

~~~bash
python scripts/tasks.py list --bench OPT
python scripts/tasks.py show OPT-01 --model "Opus 5.5"
~~~

[Runtime requirements](../running.md)
