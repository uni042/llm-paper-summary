# SGLang

SGLangの主要な機能・性能更新を継続的に記録する集約ページ。投機的デコード（speculative decoding）、階層KV cache（hierarchical KV cache）、MoE負荷分散、GPU間通信、CUDA Graph、長文向けattention最適化などを扱う。

## 現在できること

- **高throughput multi-request serving**: continuous batchingで生成途中のrequestをbatchへ出し入れし、paged attentionで長さの異なるKVをpage単位に管理できる。固定batchの終了待ちとKVの過剰予約を減らし、GPUを多数requestで共有しやすい。
- **chunked prefill**: 長いpromptを小さいchunkへ分け、decode requestと混ぜて処理できる。1件の巨大prefillが他requestのtoken生成を長時間止める問題を抑え、TTFTとTPOTのbalanceを取りやすくする。
- **RadixAttention / prefix cache**: token prefixをradix treeとして管理し、同じsystem prompt、tool履歴、document prefix等を持つrequest間でKVを共有できる。agent treeやmulti-turn chatで同じprefixを何度もprefillする計算を減らせる。
- **階層cache**: KVやhybrid / recurrent stateをGPU HBMだけでなくCPU等の下位tierへ置き、必要なblockだけGPUへ戻せる。HBM容量を超えるcontext / session stateを保持できる一方、host-device転送量が新しい律速になる。
- **hybrid / recurrent state cache**: full attentionのKVだけでなく、linear attention、SSM、convolution等が持つstateもmodelに合う形式で保持できる。通常KVとは違うstateを一律pageへ押し込まず、memoryの無駄を減らせる。
- **prefill / decode分離**: prefill workerとdecode workerを別GPU群へ分け、KVをworker間で転送できる。prefillは大きいmatrix throughput、decodeは低latency / memory bandwidthを重視するなどphaseごとに最適化できる。
- **tensor / pipeline / data parallelism**: dense modelを複数GPU / nodeへ分割し、model sizeとrequest throughputの両方を拡張できる。parallel groupをserving topologyへ合わせて組み合わせられる。
- **expert parallelism / MoE serving**: MoE expertをGPU間へ分散し、routingされたtokenを対応expertへ送る。token dispatcher、All-to-All通信backend、shared expert最適化を組み合わせられる。
- **MoE load balancing**: expertごとのtoken偏りを観測し、重いexpertへの集中を緩和するrouting / placement調整を利用できる。平均負荷だけでなくtail側の混雑を減らし、遅いexpertがlayer全体を待たせる時間を抑える。
- **投機的デコード**: draft model、MTP、DSpark等で複数token候補を先に生成し、target modelでまとめてverifyできる。受理率が高ければtarget forward回数を減らせる。
- **adaptive draft制御**: confidenceや過去の受理状況を使って候補数を増減し、外れtokenを大量に作る無駄を減らせる。長contextではdraft用index / metadataを再利用して補助処理costも抑える。
- **recurrent model向けspeculative verify**: draft tokenが拒否されたときにrecurrent stateを正しい位置へ戻しながら、Transformer以外のstateful architectureでもmulti-token verifyを扱える。
- **sparse / long-context attention**: 長いcontextの全位置を毎回attentionせず、重要なsubsetだけ読むsparse attention / sparse MLA系kernelを利用できる。KV read量とattention計算をcontext長に対して削減できる。
- **context parallelism**: 長contextのKV / attentionを複数GPUへ分割し、1 GPU当たりのcache memoryを減らせる。長文modelを単一GPUのHBM制約から拡張するための手段。
- **量子化**: FP4、FP8、INT4、AWQ、GPTQ等のweight / activation / KV形式を利用できる。model memory、HBM traffic、KV capacityを用途に応じて削減できる。
- **multi-LoRA serving**: 複数LoRA adapterを同じbase model上でrequestごとに切り替え、batch内で処理できる。base weightを複製せず複数tenant / taskを1 serverへ載せられる。
- **structured output**: grammar、JSON schema等でtoken候補を制約し、parse可能なresponseを直接生成できる。tool callingやdata extractionで後処理failureを減らせる。
- **CUDA Graph**: decodeや投機的verifyの繰り返しkernel列をcaptureし、1 tokenごとのCPU launch overheadを削減できる。dynamic servingと固定Graphを両立するため、shape / buffer管理もruntime側で行う。
- **kernel fusion / CPU-GPU同期削減**: routing、metadata処理、D2H / H2D copy前後の小operationをまとめ、GPUがCPUの判断を待つ回数や中間tensorのHBM trafficを減らせる。
- **RL / post-training rollout backend**: RLHF / RL training frameworkからpolicy modelのgeneration backendとして呼び出し、高throughput rolloutを生成できる。trainingとservingを別runtimeへ分けつつ、weight更新後のrolloutへつなげる用途に使える。
- **OpenAI互換API / production serving**: applicationからchat / completion endpointとして利用でき、単一GPUからdistributed clusterまで同じserving stackで構成できる。
- **structured LLM program実行の系譜**: 単純な1 request = 1 promptだけでなく、branch、tool call、共有prefixを持つLLM applicationの実行をruntime側で効率化する設計を持つことがSGLangの特徴。

