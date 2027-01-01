# フレームワーク更新

主要LLMフレームワークで起きた、**推論速度・学習速度・memory使用量・GPU間通信・offload方式を実質的に変える更新**を、このページから追えるように継続管理する。

- フレームワーク差分の最終確認: **2027-01-02**（FW/LLM更新が7日滞ったため巡回でミューズが代行）
- 用語・可読性の最終監査: **2026-09-07**

この2つは分けて扱う。2026-10-02の差分確認で、TensorRT Edge-LLMとvLLM-Omniを独立した継続監視対象へ追加した。TensorRT-LLM / vLLM本体とは別ページで、edge / physical-AI推論とomni-modality multi-stage serving固有の主要更新を追跡する。

## 現在の機能マップ

ここでは「直近に何が変わったか」より先に、**現在そのフレームワークで何ができるか**を整理する。更新履歴は、その能力がどの方向へ拡張・高速化されたかとして読む。

### 推論・serving

| Framework | 現在できること | 最近の更新が強化している部分 |
|---|---|---|
| [DeepSeek DeepInfer](inference-engines/deepinfer/) | DeepSeek-V4.1-Flash向けoffline inference。Linux上のNVIDIA SM100 / Huawei Ascend 950を対象とし、公開版にproduction serving stackは同梱しない。 | FlashMLA / DeepGEMM / DeepEP / DeepSelect / TileLang、Attention DP/CP、MoE EP/EPLB、DSpark verification、非同期scheduler |
| [llama.cpp](inference-engines/llama-cpp/) | CPU / GPUをまたぐローカル推論、量子化、複数GPU分割、KV cache管理、投機的デコード、部分的weight offload | MoE kernel fusion、CUDA Graph、CPU offloadしたexpertのVRAM cache、multi-GPU同時実行 |
| [vLLM](inference-engines/vllm/) | continuous batching、paged / tiered KV cache、P/D分離、MoE、投機的デコード、weight offload、分散serving | KV階層化、NIXL転送、adaptive speculative decoding、E/P/D分離、MoE通信・kernel fusion |
| [vLLM-Omni](inference-engines/vllm-omni/) | speech / image / video / diffusion / VLAを含むomni-modality multi-stage serving、full-duplex、stage分離 | cross-stage KV / payload transfer、realtime duplex、streaming video、diffusion batching / cache、component offload |
| [SGLang](inference-engines/sglang/) | prefix cache、continuous batching、P/D分離、投機的デコード、paged attention、TP/PP/EP/DP、量子化、multi-LoRA、RL rollout | 階層cache、MTP、sparse attention、MoE負荷分散、CUDA Graph、通信同期削減 |
| [TensorRT-LLM](inference-engines/tensorrt-llm/) | NVIDIA GPU向け高性能serving、paged KV、量子化、投機的デコード、P/D分離、multi-GPU | KVCacheManagerV2、disk KV、KV圧縮、NIXL転送、CUDA Graph拡張、低bit MoE |
| [TensorRT Edge-LLM](inference-engines/tensorrt-edge-llm/) | Jetson / DRIVE / DGX Spark / IGX向けC++ LLM/VLM runtime、低bit推論、speculative decoding、multimodal / VLA | in-flight batching、DFlash2、guided decoding、direct engine build、edge向けlow-bit kernel / KV reuse |
| [LMDeploy](inference-engines/lmdeploy/) | GPU serving、prefix / object cache、paged attention、MoE、P/D分離、外部KV connector | object cache再設計、SSM state再利用、DeepEPv2、Mooncake接続、低精度GEMM |
| [LightLLM](inference-engines/lightllm/) | GPU→CPU→diskの多段cache、P/D分離、MoE、投機的デコード、RL rollout向けonline weight更新 | Hybrid Radix Cache、量子化KV、NIXL、disk cache、MoE fusion |
| [ExLlama](inference-engines/exllama/) | 低bit GPU推論、MoE expert / KVのCPU offload、投機的デコード、複数GPU | expert単位の動的offload、CPU KV tier、draft自動調整、VRAM slab allocator |
| [KTransformers](inference-engines/ktransformers/) | CPU/GPU異種推論、CPU上の低bit MoE expert実行、full-parameter / LoRA SFT | INT4 CPU expert、FP8 LoRA、CPU activation保持、巨大MoEのhost memory削減 |
| [Mistral.rs](inference-engines/mistral-rs/) | CPU/GPU推論、量子化、MoE、LoRA、複数request serving、投機的デコード | CPU量子化kernel、GQA KV streaming、MTP / DFlash、dynamic adapter、CUDA Graph |
| [Ollama](inference-engines/ollama/) | ローカルmodel管理・API serving、Apple / NVIDIA等での推論、量子化model、MTP | Apple MTP、MoE / NVFP4高速化、metadata cache、prefill再利用 |
| [MLX LM](inference-engines/mlx-lm/) | Apple Silicon上のLLM推論、量子化、KV cache、batch generation、server | stableの大更新は少なく、MLA multi-token decode、KV量子化、recurrent rollbackをOpen PRで追跡 |
| [MLX](inference-engines/mlx/) | Apple Siliconの統一memoryを使うtensor / neural-network実行、GPU kernel、量子化 | GQA / attention / quantized MoE kernel、zero-copy import |
| [Hugging Face Transformers](inference-engines/hugging-face-transformers/) | 多数modelの標準推論・学習API、KV cache、attention backend、生成制御、投機的デコード | StaticCache prefill高速化、ensemble speculative decoding |
| [ONNX Runtime GenAI](inference-engines/onnx-runtime-genai/) | ONNX modelの生成runtime、複数Execution Provider、hardware別build、KV cache、低bit model | hardware variant同梱、QNN zero-copy KV、INT8 builder |
| [OpenVINO GenAI](inference-engines/openvino-genai/) | Intel CPU / GPU向け生成AI推論、LLM・画像/動画生成、投機的デコード | tree型speculative decoding、temporal cache、build最適化 |
| [Modular MAX](inference-engines/modular-max/) | GPU serving、低bit KV、tiered KV、MoE並列、投機的デコード、compile済みgraph実行 | VMM allocator、async KV onload、FP8 / MXint8 KV、DFlash、shared expert overlap |
| [Accelerate](inference-engines/accelerate/) | PyTorch分散学習のlaunch / device配置、FSDP / DeepSpeed連携、CPU offload | FSDP2 FP8、regional compilation、CPU offload、Intel CPU分散学習 |
| [TGI](inference-engines/tgi/) | continuous batching、tensor parallelism、量子化、streamingを備えた既存serving stack | repository archive済みで、新規機能追加は停止状態 |
| [FlexFlow Serve](inference-engines/flexflow-serve/) | speculative serving、複数GPU配置、serving schedulingを扱う既存runtime | 追跡期間内は本質的更新なし |

### 学習

| Framework | 現在できること | 最近の更新が強化している部分 |
|---|---|---|
| [DeepSpeed](training-frameworks/deepspeed/) | ZeRO、CPU / NVMe offload、MoE、分散学習、RLHF向けHybridEngine | AutoEP、TP+EP folding、grouped-GEMM、gradient / activation非同期offload |
| [Megatron-Core](training-frameworks/megatron-core/) | TP / PP / DP / EP、FSDP、MoE、activation recomputation、CUDA Graph、低精度学習 | HybridEP / DeepEP、通信と計算のoverlap、低bit parameter gather、activation / optimizer offload |
| [Megatron-LM](training-frameworks/megatron-lm/) | Megatron-Coreを使った大規模Transformer / MoE事前学習・fine-tuning | Core統合、細粒度recompute、chunked optimizer-state / master-weight CPU offload |
| [TorchTitan](training-frameworks/torchtitan/) | PyTorch-nativeなFSDP / TP / PP / EP、MoE、activation checkpointing、低精度学習 | unified token dispatcher、GraphTrainer、通信overlap、whole-step graph化 |

### Hardware runtime

| Runtime | 現在できること | 最近の更新が強化している部分 |
|---|---|---|
| [ROCm](hardware-runtimes/rocm/) | AMD GPU向けHIP runtime、RCCL集合通信、AITER / Composable KernelによるLLM kernel | low-bit MoE、paged / compressed KV、sparse MLA、Graph replay、storage→GPU direct transfer |

## 掲載方針

対象は特定の最適化方式に限定せず、**LLMの推論・serving・学習・runtime・hardware実行基盤で、そのフレームワークの能力、利用可能な構成、性能特性、memory / I/O / 通信特性、運用方法を実質的に変える主要機能**を広く扱う。

たとえば、推論・生成方式、batchingとscheduling、KV / prefix cache、memory管理、CPU・storage・peer GPUへのoffload、量子化、投機的デコード、MoE、各種parallelismと分散実行、prefill / decode分離、GPU kernelとcompiler最適化、通信・I/O、LoRAやfine-tuning、distributed training、FSDP / ZeRO、activation / optimizer管理、RL rollout連携、multimodal処理、API / serving機能、modelのload・配置・実行方式などを含む。ここに挙げたものは例示であり、**新しい種類の主要機能も、そのフレームワークで「何ができるか」を実質的に広げるなら対象とする**。

「現在できること」は、直近の更新履歴に登場した機能だけではなく、公式documentation・repository・releaseなどから確認できる主要機能全体をまとめる。更新履歴では、その主要機能が新設された場合だけでなく、適用範囲の拡大、構成自由度の向上、性能・memory効率・latency・throughput・通信量・I/O・運用性を実質的に改善する変更も扱う。

一方、単なる対応model追加、allowlist・chat template追加、軽微な互換性変更、既存機能を変えないhardware対応追加、bug / crash / correctness / security修正など、**フレームワークの主要能力を実質的に変えない変更は原則として除外する**。

情報源は公式release、公式PR、公式documentationなど一次資料を優先する。未マージPRはstable機能と分け、Open / Draft状態を明示する。

---

## 最新更新

### 2027-01-02 — llama.cpp v1.3.0（正式版）／モデル更新6件（代行更新）

- **モデル更新（2026-12-27〜2027-01-02分＋未収録拾い上げ）**: Grok 5 beta（12-31、申請制、1.8T looped transformer）、Qwen-Audio-4 / Qwen-Image-3.5（12-30、API提供）、MiniCPM-o 5.5重み公開（12-29、35B-A3B、Apache-2.0）、Kimi K3.2 Flash API開始（12-28、重みは未公開）、GLM-5.4重み公開（12-23、独自license）、Voxtral 3.1 Public Preview（12-21）、Codestral 25.08 retire（12-31、代替案内なし）。詳細はLLMリリース一覧側（llm-releases/）。
- **llama.cpp v1.3.0（正式版、2026-12-31 14:33 UTC、nightly build b13865）**: Mistral 5 Nano / Flash（NemoChonk、vision・内蔵MTP）、GLM-5.4 text、MiniCPM-o 5.5、Muse Glimmer 1.5のimage / video入力等へ対応。MoE cacheにdisk-backed host RAM tier・warmup・自動sizing（`--moe-cache-fit`）を追加し、`llama-server` のprompt cacheをdiskへ永続化して再起動後も再利用可能に。sparse-KV offload、BF16 activation、shared-prefix / preemption scheduling、service-backed `llama serve`、`std::regex` を置換する専用BPE pre-tokenizer engineを収録。ggmlはv1.4.0へ更新。Ubuntu ROCm buildはこのreleaseで無効化されており、Linux AMD GPU利用者はVulkanかsource buildが必要。[llama.cpp](inference-engines/llama-cpp/)
- その他の監視対象フレームワークに新規正式リリースなし（vLLM v0.36.0 / SGLang v1.0.1 / Ollama v0.40.26 / ExLlamaV3 v1.7.6 / TensorRT-LLM正式版v1.3.0（1.4系はrc9 tag・PyPI配布まででGA未リリースのため記録対象外）/ KTransformers v0.7.3 / TorchTitan v0.5.0 / DeepSpeed v0.20.4 / HF Transformers v5.27.1等は前回確認時点のまま）。収録済みLLM系列のうち上記以外（Claude / OpenAI GPT / Gemini / DeepSeek / Gemma / Llama / Phi / StepFun / Liquid AI / Recursive / Microsoft MAI / Meta Muse / NVIDIA Nemotron）に新規正式リリースなし。Gemini 3.8 / 3.6 Flashの標準料金への移行（2027-01-01、入力$1.50 / 出力$7.50）は既存モデルの価格改定として記録のみ。River-1-Base（12-31、2.66T / active 52.8Bのbase model重み公開）は新規系列候補として判断事項に残し、ページ化はしていない。

### 2026-12-26 — vLLM v0.36.0／ExLlamaV3 v1.7.6／Ollama v0.40.26（正式版化）／llama.cpp開発ビルド b13712まで

