# FlashInfer-Bench

GPU kernel optimization under correctness and workload checks.

**5 questions · one Harbor package per question.**

The adapter records mean speedup relative to the reference implementation. This baseline is distinct from an optimized production FlashInfer kernel.

Use the matching definitions, workload revision and GPU runtime. The release checks establish package integrity. Hardware parity needs a separate measurement.

| Task | Study title | Upstream task |
|---|---|---|
| [Paged Multi-Head Latent Attention Decoding](../../tasks/ai-for-ai-infrastructure/FlashInfer-Bench/Paged%20Multi-Head%20Latent%20Attention%20Decoding) · FIB-03 | 分页 MLA Decode | [mla_paged_decode_h16_ckv512_kpe64_ps1](https://huggingface.co/datasets/flashinfer-ai/flashinfer-trace/resolve/da915083d4c7c5e61aa3005e3d17ae488e0fc71c/definitions/mla_paged/mla_paged_decode_h16_ckv512_kpe64_ps1.json) |
| [Gated DeltaNet Prefill](../../tasks/ai-for-ai-infrastructure/FlashInfer-Bench/Gated%20DeltaNet%20Prefill) · FIB-04 | Gated DeltaNet Prefill（8QK/16V头） | [gdn_prefill_qk8_v16_d128_k_last](https://huggingface.co/datasets/flashinfer-ai/flashinfer-trace/resolve/da915083d4c7c5e61aa3005e3d17ae488e0fc71c/definitions/gdn/gdn_prefill_qk8_v16_d128_k_last.json) |
| [Gated DeltaNet Four-Token Prediction Verification](../../tasks/ai-for-ai-infrastructure/FlashInfer-Bench/Gated%20DeltaNet%20Four-Token%20Prediction%20Verification) · FIB-07 | Gated DeltaNet 多Token验证（8QK/16V头） | [gdn_mtp_qk8_v16_d128_k_last](https://huggingface.co/datasets/flashinfer-ai/flashinfer-trace/resolve/da915083d4c7c5e61aa3005e3d17ae488e0fc71c/definitions/gdn/gdn_mtp_qk8_v16_d128_k_last.json) |
| [Paged Grouped-Query Attention Decoding](../../tasks/ai-for-ai-infrastructure/FlashInfer-Bench/Paged%20Grouped-Query%20Attention%20Decoding) · FIB-08 | 分页 GQA Decode（16Q/2KV头） | [gqa_paged_decode_h16_kv2_d128_ps64](https://huggingface.co/datasets/flashinfer-ai/flashinfer-trace/resolve/da915083d4c7c5e61aa3005e3d17ae488e0fc71c/definitions/gqa_paged/gqa_paged_decode_h16_kv2_d128_ps64.json) |
| [FP16 General Matrix Multiplication](../../tasks/ai-for-ai-infrastructure/FlashInfer-Bench/FP16%20General%20Matrix%20Multiplication) · FIB-09 | FP16 GEMM（N4096/K4096） | [gemm_n4096_k4096](https://huggingface.co/datasets/flashinfer-ai/flashinfer-trace/resolve/da915083d4c7c5e61aa3005e3d17ae488e0fc71c/definitions/gemm/gemm_n4096_k4096.json) |

~~~bash
python scripts/tasks.py list --bench FIB
python scripts/tasks.py show FIB-03
~~~

[Runtime requirements](../running.md)
