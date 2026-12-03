# KernelBench-Verified

GPU kernel correctness and verified implementation.

**10 questions · 70 model–task mappings · 67 distinct archives.**

The verifier returns a binary reward for each task.

GPU execution requires the expected CUDA environment. Developer-machine packages can require the original verifier mounted read-only at /opt/kernel_bench_verified.

| Task | Study title | Upstream task | Public archive revisions |
|---|---|---|---:|
| [GEMM Divide Sum and Scale](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/GEMM%20Divide%20Sum%20and%20Scale) · KBV-01 | GEMM、除法、求和与缩放 | [L2 #14](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/14_Gemm_Divide_Sum_Scaling.py) | 7 |
| [Cross Entropy Loss](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Cross%20Entropy%20Loss) · KBV-02 | 交叉熵损失 | [L1 #95](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/95_CrossEntropyLoss.py) | 6 |
| [Dilated Conv2D with Asymmetric Kernel and Padding](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Dilated%20Conv2D%20with%20Asymmetric%20Kernel%20and%20Padding) · KBV-03 | 带膨胀与填充的非方形核二维卷积 | [L1 #80](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/80_conv_standard_2D_square_input_asymmetric_kernel___dilated____padded__.py) | 6 |
| [Transposed Conv1D](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Transposed%20Conv1D) · KBV-04 | 一维转置卷积 | [L1 #64](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/64_conv_transposed_1D.py) | 6 |
| [Conv2D with Asymmetric Input and Square Kernel](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Conv2D%20with%20Asymmetric%20Input%20and%20Square%20Kernel) · KBV-05 | 非方形输入上的方形核二维卷积 | [L1 #55](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/55_conv_standard_2D__asymmetric_input__square_kernel.py) | 7 |
| [Matrix Multiplication with Both Operands Transposed](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Matrix%20Multiplication%20with%20Both%20Operands%20Transposed) · KBV-06 | 两个操作数均转置的矩阵乘法 | [L1 #18](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/18_Matmul_with_transposed_both.py) | 7 |
| [Dilated Transposed Conv1D](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Dilated%20Transposed%20Conv1D) · KBV-07 | 一维膨胀转置卷积 | [L1 #74](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/74_conv_transposed_1D_dilated.py) | 7 |
| [GEMM Multiply and LeakyReLU](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/GEMM%20Multiply%20and%20LeakyReLU) · KBV-08 | GEMM、乘法与 LeakyReLU | [L2 #12](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/12_Gemm_Multiply_LeakyReLU.py) | 7 |
| [GEMM ReLU and Divide](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/GEMM%20ReLU%20and%20Divide) · KBV-09 | GEMM、ReLU 与除法 | [L2 #63](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/63_Gemm_ReLU_Divide.py) | 7 |
| [Matrix Multiplication Divide and GELU](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Matrix%20Multiplication%20Divide%20and%20GELU) · KBV-10 | 矩阵乘法、除法与 GELU | [L2 #86](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/86_Matmul_Divide_GELU.py) | 7 |

~~~bash
python scripts/tasks.py list --bench KBV
python scripts/tasks.py show KBV-01 --model "Opus 5.5"
~~~

[Runtime requirements](../running.md)