- **vLLM v0.36.0（正式版、2026-12-25 10:21 UTC）**: 1,055 commits / 427 contributors（新規107名）。FlashAttention 4によるHopper SM90ネイティブFP8-KV、`NVFP4 + FP8` 層別KV量子化、`--attention-backend CAKE`、Intel XPU `XPU_ATTN` / Extensible KV Cache、ZAYA1.5・Cohere DSpark・ReplaySSM対応、null block書き出しKV sizing warmupを追加。NVIDIAではHumming WNA16 linear（`gptq_gemm`/`ExllamaLinearKernel` を置換、1.1〜3.4倍）やGLM-5.3-Flash Hopper特化decode（+11.8〜12.0%・CuTeDSL MoE +4.2%）、ROCmではAITER v0.1.31.post1、HiSparse有効化、Qwen4 FlyDSL `--monokernel` 等を収録（性能値は公式リリース記載の条件付き値）。[vLLM](inference-engines/vllm/)
- **ExLlamaV3 v1.7.6（正式版、2026-12-25 05:07 UTC）**: GEMMカーネル高速化・autotuner改善、Inkling-2 TP対応、DFly2.1（Hy-v4.1）ドラフト対応、ROCmプリフィル劣化修正、Muse-Glimmer-1.5のDFlash2修正とvision towerオーバーフロー修正、generatorオーバーヘッド削減を収録。[ExLlama](inference-engines/exllama/)
- **Ollama v0.40.26（正式版化、2026-12-24 04:43 UTC公開の`-rc1`がGA化）**: Muse Glimmer 1.0/1.5のツール呼び出し安定化、MLXランナーでの応答編集後プロンプトキャッシュ維持（Claude Code高速化、`#20855`）、OpenAI Responses API長文ストリーミング高速化（`#20733`）、macOS導入スクリプト修正を収録。[Ollama](inference-engines/ollama/)
- **llama.cpp開発ビルド b13697〜b13712（2026-12-24〜25 UTC、15件）**: ホスト常駐MoEエキスパート利用時の起動時mmap一括先読みスキップ（b13698 / `#35518`）、NVIDIA UMA（DGX/RTX Spark、Windows）のVulkanデバイスメモリ利用（b13697 / `#35049`）、Intel Xe2 SYCL `fattn-dpas`のF16-KV・再タイリングQ8_0デコード（b13708 / `#32486`）等を収録。いずれも pre-release で正式版は v1.2.0 のまま。[llama.cpp](inference-engines/llama-cpp/)
- その他の監視対象フレームワーク（vLLM-Omni v0.35.0rc1 / SGLang v1.0.1 / TensorRT-LLM正式版v1.3.0（1.4系はv1.4.0rc8まででGA未リリース） / TensorRT Edge-LLM v0.12.2 / KTransformers v0.7.3 / TorchTitan v0.5.0 / DeepSpeed v0.20.4 / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.33.0・MLX-LM v0.32.2 / ROCm rocm-7.14.0 / Megatron系 core_v0.21.0 / Modular MAX v26.8.0 / HF Transformers v5.27.1 / mistral.rs v0.9.5 / ONNX Runtime GenAI v0.20.0 / OpenVINO GenAI 2026.5.1.0 / TGI v3.3.7 / Accelerate v1.16.0）および収録済みLLM系列に新規正式リリースなし（xAI Grok 4.8は1.8TループモデルのRL実施中との予告のみで未公開）。

### 2026-12-25 — Kimi K3.2 Flash（発表収録）／llama.cpp開発ビルド b13696まで／Ollama v0.40.26-rc1（pre-release）

