# Offload / Hierarchical Memory

GPUメモリに収まらないLLMを動かすため、主に**model weightやMoE expert**をCPU memory、peer GPU HBM、SSD / Flashなどへ置き、必要な部分だけGPUへ移す、CPU/GPUで分担して計算する、storage側で計算する研究をまとめる。KV cache固有のoffloadは [KV Cache Offload / Recomputation](../10-kv-cache-offload-recomputation/) に分離する。

<!-- survey:auto:start -->
## 自動生成の論文一覧（173本）

[この系統だけ検索](https://uni042.github.io/llm-paper-summary/inference/01-offload-hierarchical-memory/)

分類は相互排他的。直近12か月は公開年月ベース（現在は **2026-02〜2027-01**）。直近12か月でリポジトリ内被引用が1件以上ある論文は注目枠へ分離し、それ以前は現在月から12か月単位の「2年前」「3年前」…に分け、各区分内を引用数順に並べる。「リポジトリ内被引用」は収録済み別論文の一次資料の参考文献欄を構造化した `references` から、同一リポジトリ内論文への参照を数える。
「実装」は論文メタデータで明示されたコード／実装情報のみを表示し、未確認は `—` とする。

### 注目：直近12か月・リポジトリ内で被引用（2026-02〜2027-01）

- **2026-07 · [FlashAccel: Leveraging High-Bandwidth Flash (HBF) for High-Throughput LLM Inference](2026-2607.10186-flashaccel-high-bandwidth-flash-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：19  
  HBM級帯域・大容量の高帯域フラッシュをGPUへ統合し、SRAM先読み、重み/KV専用配置、KVの選択的HBM複製、追記型永続管理を協調させて、モデル重みとKVキャッシュをフラッシュ上で直接高並列アクセスする推論アクセラレータ。

- **2026-08 · [HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash for KV-Centric LLM Serving](2026-2608.11668-high-bandwidth-flash-kv-serving-characterization.md)**  
  実装：[✓](https://github.com/pku-lemonade/TokenSim) ・ リポジトリ内被引用：13  
  SSD型KV退避の保存先だけをHBFへ置換すると、近接メモリ減少・書込主体化・熱／耐久制約が利点を上回り、遅延が2〜5.5倍悪化することを本番トレースで示す。

- **2026-04 · [FluxMoE: Decoupling Expert Residency for High-Performance MoE Serving](2026-2604.02715-fluxmoe-decoupling-expert-residency.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  FluxMoEは層の実行直前だけ必要な専門家重みをGPUへ実体化し、直後に解放するPagedTensorと帯域比例のストリーミングで、KVキャッシュを圧迫する常駐重みを減らす。

- **2026-08 · [DASH: Beyond Capacity: Scalable MoE LLM Inference via High-Bandwidth Flash with Direct GPU and HBM Paths](2026-2608.14333-dash-beyond-capacity-scalable-moe-llm-inference-via-high-bandwidth-flash-with-di.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  DASHは将来型High-Bandwidth FlashをGPU/HBM近傍へ接続し、専門家重みをGPUへ直送する経路とHBM経由経路を並行利用して、大容量MoEのフラッシュ転送待ちを減らす。

- **2026-05 · [CRAFT: Fine-Grained Cost-Aware Expert Replication For Efficient Mixture-of-Experts Serving](2026-2603.28768-craft-cost-aware-expert-replication.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  MoE各層の専門家負荷偏りから複製1個当たりの均衡改善を推定し、限られたGPUメモリを効果の高い層へ集中配分して、過剰複製によるKV容量減少を避ける。

- **2026-03 · [A Cost-Effective Near-Storage Processing Solution for Offline Inference of Long-Context LLMs](2025-2502.09921-hilos-near-storage-processing.md)**  
  実装：[✓](https://github.com/hongsunjang/HILOS/tree/asplos26) ・ リポジトリ内被引用：8  
  市販SmartSSD上で自己注意をKVの近くへ移し、X-キャッシュと遅延KV書戻しを組み合わせることで、長文脈オフライン推論を通常SSD型オフロード比で最大7.86倍高速化する。

- **2026-04 · [SpecMoE: A Fast and Efficient Mixture-of-Experts Inference via Self-Assisted Speculative Decoding](2026-2604.10152-specmoe-self-assisted-speculative-decoding.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  MoE自身の常駐層と少数ホットエキスパートをドラフト化し、投機検証でエキスパート転送を集約してCPU/SSDオフロードMoEの通信量と推論時間を削減する。

- **2026-08 · [Potential Applications of HBF in LLM Serving Systems](2026-2608.13127-hbf-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  本研究はHigh-Bandwidth FlashをHBMの代替でなく容量階層としてMoE専門家の複製と複数モデル重みの常駐を増やし、遠隔通信・読み込み・負荷偏りを減らせるか検討する。

- **2026-08 · [FLINT: Efficiently Leveraging High Bandwidth Flash for Capacity-Scalable LLM Inference Acceleration](2026-2608.25062-flint-efficiently-leveraging-high-bandwidth-flash-for-capacity-scalable-llm-inference-acceleration.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  高帯域フラッシュを巨大モデル重みの近接容量層として使い、動的読み出し結合・更新隔離・読み出し専用変換表で従来方式比六・二倍の復号処理量を実現する。

- **2026-05 · [ZipMoE: Efficient On-Device MoE Serving via Lossless Compression and Cache-Affinity Scheduling](2026-2601.21198-zipmoe-lossless-compression-cache-affinity-scheduling.md)**  
  実装：[✓](https://github.com/npnothard/ZipMoE-ICML26) ・ リポジトリ内被引用：6  
  BF16指数部の統計冗長性を無損失圧縮し、NVMe読出しとCPU並列展開を4状態キャッシュと近似保証付きスケジューラで重畳して、共有メモリ型端末のMoEを入出力律速から計算中心へ移す。

- **2026-07 · [TF-Engram: A Train-Free Engram with SSD-Backed Memory for Large Language Models](2026-2607.07388-tf-engram-ssd-backed-memory.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  フレーズ専用意味記憶を訓練なしで構築し、GPU・DRAM・NVMe SSDへ階層配置、中間層の早期予測でSSD読出しを先読みする外部記憶。100Mエントリで平均精度59.4、GPU使用3.06GBを報告。

- **2026-06 · [WiSP: A Working-Set View of Mixture-of-Experts Serving on Extremely Low-Resource Hardware](2026-2606.21868-wisp-working-set-moe-serving-low-resource-hardware.md)**  
  実装：[✓](https://github.com/nokia-applied-research/WiSP) ・ リポジトリ内被引用：5  
  WiSPはルーティング履歴から再利用される専門家をGPUワーキングセットとしてLRU保持し、限られたVRAMを専門家とKVキャッシュの限界便益で配分して、PCIe転送とKV不足を抑える。

- **2026-06 · [ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories](2026-2606.12556-itme-cxl-hybrid-tiered-memory-expansion.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  CXLハイブリッドメモリ内のDRAM+NVMeをTB級の遠隔メモリとして公開し、重みと長文KVの予測可能なアクセスを多段DMA先読み・読出し優先I/Oで隠して、CPU DRAMを超える推論状態を保持する階層メモリ方式。

- **2026-05 · [CoX-MoE: Coalesced Expert Execution for High-Throughput MoE Inference with AMX-Enabled CPU-GPU Co-Execution](2026-2605.17889-cox-moe-coalesced-expert-execution-for-high-throughput-moe-inference-with-amx-en.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  CoX-MoEは、専門家混合モデル（Mixture of エキスパート; MoE）を限られたGPUメモリで大バッチ推論する際の処理率を改善する、CPUとGPUの協調実行システムである。

- **2026-03 · [TriMoE: Augmenting GPU with AMX-Enabled CPU and DIMM-NDP for High-Throughput MoE Inference via Offloading](2026-2603.01058-trimoe-gpu-cpu-ndp-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  高・中・低頻度専門家をGPU・行列演算CPU・DIMM近傍処理へ三分し、予測付き再配置で単一GPUのMoEオフロードを高速化する。

- **2026-03 · [Pooling Engram Conditional Memory in Large Language Models using CXL](2026-2603.10087-pooling-engram-conditional-memory-in-large-language-models-using-cxl.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  条件付き記憶は言語モデルの条件付き記憶を、通常のTransformer計算から分離した大規模なN-gram埋め込み表で保持する。

- **2026-03 · [FluxMem: Adaptive Hierarchical Memory for Streaming Video Understanding](2026-2603.02096-fluxmem-adaptive-hierarchical-memory-for-streaming-video-understanding.md)**  
  実装：[✓](https://github.com/YiwengXie/FluxMem) ・ リポジトリ内被引用：5  
  すべての視覚トークンを保持すると、時間の経過とともに事前充填（プリフィル）の費用、KVキャッシュ、GPUメモリ使用量が増加する。直近のフレームは細部を残し、少し古いフレームは隣接時刻との重複を除き、さらに古いフレームは空間的に類似する領域を一つの代表トークンへ統合する。

- **2026-03 · [DyMoE: Dynamic Expert Orchestration with Mixed-Precision Quantization for Efficient MoE Inference on Edge](2026-2603.19172-dymoe-dynamic-expert-orchestration-with-mixed-precision-quantization-for.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  DyMoEは、混合専門家モデル（Mixture-of-Experts、MoE）をGPUメモリが12〜24GB程度に制約された端末で動かすため、専門家ごと・層ごと・入力ごとに必要な重み精度を変える推論システムである。

- **2026-09 · [Dynamic HBM Repartitioning for Multi-Turn MoE Serving](2026-2609.13537-dynamic-hbm-repartitioning.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  専門家重みとKVキャッシュ間のHBM境界をCUDA VMMで動的再分割し、マルチターンMoEのprefix-キャッシュ cliffを緩和する。

- **2026-09 · [Building py-kvcache: A Performance Characterization of External KV Caching for vLLM with NVMe SSDs](2026-2609.11744-building-py-kvcache-a-performance-characterization-of-external-kv-caching-for-vllm-with-nvme-ssds.md)**  
  実装：[✓](https://github.com/atlarge-research/py-kvcache) ・ リポジトリ内被引用：4  
  GPU・CPU・NVMe間のKV再利用を実測し、非同期直接I/O、固定容量ステージング、待機列先読み、再計算との損益分岐判定を組み合わせたvLLM外部KVキャッシュを実装・評価する。

- **2026-08 · [DoMoE: Domain-Aware Semantic Expert Prediction for Efficient MoE Inference Under Expert Offloading](2026-c2bfd86b96f6-domoe-domain-aware-semantic-expert-prediction-for-efficient-moe-inferenc.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  GPUメモリに収まらない環境では、使わない専門家をホストメモリに置き、必要なものを転送する。専門家が実際に選ばれてから読み込むと、GPUが転送待ちで止まるため、将来選ばれる専門家を予測して先読み（プリフェッチ）する。

- **2026-07 · [ExpertPlex: A High-Goodput Disaggregated Serving System for MoE LLMs with Adaptive Persistent Kernels](2026-2607.18002-expertplex-disaggregated-moe-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  注意計算だけを相分離し巨大MoEエキスパートを共有、タイル単位の適応型永続カーネルと注意側起動の片側通信で相間干渉を抑え、H800上でインスタンス単位P/D分離比最大2.01倍の有効スループットを達成する。

- **2026-06 · [Moebius: Serving Mixture-of-Expert Models with Seamless Runtime Parallelism Switch](2026-2606.26607-moebius-runtime-parallelism-switch.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  Moebiusは低同時実行時のテンソル並列と高同時実行時の専門家並列を実行中に切り替え、再起動せず各要求を継続して、負荷変動で固定方式が不利になる問題を減らす。

- **2026-05 · [Asymmetric Virtual Memory Paging for Hybrid Mamba-Transformer Inference](2026-2605.22416-asymmetric-virtual-memory-paging-hybrid-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  KVキャッシュと固定長SSM状態を別物理プール・統一仮想アドレスで扱い、割当失敗時だけ容量を移してハイブリッドLLMのメモリ不足と処理性能を改善する。

- **2026-09 · [SSD-LLaMA: SSD-Native Inference for Trillion-Parameter MoE at 1+ Token/s on a Consumer PC](2026-2609.18110-ssd-llama-ssd-native-trillion-parameter-moe.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  エキスパート単位のSSD直接読出し、SSD・RAM・VRAM三階層キャッシュ、CPU・GPU実行分担を統合し、巨大MoEを一般消費者向けPCで高速に実行する。

- **2026-09 · [SeqMoE: Toward Full-Load Performance via Predictive and Graph-Compatible MoE Offloading](2026-2609.12978-seqmoe-predictive-graph-compatible-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  専門家活性化の系列予測、期限付きプリフェッチ、将来予測キャッシュ、CUDA Graph互換実行を統合し、MoEオフロードの転送待ちと実行時オーバーヘッドを同時に削減する。

- **2026-09 · [HBFSim: Fast and Faithful Simulation of High-Bandwidth Flash Under Real GPU Execution](2026-2609.09800-hbfsim-high-bandwidth-flash-real-gpu-execution.md)**  
  実装：[✓](https://github.com/SlugLab/HBFSim) ・ リポジトリ内被引用：3  
  実GPU上のLLMをPTX計装し、未実機化のHBFについて遅延・容量・熱・保持・リフレッシュを閉ループで差し込むシミュレータ。110GiB論理容量やvLLMの同一出力を実データで検証する。

- **2026-08 · [Cacheable by Design? Training Mixture-of-Experts Routers for Locality Against the Edge Memory-Bandwidth Wall: A Pre-Registered Negative Result with a Systems Measurement Study](2026-2608.18261-cacheable-by-design-expert-locality.md)**  
  実装：[✓](https://github.com/Shriniwas410/cacheable-by-design) ・ リポジトリ内被引用：3  
  SSDオフロードMoEでは自然な専門家局所性だけで帯域壁を越えられず、局所性学習も品質低下なしには成立しないことを事前登録で示し、学習＋キャッシュ認識再ルーティングなら約80%のミス削減を得る境界を測定した。

- **2026-06 · [A Spatio-Temporal Expert Prefetching Framework for Efficient MoE-based LLM Inference](2026-2606.15453-spatio-temporal-expert-prefetching.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  ST-MoEは、隣接層と直前トークンのゲート相関から次層専門家を予測してオフチップDRAMから先読みし、誤り時は正しい重みを追加取得してデコードの転送待ちを減らす。

- **2026-05 · [TokenStack: A Heterogeneous HBM-PIM Architecture and Runtime for Efficient LLM Inference](2026-2605.05639-tokenstack-heterogeneous-hbm-pim-runtime.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  HBM4の同一スタック内を高密度容量層とPIM計算層へ分け、高頻度KVだけを演算近傍へ動的配置することで、AttAcc比で処理量1.62倍・SLO処理容量1.70倍を達成する。

- **2026-05 · [TIDE: Efficient and Lossless MoE Diffusion LLM Inference with I/O-aware Expert Offload](2026-2605.20179-tide-io-aware-expert-offload.md)**  
  実装：[✓](https://github.com/ims-kdks/TIDE) ・ リポジトリ内被引用：3  
  拡散MoEで近接デノイズ段階の専門家活性が安定する性質を使い、専門家配置を数ステップごとだけ更新してCPU計算とPCIe転送を両方抑え、出力を変えず単一GPU推論を高速化する。

- **2026-05 · [PALS: Power-Aware LLM Serving for Mixture-of-Experts Models](2026-2605.21427-pals-power-aware-moe-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  GPU電力上限とバッチ量を共同制御しエネルギー効率最大26.3%、サービス品質違反4–7倍改善。

- **2026-04 · [Efficient, VRAM-Constrained xLM Inference on Clients](2026-2604.26334-efficient-vram-constrained-xlm-inference-on-clients.md)**  
  実装：[✓](https://github.com/deepshnv/pipeshard-mlsys26-ae) ・ リポジトリ内被引用：3  
  大きなLLMをVRAM容量が不足する単一GPUで動かすには、モデル重みの一部をシステムメモリ（システム RAM）へ置き、中央処理装置（CPU）で計算するか、必要な時点でグラフィックス処理装置（GPU）へ転送する必要がある。

- **2026-02 · [DALI: A Workload-Aware Offloading Framework for Efficient MoE Inference on Local PCs](2026-2602.03495-dali-workload-aware-moe-offloading-local-pcs.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  DALIは入力ごとの専門家負荷を測ってCPU/GPU配置を各層で動的に変え、残差から次層を先読みし負荷履歴でGPUキャッシュを交換して、ローカルPCのPCIe待ちを減らす。

- **2026-11 · [PagedMoE: Cross-Precision Expert Caching for Token-Level Dynamic Precision in SSD-Resident MoE Inference](2026-2611.03173-pagedmoe-cross-precision-expert-caching-for-token-level-dynamic-precisio.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  精度を別オブジェクトの版ではなく共有エキスパート状態の接頭辞の長さとして表し、不足するビットプレーンだけをSSDから読み足して接頭辞のままCPUで実行することで、動的精度のデータ削減とキャッシュ再利用を両立させ、24GiBキャッシュで一様4ビットの1.56倍のデコードスループットを実機で示したSSD常駐MoE推論系。

- **2026-10 · [MoE-CORE: Coordinated Expert Offloading and Residency for Memory-Constrained MoE Inference](2026-2610.01950-moe-core-coordinated-expert-offloading-and-residency-for-memory-constrai.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  総パラメータが数百B以上になると、単一NPUのメモリに全専門家を置けず、ホストメモリから必要な重みを転送する。MoE-COREは、プリフィルとデコードで必要な専門家の集合と遅延許容度が異なる点に着目し、異なる常駐・転送方式を一つのランタイムで管理する。

- **2026-08 · [Who Should Own the Expert Cache? Kernel-Managed Tiering for Trillion-Parameter MoE Inference](2026-2608.12103-kernel-managed-expert-cache-tiering.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  本研究は1兆パラメータ級の混合専門家モデルの重みを専用管理器でなくLinuxカーネルのページキャッシュに任せ、再利用性と先読み助言を比較してDRAM不足時の管理負担を減らす。

- **2026-07 · [Decoding the Skew: Distribution-Aware MoE Inference with Adaptive Kernel Dispatch](2026-2607.23099-distribution-aware-moe-kernel-dispatch.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  MoEのルーティング偏りを実効エキスパート数でモデル化し、GPU上の実ヒストグラムから条件付きCUDAグラフで適切な融合MoEカーネルを選び、B200上のMoE遅延を短縮する。

- **2026-05 · [MoE-Prefill: Zero Redundancy Overheads in MoE Prefill Serving](2026-2605.02960-moe-prefill-async-expert-weight-streaming.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  プリフィル専用MoEで活性値AllToAllを次層専門家重みの非同期AllGatherへ置換し、CPUオフロードと接頭辞・実FLOPs対応スケジューリングで通信を計算へ隠す。

- **2026-12 · [Myla: Maximizing Yield on Lean Hardware for Resource-Constrained MoE Inference](2026-2612.13878-myla-maximizing-yield-on-lean-hardware-for-resource-constrained-moe-infe.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  旧世代GPU・PCIe環境の実測性能からエキスパート粒度配置とCPU-GPU重畳実行を最適化し、llama.cpp比1.35倍高速化と取得単価あたり最大3.2倍のMoE推論効率を引き出すランタイム。

- **2026-11 · [Tideway: Phase-Aware Tiered Memory Management for MoE Inference on Consumer Devices](2026-2611.14848-tideway-phase-aware-tiered-memory-management-for-moe-inference-on-consum.md)**  
  実装：[✓](https://github.com/Afterglow231/Tideway) ・ リポジトリ内被引用：1  
  VRAMとホストRAMを統合プール化し、プリフィル固定ウィンドウ配置・選択的D2H書き戻し・3分割Piecewise CUDA GraphでSSD退避下でもMoE推論を平均1.97倍高速化する消費者PC向けランタイム。

- **2026-11 · [Activation-Aware Balancing of Fused CPU and GPU Expert Execution for Offline MoE Inference](2026-2611.40668-activation-aware-balancing-of-fused-cpu-and-gpu-expert-execution-for-off.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  融合CPU MoE呼び出しの屋根線コストモデルでCPUとGPU+PCIeのクリティカルパスを毎呼び出し均等化するHeteroMoEを提案し、DeepSeek-R1・Kimi-K2のオフライン推論スループットをH100で1.45〜4.40倍・A6000で1.16〜3.86倍へ高めた。

- **2026-10 · [Activation Sparsity with Weight Approximation for Faster LLM Decoding on Offloaded Weights](2026-2610.02598-activation-sparsity-with-weight-approximation-for-faster-llm-decoding-on.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  退避した重みの読み方を元形式・圧縮近似・省略の三段階に分け、活性値の大きさで割り当てることで、間引きの品質急落を避けながら生成を最大5.57倍高速化した手法。

- **2026-09 · [The Other Half of the Memory Wall: Serving 35B MoEs from SSD with Trained Routing Prediction](2026-2609.18063-edge0-ssd-moe-trained-routing-prediction.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  学習済み事前ルータの予測を実ルーティングとして一トークン先行させ、SSD上のMoE重みを計算と重ねて配送し、35B級を約3GiBで動かす。

- **2026-09 · [OLED-MoE: Accelerating MoE-Based dLLM Inference via Inter-Iteration Locality-Aware Expert Offloading](2026-2609.33385-oled-moe-accelerating-moe-based-dllm-inference-via-inter-iteration-local.md)**  
  実装：[✓](https://github.com/flashserve/OLED-MoE) ・ リポジトリ内被引用：1  
  OLED-MoEは、拡散型大規模言語モデル（diffusion large language モデル、以下dLLM）に混合専門家モデル（Mixture of エキスパート、MoE）を組み合わせたときの専門家重みの配置問題を扱う。そこでCPUメモリに重みを置き、必要な専門家だけをGPUへ転送する、あるいはCPUで計算するオフロードが必要になる。

- **2026-09 · [Mira: Memory-Efficient MoE Inference Using Adaptive Caching and Predictive Expert Staging](2026-2609.38090-mira-memory-efficient-moe-inference-using-adaptive-caching-and-predictiv.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  専門家の将来利用を予測してCPUから先に搬入し、頻出専門家と短期予測専門家を別々のGPUキャッシュで管理する単一GPU向け推論システム。

- **2026-09 · [HDA-MoE: Hybrid Parallelism and Dynamic, Adaptive Scheduling for Mixture-of-Experts with 3D Near-Memory Processing](2026-2609.08682-hda-moe-3d-near-memory-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  HDA-MoEは3D近傍メモリ上でテンソル並列と専門家並列を混合し、活性統計に基づく専門家分割・局所配置と先読み・混雑対応スケジューリングで通信と負荷偏りを減らす。

- **2026-09 · [BOOST: Concurrent Access to Host Memory and HBM to Accelerate LLM Inference](2026-2609.13592-boost-concurrent-host-hbm.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  HBMとホストメモリを階層的に入れ替えるのでなく同時アクセスし、GPU実行波ごとに帯域比で重み・KVキャッシュを分散して、Grace Hopper上のLLM推論スループットを高める。

- **2026-08 · [The Ingestion Tax: Adopting File-Backed Weights in Tensor Frameworks](2026-2608.12114-the-ingestion-tax-adopting-file-backed-weights-in-tensor-frameworks.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  統合メモリのApple Silicon、CPU–GPU間の一貫性接続を持つGH200、共有主記憶を使うAMD APUなどで問題になる。この三条件が揃うと、Apple M5 Maxの単一トークン用int8行列・ベクトル積では、標準的なテンソル生成経路の53〜82 GB/sに対して、公開APIを用いた直接採用が516 GB/sを記録する。

- **2026-08 · [SAEM: Stage-Aware Expert Management for Memory-Efficient MoE Inference in Chain-of-Thought Reasoning](2026-2608.21614-saem-stage-aware-expert-management-cot.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  SAEMはCoTの遷移語から推論段階を検出し、段階ごとの活性化頻度でGPU専門家キャッシュを更新する。非常駐専門家はCPU計算に回し、トークン再配置で小カーネルの管理費も減らす。

- **2026-08 · [PLoRA: An NDP-Enhanced Pooled-Memory System for Cost-Efficient Multi-LoRA Serving](2026-2608.05483-plora-pooled-memory-multilora-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  PLoRAはLoRAアダプタとKVキャッシュをCXL級共有メモリへ置き、NDPで縮約して小さな結果だけをGPUへ返し、バッチ別戦略選択で1000超アダプタを低遅延に処理する。

- **2026-08 · [MoE Expert Execution in Disaggregated LLM Serving with a High-Bandwidth ReRAM Near-Memory Architecture](2026-2608.13962-reram-near-memory-disaggregated-moe-execution.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  ReXpertは、MoE専門家重みを容量比例帯域のReRAMへ常駐させ、共起する専門家を局所共有して、GPUのHBM重み読出しと小バッチFFNの供給律速を減らす。

- **2026-07 · [NELSSA: A GPU–PNM Heterogeneous System for Mixed-Length LLM Serving via Length–based Request Placement](2026-2607.26633-nelssa-gpu-pnm-mixed-length-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  要求長に応じて短い注意機構をGPU、長い疎注意を実機PNMへ配置し、文脈成長時はキー・バリュー状態を背景移送して一方向に実行先を切り替え、混在長負荷のGPUメモリ圧迫と先頭待ちを抑える異種実行基盤。

- **2026-07 · [Kairox: Adaptive GPU-CPU Hybrid LLM Inference via Online Neuron Balancing](2026-58b45f0ef5d5-kairox-adaptive-gpu-cpu-hybrid-llm-inference-via-online-neuron-balancing.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  巨大な言語モデルでは重みをVRAMにすべて置けない場合、llama.cppの層単位オフロードではCPU側の層計算が直列経路の律速になりやすい。RTX 3080 Ti 12GBとRTX 4090 24GBを用いた実機で、活性化疎性を持つ複数の7B～66B級モデルを評価した。

- **2026-07 · [Communication-Aware Placement and Pruning for Efficient Mixture-of-Experts Inference](2026-2607.05116-communication-aware-placement-pruning-moe.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  CAPはMoEの共活性から専門家を近接配置し、通信量と負荷均衡の配置スペクトルを機械別に選び、通信先を意識した動的枝刈りまで統合して全対全通信を削減する。

- **2026-04 · [NVLLM: A 3D NAND-Centric Architecture Enabling Edge on-Device LLM Inference](2026-2604.25699-nvllm-3d-nand-centric-edge-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  NVLLMは静的なFFN重みを3D NAND側に置いてその場で計算し、注意機構とKVをDRAM/NPU側で処理する。NAND面の並列読出しと誤り訂正を重ね、SSD経由のデータ移動を減らす。

### 直近12か月・未被引用（2026-02〜2027-01）

- **2026-12 · [TwinCore: Native-Exact Heterogeneous CPU-GPU Serving for Memory-Constrained MoE Models](2026-2612.28716-twincore-native-exact-heterogeneous-cpu-gpu-serving-for-memory-constrain.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  TwinCoreは、縦型AVX2カーネルと活性化ルックアップ表によりCPU上のコールドエキスパート計算をGPUのテンソル Core演算および量子化・丸め順序とビット単位で一致させ、ホスト重みの単一レイアウト共有とVRAM上限内でのその場GPU復旧を組み合わせることで…

- **2026-12 · [Reducing KV Cache Restoration Stalls in LLM Serving](2026-2612.29939-reducing-kv-cache-restoration-stalls-in-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  CPU退避KV復元に潜むCPUキュー詰まり・DMA先頭ブロッキング・SMメモリ競合の3要因を解明し、1 SMのUVA直接入力転送（DMA-bypass）と二重バッファ一括DMA＋全SM高速散在（stage-then-scatter）で調和させたPerryを提案し…

- **2026-12 · [O-MoE: Oblivious Mixture-of-Experts in Confidential LLM Inference](2026-2612.25731-o-moe-oblivious-mixture-of-experts-in-confidential-llm-inference.md)**  
  実装：[✓](https://github.com/yuchengxj/Oblivious-Mixture-of-Experts) ・ リポジトリ内被引用：0  
  混合専門家モデルは、層ごとに多数のエキスパートを持ちながら、トークンごとにそのうち数個だけを有効化することで、総容量の大きさとトークンあたり計算量の小ささを両立させる。

- **2026-12 · [MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading](2026-2612.32217-moe-suika-reusing-quantized-draft-weights-for-lossless-moe-expert-offloa.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GPU常駐の量子化ドラフト重みを副情報として再利用し、ホストから差分残差のみを転送して16ビットMoEエキスパートをビット完全復元するとともに、PCIe帯域とキャッシュ容量に応じてコンパクト配置と並列配置を起動時選択するMoE-Suikaを提案し、3モデル×3GPUで最速ベースライン比1.07〜1.51倍を達成した。

- **2026-12 · [Many Sites, Rich Gates: Scaling LLMs with Per-Layer N-gram Embeddings](2026-2612.13575-many-sites-rich-gates-scaling-llms-with-per-layer-n-gram-embeddings.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  一方、入力トークンIDのみで索引付けできる埋め込み表はフォワード計算前に読み出し位置が確定し、1トークン当たりの転送量も数KB程度と極めて小さいため、ホストRAMやSSDへオフロードして事前フェッチできる第2の疎性軸として実運用モデルにも取り入れられつつある。

- **2026-12 · [Latency Tolerant Integration of High-Bandwidth Flash for Capacity-Intensive LLM Inference on a Single GPU](2026-2612.17137-latency-tolerant-integration-of-high-bandwidth-flash-for-capacity-intens.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GPU上でHBFに置いたMoEエキスパートをコピーリストと干渉認識スケジューラにより事前HBM移行させ、1枚のGPUで5.8倍規模のモデルを毎秒15〜52トークンでデコードするHBFetchアーキテクチャを提案した。

- **2026-12 · [Hiding the MoE All-Reduce Behind the CPU Experts: Early Reduction for Multi-GPU Tensor-Parallel Hybrid Inference](2026-2612.28329-hiding-the-moe-all-reduce-behind-the-cpu-experts-early-reduction-for-mul.md)**  
  実装：[✓](https://github.com/siju-samuel/sglang/tree/siju/xpu-kt-early-reduction) ・ リポジトリ内被引用：0  
  テンソル並列ハイブリッドMoE推論で、CPUエキスパートの完了を待ってから始まっていたオールリデュースをGPU部分和だけで先行実行し、遅着するCPU出力をホストが全GPUのメモリへ直接書き込んで後から加算することで、層の関数と単一デバイスグラフを保ったまま小バッチデコードのクリティカルパスから集合通信を外した方式とその実測。

- **2026-12 · [Forgetting Is Affordable When Information Is Recoverable: Unbounded-Context Hybrid LLMs with O(1) GPU Memory](2026-2612.24831-forgetting-is-affordable-when-information-is-recoverable-unbounded-conte.md)**  
  実装：[✓](https://github.com/Yingming-Mao/SpillKV) ・ リポジトリ内被引用：0  
  通常の注意機構は、過去の全トークンのキーと値をKVキャッシュとしてGPUメモリに保持するため、必要メモリが文脈長に対して線形に増える。位置埋め込み側も限界があり、周波数を伸ばすYaRNを16倍に適用しても4Mトークンでは想起が崩れる。

- **2026-11 · [StrataFlux: Memory-Hierarchy-Native Low-Bit LLM Inference](2026-2611.08363-strataflux-memory-hierarchy-native-low-bit-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  低ビット量子化した重みとKVキャッシュをGPUに常駐させ、効くチャネルとトークンだけ追加の精度ビットをホストメモリやSSDから取り寄せ、取得と適用をずらして計算と重ねることで、2ビット重みで困惑度を9.46から8.40へ下げ、2ビット重みとKVのQwen3-8BでAIME正解率を11.0パーセントから47.1パーセントへ戻したと報告した。

- **2026-11 · [Scaling Engram Inference with Tiered CXL Memory and Cross-Block Execution](2026-2611.37738-scaling-engram-inference-with-tiered-cxl-memory-and-cross-block-executio.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Engramの埋め込みをブロック別にCXL-DRAMとCXL-PCMへ階層配置し、ゲートと畳み込みを先行実行で重ねることで、デコードスループットをVanillaEngram比3.15%改善し、Engramを8個まで増やしても追加あたりの低下を0.24%に抑えた研究。

- **2026-11 · [Fewer Expert Transfers Without Changing Routing: Expert Eviction for MoE Offloading](2026-2611.15842-fewer-expert-transfers-without-changing-routing-expert-eviction-for-moe-.md)**  
  実装：[✓](https://github.com/carbonforgeAI/moe-expert-eviction) ・ リポジトリ内被引用：0  
  OLMoE-1B-7Bの実CPU-GPU転送ハーネスでMoEオフロードの品質・速度・転送量を直接計測し、集合固定型ルーティングが必ずNLLを悪化させる一方、ルーティング無変更の最遠将来エビクションが無損失で転送を2.1分の1（42.5 tok/s）へ減らせることを実証した。

- **2026-11 · [Accelerating Offloading-Based MoE Inference by Interleaving Concurrent Requests](2026-2611.04794-accelerating-offloading-based-moe-inference-by-interleaving-concurrent-r.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  予測で先読みせず、揃ったリクエストだけを先の層へ進めて本当の不足エキスパートを早く明かし読み込みと計算を重ねるBevyで、llama.cppの最大3.46倍、最速の先読み方式の最大1.55倍のデコードスループットを得る。

- **2026-10 · [Capacity over TFLOPS: Memory-Centric Deployment of Large Clinical Language Models on Consumer CPUs](2026-2610.17551-capacity-over-tflops-memory-centric-deployment-of-large-clinical-languag.md)**  
  実装：[✓](https://github.com/balkeumlabs/LLM-on-CPU) ・ リポジトリ内被引用：0  
  消費者向け機械の画像処理装置では容量不足で載らない270億パラメータ級の臨床向けモデルを、システムメモリへ4ビット量子化で常駐させることで中央処理装置だけで動かせることを、機械2台の実測で示し、その速度と電力と連合通信量の代償を正直に測った研究。

- **2026-09 · [PATTON: Enabling Commodity PIM for Production LLM Serving](2026-2609.11392-patton-commodity-pim-production-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  vLLMの論理KVブロックを汎用PIMの物理配置・命令へ変換し、階層グラニュール割当とCommit Zoneで動的キャッシュ管理・GEMV効率・毎トークン書き込み効率を両立するPIMランタイム。

- **2026-09 · [MILO: Efficient Many-shot In-Context Learning with Block-wise Low-rank Compression](2026-2609.29913-milo-efficient-many-shot-in-context-learning-with-block-wise-low-rank-co.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MILO（Efficient Many-shot In-Context Learning with Block-wise Low-rank Compression）は、数百〜数千のデモンストレーションを入力するmany-shot in-context learning（ICL）のKVキャッシュを、例示のブロック単位で低ランク圧縮する手法である。

- **2026-09 · [LLM Inference on IMC-NoC Architecture with Balanced Dataflow and Fine-Grained Parallelism](2026-2609.00857-imc-noc-balanced-dataflow-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  静的重み用のメモリ内計算、動的データ用のメモリ近傍計算、部分結果集約用のネットワーク内計算を統合し、細粒度データ配置とプリフィル・デコード分離で通信とメモリ帯域の偏りを抑えるLLM推論アクセラレータ。

- **2026-09 · [LeanStream: A Speculate-and-Refine Streaming Framework for Efficient on-Device LLM Inference](2026-2609.03079-leanstream-speculate-refine-on-device.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LeanStreamは、層内の部分残差から次層の重み優先度を更新し、重み読出し・GPU計算・キャッシュを非同期に重ねて、端末LLMのSSD待ちと予測ミスを減らす。

- **2026-09 · [EMA: Elastic and Performance Transparent Memory Across GPUs](2026-2609.27040-ema.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  複数GPUサーバでは、合計の高帯域メモリ（HBM）に余裕があっても、GPUごとの固定割当が原因で、一部の利用者だけがメモリ不足に陥る。EMAはこの余地を利用するGPU間メモリ共有システムである。著者らはvLLMを基盤に、4台のA100 40GBと8台のA100 80GBでLLM推論を評価した。

- **2026-09 · [AutoUVM: Automated Prefetching Framework for LLMs under UVM Oversubscription](2026-2609.06172-autouvm-automated-prefetching-uvm-oversubscription.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  PyTorch内部のテンソル意味情報をUVM先読みに持ち込み、必要テンソルだけを選択的にCPU→GPU移送して標準UVM比平均3.1倍高速化する。

- **2026-08 · [TopoCompress: Topology Aware Token Compression Algorithm for Distributed Edge MoE Inference](2026-2609.26061-topocompress-topology-aware-token-compression-algorithm-for-distributed-edge-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  意味的重要度と現在の専門家配置による通信費用を同時に見てトークンを圧縮し、圧縮後トラフィックに合わせてMoE専門家配置とGPU/CPU常駐を再最適化する分散エッジ推論方式。

- **2026-08 · [NeuroPrefetcher: Storage-Aware Sparse LLM Inference via Delta Prefetching](2026-2608.22643-neuroprefetcher-storage-aware-delta-prefetching.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  隣接トークンで82〜85%再利用できるMLP活性行をGPUに残し、新規行だけNVMeから先読みすることで、モデルが常駐不能なJetson上でllama.cpp比7.9〜12.0倍を実現する行単位ストレージ推論。

- **2026-08 · [Memory-Sovereign Inference: Output-Exact Execution Beyond Full Residency](2026-2608.23805-memory-sovereign-inference.md)**  
  実装：[✓](https://github.com/gustavgauge/memory-sovereign-inference-artifact) ・ リポジトリ内被引用：0  
  ストレージ支援推論の「全重みを常駐させない実行」を、表現量・意味的要求量・資源上限・出力完全一致・再利用遷移に分解して証明する枠組み。Qwen3-Nextで43.59 GiBの意味的要求を34 GiB枠内で64出力完全一致させる。

- **2026-08 · [Every Expert Counts: ExactMoE for Memory-Efficient W4A16 Inference](2026-2608.15383-exactmoe-memory-efficient-w4a16-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ExactMoEは全専門家とルータ選択を維持したまま、専門家の射影をW4A16量子化してGPUスロットへ必要分だけ転送し、VRAM容量と量子化復号の負担を抑える。

- **2026-08 · [DynaNDE: Dynamic Near-Data Expert Scheduling for Batched MoE Inference](2026-2609.00407-dynande-near-data-expert-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  DynaNDEは、専門家ごとのトークン数・演算性能・重み転送・キャッシュ再利用を遅延モデルで比較し、各層をNPU実行とNDP実行へ動的分割して転送待ちを減らす。

- **2026-08 · [APEX: Adaptive Expert Prefetching for Memory-Efficient Edge MoE Inference](2026-2608.11688-apex-adaptive-expert-prefetching.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  APEXは、補助ルータの不確実性から各トークンの最小先読み候補数を決め、正確な実ルータで不足専門家を補完して、エッジMoEの外部メモリ転送待ちを削減する。

- **2026-07 · [HCRMap: Pressure-Aware Hot-Expert Residency Mapping for 3.5D MoE Chiplet Inference](2026-2607.11586-hcrmap.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  HCRMapは、専門家複製の常駐位置をゆっくり変える制御と、すでに常駐している複製へトークンを素早く割り当てる制御を分ける。

- **2026-07 · [Gleam: Adaptive Network-Efficient CUDA API Remoting for Cross-Device GPU Sharing over LANs](2026-2607.23115-gleam-adaptive-network-efficient-cuda-api-remoting-for-cross-device-gpu-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  構内ネットワーク越しのCUDAリモーティングで、重みのハッシュキャッシュ、呼出しの非同期化、競合を予測する割当て、文脈保護を組み合わせ、リモーティング効率1.4から24.2倍とスループット最大1.79倍を達成する。

- **2026-07 · [Elastic Memory Remapping for Multi-tenant LLM Serving](2026-elastic-memory-remapping-oneiros.md)**  
  実装：[✓](https://github.com/UT-SysML/Oneiros/) ・ リポジトリ内被引用：0  
  複数の大規模言語モデルを同じGPUで提供すると、各モデルの重みを常駐させるために大量の高帯域メモリが固定的に消費される。従来のKVキャッシュ退避では、生成のたびに更新されるキャッシュをGPUとCPUの間で移動する。

- **2026-07 · [Backpropagation-Free Trunk Training via the Split Forward Gradients](2026-2607.16612-backpropagation-free-trunk-training-via-the-split-forward-gradients.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  中間表現 h で出力ヘッド閉形式厳密勾配とトランク JVP 前方勾配を分離する Split-FG を提案し、トランク歩幅縮小 ρ による Adam 漂流破綻解消と合わせて 16.1M GPT-2 学習でピーク GPU メモリ 34.5% 削減・純粋 FG 比 7.5 倍 PPL 改善を達成した。

- **2026-06 · [RH+: Row-Hit-Optimized Scheduling for PIM-based LLM Inference](2026-2606.05511-rh-plus-pim-row-hit-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  HBM3-PIM復号の真の律速をDRAM行サイクルと特定し、同一行32連続MACへ並べ替えるRH+で8.25〜11.88倍高速化する。

- **2026-06 · [GNStor: Design of GPU-Native High-Performance Remote All-Flash Array](2026-2606.04908-gnstor-design-of-gpu-native-high-performance-remote-all-flash-array.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GPU からリモート All-Flash Array への NVMe over RDMA パスを完全に CPU バイパス化する GNoR（GPU チャネル＋事前登録階層アロケータ）と SSD ファームウェア統合型分散エンジン deEngine により…

- **2026-06 · [Cache-Resident LLM Inference in GB-Scale Last-Level Caches](2026-2606.25353-cache-resident-llm-inference-gb-scale-last-level-caches.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  この研究は、GPUではなく大容量の最終段キャッシュ（last-level キャッシュ; LLC）を備えたサーバCPUを使い、言語モデルの逐次生成を高速化する実行方式を提案する。著者はAMD EPYC 9684Xを使う複数CPUノードの試作を実装し、同じ計算資源を割り当てたllama.cppと比較する。

- **2026-06 · [ASAP: A Disaggregated and Asynchronous Inference System for MoE Prefill](2026-2606.22541-asap-disaggregated-asynchronous-moe-prefill.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  注意機構のデータ並列群とMoE間の大域同期を非同期共有バッファ通信で外し、ばらつくプリフィル要求を独立進行させてSLO準拠スループットを最大90%改善する。

- **2026-05 · [VisMMOE: Exploiting Visual-Expert Affinity for Efficient Visual-Language MoE Offloading](2026-2605.05899-vismmoe-exploiting-visual-expert-affinity-for-efficient-visual-language-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GPUへ置けない専門家をCPUメモリから要求時に転送する方式は、視覚トークンの数と専門家の起動の散らばりにより、転送が計算より長くなる。単一A100 40GB上のQwen3-VL-30B-A3Bでは、Accelerateを基準とする復号速度が最大2.68倍、KTransformersを基準とする速度が1.61倍になったと報告する。

- **2026-05 · [Sieve: Dynamic Expert-Aware PIM Acceleration for Evolving Mixture-of-Experts Models](2026-2605.11277-sieve-dynamic-expert-aware-pim.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  実行時の専門家人気度から画像処理装置とメモリ内演算の配置を動的決定し、通信と注意機構の負荷まで含めて混合専門家推論を最大1.6倍高速化する。

- **2026-05 · [PipeMax: Enhancing Offline LLM Inference on Commodity GPU Servers](2026-2605.02189-pipemax-offline-llm-inference-commodity-gpu-servers.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  パイプライン並列で今使わないバッチのKVキャッシュをCPUへ退避し、現在の計算時間に収まる量だけ次バッチ用に先読みすることで、GPUメモリとPCIe帯域を有効活用しオフラインLLM推論を高速化する。

- **2026-05 · [OOM-Free Alpamayo via CPU-GPU Memory Swapping for Vision-Language-Action Models](2026-2605.11678-oom-free-alpamayo-via-cpu-gpu-memory-swapping-for-vision-language-action.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Alpamayo-R1-10BのようなVLAモデルは、カメラ入力から説明と運転行動を導く一連の処理を統合するが、モデル重みと作業領域の合計が一般的な12〜16GB GPUのVRAMを超える。

- **2026-05 · [HCInfer: An Efficient Inference System via Error Compensation for Resource-Constrained Devices](2026-2605.05819-hcinfer-an-efficient-inference-system-via-error-compensation-for-resourc.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  数十億〜数百億パラメータのLLMを一般向けGPUで動かすには、重みを低ビット化してGPUメモリに収めるか、収まりきらない重みをCPUメモリへ置いて必要時に転送することが多い。低ビット量子化は速度とメモリ効率を改善するが、極端な3〜4ビットでは正答率が低下し得る。

- **2026-05 · [H2MT: Semantic Hierarchy-Aware Hierarchical Memory Transformer](2026-2605.24930-h2mt-semantic-hierarchy-aware-hierarchical-memory-transformer.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  文書の意味階層の各ノードに固定長の潜在メモリを事前に作って再利用し、質問ごとに階層を粗から細へ辿って関係ノードだけを読者へ渡すことで、長文の再プリフィルを避け、品質を保ちながら最初のトークンまでの時間とピークメモリを下げた研究。ただし階層が弱い文書では原文検索に負ける。

- **2026-05 · [Gaze Attention: Query-Adaptive Visual Routing for Efficient Multimodal LLMs](2026-2605.13080-gaze-attention-query-adaptive-visual-routing-for-efficient-multimodal-ll.md)**  
  実装：[✓](https://github.com/junha1125/Gaze-Attention) ・ リポジトリ内被引用：0  
  通常の密注意（dense 注意機構）は、生成する単語が画像の一部分だけに関係していても、全視覚トークンへ注意計算を行う。原著§4.4では、未融合のPyTorch実装による壁時計時間は密注意の1.5〜1.6倍となり、むしろ遅い。

- **2026-05 · [Fast MoE Inference via Predictive Prefetching and Expert Replication](2026-2605.11537-predictive-prefetching-expert-replication.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  次バッチの人気専門家をSRUで予測し、需要に比例して専門家をGPU上へ複製してトークン待ちを並列化するMoE推論方式。

- **2026-05 · [Approaching I/O-optimality for Approximate Attention](2026-2605.23751-approaching-i-o-optimality-for-approximate-attention.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  正確な注意演算をタイル化するFlashAttentionは、注意行列全体を保存しない優れた方式だが、通常の長文脈領域では系列長 $n$ に関して二次の入出力（I/O）転送量を必要とする。

- **2026-04 · [DAK: Direct-Access-Enabled GPU Memory Offloading with Optimal Efficiency for LLM Inference](2026-2604.26074-dak-direct-access-gpu-memory-offloading.md)**  
  実装：[✓](https://github.com/shouxulin/DirectAccessKernel) ・ リポジトリ内被引用：0  
  DAKはCPUメモリの重み・KVをGPU HBMへ先読みせずTMAで共有メモリへ直接運び、演算別オフロード率・輻輳制御・マルチキャストでHBM中継と帯域競合を減らす。

- **2026-02 · [DynSplit-KV: Dynamic Semantic Splitting for KVCache Compression in Efficient Long-Context LLM Inference](2026-2602.03184-dynsplit-kv-dynamic-semantic-splitting-for-kvcache-compression-in-effici.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長い入力や長い生成では、過去トークンのキーと値を保持するKVキャッシュが大きくなり、GPUメモリ容量とメモリ帯域が律速になる。トークン単位で古い情報を捨てる方式は遠方の重要情報を失いやすい。原著LongBenchのKV保持率10%条件では、9タスク平均42.64点で全KV保持の42.72点に近い。

### 2年前（2025-02〜2026-01）

- **2025-03 · [Fast On-device LLM Inference with NPUs](2024-2407.05858-fast-on-device-llm-inference-with-npus.md)**  
  実装：[✓](https://github.com/UbiquitousLearning/mllm) ・ リポジトリ内被引用：70  
  可変長入力の固定長分割、量子化外れ値のCPU/GPU分離、ブロック単位の異種プロセッサ配置を組み合わせ、スマートフォンNPUでLLMプリフィルを高速化する。

- **2025-02 · [Taming Latency-Memory Trade-Off in MoE-Based LLM Serving via Fine-Grained Expert Offloading](2025-2502.05370-taming-latency-memory-trade-off-in-moe-based-llm-serving-via-fine-grained-expert.md)**  
  実装：[✓](https://github.com/IntelliSys-Lab/FineMoE-EuroSys26) ・ リポジトリ内被引用：44  
  しかし専門家全体の重みは大きく、GPUメモリへすべてを常駐させるのは難しい。CPUメモリへ専門家を退避するとGPU容量の不足は補えるが、必要な専門家をその都度PCIeで転送するため、推論の遅延が増える。EuroSys 2026掲載版の要旨は、六GPU実機で推論遅延を最大47%削減し、専門家ヒット率を39%改善したと報告する。

- **2025-02 · [Klotski: Efficient Mixture-of-Expert Inference via Expert-Aware Multi-Batch Pipeline](2025-2502.06888-klotski-efficient-mixture-of-expert-inference-via-expert-aware-multi-batch-pipel.md)**  
  実装：[✓](https://openi.pcl.ac.cn/fangzhy/Klotski) ・ リポジトリ内被引用：42  
  Klotskiは複数バッチで共通する専門家を先に計算し、その間にCPU RAMやSSDから次の専門家を読み込んで巨大MoEのI/O待ちを隠す。

- **2025-04 · [HybriMoE: Hybrid CPU-GPU Scheduling and Cache Management for Efficient MoE Inference](2025-2504.05897-hybrimoe-hybrid-cpu-gpu-scheduling-cache-management.md)**  
  実装：[✓](https://github.com/PKU-SEC-Lab/HybriMoE) ・ リポジトリ内被引用：38  
  MoEの実負荷に応じCPU・GPU・PCIeを動的配分し、影響度駆動プリフェッチとスコア認識キャッシュを統合してkTransformers比プリフィル1.33倍、デコード1.70倍を達成する。

- **2025-02 · [PIM Is All You Need: A CXL-Enabled GPU-Free System for Large Language Model Inference](2025-2502.07578-cent-cxl-pim-gpu-free-llm.md)**  
  実装：[✓](https://github.com/Yufeng98/CENT) ・ リポジトリ内被引用：31  
  CXL接続のメモリ内・メモリ近傍演算装置だけで大規模言語モデル推論を実行し、A100基準で処理量2.3倍、エネルギー効率2.3倍、費用当たり生成量5.2倍を報告。

- **2025-05 · [FloE: On-the-Fly MoE Inference on Memory-constrained GPU](2025-2505.05950-floe-on-the-fly-moe-inference.md)**  
  実装：[✓](https://github.com/zju-stu-lizheng/FloE) ・ リポジトリ内被引用：22  
  専門家内部の不要チャネルを予測して転送対象を削り、次層の専門家を先読みすることで、小容量GPU上のMoE推論を高速化する。

- **2025-11 · [Beluga: A CXL-Based Memory Architecture for Scalable and Efficient LLM KVCache Management](2025-2511.20172-beluga-cxl-memory-kvcache.md)**  
  実装：✓ ・ リポジトリ内被引用：17  
  CXL 2.0スイッチでGPU/CPUから共有KVメモリを直接ロード／ストア可能にし、細粒度KV転送・共有メモリRPC・局所性不要の配置をvLLMへ統合してRDMA型プールのコピーと同期を削減する。

- **2025-09 · [DuoServe-MoE: Dual-Phase Expert Prefetch and Caching for LLM Inference QoS Assurance](2025-2509.07379-duoserve-moe-dual-phase-prefetch-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：12  
  DuoServe-MoEは、密なプリフィルでは二重ストリーム転送、疎なデコードでは次層専門家をMLP予測して先読みするようフェーズ別に切替え、CPU→GPU転送待ちを隠す。

- **2025-08 · [SMoE: An Algorithm-System Co-Design for Pushing MoE to the Edge via Expert Substitution](2025-2508.18983-smoe-expert-substitution-edge.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  低得点の活性専門家をGPU常駐の類似得点専門家へ置換し、重要専門家だけを先読みしてPCIe転送を減らす端末向けMoE推論方式。

- **2025-05 · [Not All Models Suit Expert Offloading: On Local Routing Consistency of Mixture-of-Expert Models](2025-2505.16056-local-routing-consistency-expert-offloading.md)**  
  実装：[✓](https://github.com/ljcleo/moe-lrc) ・ リポジトリ内被引用：11  
  20種MoEをSRP/SCHで比較し、エキスパートオフロード適性を左右する局所ルーティング一貫性とキャッシュ比率約2の設計指針を示す。

- **2025-08 · [Accelerating Mixture-of-Experts Inference by Hiding Offloading Latency with Speculative Decoding](2025-2508.21706-specmoeoff-speculative-decoding-offload.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  専門家重み転送でGPUが遊ぶMoEオフロードに投機的デコードを組み合わせ、1回の重み転送で複数トークンを検証する。CPU向け注意検証と自動設定選択も加え、MoE-Lightning比でスループットを平均2.1倍、最大2.9倍へ改善する。

- **2025-06 · [HarMoEny: Efficient Multi-GPU Inference of MoE Models](2025-2506.12417-harmoeny-efficient-multi-gpu-moe-inference.md)**  
  実装：[✓](https://github.com/sacs-epfl/HarMoEny) ・ リポジトリ内被引用：9  
  MoEの動的な専門家人気偏りに対し、トークンを空きGPUへ再配置し必要な専門家重みを非同期先読みして同期待ちを削減する。

- **2025-06 · [eLLM: Elastic Memory Management Framework for Efficient LLM Serving](2025-2506.15155-ellm-elastic-memory-management.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  eLLMは活性値とKVキャッシュを同じ物理メモリプールで動的に融通し、SLO違反に応じてCPU退避量も調整して長文脈サービングの待ち行列とバッチ容量を両立する。

- **2025-03 · [MoE-Gen: High-Throughput MoE Inference on a Single GPU with Module-Based Batching](2025-2503.09716-moe-gen-module-based-batching.md)**  
  実装：[✓](https://github.com/EfficientMoE/MoE-Gen) ・ リポジトリ内被引用：8  
  MoEの注意機構とエキスパートを別々にバッチ化し、ホストメモリでトークンを蓄積して大バッチ化することで、単一GPUオフロード推論のGPU利用率とスループットを改善する。

- **2025-03 · [FlexInfer: Breaking Memory Constraint via Flexible and Efficient Offloading for On-Device LLM Inference](2025-2503.03777-flexinfer-flexible-efficient-on-device-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  重み読出しを計算と非同期化し、各層へ固定メモリを均等配分し、容量に応じて保持テンソルを切り替えることで、端末向けCPU推論をmmap比最大12.5倍高速化する。

- **2025-03 · [eMoE: Task-aware Memory Efficient Mixture-of-Experts-Based (MoE) Model Inference](2025-2503.06823-emoe.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  過去のエキスパート選択から必要エキスパートを予測・周期再利用し、タスク感度とSLOを考慮した読み込み・スケジューリングでGPUメモリを削減する。

- **2025-05 · [SpecOffload: Unlocking Latent GPU Capacity for LLM Inference on Resource-Constrained Devices](2025-2505.10259-specoffload-unlocking-latent-gpu-capacity-for-llm-inference.md)**  
  実装：[✓](https://github.com/MobiSense/SpecOffload-public) ・ リポジトリ内被引用：7  
  オフロード中に遊休するGPU計算時間と低効率なGPUメモリへ投機的デコードのドラフトモデルを配置し、CPU計算・重み転送・ドラフト生成を重ねてFlexGen比最大2.54倍のスループットを実現する。

- **2025-04 · [MoE-Lens: Towards the Hardware Limit of High-Throughput MoE LLM Serving Under Resource Constraints](2025-2504.09345-moe-lens-hardware-limit-resource-constrained-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  CPUメモリ容量と要求長まで含む性能上限モデルから、プリフィル・デコード重畳と重み転送を設計し、資源制約下MoE推論をハードウェア限界へ近づける。

- **2025-03 · [Accelerating MoE Model Inference with Expert Sharding](2025-2503.08467-moe-expert-sharding.md)**  
  実装：[✓](https://github.com/sacs-epfl/moe-inference) ・ リポジトリ内被引用：7  
  全エキスパートを全GPUへテンソル分割してルーティング偏りを計算負荷偏りから切り離し、カーネル融合でMoEエンコーダ推論を高速化する。

- **2026-01 · [FlashMoE: Reducing SSD I/O Bottlenecks via ML-Based Cache Replacement for Mixture-of-Experts Inference on Edge Devices](2026-2601.17063-flashmoe-ssd-io-cache-replacement.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  FlashMoEはMoEの専門家重みをNVMe SSDへ置き、VRAMには必要なものだけを読み込む。最近度と利用頻度から次回利用の遠さを予測してキャッシュを置換し、SSD読み出し待ちを減らす。

- **2025-12 · [SliceMoE: Bit-Sliced Expert Caching under Miss-Rate Constraints for Efficient MoE Inference](2025-2512.12990-slicemoe-bit-sliced-expert-caching.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  MoEエキスパートを上位・下位ビットのスライス単位でキャッシュし、重要度に応じて精度を動的再構成することで、フラッシュ転送を抑えながら高精度を保つ端末向け推論方式。

- **2025-11 · [Diff-MoE: Efficient Batched MoE Inference with Priority-Driven Differential Expert Caching](2025-12706ecb1e88-diff-moe-efficient-batched-moe-inference-with-priority-driven-differenti.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  単純なオンデマンドオフロードでは、ゲートが専門家を選んでからCPUからGPUへ重みを転送するため、転送完了まで計算が待つ。Switch-BaseのXSum評価ではDeepSpeed-Offload比1.99〜3.46倍、平均2.74倍、Pre-gated MoE比平均2.22倍、MoE-Infinity比平均1.55倍のトークン処理量を報告する。

- **2025-08 · [SSD Offloading for LLM Mixture-of-Experts Weights Considered Harmful in Energy Efficiency](2025-2508.06978-ssd-moe-offloading-energy-efficiency.md)**  
  実装：[✓](https://github.com/scale-snu/SSD-offloading) ・ リポジトリ内被引用：5  
  MoE専門家重みをHBM・CPUメモリ・SSDに置いたときのデコードエネルギーを比較し、SSD退避では1トークン当たりMixtralが3.8〜12.5倍、DeepSeek-R1が4.7〜9.8倍増えると示す。

- **2025-02 · [Memory Offloading for Large Language Model Inference with Latency SLO Guarantees](2025-2502.08182-select-n-slo-aware-memory-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  Select-NはSLO・系列長・バッチサイズに応じてGPUに残す層とCPUへ退避する層の間隔を動的に調整し、オフロード量とスループットを両立する。

- **2026-01 · [Harvest: Opportunistic Peer-to-Peer GPU Caching for LLM Inference](2026-2602.00328-harvest-opportunistic-peer-to-peer-gpu-caching-for-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  Harvestは、NVLinkでつながる別GPUの空きHBMをいつ回収されてもよい一時キャッシュとして借り、混合専門家のエキスパート重みとKVキャッシュの再取得をホスト側経由より速くする。正式な複製や再計算手段は別に残すため、借りた領域を失っても正しさは壊れず、従来の退避経路へ戻るだけである。

- **2025-12 · [Context-Aware Mixture-of-Experts Inference on CXL-Enabled GPU-NDP Systems](2025-2512.04476-context-aware-moe-cxl-ndp.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  Context-Aware MoEは低頻度専門家をCXL接続NDP側で計算し、重要度に応じたGPU配置と1〜4ビット量子化で重み転送を減らす。

- **2025-12 · [Bandwidth-Efficient Adaptive Mixture-of-Experts via Low-Rank Compensation](2025-2512.17073-bandwidth-efficient-adaptive-mixture-of-experts-via-low-rank-compensatio.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  本研究は、専門家混合（MoE）モデルの重みをGPU外のメモリから必要に応じて読み込むオフロード推論で、低ビット化による帯域節約と推論品質を両立する手法を扱う。

- **2025-11 · [In-depth Analysis on Caching and Pre-fetching in Mixture of Experts Offloading](2025-2511.05814-in-depth-analysis-on-caching-and-pre-fetching-in-mixture-of-experts-offl.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  本論文は、GPUメモリに全専門家重みを置けない混合専門家モデル（MoE）の推論について、CPUメモリからの重み転送を削減するキャッシュと、次層で必要になる専門家を早めに予測する先読みを分析する。実測では、A6000上の固定プロンプトにおける生成速度がLRUの2.34トークン毎秒からLFUの4.32トークン毎秒へ改善し、約84.6%の速度向上を報告する。

- **2025-09 · [Accelerating Mixture-of-Expert Inference with Adaptive Expert Split Mechanism](2025-2509.08342-moepic-adaptive-expert-split.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  専門家を上部・下部へ分割し、頻出専門家の上部だけをGPUへ広く常駐させ、下部を次層予測で先読みするMoEオフロード方式。層別VRAM・分割比も適応設定し、TPOTを37.51〜65.73%削減する。

- **2025-08 · [Profiling Large Language Model Inference on Apple Silicon: A Quantization Perspective](2025-2508.08531-profiling-large-language-model-inference-on-apple-silicon-a-quantization.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  ローカルLLMの実行環境を選ぶ際、モデルが何GBに収まるか、何bitで量子化できるか、GPUの理論FLOPSがいくつかという指標だけでは実際の生成速度を予測できない。DeepSeek 236BのM2 Ultra上ではIQ2Mが57.33ms/トークンで最も遅く、サイズが約1.73倍のIQ4NLは1.21倍速い。

- **2025-05 · [Speeding up Model Loading with fastsafetensors](2025-2505.23072-speeding-up-model-loading-with-fastsafetensors.md)**  
  実装：[✓](https://github.com/foundation-model-stack/fastsafetensors) ・ リポジトリ内被引用：3  
  fastsafetensorsは、safetensors形式の大規模モデルをストレージからGPUへロードする際、各テンソルをいったんホストメモリ上のPython/PyTorchオブジェクトとして逐次生成してからGPUへコピーする従来経路を改め、ファイル上の複数テンソルをまとめてGPUへ搬送し、GPU上でテンソル実体化・分割などの前処理を行うローダである。

- **2025-04 · [Shared Disk KV Cache Management for Efficient Multi-Instance Inference in RAG-Powered LLMs](2025-2504.11765-shared-disk-kv-cache-rag.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  RAG文書のKVキャッシュをNVMe SSDへ永続化して複数LLMインスタンスで共有し、待ち行列時間にCPU等で先行生成することで重複プリフィルを削減する。

- **2025-08 · [Architecting Long-Context LLM Acceleration with Packing-Prefetch Scheduler and Ultra-Large Capacity On-Chip Memories](2025-2508.08457-packing-prefetch-onchip-memory-long-context.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  プリフィル計算中の余剰HBM帯域で次層KVを先読みし、512MB〜1GB級M3Dオンチップメモリへ保持して、長文デコードのKV転送待ちを隠すハードウェア・スケジューラ協調方式。

- **2025-07 · [A Satellite-Ground Synergistic Large Vision-Language Model System for Earth Observation](2025-2507.05731-a-satellite-ground-synergistic-large-vision-language-model-system-for-ea.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  衛星の小型モデルと地上の大型モデルを、信頼度による振り分けと注意に基づく送信前圧縮で協調させるSpaceVerseを提案し、精度を平均31.2%上げながら遅延を51.2%削減した。

- **2025-04 · [RAGDoll: Efficient Offloading-based Online RAG System on a Single GPU](2025-2504.15302-ragdoll-efficient-offloading-based-online-rag-system-on-a-single-gpu.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  RAGDollは、検索拡張生成（retrieval-augmented generation; RAG）を単一GPUと限られたメモリで運用するとき、検索側とLLM生成側を個別に最適化するだけでは全体の待ち時間が短くならない問題を扱う。さらに、先読み転送を計算と重ね、事前の性能測定と実行時の待ち行列長からバッチサイズを切り替える。

- **2026-01 · [Making MoE-based LLM Inference Resilient with TARRAGON](2026-2601.01310-tarragon-resilient-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  注意側とエキスパート側を別故障領域に分け、動的エキスパート経路、増分KVチェックポイント、影エキスパートで故障ワーカーだけを自己修復し、MoE推論の全体再起動を避ける。

- **2025-11 · [VLM in a flash: I/O-Efficient Sparsification of Vision-Language Model via Neuron Chunking](2025-2511.18692-vlm-in-a-flash-i-o-efficient-sparsification-of-vision-language-model-via.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  連続したニューロンの塊を単位に、重要度を推定遅延で割った効用で塊を選ぶ疎化と、連続分布に基づく遅延の見積もりにより、同等の精度でフラッシュ読み込みの遅延を二つの組み込み機器で平均二・一九倍と二・八九倍、最大四・六五倍と五・七六倍改善したと報告した。

- **2025-08 · [FlexLink: Boosting your NVLink Bandwidth by 27% without accuracy concern](2025-2510.15882-flexlink-boosting-your-nvlink-bandwidth-by-27-without-accuracy-concern.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  NVLink・PCIe・RDMA NICを束ねてノード内集合通信の帯域を上げるFlexLinkを提案し、2段の適応型負荷分散でH800実機のAllGather帯域をNCCL比最大27%改善した研究。

- **2025-07 · [SLIM: A Heterogeneous Accelerator for Edge Inference of Sparse Large Language Model via Adaptive Thresholding](2025-2507.09201-slim-near-storage-pim-sparse-edge-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  適応しきい値で活性FFNニューロンだけを読み、3D NAND近傍処理とDRAM内処理を統合してエッジLLMのPCIe重量転送を回避する。

- **2025-04 · [MOM: Memory-Efficient Offloaded Mini-Sequence Inference for Long Context Language Models](2025-2504.12526-mom-memory-efficient-offloaded-mini-sequence-inference-for-long-context-.md)**  
  実装：[✓](https://github.com/TianyiZhu877/MOM) ・ リポジトリ内被引用：1  
  MOM（メモリ-efficient オフロード Mini-sequence Inference）は、長文脈LLMの推論でGPUメモリを圧迫する二種類のデータ、すなわちMLP中間活性と注意機構のKVキャッシュを別々の方法で削減する方式である。

- **2025-04 · [Hardware-based Heterogeneous Memory Management for Large Language Model Inference](2025-2504.14893-h2m2-hardware-heterogeneous-memory-management.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  HBM3とLPDDR5Xを両側計算器付きで並列利用し、動的なヘッド単位割当とハードウェアメモリ抽象化によりLPDDRのみ比で最大2.94倍高速化する。

- **2025-04 · [Cost-Efficient LLM Serving in the Cloud: VM Selection with KV Cache Offloading](2025-2504.11816-infersave-vm-selection-kv-offloading.md)**  
  実装：[✓](https://github.com/lass-lab/InferSave) ・ リポジトリ内被引用：1  
  SLO・モデル/入出力長・GPU価格/VRAM/帯域からKVオフロード率と実効TPSを予測し、AWS上で最も安価に要件を満たすVMを自動選択する。

- **2026-01 · [HyperOffload: Graph-Driven Hierarchical Memory Management for Large Language Models on SuperNode Architectures](2026-2602.00748-hyperoffload-graph-driven-hierarchical-memory-management-for-large-langu.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模言語モデルの長文脈推論では、モデル重みと鍵・値キャッシュ（KVキャッシュ）がアクセラレータ上の高帯域メモリ（HBM）を圧迫する。ホストや遠隔の共有メモリへテンソルを退避すれば容量不足は緩和できるが、実行時に「メモリが足りなくなったら移す」という方式では、必要なデータを戻す転送が計算の直前に発生し、待機時間を隠せない。

- **2025-12 · [ODMA: On-Demand Memory Allocation Framework for LLM Serving on LPDDR-Class Accelerators](2025-2512.09427-odma-on-demand-memory-allocation-lpddr.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LPDDR系アクセラレータで長さ予測と動的連続バケットによりKVキャッシュをオンデマンド確保し、メモリ利用率とRPS/TPSを改善する方式。

- **2025-09 · [Tiny but Mighty: A Software-Hardware Co-Design Approach for Efficient Multimodal Inference on Battery-Powered Small Devices](2025-2510.05109-tiny-but-mighty-a-software-hardware-co-design-approach-for-efficient-mul.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  マルチモーダルモデルをモジュールへ分けNPUとGPUへ動的に割り振るNanomindを専用ハードウェアとゼロコピー受け渡しと混合量子化で実装し、エネルギー42.3パーセント削減と電池で最大20.8時間の動作を得る協調設計。

- **2025-04 · [WindVE: Collaborative CPU-NPU Vector Embedding](2025-2504.14941-windve-collaborative-cpu-npu-vector-embedding.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  RAGのベクトル埋め込みで、NPUのキューが満杯のときだけピーククエリを遊休CPUへオフロードし、線形回帰で見積もったキュー深さで運用することで、SLOを守ったまま同時実行数を最大22.3パーセント高めたCPU-NPU協調システムの研究。

- **2025-03 · [PIPO: Pipelined Offloading for Efficient Inference on Consumer Devices](2025-2504.03664-pipo-pipelined-offloading-for-efficient-inference-on-consumer-devices.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  CPU/NVMeオフロードを計算・重み読込・KV読込/保存の細粒度タスクへ分解し、転送パイプラインとINT4 CUDAカーネルで6GB RTX 3060上のGPU利用率を90%超へ高める。

### 3年前（2024-02〜2025-01）

- **2024-02 · [Fiddler: CPU-GPU Orchestration for Fast Inference of Mixture-of-Experts Models](2024-2402.07033-fiddler-cpu-gpu-orchestration-for-fast-inference-of-mixture-of-experts-models.md)**  
  実装：[✓](https://github.com/efeslab/fiddler) ・ リポジトリ内被引用：119  
  混合専門家モデル（Mixture-of-Experts; MoE）は、各トークンで選ばれる専門家が少ないため計算量は疎だが、モデル全体の専門家重みをGPUメモリに収めるのは難しい。Fiddlerは、この二つの実行経路の長所を入力トークン数に応じて使い分ける推論システムである。

- **2024-09 · [HybridFlow: A Flexible and Efficient RLHF Framework](2024-2409.19256-hybridflow-a-flexible-and-efficient-rlhf-framework.md)**  
  実装：[✓](https://github.com/volcengine/verl) ・ リポジトリ内被引用：74  
  HybridFlowは、人間フィードバックによる強化学習（Reinforcement Learning from Human Feedback: RLHF）を複数の大規模言語モデルからなる分散データフローとして扱い、その制御の柔軟性と学習処理率を両立するシステムである。

- **2024-11 · [HOBBIT: A Mixed Precision Expert Offloading System for Fast MoE Inference](2024-2411.01433-hobbit.md)**  
  実装：✓ ・ リポジトリ内被引用：68  
  重要度の低いキャッシュミス専門家だけを低精度化し、適応プリフェッチと多次元キャッシュを組み合わせてMoEオフロードの読込み遅延を削減する基盤。

- **2024-08 · [AdapMoE: Adaptive Sensitivity-based Expert Gating and Management for Efficient MoE Inference](2024-2408.10284-adapmoe.md)**  
  実装：[✓](https://github.com/PKU-SEC-Lab/AdapMoE) ・ リポジトリ内被引用：59  
  層感度に応じたエキスパート数削減、後続層ゲートによる先読み、動的キャッシュ配分を統合し、端末上のMoEオフロード待ちを削減する。

- **2024-11 · [MoE-Lightning: High-Throughput MoE Inference on Memory-constrained GPUs](2024-2411.11217-moe-lightning-high-throughput-moe-inference-with-cpu-gpu-i-o-pipelining.md)**  
  実装：[✓](https://github.com/caoshiyi/artifacts/tree/asplos25) ・ リポジトリ内被引用：52  
  MoE-Lightningは、GPUメモリに全重みを収容できない混合専門家モデル（Mixture of エキスパート、MoE）を、少数の比較的安価なGPUと大容量のCPUメモリで高スループット実行するシステムである。Mixtral 8x7Bを単一のT4 16GBで実行する条件では、既存のオフロード方式に対する生成スループット改善が最大10.3倍に達した。

- **2024-05 · [Efficient Heterogeneous Large Language Model Decoding with Model-Attention Disaggregation](2024-2405.01814-attention-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：24  
  注意演算とその他をH20/H100へ分離し、CPU非介在通信と自動分割・パイプラインで層間通信を隠して、同費用vLLM比16.1〜90.1%高いデコードスループットを得る。

- **2024-03 · [HeteGen: Heterogeneous Parallel Inference for Large Language Models on Resource-Constrained Devices](2024-2403.01164-hetegen-efficient-heterogeneous-parallel-inference-for-large-language-models-on-resource-constrained-devices.md)**  
  実装：✓ ・ リポジトリ内被引用：24  
  一覧用要約：HeteGenはGPUへ載せ切れない大規模言語モデルの線形層をCPU計算部分とGPU計算部分へ分割し、CPU演算・ホストメモリ固定・重み転送・GPU演算を非同期に重ねる。実測に基づく分割比率とGPU常駐重みの優先順位を決め、バッチ1のオフロード推論遅延を削減する。

- **2024-09 · [Cambricon-LLM: A Chiplet-Based Hybrid Architecture for On-Device Inference of 70B LLM](2024-2409.15654-cambricon-llm-chiplet-flash-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：19  
  NPUと演算機能付きNANDフラッシュをチップレット接続し、重み近傍計算とハードウェア認識タイル化で70B級の端末内推論を実現する。

- **2024-09 · [TwinPilots: A New Computing Paradigm for GPU-CPU Parallel LLM Inference](2024-3688351.3689164-twinpilots-a-new-computing-paradigm-for-gpu-cpu-parallel-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：17  
  TwinPilotsは、モデルの重みと鍵・値キャッシュ（KVキャッシュ）が画像処理装置（GPU）の高帯域幅メモリに収まらない状況で、中央処理装置（CPU）を単なる重みの保管先ではなく、GPUと並行する計算装置として扱う推論方式である。

- **2024-03 · [OSSCAR: One-Shot Structured Pruning in Vision and Language Models with Combinatorial Optimization](2024-2403.12983-osscar-one-shot-structured-pruning-in-vision-and-language-models-with-co.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  大規模言語モデル（LLM）の推論負荷を下げるために重みの一部をゼロにしても、非構造化疎行列を通常のGPU行列積で実行すると必ずしも高速にならない。事前学習済みの重みから一度だけ枝刈りし、元の学習目的で追加の勾配学習を行わない「一回限りの事後構造化枝刈り」である。

- **2024-05 · [IceFormer: Accelerated Inference with Long-Sequence Transformers on CPUs](2024-2405.02842-iceformer.md)**  
  実装：[✓](https://yuzhenmao.github.io/IceFormer/) ・ リポジトリ内被引用：8  
  一般keyを最近傍探索可能な空間へ写像し、重要な注意先だけをPrioritized DCIで選んで、再学習なしにCPU長文注意を高速化する方式。

- **2024-05 · [MoNDE: Mixture of Near-Data Experts for Large-Scale Sparse Models](2024-2405.18832-monde-mixture-of-experts-neural-network-inference-with-near-data-processing.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  GPUメモリに収まらない場合、ホストメモリから選択された専門家の重みを転送して計算する。本論文の重要な前提は、演算機能付き拡張メモリを新たに設計する研究であり、既存の通常DRAMやSSDにそのまま適用できるCPUオフロード手法ではないことである。

- **2024-10 · [Optimizing Mixture-of-Experts Inference Time Combining Model Deployment and Communication Scheduling](2024-2410.17043-aurora-moe-deployment-communication-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  MoEのエキスパート配置・異種GPU割当・全対全通信順序を共同最適化し、4クラスタ条件を理論化して異種同居では二部マッチング近似を用い、最大3.54倍高速化する。

- **2024-10 · [Superpipeline: A Universal Approach for Reducing GPU Memory Usage in Large Models](2024-2410.08791-superpipeline-a-universal-approach-for-reducing-gpu-memory-usage-in-larg.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模言語モデルを単一GPUに全層常駐させると、モデル重みだけでメモリ容量を使い切ることがある。パラメータを量子化・枝刈りせず、モデルの演算そのものも変更しないという設計である。

- **2024-06 · [Endor: Hardware-Friendly Sparse Format for Offloaded LLM Inference](2024-2406.11674-endor-hardware-friendly-sparse-offloaded-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  非構造枝刈り重みを非ゼロ値と位置ビットマップへ分離し、CPU/SSDからGPUへの転送量を減らして、退避LLM推論を最大約2.37倍高速化する。

### 4年前（2023-02〜2024-01）

- **2023-03 · [FlexGen: High-Throughput Generative Inference of Large Language Models with a Single GPU](2023-2303.06865-flexgen-high-throughput-generative-inference-of-large-language-models-with-a-single-gpu.md)**  
  実装：[✓](https://github.com/FMInference/FlexGen) ・ リポジトリ内被引用：615  
  FlexGenは巨大LLMの重み・中間活性・KVキャッシュをGPU・CPU・SSDへ分け、計算順序とバッチでI/Oを使い回して単一GPUの生成スループットを高める。

- **2023-12 · [PowerInfer: Fast Large Language Model Serving with a Consumer-grade GPU](2023-2312.12456-powerinfer.md)**  
  実装：[✓](https://github.com/SJTU-IPADS/PowerInfer) ・ リポジトリ内被引用：216  
  活性化頻度の高いニューロンをGPUへ常駐させ、低頻度ニューロンをCPUで疎計算するニューロン粒度のCPU-GPU協調推論基盤。

- **2023-12 · [LLM in a flash: Efficient Large Language Model Inference with Limited Memory](2023-2312.11514-llm-in-a-flash-efficient-large-language-model-inference-with-limited-memory.md)**  
  実装：✓ ・ リポジトリ内被引用：159  
  LLM in a flashは、モデル重み全体を端末の主記憶（DRAM）へ保持できない場合に、フラッシュストレージを重みの大容量置き場として利用し、トークン生成ごとに必要な重みだけを読み込む推論方式である。

- **2024-01 · [MoE-Infinity: Efficient MoE Inference on Personal Machines with Sparsity-Aware Expert Cache](2024-2401.14361-moe-infinity-efficient-moe-inference-on-personal-machines-with-sparsity-aware-ex.md)**  
  実装：[✓](https://github.com/EfficientMoE/MoE-Infinity) ・ リポジトリ内被引用：128  
  MoE-Infinityは、混合専門家モデル（Mixture of エキスパート、MoE）の重みが単一GPUのメモリに収まらない場合に、ホスト主記憶から専門家重みを転送する時間を削減する推論システムである。

- **2023-12 · [Fast Inference of Mixture-of-Experts Language Models with Offloading](2023-2312.17238-fast-inference-of-mixture-of-experts-language-models-with-offloading.md)**  
  実装：[✓](https://github.com/dvmazur/mixtral-offloading) ・ リポジトリ内被引用：109  
  Mixtralの専門家重みをCPUに置き、LRUキャッシュと投機的先読みで必要な専門家だけGPUへ移して、12〜16GB級VRAMでの転送待ちを減らす。

- **2024-01 · [FlightLLM: Efficient Large Language Model Inference with a Complete Mapping Flow on FPGAs](2024-2401.03868-flightllm-efficient-large-language-model-inference-with-a-complete-mappi.md)**  
  実装：[✓](https://zenodo.org/doi/10.5281/zenodo.10422477) ・ リポジトリ内被引用：38  
  復号時は演算量に比べて大量の重みを毎回読み出すため、メモリ帯域と小粒度I/Oが律速しやすい。圧縮により理論上の演算量・容量を減らしても、実ハードウェアが不規則な疎パターンや異なるビット幅を効率的に扱えなければ処理時間は縮まらない。

- **2023-08 · [Improving Throughput-oriented Generative Inference with CPUs](2023-91c3a657429f-improving-throughput-oriented-generative-inference-with-cpus.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  FlexGen型の重みオフロード推論で支配的な重み転送の裏に、デコーダ層前半の多ヘッド注意と一部の全結合計算をCPUへ逃がして計算と転送を重ね、OPT-30B・バッチ1で生成遅延を約40%下げる一方、大バッチでは利得が消える境界まで実測した研究。

### 5年前（2022-02〜2023-01）

- **2022-09 · [Petals: Collaborative Inference and Fine-tuning of Large Models](2022-2209.01188-petals-collaborative-inference-and-fine-tuning-of-large-models.md)**  
  実装：[✓](https://petals.ml) ・ リポジトリ内被引用：30  
  Petalsは、単一の利用者が巨大言語モデル全体を保持できなくても、複数の参加者がそれぞれ一部のTransformer層をGPUに置くことで、モデル全体を分散実行できるようにするシステムである。

- **2022-05 · [MoESys: A Distributed and Efficient Mixture-of-Experts Training and Inference System for Internet Services](2022-2205.10034-moesys-a-distributed-and-efficient-mixture-of-experts-training-and-inference-system-for-internet-services.md)**  
  実装：✓ ・ リポジトリ内被引用：29  
  MoEの不均衡とGPU容量不足を、訓練時のElastic MoE＋2D先読みと、推論時のCPU/GPU ring型section実行で処理し、DeepSpeed比で訓練33%・推論13%のスループット向上を報告する。

### 6年前（2021-02〜2022-01）

- **2021-10 · [M6-10T: A Sharing-Delinking Paradigm for Efficient Multi-Trillion Parameter Pretraining](2021-2110.03888-m6-10t-a-sharing-delinking-paradigm-for-efficient-multi-trillion-paramet.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  CPUやNVMeへ重みを退避すればGPUメモリの制約を緩められる一方、CPUとGPU間の転送が学習の律速となる。

### 7年前（2020-02〜2021-01）

- **2021-01 · [ZeRO-Offload: Democratizing Billion-Scale Model Training](2021-2101.06840-zero-offload-democratizing-billion-scale-model-training.md)**  
  実装：[✓](https://github.com/deepspeedai/DeepSpeed) ・ リポジトリ内被引用：33  
  ZeRO-Offloadは、巨大モデルの学習時に必要な状態をCPUとGPUへ分担させ、GPUメモリの制約を緩和しながら、低速なホスト–デバイス転送を抑える方式である。著者らはNVIDIA V100 32GB単体で130億パラメータのGPT型モデルを学習可能にし、標準PyTorchの14億に比べ9倍超の規模へ拡大した。
<!-- survey:auto:end -->
