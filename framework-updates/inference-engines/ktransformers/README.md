# KTransformers

KTransformersの主要な機能・性能更新を継続的に記録する集約ページ。CPUとGPUへmodel計算を分担させる異種実行（heterogeneous execution）、MoE expertのCPU実行、full-parameter / LoRA fine-tuning、FP8学習などを扱う。

## 現在できること

- **CPU/GPU異種推論**: 1つのmodelをlayer単位で単純分割するだけでなく、operator単位でCPU実装とGPU実装を組み合わせられる。attentionなどGPU向きの計算をGPUへ残し、大容量を占めるMoE expertをCPUへ置く構成が代表的。
- **巨大MoEのCPU expert実行**: routed expertをINT4等の低bit表現でCPU RAMへ保持し、CPUの行列演算命令で直接計算できる。全expertをVRAMへ置かないため、GPU容量より大幅に大きいMoEをhost memory容量で支えられる。
- **operator injectionによる部分置換**: model architecture全体を書き換えず、特定layer / operatorだけをKTransformers実装へ差し替えられる。どの処理をCPUへ移すかをmodelごとに調整し、VRAM節約とCPU↔GPU転送costの均衡を取れる。
- **低bit weightのままの異種実行**: CPU側expertを毎回BF16等へ完全展開せず、packed INT4やFP8等の表現を保ったまま計算へ流せる経路を持つ。host RAM容量だけでなくCPU memory trafficも抑えられる。
- **full-parameter / LoRA fine-tuning**: 推論だけでなく、全parameterを更新するSFTとLoRA SFTでもCPU RAMとGPU VRAMを併用できる。巨大modelのweight・activation・学習stateをGPUだけへ常駐させず追加学習できる。
- **training時のactivation / weight配置制御**: activationの一部をCPU側へ保持したり、FP8 expert weightをblock単位で読み込んだりして、backwardまで含むpeak VRAMとhost RAMを調整できる。代償としてCPU演算性能とhost-device帯域への依存が大きくなる。

以下の更新履歴は、**CPUへ何を置けるか、低bitのままどこまで計算できるか、推論だけでなくtrainingまで異種実行を広げられるか**という機能拡張を中心に追う。

## 初期収録期間

2026-06-03〜2026-09-03

## 要点

この期間のKTransformersは、**巨大MoE modelのexpertをCPU側でも実用速度で動かすこと**と、**CPU RAMとGPU VRAMを併用して大規模modelをfine-tuningすること**を強化している。

KTransformersでは、attentionなどGPUが得意な処理をGPUへ残し、容量を大量に使うMoE expertや一部stateをCPU側へ置く構成が中心になる。そのためGPU性能だけでなく、CPUの行列演算命令、system RAM容量・帯域、CPU↔GPU転送が性能を左右する。

## 主要更新

### 2026-12-22 — v0.7.3（released）