- **モデル追加（2026-12-22発表、今回一次情報確認で収録）**: **Kimi K3.2 Flash**（Moonshot AI、Kimi K3系列初の軽量・高速小型モデル。1M-token context、text / image / videoネイティブ入力、パラメータ規模・ライセンス詳細は発表時未公開。Kimi.com・Kimi Work・Kimi Code等へ順次展開中で、API提供〔入力$0.30 / cached $0.006 / 出力$1.20、各100万token〕および重み公開は数週間以内に順次予定）。詳細はLLMリリース一覧側（llm-releases/kimi.md）。
- **llama.cpp開発ビルド b13666〜b13696（2026-12-23〜24 UTC、26件）**: HGGCバックエンド追加（b13685 / `#34899`）、GLM-5.4テキスト・ループ実行対応（b13688 / `#35707`）、CUDA `graph_optimize` でのMoE shared expertとキャッシュ充填オーバーラップ（b13667 / `#35512`）・DFlashターゲット側特徴収集（b13681 / `#35642`）・HIP NVFP4デコード列間再利用（b13666 / `#35594`）、`GGML_OP_SOFT_MAX` パス削減融合（b13695 / `#26468`）、Intel Xe2 / B70向けVulkan int8 coopmat行列積（b13687）およびAMD商用ドライバ26.12.1+向けFA再有効化（b13692）、WebGPUデバイス間コピー（b13693）を収録。いずれも pre-release で、正式版は v1.2.0 のまま。[llama.cpp](inference-engines/llama-cpp/)
- **Ollama v0.40.26-rc1（pre-release、2026-12-24 04:43 UTC）**: `ollama run -x` 実験的ネイティブagent実行基盤（`#20443`）、Muse Glimmerツール呼び出しパーサ刷新（`#20855`）、`mlxrunner` 可視GPU不在時のCUDA起動拒否（`#20777`）を収録。正式版の最新は v0.40.25 のまま。[Ollama](inference-engines/ollama/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni v0.35.0rc1 / SGLang v1.0.1 / TensorRT-LLM正式版v1.3.0（1.4系はv1.4.0rc8まででGA未リリース） / TensorRT Edge-LLM v0.12.2 / KTransformers v0.7.3 / TorchTitan v0.5.0 / DeepSpeed v0.20.4 / ExLlamaV3 v1.7.5 / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.33.0・MLX-LM v0.32.2 / ROCm rocm-7.14.0 / Megatron系 core_v0.21.0 / Modular MAX v26.8.0 / HF Transformers v5.27.1 / mistral.rs v0.9.5 / ONNX Runtime GenAI v0.20.0 / OpenVINO GenAI 2026.5.1.0 / TGI v3.3.7 / Accelerate v1.16.0）および上記以外の収録済みLLM系列に新規GA更新なし。

### 2026-12-24 — GPT-6.2 Cyber（限定公開）／DeepSpeed v0.20.4／llama.cpp開発ビルド b13665まで

- **モデル追加（2026-12-21公開、今回一次情報確認で収録）**: **GPT-6.2 Cyber**（OpenAI、`GPT-6.2 Astra` の cybersecurity 特化バリアント。脆弱性探索・exploit 開発・web pentesting 向けに強化学習等で事後学習。一般API非公開で、審査済み Daybreak Red メンバー向けに OpenAI API / Codex で提供、IP allowlisting / workload identity federation 必須、Preparedness 評価は Cybersecurity Critical / Bio-Chem High / AI Self-Improvement High、いずれも OpenAI 報告値）。詳細はLLMリリース一覧側（llm-releases/openai-gpt.md）。
- **DeepSpeed v0.20.4（正式版、2026-12-22 18:48 UTC）**: rollout向け **Affine weight-sync / AffineIR 拡張**（ZeRO storage→TP 推論コピーの shard-to-shard 転送、CPU offload optimizer storage からの live-state 転送、NCCL ホスト間直接転送、時間最小プラン選択）、opt-in **TorchAO HiFloat8 Linear & AutoEP 学習**、**segKI** の stateless kernel 向け decode graph 再利用・rollout 後勾配保持、**ZeRO-3** accelerator 上パラメータ partition flatten、DeepNVMe `ds_to_universal` 高速化・`FastFileWriter.save` PCLMULQDQ crc32 融合高速化を収録。[DeepSpeed](training-frameworks/deepspeed/)
- **llama.cpp開発ビルド b13623〜b13665（2026-12-22〜23 UTC、28件）**: CUDA `sm_80` での `ne11`-analysis に基づく cuBLAS / MMQ 選択改善（b13665）、`src1` 共有 MMVQ mat-vec グルーピング（b13633）、Vulkan FP8 KV Flash Attention 対応（b13636）、AMD RDNA3 向け 8/16-bit `mul_mat_vec` ワークグループ拡大（b13663）、Adreno cooperative matrix `mul_mat_id`（b13645）、Intel B70 Flash Attention 最適化（b13623）、HIP software FP8 デコード最適化（b13639）、OpenCL KV shift 向け `CPY f32->q8_0/q4_0`（b13642）、OpenVINO MoE / multimodal / recurrent 更新（b13646）。いずれも pre-release で、正式版は v1.2.0 のまま。[llama.cpp](inference-engines/llama-cpp/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni v0.35.0rc1 / SGLang v1.0.1 / TensorRT-LLM正式版v1.3.0（1.4系はv1.4.0rc8まででGA未リリース） / TensorRT Edge-LLM v0.12.2 / KTransformers v0.7.3 / TorchTitan v0.5.0 / ExLlamaV3 v1.7.5 / Ollama v0.40.25 / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.33.0・MLX-LM v0.32.2 / ROCm rocm-7.14.0 / Megatron系 core_v0.21.0 / Modular MAX v26.8.0 / HF Transformers v5.27.1 / mistral.rs v0.9.5 / ONNX Runtime GenAI v0.20.0 / OpenVINO GenAI 2026.5.1.0 / TGI v3.3.7 / Accelerate v1.16.0）および上記以外の収録済みLLM系列に新規GA更新なし。

### 2026-12-23 — Claude Opus 5.6 / Sonnet 5.6／SGLang v1.0.1／KTransformers v0.7.3／TorchTitan v0.5.0／ExLlamaV3 v1.7.5／llama.cpp開発ビルド b13614まで

- **モデル新規公開2件（2026-12-21発表、今回一次情報確認で収録）**: Claude Opus 5.6（`claude-opus-5-6`、1M-token context / 128K output、入力$4 / 出力$20、Google Cloud fast mode $8 / $40最大2.5倍速、FrontierCode 2.0 Main 57.6% Xhigh、Terminal-Bench 4.1 73.0%、BenchCAD 2.1 91.4%、いずれもAnthropic報告値）および Claude Sonnet 5.6（`claude-sonnet-5-6`、1M-token context / 128K output、入力$2 / 出力$10、claude.ai Free既定、FrontierCode 2.0 Main 52.1%、同社報告値）。adaptive thinking常時ON、生物CB-2・暗号/数学・LLM事前学習研究（Opus 5.6）のsafeguardを導入。詳細はLLMリリース一覧側（llm-releases/claude.md）。
- **SGLang v1.0.1（正式版、2026-12-22 UTC）**: 2,256 PRs。`--training-free-loop`（推論時中間層ループ）、denseモデル向け `--quantization nvfp4_online`、`--shared-experts-dwdp-size` / `--dense-dwdp-size`、FlashInfer CuTe DSL/MegaMoE prefill Breakable CUDA Graph、Qwen4 DMTP・paged-experts次層先読み、HiCache KVCRピア共有・SupernodeLinker、Mooncake Elastic EP・HBM貸出、sgl-router適応型 `load_based` スケジューリングを収録。PyTorch 2.15 (CUDA 13.4) 必須化とDocker Hub repository分離を伴う。[SGLang](inference-engines/sglang/)
- **KTransformers v0.7.3（正式版、2026-12-22 UTC）**: 複数GPU上のBF16 full fine-tuningでon-demand GPU expert loadingを既定有効化（GLM-4.5-Air 8×RTX 5090で328→1,432 tok/s、32-step検証損失1.33594 vs 1.32947、公式PR報告値）、Qwen4-35B-A3B単一GPU推論＋CUDA Graph対応、Intel Panther Lake XMX/NPUおよびArm/Ascend向けsource build拡張。[KTransformers](inference-engines/ktransformers/)
- **TorchTitan v0.5.0（正式版、2026-12-22 UTC）**: PyTorch 2.16.0整合。`torch_remat` 基盤activation offloading、pinned host memory上のzero-copy Fused Adam/AdamW、KDA/GDN Ulysses CP・fused MLA CP、`ModelStateDictTransport`/Monarch RDMA既定化、TitanRLへのSGLang generation engine統合とCPU KV offload（vLLM/Mooncake）を収録。[TorchTitan](training-frameworks/torchtitan/)
- **ExLlamaV3 v1.7.5（正式版、2026-12-19 UTC、前回確認漏れ補完）**: sparse-MLAモデルのsysmem K/Vオフロード、SoloSpec draftモデル、NemoChonk対応、量子化高速化。[ExLlama](inference-engines/exllama/)
- **llama.cpp開発ビルド b13581〜b13614（2026-12-21〜22 UTC、21件）**: `--moe-cache-fit` でのDFlash等ペア型draft文脈測定・draft ubatch抑止（b13608）、CUDA dp4a MMQ MMA配置統合（b13605）・`ssm_conv_state` 融合タイリング（b13597）、Apple投機的ページ二重計上修正（b13583）、Vulkan Xe flash attention・OpenCLディスクキャッシュ。いずれもpre-releaseで、正式版はv1.2.0のまま。[llama.cpp](inference-engines/llama-cpp/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni v0.35.0rc1 / TensorRT-LLM正式版v1.3.0（1.4系はv1.4.0rc8まででGA未リリース） / TensorRT Edge-LLM v0.12.2 / Ollama v0.40.25 / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.33.0・MLX-LM v0.32.2 / ROCm rocm-7.14.0 / DeepSpeed v0.20.3 / Megatron系 core_v0.21.0 / Modular MAX v26.8.0 / HF Transformers v5.27.1 / mistral.rs v0.9.5 / ONNX Runtime GenAI v0.20.0 / OpenVINO GenAI 2026.5.1.0 / TGI v3.3.7 / Accelerate v1.16.0）および上記以外の収録済みLLM系列に新規GA更新なし。

### 2026-12-20 — Muse Glimmer 1.5／Nemotron-Labs Cascade-3／Ollama v0.40.25／llama.cpp開発ビルド b13525まで

- **モデル新規公開2件（いずれも2026-12-18発表、前回確認で未収録だった分の拾い上げ）**: Muse Glimmer 1.5（Meta、総約29.6B denseのopen-weightローカルモデル。text / image / video入力、context 1M+ token、BF16＋QAD学習のINT4 / NVFP4＋DFlash-2 drafterをApache-2.0で公開、`muse-inference` 同時公開）、Nemotron-Labs Cascade-3-30B-A3B（NVIDIA、agentic coding向けopen-weight MoE。総約31.6B / active約3B、最大1,048,576-token context、OpenMDW-1.1、数値はNVIDIA報告値）。詳細はLLMリリース一覧側（llm-releases/meta-muse.md、llm-releases/nvidia.md）。
- **Ollama v0.40.25（正式版、2026-12-19 UTC）**: NemoChonk（Mistral 5）のmlxrunner対応（quantized trunk import）と `muse-glimmer-1.5` 追加、mlxrunnerの投機的デコードdraft経路改善、内蔵llama.cpp b13494更新。[Ollama](inference-engines/ollama/)
- **llama.cpp開発ビルド b13489〜b13525（2026-12-19 UTC、28件）**: Muse Glimmer 1.5のvision / video対応、Vulkanのfused MoE expert kernelとcommand buffer再利用・BF16 MUL_MAT対応、flash attention無効時のKV cache再作成、CUDA MMQのQ2_K→Q8_0再量子化、NemoChonk recurrent rollback有効化。いずれもpre-releaseで、正式版はv1.2.0のまま。[llama.cpp](inference-engines/llama-cpp/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni v0.35.0rc1 / SGLang v1.0.0 / TensorRT-LLM正式版v1.3.0（1.4系はrc7まででRCのみのため記録対象外） / TensorRT Edge-LLM v0.12.2 / ExLlamaV3 v1.7.4 / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.33.0・MLX-LM v0.32.2 / ROCm rocm-7.14.0 / DeepSpeed v0.20.3 / Megatron系 core_v0.21.0 / Modular MAX v26.8.0 / torchtitan v0.4.0 / HF Transformers v5.27.1 / KTransformers v0.7.2 / mistral.rs v0.9.5 / ONNX Runtime GenAI v0.20.0 / OpenVINO GenAI 2026.5.1.0 / TGI v3.3.7 / Accelerate v1.16.0）と、収録済みLLM系列のうち上記以外の系列（Claude / DeepSeek / Gemini / Gemma / GLM / Grok / Kimi / Liquid AI / Llama / Microsoft MAI / MiniCPM / MiniMax / Mistral / OpenAI GPT / Phi / Qwen / Recursive / StepFun）に重要更新なし。Grok 4.8は2026-12-21週の予告のみで記録対象外。Gemini Titaniumは承認partner限定previewのため引き続き記録対象外。Thinking MachinesのInkling Interactionはlimited preview（US限定playground＋API waitlist）の新規系列候補のまま。Anthropicのself-hosted Claude Managed Agents private betaとAI R&D制限方針はモデル更新ではないため記録しなかった。保留中の判断事項（MiniMax M4の収録可否、NVIDIA SoloSpec adapterの遡及記録、Aleph Alpha Bienenelfe-Miniの新規ページ化、Perplexity Hydra 1 Flashの新規系列化）は新証拠なく現状維持。

### 2026-12-19 — Gemini Helium／GPT-Live-1.2／Muse Realtime Voice／Ollama v0.40.24／MLX v0.33.0／TensorRT Edge-LLM v0.12.2／llama.cpp開発ビルド b13468まで

- **モデル新規公開3件**: Gemini Helium（2026-12-18、Google、Gemini 4 Hydrogen後継の高速・高効率モデル。1M-token context、入力$1.50 / 出力$7.50でHydrogenと同額、minimal thinking level再導入、Gemini agentの既定モデル）、GPT-Live-1.2 / GPT-Live-1.2 Quip（2026-12-18、OpenAI、full-duplex音声にlive video・画面共有を追加。1.2は有料plan既定、QuipはFree / Go既定、APIでもvideo付き提供）、Muse Realtime Voice（2026-12-17、Meta、前回未収録分の拾い上げ。speech-to-speechモデル`muse-realtime-voice-1.0`をMeta Model API / LiveKit / Pipecatで開発者公開、$0.02/分＋委譲token）。詳細はLLMリリース一覧側（llm-releases/gemini.md、llm-releases/openai-gpt.md、llm-releases/meta-muse.md）。
- **Ollama v0.40.24（正式版、2026-12-17 UTC公開のrcが正式版化）**: MolmoWeb2のlocal実行対応、Clef 2のWindows / Linux対応、OpenAI互換APIのtool calling信頼性改善。あわせてページ未収録だったv0.40.23（Nemotron 3.5 Decision 8B / Clef 2 / d3.1-nano対応、Apple siliconでQwen系高速化）とv0.40.22（MLX runtimeのconversation paging、DeepSeek V4.1 Flash対応）も拾い上げて記録した。[Ollama](inference-engines/ollama/)
- **MLX v0.33.0（正式版、2026-12-18 UTC）**: JIT compilerのops fusion改善と自動checkpointing（`MLX_COMPILE_RECOMPUTE=1`）、opt-inのint8 NAX量子化matmul経路、nvfp4 global_scale対応、CUDA / Metal kernel改善。Ubuntu 22.04 / macOS 14 / Python 3.10向けprebuilt binaryを削除。ページはv0.32.2までしか無くv0.32.3〜v0.32.5未収録の旨を注記した。[MLX](inference-engines/mlx/)
- **TensorRT Edge-LLM v0.12.2（正式版、2026-12-17 UTC）**: RTX Spark（Windows on ARM64）向けnative Python workflow（TensorRT-RTXでのONNX export・checkpoint-direct engine build・Python server）、checkpoint-direct builderへのTensorRT-RTX対応、Cosmos3-Edge policyのWorld-Action Models category新設。[TensorRT Edge-LLM](inference-engines/tensorrt-edge-llm/)
- **llama.cpp開発ビルド b13465〜b13468（2026-12-18 UTC、3件）**: ggml-hipのembedded device code圧縮を既定ONにしてlink失敗を解消したほかは、test分割とjinja dictsort修正のみの小規模な帯。いずれもpre-releaseで、正式版はv1.2.0のまま。[llama.cpp](inference-engines/llama-cpp/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni v0.35.0rc1 / SGLang v1.0.0 / TensorRT-LLM正式版v1.3.0（1.4系はrc7まででRCのみのため記録対象外） / ExLlamaV3 v1.7.4 / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX-LM v0.32.2 / ROCm rocm-7.14.0 / DeepSpeed v0.20.3 / Megatron系 core_v0.21.0 / Modular MAX v26.8.0 / torchtitan v0.4.0 / HF Transformers v5.27.1 / KTransformers v0.7.2 / mistral.rs v0.9.5 / ONNX Runtime GenAI v0.20.0 / OpenVINO GenAI 2026.5.1.0 / TGI v3.3.7 / Accelerate v1.16.0）と、収録済みLLM系列のうち上記以外の系列（Qwen / DeepSeek / Gemma / Llama / GLM / Kimi / MiniMax / Phi / Claude / Grok / MiniCPM / StepFun / Liquid AI / Recursive / Microsoft MAI / NVIDIA Nemotron / Mistral）に重要更新なし。Grok 4.8は「来週」予告のため記録対象外。Gemini Titaniumは承認partner限定previewのため引き続き記録対象外。新規系列候補としてThinking MachinesのInkling Interaction（limited preview）を確認したが、llm-releases/ に同系列ページがないため記録しなかった。保留中の判断事項（MiniMax M4の収録可否、NVIDIA SoloSpec adapterの遡及記録、Aleph Alpha Bienenelfe-Miniの新規ページ化、Perplexity Hydra 1 Flashの新規系列化）は現状維持。

### 2026-12-18 — Mistral 5 Nano / Flash Preview／Megatron Core 0.21.0／Modular MAX v26.8／llama.cpp開発ビルド b13435まで

- **モデル新規公開1件**: Mistral 5 Nano Preview / Mistral 5 Flash Preview（2026-12-17、Mistral AI、通称NemoChonk。NVIDIAとのNemotron Coalitionで共同事前学習したopen-weight MoE。Nano総95.2B / active 6.7BでH100 1枚、Flash総422.1B / active 24.1B。1M-token context、text + image入力、Mistral 5 Ecosystem Open-Weight License）。あわせてGemini Live 1 / Gemini Live Duplex 1（2026-12-16発表、前回未収録分の拾い上げ）もLLMリリース側へ記録した。詳細はLLMリリース一覧側（llm-releases/mistral.md、llm-releases/gemini.md）。
- **Megatron Core 0.21.0（正式版、2026-12-17 UTC）**: min-memory DSA attention kernelとKPool DSA indexer・NoPE MLA・FP8 precision制御、routing replayのasynchronous scheduling対応、dense / expert独立のMFSDP sharding policyとMFSDP v2へのMuon（sharded momentum）追加、inference CUDA GraphのShortcut MoE対応、expert tensor parallelism、disaggregated inferenceのend-to-end経路等。benchmark数値は公式release noteに示されていない。[Megatron-Core](training-frameworks/megatron-core/)
- **Modular MAX v26.8 / Mojo 1.3.0（正式版、2026-12-17 UTC）**: Kimi K3 / K3.1・Mistral Large 4・DeepSeek-V4.1-Flash等の新規model対応、PyTorch-like model API（`max.nn` 等）のexperimental卒業、AutoModel / AutoPipeline、Rust製serving engine（beta）の `max serve` 既定化、experimentalな `max quantize`（NVFP4 / MXFP8 / MXFP4）と `max export`。空cacheからのcompile最大3.85倍はtested configurationsでのModular報告値。[Modular MAX](inference-engines/modular-max/)
- **llama.cpp開発ビルド b13391〜b13435（2026-12-16〜17 UTC、28件）**: `--moe-cache-fit` によるMoE cache引数の自動決定、Aion Instruct対応、quantizeのdegrade-one delta-KL自動型割り当て改善、Gate/Up/Swiglu fusion有効化、Vulkanの生成epilogue fusionとIQ1/IQ2 integer-dot matmul化（数値はArc A770M固有の条件付き値）、OpenCLのAdreno binary kernel library Android対応等。いずれもpre-releaseで、正式版はv1.2.0のまま。[llama.cpp](inference-engines/llama-cpp/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni v0.35.0rc1 / SGLang v1.0.0 / TensorRT-LLM正式版v1.3.0（1.4系はrc7まででRCのみのため記録対象外） / TensorRT Edge-LLM v0.12.1 / ExLlamaV3 v1.7.4 / Ollama正式版v0.40.22（v0.40.24-rc0はRCのみのため記録対象外） / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.32.5・MLX-LM v0.32.2 / ROCm rocm-7.14.0 / DeepSpeed v0.20.3 / torchtitan v0.4.0 / HF Transformers v5.27.1 / KTransformers v0.7.2 / mistral.rs v0.9.5 / ONNX Runtime GenAI v0.20.0 / OpenVINO GenAI 2026.5.1.0 / TGI / Accelerate v1.16.0）と、収録済みLLM系列のうち上記以外の系列（Qwen / DeepSeek / Gemma / Llama / GLM / Kimi / MiniMax / Phi / Claude / Grok / MiniCPM / StepFun / Liquid AI / Meta Muse / Recursive / Microsoft MAI / OpenAI GPT / NVIDIA Nemotron）に重要更新なし。Gemini Titaniumは承認partner限定previewのため引き続き記録対象外。保留中の判断事項（MiniMax M4の収録可否、NVIDIA SoloSpec adapterの遡及記録、Aleph Alpha Bienenelfe-Miniの新規ページ化、Perplexity Hydra 1 Flashの新規系列化）は現状維持。

### 2026-12-17 — llama.cpp v1.2.0／開発ビルド b13385まで

- **llama.cpp v1.2.0（正式版、2026-12-16 UTC）／開発ビルド b13355〜b13385**: 正式版がv1.1.1からv1.2.0へ進んだ（clef-2・Cohere Transcribe 2.0・Nemotron 3.5 Decision 8B BF16・Spark 2.5向けDSpark draftの対応追加、Kolibri→Bienenelfe改名、MoE cache拡張（graph内expert lookup・pipelined direct I/O・prefill scratch再利用）、draft contextのcompute buffer共有、llama-server service mode、ggml v1.3.0等）。開発ビルドではserver disk cache、looped MoEのexpert bank重複排除、CPU tiled flash attentionの量子化・非対称KV対応等。[llama.cpp](inference-engines/llama-cpp/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni v0.35.0rc1 / SGLang v1.0.0 / TensorRT-LLM正式版v1.3.0（1.4系はrc7まででRCのみのため記録対象外） / TensorRT Edge-LLM v0.12.1 / ExLlamaV3 v1.7.4 / Ollama正式版v0.40.22（v0.40.23系はRCのみ） / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.32.5・MLX-LM v0.32.2 / ROCm rocm-7.14.0 / DeepSpeed v0.20.3 / Megatron系 core_v0.20.1 / torchtitan v0.4.0 / HF Transformers v5.27.1）と、収録済みLLM系列（Qwen / DeepSeek / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Claude / Gemini / Grok / MiniCPM / StepFun / Liquid AI / Meta Muse / Recursive / Microsoft MAI / OpenAI GPT）に重要更新なし。新規系列候補としてPerplexity Hydra 1 Flash（2026-12-16、321B MoEのopen-weight research model、HF model cardで存在を確認）を確認したが、llm-releases/ に同系列ページがないため記録しなかった。保留中の判断事項（MiniMax M4の収録可否、NVIDIA SoloSpec adapterの遡及記録、Aleph Alpha Bienenelfe-Miniの新規ページ化）は現状維持（llama.cpp v1.2.0のKolibri→Bienenelfe改名はフレームワーク側の記録であり、Bienenelfe-Miniのページ化判断とは別に扱う）。

### 2026-12-16 — Nemotron 3.5 Decision／llama.cpp開発ビルド b13350まで

- **モデル新規公開1件**: Nemotron 3.5 Decision 8B（2026-12-15、NVIDIA、NVIDIA初のdecision model。総8.49B、text生成をせずstate・質問・選択肢から各選択肢の確率を1回のforwardで返す。最大131,072-token入力、BF16 / NVFP4重みをOpenMDW-1.1で公開）。詳細はLLMリリース一覧側（llm-releases/nvidia.md）。
- **llama.cpp開発ビルド b13298〜b13350（2026-12-15 UTC）**: Vulkanのnative FP8行列積（cooperative matrix）、CUDA Blackwell向けMoE MMQ tile拡大、VulkanのAMD GCN向けn-first量子化行列積、CUDA BF16 RMS_NORM高速化とrope融合等。いずれもpre-releaseで、正式版はv1.1.1のまま。[llama.cpp](inference-engines/llama-cpp/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni v0.35.0rc1 / SGLang v1.0.0 / TensorRT-LLM正式版v1.3.0（1.4系はrc7まででrcのみのため記録対象外） / TensorRT Edge-LLM v0.12.1 / ExLlamaV3 v1.7.4 / Ollama正式版v0.40.22（v0.40.23-rc0は公開候補版のみ） / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.32.5・MLX-LM v0.32.2 / ROCm rocm-7.14.0 / DeepSpeed v0.20.3 / Megatron系 core_v0.20.1 / torchtitan v0.4.0 / HF Transformers v5.27.1）と、収録済みLLM系列（Qwen / DeepSeek / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Claude / Gemini / Grok / MiniCPM / StepFun / Liquid AI / Meta Muse / Recursive / Microsoft MAI / OpenAI GPT）に重要更新なし。MiniMax-M4-Highspeed（2026-12-14 UTC発表、公式pricing docsでmodel ID・価格を確認）は、土台のMiniMax M4自体が未収録のままの保留中の判断事項（2026-12-10 run記録）に関連するため、M4の判断と合わせて現状維持とし記録しなかった。新規系列候補としてInternLM Sage-Decision-1.5（2026-12-15）を確認したが、llm-releases/ に同系列ページがないため記録しなかった。保留中の判断事項2件（NVIDIA SoloSpec adapterのnvidiaページへの遡及記録、Aleph Alpha Bienenelfe-Miniの新規ページ化）は本runでは適用せず現状維持とした。

### 2026-12-15 — DeepSeek-V4.1-Flash-1214／llama.cpp開発ビルド b13269まで

- **モデル新規公開1件**: DeepSeek-V4.1-Flash-1214（2026-12-14、DeepSeek、V4.1-Flashの後継snapshot。並列tool callによるend-to-end task時間の短縮、computer use / coding強化、重みはMIT licenseで公開、context 1M-token）。詳細はLLMリリース一覧側（llm-releases/deepseek.md）。
- **llama.cpp開発ビルド b13263〜b13269（2026-12-14 UTC）**: CUDA tile kernelのq4_0 / q8_0 KV cache対応、Vulkan shaderのon-demand compile、Turing未満NVIDIA GPU向けconv2dのSIMT implicit GEMM経路、Hexagon HVX最適化等。いずれもpre-releaseで、正式版はv1.1.1のまま。[llama.cpp](inference-engines/llama-cpp/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni v0.35.0rc1 / SGLang v1.0.0 / TensorRT-LLM正式版v1.3.0（1.4系はrc6まででrcのみ） / TensorRT Edge-LLM v0.12.1 / ExLlamaV3 v1.7.4 / Ollama正式版v0.40.22（v0.40.23-rc0は2026-12-14 UTCの公開候補版のみで正式版ではないため記録対象外） / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.32.5・MLX-LM v0.32.2 / ROCm / DeepSpeed v0.20.3 / Megatron系 / torchtitan / HF Transformers v5.27.1）と、収録済みLLM系列（Qwen / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Nemotron（nvidia） / Claude / Gemini / Grok / MiniCPM / StepFun / Liquid AI / Meta Muse / Recursive / OpenAI GPT）に重要更新なし。新規系列候補としてFish Audio Realtime1-Mini（2026-12-14、全二重voice agent、llm-releases/ に同系列ページなし）を確認したが、本期間の更新としては記録しなかった。保留中の判断事項2件（NVIDIA SoloSpec adapterのnvidiaページへの遡及記録、Aleph Alpha Bienenelfe-Miniの新規ページ化）は本runでは適用せず現状維持とした。

### 2026-12-14 — ExLlamaV3 v1.7.4

- **ExLlamaV3 v1.7.4（正式版、2026-12-13 UTC）**: multi-GPU構成でのQSA / DSA sysmem offload修正（v1.7.3で追加したoffload経路の適用範囲拡大）とhot-token pool追加。release noteはこの1項目のみで、条件付きの速度数値は公表されていない。[ExLlama](inference-engines/exllama/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni v0.35.0rc1 / SGLang v1.0.0 / TensorRT-LLM正式版v1.3.0（1.4系はrc6まででrcのみ） / TensorRT Edge-LLM v0.12.1 / llama.cpp（GitHub releases APIで確認できる最新のpre-releaseはb13171（2026-12-11 UTC）で、本期間に新規releaseなし） / Ollama v0.40.22 / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.32.5・MLX-LM v0.32.2 / ROCm / DeepSpeed v0.20.3 / Megatron系 / torchtitan / HF Transformers v5.27.1）と、収録済みLLM系列（Qwen / DeepSeek / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Nemotron（nvidia） / Claude / Gemini / Grok / MiniCPM / StepFun / Liquid AI / Meta Muse / Recursive / OpenAI GPT）に重要更新なし。前期間（2026-12-12 UTC）の項目として、NVIDIAのNemotron 3.5 Lightning 30B-A3B向けSoloSpec adapter（投機的デコード用LoRA adapter、model card上のrelease date 2026-12-12）と、新規系列候補のAleph Alpha Bienenelfe-Mini（2026-12-12公開、llm-releases/ に同系列ページなし）を確認したが、本期間の更新としては記録せず、判断事項として親runへ上げた。

### 2026-12-13 — ExLlamaV3 v1.7.3／vLLM-Omni v0.35.0rc1

- **ExLlamaV3 v1.7.3（正式版、2026-12-12 UTC）**: 新モデル対応（Nanbeige、SenseNova Loop）、n-gram embedding向けsysmem cacheとQSA / DSA cacheのsysmem offloading、MLA model cache（GLM-5.3等）のVRAM使用量削減、dynamic draft sizing改善、RTX 3090のprefill regression修正。条件付きの速度数値は公表されていない。[ExLlama](inference-engines/exllama/)
- **vLLM-Omni v0.35.0rc1（公開候補版、2026-12-12 UTC）**: vLLM 0.35.0へ整合する最初のRC（pre-release、production useは公式に非推奨）。Vidu S3でrefiner向けopt-in CUDA graph、SM90 INT8 GEMM、opt-in W8A8 FP8 linear経路を追加。[vLLM-Omni](inference-engines/vllm-omni/)
- その他の監視対象フレームワーク（vLLM v0.35.0 / SGLang v1.0.0 / TensorRT-LLM正式版v1.3.0（1.4系はrc6まででrcのみ） / TensorRT Edge-LLM v0.12.1 / llama.cpp（GitHub releases APIで確認できる最新のpre-releaseはb13171（2026-12-11 UTC）で、本期間に新規releaseなし。詳細はresult.jsonのsummary参照） / Ollama v0.40.22 / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.32.5・MLX-LM v0.32.2 / ROCm / DeepSpeed v0.20.3 / Megatron系 / torchtitan / HF Transformers）と、収録済みLLM系列（Qwen / DeepSeek / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Nemotron（nvidia） / Claude / Gemini / Grok / MiniCPM / StepFun / Liquid AI / Meta Muse / Recursive / OpenAI GPT）に重要更新なし。新規系列候補としてThinking MachinesのInkling 2 Mini Base（base checkpointの新規公開）があったが、llm-releases/ に同系列ページがないため今回は記録せず、判断事項として親runへ上げた。

### 2026-12-12 — llama.cpp開発ビルド b13171まで／GPT-6.3 Astra

- **llama.cpp開発ビルド b13155〜b13171（2026-12-11 UTC）**: VulkanのLIGHTNING_INDEXERをFP16非対応deviceへ対応させ1次元k_tile化でRADV比2〜3倍（条件付き値）、RPC serverでcustom opを実行しないsecurity / crash修正、ggml-cpuのRVVによるF16 / F8_E4M3 dot product。いずれもpre-releaseで、正式版はv1.1.1のまま。（2026-12-13訂正: 初版の b13190 までの範囲と b13173以降帰属の変更は一次情報で確認できず取り消した。詳細は llama.cpp ページの訂正注記。）[llama.cpp](inference-engines/llama-cpp/)
- **モデル新規公開1件**: GPT-6.3 Astra（2026-12-11、OpenAI、GPT-6世代の新flagship。音声・動画の直接知覚、persistent mode、API価格据え置き）。詳細はLLMリリース一覧側（llm-releases/openai-gpt.md）。あわせてOpenAI APIではGPT-5系（gpt-5 / mini / nano / pro）とo3系（o3 / o3-pro）が2026-12-11にshutdownした（推奨移行先はgpt-6.2-sol等）。その他の監視対象フレームワーク（vLLM v0.35.0 / SGLang v1.0.0 / TensorRT-LLM正式版v1.3.0（1.4系はrcのみ） / TensorRT Edge-LLM / Ollama v0.40.22 / ExLlamaV3 v1.7.2 / LightLLM / LMDeploy v0.18.0 / MLX・MLX-LM / ROCm / DeepSpeed / Megatron系 / torchtitan / HF Transformers）と、収録済みLLM系列（Qwen / DeepSeek / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Nemotron（nvidia） / Claude / Gemini / Grok / MiniCPM / StepFun / Liquid AI / Meta Muse / Recursive）に重要更新なし。Gemini APIのGemini 4向けcache書込み課金（2027-01-12開始予定の予告）は実施前の料金予告のため記録対象外とした。

### 2026-12-11 — llama.cpp開発ビルド b13154まで／ExLlamaV3 v1.7.2／Gemini Transcribe 1

- **llama.cpp開発ビルド b13130〜b13154（2026-12-10 UTC）**: DeepSeek-V4.1（deepseek41）のprompt processing最適化とDSpark対応、DSV4 hc_pre / hc_postのBF16対応、qwen4expのPLE conv直接経路、moe-cacheのgraph内lookup / fill、VulkanのRDNA3 + RADV向けMMQ magic bias無効化（gemma-4-26B-A4B Q4_0のpp4096で526→567 tok/s、Radeon 890Mでの条件付き値）等。いずれもpre-releaseで、正式版はv1.1.1のまま。[llama.cpp](inference-engines/llama-cpp/)
- **ExLlamaV3 v1.7.2（2026-12-10 UTC、正式版）**: looped model（Inkling-2）向けDFlash2対応、autotuneの高速化・高精度化。[ExLlama](inference-engines/exllama/)
- **モデル新規公開1件**: Gemini Transcribe 1 / Gemini Transcribe Live 1（2026-12-10、Google、Gemini Audio系の音声認識モデル）。詳細はLLMリリース一覧側（llm-releases/gemini.md）。あわせてGemini APIでは gemini-omni-1.1-flash がdeprecatedとなり、2026-12-10からrequestは gemini-omni-1.2-flash へ自動routingされる（1.2 Flashの料金適用）。その他の監視対象フレームワーク（vLLM v0.35.0 / SGLang v1.0.0 / TensorRT-LLM正式版v1.3.0（1.4系はrc6等の公開候補のみ） / TensorRT Edge-LLM / LightLLM / LMDeploy v0.18.0 / MLX・MLX-LM / ROCm / DeepSpeed / Megatron系 / torchtitan / HF Transformers）と、収録済みLLM系列（Qwen / DeepSeek / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Nemotron（nvidia） / GPT / Claude / Gemini（上記以外） / Grok / MiniCPM / StepFun / Liquid AI / Meta Muse / Recursive）に重要更新なし。

### 2026-12-10 — llama.cpp開発ビルド b13129まで

- **llama.cpp開発ビルド b13084〜b13129（2026-12-09 UTC）**: gated delta net向けCUDA fusion（SSM_CONV等の単一kernel化とGDN prologue畳み込み）、Vulkanのtopk_moe register常駐化とPowerVR実験対応、GCN（RADV）向け128x128 tileでprefill最大16%高速化（Vega 20測定の条件付き値）、DeepSeek-V4系HC_POST融合、Inkling 2のrel-bias CUDA融合、serverのcontext checkpoint間引きとApple向けstate blobのmemory修正等。いずれもpre-releaseで、正式版はv1.1.1のまま。[llama.cpp](inference-engines/llama-cpp/)
- **モデル新規公開は0件**。その他の監視対象フレームワーク（vLLM v0.35.0 / vLLM-Omni / SGLang v1.0.0 / TensorRT-LLM v1.3.0正式版（1.4系は公開候補版のみ） / TensorRT Edge-LLM / LightLLM / LMDeploy v0.18.0 / ExLlamaV3 v1.7.1 / MLX・MLX-LM / ROCm / DeepSpeed / Megatron系 / torchtitan）と、収録済みLLM系列（Qwen / DeepSeek / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Nemotron（nvidia） / GPT / Claude / Gemini / Grok / MiniCPM / StepFun / Liquid AI / Meta Muse / Recursive）に重要更新なし。Ollama v0.40.22正式版（2026-12-08 UTC）は変更が小規模（Inkling 2 MiniのMetal高速化、mlxrunnerのinactive conversation cache永続化、Qwen4のreasoning effort表示）なため記録対象外とした。

### 2026-12-09 — vLLM v0.35.0／llama.cpp開発ビルド b13083まで

- **vLLM v0.35.0（2026-12-08 UTC、正式版）**: 新モデル対応（Kimi K3.1 Pro、Tencent HY4 / HY4 Flash、Inkling 2 Small / Mini、Nemotron Shortcut、Nemotron Labs Diffusion、LFM3-Omni、MiniCPM5、Granite Docling、ShieldGemma 2等）とDeepSeek-V4.1のA100 / H100対応を追加。既定はPython 3.14、CUDA 13.2.1（FlashInfer 0.7.6.post1）、ROCm 10.1へ移行。Mamba1・DBRX・TeleChat系等の削除を含む。性能値は著者報告・条件付き（GB300のGLM-5.3-FlashでE2E throughput +27.0%等）。[vLLM](inference-engines/vllm/)
- **llama.cpp開発ビルド b13057〜b13083（2026-12-08 UTC）**: CUDAのq8_0 KV cache向けsparse Flash Attention decode（b13077）、MetalのF8_E4M3 KV向けsparse FA path、SYCLのweight scale対応等。いずれもpre-releaseで、正式版はv1.1.1のまま、一般モデルの速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)
- **モデル新規公開は0件**。vLLMの新規対応モデルはフレームワーク側の対応追加として記録し、新規LLM公開としては数えない。本attemptで記録する更新は上記2件。

### 2026-12-08 — llama.cpp開発ビルド b13056まで／ExLlamaV3 v1.7.1／Transformers v5.27.0／Qwen4-35B-A3B MTP weights更新

- **llama.cpp開発ビルド b13035〜b13056（2026-12-07 UTC）**: Vulkan Flash Attentionのsplit_k・MLA最適化とIQ4_NL scalar MMQ、Lightning indexerのF8_E4M3対応（Metal / CUDA）、Metalのdirect mul_mm tensor path、CUDAのQwen4 experimental向け3演算融合、serverのAnthropic向けnamed tool support等。いずれもpre-releaseで、正式版はv1.1.1のまま。Vulkan MLAの数値はRTX 5090の限定測定で、RTX 4070では誤差範囲内とされる。[llama.cpp](inference-engines/llama-cpp/)
- **ExLlamaV3 v1.7.1（2026-12-07 UTC、正式版）**: 大きなchunk sizeでのVRAM overheadを大幅削減、Windows wheelのCPU kernelsをClang buildへ変更、Hy4のTP修正、tokenizer修正、GB10 / DGX Spark向けtuning等。削減量・速度の数値は未公表。[ExLlama](inference-engines/exllama/)
- **Transformers v5.27.0（2026-12-07 UTC、正式版）**: Cohere ASR v2のモデル実装追加、Flash Attentionのmask overlay条件でのraise化等のbreaking changes、MXFP4 GPT-OSS向けMegaBlocks MoE kernelのCPU / XPU復旧、Qwen4系のoffload・MTP修正等。速度倍率は未公表。[Transformers](inference-engines/hugging-face-transformers/)
- **Qwen4-35B-A3B MTP weights更新（2026-12-07 UTC、LLMリリース側のQwen系ページに記録）**: BF16版とFP8版でMTP（複数token予測）weightsを差し替え（FP8版はmodel card更新を含む）。MTP weights更新（変更詳細・性能差は一次情報に未公表）で、新規モデル公開ではない。
- **モデル新規公開は0件**。その他の監視対象フレームワーク（vLLM v0.34.0 / vLLM-Omni v0.34.0 / SGLang v1.0.0 / TensorRT-LLM v1.3.0正式版（v1.4.0rc5は公開候補版のみ） / TensorRT Edge-LLM v0.12.1 / Ollama v0.40.21正式版（v0.40.22-rc0は公開候補版のみ） / LightLLM v1.2.0 / LMDeploy v0.18.0 / MLX v0.32.5 / MLX-LM v0.32.2）と、Qwen以外の収録済みLLM系列に重要更新なし。

### 2026-12-07 — llama.cpp開発ビルド b13034まで

- **llama.cpp開発ビルド b13020〜b13034（2026-12-06 UTC）**: HexagonのGated Delta Net最適化・混合量子化fused matmul、moe-cacheのexpert読み出しpipelined化、MetalのF8_E4M3 native対応、CUDAのMoE無効slot skip等。いずれもpre-releaseで、正式版はv1.1.1のまま、速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)
- **モデル新規公開は0件**。その他の監視対象フレームワーク（vLLM v0.34.0 / vLLM-Omni v0.34.0 / SGLang v1.0.0 / TensorRT-LLM v1.3.0正式版（v1.4.0rc5は公開候補版のみ） / TensorRT Edge-LLM v0.12.1 / Ollama v0.40.21正式版（v0.40.22-rc0は公開候補版のみ） / LightLLM v1.2.0 / ExLlamaV3 v1.7.0 / LMDeploy v0.18.0 / MLX v0.32.5 / MLX-LM v0.32.2 / ROCm 7.14.0 / DeepSpeed v0.20.2 / Megatron Core core_v0.20.1 / torchtitan v0.4.0）と、収録済みLLM系列（Qwen / DeepSeek / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Nemotron（nvidia） / GPT / Claude / Gemini / Grok / MiniCPM / StepFun / Liquid AI / Meta Muse / Recursive）に重要更新なし。HF上の既存repo修正（nvidia Nemotron-Labs-Sigma-distill系のファイル更新＝2026-11-12公開分の再掲）は新規LLM公開として記録しない。OpenAI GPT-6.2 Cyber（2026-12-01発表）は適格顧客向けearly access予告の段階でmodel ID・価格・system card未公表のため、正式公開として記録しない。xAI Grok 4.8はティザーのみで未公開。

### 2026-12-06 — SGLang v1.0.0／TensorRT Edge-LLM v0.12.1／llama.cpp開発ビルド b13019まで

- **SGLang v1.0.0（正式版、2026-12-04 UTC）**: 0.5系を統合した初の1.x正式版（1,835 PRs）。非推奨flag・環境変数の削除、honorできない設定の起動停止／4xx化、管理routeへの `--admin-api-key` 必須化等のbreaking changeを含む。Rust製sgl-router 0.1.0がsgl-model-gatewayを置き換え、Rust frontend server（実験的）とhybrid model向けunified memory pool（実験的）を追加。新規対応12モデルとCambricon MLU対応も含む。性能値は条件付きの著者報告（DeepSeek-V4.1-Flash PD・GB300でGPU当たり最大+59%等）。[SGLang](inference-engines/sglang/)
- **TensorRT Edge-LLM v0.12.1（正式版、2026-12-05 UTC）**: Qwen4-35B-A3B対応（NVFP4 baseでDFlash2 / DDTree speculative decoding）、LiquidAI LFM2.5-2.6B / LFM3-1.7BのFP16対応、生成penalty追加、speculative decodingのmemory削減、TensorRT 11 wheel payload（Jetson Thor / DGX Spark）追加。[TensorRT Edge-LLM](inference-engines/tensorrt-edge-llm/)
- **llama.cpp開発ビルド b13001〜b13019（2026-12-05 UTC）**: Qwen4系MTPのmatmul統合・draft-vocabulary trim、gated-attention系の早期token crop、Hexagon FlashAttention / CUDA F8_E4M3 MMQ等のbackend kernel改善、RPCのrdma_cm対応。正式版はv1.1.1のまま、速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)
- **モデル新規公開は0件**。Ollama v0.40.22-rc0は公開候補版のみで正式版はv0.40.21のまま、TensorRT-LLM v1.4.0rc5も公開候補版のみで正式版はv1.3.0のまま。その他の監視対象（vLLM v0.34.0 / TensorRT-LLM v1.3.0正式版 / Transformers v5.26.0 / ExLlamaV3 v1.7.0 / LMDeploy v0.18.0 / vLLM-Omni v0.34.0 / MLX v0.32.5 / MLX-LM v0.32.2 / DeepSpeed v0.20.2 / OpenVINO GenAI 2026.5.0.0 / ROCm 7.14.0等）と、収録済みLLM系列（Qwen / DeepSeek / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Nemotron / GPT / Claude / Gemini / Grok / MiniCPM / StepFun / Liquid AI）に重要更新なし。HF上の既存repo修正（nvidia Nemotron-Labs-Sigma-distill系のファイル更新＝2026-11-12公開分の再掲、openbmb MiniCPM5-15B-A2.5BのGGUF変種追加）は新規LLM公開として記録しない。

### 2026-12-05 — Qwen4-35B-A3B公開／llama.cpp v1.1.1／Transformers v5.26.0／Ollama v0.40.21／ExLlamaV3 v1.7.0

- **Qwen4-35B-A3B（2026-12-04 UTC、重み公開）**: Qwen4系列初のopen-weightモデル（LLMリリース側のQwen系ページに記録）。以下のフレームワーク更新はいずれもこの公開への同日対応が中心。
- **llama.cpp v1.1.1（正式版、2026-12-04 UTC）＋開発ビルドb13000まで**: Qwen4-35B-A3B対応、decision-model向けバッチAPIの再構成（改名を含むAPI変更）、ggml v1.2.0更新等。速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)
- **Transformers v5.26.0（2026-12-04 UTC、正式版）**: Qwen4実装の追加と、RotaryEmbedding改名・Indexerリファクタのbreaking change 2件、カーネル移行（mamba-ssm v6 / flash-attn4 v2）。[Transformers](inference-engines/hugging-face-transformers/)
- **Ollama v0.40.21（2026-12-04 UTC、正式版）**: Qwen4-35B-A3Bが利用可能に。内蔵llama.cppをb12973へ更新。[Ollama](inference-engines/ollama/)
- **ExLlamaV3 v1.7.0（2026-12-04 UTC、正式版）**: Qwen4 variants対応、ROCmリグレッション修正、dense prefill等の性能改善（定量値なし）。[ExLlama](inference-engines/exllama/)
- その他の監視対象（vLLM v0.34.0 / SGLang v0.5.23 / TensorRT-LLM v1.3.0正式版 / LMDeploy v0.18.0 / MLX v0.32.5 / MLX-LM v0.32.2 / DeepSpeed v0.20.2 / OpenVINO GenAI 2026.5.0.0 / ROCm 7.14.0等）と、Qwen以外のLLM系列（DeepSeek / Gemma / Llama / Mistral / GLM / Kimi / MiniMax / Phi / Nemotron / GPT / Claude / Gemini / Grok / MiniCPM / StepFun / Liquid AI）に重要更新なし。

### 2026-12-04 — llama.cpp開発ビルド b12969まで

- **llama.cpp開発ビルド b12932〜b12969（2026-12-03 UTC）**: Vulkan Flash AttentionへのKV rows対応とSSM_SCAN最適化／coopmat2対応、ggml内部演算の追加とBF16対応可否判定の厳格化、ARM SVEの量子化GEMV、OpenVINO 2026.5更新等。正式版はv1.1.0のまま、速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)

### 2026-12-03 — llama.cpp開発ビルド b12931まで／ExLlamaV3 v1.6.9

- **llama.cpp開発ビルド b12910〜b12931（2026-12-02 UTC）**: RPCのSUPPORTS_OP（遠隔backendの演算対応を実graphで問い合わせ）、RDNAでのMMA Flash Attention（maskなしattention）、CUDAのNVFP4向けfew-row MMQ、serverのcheckpoint replayでの再検証回避等。正式版はv1.1.0のまま、速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)
- **ExLlamaV3 v1.6.9（2026-12-02 UTC、正式版）**: batch size 8超でのbatching改善、Inkling2のdisk caching修正、その他bugfix。速度倍率は未公表。[ExLlama](inference-engines/exllama/)
- **モデル新規公開は0件**。HF上の既存repo修正（nvidia Nemotron-3.5-Transcribe / Nemotron-4-340B系、LiquidAI LFM3系）は新規LLM公開として記録しない。Transformers v5.25.1（2026-12-02）はkernels互換調整と修正中心のpatch releaseのため掲載方針により記録対象外とし、TensorRT-LLM v1.4.0rc5は公開候補版のみで正式版はv1.3.0のまま。vLLM v0.34.0 / SGLang v0.5.23 / Ollama v0.40.19 / LMDeploy v0.18.0 / vLLM-Omni v0.34.0 / MLX v0.32.5 / MLX-LM v0.32.2 / DeepSpeed v0.20.2 / OpenVINO GenAI 2026.5.0.0 / ROCm 7.14.0 が引き続き最新正式版。

### 2026-12-02 — llama.cpp開発ビルド b12909まで／ExLlamaV3 v1.6.8／Transformers v5.25.0

- **llama.cpp開発ビルド b12871〜b12909（2026-12-01 UTC）**: VulkanのFP8 / scaled matmul対応とGQA向けsplit-K、SWA KV cellの共有再利用、CUDA vec Flash Attentionのkv_rows経由読出し、実験的HRX backend等。正式版はv1.1.0のまま、速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)
- **ExLlamaV3 v1.6.8（2026-12-01 UTC、正式版）**: draft / targetで別々のoffloading設定、CPU offloading改善、Inkling / HYV4Flash対応、Gemma4-assistantでのTP許可等。速度倍率は未公表（chartのみ）。[ExLlama](inference-engines/exllama/)
- **Hugging Face Transformers v5.25.0（2026-12-01 UTC、正式版）**: kernelsが既定依存・既定有効化されHub kernel自動読込とFlash Attentionの自動fallbackが既定経路に（breaking、戻すには `use_kernels=False`）。linear attention層のkernel化seam公開、MoEのTP非推奨化等。新モデル追加は本ページ方針により記録対象外。[Transformers](inference-engines/hugging-face-transformers/)
- **モデル新規公開は0件**。HF上の既存repo修正（google cellgemma、mistralai Mistral-Multimodal-Embed-1B / Voxtral-Mini-4B-Realtime-Arabic、moonshotai Kimi-K3、nvidia Kumo-Anomaly / CodonFM / Nemotron-Labs-Image、baidu Unlimited系）は新規LLM公開として記録しない。vLLM v0.34.0 / SGLang v0.5.23 / TensorRT-LLM v1.3.0 / Ollama v0.40.19（v0.40.20-rc0は公開候補版のみ）/ LMDeploy v0.18.0 / vLLM-Omni v0.34.0 / MLX v0.32.5 / MLX-LM v0.32.2 / DeepSpeed v0.20.2 / OpenVINO GenAI 2026.5.0.0 / ROCm 7.14.0 が引き続き最新正式版。

### 2026-12-01 — llama.cpp開発ビルド b12870まで／OpenVINO GenAI 2026.5.0.0

- **llama.cpp開発ビルド b12850〜b12870（2026-11-30 UTC）**: Vulkanで投機的検証tokenとGQA headを1つのFlash Attention row tileへ折り畳み、CONV_2D / 3D性能改善、GCN向けHIP sparse Flash Attention、HexagonのFWHT-32 / Quant Scales対応等。正式版はv1.1.0のまま、速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)
- **OpenVINO GenAI 2026.5.0.0（2026-11-30 UTC、正式版）**: hybrid model向けprefix cachingの投機的デコード拡張、DFlash / DSpark draftのPagedAttention + continuous batching対応、sampled speculative decodingの厳密化、ASR pipeline新設等。速度倍率は未公表。[OpenVINO GenAI](inference-engines/openvino-genai/)
- **モデル新規公開は0件**。HF上のMistral Multimodal Embed 1B・NVIDIA Nemotron系embedding / image modelは既存repoの修正のみで、新規LLM公開として記録しない。vLLM v0.34.0 / SGLang v0.5.23 / TensorRT-LLM v1.3.0 / Ollama v0.40.19（v0.40.20-rc0は公開候補版のみ）/ LMDeploy v0.18.0 / vLLM-Omni v0.34.0 / MLX v0.32.5 / DeepSpeed v0.20.2 / ROCm 7.14.0 が引き続き最新正式版。

### 2026-11-30 — llama.cpp開発ビルド b12849まで／DeepSpeed v0.20.2

- **llama.cpp開発ビルド b12843〜b12849（2026-11-29 UTC）**: MiniCPM5 MoE対応、WebGPUのFlash Attention prefill高速化とMUL_MAT / MUL_MAT_IDへのweight scale適用、HIPのVMM無限loop修正等。正式版はv1.1.0のまま、速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)
- **DeepSpeed v0.20.2（2026-11-28 UTC、正式版）**: subchannel FP8 / INT8量子化学習（nn.Linear / AutoEP experts）、AutoEP + AutoTP foldingのUniversal Checkpointing、rollout decode graphの再利用、ROCm向けquantizer対応等。速度倍率は未公表。[DeepSpeed](training-frameworks/deepspeed/)
- **モデル新規公開は0件**。Ollama v0.40.20-rc0は公開候補版のみで正式版はv0.40.19のまま。vLLM v0.34.0 / SGLang v0.5.23 / TensorRT-LLM v1.3.0（v1.4.0rc4は公開候補版）/ LMDeploy v0.18.0 / vLLM-Omni v0.34.0 / MLX v0.32.5 / LightLLM v1.2.0 / ExLlamaV2 v0.3.2 / ROCm 7.14.0 が引き続き最新正式版。


### 2026-11-29 — llama.cpp開発ビルド b12842まで

- **llama.cpp開発ビルド b12819〜b12842（2026-11-28 UTC）**: Inkling 2のNVFP4 pass-through、CUDAのADD_ID修正とmma Flash Attention調整、HIPのRDNA3.5向けWMMA MMQ、Vulkan coopmat2 GDN最適化、ggmlのCONCAT backward等。正式版はv1.1.0のまま、速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)
- **モデル新規公開は0件**。vLLM v0.34.0 / SGLang v0.5.23 / TensorRT-LLM v1.3.0（v1.4.0rc4は公開候補版）/ Ollama v0.40.19 / LMDeploy v0.18.0 / vLLM-Omni v0.34.0 / MLX v0.32.5 / LightLLM v1.2.0 / ExLlamaV2 v0.3.2 / DeepSpeed v0.20.1 / ROCm 7.14.0 が引き続き最新正式版。


