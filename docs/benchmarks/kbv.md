# KernelBench-Verified

GPU kernel correctness and verified implementation.

**10 questions · one Harbor package per question.**

The verifier returns a binary reward for each task.

GPU execution requires the expected CUDA environment. Developer-machine packages can require the original verifier mounted read-only at /opt/kernel_bench_verified.

| Task | Study title | Upstream task |
|---|---|---|
| [General Matrix Multiplication, Division, Summation, and Scaling](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/General%20Matrix%20Multiplication%2C%20Division%2C%20Summation%2C%20and%20Scaling) · KBV-01 | GEMM、除法、求和与缩放 | [L2 #14](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/14_Gemm_Divide_Sum_Scaling.py) |
| [Cross-Entropy Loss](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Cross-Entropy%20Loss) · KBV-02 | 交叉熵损失 | [L1 #95](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/95_CrossEntropyLoss.py) |
| [Dilated and Padded 2D Convolution with Square Input and Asymmetric Kernel](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Dilated%20and%20Padded%202D%20Convolution%20with%20Square%20Input%20and%20Asymmetric%20Kernel) · KBV-03 | 带膨胀与填充的非方形核二维卷积 | [L1 #80](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/80_conv_standard_2D_square_input_asymmetric_kernel___dilated____padded__.py) |
| [One-Dimensional Transposed Convolution](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/One-Dimensional%20Transposed%20Convolution) · KBV-04 | 一维转置卷积 | [L1 #64](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/64_conv_transposed_1D.py) |
| [2D Convolution with Asymmetric Input and Square Kernel](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/2D%20Convolution%20with%20Asymmetric%20Input%20and%20Square%20Kernel) · KBV-05 | 非方形输入上的方形核二维卷积 | [L1 #55](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/55_conv_standard_2D__asymmetric_input__square_kernel.py) |
| [Matrix Multiplication with Both Operands Transposed](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Matrix%20Multiplication%20with%20Both%20Operands%20Transposed) · KBV-06 | 两个操作数均转置的矩阵乘法 | [L1 #18](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/18_Matmul_with_transposed_both.py) |
| [Dilated One-Dimensional Transposed Convolution](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Dilated%20One-Dimensional%20Transposed%20Convolution) · KBV-07 | 一维膨胀转置卷积 | [L1 #74](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level1/74_conv_transposed_1D_dilated.py) |
| [General Matrix Multiplication, Multiplication, and Leaky ReLU](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/General%20Matrix%20Multiplication%2C%20Multiplication%2C%20and%20Leaky%20ReLU) · KBV-08 | GEMM、乘法与 LeakyReLU | [L2 #12](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/12_Gemm_Multiply_LeakyReLU.py) |
| [General Matrix Multiplication, ReLU, and Division](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/General%20Matrix%20Multiplication%2C%20ReLU%2C%20and%20Division) · KBV-09 | GEMM、ReLU 与除法 | [L2 #63](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/63_Gemm_ReLU_Divide.py) |
| [Matrix Multiplication, Division, and GELU](../../tasks/ai-for-ai-infrastructure/KernelBench-Verified/Matrix%20Multiplication%2C%20Division%2C%20and%20GELU) · KBV-10 | 矩阵乘法、除法与 GELU | [L2 #86](https://github.com/facebookresearch/kernel_bench_verified/blob/main/KernelBench/level2/86_Matmul_Divide_GELU.py) |

~~~bash
python scripts/tasks.py list --bench KBV
python scripts/tasks.py show KBV-01
~~~

[Runtime requirements](../running.md)
