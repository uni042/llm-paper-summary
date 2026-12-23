# DeepSpeed

DeepSpeedの主要な機能・性能更新を継続的に記録する集約ページ。MoE並列、ZeRO、CPU / NVMe offload、activation offload、CUDA Graph、Triton kernelなど、大規模学習のGPU memoryと通信・待ち時間へ影響する変更を扱う。

## 現在できること

- **ZeROによる学習state分割**: data parallel replicaごとにparameter・gradient・optimizer stateを丸ごと複製せず、ZeROのstageに応じてGPU間へ分割保持できる。optimizer stateやparameter複製を減らし、同じGPU枚数でより大きいmodel / batchを学習できる。
- **CPU / NVMe offload**: ZeRO-Offload / ZeRO-Infinity系ではparameterやoptimizer state等をCPU DRAM、さらにNVMeへ置ける。VRAM容量をhost memory / storage容量で補える一方、PCIeとstorage I/Oを隠すためprefetch・buffer再利用・非同期転送を使う。
- **複数parallelismの組合せ**: data / tensor / pipeline / expert parallelismを組み合わせ、dense TransformerとMoEをmulti-GPU / multi-nodeへ配置できる。model部分ごとに適したparallel groupを使い分けられる。
- **MoE training**: expert parallelismでexpertをGPU間へ分散し、routingされたtokenだけを対応expertへ送る。grouped-GEMMや通信最適化で、多数の小さいexpert計算とAll-to-All通信のoverheadを減らせる。
- **activation memoryの削減**: activation checkpointing / recomputationでforward中間値を捨ててbackward時に再計算したり、activationをCPU DRAMへ非同期offloadしたりできる。追加計算・PCIe転送と引き換えにpeak VRAMを下げる。
- **mixed precisionとkernel最適化**: FP16 / BF16等のmixed precision、fused optimizer / activation kernel、Triton kernel、CUDA Graphを使い、memory traffic・kernel launch・演算costを削減できる。
- **RLHF / rollout workload**: HybridEngineでtrainingとgenerationを切り替え、同じmodel stateを学習側と推論側で使える。「生成→評価→更新」を反復する処理でmodelの再配置costを抑えられる。
- **既存PyTorch trainingへの統合**: optimizer、distributed launch、checkpoint等をengine側でまとめて扱え、model実装を全面的に専用runtimeへ移さず大規模学習機能を導入できる。

以下の更新履歴は、**GPU memoryをどこまでCPU/NVMeへ逃がせるか、通信と計算をどこまで重ねられるか、MoEとRLHFの実行overheadをどこまで削減できるか**を追う。

## 初期収録期間

2026-06-03〜2026-09-03

## 主要更新

### 2026-06-16〜07-23 — v0.19.2 / v0.19.3（released）

- **AutoEP**: MoEのexpert parallelism（EP）構成をhardware・expert数・model shapeに合わせて自動選択する機能。利用者が手作業で「何GPUへexpertをどう分けるか」を決める負担を減らす。

- **AutoTP + EP parallel folding**: dense部分で使うtensor parallelism（TP）とMoE部分で使うexpert parallelism（EP）を同じGPU集合へ別mappingで重ねる。attentionとexpertへ同じ並列groupを強制せず、通信量とmemory balanceをmodel構造に合わせる。

[v0.19.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.2) [v0.19.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.3)

### 2026-08-03 — Triton grouped-GEMM（merged）

MoEでは1 layer内に複数expertの小さなmatrix multiplyが並ぶ。従来はexpertごとにloopしてkernelを起動し、途中でGPU→CPU同期も発生していた。

**grouped-GEMM**は複数expertのGEMM（General Matrix Multiplication; 行列積）を1つの大きなGPU kernelでまとめて処理し、expertごとのkernel launchとdevice→host同期を削減する。