### 2026-11-28 — Ollama v0.40.19（正式版）／ llama.cpp開発ビルド b12818まで

- **Ollama v0.40.19（2026-11-26 UTC、正式版）**: Inkling 2のshort history高速化とdraft proposal改善、mlxrunnerのEngram history buffer compact化（Apple系MLX経路のmemory削減）、内蔵llama-server更新。速度倍率は未公表。[Ollama](inference-engines/ollama/)
- **llama.cpp開発ビルド b12792〜b12818**: ggmlのFP8 / NVFP4量子化scale対応、CUDA / HIPのindexed bias付きFlash Attention、moe-cacheの別backend expert対応、recurrent stateのin-place読み取り等。正式版はv1.1.0のまま。[llama.cpp](inference-engines/llama-cpp/)
- **モデル新規公開は0件**。vLLM v0.34.0 / SGLang v0.5.23 / TensorRT-LLM v1.3.0 / LMDeploy v0.18.0 / vLLM-Omni v0.34.0 / MLX v0.32.5 が引き続き最新正式版。


### 2026-11-27 — llama.cpp v1.1.0（正式版）

- **llama.cpp v1.1.0（2026-11-26 UTC）**: 旧 `llama_batch` API の非推奨化と `llama_batch_ext` への移行、DFlash投機的デコードの方式別分割、量子化の target_bpw / target_size 自動指定、server の slot scheduling refactor を含む正式版。開発ビルドは b12791 まで進んだ。速度倍率は未公表。[llama.cpp](inference-engines/llama-cpp/)
- **モデル新規公開は0件**。vLLM v0.34.0 / SGLang v0.5.23 / TensorRT-LLM v1.3.0 / LMDeploy v0.18.0 / Ollama v0.40.18 が引き続き最新正式版で、Ollama v0.40.19-rc0 は公開候補版のため記録対象外とした。