以下の更新履歴は、**cache階層、長文処理、MoE負荷分散、speculative path、GPU同期削減**の拡張を追う。

## 2026-12-22 — v1.0.1（正式版）

- 2,256 PRs / 485 contributors。PyTorch 2.15（CUDA 13.4）必須へ移行し、Docker Hub構成をplatform別repository（`lmsysorg/sglang-rocm`、`sglang-xpu`、`sglang-npu`、`sglang-cpu`、`sglang-nightly`）へ分離。Python gRPC bridge削除、FlashInfer AllReduce FusionはHopper上での回帰回避のため既定offへ変更（Blackwellは維持）。
- **推論時ループ・denseオンラインNVFP4量子化・DWDP**: `--training-free-loop` により再学習なしで推論時に中間層を反復実行可能化（`gpt-oss-20b` low effort・H100でAIME 2025 37.3%→44.9%、推論token約+40%；ただしQwen3では明確な改善なしと注記）。`--quantization nvfp4_online` をdense線形層へ拡張（`Qwen3.6-27B` B300 batch 1 decode 99.99→182.57 tok/s、重み51.05→19.12 GB）。`--shared-experts-dwdp-size`（Kimi-K3.1 GB300 prefill +12%）および `--dense-dwdp-size`（1GPU当たり11.23 GB解放しKV収容+9.1%）を追加。
- **CUDA Graph・Speculative Decoding・MoE**: FlashInfer CuTe DSL MoEおよびMegaMoEのprefill向けBreakable CUDA Graphに対応（`#50684`）、20〜35 GiB GPUのdecode graph上限既定を128へ引上げ（RTX 4090 Qwen2.5-7B 20 rpsでp95 TTFT 8001→131.7 ms・output +41%）。Qwen4向けDMTP（native MTP T1 + dual-anchor DFlash2、`#55468`）とpaged-experts NEXTN draft（`#55682`）、DFlash2 candidate selectionのSM100融合カーネル（GB300カーネル2.9〜3.1倍）、paged-expertsの次層予測expert先行コピー（Qwen3-Next-80B NVFP4 RTX 5070 Ti 16 GBで103.1→116.2 tok/s、`#51279`）、Mooncake Elastic EP scale-down/up（`#33111`/`#47859`）、EPLBのgreedyバランス化ベクトル化（26.2→3.97 ms）を収録。
- **KV階層・Sparse Attention・Router**: HiCacheにKVCRピア再利用バックエンド（`#51381`）とSWA/Mamba状態のpeer hint取得（`#56835`）、SupernodeLinker（`#56963`）、Mooncakeへの未使用HBM貸出（`#53975`）、HiSparseのDSA index-K重複削減（8×RTX PRO 6000Dで160.88→43.31 GiB、-73.1%）を追加。Qwen4 QSA向けに`fp4_e4m3_block16` KV cacheとin-place paged sparse prefill（16Kで1.51倍、32Kで1.48倍）、sgl-routerに適応型TTFT認識`load_based`スケジューリング（queue待ち-56.3%、TTFT P95 -10.2%）を追加。いずれも公式release記載の条件付き報告値であり他環境へ一般外挿しない。
- **新モデル**: Qwen4-35B-A3B、Mistral-Large-4、Inkling-2-Small/Mini、Hy4/Hy4-flash、Amazon Ergo、Step-5-Preview、GigaChat4、Ling-3.2、MiniCPM5-15B-A2.5B、Nemotron 3.5 Decision/Parse/Rerank等に対応。
- [v1.0.1 release](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)

## 2026-12-05 — v1.0.0（正式版）