- **BF16 full fine-tuningのon-demand GPU expert loading既定有効化**: 複数GPUサーバー上で条件を満たすBF16 full fine-tuningに対し、転送コストを上回る時間短縮が見込める層の高負荷expertを自動でGPUへ移動し、master weight・勾配・optimizer stateはCPUへ残す設定を既定化（`KT_GPU_EXPERTS=0`で無効化可、LoRAおよびHybridの既定は不変）。公式PR報告ではGLM-4.5-Air（EPYC 9355 + 8×RTX 5090、4K tokens、global batch 8）で **328 → 1,432 tokens/s**、32-step検証損失は1.33594（無効時1.32947、差+0.00647）。[#2297](https://github.com/kvcache-ai/ktransformers/pull/2297) [#2365](https://github.com/kvcache-ai/ktransformers/pull/2365)
- **Qwen4-35B-A3B単一GPU推論**: BF16またはblock-FP8 checkpointを単一GPUでテキスト推論可能化（CPUがrouted experts、GPUがshared expertを担当、batch size 1/2/4/8でCUDA Graph適用、`--disable-radix-cache`併用必須）。RTX 5090・batch 1（36トークン生成中央値）の報告値はBF16で **15.73 → 37.57 output tok/s**、FP8で **15.03 → 36.69 output tok/s**（SGLang-KT #108連携）。
- **Intel Panther Lake / Arm・Ascend対応（source build）**: Panther Lake内蔵GPUのXMX expertバックエンドおよびIntel NPUへのprefill部分オフロード、Armホスト上のMXFP4/BF16 expert学習およびAscend NPUでのon-demand expertスケジューリングを追加。
- [release](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.7.3)

### 2026-07-23 — v0.6.4（released）

- **CPU/GPU異種full-parameter / LoRA SFT**: model全parameterを更新するfull fine-tuningと、低rank adapterだけ更新するLoRAの両方で、CPUとGPUへ計算・stateを分散できるようにした。

  **SFT（Supervised Fine-Tuning; 教師あり追加学習）**は、入力と望ましい回答のpairを使ってpretrained modelを追加学習する工程。full-parameter SFTでは元model重み全体を更新するため必要memoryが大きく、LoRAでは小さい追加matrixだけを学習するためmemoryを大幅に減らせる。

- **RAWINT4 CPU expert path**: MoE expert weightを4-bit integerのままCPU向けに詰めた形式で保持し、推論・学習時に毎回BF16などへ完全展開せずmatrix multiplyへ使う経路を追加。

  packed INT4でmemory trafficを減らし、AVX-VNNIやAMXなどCPUの低精度matrix命令へ合わせたblocked matrix multiplicationを使う。

  - **AVX-VNNI（Vector Neural Network Instructions）**: Intel/AMD x86 CPUで低精度dot productを高速化するvector命令群。
  - **AMX（Advanced Matrix Extensions）**: Intel CPUのtile型matrix演算命令。大きなmatrix multiplyをCPU上で高throughputに実行する。

- **報告性能**: 2×EPYC 9355＋2×RTX 5090でfull fine-tuning約400 tok/s、LoRA約600 tok/s。RTX 4090＋AMX対応CPUでは700 tok/s超を報告。

[release](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.6.4)

### 2026-08-17 — v0.7.0（released）

- **Native FP8 LoRA SFT**: routed expertのweightをFP8 E4M3形式のまま読み、blockごとのscaleと組み合わせてLoRA学習へ使う。従来のように全expert weightをBF16へ展開してhost RAMへ置く必要を減らす。

  **FP8 E4M3**は8-bit浮動小数点形式の1つで、指数4 bit・仮数3 bitを使う。BF16より表現精度は低いが、1要素あたりmemoryを半分にでき、対応hardwareでは計算も高速化できる。

- **blockwise load**: expert全体を一度に高精度へ展開せず、必要なblockだけscaleと一緒に読み込んで計算する。これにより巨大MoEのhost memory peakを下げる。

- **host RAM削減**: 対象構成では約 **1.4 TB → 約800 GB**へ削減。

- **CPU activation retention**: forwardで作った活性値（activation）の一部をGPUへ保持せずCPU側に残し、backward時に必要になった段階で使うことでVRAM pressureを下げる。

[release](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.7.0)

v0.6.3は主にmodel対応追加で、性能・memory architectureの本質的変更が少ないため本一覧では掲載対象外とした。

### 用語メモ

- **異種実行（heterogeneous execution）**: 1つのmodelをCPUとGPUへ分け、それぞれ得意な処理や保持しやすいstateを担当させる方式。
- **routed expert**: MoEのgateがtokenごとに選ぶexpert。全expertを毎token使うわけではない。
- **LoRA（Low-Rank Adaptation; 低rank追加学習）**: 元の大きなweightを固定し、小さい低rank matrixだけ学習するfine-tuning方式。
- **blockwise quantization**: weight全体で1つのscaleを使わず、小さいblockごとにscaleを持たせ、低bit化による誤差を抑える方式。