### 2026-10-20〜21 — DeepSeek / ローカル推論の更新

- **DeepSeek DeepInfer**: DeepSeek-V4.1-Flash向けの公開offline inference runtimeを追加。NVIDIA SM100 / Huawei Ascend 950、Linux等の条件と、公開版にKV cache system・prefill/decode disaggregation・replica load balancerがない点を[個別ページ](inference-engines/deepinfer/)に記録。
- **Ollama v0.40.7 / v0.40.8**: 10月18日と21日の正式版を公開候補版と区別して追記。Flint対応はmacOS限定で、速度改善の測定値とは区別。[Ollama](inference-engines/ollama/)
- **llama.cpp b11800〜b11803**: QSA/DSA/CSA mask演算、SenseNova U1のdense理解枝、FlintForCausalLM等を開発ビルドとして追記。一般的な速度倍率は未提示。[llama.cpp](inference-engines/llama-cpp/)
- **ExLlamaV3 v1.6.4**: model対応、公平なprefill/decode scheduling、TP/shared-memory等の修正を追記。速度・VRAM値は未提示。[ExLlama](inference-engines/exllama/)
- **DeepSeek Recipe**: V4/V4.1向けAPI互換部品として記録し、推論engineやHTTP serviceとは区別。[詳細](integration-libraries/deepseek-recipe.md)
- **Recursive Flint 40B-A2.5B**: model family一覧に追加。BF16配布規模とOllamaのmacOS限定条件は[個別ページ](../llm-releases/recursive.md)を参照。