- 1,835 PRs / 418 contributors。0.5系で開発した能力を統合し、1.x系を開始する初の正式版。1.xの方針として「明示した設定を黙って上書きするのはバグ」「文書化されたflag・環境変数・route・Engine APIは、先行する1.xで非推奨警告なしに削除・改名しない」「実験的機能は明示する」を掲げる（書面の互換性ポリシーは今後）。
- **Breaking change（起動・契約の厳格化）**: 0.5で非推奨だったflag・選択値・環境変数を削除し、使用すると置換先を名指しして起動が止まる。honorできない設定は警告して調整・無視するのではなく、起動停止または4xxで拒否する。管理route（weight更新、LoRA load/unload、profiling、`/pause_generation`等）は `--admin-api-key`（または `SGLANG_ADMIN_API_KEY`）が必須となり、`--api-key` だけでは403になる。不正なrequestも後段で失敗・crashせず入口で4xxを返すよう対象を拡大。あわせてPD multiplexing（`--enable-pdmux`）と `--moe-runner-backend triton_kernel` を削除し、kernel packagingを変更（FA3は `sgl-fa3` wheel、FlashMLAは `sgl-flash-mla` wheelへ分離、`flash-attn-4` は既定でインストールしない）。
- **sgl-router 0.1.0**: Rust製routerの初のversioned releaseで、PD分離構成を含むworker間振り分けを担う。従来の `sgl-model-gateway` はリポジトリから削除され、置き換えられた。SGLangのDocker imageに同梱される。
- **Rust serving stack（実験的・既定off）**: Rust frontend server（`sglang-server`、`SGLANG_RUST_SERVER=1` で有効化）がPython serverのHTTP APIのほぼ全体（OpenAI chat/completions、`/v1/responses`、Anthropic Messages、Ollama、score、embeddings、rerank、session、管理・weight更新route、HTTP/2）をカバー。対応modelではchat renderingとmultimodal前処理もRust（`sglang-processor`）で実行する。
- **Unified memory pool（実験的）**: hybrid Mamba/GDN・SWA model向けに `--enable-unified-memory` でKV poolとstate poolの固定分割をやめ、1つのbufferを共有して容量を負荷へ追従させる。
- **性能（公式release記載・著者報告・条件付き）**: DeepSeek-V4.1-FlashのPD serving（GB300、agentic multi-turn）でGPU当たりthroughput最大+59%。同modelで長い共有prefix条件（4×B300）のfirst tokenが36〜49%早期化。Qwen3-235B FP8・TP4・MI325Xでは低concurrencyのoutput throughputが2倍超。Gemma-4（H200）ではFP8 KV cache（opt-in）で保持token数が2倍になりoutput throughput最大+25%。multi-LoRA + pipeline parallelismではLlama-3.1-70B（2×H200）でoutput throughput 5.6倍。Paged Expertsのdisk pagingにより、DeepSeek-V4-Flash（167 GB checkpoint）が16 GBのRTX 5070 Ti + 62 GB RAMで約14 tok/sで動作する。いずれも対象model・hardware・負荷条件に限定した値で、同時効果や他条件への外挿は保証しない。
- **新モデル・platform**: 新規対応12モデル（Kimi-K3.1-Pro、ERNIE-5.5-Flash、LFM3系、Unlimited-OCR-2等。モデル自体の新規公開ではなくSGLang側の対応追加）。Cambricon MLU対応を追加し、T-Head SAIL PPU対応をMLA model・FA3/FlashMLA・MTP/EAGLE・CUDA Graphへ拡大。
- [v1.0.0 release](https://github.com/sgl-project/sglang/releases/tag/v1.0.0) / [LMSYS公式ブログ](https://www.lmsys.org/blog/2026-12-04-sglang-v1)

## 2026-11-03 — v0.5.23（正式版）

- 1,007 PRs / 257 contributors。新モデル: Muse Spark Open、Beam-1.0、MiniMax-M3.1-Flash、MiniCPM-V 4.7等。Google TPU7x対応（SGLang-TorchTPUプラグイン経由）。DockerはCUDA 13、ROCm 10等を提供。FlashInfer 0.7.2へ更新。
- 公式benchmark（著者報告・条件付き）: DeepSeek-V4.1（GB300）で負荷時prefill throughput最大1.5倍、32K〜64K promptでfirst-token latency約28%低下。low-latency modeのmegakernel / monokernel（opt-in）でDeepSeek-V4.1-Flashのsingle-user decodeがGB300で最大44%、MI350Xで75%高速化。MoEモデルではFlashInfer CUTLASS MoE autotuneのprefill拡張でH200・8K promptのTTFTが30〜58%低下する一方、初回起動時のautotuneが長くなる副作用が明記されている（DeepSeek-V4.1-Flash、8×H200で約41秒→約177秒、保存後は再利用）。
- Paged Experts（opt-in）でGPU memoryを超えるMoEを単一consumer GPUで実行可能に（CPU offload比最大30倍、著者報告）。
- KV / prefix cache: DeepSeek系MLA + decode context parallelismでprefix cacheをHiCacheのfile-based L3へ保持可能に。
- **Breaking change**: DeepSeek-V4 / V4.1のchatがdeepseek-recipe準拠へ変更（自前encoding削除、tool-call id形式変更）。DeepSeek-V4.1はPD時にMegaAttentionがデフォルトとなり、prefill / decodeの同時アップグレードが必須。decoder SWA bounded replayがデフォルト有効（full prefillと数値的に同一ではない）。`tokenspeed_mla` backend、`--speculative-skip-dp-mlp-sync`、`kitchen_int8`量子化名、legacy tar形式 `.pt` checkpoint読み込みを削除。
- [v0.5.23 release](https://github.com/sgl-project/sglang/releases/tag/v0.5.23)

## 2026-10-19 — v0.5.22（正式版）

- 公式releaseは950 PR / 245 contributorsを記録。DeepSeek-V4.1のH200上のGPU当たり処理量最大2.3倍、DSparkのMI350X / MI355X上最大1.9倍を報告。GLM-5.2 / 5.3ではdecode context parallelism + MTPを追加し、GLM-5.3で最大2.1倍とされる。いずれも対象model・hardware・benchmarkに限定した値。
- HiSparseはEAGLE / MTPとCPU KVを使う長文speculative decodingに対応。InstantTensorはmodel loading最大10倍、長promptのprefill / decode分離はthroughput最大+27%・p95 TTFT約半分を報告するが、別条件の値で同時効果を保証しない。
- Qwen3.8-Flash-Next、GLM-5.3-Flash、MiMo-V2.6-Proの個別測定も含むが、B200 / B300等の条件をRTX 4070 SUPERへ外挿しない。
- **互換性と正しさ**: Python 3.11以上が必要。speculative decodingとstructured outputを併用するhybrid linear modelで、reject後に古いMamba stateから再開する問題を修正。標準NVIDIA Docker例はCUDA 13。
- 出典: [v0.5.22 release](https://github.com/sgl-project/sglang/releases/tag/v0.5.22)

## 2026-10-02 — v0.5.21（released）

- **prefill / decodeを再起動なしで動的切替**: PD instanceがruntimeでprefill roleとdecode roleを切り替え可能になった。固定P/D fleetより負荷変動へ追従しやすい。
- **prefix cacheのRust coreをdefault化**: prefix reuseの中心経路をRust実装へ移行。
- **DeepSeek-V4.1 long-prompt TTFTを22%改善**: 長promptのfirst-token経路を最適化。
- **Kimi K3 PD prefill throughput +20.6%**: PD servingでprefill側の処理効率を改善。
- **GLM-5.3-Flash / AMD MI355X**: FP8 / MXFP4 MoEとMTP投機的デコード（speculative decoding）を追加。
- **CUDA Graph capture memory削減**: DeepSeek-V4のC4 Indexerでbreakable CUDA Graph時のcapture memoryを58%削減し18 GB。
- **NVFP4 KV attention**: SM100のNVFP4 GenMHA + speculative decodingで1M contextのdecode-attention kernelを1.355倍高速化。
- **PD / DCP転送改善**: DeepSeek-V4-Pro、1P1D、MI355X、concurrency 256でmean TTFTを19.4→15.1秒。Kimi Linear、8×B200、concurrency 8のcached-prefix条件ではDCP転送経路を約10.9倍高速化。
- **投機的デコード拡張**: LFM2-VLのDSparkでbatch 1時1.66〜2.56倍。Kimi K3のDFlash、pipeline parallelism + EAGLE/MTP互換等も追加。
- **MoE / DeepEP v2拡張**: BF16とbatch-invariant inference、MXFP8、deferred route weighting等を追加。

[release v0.5.21](https://github.com/sgl-project/sglang/releases/tag/v0.5.21)

## 2026-09-20

- **Ascend A5向けKimi-K3 servingを追加・MoE/DSpark/prefill経路をまとめて最適化 — merged 2026-09-18 UTC**: compressed W4A8 MXFP4 MoE、shared expertのfine-grained dual-streamと専用TP size、fused QKVG projection、in-situ MX quantization、K3 MLA向けKV NZ、MTP branch向けFIA v2、prefill branch向けchunk KDA kernel、DSpark P/D分離修正を導入。4-node・TP32/EP32・128K input/1K output・DSpark block 7の提示条件ではmean TTFT **5604.54 ms**、mean TPOT **23.02 ms**、throughput **47 tok/s**。GSM8K 200問ではaccuracy **0.98**。比較対象を揃えたbefore/after速度差はPRにないため、改善率は未確定。[PR #39589](https://github.com/sgl-project/sglang/pull/39589)

## 2026-09-17

- **DeepSeek-V4.1 low-ratio indexerのRoPE + FP4 packingを融合 — merged 2026-09-16 UTC**: key/queryのRoPE、per-32 UE8M0 FP4 fake quantization、68-byte index-K形式へのpacking、paged cache storeをCUDA/Triton kernelへ統合。CUDA kernel・Triton pack kernel・reference pathを504条件でbyte単位照合し、round-to-nearest-evenを含むFP4 indexer経路を検証した。既存C4 indexerの既定roundingは変更しない。[PR #39656](https://github.com/sgl-project/sglang/pull/39656)

- **Hopper向けblock-FP8 matmulにtiny-M専用SWAP_AB / SPLIT_K tuningを追加 — merged 2026-09-16 UTC**: DeepSeek-V4.1向けにH200の7 shapeへM=1専用のTriton kernel設定を追加し、M>=2は既存kernelを維持する。CUDA Graph replayを含めて検証し、既存configには影響しない限定最適化。[PR #39657](https://github.com/sgl-project/sglang/pull/39657)

## 2026-09-15

- **DeepSeek-V4.1低圧縮比層のprepareをmulti-stream化・ratio 1 verify compressionを融合 — merged 2026-09-14 UTC**: compress ratio 1/2のdecode / target verifyでcompressor+indexer、KV write、Q chainを3 streamへ分離し、ratio 1のverify compressionもfused pathへ移した。4×GB300・TP4/EP4・DSpark・64K contextではattention-layer median **122.9 → 121.0 us**、distinct CUDA streams / verify cycle **19 → 12**。`_q_rope_store`のPDL適用ではkernel時間が約2.0 usから1.2〜1.5 usへ短縮。[PR #39445](https://github.com/sgl-project/sglang/pull/39445)

## 2026-09-13

- **GLM-5.3 Flash向けKPool metadata fusionを復旧・既定有効化 — merged 2026-09-12 UTC**: decode / target verify / draft extendのKPool-aware metadata constructionをfused pathへ戻し、互換なMTP draft backend間で派生metadataを再利用する。4×B200でEAGLE / DFLASHの精度検証は行われているがfusion-offとの対応した速度比較はないため、性能向上率は未確定。[PR #38845](https://github.com/sgl-project/sglang/pull/38845)

- **統一Triton MoE routerをROCmとsingle-groupへ拡張 — merged 2026-09-12 UTC**: opt-inの統一grouped top-k routing kernelをROCmでも使えるようにし、single expert groupも許可。shared expertのslot処理とscalingも整合させ、MI355X / ROCm 7.2で10ケースを検証した。既定flagはoffのままで、end-to-end速度比較は提示されていない。[PR #38328](https://github.com/sgl-project/sglang/pull/38328)

## 2026-09-11

- **DeepSeek-V4.1 DSpark verifyの圧縮・indexer・projectionを融合 — merged**: target verify周辺の短いkernelをまとめ、4×GB300、TP4/EP4、BS1、4096入力/1024出力、simulated acceptance 5.5の条件でstreamed decode throughputを **761.03→853.49 tok/s（+12.15%）**へ改善。GPU traceではtarget/draft cycleあたりのkernel数も削減した。[PR #39068](https://github.com/sgl-project/sglang/pull/39068)

## 初期収録期間

2026-06-03〜2026-09-03

## 要点

この期間のSGLangは、**1 tokenずつ本体modelを呼ぶ回数を減らす投機的デコード、KVやrecurrent stateをGPU外も含めて再利用するcache、MoEでtokenが偏ったときの負荷分散、GPU kernel起動・CPU/GPU同期の削減**を同時に進めている。

特にrelease noteには独自略語が多いため、以下では「何を減らす変更か」を基準に整理する。

## 主要更新

- **2026-06-13 — v0.5.13（released）**: 投機的デコード基盤のSpec V2を既定化。draft / verify処理の途中でCPUとの同期が頻発しないよう、FutureMapとforward-stream転送でstepごとの待ち合わせを減らした。

  **HiCache**はKV cacheやhybrid model stateをGPUだけでなくCPUなど下位階層にも保持し、必要なblockだけ戻す階層cache。hybrid modelで既定化され、Intel CPU+GPUを使うEPD構成ではP99 TTFTとrequest throughputを最大約1.3倍改善。[release](https://github.com/sgl-project/sglang/releases/tag/v0.5.13)

- **2026-06-26 — v0.5.14（released）**: recurrent modelが次tokenへ持ち越すstateをINT8で保存するcheckpoint pool、投機的デコード用convolution windowの重複cache削減、MoE expert間の負荷を均すWaterfill / LPLB、NVFP4 MoEを追加。

  convolution-window cacheの重複排除ではcache footprintを約半分へ削減。KDA CuteDSL prefill kernelはTriton実装比 **1.08〜1.52倍**。[release](https://github.com/sgl-project/sglang/releases/tag/v0.5.14)

- **2026-07-10 — v0.5.15（released）**: Spec V2 schedulerでGPU→CPU（D2H）/ CPU→GPU（H2D）の同期を減らし、metadata処理もfusionしてend-to-end TPSを **11%向上**。

  **IndexShare MTP**はMTP（Multi-Token Prediction; 複数token予測）の各draft stepで長いcontext indexを毎回作り直さず共有し、長文時のdraft計算costを最大 **1.9倍削減**。sparse FlashMLAは、長いcontextのうちattentionで実際に読む位置を絞り、長文throughputを **10%以上改善**。[release](https://github.com/sgl-project/sglang/releases/tag/v0.5.15)

- **2026-07-25 — v0.5.16（released）**: draft候補を信頼度に応じて増減するconfidence-driven DSpark、DSAのcache layer分割、ReplaySSM向けRing Spec-Verifyを追加。

  context parallelismを4分割するCP4では、各GPUが保持するKV memoryを **74%削減**。投機候補を検証するための一時領域（spec verification scratch）も **11.5 → 1.8 GB/GPU**へ削減。[release](https://github.com/sgl-project/sglang/releases/tag/v0.5.16)

- **2026-08-22 — v0.5.18（released）**: model checkpointをGPUへ読み込む処理とCUDA Graph captureを並行し、起動時間を **84.8秒 → 35.6秒**へ短縮。

  tensor parallelism（TP）でLM Headの結果をGPU間共有するとき、複数通信を単一All-to-Allへまとめ、B200で **320 → 169 µs**。TPOT（Time Per Output Token; 出力1 tokenあたり時間）は **36.97 → 35.67 ms**。[release](https://github.com/sgl-project/sglang/releases/tag/v0.5.18)

- **2026-09-18 — v0.5.20（released）**: CPU-onlyのSGLang Simulatorを追加し、実scheduler / radix cache / hierarchical cacheを使いながらmodel forwardのみlatency predictorへ置換。実測traceに対しTTFTを多くのtraceで約6%以内、最長32K〜128Kでは最大10%程度の誤差で予測する。prefill context parallelism v1を削除してstrategy-based pathへ統合し、ROCm model loadingも改善。GLM-5.2 TP4 / 4×MI355Xでmodel load 505.7秒→40.4秒、DeepSeek-V4 Blackwell kernelではTRT-LLM attention kernelがFlashMLA比でkernel-level prefill約1.2倍、decode約1.45倍。CUDA 12系wheel/imageはv0.5.19で終了。[release](https://github.com/sgl-project/sglang/releases/tag/v0.5.20)

### 用語メモ

- **投機的デコード（speculative decoding）**: 小さいdraft modelやMTP headで将来token候補を先に作り、大きな本体modelでまとめて検証することで、本体model呼び出し回数を減らす方式。
- **階層cache（hierarchical cache）**: 高速・小容量のGPU memoryと、低速・大容量のCPU memoryなどをcache階層として使い分ける方式。
- **D2H / H2D**: Device-to-Host / Host-to-Device。GPU→CPU、CPU→GPU転送を指す。
- **TPOT（Time Per Output Token; 出力tokenあたり時間）**: 生成開始後に1 tokenを追加するのにかかる時間。
