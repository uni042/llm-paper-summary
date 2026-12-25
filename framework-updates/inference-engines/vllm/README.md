# vLLM

vLLMの主要な機能・性能更新を継続的に記録する集約ページ。KV cacheの階層化、prefill / decode分離、MoE、投機的デコード（speculative decoding）、weight offload、GPU kernel改善など、実際のserving性能や必要memoryへ影響する更新を扱う。

## 現在できること

- **高throughput multi-request serving**: continuous batchingでrequestを生成途中でもbatchへ出し入れし、短いrequestが終わった後も新しいrequestを同じGPUへ流せる。固定batchの終了待ちを減らし、GPU utilizationとthroughputを上げる。
- **PagedAttention / paged KV cache**: requestごとのKVを固定した大きい連続領域ではなくpage単位で管理する。最大context分を事前予約するmemory浪費や外部断片化を減らし、同じGPUでより多くのrequestを保持できる。
- **prefix caching**: 同じprefixを持つrequest間で既計算KVを共有し、長いsystem prompt、RAG文書、agent履歴等のprefillを再計算せずに済む。cache hitが高いworkloadではTTFTとGPU計算量を大きく減らせる。
- **階層KV cache**: GPU HBMだけでなくCPU DRAM、peer / remote memory、object storage、disk等をKVの下位tierとして使える。hot KVだけをGPUに残し、cold KVを外へ逃がしてcontext長や同時session数をGPU memory容量以上に伸ばせる。
- **KV offload policy / eviction policy**: どのKVをGPUへ残し、どれを下位tierへ追い出すかをpolicyとして切り替えられる。単純LRUだけでなくworkload特性に応じてcache hitと転送量のbalanceを調整できる。
- **prefill / decode分離**: 長いpromptをまとめて処理するprefill workerと1 tokenずつ生成するdecode workerを別GPU群へ分けられる。prefillはcompute throughput、decodeはmemory bandwidth / latencyを重視するなど、phaseごとにhardwareを別最適化できる。
- **KV worker間転送**: P/D分離時にprefill側で作ったKVをdecode側へNIXL等で直接送れる。CPU stagingや再計算を減らし、network / RDMA経路へKV移動を載せられる。
- **E/P/D分離**: MoE expert計算、prefill、decodeを別GPU poolへ分ける構成も扱える。dense attentionとexpert計算のresource特性が異なる大規模MoE servingで、GPU poolを役割別に割り当てられる。
- **tensor / pipeline / data parallelism**: dense modelを複数GPU / nodeへ分散し、model sizeとrequest throughputの両方を拡張できる。parallelismごとに通信patternが異なるため、cluster topologyに応じて組み合わせる。
- **expert parallelism / MoE serving**: MoE expertをGPU間へ分散し、routingされたtokenだけを対応expertへ送る。DeepEP等のbackend、specialized routing kernel、shared expert分割を使い、All-to-All通信とexpert memoryを削減できる。
- **weight offload**: GPUへ常駐させるweight量を減らし、CPU等へ一部を置くことで単一GPU memoryを超えるmodelを実行できる。VRAM節約と引き換えにhost-device転送がdecode latencyへ効くため、model sizeと速度のtrade-offを調整する機能。
- **weight / activation / KV量子化**: FP8、INT8、INT4、FP4、NVFP4、MXFP4等の低bit形式をhardware / modelに応じて利用できる。model footprint、HBM traffic、KV capacityを別々に最適化できる。
- **投機的デコード**: draft model、MTP、DSpark、DFlash等で複数token候補を先に作り、target modelでまとめてverifyできる。受理率が高ければtarget forward回数を減らせる。
- **adaptive speculative decoding**: requestや直近の受理率を見てdraft token数を動的に増減し、候補を作りすぎる無駄とtarget forward削減のbalanceを取れる。workloadによって最適draft depthが変わる問題へ対応する。
- **chunked prefill / scheduling**: 長いpromptを小さいchunkへ分け、decode requestと混ぜてGPUへ流せる。巨大prefillがdecodeを長時間止めるhead-of-line blockingを減らし、TTFTとITLの両立を狙える。
- **sequence / context parallel系実行**: 長contextのattentionやKVを複数GPUへ分け、1 GPU当たりのKV memoryを減らせる。長文で単一GPUのcache容量を超える構成へ拡張できる。
- **MLA / sparse attention対応kernel**: MLAの圧縮latentやsparse indexを前提とした専用kernelを使い、通常のMHA用pathへ無理に変換するmemory / compute overheadを減らせる。
- **CUDA Graph**: decode等で繰り返すkernel列をcaptureし、tokenごとのCPU launch overheadを減らせる。full / breakable graph等でdynamic servingとGraphの両立範囲を広げている。
- **kernel fusion / compiler pass**: activation→quantization、RMSNorm、MoE routing等の小operationをfused kernelへまとめ、中間tensorのHBM書き戻しとkernel launchを削減できる。
- **external KV connector**: KV storeやremote memory backendをconnector経由で差し替えられ、serving engine本体とdata placementを分離できる。multi-node / disaggregated servingで重要。
- **OpenAI互換API**: chat / completion等をOpenAI互換endpointとして提供し、既存applicationからserving backendを差し替えやすい。
- **distributed deployment**: 単一GPU、multi-GPU、multi-node clusterまで同じserving stackで構成できる。scheduler、cache、parallelism、connectorを組み合わせ、単なるkernel libraryではなくcluster serving基盤として使える。
- **metrics / observability**: KV hit率、offload量、queue、latency等を観測し、cache policyやcapacity planningを調整できる。大規模運用では「速いkernel」だけでなく、どこが律速かを見られることが重要。

