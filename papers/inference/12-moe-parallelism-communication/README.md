# MoE Parallelism / Communication

MoEの専門家並列、テンソル並列との混成、all-to-all通信、専門家配置、負荷分散、ネットワークトポロジーを共同最適化し、複数GPU・複数ノード間の通信待ちと偏りを減らす研究をまとめる。

## 分類境界

主要貢献がMoEのexpert parallelism、all-to-all通信、分散expert配置、通信と計算の重畳、ネットワークトポロジーまたは分散負荷分散である論文を含め、単一GPU内のexpert offloadやexpert数削減だけの研究は含めない。

### 含める研究

- expert parallelismとall-to-all通信最適化
- 複数GPU／複数ノードのexpert配置と負荷分散
- MoE通信と計算の重畳・ネットワーク最適化

### 含めない研究

- 単一GPU向けexpert offload
- expert pruning・mergingだけを主題とする研究

## 近傍系統

- [11-llm-serving-scheduling-disaggregation](../11-llm-serving-scheduling-disaggregation/)
- [01-offload-hierarchical-memory](../01-offload-hierarchical-memory/)
- [02-adaptive-expert-computation-compression](../02-adaptive-expert-computation-compression/)

<!-- survey:auto:start -->
## 自動生成の論文一覧（106本）

