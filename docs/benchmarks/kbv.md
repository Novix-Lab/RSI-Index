# KernelBench-Verified

GPU kernel correctness and verified implementation.

**10 questions · 70 model–task mappings · 67 distinct archives.**

The verifier returns a binary reward for each task.

GPU execution requires the expected CUDA environment. Developer-machine packages can require the original verifier mounted read-only at /opt/kernel_bench_verified.

| Task | Study title | Upstream task | Public archive revisions |
|---|---|---|---:|
| [KBV-01](../../tasks/ai-for-ai-infrastructure/KBV/KBV-01) | GEMM、除法、求和与缩放 | [L2 #14](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/14_Gemm_Divide_Sum_Scaling.py) | 7 |
| [KBV-02](../../tasks/ai-for-ai-infrastructure/KBV/KBV-02) | 交叉熵损失 | [L1 #95](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/95_CrossEntropyLoss.py) | 6 |
| [KBV-03](../../tasks/ai-for-ai-infrastructure/KBV/KBV-03) | 带膨胀与填充的非方形核二维卷积 | [L1 #80](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/80_conv_standard_2D_square_input_asymmetric_kernel___dilated____padded__.py) | 6 |
| [KBV-04](../../tasks/ai-for-ai-infrastructure/KBV/KBV-04) | 一维转置卷积 | [L1 #64](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/64_conv_transposed_1D.py) | 6 |
| [KBV-05](../../tasks/ai-for-ai-infrastructure/KBV/KBV-05) | 非方形输入上的方形核二维卷积 | [L1 #55](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/55_conv_standard_2D__asymmetric_input__square_kernel.py) | 7 |
| [KBV-06](../../tasks/ai-for-ai-infrastructure/KBV/KBV-06) | 两个操作数均转置的矩阵乘法 | [L1 #18](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/18_Matmul_with_transposed_both.py) | 7 |
| [KBV-07](../../tasks/ai-for-ai-infrastructure/KBV/KBV-07) | 一维膨胀转置卷积 | [L1 #74](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/74_conv_transposed_1D_dilated.py) | 7 |
| [KBV-08](../../tasks/ai-for-ai-infrastructure/KBV/KBV-08) | GEMM、乘法与 LeakyReLU | [L2 #12](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/12_Gemm_Multiply_LeakyReLU.py) | 7 |
| [KBV-09](../../tasks/ai-for-ai-infrastructure/KBV/KBV-09) | GEMM、ReLU 与除法 | [L2 #63](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/63_Gemm_ReLU_Divide.py) | 7 |
| [KBV-10](../../tasks/ai-for-ai-infrastructure/KBV/KBV-10) | 矩阵乘法、除法与 GELU | [L2 #86](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/86_Matmul_Divide_GELU.py) | 7 |

~~~bash
python scripts/tasks.py list --bench KBV
python scripts/tasks.py show KBV-01 --model "Opus 5.5"
~~~

[Runtime requirements](../running.md)