以下の更新履歴は、**memory階層、分離serving、MoE通信、量子化、投機的デコード、GPU kernel**がどこまで実用範囲を広げたかを追う。

## 2026-09-23

- **v0.30.0 — released 2026-09-22 UTC**: 762 commits / 315 contributorsを含む大型release。主な更新は、post-quantized / TP-sharded weightをGPU常駐daemonに保持し再起動時にCUDA IPCでmapする**Fast Start**（`--load-format ipc_cache`、FP4・multi-node TP対応）、sparse-MLA decodeのKV pageをpinned host memoryへspillしGPU hot bufferでtop-k missを処理する**HiSparse**、Model Runner V2のdual-batch overlap・pipeline parallel下のMTP/EAGLE3/DFlash/DSpark・オンライン受理推定によるadaptive verification、Qwen3.8-Flash-NextのQSA/PLE/FP8 indexer最適化、Kimi K3のKDA/MLA kernel改善、PCP+DCP・Elastic EP・Mooncake/NIXL系の大規模serving拡張。release noteではModel Runner V2のCUDA Graph captureがH200で**12s→2s**、engine initが**28.9s→8.2s**、Kimi K3のgrouped FP8 MLA cache insertionはsmall batchで**4〜6倍**、mixed-batch KDA gather/scatter除去はE2E throughput **+5.2〜7.7%**と報告。[v0.30.0 release](https://github.com/vllm-project/vllm/releases/tag/v0.30.0)

## 2026-09-17

- **DeepSeek-V4.1向けFlashMLA Mega Attention + NVFP4圧縮KV cache — merged 2026-09-16 UTC**: Q RoPE、sparse attention、inverse RoPE、FP8 castをmega-attention kernelへ融合し、NVFP4 compressed KV recordを追加。SM100の対応topologyでは既定backendとなる。NVFP4 recordは従来のFP8系recordより約45%小さく、単一GB300・CUDA Graph有効のdecode microbenchmarkではTP1で最大約**1.45倍**。TP2〜TP8は概ね同等で、prefill性能は未測定。GPQA / GSM8Kのend-to-end比較ではaccuracy差はsampling noise内。[PR #56935](https://github.com/vllm-project/vllm/pull/56935)

## 2026-09-15

- **オンライン受理推定でadaptive verificationをMTP / EAGLE3 / DFlash系へ拡張 — merged 2026-09-14 UTC**: draft logitsの `logit(max q)` から受理確率を継続学習し、学習済みconfidence headなしでもverification batchを動的にtrimする。concurrency 64の測定でMiMo-V2.5-Pro + DFlash **+19.0%**、Inkling + MTP8 **+17.6%**、Kimi-K2.5 + DFlash **+44.5%**、Muse-Glimmer + DFlash2 **+14.7%**の平均出力throughput向上。DeepSeek-V4-Flashではtrained headに対して確率的draftingでthroughput **+2.1%**、median TPOT **-3.8%**。[PR #52228](https://github.com/vllm-project/vllm/pull/52228)

- **ROCm DeepSeek-V4.1のmHC post + delayed pre projectionを融合 — merged 2026-09-14 UTC**: AITER fused kernelで小batch decodeの各seamから1 launchを除去。40 layer × 2 seamでforward stepあたり80 launchを削減し、MI355X・TP4の二方向crossover測定でmean ITL **6.9015 → 6.8141 ms（-1.28%）**。[PR #56513](https://github.com/vllm-project/vllm/pull/56513)

## 2026-12-26 — v0.36.0（正式版）

- 2026-12-25 10:21 UTC公開の正式版（1,055 commits / 427 contributors、うち新規107名）。
- **Attention・KVキャッシュ・投機的デコード**: Hopper SM90上でFlashAttention 4によるネイティブFP8-KV注意（`#63139`、初回prefix-cachedプリフィル時に単発CuTeDSL JITあり）、全層注意NVFP4＋SWA FP8の層別KVキャッシュ（`#69031`）、`--attention-backend CAKE`（FlashInfer Cake FMHA、`#71023`）、Intel XPU `XPU_ATTN`およびExtensible KV Cache（`#69588`, `#65280`）を追加。KVサイズ測定warmupをnullブロック書込みへ変更し、`--release-weight-page-cache` を新設。投機的デコードではZAYA1.5-8B-Diffusion自己投機（`#73426`）、Cohere単独DSparkドラフト（`#73757`）、階層LMヘッド（`#67300`）、Nemotron-3.5-Transcribe ReplaySSM（`#65520`）、FP32状態GDN ReplaySSM（`#71166`）などを追加。
- **P/D分離・階層オフロード・大規模分散**: HiSparseのAMD ROCm有効化（`#60358`）やPP間コンテキスト並列シャード転送（`#72131`）、Lazyファイルシステムブロック確保（`#60128`）、Grace CPU固定メモリP2Pティア（`#73113`）、コネクタ非依存のP/D KVチェックサム検証、Mooncakeによる異なるPP分割サイズ間のKV再利用（`#67532`）、LMCache MPコネクタv0.5.8同期（`#68540`）を収録。
- **NVIDIA / ROCm性能・LoRA・モデル（数値は公式リリース記載の条件付き報告値）**: NVIDIAではGLM-5.3-Flash Hopper特化decode（E2E `+11.8〜12.0%`、`#70003`）とグループ化CuTeDSL MoE（`+4.2%`、`#73101`）、Forward毎の逆量子化を廃したHumming WNA16線形演算（`1.1〜3.4倍`、`#69020`）、約3倍高速な厳密Triton top-k/top-pサンプラ（`#66792`）等を導入。ROCm 10.1イメージはPyTorch 2.14 / AITER v0.1.31.post1 / `amd-kernels v20261201.00` へ更新し、Qwen4-35B-A3B FlyDSL `--monokernel` やMiniMax-M3.1-Flash NVFP4モノデコードを収録。LoRAではDP併用MoE LoRAおよび非ローカルエキスパートスキップ、Punica経由MLA吸収射影を追加。新モデルはQwen4 MoE（CUDA/ROCm/XPU・NVFP4/DGX Spark対応）、Amazon-FMR Ergo（MI350X/MI355X、Hopper Humming MXFP4×BlockFP8）、Molmo3等を追加。
- **破壊的変更・非推奨**: legacy `gptq_gemm` / `ExllamaLinearKernel`（Hummingへ置換）、RustフロントエンドgRPC `Render` サービス、`oss-harmony` 依存関係、`nixl-cu12` を削除。EPLBとLoRAの同時指定は起動時即エラー化し、Mambaモデルの `prefix_cache_retention_interval` は `0` または `None` のみに制限、`LLM(chat_template=...)` は `ChatTemplateConfig` へ非推奨化された。配布wheelは `cp311-abi3` タグ（CUDA 13.2）へ移行し、Rubin SM107単独ビルドにも対応。
- [v0.36.0 release](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)

## 2026-12-08 — v0.35.0（正式版）

- 1,709 commits / 571 contributors（うち新規193名）を含む正式版。**新モデル対応**: Kimi K3.1 Pro（Blackwell / MI355X、DCP・P/D分離・GQA DSpark draft対応）、Tencent HY4 / HY4 Flash（multimodal・DFly投機的デコード・ROCm MI355X対応）、Inkling 2 Small / Mini、NVIDIA Nemotron Shortcut（text・MTP・vision-language）と Nemotron Labs Diffusion 3B / 8B、Liquid AI LFM3-Omni、MiniCPM5-15B-A2.5B、IBM Granite Docling、ShieldGemma 2（`/classify`向け）。Transformers backend経由で OmniASR / Youtu-LLM、Base Labs mammoth-1 / elephant-1 も追加。あわせて **DeepSeek-V4.1 の A100（SM80）/ H100（SM90）対応**を追加。
- **既定runtimeの更新（breaking寄り）**: 全release Docker imageの既定が Python 3.12 → **Python 3.14**、既定CUDA buildが CUDA 13.0 → **CUDA 13.2.1（FlashInfer 0.7.6.post1）**、ROCmが **ROCm 10.1**（AITER v0.1.30.post2 / MORI v1.2.4）へ移行。
- **性能（いずれも著者報告・条件付きで、一般化しない）**: GLM-5.3-Flashで `latency_specialized` をGB300既定化しE2E throughput **+27.0%**、MiniMax-M3.1-FlashのCuTe DSL specialized decodeがGB300・concurrency 1でdecode step **32〜33%高速化**、Qwen4Exp Blackwell FP8 QSAでdecode / verify **2.63倍**・prefill **1.37〜1.42倍**、ROCmではDeepSeek-V4.1-Flash TP8 `--monokernel`（gfx942）が8×MI300Xでdecode step **2.16倍（c=1）**等。
- **engine core / serving**: DSpine投機的デコード、anchor-first DFlash / DFlash2、P/D prefiller向け `prefill_context_kv_only`、`--async-scheduling-depth`、pure TPでのdual-batch overlap、HiSparseのGLM-5.3-Flash / HY4 Flash / QSA等への拡張、GDS KV offloading等を追加。
- **削除・非推奨（breaking change）**: Mamba1のモデル・kernelを削除。DBRX、TeleChat2 / 3、TeleFLM、OpenPangu-VL、`JinaEmbeddingsV5Model`、`lm-format-enforcer` backend、`--mamba-cache-mode` / `--log-config-file` / `--disable-cascade-attn` 等を削除。embedding / lm_head LoRAはopt-in化。legacy `grpc_server` / `api_server` / `run_batch` と TorchAO量子化backendは v0.37.0 で削除予定として非推奨化。
- [v0.35.0 release](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)

## 2026-11-16 — v0.34.0（正式版）

- 1,061 commits / 412 contributors。**Extensible KV cacheがデフォルト有効**になり、warmupとCUDA graph capture後に実際に空いているmemoryからKV cacheサイズを決める。`gpu_memory_utilization`のデフォルトは1.0。公式例ではMiniMax-M3（H200）でKV容量が433k→672k tokensへ拡大し高concurrencyでthroughput向上・TTFT低下、一方で一部モデルではTPOTがconcurrency 128で+6〜18%になり得ると明記されている。無効化は `--gpu-memory-utilization 0.9` または `--no-enable-extensible-kv-cache`。
- **Breaking change**: Model Runner V1を削除しMRV2のみ（`VLLM_USE_V2_MODEL_RUNNER=0`は起動時エラー）。デフォルト `--block-size` が16→64（ROCm paged attentionは16のまま）。**ROCm 7.2の成果物を廃止しROCm 10.0のみ**。`huggingface_hub>=2.0.0`必須。QuTLASS / `fp_quant` とMarlin W4A8を削除（checkpointが読めなくなるものを含む）。
- 新モデル: Mistral Large 4（1T total / 52B active、FP8・NVFP4）、MiniMax-M3.1-Flash、Liquid AI LFM3系、Ripple-65B Preview等10モデル。
- speculative decoding: Suffix decodingがMRV2で動作しArctic Inferenceが不要に。custom speculator向けの宣言的configとプラグインAPI、draft KV cacheのdtypeをtargetへ一致（FP8 target→FP8 draft cache）。
- serving: DP+EPのfault-tolerant scale-down（dead rankを再起動なしで除去しexpert再配置）、checkpoint/restore（CRIU + cuda-checkpoint）、cache-aware admission（opt-in）。
- 公式benchmark（著者報告・条件付き）: Step5 NVFP4 MoE on TRTLLM-Genでdecode最大1.95倍（4×GB200）、GLM-5.3-Flashのtoken-sharded sparse-MLA prefillでTTFT 1.24〜1.40倍（GB200、32K〜128K）。hardware・モデル・入力長に依存する値であり、一般化しない。
- [v0.34.0 release](https://github.com/vllm-project/vllm/releases/tag/v0.34.0)

## 2026-11-02 — v0.33.0（正式版）

- **CUDA 12.9のwheel・`-cu129`イメージを廃止し、CUDA 13.0 only**へ移行（breaking）。PyTorch 2.14.0 / Triton 3.8.0へ更新。ROCmはデフォルト10.0（7.2は `-rocm72` で継続、この版限り）。GitHub Releaseのタグは `v0.33.0rc3` だが、notes見出しと扱いは正式版v0.33.0。
- 新モデル: Reflection Beam-1.0（501B MoE / 23B active、DFlash2 drafter付き）、Recursive Flint、Muse Spark Open、Step-5 Preview、MiniCPM-OCR 1.0等。
- speculative decoding: block-diffusion drafter（DFlash / DSpark等）向けXPress refinerを新設。opt-inのlossy verification「FLy」はMI355X / B300でdecode throughput 1.04〜1.31倍（公式PR benchmark）。DSparkのdraft slot予約廃止によりDeepSeek-V4.1-Flash + DSpark（GB300）で1,373→3,390 output tok/s（公式PR benchmark）。
- KV cache: EAGLE/MTPのprefix-cache hitを保つlookahead block hashesがデフォルト有効。ROCm向け3〜4bit KV cache（ROCM_OCTAVE、RX 7900 XTXでfp16比4.6倍のKV tokens、著者報告）。
- **Breaking change**: Medusa / MLP speculator削除、legacy Ray compiled-graph executor削除、NIXLは1.5以上が必須。生成一時停止中のrequestはHTTP 503を返す。
- [v0.33.0 release](https://github.com/vllm-project/vllm/releases/tag/v0.33.0rc3)

## 2026-10-18 — v0.32.0（正式版）

- `/v1/systemone` に `choice` / `noul` / `score` を返す構造化判定APIを追加。モデルカードに基づく汎用HF tool callと推論parserにも対応。
- NVFP4 KV cacheの対象をSM8x / SM90 / SM12xへ拡張。GLM-5.xではSM100上の `--kv-cache-dtype auto` がFP8 KVを選択し、公式PRはGPU当たりKV容量を半分にする代わりに出力処理量+2.3〜5.5%、TTFT +7〜11%を報告。これはGLM-5.x / SM100条件の値で、他モデルへ一般化しない。ROCmには `ultraquant_4bit` KVを追加。
- Model Runner V2へGPU上の可変長n-gram speculative decoding、Elastic EP、MLA向けpipeline + prefill-context parallel、DFlash / DSpark draft metadataのCUDA Graph内処理を追加。HiSparseのGPU context residencyは高並行性条件で最大58%と報告される。
- `vllm download-kernels` と `vllm preload --preload-autotune` によるkernel / autotune準備、共有memoryのmultimodal tensor領域の既定有効化を追加。Qwen3.8-Flash-Next等の倍率は個別モデル・処理段階の結果であり、全体生成速度を表さない。
- **互換性変更**: Python 3.11以上（3.10非対応）、`transformers>=5.16.1,<5.20.0`、`tokenizers>=0.23.2`。CORSの既定許可元はなしとなったため、browser clientは `--allowed-origins` を設定する。cascade attention等を削除し、CUDA source buildにはGCC 13が必要。Windows 11 / RTX 4070 SUPERでの動作は未検証。
- 出典: [v0.32.0 release](https://github.com/vllm-project/vllm/releases/tag/v0.32.0), [PR #60140](https://github.com/vllm-project/vllm/pull/60140), [PR #40704](https://github.com/vllm-project/vllm/pull/40704), [PR #61009](https://github.com/vllm-project/vllm/pull/61009)

## 2026-10-05

- **v0.31.0（released）**: DeepSeek-V4.1-Flash向けFlashMLA mega attention + NVFP4圧縮KV cacheをSM100既定へ移し、sparse MQA logits、Mega-Gate、TP all-reduce / mHC入力準備 / MoE finalize等のfusionを追加。`vllm preload` のweight-cache daemonは量子化・TP shard済みweightをGPUへ保持してengine再起動時にCUDA IPCで再利用し、DP / MTP draft / health-readinessにも対応した。Model Runner V2ではdraft-model speculative decodingとcustom logits processorを追加し、DFlash async scheduling、DSpark adaptive verification等を拡張。MoonEP、prefill context parallelism + DP、DeepEPv2 + sequence parallelism、KV offloading back-pressure detectionも追加された。`tokenizer_mode="slow"`削除、online `quantization="fp8"`置換等のbreaking changeを含む。[release](https://github.com/vllm-project/vllm/releases/tag/v0.31.0)

## 2026-09-13

- **Sparse MLAでPCP+DCP併用を追加 — merged 2026-09-12 UTC**: prefill queryを分割するPCPとdecode KVを分割するDCPを同じsparse-MLA deploymentで併用可能にした。4×GB200・GLM-5.3 NVFP4、32768 input / 1 outputの測定ではTP4のTTFT **5512.1 ms**に対しPCP4+DCP4は **3326.8 ms（約1.66倍高速）**。ただし1 input / 1024 outputでは現行PCP4+DCP4 piecewise pathが **735.9 tok/s**で、TP4 **3412.7 tok/s**やDCP4 **2236.8 tok/s**より遅い。長文prefillの構成自由度は増す一方、decode pathには最適化余地が残る。[PR #56157](https://github.com/vllm-project/vllm/pull/56157)

## 2026-09-12

- **Kimi K3向けFP8 MLA cache挿入をgroup化 — merged 2026-09-11 UTC**: 5 layer分を個別kernelで書き込む経路を1 grouped kernelへ統合。1〜512 tokenの小batchでは概ね **5〜7倍**、2048 tokenでも **4.12倍**のkernel-level speedupを確認し、8192 token以上ではほぼ同等。[PR #55356](https://github.com/vllm-project/vllm/pull/55356)

- **DeepSeek-V4系sparse indexerの不要なTriton再コンパイルを削減 — merged 2026-09-11 UTC**: `NUM_TOKENS`、`NUM_BATCHES`等のruntime shape値を`tl.constexpr`から外し、sequence lengthやbatchごとにcompile cache keyが分裂する問題を解消。特にcold cacheのlocal inferenceでpromptごとに数秒単位のJIT待ちが発生し得る経路を改善。[PR #56153](https://github.com/vllm-project/vllm/pull/56153)

## 2026-09-11

- **ROCm共有expertの複数stream重ね合わせ範囲を拡大 — merged 2026-09-10 UTC**: Qwen3.5-35B-A3Bのgfx950・TP8/DP1・同時実行64で出力throughput **4,566→5,967 tok/s（+30.7%）**、DeepSeek-V4-Proでは **2,010→2,374 tok/s（+18.1%）**。共有expert計算を別streamへ重ねる条件を拡張し、skinny GEMMの並行実行安全性も修正。[PR #56098](https://github.com/vllm-project/vllm/pull/56098)

- **batched CUTLASSのMoE workspace過剰確保を解消 — merged 2026-09-10 UTC**: dispatch rank数の二重計上を除去し、DeepSeek-V3・DP32・local expert 16の例で共有workspaceを **112 GiB→3.5 GiB / GPU** に削減。大規模expert parallel時の不要なGPUメモリ予約を大幅に減らす。[PR #55579](https://github.com/vllm-project/vllm/pull/55579)

## 2026-09-10

- **Qwen3.8 PLEのCPU退避とEngram並列化 — merged 2026-09-09**: PLE埋め込み表をページ固定したCPUメモリへ保持し、GPUがCUDAの統一仮想アドレス（Unified Virtual Addressing; UVA）から必要行を直接読む経路を追加。Engramテンソル並列（Engram Tensor Parallelism; ETP）もTP×DPへ拡張。単一実測ではCPU退避後も性能は概ね横ばいで、GPUメモリ配置の自由度を高める更新。[PR #54371](https://github.com/vllm-project/vllm/pull/54371)

## 2026-09-05

- **手動activation quantization fusionの適用開始 — merged 2026-09-03**: これまでcompiler passが後から検出して融合していた「活性化関数の実行 → FP8量子化」を、model実装側から明示的に1つのfused kernelへ流せる経路を追加した。

  具体的にはLlama MLPの`down_proj`前で、`SiluAndMul`による活性化と静的FP8量子化（static FP8 activation quantization）を、`fused silu_and_mul_quant`へまとめられるようにする。

  **融合（fusion）**は、別々のGPU kernelなら中間結果をVRAMへ書き戻して再読込する処理を1つにまとめ、kernel起動回数とmemory trafficを減らす最適化である。手動fusionが使われた場合はcompiler側の`ActivationQuantFusionPass`が同じ処理をもう一度融合しないよう制御する。

  このPRには独立した速度benchmarkはなく、現時点では「fusionをmodel側から確実に適用できる基盤」の追加として見るのが適切。[PR #51415](https://github.com/vllm-project/vllm/pull/51415)

## 2026-09-04

- **依存待ち前にweightを先読みするfused Q/KV RMSNorm改善 — merged 2026-09-03**: PDL（Programmatic Dependent Launch; GPU kernel間の依存関係をGPU側で待つ仕組み）で前処理完了を待っている間にも、前処理結果へ依存しないgamma weightは読み込める。そのため待機前にweight loadを開始し、memory accessと依存待ちを重ねるよう変更した。さらにhidden width 2048以上では8 warp化。Kimi-K3 / DeepSeek-V4のattention前段で使うfused Q/KV RMSNorm kernelを **4.02 → 3.55 µs（約12%短縮）**。[PR #55020](https://github.com/vllm-project/vllm/pull/55020)

- **MLA decodeのquery連結＋KV cache書き込み短縮 — merged 2026-09-03**: MLA（Multi-head Latent Attention; K/Vを低次元latentへ圧縮して保持するattention）のdecode前処理で、queryの連結と新しいKV cache entryの書き込みを行うkernelを改善した。token数に応じて1行を処理するwarp数を変え、依存待ち前に独立loadを進め、後続attention kernelも可能な時点で早く起動する。kernel latencyは **2.95 → 2.06 µs（30%短縮）**、安定decode時のtoken間遅延（Inter-Token Latency; ITL）は **約0.40%短縮**。[PR #54896](https://github.com/vllm-project/vllm/pull/54896)

## 初期収録期間

2026-06-03〜2026-09-03

## 要点

この3か月でvLLMは、単一GPUの高速推論engineというより、**KV cacheをGPU外へ階層化し、prefillとdecodeを別workerへ分離し、MoE通信・投機的デコード・weight offloadまで統合するserving基盤**へ広がっている。

特に重要なのは以下の流れ。

1. KV cacheをGPU以外のCPU・object storage・diskなどへ逃がすmulti-tier化
2. prompt処理のprefillとtoken生成のdecodeを別GPU群へ分けるP/D分離（prefill/decode disaggregation）
3. draft modelや複数token予測を使い、1回の本体model実行で複数tokenを確定するspeculative decoding
4. MoE expert通信やrouting kernelの低遅延化
5. GPU memoryへ収まらないweight / KVを外部tierへ置くoffload

## 主要更新

### 2026-10-12 — ReplaySSM：状態空間モデルの再帰状態保持最適化（研究・統合進展）
- 状態空間モデル（SSM）の再帰状態を定期的な状態保存と直近入力のバッファへ分け、毎トークンの巨大状態書き戻しを減らす。投機的復号で候補を棄却するときは入力バッファの位置を巻き戻す。再帰的な量子化誤差を防ぐ高精度状態と低精度読み出し複製も提案。
- B300/H100等の**限定条件**ではバッチ256のカーネル1.46〜1.80倍、復号ステップ全体1.20〜1.47倍、バッチ512の120B級で投機的復号処理量が既存vLLM比1.85〜2.10倍。**バッチ1では改善なし**。
- 上流vLLMへの統合はMamba2の標準復号経路が中心。GDN・投機的復号の一部は未統合の公開プルリクエストや研究用分岐にあり、全機能が標準安定版ですぐ利用できるわけではない。[NVIDIA解説](https://developer.nvidia.com/blog/replayssm-rethinking-state-storage-for-faster-hybrid-model-decoding/)／[論文](https://arxiv.org/abs/2610.13778)／[実装](https://github.com/Johnny-Liou/ReplaySSM)

- **2026-06-15 — v0.23.0（released）**: CUDA Graphを途中で抜けられるbreakable graph、pipeline bubble削減、object storageを第2階層として使うmulti-tier KV cache、requestごとに異なるoffload policyを追加。[release](https://github.com/vllm-project/vllm/releases/tag/v0.23.0)

- **2026-06-29 — v0.24.0（released）**: KV cacheが外部tierに存在するかを複数requestまとめて非同期確認する仕組み、NIXLによるprefill worker→decode workerへのKV直接転送、MoE通信backendのDeepEP v2、投機的デコード方式DFlashを追加。FlashInfer sparse-index cacheでTTFT 2〜4%、prefill planningでend-to-end throughput 4%、FP8行列積の不要padding回避で20%、MoE buffer前確保で9〜14%向上。[release](https://github.com/vllm-project/vllm/releases/tag/v0.24.0)

- **2026-07-11 — v0.25.0（released）**: workloadに合わせてdraft量を変えるdynamic speculative decoding、より広範囲をcaptureするfull CUDA Graph、複数方式を統一的に扱うUniversal speculative decoding、DSpark、token単位KV offload、object-store / NIXL connector、非同期expert負荷分散（EPLB）、RDMA NIC選択を追加。[release](https://github.com/vllm-project/vllm/releases/tag/v0.25.0)

- **2026-07-27 — v0.26.0（released）**: KV offload量やhit率を観測するmetrics、data-parallel replicaごとにcache階層を意識するtiering、DFlashとMoE routing kernelを強化。specialized routingでTPOT（Time Per Output Token; 出力1 tokenあたり時間）2.94%改善、`fused_topk_bias` kernelは1.5〜2倍高速化。[release](https://github.com/vllm-project/vllm/releases/tag/v0.26.0)

- **2026-08-10 — v0.27.0（released）**: FlashAttention 4でFP8 KV cache対応、sequence parallelism、汎用P2P KV secondary tier、差し替え可能なcache eviction policy、NIXLによるP/D分離、MoRIIOによるtensor-parallel ↔ data-parallel間KV移動を追加。sparse MLAの空kernel launch削減は約2倍、router skipはTTFT 3.4%、workspace再利用は3.9%改善。[release](https://github.com/vllm-project/vllm/releases/tag/v0.27.0)

- **2026-08-26 — v0.28.0（released）**: requestや負荷に応じて投機token数を変えるadaptive speculative budgetによりDSpark TTFT約60%改善。shared expertをGPU間分割して約17 GiB/GPU削減。さらにExpert / Prefill / Decodeを別GPU群へ分けるE/P/D分離、weight offload、diskを含むtiered KV、KVの部分読込、不要なGPU↔CPU同期除去、MXFP4/NVFP4 low-bit kernelを追加。[release](https://github.com/vllm-project/vllm/releases/tag/v0.28.0)

### 用語メモ

- **TTFT（Time To First Token; 最初のtokenが返るまでの時間）**: prompt送信から最初の出力までの待ち時間。
- **TPOT（Time Per Output Token; 出力tokenあたり時間）** / **ITL（Inter-Token Latency; token間遅延）**: 生成開始後の体感速度を見る指標。
- **P/D分離（Prefill/Decode disaggregation）**: promptを一括処理するprefillと、1 tokenずつ生成するdecodeを別GPU群へ分け、各段階に適したhardware割当を行う方式。
- **multi-tier KV cache**: KV cacheをGPU HBMだけでなくCPU DRAM、remote memory、object storage、diskなど複数階層へ置く方式。