[この系統だけ検索](https://uni042.github.io/llm-paper-summary/inference/12-moe-parallelism-communication/)

分類は相互排他的。直近12か月は公開年月ベース（現在は **2026-01〜2026-12**）。直近12か月でリポジトリ内被引用が1件以上ある論文は注目枠へ分離し、それ以前は現在月から12か月単位の「2年前」「3年前」…に分け、各区分内を引用数順に並べる。「リポジトリ内被引用」は収録済み別論文の一次資料の参考文献欄を構造化した `references` から、同一リポジトリ内論文への参照を数える。
「実装」は論文メタデータで明示されたコード／実装情報のみを表示し、未確認は `—` とする。

### 注目：直近12か月・リポジトリ内で被引用（2026-01〜2026-12）

- **2026-03 · [NCCL EP: Towards a Unified Expert Parallel Communication API for NCCL](2026-2603.13606-nccl-ep-towards-a-unified-expert-parallel-communication-api-for-nccl.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  大規模言語モデルの混合専門家（MoE）層では、ルータが各トークンを担当する専門家へ割り当て、専門家計算の後に結果を元の順序へ集約する。一方、実際にvLLMへ組み込んでQwen3-30B-A3Bを実行した場合は、DeepEPより出力トークン処理量が7〜10%低く、トークン間遅延も7〜9%長かった。

- **2026-02 · [Step 3.5 Flash: Open Frontier-Level Intelligence with 11B Active Parameters](2026-2602.10604-step-3-5-flash-open-frontier-level-intelligence-with-11b-active-paramete.md)**  
  実装：[✓](https://github.com/stepfun-ai/Step-3.5-Flash) ・ リポジトリ内被引用：8  
  長文脈への対応では、512トークンの滑動窓注意（Sliding Window 注意機構、SWA）を3層、全注意を1層とする交互配置を使う。

- **2026-01 · [Least-Loaded Expert Parallelism: Load Balancing An Imbalanced Mixture-of-Experts](2026-2601.17111-least-loaded-expert-parallelism-load-balancing-an-imbalanced-mixture-of-.md)**  
  実装：[✓](https://github.com/SalesforceAIResearch/LeastLoadedEP) ・ リポジトリ内被引用：8  
  標準的な専門家並列（専門家 Parallelism、EP）では専門家の重みを複数GPUへ固定配置し、選択された専門家を所有するGPUへトークンを送る。論文の層単体評価では、8台のH200上で極端な専門家偏りに対し最大6.11倍の速度改善とピークメモリの大幅削減を報告する。

- **2026-07 · [Fine-grained Computation-Communication Overlap via Tile-level Signaling and Scheduling for Mixture-of-Experts](2026-2607.19539-tile-level-compute-communication-overlap-moe.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  遠隔GPUへ返すMoE出力を先にタイル計算し、完成した行帯を専用通信カーネルが即時転送することで、第2の全対全通信の大半を専門家計算中へ隠し、4基A100でMoE層を最大2.74倍高速化する。

- **2026-05 · [Surviving Partial Rank Failures in Wide Expert-Parallel MoE Inference](2026-2605.10670-surviving-partial-rank-failures-wide-ep-moe.md)**  
  実装：[✓](https://github.com/kvcache-ai/Mooncake) ・ リポジトリ内被引用：4  
  専門家並列の部分ランク障害を、通信相手・専門家被覆・CUDAグラフ可視経路の個別修復で全体再起動なしに復旧するEEPを提案する。

- **2026-05 · [How Far Can Disaggregation Go? A Design-Space Exploration of Attention-FFN Disaggregation for Efficient MoE LLM Serving](2026-2605.28302-how-far-can-disaggregation-go-a-design-space-exploration-of-attention-ffn-disaggregation-for-efficient-moe-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  注意とMoE-FFNの演算・通信を別GPU群へ分離する価値を、負荷・モデル・SLO・ネットワークを横断して設計空間探索する。

- **2026-11 · [One-Sided Expert-Parallel All-to-All for Mixture-of-Experts Inference over NVLink](2026-2611.13188-one-sided-expert-parallel-all-to-all-for-mixture-of-experts-inference-ov.md)**  
  実装：[✓](https://docs.flashinfer.ai/generated/flashinfer.moe_ep.NVLinkOneSidedAlltoAll.html) ・ リポジトリ内被引用：3  
  メタデータ交換なしにトークンを送信先のランク-majorバッファへ直接書き込む一方向EP 全対全。DeepEP比で通信1.2〜3.0倍、MoE層で最大2.4倍速く、融合型MegaMoEにもデコード規模のバッチでは勝つ。同期は小バッチ向けSentinelと大バッチ向けFenceの2方式。

- **2026-09 · [Efficient Expert-Parallel Communication on PCIe-Connected Consumer GPUs](2026-2609.40093-efficient-expert-parallel-communication-on-pcie-connected-consumer-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  PCIe接続のコンシューマGPU向けに、中継を消す一段階の集合通信とDMA転送と軽い同期で専門家並列通信を再設計し、送出でNCCL比平均2.00倍、エンドツーエンドで最大1.66倍を達成する手法。

- **2026-08 · [TEMPO: Makespan-Aware Expert-Parallel Load Balancing Across Memory- and Compute-Bound Regimes](2026-2608.13057-tempo-makespan-aware-expert-parallel-load-balancing-across-memory-and-co.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  エキスパートの時間が平坦領域と線形領域の最大値で決まることを実測し、トークン数でも起動数でもなく最遅装置の時間そのものを最小化する配送で、混合領域の無駄な分割と偏りを同時に避けた負荷分散方式。

- **2026-07 · [Mixture-of-Experts Serving](2026-2607.17880-mixture-of-experts-serving-online-algorithms.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  本研究は時間変動する専門家需要へのGPU割当をサービス遅延と再構成費のオンライン最適化として定式化し、分数解の丸め・貪欲更新で再配置コストを抑える理論保証を示す。

- **2026-06 · [Director: Accelerating Distributed MoE Serving via Online Proactive Expert Placement](2026-2607.08782-director-online-proactive-expert-placement.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  待ち行列の入力からMoE専門家ルーティングを先読みし、通信が空く計算区間へ専門家移動を重ね、予測負荷と実測トポロジを使う配置最適化で静的・反応型配置の遅れを減らす方式。

- **2026-04 · [DWDP: Distributed Weight Data Parallelism for High-Performance LLM Inference on NVL72](2026-2604.01621-dwdp-distributed-weight-data-parallelism.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  DWDPは注意重みを各GPUへ複製し、MoE専門家重みだけをNVLinkドメイン内で分散する。必要重みを非同期先読みして全対全通信とGPU間同期を減らす。

- **2026-12 · [Alcor: CPU-Assisted Hot-Expert Load Balancing for Distributed MoE Inference](2026-2612.16088-alcor-cpu-assisted-hot-expert-load-balancing-for-distributed-moe-inferen.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  分散MoEデコードにおいてEPディスパッチ前に過負荷なホットエキスパート分岐をノード内CPUへ迂回させ、グラフ再実行を維持した並列実行で32 GPU時の最混雑ランク負荷を最大20.3%減らしスループットを最大13.7%向上させたAlcorを提案した。

- **2026-11 · [A Per-Step Load-Balancing Engine for Expert-Parallel MoE Serving](2026-2611.11402-a-per-step-load-balancing-engine-for-expert-parallel-moe-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  MoEのエキスパート並列提供でステップごとに変わる負荷偏りを、線形計画ではなく負荷差の半分を整数で移す双方向緩和を数パス回して毎ステップ追い直すことで、厳密解法が起動できない64GPU規模でも最適分割の99.5%前後の実効利用率を保ち、静的配置から最大37.3ポイント回復した。

- **2026-10 · [GPU-Initiated Communication: Dissecting Down to the Bone](2026-2610.01380-gpu-initiated-communication-dissecting-down-to-the-bone.md)**  
  実装：[✓](https://github.com/ParCoreLab/Dissecting-GPU-Communication-Experiments) ・ リポジトリ内被引用：2  
  GPU起動RDMAとCPUプロキシの最小実装 mini-gda / mini-proxy を導入してNVSHMEMやNCCL GIN、DeepEP等をH100/H200/B200/GB200上で機構分解し、発行遅延（最小0.70µs vs ライブラリ最大5.31µs）、キュー共有による桁違いの遅延悪化、ブロック常駐率低下…

- **2026-09 · [MegaFlux: Skew-Resilient MoE Megakernels via Pipelined Expert Replication](2026-2610.00671-megaflux-skew-resilient-moe-megakernels-via-pipelined-expert-replication.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  ルーティングの偏りで生じるGPUの足引っ張りを、専門家の複製配置とトークンブロック割当てを実行時に計画し、複製の重み転送と勾配集約をメガカーネル内部で計算と重ねることで解消し、固定配置比で順方向1.45倍、逆方向1.28倍の幾何平均高速化を得た。

- **2026-08 · [EasyBalance: Cross-Layer Load Balancing in Distributed MoE Inference](2026-2608.07964-easybalance-cross-layer-load-balancing-in-distributed-moe-inference.md)**  
  実装：[✓](https://github.com/yize-wu/EasyInfra) ・ リポジトリ内被引用：2  
  EasyBalanceが対象とするのは、混合専門家モデル（Mixture-of-Experts; MoE）の専門家並列（専門家 parallelism; EP）推論で、GPU間に配った専門家の処理量が入力ごとに偏る問題である。各バッチ内の層順序は保持するため、専門家選択やモデルの数値演算を近似する方式ではない。

- **2026-07 · [OrderMoE: An expert similarity driven distributed edge MoE inference](2026-2607.17154-ordermoe-expert-similarity-distributed-edge.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  ルータ応答から専門家の機能類似性を推定し、類似専門家をエッジ間へ分散配置して、品質予算内なら遠隔の正確な専門家を局所類似専門家で代替し通信と遅延を削減する。

- **2026-05 · [EnergyLens: Predictive Energy-Aware Exploration for Multi-GPU LLM Inference Optimization](2026-2605.14249-energylens-predictive-energy-aware-exploration-for-multi-gpu-llm-inferen.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  EnergyLensは、演算を記号的に指定するだけで推論時のエネルギーと遅延を予測し、構成間のトレードオフを探索する枠組みである。

- **2026-04 · [Scaling Multi-Node Mixture-of-Experts Inference Using Expert Activation Patterns](2026-2604.23150-scaling-multinode-moe-expert-activation-patterns.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  プリフィル時の専門家活性から似た要求を小バッチ化し、要求群で共発火する専門家を同じノードへ置くことで、マルチノードMoEの全対全通信を削減する。

- **2026-04 · [ReaLB: Real-Time Load Balancing for Multimodal MoE Inference](2026-2604.19503-realb-real-time-load-balancing-for-multimodal-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  予測で専門家を動かす代わりに、現在の経路で過負荷かつ視覚偏重なランクの計算だけをその場で低精度化し、変換費用を通信へ隠すことで、多モダルMoEの遅延を1.10倍から1.32倍速くした実時間負荷調整方式。

- **2026-12 · [Dual-Column Tensor Parallelism for MoE Inference](2026-2612.16928-dual-column-tensor-parallelism-for-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  MoE層の2つの射影（FC1とFC2）の双方を出力（列）次元に沿って分割し、ダウン射影の縮約次元 $I$ を削らず高効率GEMMを保ちつつ主要な全集約通信をFC1・FC2計算の狭間へ逃がして完全重複させる「二重列テンソル並列（DualCol TP）」を提案し、8基のNVIDIA Blackwell上でMoE層をEP比1.4倍・従来TP比2.0倍…

- **2026-11 · [vExpert: Virtualizing Expert Storage for Adaptive Load Balancing in Distributed MoE Inference](2026-2611.06057-vexpert-virtualizing-expert-storage-for-adaptive-load-balancing-in-distr.md)**  
  実装：[✓](https://github.com/Flying-Cloud/vExpert) ・ リポジトリ内被引用：1  
  ホストDRAMに全エキスパートを冗長配置し、性能モデルに基づく割当てで仮想エキスパートをGPUへ先読みすることで、DeepSeek-V3.1の負荷バランス比を0.49から0.76へ改善しスループットを最大28.4%高めた分散MoE推論の研究。

- **2026-11 · [RankCast: Phase-Aware Rank Balancing in MoE Serving](2026-2611.33542-rankcast-phase-aware-rank-balancing-in-moe-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  プリフィルではランク価格でトークン割り当てを寄せ、デコードでは忙しいランクのエキスパートを閉じることで、フェーズごとに違うMoEのランク負荷ピークを上位エキスパート保護の統一制約で下げ、プリフィル最大19パーセント高速化とデコード最大10パーセント短縮を品質低下1ポイント未満で実機示したMoEサービング方式。

- **2026-11 · [OverlapAdvisor: Modeling and Adapting Computation-Communication Overlap for Distributed MoE Serving](2026-2611.11857-overlapadvisor-modeling-and-adapting-computation-communication-overlap-f.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  2粒度重畳モデルとべき乗則効率fittingで多様なMoE EP戦略を統一予測するOverlapAdvisorを提案し、SGLang/vLLM上で起動時66 μs・プロファイル不要の最速戦略選択（カーネル最大1.59倍・E2E最大31.72%向上）と既存手法の粒度改良を実現した。

- **2026-10 · [INC-MoE: Overlapping In-Network Collectives and Expert Computation for Expert-Parallel Mixture-of-Experts Inference](2026-2610.36339-inc-moe-overlapping-in-network-collectives-and-expert-computation-for-ex.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  MoEのディスパッチとコンバインをスイッチ内の集合通信へ移し、トークンのバンド単位で二つの集合通信と専門家計算を1カーネル内で重ねることで、ノード間エキスパート並列の通信律速を解く推論方式。

- **2026-09 · [VarioPath: Workload-Aware All-to-All Communication for PCIe GPU Clusters](2026-2609.34340-variopath-workload-aware-all-to-all-communication-for-pcie-gpu-clusters.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  PCIe GPUクラスタ向けに、競合しない同時転送パターンをチャネルとしてオフラインにカタログ化し、オンラインでは偏って変化するAlltoAllv需要をボトルネック優先でチャネルの列へ分解することで、リンク競合と通信の尾を抑えたスケジューリング枠組み。

- **2026-06 · [Coordinated Scheduling for MoE LLM Serving](2026-2606.15177-gimbal-coordinated-moe-serving-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Gimbalは要求の残りプリフィル量・待機量・KV使用量と専門家負荷を同時に見て要求振り分けと専門家配置を協調し、MoEサービングのキュー偏りとホットスポットを減らす。

- **2026-05 · [GEM: GPU-Variability-Aware Expert-to-GPU Mapping For Mixture-of-Experts Models](2026-2605.19945-gem-gpu-variability-aware-expert-to-gpu-mapping-for-mixture-of-experts-m.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  専門家並列（専門家 Parallelism; EP）を使う推論基盤は、専門家の重みを複数GPUに配置し、ルータが選んだ専門家へトークンを送信する。

- **2026-05 · [Federation of Experts: Communication Efficient Distributed Inference for Large Language Models](2026-2605.06206-federation-of-experts-communication-efficient-distributed-inference-for-.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Federation of Experts（FoE）は、配送アルゴリズムだけを改善するのではなく、モデルの注意ヘッドと専門家の構造を一緒に分割する。著者は7B級と1B級のモデルを通常MoEと同条件で最初から学習し、単一ノードH100×8と2ノードH100×16で比較した。

- **2026-04 · [Rethinking Network Topologies for Cost-Effective Mixture-of-Experts LLM Serving](2026-2605.00254-network-topologies-cost-effective-moe-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  MoE推論の通信・計算・重畳・総所有コストを横断モデル化し、高価なスケールアップ網より3Dフルメッシュ等のスイッチレス網と適度な帯域の方が単位費用当たり性能で優れる条件を体系化した研究。

- **2026-03 · [Expert Streaming: Accelerating Low-Batch MoE Inference via Multi-chiplet Architecture and Dynamic Expert Trajectory Scheduling](2026-2603.27624-expert-streaming-multichiplet-dynamic-trajectories.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  エキスパートストリーミングは専門家重みをチップレット間の細粒度マイクロスライスへ分け、高負荷・低負荷専門家を組み合わせてDDR読込、チップレット転送、計算を重ね、オンチップ容量不足を緩和する。

- **2026-01 · [MixServe: An Automatic Distributed Serving System for MoE Models with Hybrid Parallelism Based on Fused Communication Algorithm](2026-2601.08800-mixserve-hybrid-tp-ep-fused-communication.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  モデル形状と階層ネットワーク帯域からTP・DP・EP・PP構成を自動選択し、ノード内の全削減通信とノード間の全対全通信を融合・重畳して、MoE配信のTTFTを最大3.80倍、スループットを最大50.3%改善する。

### 直近12か月・未被引用（2026-01〜2026-12）

- **2026-12 · [RouteSizer: Sizing Wide Expert Parallelism from Routing Statistics in Mixture-of-Experts Inference](2026-2612.28236-routesizer-sizing-wide-expert-parallelism-from-routing-statistics-in-mix.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文の提案は、モデルの記録済みルーティングから、各層が待つことになる最も忙しいランクの負荷と、ランクが触れる相異なるエキスパート数を予測し、均衡に必要な冗長コピーの数を上下から挟み、統計ウィンドウの数え方を示す解析の束である。

- **2026-12 · [From Vibe-Coding to Verified-Coding: A Case Study in Human-Architected, AI-Assisted, Human-Audited Verification of MoE-Inference Support in nano-vLLM](2026-2612.16993-from-vibe-coding-to-verified-coding-a-case-study-in-human-architected-ai.md)**  
  実装：[✓](https://github.com/weidotwisc/moe_inference_verify_microbench) ・ リポジトリ内被引用：0  
  人間設計の9個のマイクロベンチマーク（C1–C9）とVerus契約・構成定理によってAI生成コードの信頼性を担保し、nano-vLLM上のQwen3-30B-A3B推論において完全性・非重複・データ競合／デッドロック不在を機械検証しつつ…

- **2026-12 · [Exploiting Token-Expert Affinity for Efficient Distributed DLM-MoE Inference](2026-2612.34507-exploiting-token-expert-affinity-for-efficient-distributed-dlm-moe-infer.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分散DLM-MoE推論における並列デコード時のエキスパート爆発に対し、論理ルーティングを変えずに共起行列ベースの負荷均等化スペクトル・エキスパート配置、容量制約付きホームGPU割当、ステップ間親和性を用いた非同期更新を統合し、品質劣化なしでMoE層を最大1.36倍高速化・通信量を最大31%削減した。

- **2026-12 · [DIC: Decoupling GPU-Initiated Communication from RNIC Control Interfaces](2026-2612.28874-dic-decoupling-gpu-initiated-communication-from-rnic-control-interfaces.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  混合エキスパート推論の細粒度転送で、GPU側はメモリハンドル・オフセット・長さ・同期動作だけを64バイト記述子へ書いて公開し、RNIC内の実行器が事前設置された文脈から作業キュー要素を生成して既存エンジンへ渡すことで、ホストプロキシのコア占有とベンダー固有形式のGPU側への埋め込みを同時に避ける方式を、FPGA製カードとDeepEP評価で示した論文。

- **2026-12 · [Cov-EPLB: Covariance-Aware Expert Parallel Load Balancing](2026-2612.28972-cov-eplb-covariance-aware-expert-parallel-load-balancing.md)**  
  実装：[✓](https://github.com/vllm-project/vllm/pull/71797) ・ リポジトリ内被引用：0  
  Cov-EPLBは、MoEのエキスパート並列で同期遅延を生む2次的なステップ間共活性化分散を抑えるため、ロード時に全層ルーター重みの共通部分空間から共活性化相関を予測してエキスパートを別GPUへ分散配置し、実行時にはタイルコストに基づくO(E^2)グラム行列と雑音閾値付きペア交換で動的再均衡することで…

- **2026-12 · [A Roofline Analysis of Communication in Distributed LLM Inference](2026-2612.26201-a-roofline-analysis-of-communication-in-distributed-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分散LLM推論の通信をルーフライン分析へ組み込み、テンソル分割・トークンの宛先・バッファ所有・ステージ順序から方向別ポート負荷を導出して、局所最適化の上限が集合通信に吸収される条件と、転送共有やバリアでボトルネックが移る条件を、既発表実測値の再解析とルーティングトレース再生で明らかにした分析論文。

- **2026-11 · [Workload-Static Optical Circuit Switching For Scalable LLM Inference Decode](2026-2611.05104-workload-static-optical-circuit-switching-for-scalable-llm-inference-dec.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  デコードの通信構造がデプロイメントごとに固定であることを利用し、回線を設定しっぱなしにするワークロード静的光回線スイッチを、並列化とコレクティブスケジュールの共同設計とともに提案。エミュレーション評価で、EPSファブリック比で対話性を最大65%、エネルギー効率を最大119%改善した。

- **2026-11 · [Inference-Aware Congestion Control for Distributed MoE Inference](2026-2611.32083-inference-aware-congestion-control-for-distributed-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  集合通信の依存関係とGPU側消費者の準備状態をACK/INTの輻輳制御へ取り込み、計算を実際に止めている転送へ帯域を寄せることで、リンク利用率だけを見るHPCCより平均TTFTを最大19.41パーセント、GPU待ちを54.86パーセント下げた分散MoE推論向け輻輳制御。

- **2026-11 · [GC-MoE: Overlapping Expert-Parallel Token Dispatch with FP8/FP4 Grouped GEMM via CUDA Green Contexts](2026-2611.04222-gc-moe-overlapping-expert-parallel-token-dispatch-with-fp8-fp4-grouped-g.md)**  
  実装：[✓](https://github.com/Bruce-Lee-LY/gc-moe) ・ リポジトリ内被引用：0  
  CUDA Green ContextでGPUのSMを通信区画（B300で20 SM）と計算区画（128 SM）へ排他分割し、トークンリング同期と二重バッファ受信カウンタで末尾バリアを廃したFP8×FP4 MoE演算子GC-MoEにより、H20で平均1.188倍・B300で平均1.106〜1.123倍のデコード高速化を達成した。

- **2026-11 · [Communicate the Change: Efficient Expert Parallelism via Activation Compression](2026-2611.22215-communicate-the-change-efficient-expert-parallelism-via-activation-compr.md)**  
  実装：[✓](https://github.com/McGill-NLP/EchoMoE) ・ リポジトリ内被引用：0  
  エキスパート並列の通信が隠れ状態の全次元を毎層送る冗長さに着目し、数層ごとに配る全幅の参照状態との差分だけを圧縮して送るEchoMoEで、ノード間通信を58パーセント減らしスループットを22.6パーセント上げながら平均性能の低下を3.8ポイントに抑える後付け改修法。

- **2026-11 · [Breaking Routing And Inter-device Dependencies in Mixture-of-Experts](2026-2611.32572-breaking-routing-and-inter-device-dependencies-in-mixture-of-experts.md)**  
  実装：[✓](https://github.com/j-zarka/braid-moe/) ・ リポジトリ内被引用：0  
  MoEのはしご型残差接続と早期ルーティングで通信と計算の依存を緩め、結合と送信を連続させてアテンションと重ねることで、Qwen3-30B-A3Bの推論をプリフィル最大1.29倍、デコード最大1.37倍に高速化し、検証損失の増加を約1%以内に抑えたアーキテクチャ変更。

- **2026-10 · [RankLane: Efficient MoE Prefill on Accelerators with Ranked Expert Capacities](2026-2611.00421-ranklane-efficient-moe-prefill-on-accelerators-with-ranked-expert-capaci.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  静的計画型アクセラレータにおいて各専門家の現チャンク負荷ランクに応じて固定容量レーンを動的に割り当て、デバイス・コア局所集約と超過時再実行を組み合わせてMoEプリフィルのパディングと通信を削る。

- **2026-10 · [FastEEP: Fast Intra-Instance Elastic Scaling for Expert-Parallel MoE Serving](2026-2610.18451-fasteep-fast-intra-instance-elastic-scaling-for-expert-parallel-moe-serv.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MoEサービングのエキスパート並列度を、親通信ドメインの保持・仮想アドレスを保つ物理ページ付け替え・休眠ワーカーの文脈保持という部分再利用で、インスタンス再構築なしに数秒で変更する弾性スケーリング方式。

- **2026-10 · [Democratizing MoE inference on commodity GPUs with CoMoE](2026-2610.09424-democratizing-moe-inference-on-commodity-gpus-with-comoe.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  民生GPUのホスト経由トポロジーを逆手に取り、ホスト裏付けトークンマルチキャストとトークン単位のステージング集約でMoE通信の冗長転送と全体同期を消し、安価なGPUでデータセンター級のスループットに迫る通信システム。

- **2026-10 · [A New Lens on Multi-GPU Communication: API-Level Memory Models for Portable Optimization](2026-2610.16190-a-new-lens-on-multi-gpu-communication-api-level-memory-models-for-portab.md)**  
  実装：[✓](https://github.com/ROCm/formal-models) ・ リポジトリ内被引用：0  
  GPU デバイス主導片側通信（SHMEM）向けの厳密な API レベル記憶一貫性モデルを形式化し、comid による対象限定順序付けとネットワークデータのキャッシュバイパスを rocSHMEM（MI300X）へ適用することで、L2 フラッシュ遅延を省き集団通信最大 2.48 倍・GEMM 融合通信 1.77 倍・DeepEP 1.18 倍の高速化を実証した。

- **2026-10 · [3D-MoE: Complementarity-Guided Hardware-Software Co-Design for MoE Decode on 3D-Stacked NMP](2026-2610.26991-3d-moe-complementarity-guided-hardware-software-co-design-for-moe-decode.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エキスパート負荷が打ち消し合う相補性でグループ化と近傍配置を行い、残る集中は重みを一度読んで近傍へ一斉配信する専用経路で受け、ずれは段階的な再配置で直すことで、3次元積層ニアメモリ上のMoEデコードの局所性と均衡を両立させる協調設計。

- **2026-09 · [Scaling Inference Prefill with High-Radix Photonic Interconnects](2026-2609.01821-scaling-inference-prefill-high-radix-photonic-interconnects.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GPU間通信が律速になるMoEプリフィルで、4倍帯域・最大1,152 GPUの光スケールアップ網をモデル化し、長文・高バッチ時のプリフィルを2〜5倍級に短縮する一方、デコード飽和へのボトルネック移動も示す。

- **2026-09 · [Joint Effects of GPU Server Topology, Parallelism, and Congestion Control on MoE Inference: A Controlled Simulation Study](2026-2609.37828-joint-effects-of-gpu-server-topology-parallelism-and-congestion-control-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  混合専門家モデル（Mixture of エキスパート; MoE）は、トークンごとに一部の専門家を選んで実行することで、大きな総パラメータ数と限定的な活性計算量を両立する。

- **2026-09 · [Epoch: Compiling Diffusion Blocks for Sparse MoE Serving](2026-2609.09748-epoch-diffusion-blocks-sparse-moe-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  拡散MoEの生成ブロックを再利用単位にし、候補エキスパート集合、確定トークンの期限付き出力、エキスパート並列の通信データをブロック内で疎化して、8基H100上で最良比較対象より最大2.7倍高速化するサービング方式。

- **2026-09 · [CascadeEP: Asynchronous Expert Execution for MoE Prefill under Attention Imbalance](2026-2609.33252-cascadeep-asynchronous-expert-execution-for-moe-prefill-under-attention-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  混合専門家モデル（Mixture of エキスパート、MoE）の大規模提供では、注意計算を複数のデータ並列複製（data-parallel 注意機構 replicas）へ分散し、選択された専門家（エキスパート）の重みを複数GPUに分割配置する構成が用いられる。

- **2026-08 · [HetRoute: Heterogeneous and Cost-aware Collaborative Routing Framework for Distributed Edge MoE Inference](2026-2608.00577-hetroute-collaborative-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  HetRouteは異種エッジ群で専門家配置・GPU常駐・複製精度を費用モデルで決め、Top-k専門家を集合としてサーバへ割り当てて、ネットワーク転送・計算待ち・量子化品質損失を抑える。

- **2026-08 · [FreeBalance: Pre-Routing Online Moe Load Balancing via Residual Workload Prediction](2026-2608.14205-freebalance-prerouting-online-load-balancing.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  FreeBalanceは前層出力を現層ルータへ先行入力して専門家負荷を予測し、注意計算中に予算内で専門家を交換する。正式ルーティングを維持し、負荷偏りと移動待ちを減らす。

- **2026-08 · [AirMoE: Realizing Over-the-Air Distributed Mixture-of-Experts Inference at the Wireless Edge](2026-2608.22932-airmoe.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MoE専門家の無線分散実行で、複数端末の専門家出力を空中計算で同時集約し、層感度を考慮した電力制御と専門家配置によって無線歪みによる推論精度低下を抑える。

- **2026-08 · [A Deterministic Constant-Competitive Algorithm for Dynamic Mixture-of-Experts Serving](2026-2608.16947-a-deterministic-constant-competitive-algorithm-for-dynamic-mixture-of-ex.md)**  
  実装：[✓](https://doi.org/10.5281/zenodo.22119372) ・ リポジトリ内被引用：0  
  将来負荷未知の動的MoEレプリカGPU配置に対し、正値多面体追跡への帰着とヒステリシス付き決定論的経路丸めを導入し、乱択不要で専門家数・予算に依存しない定数競合比O(1)をLean 4で機械証明した。

- **2026-07 · [UBEP: Re-architecting Expert Parallelism Communication Library for Production Superpods](2026-2607.06202-ubep-re-architecting-expert-parallelism-communication-library-for-produc.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  スーパーポッド向けに全対全通信を依存駆動の細粒度タスクへ分解し、データ自体を到着信号にし、ホップ距離まで均す割当てを組み合わせて、全対全遅延を最大52.4パーセント削減した通信ライブラリの研究。

- **2026-05 · [SiDP: Memory-Efficient Data Parallelism for Offline LLM Inference](2026-2605.28095-sidp-memory-efficient-data-parallelism.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  SiDPはデータ並列GPU間でFFN重みを一度だけ保持する共有プールを作り、バッチ規模に応じて重み先読み型と活性値集約型を切り替え、KV容量不足と重複重みを減らす。

- **2026-05 · [Parallelism Strategies and Concurrency Effects for Mixture-of-Experts Inference on GPU Systems](2026-ed9cd1f7c49b-parallelism-strategies-and-concurrency-effects-for-mixture-of-experts-in.md)**  
  実装：[✓](https://github.com/ananya-mh/optimizing-moe-inference) ・ リポジトリ内被引用：0  
  単純なTP+EP併用は全モデルの平均でTPの38～54%の処理量にとどまり、実機構成が2台の80GB GPU対4台の40GB GPUと異なる点が大きな解釈上の制約となる。

- **2026-05 · [Diagnosing Overhead in Dispatch Operations: Cross-architecture Observatory](2026-2605.20982-diagnosing-overhead-in-dispatch-operations-cross-architecture-observator.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  新しい通信アルゴリズムを提案して直接高速化する論文ではない。代わりに、専門家配置や通信網の設計で暗黙に仮定されがちな「EPを増やせば負荷が均される」「乱数で作ったトークン列が実入力の通信を代表する」を、再現可能な測定で検証する。

- **2026-05 · [CCL-Bench 1.0: A Trace-Based Benchmark for LLM Infrastructure](2026-2605.06544-ccl-bench-1-0-a-trace-based-benchmark-for-llm-infrastructure.md)**  
  実装：[✓](https://github.com/cornell-sysphotonics/ccl-bench) ・ リポジトリ内被引用：0  
  トレースの演算・通信・時間情報と、どのハードウェアとソフトウェアで走ったかという構成情報を分離して保存するため、指標を増やすだけなら実験をやり直さずに済む。第三に、Llama-3.1-8Bを16基のA100で学習すると、TorchTitanの最良設定は1.50秒/step、Megatron-LMは0.44秒/stepであり、両者の最適な並列構成は異なる。

- **2026-04 · [RaMP: Runtime-Aware Megakernel Polymorphism for Mixture-of-Experts](2026-2604.26039-ramp-runtime-aware-megakernel-polymorphism-for-mixture-of-experts.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ルーティングの偏りからGPUごとにMoEカーネルのタイル構成を実行時に選び直す方式。費用モデルと多態メガカーネルで、事前調整では届かないGPU別最適化を数マイクロ秒で実現する。

- **2026-04 · [MACS: Modality-Aware Capacity Scaling for Efficient Multimodal MoE Inference](2026-2605.05225-macs-modality-aware-capacity-scaling-for-efficient-multimodal-moe-infere.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  マルチモーダルMoEのエキスパート並列で、トークン数ではなく情報量で負荷を数え、モダリティ比率で容量を動かすことで、容量制約下の精度劣化をほぼ消し単層を最大1.97倍高速化した研究。

- **2026-03 · [SMIDT: High-Performance Inference Framework for MoE Models with Dynamic Top-K Routing](2026-54f7280fdcf0-smidt-high-performance-inference-framework-for-moe-models-with-dynamic-t.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  動的Top-Kルーティングで層ごとに変わるMoEの計算量を、モジュール単位のパイプライン分割、余剰メモリを使うエキスパート複製DPMoE、二分探索と動的計画法による並列構成の自動探索で均し、手作業調整比で最大3.13倍のスループットを得たMoE推論フレームワークSMIDT。

- **2026-03 · [A Switch-Centric In-Network Architecture for Accelerating LLM Inference in Shared-Memory Network](2026-2603.28239-scin-switch-centric-in-network-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  SCINはスイッチ内アクセラレータがGPUメモリを直接読みAll-Reduceを集約・書戻しし、GPU往復を減らす。INT8値と尺度も対応付け、テンソル並列の通信同期を短縮する。

- **2026-02 · [The Rise of Sparse Mixture-of-Experts: A Survey from Algorithmic Foundations to Decentralized Architectures and Vertical Domain Applications](2026-2602.08019-the-rise-of-sparse-mixture-of-experts-a-survey-from-algorithmic-foundati.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  疎な専門家混合（Sparse Mixture-of-Experts、Sparse MoE）は、各トークンについて多数の専門家ネットワークのうち少数だけを実行し、モデルの総パラメータ数と1トークン当たりの演算量を分離する構造である。

- **2026-01 · [A Scheduling Framework for Efficient MoE Inference on Edge GPU-NDP Systems](2026-2601.03992-edge-gpu-ndp-moe-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本研究は専門家行列を複数NDPへ分割し、GPU/NDP実行時間を釣り合わせる動的割当と頻出専門家先読みを組み合わせ、エッジMoEの外部転送と装置間負荷偏りを減らす。

### 2年前（2025-01〜2025-12）

- **2025-02 · [Comet: Fine-grained Computation-communication Overlapping for Mixture-of-Experts](2025-2502.19811-comet-fine-grained-computation-communication-overlapping-for-mixture-of-experts.md)**  
  実装：[✓](https://github.com/bytedance/flux) ・ リポジトリ内被引用：52  
  Cometは、混合専門家モデル（Mixture-of-Experts; MoE）の専門家を複数GPUへ分散配置したときに生じる通信待ちを、専門家の行列計算と重ねて隠すための実行系である。著者らは8基のH800および8基のL20からなるGPU環境で、Mixtral-8×7B、Qwen2-MoE、Phi-3.5-MoEなどを評価した。

- **2025-02 · [MoETuner: Optimized Mixture of Expert Serving with Balanced Expert Placement and Token Routing](2025-2502.06643-moetuner-balanced-expert-placement-token-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：28  
  層間のトークン遷移統計を二段階ILPへ入力し、MoEのエキスパート配置を計算負荷とGPU間通信の両方が均衡するよう最適化する。

- **2025-03 · [Semantic Parallelism: Redefining Efficient MoE Inference via Model-Data Co-Scheduling](2025-2503.04398-semantic-parallelism.md)**  
  実装：✓ ・ リポジトリ内被引用：18  
  トークンと専門家の活性化親和性を事前学習し、専門家配置と要求・トークン配置を協調させてMoEの全対全通信を削減する推論方式。

- **2025-09 · [Expert-as-a-Service: Towards Efficient, Scalable, and Robust Large-scale MoE Serving](2025-2509.17863-expert-as-a-service-moe-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：17  
  MoEの専門家を状態のない独立GPUサービスへ分離し、CPU不要のIBGDA一対一通信、動的バッチ、専門家複製で、GPU単位の伸縮・負荷分散・障害迂回を可能にする大規模MoEサービング方式。

- **2025-11 · [GPU-Initiated Networking for NCCL](2025-2511.15076-gpu-initiated-networking-for-nccl.md)**  
  実装：[✓](https://github.com/NVIDIA/nccl) ・ リポジトリ内被引用：14  
  NCCL 2.28へGPUカーネルからRDMAを直接起動できるGINを追加し、直接GPU→NICとCPU代理を同一APIで切替。DeepEPのMoE通信をNVSHMEM相当の性能でNCCLへ統合する。

- **2025-03 · [Capacity-Aware Inference: Mitigating the Straggler Effect in Mixture of Experts](2025-2503.05066-capacity-aware-inference-mitigating-the-straggler-effect-in-mixture-of-experts.md)**  
  実装：[✓](https://github.com/CASE-Lab-UMD/Capacity-Aware-MoE) ・ リポジトリ内被引用：13  
  専門家並列（専門家 Parallelism; EP）では、平均トークン数が同じでも一部専門家に負荷が集中すると、その専門家を担当するGPUが同期点を支配する。Capacity-Aware Inferenceは各専門家へ容量上限を設け、低ゲートスコアの超過トークンを落とすか、同一GPU上の追加候補専門家へ逃がすことでこのストラグラー効果を抑える。

- **2025-09 · [GRACE-MoE: Grouping and Replication with Locality-Aware Routing for Efficient Distributed MoE Inference](2025-2509.25041-grace-moe-grouping-and-replication-with-locality-aware-routing-for-efficient-distributed-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  共活性の記録から専門家を階層配置し、偏りの原因になる人気専門家だけを複製して近い複製へ送ることで、通信量と負荷の偏りを同時に抑える分散推論方式。

- **2025-12 · [Efficient MoE Serving in the Memory-Bound Regime: Balance Activated Experts, Not Tokens](2025-2512.09277-efficient-moe-serving-in-the-memory-bound-regime-balance-activated-exper.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  混合専門家モデル（Mixture-of-Experts; MoE）を複数GPUへ載せる専門家並列（専門家 Parallelism; EP）では、人気専門家の複製を作り、各GPUへ配置し、同じ専門家を選んだトークンを複製間へ振り分ける。

- **2025-10 · [Collective Communication for 100k+ GPUs](2025-2510.20171-collective-communication-for-100k-gpus.md)**  
  実装：[✓](https://github.com/meta-pytorch/torchcomms/tree/main/comms/ncclx) ・ リポジトリ内被引用：9  
  本論文は、大規模言語モデル（LLM）の学習と推論を支えるGPU間集団通信（collective 通信）の実装上の限界を分析し、NVIDIA Collective Communications Library（NCCL）を補強するNCCLXを提案・評価する。

- **2025-09 · [HD-MoE: Hybrid and Dynamic Parallelism for Mixture-of-Expert LLMs with 3D Near-Memory Processing](2025-2509.09420-hd-moe-hybrid-and-dynamic-parallelism-for-mixture-of-expert-llms-with-3d.md)**  
  実装：[✓](https://github.com/angerybob/HD-MoE) ・ リポジトリ内被引用：7  
  推論時には直近の専門家選択を用いて次層の負荷を予測し、過負荷になりそうな専門家を限られた時間内に事前配信し、追加通信を増やさない範囲でトークンを空いた節点へ振り分ける。

- **2025-08 · [Accelerating Edge Inference for Distributed MoE Models with Latency-Optimized Expert Placement](2025-2508.12851-dancemoe-latency-optimized-edge-expert-placement.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  活性化頻度とエントロピーに基づく専門家配置と費用認識型移行により、異種エッジMoE推論の遠隔通信と遅延を削減する。

- **2025-12 · [JANUS: Disaggregating Attention and Experts for Scalable MoE Inference](2025-2512.13525-janus-disaggregating-attention-and-experts-for-scalable-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  JANUSは、専門家混合（Mixture-of-Experts、MoE）モデルのオンライン推論を、注意機構と専門家層を別々のGPU群へ配置して独立に伸縮するシステムである。

- **2025-10 · [Patterns behind Chaos：大規模MoEのデータ移動予測](2025-2510.05497-patterns-behind-chaos-forecasting-data-movement-for-efficient-large-scale-moe-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  その知見を将来のウェハ級GPU設計へ適用すると四モデル平均6.6倍、既存GPU向けプリフィル認識型専門家配置ではMoE計算を最大1.25倍高速化した。

- **2025-10 · [ElasticMoE: An Efficient Auto Scaling Method for Mixture-of-Experts Models](2025-2510.02613-elasticmoe-an-efficient-auto-scaling-method-for-mixture-of-experts-model.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  数十台の装置にまたがる複製を丸ごと増やす方式は容量を大きな単位でしか増減できず、追加のために全重みを読み直す時間もかかる。拡張操作の所要時間は最速の比較方式の約0.11倍であり、最良条件では約9倍短い。

- **2025-05 · [Occult: Optimizing Collaborative Communication across Experts for Accelerated Parallel MoE Training and Inference](2025-2505.13345-occult-collaborative-expert-communication.md)**  
  実装：[✓](https://github.com/UNITES-Lab/Occult) ・ リポジトリ内被引用：3  
  共活性化する専門家を同一GPUへ集約し、再索引付き疎行列積と協調剪定でトークン複製を減らすことで、MoEの全対全通信を削減し学習・推論を1.5倍超高速化する。

- **2025-05 · [FLAME-MoE: A Transparent End-to-End Research Platform for Mixture-of-Experts Language Models](2025-2505.20225-flame-moe-a-transparent-end-to-end-research-platform-for-mixture-of-expe.md)**  
  実装：[✓](https://github.com/cmu-flame/FLAME-MoE) ・ リポジトリ内被引用：3  
  FLAME-MoEは、Mixture-of-Experts（MoE）言語モデルの学習再現性と専門家ルーティングの分析を目的とする公開研究基盤である。MoEはトークンごとに少数の専門家ネットワークを選ぶため、全パラメータ数を大きくしても活性化するパラメータを限定できる。

- **2025-12 · [Efficient MoE Inference with Fine-Grained Scheduling of Disaggregated Expert Parallelism](2025-2512.21487-findep-fine-grained-disaggregated-expert-parallelism.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  分離専門家並列で注意・共有専門家・専門家計算と双方向通信を細粒度タスクへ分割し、粒度と実行順を性能モデルから同時最適化して、最適化済みPPPipe比でスループットを最大1.61倍へ高める。

- **2025-11 · [FarSkip-Collective: Unhobbling Blocking Communication in Mixture of Experts Models](2025-2511.11505-farskip-collective-unhobbling-blocking-communication-in-mixture-of-exper.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  残差の結線を変えて集合通信の結果を次の層へ後付けにし、古い・部分的な活性値で計算を先行させることで通信と計算を重ねる専門家混合の変換法で、109Bまでの全層変換と自己蒸留による精度回復、推論と学習の両方での重なりを実証する。

- **2025-11 · [DMA-Latte: Expanding the Reach of DMA Offloads to Latency-bound ML Communication](2025-2511.06605-dma-latte-expanding-the-reach-of-dma-offloads-to-latency-bound-ml-commun.md)**  
  実装：[✓](https://github.com/AMDResearch/AMD-DMA-Latte) ・ リポジトリ内被引用：2  
  DMA-Latteは、AMD Instinct MI300Xの既存DMAハードウェアに備わる放送（broadcast）、交換（swap）、同一エンジンでの連続コピー（back-to-back copy）、依存条件付き事前発行（prelaunch）を組み合わせ、小粒度転送の非データ移動費用を削減する方式である。

- **2025-08 · [HAP: Hybrid Adaptive Parallelism for Efficient Mixture-of-Experts Inference](2025-2508.19373-hap-hybrid-adaptive-parallelism-for-efficient-mixture-of-experts-inferen.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  入力処理では多数トークンをまとめて計算するため通信量と演算量が大きいが、復号では1トークンずつ進むため重み読出しと専門家間の負荷不均衡が目立つ。各候補の遅延を演算・通信の実測から予測し、GPUメモリに収まる組合せだけを残す。

- **2025-08 · [FlashCommunication V2: Bit Splitting and Spike Reserving for Any Bit Communication](2025-2508.03760-flashcommunication-v2-bit-splitting-and-spike-reserving-for-any-bit-comm.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  集合通信のデータを任意ビット幅で量子化して送る通信方式。ビット分割で不規則なビット幅を扱い、スパイク保存で外れ値を残して2ビット化の崩壊を防ぐ。PCIeノードでは階層通信のパイプライン化も併用する。

- **2025-12 · [RepetitionCurse: Measuring and Understanding Router Imbalance in Mixture-of-Experts LLMs under DoS Stress](2025-2512.23995-repetitioncurse-measuring-and-understanding-router-imbalance-in-mixture-.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  本研究の貢献は、新しいMoEルータを学習することではなく、既存の推論実装における負荷集中の発生条件、サービス品質への波及、専門家配置の防御効果の限界を測ることである。

- **2025-11 · [PipeDiT: Accelerating Diffusion Transformers in Video Generation with Task Pipelining and Model Decoupling](2025-2511.12056-pipedit-accelerating-diffusion-transformers-in-video-generation-with-tas.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  動画生成DiTの推論を、注意の通信と計算のパイプライン化（PipeSP）、拡散モデルとVAEデコーダのGPUグループ分離（DeDiVAE）、デコード側GPUによる注意の協調処理（Aco）で速くするシステムPipeDiT。オフロード依存のベースラインに対して最大4.02倍の高速化を、生成品質を変えずに達成した。

- **2025-08 · [Leveraging Expert Usage to Speed up LLM Inference with Expert Parallelism](2025-bd3d059f0121-leveraging-expert-usage-to-speed-up-llm-inference-with-expert-parallelis.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エキスパートの共起確率を使って共起の多い組を別GPUへ分ける静的配置を定式化し、NP完全性の証明とマッチングによる動的選択、貪欲配置を提示する。メモリが乏しい条件では期待並列時間がランダム配置より約30パーセント下がる。

- **2025-08 · [Learning to Shard: RL for Co-optimizing the Parallelism Degrees and Per-operator Sharding Dimensions in Distributed LLM Inference](2025-2509.00217-learning-to-shard-rl-for-co-optimizing-the-parallelism-degrees-and-per-o.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  並列の次数と演算子ごとの分割次元を強化学習で同時に探索し、高性能戦略の履歴から学ぶ方策で、Megatron-LMの経験則を上回る分散推論の並列化戦略を短い探索で見つける。

- **2025-07 · [Photonic Fabric Platform for AI Accelerators](2025-2507.14000-photonic-fabric-platform-for-ai-accelerators.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  提案のPhotonic Fabric Appliance（PFA）は、HBM3EとDDR5を含むメモリモジュールを光スイッチで接続し、16モジュール構成で最大32TBの共有メモリと115Tbpsの全対全デジタル交換を想定する。

- **2025-06 · [Towards Building Private LLMs: Exploring Multi-Node Expert Parallelism on Apple Silicon for Mixture-of-Experts Large Language Models](2025-2506.23635-towards-building-private-llms-exploring-multi-node-expert-parallelism-on.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Mac Studioクラスタに132BのMoEモデルDBRXを専門家並列で載せ、ドライバの重み固定処理・負荷分散・通信回数を最適化して生成6.1トークン/秒とH100構成比1.15倍のコスト効率を実測した私設LLM基盤の研究。

### 3年前（2024-01〜2024-12）

- **2024-08 · [LongVILA: Scaling Long-Context Visual Language Models for Long Videos](2024-2408.10188-longvila-scaling-long-context-visual-language-models-for-long-videos.md)**  
  実装：[✓](https://github.com/NVlabs/VILA) ・ リポジトリ内被引用：44  
  LongVILAは、長時間動画を理解する視覚言語モデル（Vision-Language モデル、VLM）の学習手順と分散実行基盤を同時に設計した研究である。256基のGPUを使うと勾配チェックポイントを使わず約200万トークンの学習文脈を扱え、従来のリング型系列並列に対して2.1〜5.7倍の訓練処理量を得る。

- **2024-04 · [Shortcut-connected Expert Parallelism for Accelerating Mixture of Experts](2024-2404.05019-shortcut-connected-expert-parallelism-for-accelerating-mixture-of-expert.md)**  
  実装：✓ ・ リポジトリ内被引用：22  
  混合専門家モデル（Mixture of エキスパート; MoE）を複数GPUで実行する専門家並列では、各トークンを選択された専門家のGPUへ送る全対全通信（全対全）が不可欠となる。従来のtop-2 MoEでは、ルーティング、入力整列、全対全送信、専門家計算、全対全返送、出力整列が依存鎖上で続く。

- **2024-01 · [Exploiting Inter-Layer Expert Affinity for Accelerating Mixture-of-Experts Model Inference](2024-2401.08383-exploiting-inter-layer-expert-affinity-for-accelerating-mixture-of-exper.md)**  
  実装：[✓](https://github.com/YJHMITWEB/ExFlow) ・ リポジトリ内被引用：12  
  混合専門家（Mixture of エキスパート、MoE）型の大規模言語モデルでは、各層のルータがトークンを少数の専門家へ割り当てる。論文のA100クラスタ評価では、8～64専門家を持つGPT型MoEモデルに対し全対全通信時間を最大67%削減し、推論処理量を最大2.2倍に改善した。

- **2024-11 · [Communication Compression for Tensor Parallel LLM Inference](2024-2411.09510-communication-compression-for-tensor-parallel-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  テンソル並列の部分活性値を集合通信直前に細粒度量子化し、低帯域8×L4ではLlama2-70BのTTFTを最大約2.08倍改善する一方、高帯域A100では逆効果になる条件も示す。

- **2024-10 · [EPS-MoE: Expert Pipeline Scheduler for Cost-Efficient MoE Inference](2024-2410.12247-eps-moe-expert-pipeline-scheduler-for-cost-efficient-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  専門家単位にトークンを水平 分割し、負荷別GEMM選択とSM制限で全対全通信通信を計算へ重畳するMoE向け専門家 パイプライン スケジューラ。

- **2024-12 · [IFMoE: An Inference Framework Design for Fine-grained MoE](2026-3190de0b4969-ifmoe-an-inference-framework-design-for-fine-grained-moe.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  共有部分をテンソル並列化して細粒度MoEの重複メモリを減らし、少数専門家で草稿生成した後に完全専門家設定でKVキャッシュを修整して復号を高速化する。

### 4年前（2023-01〜2023-12）

- **2023-03 · [Towards MoE Deployment: Mitigating Inefficiencies in Mixture-of-Expert (MoE) Inference](2023-2303.06182-towards-moe-deployment-mitigating-inefficiencies-in-mixture-of-experts.md)**  
  実装：✓ ・ リポジトリ内被引用：36  
  提案する三機構は動的ゲート（動的 Gating）、専門家バッファ（専門家 Buffering）、専門家負荷分散（専門家 読み込み Balancing）である。動的ゲートによる最大スループットは、静的方式比で言語モデル6.21～11.23倍、機械翻訳エンコーダ5.75～10.98倍、デコーダ2.58～5.71倍へ改善した。

- **2023-06 · [ZeRO++: Extremely Efficient Collective Communication for Giant Model Training](2023-2306.10209-zero-extremely-efficient-collective-communication-for-giant-model-traini.md)**  
  実装：[✓](https://github.com/microsoft/DeepSpeed) ・ リポジトリ内被引用：8  
  大規模言語モデル（LLM）を多数のGPUで学習する場合、重みや勾配、最適化器状態を分割してメモリ使用量を下げるZeRO-3は、各層の計算時に必要な重みを集め直す。ZeRO++は前向き重みをINT8に圧縮して0.5M、逆向き重みをノード内で再構成してノード間0、勾配をINT4で通信して0.25Mにする。

### 5年前（2022-01〜2022-12）

- **2022-06 · [Tutel: Adaptive Mixture-of-Experts at Scale](2022-2206.03382-tutel-adaptive-mixture-of-experts-at-scale.md)**  
  実装：[✓](https://github.com/microsoft/tutel) ・ リポジトリ内被引用：79  
  混合専門家モデル（Mixture-of-Experts; MoE）は、ゲートが各トークンを少数の専門家へ送ることで、総パラメータ数を増やしても1トークン当たりの計算量を抑える。論文のSwinV2-MoE学習では、この容量が最大で4.38倍変化した。並列化方式や通信と計算の重ね方を固定した実行系は、この変動のどこかで必ず無駄を出す。

- **2022-10 · [Accelerating Distributed MoE Training and Inference with Lina](2022-2210.17223-accelerating-distributed-moe-training-and-inference-with-lina.md)**  
  実装：✓ ・ リポジトリ内被引用：61  
  Linaは、分散した混合専門家モデル（Mixture of エキスパート、MoE）の通信を、学習と推論で異なる原因に分解して高速化するシステムである。論文の事前計測では、全対全通信が処理段階時間の平均34.1%、ある層の順伝播時間の74.9%を占め、通信中のGPU演算器利用率は平均3.7%にとどまった。

### 6年前（2021-01〜2021-12）

- **2021-01 · [Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity](2021-2101.03961-switch-transformers-scaling-to-trillion-parameter-models-with-simple-and.md)**  
  実装：[✓](https://github.com/tensorflow/mesh/blob/master/mesh_tensorflow/transformer/moe.py) ・ リポジトリ内被引用：437  
  論文は、専門家容量、容量超過トークンの扱い、負荷分散補助損失、ルータだけを高精度で計算する選択的精度、初期値スケールの縮小、専門家専用ドロップアウト、データ・モデル・専門家並列の組合せまで含め、巨大な疎モデルを実際に安定学習するための設計をまとめている。
<!-- survey:auto:end -->
