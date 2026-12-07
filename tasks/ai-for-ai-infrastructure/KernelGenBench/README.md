# KernelGenBench

[AI for AI Infrastructure](../) · [Study design](../../../docs/taxonomy.md)

From the repository root, register a Harbor task under KernelGenBench with its public title and source directory.

~~~shell
python scripts/add_package.py --bench "KernelGenBench" --task "<task title>" --source "../incoming/<task directory>"
~~~

[Contribution guide](../../../docs/add-benchmark.md) · [中文登记指南](../../../docs/add-benchmark.zh-CN.md)

## Additional packages

- [ATen as_strided](ATen%20as_strided/)

- [ATen bernoulli](ATen%20bernoulli/)

- [ATen cumsum](ATen%20cumsum/)

- [ATen linear](ATen%20linear/)

- [ATen matmul](ATen%20matmul/)

- [ATen sort](ATen%20sort/)

- [cuBLAS cublasDtrsmBatched](cuBLAS%20cublasDtrsmBatched/)

- [cuBLAS cublasZgemmStridedBatched](cuBLAS%20cublasZgemmStridedBatched/)

- [vLLM 13 gptq_marlin_gemm](vLLM%2013%20gptq_marlin_gemm/)

- [vLLM 13 paged_attention_v2](vLLM%2013%20paged_attention_v2/)
