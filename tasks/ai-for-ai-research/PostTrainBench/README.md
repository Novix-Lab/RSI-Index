# PostTrainBench

[AI for AI Research](../) · [Study design](../../../docs/taxonomy.md)

Eight contributed post-training tasks are available below. The three ArenaHard
Writing tasks use `gpt-6.1-sol` through the paired Responses provider; the
separate native integrity judges retain `gpt-5.6-terra`. AIME2025 and GPQA answer
scoring is numerical. Each archive includes runtime prerequisites and local
preflight checks for the supported Novix trace handoff and judge configuration.
See [runtime requirements](../../../docs/running.md#contributed-harbor-bundles)
and [upstream credits](../../../THIRD_PARTY.md).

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