Ampere / Ada GPUで16 expertsのforwardは **0.256 → 0.107 ms**、forward+backwardは **1.093 → 0.589 ms**。[PR #8180](https://github.com/deepspeedai/DeepSpeed/pull/8180)

### 2026-08-06〜08-27 — v0.19.4〜v0.19.6（released）

- **DeepNVMe pinned buffer**: NVMe offload時にGPU転送へ使うCPU側bufferをピン留めメモリ（pinned memory）として再利用し、毎回のallocationやpage lockを減らす。

- **ZeRO-3 asynchronous gradient offload**: ZeRO-3でGPU上にできたgradientをCPUへ非同期に送り、次のGPU計算と転送を重ねる。GPUが全gradient転送完了を待つ時間を減らす。

- **HybridEngine CUDA Graph**: training / inferenceを切り替えるRLHF系HybridEngineで、繰り返し同じshapeのGPU kernel列をCUDA Graphへcaptureし、CPU launch overheadを削減。

- **fused Triton SwiGLU**: SwiGLU activationの複数elementwise処理を1 kernelへまとめ、中間tensor書き戻しとkernel launchを減らす。

[v0.19.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.4) [v0.19.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.5) [v0.19.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.6)

### 2026-08-21 — non-reentrant activation CPU offload（merged）

順伝播で作った活性値（activation）をbackwardまでGPUへ保持せず、CPU DRAMへ非同期退避する機能。

- CPU側に再利用可能なpinned memory poolを確保
- 専用CUDA side streamでGPU→CPU offload / CPU→GPU restoreを進める
- backwardで必要になる前にactivationをGPUへ戻す

ことで、main compute streamを止めにくくする。

H200／Qwen3-8B、16K sequenceではpeak CUDA memory **22.46 → 19.89 GiB**。step timeは **2.0%増**に抑え、同期的にcopyするblocking方式より **1.7倍高速**。[PR #8282](https://github.com/deepspeedai/DeepSpeed/pull/8282)

### 2026-12-22 — v0.20.4（released）

- **rollout向け Affine weight-sync / AffineIR 拡張**: ZeRO storage から tensor-parallel 推論コピーへの shard-to-shard weight-sync 基盤（PR #9045）、CPU offload 済み optimizer storage からの live-state 転送拡張（PR #8905）、NCCL によるホスト間直接 checkpoint 転送（PR #9149）、推定時間に基づく転送プラン選択（PR #9330）、および interval sweep プランナー（PR #9348）を追加。
- **TorchAO HiFloat8 Linear & AutoEP 学習**: opt-in で TorchAO HiFloat8 Linear と AutoEP 学習に対応（PR #8784）。
- **segKI の高速化・安定化**: backend refresh callback 登録と stateless kernel 向け decode graph 再利用（PR #9292）、rollout 後の TP GDN projection / conv 勾配保持（PR #9364）、単一トークン attention / TP LM head 勾配保持（PR #9319）、CUDA address reuse 後の stale GLU weight / graph replay 防止（PR #9293）を収録。
- **ZeRO-3 / Universal Checkpointing / I/O 高速化**: メモリ許容時に accelerator 上で parameter partition を flatten 化（PR #9339）、全 ZeRO stage 間の universal checkpoint 読込（PR #9080）、DeepNVMe による AutoEP ZeRO-1/2 `ds_to_universal` 高速化（PR #9247）、`FastFileWriter.save` の PCLMULQDQ crc32 融合・block-aligned window 化（PR #9340）、NPU 向け `aclrtMallocHost` ホストピン留め（PR #9317）を追加。リリースノート内に速度倍率の公表値はない。

[v0.20.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.4)

### 2026-11-28 — v0.20.2（released）

- **subchannel FP8 / INT8量子化学習**: `nn.Linear` とAutoEP expertsへsubchannel単位のFP8 / INT8量子化学習を追加（PR #9131）。量子化の粒度を細かくし、低精度学習の精度とmemory効率の両立を狙う変更で、速度倍率は公表されていない。
- **AutoEP + AutoTP foldingのUniversal Checkpointing**: ZeRO-3配下でAutoEPとAutoTP foldingを組み合わせた構成のcheckpoint保存・復元に対応（PR #8848）。あわせてAutoEPのrouting replay（PR #8634）とgrouped AutoEP top-k routingの検証（PR #8630）を追加。
- **rolloutのdecode graph再利用**: 静的なrollout decode graphを呼び出し間で再利用し（PR #9077）、RL rollout側の生成overheadを減らす。vocabulary-parallel logitsのgatherと乱数共有の修正（PR #9162）も含む。
- **ROCm向けquantizer対応**（PR #9168）とfused GLU互換性のgate、native CPU Adam更新中のGIL解放（PR #9035）、SuperOffloadのCPU Adam state checkpointing等（PR #8972）を含む。

[v0.20.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.2)

### 用語メモ

- **ZeRO-3**: parameter、gradient、optimizer stateをGPU間へ分割し、各GPUがmodel全状態を持たなくて済むようにする方式。
- **pinned memory**: OSが別場所へ移動しないよう固定したCPU memory。GPUとのDMA転送を高速化しやすい。
- **side stream**: main GPU計算とは別CUDA streamでcopyなどを走らせ、可能な範囲で計算と重ねる方式。
- **parallel folding**: 同じ物理GPU集合をmodel部分ごとに異なるlogical parallel groupとして使うこと。