### 2026-10-10〜12 — 推論基盤・モデル更新
- **Ollama v0.40.3**: v0.40.2の自動モデル移行を処理負荷対策で一時停止。[Ollama](inference-engines/ollama/)
- **llama.cpp b11538〜b11559**: Windowsの丸め修正、Intel SYCLのMoE最適化、OpenCL FlashAttention、MiniCPM-V 4.7先行対応、並列サーバー整合性など。限定環境の実測値をCUDAへ外挿しない。[llama.cpp](inference-engines/llama-cpp/)
- **ExLlamaV3 v1.6.1**: ドラフトとVRAM管理を更新。Windows RTX 4070 SUPER実測は未確認。[ExLlama](inference-engines/exllama/)
- **モデル**: EmbeddingGemma 2の重み公開、Mistral Large 4の有効520億パラメータの正式情報、MiniCPM-V 4.7のチェックポイント確認を反映。[Gemma](../llm-releases/gemma.md) / [Mistral](../llm-releases/mistral.md) / [MiniCPM](../llm-releases/minicpm.md)

### 2026-10-09 — llama.cpp / Ollamaの主要更新（新モデル公開0件）

- **llama.cpp b11480 / b11507**: CPUへ退避したMoE専門家をGPUのLRUキャッシュへ保持。新オプション `--moe-cache-mib`、複数GPU対応。RTX 4090×2の限定ベンチマークでは生成1.74倍に対しプリフィル約9%低下。RAM 32GB環境へ93.7GiBモデルの実測は外挿不可。[b11480](https://github.com/ggml-org/llama.cpp/releases/tag/b11480) / [b11507](https://github.com/ggml-org/llama.cpp/releases/tag/b11507)
- **llama.cpp b11513**: CUDA上位k件選択カーネル（Top-k）を形状別に最適化。演算単体約6.12倍でも生成速度はほぼ不変、対象モデルのプリフィル約1.625倍。[b11513](https://github.com/ggml-org/llama.cpp/releases/tag/b11513)
- **Ollama v0.40.1**: Windows環境におけるClef Flashの2GiB超ファイルオフセットの読込み不具合を修正。一般LLMの推論高速化ではない。[正式版](https://github.com/ollama/ollama/releases/tag/v0.40.1)

### 2026-10-08 — 日次調査で確認した実質更新（モデル新規0件、推論基盤6件）

- **ExLlamaV3 v1.6.0（UTC 10/07）**: AVX2 CPUへの退避高速化、CPUコア割当改善、システムRAM削減、暫定ROCm 10対応（gfx1100+）。[一次資料](https://github.com/turboderp-org/exllamav3/releases/tag/v1.6.0)
- **ExLlamaV3 v1.5.4（UTC 10/03）**: 埋め込み層の量子化・ディスク逐次読込、読み込みとRAM/VRAM効率改善、Transformers 5連携。[一次資料](https://github.com/turboderp-org/exllamav3/releases/tag/v1.5.4)
- **vLLM-Omni v0.31.0rc1（UTC 10/06、公開候補版）**: Rayによる多ノード・段階別GPU配置、転送バックプレッシャー、リアルタイム音声経路を追加。公式nightlyに未解決失敗あり。[一次資料](https://github.com/vllm-project/vllm-omni/releases/tag/v0.31.0rc1)
- **Ollama v0.40.0（UTC 09/25、過去確認漏れ）**: Apple Silicon対応モデルのMLX既定実行を公開候補版から正式版へ更新。[一次資料](https://github.com/ollama/ollama/releases/tag/v0.40.0)
- **llama.cpp b11474 / b11476（UTC 10/07、開発ビルド）**: GLM5-Next MTPグラフ・分割GGUF読込、Metal少行列積の低ビット形式拡張。[b11474](https://github.com/ggml-org/llama.cpp/releases/tag/b11474) / [b11476](https://github.com/ggml-org/llama.cpp/releases/tag/b11476)

### 2026-10-05

#### llama.cpp

- **v0.6.0 — released 2026-10-05 UTC**

  token / embedding混在入力とMTP / deepstack state embeddingを扱う拡張batch API `llama_batch_ext` / `llama_process`、GLM-5.3-Flash 320B hybrid model、Qwen4Exp MTP speculative decodingを追加。backendではMetal F16-KV Flash Attention、Vulkanの量子化K/V向けsparse Flash Attention、CUDA NVFP4 MMQ accumulation最適化を含む。serverにはdecision model向け`/v1/systemone` APIを追加し、ggmlをv0.26.0へ更新した。

  一次資料: https://github.com/ggml-org/llama.cpp/releases/tag/v0.6.0


#### vLLM

- **v0.31.0 — released 2026-10-05 UTC**

  DeepSeek-V4.1-Flash向けFlashMLA mega attention + NVFP4圧縮KV cacheをSM100既定へ移行し、sparse MQA logits、Mega-Gate、decoder boundary fusionを追加。`vllm preload` のGPU weight-cache daemonは量子化・TP shard済みweightをengine再起動間でGPUに保持してCUDA IPCで再利用し、data parallel / MTP draftにも拡張された。Model Runner V2ではdraft-model speculative decoding、DFlash async scheduling等を追加し、大規模servingではMoonEP、prefill context parallelism + DP、DeepEPv2 + sequence parallelism、KV offloading back-pressure detectionを追加。`tokenizer_mode="slow"`削除等のbreaking changeも含む。

  一次資料: https://github.com/vllm-project/vllm/releases/tag/v0.31.0


### 2026-10-02

#### TensorRT-LLM

- **v1.3.0rc29 — released 2026-09-29 UTC / pre-release**

  MLA-backed standalone DSpark drafterをInferact / Kimi K3向けに追加し、Helix speculative verificationをFP8・FP4 MLA・DSpark groupへ拡張。DeepSeek V4向けNVFP4 MLA residual、W4A16 NVFP4 group size 32、Marlin NVFP4 MoE向けTriton top-k combine、MLA context FP8 Q量子化のBMM epilogue fusion、Ray orchestrator経由MNNVL all-reduceも追加した。一方、AutoDeploy統合と公開entry pointは削除されたbreaking changeを含む。正式版前のRCとして扱う。

  一次資料: https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc29

#### Ollama

- **v0.35.0 — released 2026-09-28 UTC**

  `/v1/systemone` でdecision modelを正式に扱えるようになり、通常のtext生成ではなく `choice` / `noul` / `score` と確率・confidenceを返すAPIを追加した。ticket triage、model routing、classification等をOllamaのlocal API内で実行できる。個別Ollamaページには既に収録済みのため、今回は集約ページへ状態を同期する。

  一次資料: https://github.com/ollama/ollama/releases/tag/v0.35.0

### 2026-09-30

#### DeepSeek — Ascend 950向け推論基盤

- **DeepGEMM-Ascend / DeepEP-Ascendを公開**

  DeepSeekがAscend 950向けの推論・MoE実行基盤を公開。`DeepGEMM-Ascend` は既存DeepGEMMとAPI互換でBF16 / FP8 / FP4 GEMM、MQA logits、MegaMoEを扱い、Ascend固有layout・alignment・address計算を抽象化する。`DeepEP-Ascend` はexpert parallelismのtoken dispatch / combine通信をAscend 950へ移植し、NVIDIA版DeepEPと公開APIを揃える。LLM kernel / MoE通信基盤のhardware backend拡張として記録する。

  一次資料: https://github.com/deepseek-ai/DeepGEMM-Ascend / https://github.com/deepseek-ai/DeepEP-Ascend

### 2026-09-23

#### vLLM

- **v0.30.0 — released 2026-09-22 UTC**

  762 commits / 315 contributorsを含む大型release。GPU上に量子化・TP shard済みweightを保持してengine再起動時にCUDA IPCで再利用するFast Start、sparse-MLA decodeでKV pageをpinned host memoryへ退避するHiSparse、Model Runner V2のdual-batch overlap / speculative decoding拡張、Qwen3.8-Flash-NextとKimi K3のkernel最適化、large-scale serving・量子化経路の拡張がまとまって入った。

  一次資料: https://github.com/vllm-project/vllm/releases/tag/v0.30.0

### 2026-10-02

#### SGLang v0.5.21

- **PD role switching / Rust prefix cache / long-context・speculative・MoE経路を大幅更新 — released 2026-10-02**

  prefill / decode instanceを再起動なしで動的切替できるようにし、prefix cacheのRust coreを既定化。DeepSeek-V4.1 long-prompt first-tokenを22%短縮、Kimi K3のPD prefill throughputを20.6%改善。SM100ではNVFP4 KV GenMHA + speculative decodingにより1M contextのdecode-attention kernelを1.355倍高速化。DeepSeek-V4-ProのPD bootstrapではMI355X・1P1D・concurrency 256でmean TTFT 19.4→15.1秒。詳細はSGLang個別ページ。

  一次資料: https://github.com/sgl-project/sglang/releases/tag/v0.5.21

### 2026-09-20

#### vLLM

- **Kimi-K3 routed expert量子化を追加 — merged 2026-09-18 UTC**

  Kimi-K3のMoE routed expertに量子化経路を追加し、`RedHatAI/Kimi-K3-NVFP4-REAP25`で検証した。routed expert側のweight footprintと帯域削減を狙う更新で、PR自体には対応するend-to-end速度比較は提示されていない。

  一次資料: https://github.com/vllm-project/vllm/pull/57430

#### SGLang

- **Ascend A5向けKimi-K3 servingを追加し、圧縮W4A8 MoE・shared-expert dual-stream等を統合 — merged 2026-09-18 UTC**

  compressed W4A8 MXFP4 MoE、shared expertのfine-grained dual-stream、fused QKVG projection、in-situ MX quantization、K3 MLA向けKV NZ、DSpark MTP向けFIA v2、prefill向けchunk KDA kernel等をまとめて導入した。4-node / TP32 / EP32、128K input・1K output・DSpark block 7の提示条件ではmean TTFT 5604.54 ms、mean TPOT 23.02 ms、throughput 47 tok/s。GSM8K 200問ではaccuracy 0.98。

  一次資料: https://github.com/sgl-project/sglang/pull/39589

### 2026-09-17

#### vLLM

- **DeepSeek-V4.1でFlashMLA Mega AttentionとNVFP4圧縮KV cacheを統合 — merged 2026-09-16 UTC**

  FlashMLAのmega-attention backendをDeepSeek-V4.1へ追加し、Q RoPE・sparse attention・inverse RoPE・FP8 castを1 launchへ融合した。圧縮KV recordはNVFP4を使い、従来のFP8系recordより約45%小さい。SM100では対応topologyで既定backendとなり、単一GB300のdecode microbenchmarkではTP1で最大約1.45倍。end-to-end評価ではNVFP4経路と従来FP8経路のaccuracy差はsampling noise内だった。

  一次資料: https://github.com/vllm-project/vllm/pull/56935

#### SGLang

- **DeepSeek-V4.1 low-ratio indexerのRoPE・FP4量子化・packing・cache storeを融合 — merged 2026-09-16 UTC**

  key/queryのRoPE、FP4 fake quantization、68-byte index-K形式へのpacking、paged cache storeを専用CUDA/Triton kernelへまとめた。CUDA・Triton・reference pathで504条件のbyte-level一致を検証しており、DeepSeek-V4.1のFP4 indexerを複数kernelから融合経路へ移す基盤更新。

  一次資料: https://github.com/sgl-project/sglang/pull/39656

#### 新規LLM

- **Gemini 3.8 Live / Gemini 3.8 Live Extended Thinking — 2026-09-15 GA**: GoogleがLive API向けaudio-to-audio model 2種を一般提供。標準Liveは低latency対話、Extended Thinkingはlive audio中のbackground reasoningを重視する。

  一次資料: https://ai.google.dev/gemini-api/docs/changelog

### 2026-09-15

#### vLLM

- **draft model全般へオンライン受理推定を使うadaptive verificationを拡張 — merged 2026-09-15 JST**

  draft logitsの `logit(max q)` から位置別のtoken受理確率をオンライン推定し、MTP / EAGLE3 / DFlash / DFlash2などconfidence headを持たないdraft modelでもverification量を動的に削減できるようにした。concurrency 64の測定ではMiMo-V2.5-Pro + DFlashで平均出力throughput **+19.0%**、Inkling + MTP8で **+17.6%**、Kimi-K2.5 + DFlashで **+44.5%**、Muse-Glimmer + DFlash2で **+14.7%**。DeepSeek-V4-Flashでは学習済みconfidence headと同等以上の識別性能を示し、確率的draftingでthroughput **+2.1%**、median TPOT **-3.8%**。

  一次資料: https://github.com/vllm-project/vllm/pull/52228

- **ROCmのDeepSeek-V4.1でmHC postとdelayed pre projectionを融合 — merged 2026-09-15 JST**

  AITERのfused post/pre kernelを使い、小batch decodeで各seamのkernel launchを1回削減する。40 layer × 2 seamの構成ではforward stepあたり80 launchを削減し、MI355X・TP4の二方向crossover測定でmean ITLを **6.9015 ms → 6.8141 ms（1.28%低下）**。

  一次資料: https://github.com/vllm-project/vllm/pull/56513

#### SGLang

- **DeepSeek-V4.1の低圧縮比attention prepareをmulti-stream化しverify compressionを融合 — merged 2026-09-15 JST**

  compress ratio 1/2のdecode / target verifyでcompressor+indexer、KV write、Q chainを別streamへ重ね、ratio 1 verifyもfused compressionへ移した。4×GB300・TP4/EP4・DSpark・64K contextのtraceではattention layer medianが **122.9 us → 121.0 us**、verify cycle内のdistinct CUDA streamが **19 → 12**へ減少し、`_q_rope_store`単体も約2.0 usから1.2〜1.5 usへ短縮した。

  一次資料: https://github.com/sgl-project/sglang/pull/39445

#### 新規LLM

- 2026-09-13以降に現在追跡している主要model familyで追加すべき新規の汎用LLM正式公開は確認できず。直近の収録は2026-09-10公開のDeepSeek-V4.1-Flash。

### 2026-09-13

#### vLLM

- **Sparse MLAでPCPとDCPの併用を追加 — merged 2026-09-13 JST**

  長文prefillのquery処理を分割するPCPと、decode側でKV cacheを分割するDCPをsparse MLAモデルで同時利用できる経路を追加。4×GB200・GLM-5.3 NVFP4の32K-token prefillではTP4のTTFT **5512.1 ms**に対してPCP4+DCP4は **3326.8 ms（約1.66倍高速）**。一方、現時点のpiecewise graph decodeはTP4 **3412.7 tok/s**に対して **735.9 tok/s**と大幅に遅く、decode側は明確なtrade-offが残る。長文prefillの分散構成自由度を広げる更新として記録する。

  一次資料: https://github.com/vllm-project/vllm/pull/56157

#### SGLang

- **GLM-5.3 Flash向けKPool metadata fusionを復旧し対応構成で既定有効化 — merged 2026-09-13 JST**

  decode / target verify / draft extendのKPool metadata生成をfused pathへ戻し、互換なMTP draft backend間で派生metadataを再利用する経路も復旧した。4×B200で精度検証は実施されているが、このPRにはfusion無効時との対応した性能比較はないため、速度向上量は断定せず実行経路の統合・既定有効化として扱う。

  一次資料: https://github.com/sgl-project/sglang/pull/38845

- **統一Triton MoE routerをROCmとsingle-group routingへ拡張 — merged 2026-09-13 JST**

  これまでCUDAかつ複数expert groupに限定していたopt-inの統一routing kernelをROCmとsingle-group構成でも利用可能にした。MI355X / ROCm 7.2で10ケースを検証。既定ではopt-inのままで、end-to-end性能値は提示されていないため、MoE実行backendの適用範囲拡大として記録する。

  一次資料: https://github.com/sgl-project/sglang/pull/38328

#### 新規LLM

- 2026-09-12以降に現在追跡している主要model familyで追加すべき新規の汎用LLM正式公開は確認できず。直近の収録は2026-09-10公開のDeepSeek-V4.1-Flash。

### 2026-09-12

#### vLLM

- **Kimi K3向けFP8 MLA cache挿入を5 layerまとめて1 kernelへ統合 — merged 2026-09-12 JST**

  layerごとに起動していたMLA cache挿入をgrouped kernelへまとめ、小batchでkernel-level **約4〜6倍**、1〜512 tokenでは多くの条件で5〜7倍程度の短縮を確認。launch overheadの比率が高いdecode / small-batch経路を直接削る更新。

  一次資料: https://github.com/vllm-project/vllm/pull/55356

- **DeepSeek-V4系sparse indexerのshapeごとのTriton再コンパイルを抑制 — merged 2026-09-12 JST**

  token数やbatch数など実行時に頻繁に変わる値を`tl.constexpr`から外し、compile cache keyの不要な細分化を解消。新しいpromptやsequence lengthごとにkernelを再JITしやすかった経路を修正し、cold-cache時の数秒規模のTTFT悪化要因を除く。

  一次資料: https://github.com/vllm-project/vllm/pull/56153

#### SGLang

- **DeepSeek-V4.1 DSpark verifyの圧縮・indexer・projectionを融合 — merged 2026-09-11 JST**

  target verify周辺の短いkernel列をfusionし、4×GB300・TP4/EP4・BS1・4096入力/1024出力の測定でstreamed decode throughputが **761.03→853.49 tok/s（+12.15%）**。1 target/draft cycleあたりのkernel数も削減した。

  一次資料: https://github.com/sgl-project/sglang/pull/39068

#### llama.cpp

- **ROCm gfx1201向けFlash Attentionを長contextで再調整 — merged 2026-09-11 JST**

  Qwen3.8 27B / Radeon AI PRO R9700で長context時のFlash Attention kernel選択を調整。150k-token付近の512-token prefillは **164.42→399.01 tok/s（約2.43倍）**、40k-token付近では **426.36→639.46 tok/s（約1.50倍）**。

  一次資料: https://github.com/ggml-org/llama.cpp/pull/28102

#### 新規LLM

- 2026-09-11以降に主要提供元から追加すべき新規の汎用LLM正式公開は確認できず。直近の追加は2026-09-10公開のDeepSeek-V4.1-Flash。

### 2026-09-11

#### vLLM

- **ROCmで共有expertの複数stream重ね合わせ範囲を拡大 — merged 2026-09-11 JST**

  ROCmのMoE decodeで共有expert計算を別streamへ重ねる条件を再調整し、gfx950向けskinny GEMMの並行実行安全性も修正した。Qwen3.5-35B-A3BのTP8/DP1では出力throughputが同時実行64で **4,566→5,967 tok/s（+30.7%）**、DeepSeek-V4-Proでは **2,010→2,374 tok/s（+18.1%）**。条件依存だが、MoE shared expert overlapの実用範囲を広げる更新。

  一次資料: https://github.com/vllm-project/vllm/pull/56098

- **batched CUTLASSのMoE workspace過剰確保を解消 — merged 2026-09-11 JST**

  dispatch rank数を二重に掛けていたworkspace算出を修正。DeepSeek-V3、DP32、local expert 16の例では共有workspaceが **112 GiB→3.5 GiB / GPU** まで減る。速度向上というより、大規模expert parallel構成で不要なGPUメモリ予約を大幅に減らす変更。

  一次資料: https://github.com/vllm-project/vllm/pull/55579

#### 新規LLM

- **DeepSeek-V4.1-Flash正式公開 — 2026-09-10**: 552B総parameterのMoEで、入力時8B・出力時16B activeの非対称Causal Encoder-Decoder構造を採用。前世代比でKV cacheのHBM要求を1/4、SSD保存量を1/8とし、native multimodal対応でAPIとopen-weightを公開。詳細は `llm-releases/deepseek.md`。

### 2026-09-10

#### llama.cpp

- **SYCLでIQ量子化MoEのホスト直列化を解消 — merged / release b10868**

  SYCL経路のMoE向け量子化行列ベクトル積にIQ量子化型の処理を追加した。Qwen3.8-Flash-Next UD-IQ3_XXS、3×Intel Arc Pro B60では、トークン生成が **11.17→17.92 tok/s（+60.4%）**、別条件でも **11.59→17.24 tok/s（+48.7%）**。131072トークンのプリフィルは+0.1%で、主に生成経路の改善。

  一次資料: https://github.com/ggml-org/llama.cpp/pull/28476

- **Intel Vulkanの協調行列積を高速化 — merged / release b10870**

  Intel GPUの協調行列演算向けにFP16右辺の行列積パイプラインとワープタイル調整を追加。Windows / Xe1-ARL_Hの512トークン・プリフィルでGemma 4 31Bは約30%、Qwen3 8Bは約29%、Qwen3.8 27Bは約21%改善。

  一次資料: https://github.com/ggml-org/llama.cpp/pull/27471

#### vLLM

- **Qwen3.8 PLEをCPU固定メモリへ退避し、TP×DPで分割可能に — merged 2026-09-09**

  Qwen3.8-Flash-NextのPLE埋め込み表をページ固定したCPUメモリへ置き、GPUがCUDAの統一仮想アドレス（Unified Virtual Addressing; UVA）から必要行を専用ストリームで直接読む経路を追加。Engramテンソル並列（Engram Tensor Parallelism; ETP）もTP×DPへ拡張した。単一実測ではCPU退避後も性能は概ね横ばいで、主目的はGPUメモリ圧迫の緩和。

  一次資料: https://github.com/vllm-project/vllm/pull/54371

#### 新規LLM

- 9月9日付の主要提供元公式発表を再確認したが、追加すべき新規の正式公開・一般提供モデルは確認できなかった。

### 2026-09-08

#### llama.cpp

- **VulkanでTQ1_0量子化weightを直接実行 — merged / release b10831**

  Vulkan backendにTQ1_0の行列積、行列ベクトル積、MoE向けID付き行列積、逆量子化、行抽出を追加した。これによりTQ1_0 weightをVulkan対応GPUでCPU fallbackせず処理できる範囲が広がる。AMD gfx1151でbackend testの対象演算が通過している。Metalは対応kernelがないため、この型の該当演算を明示的にCPU fallbackする。

  一次資料: https://github.com/ggml-org/llama.cpp/releases/tag/b10831

- **VulkanのRMSNorm周辺fusion拡張 — merged / release b10833**

  RMSNormの後に続く乗算・加算・view・row書込みなどを融合できるパターンを追加し、中間tensorの書戻しとkernel起動を減らす。release記載の開発者環境ではGemma 4で約4%の改善。環境依存の単一測定値なので一般性能値とは区別する。

  一次資料: https://github.com/ggml-org/llama.cpp/releases/tag/b10833

#### その他

- 9月5日以降の確認範囲では、単なるmodel対応、bug / correctness修正だけの変更は掲載対象から除外した。

### 2026-09-05

#### llama.cpp

- **CPUへ退避したMoE expert向けGPU常駐LRU cache — Draft / Open**

  CPU memoryへoffloadしたMoE expertのうち、最近使ったexpertだけをVRAMへ一時保持する提案。

  MoE expertをCPUへ置くとVRAM使用量は減るが、decodeのたびに選ばれたexpert weightをCPU RAMから読むためhost memory bandwidthが律速になりやすい。このPRは「直近で使ったexpertは近いtokenでも再利用されやすい」という**時間局所性（temporal locality）**を利用する。

  LRU（Least Recently Used）は、cacheが満杯になったとき最も長く使っていない項目から追い出す方式。`--moe-expert-cache N`でopt-inし、現状は通常の1-token decodeだけで動作する。

  Qwen3.8-Flash-Next UD-Q4_K_XL、2×RTX 3090で **18.4 → 24.2 tok/s（+31%）**。routing traceから推定したhit率は64 slotsで約67%、128 slotsで約81%。投機的デコードやMTP（Multi-Token Prediction; 複数token予測）のmulti-token stepでは現状cacheを使わない。

  一次資料: https://github.com/ggml-org/llama.cpp/pull/27861

#### vLLM

- **activation関数＋FP8量子化をmodel側から明示的にfusion — merged 2026-09-03**

  compilerが後から自動検出していた「SwiGLU activation → static FP8 quantization」を、model実装側から直接1つのfused kernelへ流せる経路を追加。

  **fusion（融合）**は、別kernelなら中間結果をVRAMへ書いて再読込する複数処理を1 kernelへまとめ、kernel起動回数とmemory trafficを減らす最適化。Llama MLPの`down_proj`前で利用し、manual fusionが発火した場合はcompiler側が二重にfusionしないよう制御する。

  PR本文には独立速度benchmarkがなく、現段階では「fusionを確実に適用できる実装基盤」の拡張として記録する。

  一次資料: https://github.com/vllm-project/vllm/pull/51415

#### その他

- CPU offload / SSD・NVMe offload: 前回確認以降、新規論文・重要revision・upstream統合として追加すべき差分なし。

### 2026-09-04

#### vLLM

- **PDL待機前にweightを先読みするfused Q/KV RMSNorm改善 — merged 2026-09-03**

  PDL（Programmatic Dependent Launch; GPU kernel間の依存起動をGPU側で待つ仕組み）で前処理完了を待つ前に、前処理結果へ依存しないgamma weightを先に読み始める。

  待機時間とmemory loadを重ね、さらにhidden width 2048以上では8 warp化。Kimi-K3 / DeepSeek-V4のattention前段で使うkernelを **4.02 → 3.55 µs（約12%短縮）**。

  一次資料: https://github.com/vllm-project/vllm/pull/55020

- **MLA decodeのquery連結＋KV cache書き込み短縮 — merged 2026-09-03**

  MLA（Multi-head Latent Attention; K/Vを低次元latentへ圧縮して保持するattention）のdecode前処理で、query連結と新KV cache entry書き込みを行うkernelを改善。

  token数に応じて1行を担当するwarp数を変え、依存待ち前に独立loadを進め、後続attention kernelも可能な時点で早く起動する。kernel latencyは **2.95 → 2.06 µs（30%短縮）**、安定decode時のITL（Inter-Token Latency; token間遅延）は **約0.40%短縮**。

  一次資料: https://github.com/vllm-project/vllm/pull/54896

#### その他

- 新規LLMフレームワーク: 該当なし。
- 論文と実装のギャップ: 新たに記録すべき状態変化なし。
- 注視中の未マージPR: 新規登録すべきものなし。
- CPU offload / SSD・NVMe offload: 前回確認以降に新規論文・重要revision・upstream統合として追加すべき差分なし。

---

## フレームワーク別サマリー

以下は **2026-06-03以降** に確認した主要更新の入口。詳細ページでは、略語だけでなく「何をどこへ動かすのか」「何の待ち時間やmemoryを減らすのか」まで説明する。

### 推論エンジン（inference engines）

- [DeepSeek DeepInfer](inference-engines/deepinfer/) — DeepSeek-V4.1-Flash向けoffline inference runtime。production serving機能の未同梱範囲を記載
- [llama.cpp](inference-engines/llama-cpp/) — MoE kernel fusion、DSpark投機的デコード、CUDA Graph、dense FFN CPU offload、CPUへ退避したMoE expert向けGPU LRU cache（Draft）、Vulkan TQ1_0、RMSNorm fusion
- [vLLM](inference-engines/vllm/) — multi-tier KV cache、prefill/decode分離、adaptive speculative decoding、weight offload、MoE通信、activation量子化fusion
- [vLLM-Omni](inference-engines/vllm-omni/) — omni-modality multi-stage serving、full-duplex、cross-stage KV / payload transfer、streaming audio / video、diffusion serving
- [SGLang](inference-engines/sglang/) — Spec V2、階層cache（HiCache）、MTP、sparse attention、MoE負荷分散、CUDA Graph
- [TensorRT-LLM](inference-engines/tensorrt-llm/) — KVCacheManagerV2、disk KV、投機的デコード、prefill/decode分離、paged attention（v1.3.0 RC群）
- [TensorRT Edge-LLM](inference-engines/tensorrt-edge-llm/) — edge / physical-AI向けC++ runtime、in-flight batching、guided decoding、DFlash2、direct engine build
- [KTransformers](inference-engines/ktransformers/) — CPU/GPU異種実行、INT4 CPU expert、full-parameter / LoRA SFT、FP8 LoRA
- [Hugging Face Transformers](inference-engines/hugging-face-transformers/) — StaticCache prefill高速化、ensemble speculative decoding
- [Accelerate](inference-engines/accelerate/) — FSDP2 FP8、regional compilation、CPU offload
- [MLX](inference-engines/mlx/) — GQA / attention / quantized MoE kernel、unified memory zero-copy import
- [MLX LM](inference-engines/mlx-lm/) — stableの大きな該当更新なし。MLA multi-token decode、KV cache量子化、recurrent rollback cacheのOpen PRを追跡
- [Ollama](inference-engines/ollama/) — Apple MTP、MoE / NVFP4高速化、metadata cache、prefill restore point
- [ExLlama](inference-engines/exllama/) — ExLlamaV3のexpert / KV CPU offload、dynamic drafting、VRAM slab allocator
- [Mistral.rs](inference-engines/mistral-rs/) — CPU量子化kernel、GQA KV streaming、MTP / DFlash、CUDA Graph
- [ONNX Runtime GenAI](inference-engines/onnx-runtime-genai/) — hardware別model variant、QNN KV zero-copy、INT8 builder
- [OpenVINO GenAI](inference-engines/openvino-genai/) — Dynamic Tree Search speculative decoding、TaylorSeer temporal cache
- [TGI](inference-engines/tgi/) — repository archive済み。対象期間の本質的更新なし
- [LMDeploy](inference-engines/lmdeploy/) — object cache、SSM prefix cache、DeepEPv2、Mooncake KV connector、PDL
- [LightLLM](inference-engines/lightllm/) — Hybrid Radix Cache、GPU→CPU→disk階層、NIXL、RL online weight update
- [FlexFlow Serve](inference-engines/flexflow-serve/) — 対象期間の本質的更新なし
- [Modular MAX](inference-engines/modular-max/) — FP8 / MXint8 KV、tiered KV、VMM allocator、speculative decoding

### API互換・integration libraries

- [DeepSeek Recipe](integration-libraries/deepseek-recipe.md) — V4/V4.1向けMessages / Chat Completions / Responses変換とprompt / token ID処理。推論実行は行わない

### 学習フレームワーク（training frameworks）

- [DeepSpeed](training-frameworks/deepspeed/) — AutoEP、parallel folding、MoE grouped-GEMM、async gradient / activation offload
- [Megatron-LM](training-frameworks/megatron-lm/) — Megatron-Core統合、activation recomputation、chunked optimizer-state / master-weight CPU offload
- [Megatron-Core](training-frameworks/megatron-core/) — HybridEP / DeepEP、MoE fusion、CUDA Graph、低精度parameter gather、activation offload
- [TorchTitan](training-frameworks/torchtitan/) — unified MoE token dispatcher、GraphTrainer、FSDP / EP overlap、低精度optimizer

### Hardware runtime

- [ROCm](hardware-runtimes/rocm/) — HIP / RCCL、AITER low-bit MoE、sparse MLA、paged KV、storage→GPU direct transfer

---

## 更新方法

- 新しい重要更新を確認したら、まずこのページ上部の **「最新更新」** に日付付きで追記する。
- 同時に該当フレームワークの **「フレームワーク別サマリー」** と個別READMEを必要に応じて更新する。
- 日次・期間別の新しいMarkdownファイルは原則として作らず、このページをフレームワーク更新の入口・集約ページとして維持する。
- 同一内容の重複記録は避け、Open PRがmerge / closeされた場合など状態変化は既存項目を更新する。
- 未マージPRのbenchmarkは「提案時の測定値」であり、stable releaseの性能値とは分けて扱う。
