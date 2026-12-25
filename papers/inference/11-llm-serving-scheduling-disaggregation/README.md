# LLM Serving / Scheduling / Disaggregation

複数requestを複数GPU / nodeで処理するLLM servingについて、request順、batch、prefill / decodeのGPU配分、KV再利用・転送、request移動などを調整し、latencyとresource効率を改善する研究をまとめる。

<!-- survey:auto:start -->
## 自動生成の論文一覧（850本）

[この系統だけ検索](https://uni042.github.io/llm-paper-summary/inference/11-llm-serving-scheduling-disaggregation/)

分類は相互排他的。直近12か月は公開年月ベース（現在は **2026-01〜2026-12**）。直近12か月でリポジトリ内被引用が1件以上ある論文は注目枠へ分離し、それ以前は現在月から12か月単位の「2年前」「3年前」…に分け、各区分内を引用数順に並べる。「リポジトリ内被引用」は収録済み別論文の一次資料の参考文献欄を構造化した `references` から、同一リポジトリ内論文への参照を数える。
「実装」は論文メタデータで明示されたコード／実装情報のみを表示し、未確認は `—` とする。

### 注目：直近12か月・リポジトリ内で被引用（2026-01〜2026-12）

- **2026-07 · [Kimi K3: Open Frontier Intelligence](2026-2607.24653-kimi-k3-open-frontier-intelligence.md)**  
  実装：✓ ・ リポジトリ内被引用：78  
  KDA状態とMLAのKVを統合する接頭辞キャッシュ、512トークン境界の再利用、クラスタ親和ルーティングを記述するKimi K3技術報告。配信機構は具体的だが、節内に比較測定はない。

- **2026-04 · [Prefill-as-a-Service: KVCache of Next-Generation Models Could Go Cross-Datacenter](2026-2604.15039-prefill-as-a-service-cross-datacenter-kv-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：18  
  KVキャッシュ量が小さいハイブリッド注意機構を利用し、長い未キャッシュ入力のプリフィルだけを遠隔GPU群へ振り分け、KVをデータセンター間転送して異種GPU資源の利用効率と処理能力を高める。

- **2026-01 · [LLM-42: Enabling Determinism in LLM Inference with Verified Speculation](2026-2601.17768-llm42-verified-speculation-deterministic-inference.md)**  
  実装：[✓](https://github.com/microsoft/llm-42) ・ リポジトリ内被引用：18  
  動的バッチの高速カーネルで先に生成し、固定形状の再実行でトークンとKVを検証・巻き戻すことで、要求単位の決定性をカーネル全面書換えなしに保証する。

- **2026-01 · [Concur: Proactive Agent-Level Admission Control for Efficient Agentic Batch Inference](2026-2601.22705-concur-agentic-admission-control.md)**  
  実装：✓ ・ リポジトリ内被引用：18  
  非同期エージェントのKV接頭辞がLRU追い出しと再計算を繰り返す中盤スラッシングを、KV使用率・ヒット率を混雑信号にしたエージェント単位の加算増加・乗算減少型受入れ制御で未然に抑える方式。

- **2026-09 · [GreenLLM: SLO-Aware Dynamic Frequency Scaling for Energy-Efficient LLM Serving](2025-2508.16449-greenllm-slo-aware-dvfs-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：17  
  GreenLLMは、プリフィルとデコードの負荷を入力長・出力TPS・P95トークン間時間から観測し、各段階のSLO内でGPU周波数を別々に選ぶ二重帰還制御により、過剰な高周波数動作とエネルギーを減らす。

- **2026-04 · [SkyWalker: A Locality-Aware Cross-Region Load Balancer for LLM Inference](2026-2505.24095-skywalker-cross-region-load-balancer.md)**  
  実装：✓ ・ リポジトリ内被引用：17  
  地域ごとに異なるLLM推論需要を別地域へ逃がしつつ、接頭辞木でKVキャッシュ共有と要求待ち行列を見て経路を選び、同等処理量を9台で達成して費用を25%削減する。

- **2026-04 · [Sparse Prefix Caching for Hybrid and Recurrent LLM Serving](2026-2605.05219-sparse-prefix-caching-hybrid-recurrent.md)**  
  実装：[✓](https://github.com/arabel1a/sparse-prefix-caching) ・ リポジトリ内被引用：16  
  再帰型・ハイブリッドLLMの共有接頭辞へ内部状態検査点を疎配置し、O(NM)動的計画法でメモリと正確な再計算の交換関係を最適化する。

- **2026-02 · [DualMap: Enabling Both Cache Affinity and Load Balancing for Distributed LLM Serving](2026-2602.06502-dualmap-enabling-both-cache-affinity-and-load-balancing-for-distributed-.md)**  
  実装：[✓](https://github.com/ASISys/DualMap) ・ リポジトリ内被引用：16  
  DualMapは、分散LLM推論でプロンプト接頭辞のKVキャッシュを再利用したいという要求と、各推論インスタンスへ負荷を均等に分けたいという要求の衝突を解く配車方式である。ICLR 2026の論文は、vLLMを用いた分散推論クラスタで実際の会話・ツール利用負荷を評価し、同じTTFT目標を満たす有効要求容量を既存方式比で最大2.25倍に改善したと報告する。

- **2026-03 · [Parallelizing Tool Execution and LLM Generation for Low-Latency Agent Serving](2026-2603.18897-paste-pattern-aware-speculative-tool-execution.md)**  
  実装：✓ ・ リポジトリ内被引用：15  
  反復する道具系列と引数依存から次の具体的な道具呼出しを先行実行し、言語モデル側の混雑も共同制御して平均タスク完了時間を最大43.5%削減する。

- **2026-02 · [Efficient Multi-round LLM Inference over Disaggregated Serving](2026-2602.14516-ampd-multi-round-disaggregated-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  多ラウンド推論の追加プリフィルを、実行時負荷に応じてデコード側の局所実行かプリフィル側の遠隔実行へ振り分け、待ち行列の並べ替えとGPU配備計画を組み合わせてSLO達成率を高める分離サービング方式。

- **2026-02 · [vLLM-Omni: Fully Disaggregated Serving for Any-to-Any Multimodal Models](2026-2602.02204-vllm-omni-fully-disaggregated-multimodal-serving.md)**  
  実装：[✓](https://github.com/vllm-project/vllm-omni) ・ リポジトリ内被引用：12  
  複数LLM・拡散モデル・音声/画像生成器を段階グラフへ分解し、各段階を独立バッチ・独立GPU配置・共通コネクタで実行することで、any-to-any型マルチモーダル推論を単一モデル用サービング基盤から拡張する方式。

- **2026-08 · [From LLM Inference to Agentic Workloads: Characterization and Implications for Serving Systems](2026-2608.15127-agentsysbench.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  エージェントのLLM呼出しだけでなくツール・検索・サンドボックス・状態・通信を含む実行を測定し、トークン速度だけでは捉えられない待ち時間と資源競合がどこで生じるかを明らかにしたベンチマーク。

- **2026-05 · [SAGA: Workflow-Atomic Scheduling for AI Agent Inference on GPU Clusters](2026-2605.00528-saga.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  エージェントの全ワークフローを単位にKV保持・セッション親和性・公平性を共同制御し、64基A100でタスク完了時間を幾何平均1.64倍短縮する。

- **2026-02 · [Predicting LLM Output Length via Entropy-Guided Representations](2026-2602.11812-predicting-llm-output-length-via-entropy-guided-representations.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  生成長を事前に予測して近い長さの要求をまとめればこの無駄を減らせるが、既存法はDistilBERTのような補助モデルを別途動かすため、追加遅延とGPUメモリを消費する。

- **2026-07 · [SMetric: Rethink LLM Scheduling for Serving Agents with Balanced Session-centric Scheduling](2026-2607.08565-smetric-session-centric-agent-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  セッションの初回だけ負荷分散し、後続要求はKV局所性を優先しつつ過負荷・キャッシュ消失時だけ再配置することで、エージェント配信のクラスタTPSを10〜16%改善する。

- **2026-03 · [Not All Prefills Are Equal: PPD Disaggregation for Multi-turn LLM Serving](2026-2603.13358-ppd-disaggregation-multiturn-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  複数ターン会話の2ターン目以降について、既存鍵値キャッシュを持つデコードGPUで追加プリフィルするか従来どおりプリフィルGPUへ送るかを遅延目標ごとに動的選択し、後続ターンの初トークン待ち時間と鍵値転送量を大幅に削減する。

- **2026-07 · [dLLM-Serve: Bridging the Memory Gap in Diffusion Language Model Serving](2026-2512.17077-dllm-serve-bridging-the-memory-gap-in-diffusion-language-model-serving.md)**  
  実装：[✓](https://github.com/chosen-ox/dLLM-Serve) ・ リポジトリ内被引用：9  
  本論文のdLLM-Serveは、出力語彙の計算を小分けにして一時活性値の上限を固定する仕組み、更新局面と再利用局面を同じ実行回に詰め合わせるスケジューラ、注意ヘッドごとに重要なトークンを選びながら鍵・値を物理的に連続配置するキャッシュ管理を統合した。

- **2026-04 · [Pythia: Exploiting Workflow Predictability for Efficient Agent-Native LLM Serving](2026-2604.25899-pythia-predictability-driven-agent-native-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  エージェントのワークフロー構造を予測し、接頭辞キャッシュ、要求配置、優先度、モデル複製数を先回り制御して平均完了時間を最大2.9倍短縮。

- **2026-04 · [Introspective Diffusion Language Models](2026-2604.11035-introspective-diffusion-language-models.md)**  
  実装：[✓](https://github.com/Introspective-Diffusion/I-DLM) ・ リポジトリ内被引用：9  
  本論文は、拡散言語モデル（diffusion language モデル; DLM）が複数トークンを同時に提案できるにもかかわらず、同規模の自己回帰言語モデル（autoregressive language モデル; ARモデル）より推論品質が低く、複数要求を処理する実運用で期待ほど高速化しない原因を、生成アルゴリズムと推論エンジンの双方から調べる。

- **2026-04 · [Foundry: Template-Based CUDA Graph Context Materialization for Fast LLM Serving Cold Start](2026-2604.06664-foundry-cuda-graph-context-materialization.md)**  
  実装：[✓](https://github.com/foundry-org/foundry) ・ リポジトリ内被引用：9  
  CUDAグラフの仮想アドレス配置とカーネルバイナリまで保存し、少数の構造テンプレートから再構築することで、LLMサービングの起動時グラフ捕捉を数分から数秒へ短縮する方式。

- **2026-02 · [BOute: Cost-Efficient LLM Serving with Heterogeneous LLMs and GPUs via Multi-Objective Bayesian Optimization](2026-2602.10729-boute-heterogeneous-model-gpu-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  問い合わせごとのモデル振り分けと異種GPU上のモデル配置・並列化を多目的ベイズ最適化で同時に探索し、品質制約下の遅延と運用費を削減する。

- **2026-09 · [PEEK: Predictive Queue-Informed KV Cache Management for LLM Serving](2607.02525.md)**  
  実装：[✓](https://github.com/xiexbing/peek) ・ リポジトリ内被引用：8  
  待機列の接頭辞共有を増分基数木で可視化し、要求順序とKV追い出しを同じ将来需要信号で協調させ、キャッシュ圧迫下のスラッシングを抑える。

- **2026-08 · [Tail-Replay: Escaping the Curse of Linear Attention in Prefix Caching for Hybrid LLMs](2026-2608.30310-tail-replay-escaping-the-curse-of-linear-attention-in-prefix-caching-for.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  ハイブリッドモデルの接頭辞キャッシュで、線形注意の再帰状態チェックポイントを廃し、命中時に接頭辞の直近5から10パーセントだけを再生して状態を近似再構成することで、任意のトークン境界での再利用と最大14.3倍の初回応答短縮を両立した。

- **2026-06 · [QCFuse: Query-Aware Cache Fusion via Compressed View for Efficient RAG Serving](2026-2606.05875-qcfuse-query-aware-cache-fusion-via-compressed-view-for-efficient-rag-se.md)**  
  実装：[✓](https://github.com/uYanJX/QCFuse) ・ リポジトリ内被引用：8  
  キャッシュ融合（キャッシュ 融合）は、チャンクごとに事前構築した位置独立キャッシュ（Position-Independent Cache; PIC）を再利用し、重要なトークン位置だけ現在の質問とチャンク順序に合わせて再計算する折衷方式である。

- **2026-05 · [Libra: Flexible Request Partitioning and Scheduling for Serving Unbalanced and Dynamic LLM Workloads](2026-a0647c9f2100-libra-flexible-request-partitioning-and-scheduling-for-serving-unbalance.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  両者を別々のGPU群へ固定分離すると、入力長と出力長の比率が変化したとき、一方が過負荷でも他方のGPUが遊んでしまう。実機評価では、A100で固定同居方式より最大1.91倍、固定分離方式より最大1.61倍の有効処理量（有効スループット）を達成した。

- **2026-04 · [Scheduling LLM Inference with Uncertainty-Aware Output Length Predictions](2026-2604.00499-scheduling-llm-inference-with-uncertainty-aware-output-length-prediction.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  本論文は、出力長を単一値ではなく確率分布として扱うTIE（Tail Inflated Expectation）スケジューラを提案する。

- **2026-04 · [fabric-lib: RDMA Point-to-Point Communication for LLM Systems](2026-2510.27656-fabric-lib-rdma-point-to-point-communication-for-llm-systems.md)**  
  実装：[✓](https://github.com/perplexityai/pplx-garden) ・ リポジトリ内被引用：8  
  fabric-libは、大規模言語モデルの分離推論、混合専門家モデルのトークン配送、非同期強化学習における重み更新を、異なるネットワーク機器でも共通の遠隔直接メモリアクセス（Remote Direct メモリ Access、RDMA）操作で実行する通信基盤である。

- **2026-03 · [Characterizing CPU-Induced Slowdowns in Multi-GPU LLM Inference](2026-2603.22774-characterizing-cpu-induced-slowdowns-multi-gpu-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  多GPU LLM推論でCPUコア不足がトークン化・カーネル発行・NCCL同期・共有メモリ放送を遅らせGPUを遊休させる経路を実機分解し、CPU増強だけでTTFTを最大7.11倍改善できることを示す。

- **2026-02 · [Revealing the Challenges of Attention-FFN Disaggregation for Modern MoE Models and Hardware Systems](2026-2602.09721-revealing-the-challenges-of-attention-ffn-disaggregation-for-modern-moe-.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  注意計算と専門家FFNを別のGPU群へ配置すると、計算とメモリの資源配分を独立に調整できる。しかしトークンの往復通信が新しい上限を作り、専門家側のGPUを増やすほど全体の演算利用率が下がる場合がある。本研究はその成立条件を数式と実測に基づいて整理する。

- **2026-02 · [DualScale: Energy-Efficient Disaggregated LLM Serving via Phase-Aware Placement and DVFS](2026-2602.18755-biscale-phase-aware-placement-dvfs.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  DualScaleは、プリフィル・デコード分離のGPU台数・並列度・周波数・振り分け比率を数分単位で配置し、プリフィルの将来待ち行列とデコードのTPOT余裕を反復ごとに制御してSLO内の電力を減らす二段階方式。

- **2026-09 · [Just Let Linear States Forget the Distant Past: Prefix Caching via Suffix Replay for Hybrid LLMs](2026-2609.33477-just-let-linear-states-forget-the-distant-past-prefix-caching-via-suffix.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  線形注意の状態チェックポイントを保存せず、入力隠れ状態を疎に保持したアンカーの末尾再生で任意のページ境界の状態を再構成する接頭辞キャッシュ方式で、保存量を既定方式の半分以下に抑えつつ分岐時の初回トークン時間を最大70パーセント削減した。

- **2026-09 · [A Year in LLM Serving: Workload Evolution, Caching and Load-Balancing](2026-2608.13573-year-llm-serving-workload-evolution.md)**  
  実装：[✓](https://github.com/HarvardMadSys/chutes_workload) ・ リポジトリ内被引用：7  
  61.2億件・9,174モデルの1年実運用記録を解析し、LLM需要の非定常性、短時間の接頭辞再利用、キャッシュ局所性と負荷分散の競合を定量化して公開評価記録を提供する。

- **2026-08 · [TOPAS: Workflow-Aware Prefix-State Scheduling for Multi-Agent LLM Serving](2026-2608.25523-topas-workflow-aware-prefix-state-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  エージェント接頭辞KVの常駐と要求投入を共有GPUメモリ下で共同決定し、DAGの残存クリティカルパス、将来再利用、移動・プリエンプト費用を比較してタスク完了時間を短縮する。

- **2026-06 · [SmoothAgent: Efficient Long-Horizon LLM-Based Agent Serving with Lookahead Context Engineering](2026-2607.00151-smoothagent-lookahead-context-engineering.md)**  
  実装：[✓](https://github.com/PanZaifeng/SmoothAgent) ・ リポジトリ内被引用：7  
  文脈要約・オフロード・分離を前倒し実行し変換後KVを先に作るlookahead ランタイム。SGLangのSLO-aware スケジューラと組み合わせ、長時間agentの変換点TTFTを最大11.9倍改善。

- **2026-06 · [AgentServeSim: Serving-System Simulation and Policy Search for LLM Agent Programs](2026-2606.09613-agentservesim-multiturn-agent-serving-simulator.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  多輪エージェントを要求列ではなく因果的なプログラムとして模擬し、ツール待ちをまたぐKV保持・セッション配置・プログラム単位スケジューリングを同一評価基盤で比較する。実vLLMとの20条件で平均完了時間誤差を約5.5%以内に抑える。

- **2026-04 · [Cascadia: An Efficient Cascade Serving System for Large Language Models](2025-2506.04203-cascadia-cascade-serving-routing-deployment.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  モデルカスケードの経路選択、GPU資源配分、並列構成を二段階最適化で共同設計し、品質維持下で遅延SLOと処理性能を改善する。

- **2026-02 · [PrefillShare: A Shared Prefill Module for KV Reuse in Multi-LLM Disaggregated Serving](2026-2602.12029-prefillshare-shared-prefill-multi-llm.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  複数LLMが同じ文脈を別々にプリフィルする重複を、凍結共有プリフィル＋KV条件付き追加学習でモデル横断共有し、エージェント処理の尾遅延とKVメモリを削減する。

- **2026-02 · [FLYING SERVING: On-the-Fly Parallelism Switching for Large Language Model Serving](2026-2602.22593-flying-serving-online-dp-tp-switching.md)**  
  実装：[✓](https://github.com/Picomp-lab/Flying-Serving) ・ リポジトリ内被引用：7  
  同じGPU常駐重みとKV物理プールをゼロコピーの論理ビューでDP↔TP切替し、15msのオンライン再構成で高負荷時のDP処理量と低負荷・長文時のTP遅延/容量を使い分ける方式。

- **2026-01 · [A Universal Load Balancing Principle and Its Application to Large Language Model Serving](2026-2601.17855-universal-load-balancing-principle-llm-serving.md)**  
  実装：[✓](https://github.com/Echoscd/Load-Balancing-Release) ・ リポジトリ内被引用：7  
  同期障壁で最遅GPUに全体が律速されるデータ並列デコードを、短期先読み付き整数最適化BF-IOで割り当て直し、256基A100相当のシミュレーションでFCFS比スループット約92%向上・エネルギー約29%削減を示す。

- **2026-09 · [Same Request, Different Answer: Quantization Amplifies Cache-Induced Divergence in LLM Serving](2026-2609.04748-cache-induced-divergence-quantization-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  接頭辞キャッシュは要求外のサーバ状態を出力へ持ち込み、エージェント軌跡差を16ビット36.2%から4ビット75.0%へ増幅することを制御実験で確認。

- **2026-07 · [Towards Load-Aware Prefill Deflection for Disaggregated LLM Serving](2026-2607.02043-kairos-load-aware-prefill-deflection.md)**  
  実装：[✓](https://github.com/sudokara/Kairos) ・ リポジトリ内被引用：6  
  プリフィルGPUの混雑時にデコードGPUの余力へプリフィルを小分けで差し込み、トークン間時間のSLOを超えない範囲で要求を移して、プリフィル待ちとKV転送を減らす。

- **2026-07 · [SPORK: Self-Speculative Forking to Accelerate Agentic LLM Inference](2026-2607.03333-spork-self-speculative-forking-agentic-llm.md)**  
  実装：[✓](https://github.com/baihuajun24/spork) ・ リポジトリ内被引用：6  
  主LLM自身をprobeとして分岐し、思考生成中に将来のツール呼出しを先行実行することで外部ツール待ちを隠す。GAIAのQwen3-32BでP95遅延を18%削減し、誤予測時は一致した呼出し接頭辞を再利用する。

- **2026-06 · [Service-Induced Congestion in Memory-Constrained LLM Serving](2026-2606.15555-service-induced-congestion-memory-constrained-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  生成中にKVキャッシュが増えるため現時点で安全な受入れが将来の追い出し連鎖を作ることを力学系で示し、要求長の非同期化と受入れ率制限を安定化原理として導く。

- **2026-03 · [Simple is Better: Multiplication May Be All You Need for LLM Request Scheduling](2026-2603.15202-simple-is-better-multiplication-may-be-all-you-need-for-llm-request-sche.md)**  
  実装：[✓](https://github.com/blitz-serving/blitz-router) ・ リポジトリ内被引用：6  
  複数の推論インスタンスを持つLLMサービスでは、到着した要求をどのインスタンスへ割り当てるかで、初回トークン遅延（Time To First Token、TTFT）と出力トークン当たり遅延（Time Per Output Token、TPOT）が変わる。

- **2026-02 · [GORGO: Online Tuning for Cross-Region Network-Aware LLM Serving](2026-2602.11688-gorgo-online-tuning-for-cross-region-network-aware-llm-serving.md)**  
  実装：[✓](https://github.com/atoniolo76/GORGO) ・ リポジトリ内被引用：6  
  接頭辞再利用率だけを最大化すると負荷が一部のサーバーへ集中し、空いているサーバーを選ぶだけでは長い接頭辞を再計算してしまう。地域間の通信遅延が数十〜数百ミリ秒以上変動する場合、二つの指標だけを考慮する方式では、最初のトークンが返るまでの時間を適切に見積もれない。

- **2026-08 · [TokTier: Exact Stateful CPU+GPU Tokenization for Agentic LLM Serving](2026-2607.29678-toktier-stateful-agentic-tokenization.md)**  
  実装：[✓](https://github.com/asu-idi/toktier) ・ リポジトリ内被引用：5  
  長いエージェント会話の追記境界だけを安全検証付きで再トークン化し、再利用不能な大規模入力は厳密GPU経路へ送る方式。参照トークン列との一致を保ちつつ、vLLM統合で中央値TTFTを16〜34%削減する。

- **2026-07 · [Sangam: Efficiently Serving Diffusion LLMs with the AR Stack](2026-2607.04206-sangam-diffusion-llm-serving.md)**  
  実装：[✓](https://github.com/UT-InfraAI/sangam) ・ リポジトリ内被引用：5  
  拡散LLMの不可分な再プリフィルをデコードの残りトークン予算と繰越不足額で受け入れ、プリフィル混雑時だけデコードGPUへ溢れさせて、待ち時間と資源偏りを抑える。

- **2026-07 · [Is Your NPU Ready for LLMs? Dissecting the Hidden Efficiency Bottlenecks in Mobile LLM Inference](2026-2607.05475-is-your-npu-ready-for-llms-dissecting-the-hidden-efficiency-bottlenecks-.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  5フレームワークと3演算器を実機で横断測定し、演算器単位のエネルギー帰属で、NPUのプリフィル優位とデコード劣位の相分割と、調整だけで最大53.2パーセントの省エネルギー余地を明らかにした。

- **2026-07 · [ELDR: Expert-Locality-Aware Decode Routing for PD-Disaggregated MoE Serving](2026-2607.00466-eldr-expert-locality-decode-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  プリフィル時のMoEエキスパート活性化から署名を作り、似た署名の要求を同じデコードGPUへ集めて一括読込する専門家重みの種類を減らし、TPOTのばらつきを抑える。

- **2026-07 · [BlockServe: Block-Grained Continuous Batching for High-Throughput Diffusion LLM Serving](2026-2607.08930-blockserve-diffusion-llm-continuous-batching.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  拡散型LLMの要求ごとの収束速度差を、ブロック境界での即時追い出し・異なる拡散状態の混在実行・トークン予算補充で吸収する連続バッチング。Dream/LLaDAでFast-dLLM比1.9〜10.6倍のスループットを報告。

- **2026-06 · [Observation, Not Prediction: Conversation-Level Disaggregated Scheduling for Agentic Serving](2026-2606.01839-conserve-conversation-level-agentic-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  エージェント会話をターン単位で再配置せず、初回プリフィルのKVを一度だけデコードGPUへ移して後続ターンを同じGPUに固定し、再移送と将来長予測の誤差を減らす。

- **2026-05 · [STAR: Decode-Phase Rescheduling for LLM Inference](2026-2510.13668-star-decode-phase-rescheduling-for-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  プリフィル・デコード分離後も変動する生成長を最終層の隠れ状態から軽量MLPで継続予測し、KV移送費を回収できる要求を過負荷GPUから低負荷GPUへ移して、長出力の負荷偏りと尾部遅延を減らす再配置機構。

- **2026-04 · [PipeLive: Efficient Live In-place Pipeline Parallelism Reconfiguration for Dynamic LLM Serving](2026-2604.12171-pipelive.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  実行中のKVキャッシュ容量とレイヤー配置を動的に組み替え、差分KV同期で停止を約10msに抑えながら、ワークロードに応じたパイプライン並列構成へ切り替えるLLMサービング方式。

- **2026-02 · [OServe: Accelerating LLM Serving via Spatial-Temporal Workload Orchestration](2026-2602.12151-oserve-spatial-temporal-workload-orchestration.md)**  
  実装：[✓](https://anonymous.4open.science/r/LiveServe_Documents-1F54/) ・ リポジトリ内被引用：5  
  要求長の空間的ばらつきと時間変動を予測し、レプリカごとに異なるGPU数・並列方式と要求割当を最大流で共同最適化し、重み再利用による高速配置切替で追随するLLMサービング方式。

- **2026-09 · [Astrolabe: Balancing Load in LLM Serving with Randomized Prediction-Guided Scheduling](2025-2508.03611-block-predictive-load-balancing.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  出力長予測とインスタンス局所シミュレーションを2択無作為配送へ統合し、KV移送なしでLLMクラスタの負荷分散を改善する。

- **2026-08 · [Cascade: Exploiting SLO-Aware latency budget for fair and high goodput LLM inference serving](2026-2608.06557-cascade-slo-aware-latency-budget-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  要求の残りSLO遅延を実行順とKVのHBM・CPU DRAM・NVMe配置へ共通予算として配り、復元・先読み・保持・再計算を切り替えて、処理量と長文脈要求の公平性を両立するサービング。

- **2026-07 · [SmartGen: Seamless Disaggregated LLM Inference with Selective KV Cache Transfer](2026-2607.28150-smartgen-selective-kv-cache-transfer.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  プリフィル中に重要KVだけを先送りし、デコード時は不足分をローカル読出しと並列取得、残りを背景転送へ回して、全量転送の待ちと部分転送の後続停止を減らす。

- **2026-07 · [Robust KV Cache Management for LLM Serving under Output Token Length Uncertainty](2026-2607.16892-robust-kv-cache-management-output-length-uncertainty.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  出力長分布のずれを考慮し、プリエンプション損失と未使用HBM損失からKV予約量を求め、GPU構成・要求振り分け・接頭辞キャッシュを再最適化して容量浪費と追い出しを減らす。

- **2026-07 · [MoE-Balance: Unleashing the Full Potential of CPU-GPU Heterogeneity for Efficient MoE Inference](2026-250fdcfdf661-moe-balance-unleashing-the-full-potential-of-cpu-gpu-heterogeneity-for-e.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  専門家の実行時間を実測してCPUとGPUの負荷を均等化し、層跨ぎプリフェッチとチャンク転送でPCIe転送を隠すことで、メモリ制約下のMoE推論で最先端ハイブリッド比スループット1.6倍と遅延37.5パーセント減を達成したシステム。

- **2026-07 · [AugServe: Adaptive Request Scheduling for Augmented Large Language Model Inference Serving](2025-2512.04013-augserve-adaptive-request-scheduling-augmented-llm-inference-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  外部APIや検索を待つ拡張LLMで、停止・再開状態、出力長・外部呼出し時間、KV保持・退避・再計算費用を観測して要求順位と反復トークン予算を変え、先頭待ちとGPUメモリ圧迫を減らすスケジューラ。

- **2026-05 · [Tackling the Data-Parallel Load Balancing Bottleneck in LLM Serving: Practical Online Routing at Scale](2026-2605.06113-balanceroute-data-parallel-online-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  同期障壁を持つデータ並列デコードで、各ワーカーの安全余裕をFスコアで評価して新規要求を割り当て、KV負荷の偏りと障壁待ちを抑えるオンラインルータBalanceRouteを提案する。

- **2026-05 · [FaaScale: Unlocking Fast LLM Scaling for Serverless Inference](2026-c8280071b7d9-faascale-unlocking-fast-llm-scaling-for-serverless-inference.md)**  
  実装：[✓](https://github.com/lambda-scale/lambda-scale) ・ リポジトリ内被引用：4  
  モデルの重みをブロック単位で複数ノードへ同時に送り、届いたブロック同士で部分的なモデルを組み立てて転送途中から推論を始めることで、サーバーレスの急な増設を速くした配布方式。

- **2026-05 · [DeltaBox: Scaling Stateful AI Agents with Millisecond-Level Sandbox Checkpoint/Rollback](2026-2605.22781-deltabox-agent-sandbox-checkpoint-rollback.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  ファイルとプロセスの連続状態差分だけを保存し、動的overlay層切替と凍結テンプレートforkを組み合わせて、状態を持つAIエージェントのチェックポイント・ロールバックをミリ秒級にする。

- **2026-05 · [Coral: Cost-Efficient Multi-LLM Serving over Heterogeneous Cloud GPUs](2026-2605.04357-coral-multi-llm-heterogeneous-cloud-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  異種GPU上のモデル内部配置をオフラインの配信テンプレートへ落とし、オンラインでは全モデルの需要・価格・在庫を共同割当することで、費用を最大2.79倍削減し資源逼迫時の有効スループットを最大2.39倍高める。

- **2026-05 · [AlignedServe: Orchestrating Prefix-aware Batching to Build a High-throughput and Computing-efficient LLM Serving System](2026-2605.23389-alignedserve-prefix-aware-batching.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  AlignedServeは、長いKV系列を分離するため要求をCPU KVプールへ置き、接頭辞長が近い要求を四分木から密度優先で集め、次バッチのKVをGPU間へ先読みして反復内の待ちと転送待ちを減らす。

- **2026-05 · [A Policy-Driven Runtime Layer for Agentic LLM Serving](2026-2605.27744-policy-driven-runtime-agentic-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  エージェント識別子を共通座標に観測・採点・予測・作用を推論基盤へ挿入し、オンライン遷移学習を鍵値追い出しと先読みに使ってヒット率と遅延を改善する。

- **2026-04 · [TENT: A Declarative Slice Spraying Engine for Performant and Resilient Data Movement in Disaggregated LLM Serving](2026-2604.00368-tent-declarative-slice-spraying-data-movement.md)**  
  実装：[✓](https://github.com/kvcache-ai/Mooncake) ・ リポジトリ内被引用：4  
  KVキャッシュなどの大容量転送を細粒度スライスへ分け、実時間の混雑や障害に応じてRDMA・NVLink等の複数経路へ動的分散し、分離型LLMサービングの帯域利用と障害回復を改善する転送基盤。

- **2026-04 · [Blink: CPU-Free LLM Inference by Delegating the Serving Stack to GPU and SmartNIC](2026-2604.07609-blink-cpu-free-llm-inference-gpu-smartnic.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  定常状態のLLM推論でCPUが行うバッチ更新・KV管理・GPU起動をGPU常駐制御へ移し、要求受付とトークン送受信をSmartNICへ分離して、CPU干渉によるGPU待ちとコピー待ちを減らす実機システム。

- **2026-03 · [PrefixWall: Mitigating Prefix Caching Side Channels in Shared LLM Systems](2026-2603.10726-cachesolidarity-prefix-cache-side-channel-defense.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  PrefixWallは、共有自動接頭辞キャッシュのヒット・ミス遅延から他利用者の入力を推測される副チャネルを検出し、異なる利用者間で再利用された接頭辞の先だけを再計算へ切り替えることで、完全分離よりキャッシュ再利用を残す防御。

- **2026-02 · [Large-Scale LLM Inference with Heterogeneous Workloads: Prefill-Decode Contention and Asymptotically Optimal Control](2026-2602.02987-prefill-decode-contention-optimal-control.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  大規模LLM推論で異なる入力・出力長の要求を混在処理する際、実測反復時間からプリフィル混在/デコード単独のサービス率を求め、流体最適化の占有率に追従してプリフィル受入れとデコード配置をゲート・ルート制御する研究。

- **2026-02 · [FlowPrefill: Decoupling Preemption from Prefill Scheduling Granularity to Mitigate Head-of-Line Blocking in LLM Serving](2026-2602.16603-flowprefill-operator-level-preemption.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  演算子境界で事前充填を協調的に割り込み、イベント駆動のSLOスケジューリングと組み合わせて長い要求の先頭待ちを抑え、有効処理量を高める。

- **2026-12 · [UnifiedKV: Cross-Phase KV Pooling for Disaggregated Sparse LLM Serving](2026-2612.15197-unifiedkv-cross-phase-kv-pooling-for-disaggregated-sparse-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  PD分離を維持したまま同一NVLink内のプリフィルGPUの遊休HBMへ疎注意の冷たいKVをプールし、層別ブロック管理とNVLinkマルチキャスト重畳取得でvLLM比最大1.77倍・HiSparse比最大5.30倍の有効スループットを実現するシステム。

- **2026-10 · [Preserving Updates in Low-Bit Recurrent State Quantization](2026-2610.15709-preserving-updates-in-low-bit-recurrent-state-quantization.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  再帰状態の低ビット量子化で失われる小さな更新を、低ランクバイパスへの蓄積と方向を守る丸めで保存し、状態メモリ最大5.3倍削減とデコード最大1.9倍高速化を品質を保って達成した学習不要の量子化方式。

- **2026-09 · [Unlocking Software-defined GPU Fabric Scheduling in the LLM Era](2026-a43ed4b300bf-unlocking-software-defined-gpu-fabric-scheduling-in-the-llm-era.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  GPUファブリック競合を監視・通信注入制御し、vLLM+MooncakeでPD KV転送を19.4–34.4%短縮する。

- **2026-09 · [Janus: Multi-LLM Serving at Production Scale](2026-922addb5dfb2-janus-multi-llm-serving-at-production-scale.md)**  
  実装：[✓](https://github.com/Janus2026/Janus) ・ リポジトリ内被引用：3  
  単一モデルの推論エンジンを速くしても、多数の異なるLLMを同時提供するサービスでは設備効率と応答期限の両立が難しい。Janusはサービス層（Service）と推論エンジン層（Engine）を協調設計した、多モデル向けサービングシステムである。

- **2026-09 · [Disaggregated Quantization: Specializing LLM Prefill and Decode](2026-2609.26333-disaggregated-quantization-prefill-decode.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  分離量子化（Disaggregated Quantization; DQ）は、両段階に同じ量子化形式を強制せず、プリフィルには演算器が高速に扱えるNVFP4等、復号には2〜3ビット級の重みのみ量子化を割り当てる。

- **2026-09 · [Ask the Tool, Don't Guess: Agent Tool Calls Hold Their Progress, and the Serving System Should Read It](2026-2609.18849-ask-the-tool-progress-aware-agent-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  ツール実行中の進捗を副経路でKV管理へ伝え、vLLM上でLRU比p90ツール後TTFTを約21%削減する。

- **2026-08 · [Routing LLM Inference to the Cleanest Grid in Real Time](2026-2608.06188-carbon-aware-realtime-inference-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  本番の負荷圧力ルータへ絶対MOER由来の可逆な配置補正を重ね、実機二地域で配送失敗なく負荷を移動できることを確認し、19地域・1年再生では仮定依存ながら約23〜51%のGPU運用排出削減余地を示す。

- **2026-07 · [Serving Agentic Workflows with a Physical-Plan Compiler and Adaptive Runtime](2026-2607.02942-dyserve-agentic-physical-plan-runtime.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  モデル・検証・実行先をワークフロー全体で共同選択し、混雑度別の事前計画を未送信部分だけ切り替えることで、品質を保ちながらエージェント処理の遅延と有効スループットを改善する。

- **2026-07 · [Online Linear Programming for Multi-Objective Routing in LLM Serving](2026-2607.03948-online-linear-programming-multi-objective-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  各デコードワーカーの将来バッチ枠とKV容量へ影価格を付け、SLO報酬が資源費を上回る要求だけをルーティングして、平均・末尾遅延とスループットの優先順位を切り替える。

- **2026-06 · [The Serialized Bridge: Understanding and Recovering LLM Serving Performance under Blackwell GPU Confidential Computing](2026-2606.23969-serialized-bridge-blackwell-gpu-confidential-computing.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  GPU機密計算でLLM推論が遅くなる主因をGPU演算ではなく機密VM–GPU間の直列化された転送路と特定し、スケジューリング・モデルロード・KV退避を転送特性に合わせて変えることで大半の性能差を回復する。

- **2026-06 · [ReMP: Low-Downtime Runtime Model-Parallelism Reconfiguration for LLM Serving](2026-2606.18741-remp-runtime-model-parallelism-reconfiguration.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  TP/PP切替で重み・KV・通信群・ワーカーを作り直す代わりに、CPU共有重み、二次元KV移送、事前生成通信状態、待機ワーカーを再利用し、数秒で並列構成を変更できるLLMサービング方式。

- **2026-06 · [M*: A Modular, Extensible, Serving System for Multimodal Models](2026-2606.12688-mstar-modular-composite-model-serving.md)**  
  実装：[✓](https://github.com/mstar-project/mstar) ・ リポジトリ内被引用：3  
  複合マルチモーダルモデルを構成要素グラフと要求別の『Walk』で宣言し、ループ・並列分岐・ストリーミング・GPU配置を共通実行時へ落とし込むことで、モデルごとの専用配線なしに高性能化する汎用サービング基盤。

- **2026-06 · [HBM Is Not All You Need: Efficient Disaggregated LLM Serving across Memory-heterogeneous Accelerators](2026-2606.29986-hma-serve-memory-heterogeneous-accelerators.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  計算律速のプリフィルを安価なGDDR搭載アクセラレータ、メモリ律速のデコードをHBM GPUへ分担し、低精度KVの層別転送と遅延復元で異ベンダー間の形式差と通信待ちを隠す分離配信方式。

- **2026-06 · [Energy-Aware Scheduling for Serverless LLM Serving on Shared GPUs](2026-2606.30391-energy-aware-scheduling-for-serverless-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  共有GPU上の複数LLMについて、要求配置・SM分割・GPU周波数・低負荷時集約をSLO制約下で協調し、同居モデルの周波数不一致を避けてクラスタ全体の推論エネルギーを削減するサーバレス制御方式。

- **2026-06 · [CrossPool: Efficient Multi-LLM Serving for Cold MoE Models through KV-Cache and Weight Disaggregation](2026-2606.24506-crosspool-cold-moe-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  低頻度MoEモデルの大きなFFN重みを重みGPUへ、変動するKVキャッシュを共有KV GPUへ分離し、モデル間で余剰HBMを融通して長文脈の容量不足とKV競合を減らす。

- **2026-05 · [Taming Request Imbalance: SLO-Aware Scheduling for Disaggregated LLM Inference](2026-2605.02329-taming-request-imbalance-slo-aware-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  プリフィル・デコード分離で、各要求のTTFT/TPOT目標までの余裕を測り、余裕のない要求を先にプリフィルし、余裕内だけ短いデコード要求を選んで長い要求の先頭待ちと同期遅延を減らすSLOスケジューラ。

- **2026-05 · [RTP-LLM: High-Performance Alibaba LLM Inference Engine](2026-2605.29639-rtp-llm.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  実運用LLM基盤で、要求をKV位置とGPU負荷に応じて振り分け、プリフィル/デコードを分離し、GPU〜分散ストレージのKV階層・高速読込・投機的復号を統合して待ち時間と容量負荷を減らす。

- **2026-05 · [Nitsum: Serving Tiered LLM Requests with Adaptive Tensor Parallelism](2026-2605.05467-nitsum-adaptive-tensor-parallelism-tiered-slo.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  多階層SLOの負荷変動に応じてテンソル並列度、プリフィル/デコードGPU配分、要求スケジューリングを同時に切り替え、重み再読込不要化と高速KV移行で再構成をミリ秒級に抑えるLLMサービング方式。

- **2026-05 · [Mind the Delay: Latency-aware Query Routing for Heterogeneous LLM pools](2026-2607.18253-mind-the-delay-latency-aware-query-routing-for-heterogeneous-llm-pools.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  従来のモデルルータは入力質問の難しさを見て品質と費用を比較し、負荷分散器はモデルが決まった後にキュー長などからインスタンスを選ぶことが多い。しかし、この二段階の分離では、能力が高くても現在混雑しているモデルへ要求を送り、初回トークン遅延（Time To First Token、TTFT）の期限を破る場合がある。

- **2026-05 · [HexAGenT: Efficient Agentic LLM Serving via Workflow- and Heterogeneity-Aware Scheduling](2026-2605.16637-hexagent-workflow-heterogeneity-aware-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  HexAGenTは逐次公開されるエージェントワークフローの完了危険度を追跡し、異種GPU上のプリフィル・デコード配置とキュー優先度を共同決定して、ワークフロー全体のSLO達成を改善する。

- **2026-04 · [The Energy Cost of Execution-Idle in GPU Clusters](2026-2604.04745-the-energy-cost-of-execution-idle-in-gpu-clusters.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  省電力の試作として、負荷を少数GPUへ集め、残りを深いアイドルへ移す方式を試すと、8 GPUのAzure コードトレース再生でエネルギーを均等分散時の56%まで下げられた。

- **2026-04 · [StructKV: Preserving the Structural Skeleton for Scalable Long-Context Inference](2026-2604.06746-structkv-preserving-the-structural-skeleton-for-scalable-long-context-in.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  提案の中心は、全層入次数中心性（Global In-Degree Centrality）、動的転換層検出（動的 Pivot Detection）、構造的伝播と保存予算の分離（Structural Propagation and Decoupling）の三機構である。

- **2026-04 · [RouterWise: Joint Resource Allocation and Routing for Latency-Aware Multi-Model LLM Serving](2026-2604.10907-routerwise-resource-allocation-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  GPU割当とプロンプト振り分けを構成別遅延モデルと双対価格で共同最適化し、同一クラスタでも配備構成がSLO下の達成品質を最大87%変えることを示す。

- **2026-03 · [SLO-Aware Compute Resource Allocation for Prefill-Decode Disaggregated LLM Inference](2026-2603.04716-slo-aware-compute-resource-allocation-for-prefill-decode-disaggregated-l.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  LLM推論の事前処理（プリフィル）と逐次生成（デコード）を分離した配備で、要求総トークン量、入力・出力長、初回トークン遅延TTFT、生成トークン間隔TPOTから必要なP/Dインスタンス数を求める方法。

- **2026-03 · [SageSched: Efficient LLM Scheduling Confronting Demand Uncertainty and Hybridity](2026-2603.07917-sagesched-demand-uncertainty-hybrid-cost-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  類似プロンプトの履歴から出力長分布を学習なしで推定し、入力長と出力長から計算・KVキャッシュ費用を統合、Gittins指数で不確実性込みの優先順位を決めるLLMスケジューラ。平均TTLTを最大28.7%以上改善する。

- **2026-03 · [Chimera: Latency- and Performance-Aware Multi-agent Serving for Heterogeneous LLMs](2026-2603.22206-chimera-latency-performance-aware-multi-agent-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  異種LLM群で要求難易度、残りワークフロー長、実行中トークン量を同時予測し、モデル選択と待ち行列順序を共同制御して遅延とタスク性能のPareto前線を改善する。

- **2026-01 · [Towards Resiliency in Large Language Model Serving with KevlarFlow](2026-2601.22438-kevlarflow-resilient-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  故障したパイプライン段だけを健全ノードへ動的に差し替え、KVキャッシュを背景複製して処理中要求を継続するLLM配信耐障害化。A10の8/16台クラスタで復旧時間を約30秒まで短縮し、故障時TTFTを最大574.6倍改善。

- **2026-01 · [Power Aware Dynamic Reallocation For Inference](2026-2601.12241-rapid-power-aware-dynamic-reallocation.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  プリフィル・デコード分離環境でGPU台数だけでなく電力上限も段階間で再配分し、待ち行列とTTFT/TPOTを見ながら電力移動→GPU役割変更の順でSLO達成率を維持するRAPIDを実機評価する。

- **2026-01 · [FocusUI: Efficient UI Grounding via Position-Preserving Visual Token Selection](2026-2601.03928-focusui-efficient-ui-grounding-via-position-preserving-visual-token-sele.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  指示に合うパッチだけを顕著性で残し、落とした区間を末尾の標識でつなぐ位置保存型の視覚トークン選択で、保持率30パーセントでもUI位置特定の精度低下を3.2ポイントに抑え、推論を1.44倍速くした。

- **2026-01 · [EPD-Serve: A Flexible Multimodal EPD Disaggregation Inference Serving System On Ascend](2026-2601.11590-epd-serve-ascend-multimodal-disaggregation.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  マルチモーダル推論をエンコード・事前充填・復号へ三分離し、段階間の非同期特徴量/KV転送、モダリティ別ルーティング、物理同居を組み合わせて、異種段階の干渉を抑えながらSLOと資源効率を改善する。

- **2026-01 · [Competitive Non-Clairvoyant KV-Cache Scheduling for LLM Inference](2026-2601.22996-competitive-non-clairvoyant-kv-cache-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  未知の生成長に対し、幾何級数的な時間片ごとの再開始と開始時刻をずらすKVメモリ平滑化を組み合わせ、一般条件で初の定数競合比を与える非先見的KVスケジューリング理論。

- **2026-11 · [Not All Loops Cost the Same: Phase-Dependent Depth for Serving Looped Transformers](2026-2611.07211-not-all-loops-cost-the-same-phase-dependent-depth-for-serving-looped-tra.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  ループ型Transformerのプリフィル深さとデコード深さを分離し、継続行だけを集めるコンパクト実行とキュー年齢による深さ制御をvLLMに実装して、HotpotQAでHuginnのスループットを同精度の均一設定比で19パーセント高め、負荷下でも完全一致を固定深さより0.92から1.35ポイント多く残したサービング方式。

- **2026-11 · [LEAF: A Low-Latency Evaluation Architecture for Feedforward Block in Privacy-Preserving Transformer Inference](2026-3d4df1e5f969-leaf-a-low-latency-evaluation-architecture-for-feedforward-block-in-priv.md)**  
  実装：[✓](https://github.com/zhanglr3/LEAF-HE) ・ リポジトリ内被引用：2  
  秘匿Transformer推論のフィードフォワードブロックを、係数符号化の行列積と刷新込みの非多項式評価で再構成し、BERT-baseで5378秒から53.4秒へ約100倍高速化する完全準同型暗号の評価アーキテクチャ。

- **2026-11 · [Apto: Self-Adaptive CPU-GPU Hybrid MoE Inference on Shared PCs](2026-2611.01859-apto-self-adaptive-cpu-gpu-hybrid-moe-inference-on-shared-pcs.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  分担を事前に決めず、両端キューからCPUとGPUが完了順にエキスパートを取り合う自己適応スケジューリングで、共有PCのCPU競合に分担自体を追随させるMoEハイブリッド推論方式。

- **2026-10 · [N-Gram Memories at Two Bits: Quantizing Lookup Tables in Large Language Models](2026-2610.21810-n-gram-memories-at-two-bits-quantizing-lookup-tables-in-large-language-m.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  条件付きメモリの参照テーブルを、行ごとの2ビットコードと局所スケール、テーブル共有のガウス型トレリス復元で表すことで、要求行だけを復元する選択的ルックアップを保ったまま容量を4〜8分の1にし、サービングで扱えるワークロードを広げた量子化手法。

- **2026-10 · [Efficient CPU-GPU collaborative MoE inference via Adaptive Expert Assignment](2026-2610.23006-efficient-cpu-gpu-collaborative-moe-inference-via-adaptive-expert-assign.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  GPUに無いエキスパートについて、トークン負荷の大きいものだけをGPUへ転送し小さいものはCPUで計算する割り当てを、実測速度で2経路のバランスを取りながら層ごとに決め、次層の先読み転送と組み合わせるMoEオフロード推論システム。

- **2026-09 · [Token Latency Fairness: Performance Isolation for Multi-Tenant LLM Serving](2026-2609.18112-fairinference-token-latency-fairness-multitenant.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  分離実行比δ以内のトークン遅延を保証するdeadline スケジューラとKV予約を統合し、高需要テナント下のp99 遅延 isolationを実現する。

- **2026-09 · [ROSETTA: Efficient and Accurate Privacy-Preserving LLM Decoding via Hybrid CKKS/TFHE Evaluation](2026-2609.16915-rosetta-efficient-and-accurate-privacy-preserving-llm-decoding-via-hybri.md)**  
  実装：[✓](https://anonymous.4open.science/r/ROSETTA_artifact-B77F/) ・ リポジトリ内被引用：2  
  秘匿LLMデコードの非線形演算を、分割ルックアップテーブルによる高精度なTFHE評価と、レベル配分と一体で解く方式選択で処理するハイブリッドCKKS・TFHE方式の研究。

- **2026-09 · [OUTLETS: Output-Length Prediction from Speculative Decoding Backbones](2026-2609.01068-outlets-output-length-prediction-speculative-decoding.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  投機的デコードのドラフト表現から残り出力長を予測し、短く終わる要求をキュー順序とワーカー割当で先に進めて、長い要求による先頭待ちとP99遅延を減らす。

- **2026-09 · [Decoupling Readiness from Release for Tail-Aware Scheduling of Agentic LLM Workflows](2026-2609.10964-decoupling-readiness-from-release-tail-aware-agentic-llm-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  エージェント型LLMワークフローで準備完了ターンの即時投入をやめ、尾部リスク/推定仕事量による優先度と適応投入予算でP95完了時間を最大3.50倍改善するスケジューリング方式。

- **2026-09 · [Deadline-Aware Adaptive Prefill Chunking for Efficient Large Language Model Serving](2026-2609.07883-deadline-aware-adaptive-prefill-chunking.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  デコード要求の次トークン期限から残り時間を求め、期限内に入る最大プリフィル塊を反復ごとに二分探索して、固定分割の起動費と一括処理のデコード停止を減らす。

- **2026-09 · [Crossflow: Prefill-Decode Elasticity for Agentic LLM Serving](2026-2609.27085-crossflow-prefill-decode-elasticity-for-agentic-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  固定P/D分離は各段階を専用化できる一方、実運用では未キャッシュ入力と出力の比率が短時間に変動する。大規模フリートでは分単位のピーク対平均比が最大4.7倍、公開エージェント型トレースでは同日内の時間別比率幅が中央値24.5倍だった。

- **2026-09 · [An Approximate Queueing Model of LLM Inference Serving for SLO-Driven Autoscaling](2026-2609.20957-an-approximate-queueing-model-of-llm-inference-serving-for-slo-driven-au.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  RamaniとTantawiは、連続バッチ処理（Continuous Batching）を行う大規模言語モデル（Large Language モデル、LLM）サーバについて、初回トークン時間（Time to First Token、TTFT）と出力トークン間遅延（Inter-Token Latency、ITL）を要求到着率とGPUレプリカ数から予測し…

- **2026-08 · [VPP: Virtual Pipeline Parallelism for Efficient Chunked Prefill in Long-Context LLM Inference](2026-2608.26523-vpp-virtual-pipeline-parallelism-for-efficient-chunked-prefill-in-long-c.md)**  
  実装：[✓](https://github.com/RookieCoder-Camera/vllm-ascend/tree/vpp-dev) ・ リポジトリ内被引用：2  
  非同期通信と要求間詰め込みを追加し、16基のAscend 910C上で長文脈の処理量を動的方式比最大13.1%、混合要求で最大6.7%改善した。

- **2026-08 · [TailSieve: Partial-Rollout-Guided Tail Routing for LLM Rollouts](2026-2608.22788-tailsieve-partial-rollout-guided-tail-routing-for-llm-rollouts.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  TailSieveは、以前の部分生成で時間切れとなったプロンプト群を、追加の長さ予測モデルなしで長尾候補として選び、長尾専用プールと通常プールへ割り当てる。

- **2026-08 · [PowerSlider: Exploiting Phase Asymmetry for LLM Serving under Demand Response](2026-2608.21719-powerslider-phase-asymmetry-demand-response.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  入力処理・思考・回答生成の電力感度とKV容量の非対称性を段階別周波数制御、KV予約、GPU割当に利用し、時間変動する電力上限の下でもLLM提供の達成要求率を維持する。

- **2026-08 · [CacheRoute: Planned Prefix-Affinity Routing for Large-Scale LLM Serving](2026-2608.19677-cacheroute-prefix-affinity-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  キー別要求率から温存対象と安定配置を周期計画し、プレフィックス局所性と負荷均衡を両立して、60基H100の70B評価で3.5秒p99 SLO容量をPreble比2.3倍へ高めるが、親和性が効かない負荷では逆効果になる。

- **2026-07 · [OmniPilot: An Uncertainty-Aware LLM Inference Advisor for Heterogeneous GPU Clusters](2026-2607.01579-omnipilot-uncertainty-aware-inference-advisor.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  GPU種類・テンソル並列度・精度を実測ベースの不確実性付き費用モデルで順位付けし、未知領域では推薦を控える起動助言器。460実測でスループット誤差6.2%、上位1位正解率95%を示す。

- **2026-07 · [Metronome: Bound the Cache, Keep the Beat for Real-Time Interaction Model Serving](2026-2607.02640-metronome.md)**  
  実装：[✓](https://github.com/19PINE-AI/metronome) ・ リポジトリ内被引用：2  
  Metronomeの診断は、この「周期的な期限」と「無制限に増えるセッション状態」の組合せが、計算能力の不足ではなくメモリ容量の崖として現れるという点にある。フレーム遅延は数ミリ秒のまま健全に見え、KVブロックプールが飽和した瞬間にスケジューラが全セッションを待機列へ移してエンジンが止まる。

- **2026-07 · [KV-PRM: Efficient Process Reward Modeling via KV-Cache Transfer for Multi-Agent Test-Time Scaling](2026-2607.09153-kv-prm-efficient-process-reward-modeling-via-kv-cache-transfer-for-multi.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  ここで$d$は隠れ次元であり、KVの生成自体を省く方式ではない。NVIDIA GH200 120GBで8B・4096トークンの採点は172.0ミリ秒から4.6ミリ秒へ短縮した。

- **2026-07 · [General Non-Clairvoyant KV-Cache Scheduling via Regime-Aware Routing](2026-2607.09248-regime-aware-non-clairvoyant-kv-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  応答長未知で成長するKVキャッシュを、メモリ成長形状ごとの三領域へ実行時ルーティングし、領域別スケジューラを時分割して任意長でも定数競合保証を与える。

- **2026-07 · [Efficient and Privacy Aware Edge Cloud Collaborative Inference for Large Language Models](2026-2607.13093-privacy-aware-edge-cloud-collaborative-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  原文を送らず、端末にKV認可・軽量投機・低次元出力層を残し、クラウドの重いデコーダと協調する分割推論。H20＋3種端末で素朴な分割推論比の遅延最大46.1%、下り通信最大67.4%削減を報告する。

- **2026-07 · [DeltaServe: Host-Agnostic Co-Serving of Inference and Fine-Tuning for LLMs](2026-2607.28848-deltaserve-inference-finetuning-coserving.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  LoRA微調整の順伝播を既存推論バッチへSLO予算内で混ぜ、逆伝播を層境界でプリエンプト可能な別プロセスへ分離することで、推論GPUの空き計算資源を微調整へ転用する外付け共存実行方式。

- **2026-06 · [Recency/Frequency Adaptive KV Caching for Large Language Model Serving](2026-2606.21238-recency-frequency-adaptive-kv-caching-for-large-language-model-serving.md)**  
  実装：[✓](https://github.com/Y-aang/vllm-ARC) ・ リポジトリ内被引用：2  
  LLMのprefix KV キャッシュは、過去の要求の入力表現を再利用することで、同じ文書や会話履歴を再度プリフィルする計算を省く。著者らはQwen3-14Bを単一NVIDIA H100 PCIe 80GB GPUで評価した。

- **2026-06 · [NetKV: Network-Aware Decode Instance Selection for Disaggregated LLM Inference](2026-2606.03910-netkv-network-aware-decode-selection.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  分離推論のデコード先選択へネットワーク階層・帯域・混雑を加え、KV転送・キュー・初回デコード時間の合計が最小のGPUを要求ごとに選ぶ。

- **2026-06 · [HW-Router: Hardware-Aware Routing for Scalable Multi-LLM Serving](2026-2608.14575-hw-router-hardware-aware-multi-llm-serving.md)**  
  実装：[✓](https://github.com/UCF-ML-Research/HW-Router) ・ リポジトリ内被引用：2  
  実時間のキュー・KVキャッシュ・TTFT/TPOTを遅延予測へ統合し、複数LLMルーティングのSLOとGPU負荷均衡を改善する。

- **2026-06 · [Geometry-Aware Online Scheduling for LLM Serving: From Theoretical Bound to System Practice](2026-2606.22327-geometry-aware-online-scheduling.md)**  
  実装：[✓](https://github.com/Aurora-Kl/Geometry-Aware-Online-Scheduling) ・ リポジトリ内被引用：2  
  出力長とプロンプト長からKVメモリ占有の時間積分を見積もり、小さいメモリ時間体積の要求を先に実行するSVFを比較して、SJFが無視するKV容量起因の先頭待ちを減らす。

- **2026-06 · [Fairness-Aware and Latency-Controllable Scheduling for Chunked-Prefill LLM Serving](2026-2606.09061-fairness-latency-chunked-prefill-scheduling.md)**  
  実装：[✓](https://github.com/Charmstok/Chunked_Prefill_Serving) ・ リポジトリ内被引用：2  
  待ち時間と残りプリフィル量で処理順を更新し、遅延予測でチャンク量を目標時間へ合わせ、同時プリフィル数も制限することで、分割プリフィル配信の公平性と裾遅延を改善する。

- **2026-06 · [BatchGen: An Architecture for Scalable and Efficient Batch Inference](2026-2606.21712-batchgen-an-architecture-for-scalable-and-efficient-batch-inference.md)**  
  実装：[✓](https://github.com/batchgen-project/batchgen) ・ リポジトリ内被引用：2  
  系列をイベント駆動コルーチン化して停止・結合・分割・移動を可能にし、MoEバッチ形成と長尾負荷分散を動的化して最大2.3倍の大規模高速化を示す。

- **2026-05 · [When Is the Same Model Not the Same Service? A Measurement Study of Hosted Open-Weight LLM APIs](2026-2605.02821-when-is-the-same-model-not-the-same-service-a-measurement-study-of-hoste.md)**  
  実装：[✓](https://github.com/haoruilee/llm_api_measurement_study) ・ リポジトリ内被引用：2  
  同じモデル名でも提供者ごとに価格・文脈・規約・遅延が大きく違うことを2025年第4四半期の実測で示し、運用単位はモデルではなく提供者別のサービスだと論じた測定研究。

- **2026-05 · [VibeServe: Can AI Agents Build Bespoke LLM Serving Systems?](2026-2605.06068-vibeserve-agent-generated-bespoke-serving-systems.md)**  
  実装：[✓](https://github.com/uw-syfi/vibe-serve) ・ リポジトリ内被引用：2  
  モデル・ワークロード・ハードウェアごとに複数AIエージェントがLLMサービング基盤を生成し、標準条件ではvLLM相当、特殊条件では予測出力・ハイブリッドキャッシュ・Apple Silicon特化などを自動実装して最大6.27倍高速化する。

- **2026-05 · [Towards Distributed Inference of LLMs on a P2P Network](2026-2606.17059-p2p-prefix-cache-aware-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  分散LLMサービングで各ノードの接頭辞KV基数木を交換し、キャッシュを持つノードへ要求を移すP2Pルーティングでプリフィル再計算を減らすが、転送遅延と負荷集中も測定する。

- **2026-05 · [PRISM: Fast Online LLM Serving via Scheduling-Memory Co-design](2026-2605.08581-prism-fast-online-llm-serving-via-scheduling-memory-co-design.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  共通のシステム指示、同じ検索文書、ツール定義などの区間が何度も現れ、末尾だけが要求ごとに変わる。著者らは単一NVIDIA A800 80GB上のSGLangで実装し、Qwen3-4B-Instruct-2507およびLlama2-13Bを評価した。

- **2026-05 · [Optimus: Elastic Decoding for Efficient Diffusion LLM Serving](2026-2605.24832-optimus-elastic-decoding-diffusion-llm-serving.md)**  
  実装：[✓](https://github.com/dubcyfor3/Optimus) ・ リポジトリ内被引用：2  
  拡散LLMのブロックを再学習なしでチャンク化し、GPU飽和と有効トークン率を見ながら復号粒度を動的変更して負荷変動へ追従する。

- **2026-05 · [Grounded Cache Routing for Retrieval-Augmented Generation: When Is It Safe to Reuse an Answer?](2026-2605.27494-grounded-cache-routing-for-retrieval-augmented-generation-when-is-it-saf.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  保存済み回答を根拠の重なりと版と裏付けで検証してから返す経路制御を提案し、誤った保存回答の割合を多段推論で0パーセント、多人数対話の資料変化で約34倍減に抑え、遅延は保存なしとほぼ同等に保った。

- **2026-05 · [Attention Once Is All You Need: Efficient Streaming Inference with Stateful Transformers](2026-2605.13784-attention-once-is-all-you-need-efficient-streaming-inference-with-statef.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  本論文は、金融時系列、センサ、ログのようにデータが継続的に追加され、利用者からの質問がときどき到着する用途に対し、質問の到着を待たずにデータを処理する状態保持型（Stateful）LLM推論を提案する。

- **2026-04 · [Flow-Controlled Scheduling for LLM Inference with Provable Stability Guarantees](2026-2604.11001-flow-controlled-scheduling-stability.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  要求の実行開始率を流量制御し、出力長未知時は先入れ先出し受付と後入れ先出し追い出しを組み合わせ、KV容量超過確率を理論的に抑えながら処理量と尾部遅延を改善する。

- **2026-03 · [TetriServe: Efficiently Serving Mixed DiT Workloads](2026-2510.01565-tetriserve-efficiently-serving-mixed-dit-workloads.md)**  
  実装：[✓](https://github.com/DiT-Serving/TetriServe) ・ リポジトリ内被引用：2  
  TetriServeは、要求のdenoising stepごとにGPU並列度を変えられるスケジューラを設計する。FLUX.1-devを8枚のH100、SD3 Mediumを4枚のA40で実測し、固定SP方式に対してSLO達成率を最大32%改善したと報告する。

- **2026-03 · [Serving Hybrid LLM Loads with SLO Guarantees Using CPU-GPU Attention Piggybacking](2026-2603.12831-serving-hybrid-llm-loads-with-slo-guarantees-using-cpu-gpu-attention-piggybacking.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  CPUへ逃がした低優先度要求の注意計算を非同期化し、後続GPU密計算へ層単位で相乗りさせることで、SLOを守りながら低優先度スループットを最大9.85倍にする。

- **2026-03 · [Multi-stage Flow Scheduling for LLM Serving](2026-2603.17456-multi-stage-flow-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  MFSは、遠隔KV取得・集団通信・プリフィルからデコードへの転送を依存付きの段階として追跡し、余裕のある通信を遅らせ、締切が近いフローを逆多段キューで昇格してTTFTのSLO違反を減らすネットワークスケジューラ。

- **2026-03 · [MoEless: Efficient MoE LLM Serving via Serverless Computing](2026-2603.06350-moeless-serverless-moe-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  分散MoE推論で次の層のエキスパート負荷を予測し、混雑するエキスパートだけを一時複製して複数GPUへ配置し、ルータを変えずに同期点での最遅GPU待ちを減らすサーバーレス提供システム。

- **2026-03 · [AgentServe: Algorithm-System Co-Design for Efficient Agentic AI Serving on a Consumer-Grade GPU](2026-2603.10342-agentserve-consumer-gpu-agentic-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  エージェント処理を初回・再開プリフィルと短いデコードへ分け、TPOTフィードバックとGPU内SM予約で民生GPU上の相互干渉を抑える。

- **2026-02 · [TIDE: Temporal Incremental Draft Engine for Self-Improving LLM Inference](2026-2602.05145-tide-temporal-incremental-draft-engine-for-self-improving-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  TIDE（Temporal Incremental 下書き Engine、時間的増分草稿エンジン）は、投機的復号（投機的復号）を「静的な草稿モデルを使う復号手法」から「実際の入力分布に合わせて草稿モデルを更新し、必要な場合だけ投機するサービングシステム」へ拡張する研究である。

- **2026-02 · [RAM-Net: Linear-Time Sequence Modeling with Sparsely Addressable State](2026-2602.11958-ram-net-linear-time-sequence-modeling-with-sparsely-addressable-state.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  全注意型Transformerは、過去トークンを独立したkey/valueとして保存し、現在のqueryに適合する位置へ集中してアクセスできる。一方でKVキャッシュは系列長に比例して増え、長文推論のメモリ容量と帯域を圧迫する。アドレスが重ならないトークン同士は同じ状態を汚さない。1.3Bでも実文書検索の全注意との差は残る。< の表1～3を参照した。

- **2026-02 · [PASCAL: A Phase-Aware Scheduling Algorithm for Serving Reasoning-based Large Language Models](2026-2602.11530-pascal-phase-aware-reasoning-llm-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  推論型大規模言語モデルの非表示推論と表示回答を別の利用者目標として扱い、優先度待ち行列・出力平滑化・フェーズ境界での鍵値キャッシュ移行により、最初の回答が見えるまでの裾の待ち時間を最大七十二パーセント削減する。

- **2026-02 · [Pancake: Hierarchical Memory System for Multi-Agent LLM Serving](2026-2602.21477-pancake-hierarchical-agentic-memory.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  動的なエージェント記憶向けに多段インデックスキャッシュ、複数エージェント協調インデックス、CPU-GPU協調を統合し、既存メモリ基盤比で端から端まで平均4.29倍超の性能向上を示す。

- **2026-02 · [InfMem: Learning System-2 Memory Control for Long-Context Agent](2026-2602.02704-infmem-learning-system-2-memory-control-for-long-context-agent.md)**  
  実装：[✓](https://github.com/UCMP13753/InfMem) ・ リポジトリ内被引用：2  
  100万トークン級の文書から複数箇所の証拠を集めて質問に答える場合、全文を一度に言語モデルへ入力する方式は文脈長と注意計算に制約される。推論時間は平均3.9倍、最大5.1倍短縮した。

- **2026-02 · [A State-Transition Framework for Efficient LLM Reasoning](2026-2602.01198-a-state-transition-framework-for-efficient-llm-reasoning.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  本研究は、長い思考連鎖（Chain-of-Thought; CoT）を生成する言語モデルで、思考トークンを短く削ることなく、過去の推論を保持するためのKVキャッシュと注意計算を減らす方式を提案する。Qwen2.5-1.5Bの数学5課題平均正答率は基盤モデルの51.5%から56.2%、平均推論遅延は300.0秒から253.0秒となった。

- **2026-12 · [Tokens in the Bank: Cumulative Deadlines and Slack Reserves for Chunked-Prefill LLM Serving](2026-2612.10091-tokens-in-the-bank-cumulative-deadlines-and-slack-reserves-for-chunked-p.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  デッドライン方式のスケジューラは、予測イテレーション時間が最も早い次トークン期限に収まるようチャンクを決めるが、論文はこの規則に2つの無駄があると指摘する。

- **2026-12 · [TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving](2026-2612.39491-tensorbridge-bridging-microscaled-fp4-weights-to-fp8-tensor-cores-for-ll.md)**  
  実装：[✓](https://github.com/CLab-HKUST-GZ/atc26-tensorbridge) ・ リポジトリ内被引用：1  
  NVFP4チェックポイントを4.5 bitのままHopperのFP8 テンソル Coreで直実行するTensorBridge（ATC 2026）は、事前範囲畳み込み・非正規数スワップ・CUDA整数FPMA加算・レジスタ直結パイプライン・Stream-K選択により…

- **2026-12 · [Run Exact, Rest Compressed: Slot-Efficient Recurrent State Caching for Hybrid LLM Serving](2026-2612.07603-run-exact-rest-compressed-slot-efficient-recurrent-state-caching-for-hyb.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  ハイブリッドLLMの実行中再帰状態は毎トークン誤差累積を防ぐためFP32・1スロットに保ち、プレフィックス用待機状態は再帰の縮小性と値軸INT8量子化により無校正で4分の1へ圧縮して単一弾性プールで共有するサービング基盤。

- **2026-12 · [Refit: Model- and Workload-Driven Reconfiguration of Cross-Vendor Clusters for Cost-Efficient LLM Serving](2026-2612.15982-refit-model-and-workload-driven-reconfiguration-of-cross-vendor-clusters.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  モデル配置ではなくクラスタ自体を、対象モデルとワークロードに合わせて組み替える方式。チップの追加・除去とリンクのRDMA化を生涯コストで同じ土俵に載せ、シミュレータと利用率誘導の2レベル探索で再構成と配置を同時決定し、コスト効率を平均45パーセント、最大70パーセント改善する。

- **2026-12 · [LoopServe: Efficient Serving of Looped Language Models at Loop-Step Granularity](2026-2612.20507-loopserve-efficient-serving-of-looped-language-models-at-loop-step-granu.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  トークン層の下にループステップ粒度のStep 層を設け、宣言的仕様LoopSpec、単一コア制御（18〜24μs）、幅バケット波グラフ、ゼロコピー2D KV変換で制御・実行・メモリの結合停滞を解消し、4種のLoopLMでloop-sglang比2.0倍・patched vLLM比2.7倍の容量を達成した。

- **2026-12 · [Hybrid Inference: Serving LLMs on Local GPUs with SLO-Aware Remote Offloading](2026-2612.26123-hybrid-inference-serving-llms-on-local-gpus-with-slo-aware-remote-offloa.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  ローカルGPUが混んだときだけ遠隔推論へ逃がす判断を、較正済みタイミングモデルによる将来計画の認証で決めるルーターで、違反率と遠隔費用を同時に下げた研究。

- **2026-12 · [Downshift: Workload-Adaptive LLM Serving with Dynamic KV Precision](2026-2612.18060-downshift-workload-adaptive-llm-serving-with-dynamic-kv-precision.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  上位ビットがそのまま下位量子化表現となる3プレーン構造の入れ子型INT8形式とページ別記述子付き混在精度注意カーネルをvLLMへ統合し、負荷に応じて実行中リクエストのKV精度をインプレース降格してプリエンプションを回避し、SLO違反率をFP8比54%・BF16比89%削減するサービング基盤。

- **2026-12 · [ChronoServe: High-Throughput Serving for Block-Diffusion Large Language Models](2026-2612.21600-chronoserve-high-throughput-serving-for-block-diffusion-large-language-m.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  ブロック拡散LLMの頻繁な非同期ブロック遷移をホストのバッチスケジューラから切り離し、統一CUDAグラフ混載・事前リースKVページ上のGPUインプレース遷移・GPU状態テーブルで多ステップ連続実行して、ピークスループットをLMDeploy・vLLM比平均2.23倍へ高めた。

- **2026-11 · [RankServe: Rank-Aware CPU-GPU Scheduling for Memory-Constrained MoE Serving](2026-2611.31869-rankserve-rank-aware-cpu-gpu-scheduling-for-memory-constrained-moe-servi.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  低ランク圧縮でランクがばらついたMoEエキスパートのGPU常駐価値を、CPU実行か転送後GPU実行の安い方と比べた遅延節約量をバイト数で割って決め、ミス経路の選択と可変ランクのグループ実行を組み合わせることで、実機でTTFT 1.69〜2.29倍・TPOT 1.71〜2.48倍の高速化を示したCPU-GPU協調サービング。

- **2026-11 · [Mind the Gap: Minimizing Bubbles in Pipeline-Parallel LLM Serving](2026-2611.36722-mind-the-gap-minimizing-bubbles-in-pipeline-parallel-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  パイプライン並列サービングの4種類のバブルに対し、層分割・チャンク長・ドラフト長・受付制御・プリフィルの細分化を共同最適化するHeadwayで、トークンスループットを同一配置で平均17.5%、分離構成で19.2%改善した研究。

- **2026-11 · [Introducing Cluster Efficiency to LLM Serving: Pooling Economical Accelerators over Fast Interconnects](2026-2611.02975-introducing-cluster-efficiency-to-llm-serving-pooling-economical-acceler.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  ドル当たりとジュール当たりのトークンで測るクラスタ効率を物差しに、安価なチップ三十二個を高速リンクで束ねたクラスタが、高性能装置八台のサーバーを全三十六条件で上回り、遅い通信の模擬では優位が全て消えることを示した。

- **2026-10 · [Zepp: Accelerating Distributed MoE Serving under Relaxed Balance Constraints](2026-2610.11158-zepp-accelerating-distributed-moe-serving-under-relaxed-balance-constrai.md)**  
  実装：[✓](https://github.com/andronius-yang/zepp) ・ リポジトリ内被引用：1  
  負荷均衡を目的から制約へ格下げし、複製配置・通信の分割とマージ・3ストリームの重ね合わせでノード間通信そのものを最小化する分散MoEサービング基盤。

- **2026-10 · [SAKURA: Serving Attention Key-Value State Under Rate Adaptation for Private Image Editing on Phones](2026-2610.29733-sakura-serving-attention-key-value-state-under-rate-adaptation-for-priva.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  テンプレートの再利用KVを重要度重み付きの低ランク分解と量子化で段階化し、シャードごとに帯域へ適応して送ることで、端末上の画像編集で無圧縮比1.82倍の高速化と尾遅延の平均44パーセント削減を画質を保って得るクラウドと端末の協調方式。

- **2026-10 · [Rimuru: Unified Memory Management for Modern LLM Serving via Elastic Expert Offloading](2026-2610.40305-rimuru-unified-memory-management-for-modern-llm-serving-via-elastic-expe.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  重みと注意状態で固定に仕切られた装置メモリを共有のページ入れ物で統一し、専門家の滞留量を負荷に応じて伸縮させる管理で、比較対象に対して処理能力を最大十九・〇三倍、最初のトークンまでの時間を平均九十八・一パーセント減らしたと報告した。

- **2026-10 · [RadixFlow: Filling Execution Bubbles in Prefix-Cached Hybrid LLM Serving](2026-2610.18143-radixflow-filling-execution-bubbles-in-prefix-cached-hybrid-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  混成モデルの接頭辞再利用で、状態待ちの分岐だけを次ラウンドへ回して走査を続けることでバッチの泡を埋め、再利用率を保ったまま遅延を最大24パーセント、ラウンド数を最大44パーセント削減した。

- **2026-10 · [Flide: Accelerating Decision Inference with Exact State Forking](2026-2610.42148-flide-accelerating-decision-inference-with-exact-state-forking.md)**  
  実装：[✓](https://github.com/OmniJev/flide) ・ リポジトリ内被引用：1  
  決断要求の木構造をGPUメタデータへ分離し、共有状態を1回だけ計算して全質問を厳密に分岐させる推論エンジンで、確率をずらさず最大9.5倍の高速化と負荷によらない安定した答えを得た。

- **2026-10 · [DWISE: Denoising Workload-Informed Scheduling Engine](2026-2610.39852-dwise-denoising-workload-informed-scheduling-engine.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  拡散型言語モデルの残り作業を入力ブロック数と推定残りラウンド数の和で表し、到着時のプロンプト予測と第一ラウンド後の隠れ状態による推し直しで小さい順に並べ、入力と生成を同じラウンドへ混ぜることで、平均遅延を従来提供より平均五・四倍、最大十四・九倍下げ、正解率はほぼ維持したと報告した。

- **2026-10 · [ConfluxServe: Reconciling Resource Utilization and Parallelism Efficiency across Prefill and Decode in LLM Serving](2026-2610.37810-confluxserve-reconciling-resource-utilization-and-parallelism-efficiency.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  プリフィルとデコードを線形演算では同一バッチに混ぜ注意では別々の並列構成で走らせる実行抽象と、遅延モデルに基づく配分・配置で応答時間保証付きの有効スループットを最大化するサービング系。

- **2026-10 · [Characterizing Parallelism Strategies in LLM Inference: Fundamental Compute-Communication Trade-offs](2026-2610.05305-characterizing-parallelism-strategies-in-llm-inference-fundamental-compu.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  一方、同じ8基をPP8、PP4TP2、PP2TP4、TP8として割り当てると、長い入力を処理するプレフィルではPP寄りが速く、逐次生成ではTP寄りが速いという反対の傾向が現れる（図8〜9）。

- **2026-10 · [AFORE: Attention-FFN Disaggregation with Overlapped Reconfiguration of Experts](2026-2610.03203-afore-attention-ffn-disaggregation-with-overlapped-reconfiguration-of-ex.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  注意・FFN分離のMoEサービングで、対象マイクロバッチの需要を先読みしてエキスパート複製を計画し、移行を先行計算と重ねて隠す再構成方式。静的配置比でスループット平均29.8パーセント増。

- **2026-09 · [Taming Speculative Search for Test-Time Scaling in LLM Serving](2026-2609.39334-taming-speculative-search-for-test-time-scaling-in-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  テスト時スケーリングの投機的探索を、早期枝刈り・計算の重複排除・遅延検証で効率化し、精度を保ったまま素朴な投機方式の2.18倍のスループットを出すサービング手法。

- **2026-09 · [SlimWise: Decoupling Expert Pruning Across Prefill and Decode for Efficient MoE Serving](2026-2609.34117-slimwise-decoupling-expert-pruning-across-prefill-and-decode-for-efficie.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  混合専門家モデル（Mixture of エキスパート、MoE）は、各トークンに対して全エキスパートのうち少数だけを実行することで、モデル全体のパラメータ規模に比べた演算量を抑える。

- **2026-09 · [Rethinking Heterogeneous System Disaggregation for Subquadratic Attention](2026-2609.13134-subquadratic-attention-heterogeneous-disaggregation.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  SQDは劣二次注意LLMを状態の文脈依存性で分割し、増大KV処理をDRAM GPU、固定状態の劣二次注意+FFNをSRAM専用ASICへ置いて低遅延推論の電力効率を高める。

- **2026-09 · [QuantMLA: Function-Aligned Dual-Path Quantization for Low-Bit MLA KV Caching](2026-2609.36760-quantmla-function-aligned-dual-path-quantization-for-low-bit-mla-kv-cach.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  多頭潜在注意（Multi-Head Latent 注意機構、MLA）は、通常の注意機構のように各ヘッドの鍵と値をすべて保存せず、複数ヘッドで共有する低次元の内容潜在と、位置情報を表す回転位置埋め込み（Rotary Position Embedding、RoPE）の鍵を保持する。

- **2026-09 · [OpWeave: Flexible Operator Disaggregation for Heterogeneous LLM Serving](2026-2609.14237-opweave-flexible-operator-disaggregation.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  固定分離境界を外し、演算子境界と異種GPU配置を共同探索して費用を同種GPUで最大1.78倍、異種GPUで最大1.89倍改善する。

- **2026-09 · [MAPS: Memory-Aware Predictive Scheduling Framework for Large Language Model Serving](2026-2609.15359-maps-memory-aware-predictive-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  端末側の出力長予測を共形校正し、必要KV容量と待ち行列を同時に見て分離型LLMのデコード先と実行順を決める。

- **2026-09 · [Fast Recovery for LLM Serving via Decoupled Device Memory Lifetime in Dynamo](2026-2609.25451-fast-recovery-for-llm-serving-via-decoupled-device-memory-lifetime-in-dy.md)**  
  実装：[✓](https://github.com/ai-dynamo/dynamo) ・ リポジトリ内被引用：1  
  本研究の問題意識は、推論サービスで障害が発生した際に最も高価なのは、失敗した個別要求の計算途中状態を失うことよりも、新しい要求を受け付けられる準備完了済みレプリカの能力が失われることだという点にある。著者はGPU上に残る重みをプロセスと独立に保持し、初期化済みの予備エンジンを切り替える設計をNVIDIA Dynamoに実装する。

- **2026-09 · [Energy-Efficient LLM Serving via Disaggregated Attention--FFN and Flexible Frequency Scaling](2026-2608.01891-aflex-attention-ffn-disaggregation-frequency-scaling.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  注意機構とFFNを別GPU群へ分け、遅延・エネルギー予測から数分単位の配置と要求ごとの周波数を選び、適応バッチ化と増分再配置でSLO内の電力と分離空きを減らす。

- **2026-09 · [Efficient Iterative Retrieval with Heterogeneous Batching](2026-2609.25405-orthrus.md)**  
  実装：[✓](https://github.com/illinoisdata/Orthrus) ・ リポジトリ内被引用：1  
  従来の推論サーバでは埋め込みモデルと生成モデルを別GPU群へ割り当てるか、同じGPU上で別プロセスとして実行することが多い。4基のA100 40GBで、固定GPU分割に対して制御ワークロードの処理率を1.28〜4.52倍に高め、反復RAGの99パーセンタイル遅延を最大55.8%減らした。

- **2026-09 · [EAServe: Encode-Aware Disaggregated Serving for Multimodal Large Language Models](2026-2609.31551-easerve-encode-aware-disaggregated-serving-for-multimodal-large-language.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  テキスト専用の事前充填–復号分離では二段のGPU配分を調整すればよいが、マルチモーダル推論では入口の符号化が下流への要求供給を支配する。サービス水準目標（SLO）を満たす要求処理量（有効スループット）は、NVIDIA Dynamo比で最大4.3倍、vLLM比で最大1.7倍だった。

- **2026-09 · [Denoising Surface: Modeling and Predicting Inference Cost for Diffusion LLM Serving](2026-2610.00499-denoising-surface-modeling-and-predicting-inference-cost-for-diffusion-l.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  著者らは、各ブロック・ステップが実行される確率を表すDenoising Workload Surface（DWS）をプロンプトから予測し、GPU構成に応じて計測した一ステップ当たり費用と合成する。LLaDA2.0-miniでの予測費用MAEは355.24msで、出力長ベース887.97ms、総denoisingステップ数ベース517.04msより小さい。

- **2026-09 · [Cascadia: A Control-Plane-Free Alternative to Hyperconverged AI Infrastructure](2026-2609.38697-cascadia-a-control-plane-free-alternative-to-hyperconverged-ai-infrastru.md)**  
  実装：[✓](https://github.com/labscommunity/cascadia-architecture-paper) ・ リポジトリ内被引用：1  
  設計の核心は、要求ごとの専用ルータを不要にすることと、単一ノードに収まるモデルの複製と、収まらないモデルの層分割を同じ認証済みネットワーク上で扱うことである。

- **2026-09 · [Calibrate, Then Route: A Measured Study of Learned Request Routing for Disaggregated LLM Serving](2026-2609.16206-calibrate-then-route-disaggregated-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  入力長・予測出力長・KV圧力・SLOから配置後の追加完了時間を見積もり、実機校正したコストでプリフィル／デコード先を選ぶルータをA40分離サービング上で評価し、利得と失敗領域を定量化した。

- **2026-09 · [Analytical Power-Aware Provisioning for Prefill-Decode Disaggregated AI Inference](2026-2609.24639-analytical-power-aware-provisioning-for-prefill-decode-disaggregated-ai-.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  本研究は、入力処理（プリフィル）と復号（デコード）を別々のGPU群に割り当てる分離型サービング（プリフィル–デコード Disaggregation、PD分離）で、何台の入力処理インスタンスと復号インスタンスを稼働させれば、要求処理容量を満たしながらGPU電力を最小化できるかを扱う。

- **2026-09 · [Adaptive Context Parallelism for Production LLM Serving](2026-2609.04774-vertumnus-adaptive-context-parallelism.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  接頭辞キャッシュ後の残計算量とワーカー混雑を測り、要求ごとの文脈並列度とクラスタのCP分割・統合を数秒単位で変えて、短文の通信費と長文の計算待ちを減らす。

- **2026-08 · [When Entropy Is Not Enough: Reclaiming Lost Semantics in LLM Output Length Prediction](2026-2608.15592-when-entropy-is-not-enough-reclaiming-lost-semantics-in-llm-output-lengt.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  プリフィル中の注意から意味の重みを取り出し位置バイアスを除いた上で、エントロピーによる不確かさの重みと融合して出力長分布を予測し、長さに応じたスケジューリングのパディングと待ちを減らす研究。

- **2026-08 · [When Does Disaggregation Pay? Simulating Prefill--Decode--Attention--FFN Specialization for Agentic LLM Inference](2026-2608.03741-heteropanacea.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  プリフィル/デコードと注意/FFNを最大4段へ分離するシミュレータで、計算性能・メモリ帯域・通信費の異なる装置配置を比較し、分離が有利な資源条件を測定する研究。

- **2026-08 · [Trie Automata for Constrained Decoding over Large Finite Sets](2026-2608.12574-trie-automata-for-constrained-decoding-over-large-finite-sets.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  有限集合制約に特化し、文字レベルトライと Aho-Corasick 照合で有効トークンマスクを事前計算することで、ステップ計算を約7倍、バッチサービングのスループットを29倍に高め、K=10000まで100ミリ秒未満のコンパイルを保った制約付きデコード方式。

- **2026-08 · [SplitScaling: Adaptive Scaling for Disaggregated LLM Serving Against Traffic Bursts via DRL](2026-92b65c48d388-splitscaling-adaptive-scaling-for-disaggregated-llm-serving-against-traffic-bursts-via-drl.md)**  
  実装：[✓](https://github.com/Onlytonight/SplitScaling) ・ リポジトリ内被引用：1  
  プリフィル／デコード各プールを深層強化学習で独立伸縮し、新規ノードへ待機要求を即時再割当して、バースト負荷下でSLOを守りながら静的構成比25.2%の計算コストを削減する。

- **2026-08 · [LOCAL: Enabling Learning On-device Contiguously for Agent LLMs](2026-2608.15241-local-contiguous-on-device-agent-learning.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  単一24 GB GPUで前景推論を止めずにLoRA学習を進め、アダプタ版を考慮したKV再利用・再計算・退避をスケジューラと協調させる端末向け継続学習ランタイム。

- **2026-08 · [LLMVisor: A Real-Time Latency Attribution Model for Multi-Tenant LLM Serving](2026-2608.08382-llmvisor-realtime-latency-attribution.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  処理トークン、文脈長、自己注意の二次項、バッチ規模を使う加法的な区分線形モデルで、共バッチ処理のGPU時間を要求・テナント別へマイクロ秒級で帰属し、VTCより裾誤差を最大4.4倍改善する。

- **2026-08 · [Characterization of Request and Token Energy Costs for LLM Inference Workloads on GPU Platforms](2026-2608.28044-characterization-of-request-and-token-energy-costs-for-llm-inference-wor.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  推論エネルギーを固定分とステップ分へ分解して実測し、トークンあたりの改善が出力長やバッチによる固定分の割り算の薄まりにすぎない場合があることと、その効果が文脈長で頭打ちになることを示した特性評価研究。

- **2026-08 · [AFD-Ledger: Deployment Provisioning for Attention--FFN Disaggregation](2026-2608.04502-afd-ledger-deployment-provisioning-for-attention-ffn-disaggregation.md)**  
  実装：[✓](https://github.com/kvcache-ai/AFD-Ledger) ・ リポジトリ内被引用：1  
  AFDと同居配置を同一予算・TPOT SLOで独立最適化し、少数のハードウェア組だけを完全評価して最適配置を探索する分析プロビジョニング系。

- **2026-07 · [Wan-Streamer v0.2: Higher Resolution, Same Latency](2026-2607.04443-wan-streamer-v0-2-higher-resolution-same-latency.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  対話映像の解像度を192かける336から640かける368へ上げながら、シンカーを単一GPUに残し映像潜在生成だけをUlysses型文脈並列の複数GPUパフォーマーへ移すことで、モデル側遅延約200ミリ秒を保つストリーミング音声映像モデルの改版。

- **2026-07 · [Talaria: Session-Aware Serverless Serving of Hundred-Billion-Parameter LLMs](2026-2607.17181-talaria-session-aware-serverless-serving-of-hundred-billion-parameter-ll.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  単発要求の待ち時間やGPU利用率だけを最適化する方式は、ツールを使うエージェントの連続呼出しには必ずしも適さない。機構を無効化したラウンド型基準と比較し、セッション完了時間の中央値を1000秒から189秒、95パーセンタイルを2296秒から867秒へ短縮した。

- **2026-07 · [OpenTela: Unifying Decentralized Computing Resources for Heterogeneous LLM Serving (Operational Systems)](2026-a3ac377502ac-opentela-unifying-decentralized-computing-resources-for-heterogeneous-ll.md)**  
  実装：[✓](https://github.com/eth-easl/opentela) ・ リポジトリ内被引用：1  
  中央の特権的なクラスタ管理者を置かず、既存のHPCジョブ管理方式を変えずに導入できることが設計目標である。GH200でQwen3-1.7Bを提供した実験では、入口での認証・選択・転送等の制御面による追加TTFTが到着率1/4/16 RPSで約1.69/1.68/1.42msであり、制御面が存在する代償を実測している。

- **2026-07 · [LMEdge: QoS-Aware LLM Inference Orchestration on Edge Clusters](2026-2607.17175-lmedge-qos-aware-llm-inference-orchestration-on-edge-clusters.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  問いごとにモデルの系統・規模・量子化水準・実行装置を同時に選ぶエッジ向け調整方式で、精度の下限を制約に入れた最適化を5種類の予測器と近似手順で解き、実機57台で応答時間と資源利用を改善した。

- **2026-07 · [InstantInfer: Enabling Fast LLM Cold Start with Communicating Finite Automata](2026-2607.18957-instantinfer-enabling-fast-llm-cold-start-with-communicating-finite-auto.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  複数モデルをオンデマンドで起動するサーバーレス環境では、通常の推論速度が速くても、起動だけで数十秒から数分かかると初トークン遅延（TTFT）を支配する。InstantInferは、モデルの演算を近似したり量子化したりするのではなく、起動プログラムの実行依存関係とI/O粒度を改善する。

- **2026-07 · [Enabling Spatially Fine-Grained DVFS in Neural Processing Units for Energy-Efficient LLM Serving](2026-2607.16473-enpu-component-level-dvfs-npu-llm-serving.md)**  
  実装：[✓](https://github.com/google-coral/coralnpu（ベースコア）。eNPUの改変実装・シミュレータの公開URLは一次資料に記載なし。) ・ リポジトリ内被引用：1  
  eNPUは、演算器・SRAM・HBM・接続を別電圧周波数領域に分け、非同期転送と演算子別計画をSLO余裕で切替えて、NPUサービングの非ボトルネック電力を落とす。

- **2026-07 · [CoCoScale: Leveraging Layer-wise Scaling to Unlock the Potential of Online LLM Serving](2026-2607.04181-cocoscale-leveraging-layer-wise-scaling-to-unlock-the-potential-of-onlin.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  複数のモデルを提供するクラスタでは、人気モデルへの要求が急増しても、別のモデルに割り当てたGPUが遊休に近いことがある。4基のNVIDIA H20上で実負荷トレースを再生した評価では、従来のインスタンス単位の増設に比べ拡張遅延を97.9〜99.3%短縮し、比較した全モデル・トレースでSLO達成率100%を示した。

- **2026-06 · [The Price of Anarchy in Disaggregated Inference](2026-2606.17081-price-of-anarchy-disaggregated-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  プリフィル／デコード分離型サーバーのGPU配分・KV配置・要求経路を三つの相互依存ゲームとして分析し、負荷飽和による効率悪化を実機で測定。TTFTから飽和を検出してルーティングを切り替える制御器をDynamoで評価する。

- **2026-06 · [Solyx AI Grid: Hardware-Telemetry-Aware Routing Across Geographically Distributed GPU Clusters: An Empirical Study of Multi-Site LLM Inference](2026-2606.15050-solyx-hardware-telemetry-geo-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  DCGM・vLLM・WANの10信号を圧力値へ統合し、地理分散GPUへの要求重みをxDSで更新する。障害・能力差・ネットワーク揺らぎを単一制御面で扱う。

- **2026-06 · [Scaling LLM Inference Beyond Amdahl's Limits via Eliminating Non-Scalable Overheads](2026-2606.01927-scaling-llm-inference-beyond-amdahl-s-limits-via-eliminating-non-scalabl.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Albireoは、推論エンジンの各イテレーションに含まれるスケジューリング、入力準備、出力処理、samplingを、順伝播と並行して実行できるようにするシステムである。

- **2026-06 · [RouteBalance: Fused Model Routing and Load Balancing for Heterogeneous LLM Serving](2026-2606.17949-routebalance-fused-routing-load-balancing.md)**  
  実装：[✓](https://github.com/AKafakA/route-balance) ・ リポジトリ内被引用：1  
  モデル選択と実体負荷分散を統合し、要求ごとの品質・予測遅延・費用を同時評価して具体的なモデル実体へ割り当て、異種GPU上の多モデルクラスタで品質と負荷集中を両立して抑える方式。

- **2026-06 · [OrigaMI: An LLM Serving System with First-Class Interpretability Apps](2026-2607.22595-origami-an-llm-serving-system-with-first-class-interpretability-apps.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  MIアプリをCUDAグラフ対応のTritonカーネルと共有スクラッチ空間へコンパイルし、閾値付き注意スコア抽出カーネルFlashInspectおよびCUDA仮想メモリによる無停止の動的有効化・KVキャッシュ回収を実装したvLLM基盤OrigaMIを提案した。

- **2026-06 · [LUMEN: Coordinated Failure Recovery for Distributed LLM Serving](2026-2606.17787-lumen-coordinated-failure-recovery.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  障害前の負荷認識キャッシュ保存、障害時の保存局所性と負荷を両立する再配分、モデル再読込中の小型下書きモデルによる投機補助を協調させ、分散大規模言語モデル提供基盤の復旧遅延を縮める方式。

- **2026-06 · [KernelFlume: Elastic Core-Attention Scaling for Agentic Long-Context Decoding](2026-2606.29207-kernelflume-elastic-core-attention-scaling.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  モデル重みを固定した重みノードとKV保持・注意計算だけの重みなしノードへデコードを分離し、長文要求のKV増加に合わせて注意側だけを増設することで、完全モデル複製なしに低遅延で容量を拡張するサービング方式。

- **2026-06 · [Enabling Low-Latency, GPU-Efficient Serverless Inference with Model Swapping](2026-7ca899e20e0a-enabling-low-latency-gpu-efficient-serverless-inference-with-model-swapp.md)**  
  実装：[✓](https://github.com/s4-lab-cuhksz/torpor) ・ リポジトリ内被引用：1  
  GPUで機械学習モデルをサーバーレス提供するとき、従来は推論関数を起動時に特定GPUへ結び付け、モデル重みをGPUメモリに保持し続ける方式が一般的だった。実運用パイロット導入では、利用者側の費用が平均70%、事業者側のGPU調達費用が65%削減された。

- **2026-06 · [Demystifying the Design Space and Best Practices for Heterogeneous LLM Inference and Serving](2026-2606.29708-demystifying-the-design-space-and-best-practices-for-heterogeneous-llm-i.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  大規模言語モデル（LLM）の推論を事前充填（プリフィル）と逐次復号（デコード）に分離すると、各段階を異なるアクセラレータで実行できる。ただしこれは制約下で処理可能な到着率の変化であり、すべての推論処理が一律10倍速くなったという意味ではない。

- **2026-06 · [Concordia: JIT-Compiled Persistent-Kernel Checkpointing for Fault-Tolerant LLM Inference](2026-2606.23521-concordia-persistent-kernel-checkpointing.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  GPU常駐の永続カーネルでKVキャッシュ等の差分を検出・追記保存し、NCCL境界でのチェックポイントとGPU故障復旧をホストCPU依存なしに高速化する耐障害LLM推論基盤。

- **2026-06 · [Clairvoyant: Predictive Shortest-Job-First Admission for Serial LLM Inference](2026-2606.07248-clairvoyant-predictive-shortest-job-first-admission-for-serial-llm-infer.md)**  
  実装：[✓](https://github.com/Aravind0403/clairvoyant-scheduler) ・ リポジトリ内被引用：1  
  直列推論の先頭ブロッキングを、19個の語彙特徴による0.029ミリ秒の長さ予測と最短ジョブ優先の受付で解き、短いリクエストの中央値遅延を同時バーストで70から76パーセント、実トレースで最初のトークンまで83.6パーセント減らした。

- **2026-06 · [BUDDY: BUdget-Driven DYnamic Depth Routing for Adaptive Large Language Model Inference](2026-2606.09514-buddy-budget-driven-dynamic-depth-routing-for-adaptive-large-language-mo.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  文脈に応じて予算どおりの層数だけを実行する動的深さ振り分けで、第1層のキャッシュを全体文脈の要約に使って生成中も経路を更新し、単一モデルで複数予算と厳密な層数制御を両立させた。

- **2026-06 · [Beyond Prediction: Tail-Aware Scheduling for LLM Inference](2026-2606.18431-tail-aware-prediction-free-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  出力長予測を使わず、既得サービス量と末尾分布から要求優先度を調整し、KVを壊す頻繁なプリエンプトを幾何学的に制限して平均ではなくP95/P99遅延を安定化する。

- **2026-06 · [Beyond Greedy Chunking: SLO-Aware Sliding-Window Scheduling for LLM Inference](2026-2606.05933-beyond-greedy-chunking-slo-aware-sliding-window-scheduling-for-llm-infer.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  本論文は、対話型大規模言語モデル（LLM）のオンライン配信で、利用者が要求する最初のトークンまでの時間（TTFT）と、以降のトークン間隔（TBT）の期限を守りつつ、単位時間に処理できる要求数を増やすスケジューリング方式「SlidingServe」を提案する。

- **2026-05 · [Threshold-Based Exclusive Batching for LLM Inference](2026-2606.00516-threshold-based-exclusive-batching-for-llm-inference.md)**  
  実装：[✓](https://github.com/weifang231/eb-vllm) ・ リポジトリ内被引用：1  
  プリフィルとデコードを混ぜるか分けるかの優劣はメモリ帯域で反転することを実測と理論で示し、交差条件としきい値を閉形式で与えた研究。帯域制約のある加速器で最大41.9パーセントのスループット改善、切替型は非定常条件でも最大36.4パーセント上回った。

- **2026-05 · [SOMA: Efficient Multi-turn LLM Serving via Small Language Model](2026-2605.11317-soma-efficient-multi-turn-llm-serving-via-small-language-model.md)**  
  実装：[✓](https://github.com/LabRAI/SOMA) ・ リポジトリ内被引用：1  
  会話の序盤を大規模モデルで処理して局所的な応答の振る舞いを掘り出し、小規模な代替モデルへLoRAで移してから切り替えることで、応答類似度を平均93.1まで保ちながら長い会話ほど提供費用を下げる多ターン提供の枠組み。

- **2026-05 · [PreFT: Prefill-only finetuning for inference efficiency](2026-2605.14217-preft-prefill-only-finetuning-for-inference-efficiency.md)**  
  実装：[✓](https://github.com/stanfordnlp/preft) ・ リポジトリ内被引用：1  
  アダプタを入力処理時だけに適用し生成では捨てることで、多アダプタ提供の生成費用を消し、512アダプタ・Llama 3.1 70Bでスループット1.9倍を実測しつつ、下流性能は教師あり学習で同等、強化学習でもほぼ同等を保った。

- **2026-05 · [MinT: Managed Infrastructure for Training and Serving Millions of LLMs](2026-2605.13779-mint-managed-infrastructure-for-training-and-serving-millions-of-llms.md)**  
  実装：[✓](https://github.com/MindLab-Research/mindlab-toolkit) ・ リポジトリ内被引用：1  
  低ランク適応（LoRA）は更新パラメータを小さくできるが、学習後に基盤モデルへ統合して全量チェックポイントを再配布してしまうと、この利点を運用全体で失う。

- **2026-05 · [GoodServe: Towards High-Goodput Serving of Agentic LLM Inferences over Heterogeneous Resources](2026-2605.16867-goodserve-agentic-heterogeneous-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  出力長と各GPUの実効処理能力を予測し、SLOを満たす必要十分なGPUへ割り当て、実行中の違反リスクを軽量移行で補正してグッドプットを最大27.4%改善する。

- **2026-05 · [FATE: Future-State-Aware Scheduling for Heterogeneous LLM Workflows](2026-2605.07238-fate-future-state-aware-workflow-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  現在のGPU負荷だけでなく、配置後に残るモデル常駐・親出力局所性・接頭辞再利用を有限先読みで評価し、ワークフローDAGの次段階に有利な状態を残すスケジューラ。

- **2026-05 · [Fail-Closed Lowering of Resident KV Claims onto LLM Serving Runtimes](2026-2606.01387-fail-closed-lowering-of-resident-kv-claims-onto-llm-serving-runtimes.md)**  
  実装：[✓](https://github.com/gustavgauge/resident-kv-lowering-artifact) ・ リポジトリ内被引用：1  
  大規模言語モデルの推論基盤には、鍵・値キャッシュ（KVキャッシュ）の保持優先度、期限、CPU・ストレージへの退避、ブロックの保存・削除イベント、退避禁止、キャッシュ状態を考慮した経路選択などがある。

- **2026-05 · [Enabling Performant and Flexible Model-Internal Observability for LLM Inference](2026-2605.11093-enabling-performant-and-flexible-model-internal-observability-for-llm-in.md)**  
  実装：[✓](https://github.com/ProjectDMX/DMI) ・ リポジトリ内被引用：1  
  本論文が対象とするのは、大規模言語モデル（LLM）の出力やGPU使用率だけでなく、推論中に生成される残差流、注意機構の射影、隠れ状態、全結合層の活性値などを継続的に取り出すシステムである。H100 80GBを使うオフライン推論では、観測点を多数設置しても、元の推論に対する追加時間は0.4～6.8%（柔軟な観測点を使う条件の平均3.6%）だった。

- **2026-05 · [Elastic-dLLM: Position Preserving Context Compression and Augmentation of Diffusion LLMs](2026-2605.18165-elastic-dllm-position-preserving-context-compression-and-augmentation-of.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Elastic-dLLMは、この計算を削減する一方で、各[MASK]の位置情報と終端位置が持つ意味を維持する、追加学習不要の推論時方式である。LLaDA-1.5でElastic単独1.52倍、Fast-dLLMとの併用7.28倍という速度倍率を報告する。

- **2026-05 · [BIRDS: Characterizing and Understanding Biodiversity Impact of Large Language Model Serving](2026-2605.27480-birds-characterizing-and-understanding-biodiversity-impact-of-large-lang.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  炭素排出量または水消費量だけでGPU配置先を選ぶと、酸性化、富栄養化、光化学オゾン生成等を経由する生態系損失を取りこぼす。原著の特徴は、電力1 kWh当たりの地域係数を直接比べるだけでなく、GPU電力／SLOを満たした単位時間当たりの完了リクエスト数を経由する点にある。推論時のトークン長、GPU世代、バッチ効率、MoEの稼働GPU数が環境影響へ反映される。

- **2026-04 · [Valve: Production Online-Offline Inference Colocation with Jointly-Bounded Preemption Latency and Rate](2026-2604.07874-valve-production-online-offline-inference-colocation-with-jointly-bounde.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Valveは、オンラインLLM推論のためにピーク需要へ合わせてGPUを確保すると、通常時に空き計算能力が大量に生じる問題を扱う。従来の同居方式では、オンライン要求が来たときにオフライン処理を止めるまで時間がかかるか、短い空き時間ごとに停止と再開を繰り返して干渉が増える。

- **2026-04 · [UCCL-Zip: Lossless Compression Supercharged GPU Communication](2026-2604.17172-cccl-compression-coupled-collective-communication.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  GPU通信へ無損失圧縮を融合し、点対点通信の分割送信とNCCL内融合によって通信量と余分なメモリアクセスを減らす方式。

- **2026-04 · [Strait: Perceiving Priority and Interference in ML Inference Serving](2026-2604.28175-strait-perceiving-priority-and-interference-in-ml-inference-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  データ転送の競合と演算干渉を分けて予測し、その予測で締切を破らないバッチだけを投入する優先度つきスケジューリングにより、高優先度タスクの締切違反率を1.02から11.18ポイント下げた推論サービングシステム。

- **2026-04 · [Privacy-Preserving LLMs Routing](2026-2604.15728-privacy-preserving-llms-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  埋め込み型のモデル選択を秘密分散のマルチパーティ計算で実行し、エンコーダの非線形演算の置き換え、多段階蒸留、定数ラウンドのトップk探索で、平文と同等のルーティング品質と素朴な暗号実装の約20倍の高速化を両立する枠組み。

- **2026-04 · [FineServe: A Fine-Grained Dataset and Characterization of Global LLM Serving Workloads](2026-2607.19349-fineserve-a-fine-grained-dataset-and-characterization-of-global-llm-serv.md)**  
  実装：[✓](https://github.com/hihiztc1/FineServe) ・ リポジトリ内被引用：1  
  世界規模の商用プラットフォームから4か月・14.8億リクエストを収集し、アーキテクチャ・規模・タスク意図の軸で到着とトークン挙動の異質性を明らかにした実ワークロードデータセットと、その知見を再現する混成ワークロード生成器。

- **2026-04 · [Dual-Pool Token-Budget Routing for Cost-Efficient and Reliable LLM Serving](2026-2604.08075-dual-pool-token-budget-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  短文が大半なのに全GPUを最長文脈向けに設定する無駄を、短文・長文の2群と自己較正する総トークン予算ルーティングで解き、KV容量の過剰予約、要求追い出し、GPU費用を同時に削減する。

- **2026-03 · [Understand and Accelerate Memory Processing Pipeline for Large Language Model Inference](2026-2603.29002-memory-processing-pipeline-gpu-fpga.md)**  
  実装：[✓](https://github.com/OswaldHe/HeteroLLM) ・ リポジトリ内被引用：1  
  疎注意・RAG・圧縮メモリを4段階の共通メモリ処理へ分解し、不規則・メモリ律速部分をFPGA、密計算をGPUへ割り当てて長文推論の遅延と消費エネルギーを削減する異種実行方式。

- **2026-03 · [Token-Budget-Aware Pool Routing for Cost-Efficient LLM Inference](2026-2604.09613-token-budget-aware-pool-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  短文・長文でvLLMプールを分離し、自己校正した総トークン予算で振り分けてGPU台数を約17〜39%削減するフリート経路制御。

- **2026-03 · [TCM-Serve: Modality-aware Scheduling for Multimodal Large Language Model Inference](2026-2603.26498-rps-serve-modality-aware-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  プリフィル遅延とKV占有量からマルチモーダル要求を3資源クラスへ分け、クラス別キューとエージング付き優先制御で巨大動画による先頭待ちを抑え、平均TTFTを54%、遅延重視要求で78.5%削減する。

- **2026-03 · [SUN: Shared Use of Next-token Prediction for Efficient Multi-LLM Disaggregated Serving](2026-2603.02599-sun-shared-use-of-next-token-prediction-for-efficient-multi-llm-disaggre.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  通常の分離配信（disaggregated serving）は、入力を一括処理するプリフィル（プリフィル）と、出力を1トークンずつ生成するデコード（デコード）を異なるGPUへ割り当てる。

- **2026-03 · [StepCache: Step-Level Reuse with Lightweight Verification and Selective Patching for LLM Serving](2026-2603.28795-stepcache-step-level-reuse-with-lightweight-verification-and-selective-p.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  応答を順序付きステップ列としてキャッシュし、軽量検証と局所パッチ・スキップ再生成を組み合わせてサービング遅延とトークン消費を削減しつつ出力整合性を保つバックエンド非依存のステップ単位再利用層StepCacheを提案した。

- **2026-03 · [Parallelization Strategies for Dense LLM Deployment: Navigating Through Application-Specific Tradeoffs and Bottlenecks](2026-2603.05692-parallelization-strategies-for-dense-llm-deployment-navigating-through-a.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  どのように分割するかは、単にメモリに載るかだけでなく、最初のトークンが出るまでの時間（TTFT）、出力トークン間隔（TPOT）、システム全体の出力トークン毎秒（TPS）の関係を決める。MI325x実機との相関を検証しているが、405BのTP8ではプリフィル平均誤差17.25%が報告され、デコードの予測精度はさらに低い。

- **2026-03 · [GhostServe: A Lightweight Checkpointing System in the Shadow for Fault-Tolerant LLM Serving](2026-2605.00831-ghostserve-shadow-checkpointing-fault-tolerant-serving.md)**  
  実装：[✓](https://github.com/project-ghostserve/26mlsys-AE-GhostServe) ・ リポジトリ内被引用：1  
  KVキャッシュ全体ではなく消失訂正符号パリティをホストメモリへ退避し、長文脈LLMの障害復旧を低メモリ・低遅延化する。

- **2026-03 · [Cost-Efficient Multimodal LLM Inference via Cross-Tier GPU Heterogeneity](2026-2603.12707-cost-efficient-multimodal-llm-inference-via-cross-tier-gpu-heterogeneity.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  画像符号化をRTX 4090、言語生成をA100へ分離し、KVキャッシュではなく数MB級の画像埋め込みだけをPCIe転送することで、異種GPUを使った低コストなマルチモーダルLLMサービングを実現する。

- **2026-03 · [CoLLM: Continuous Adaptation for SLO-Aware LLM Serving on Shared GPU Clusters](2026-2604.16400-collm-continuous-adaptation-for-slo-aware-llm-serving-on-shared-gpu-clus.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  CoLLMは、低ランク適応（Low-Rank Adaptation; LoRA）を利用するLLMサービスにおいて、推論専用に確保したGPUの遊休時間を、同じモデルの追加学習に再利用する共同実行システムである。

- **2026-02 · [QuRL: Efficient Reinforcement Learning with Quantized Rollout](2026-2602.13953-qurl-efficient-reinforcement-learning-with-quantized-rollout.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  長い思考系列では前者が学習時間の最大約70%を占める。生成用モデルだけを8ビットに量子化すれば行列積を高速化できるが、生成したトークンの確率分布が学習更新に使う高精度モデルと一致しなくなり、単純な置換は学習を不安定にする。INT8とFP8で検証し、量子化推論の要求処理量はモデル・GPUに応じて改善する。

- **2026-02 · [Not All Denoising Steps Are Equal: Model Scheduling for Faster Masked Diffusion Language Models](2026-2604.02340-not-all-denoising-steps-are-equal-model-scheduling-for-faster-masked-dif.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  マスク拡散の除去段階は中間が最も容量に敏感で両端は置き換えに強いことを全探索と分布距離で示し、段階の25%を軽い4層モデルへ置く挟み込み型配置で計算量を16.7%減らし、生成困惑度の悪化を42.85から44.31（3.41%）に抑えた。

- **2026-01 · [RelServe: Fast LLM Inference Serving on Relational Data](2026-2601.11546-relserve-fast-llm-inference-serving-on-relational-data.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  RelServeは、表の各行へ同じテンプレートのLLM処理を適用する問い合わせ（relQuery）を、オンラインで低遅延に実行するための推論基盤である。静的な短い仕事優先方式は開始前の待ち時間を減らせても、処理が進んだ後の残作業や共有接頭辞キャッシュの利用状況を反映しない。

- **2026-01 · [RelayGR: Scaling Long-Sequence Generative Recommendation via Cross-Stage Relay-Race Inference](2026-2601.01712-relaygr-scaling-long-sequence-generative-recommendation-via-cross-stage-.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  そこでRelayGRは、選択的な先行実行、利用者IDによる同一インスタンスへの振分け、ホストメモリへの短期退避を一体で設計する。

- **2026-01 · [RAPID-Serve: Resource-efficient and Accelerated P/D Intra-GPU Disaggregation](2026-2601.11822-rapid-serve-intra-gpu-pd-disaggregation.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  同一GPU内でプリフィル/デコードを非lockstep並行実行し、共有KVとCU maskingでSLOと利用率を両立、MI300X実機で有効スループット平均4.9倍を報告。

- **2026-01 · [Randomization Boosts KV Caching, Learning Balances Query Load: A Joint Perspective](2026-2601.18999-randomization-boosts-kv-caching-learning-balances-query-load-a-joint-per.md)**  
  実装：[✓](https://github.com/fzwark/KVRouting) ・ リポジトリ内被引用：1  
  複数の大規模言語モデル（Large Language モデル, LLM）ワーカーが同じモデルを提供する場合、各ワーカーは過去の問い合わせの鍵・値キャッシュ（KV キャッシュ）を保持し、後続問い合わせが同じ接頭辞を持てば再計算を省ける。本論文は、この局所的なキャッシュ削除と全体的な振分けを一つのオンライン問題としてモデル化し、二つのアルゴリズムを提案する。

- **2026-01 · [PROTEUS: SLA-Aware Routing via Lagrangian RL for Multi-LLM Serving Systems](2026-2601.19402-proteus-sla-aware-routing-via-lagrangian-rl-for-multi-llm-serving-system.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  正解率の下限目標を実行時入力として受け取り、ラグランジュ双対変数のフィードバックで目標から品質選好への写像を学ぶことで、単一モデルで全目標水準の下限遵守と大幅な費用削減を両立するルーター。

- **2026-01 · [PLA-Serve: A Prefill-Length-Aware LLM Serving System](2026-a30e37ff7d4b-pla-serve-a-prefill-length-aware-llm-serving-system.md)**  
  実装：[✓](https://github.com/Jianshu-She/LAPS) ・ リポジトリ内被引用：1  
  プリフィル長で短要求と長要求を別キュー・別実行モードへ分離し、待機窓、CUDA Graph形状クラスタリング、動的GPU割当で短要求の待ちと長要求の干渉を同時に抑える。

- **2026-01 · [Meeting SLOs, Slashing Hours: Automated Enterprise LLM Optimization with OptiKIT](2026-2601.20408-meeting-slos-slashing-hours-automated-enterprise-llm-optimization-with-o.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  量子化、品質ゲート、SLO認定つき性能測定、ベイズ調整を1本の分散パイプラインへ自動化した企業向けLLM最適化基盤。GPU当たり最大2.87倍のスループットと、専門家工数の大幅削減を実運用で示す。

### 直近12か月・未被引用（2026-01〜2026-12）

- **2026-12 · [xInfer: Elastic Parallelism and Load Balancing for Long-Tail Offline LLM Inference](2026-2612.05145-xinfer-elastic-parallelism-and-load-balancing-for-long-tail-offline-llm-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長尾のオフライン推論で、性能モデルの予測に基づき実行中に並列配置を組み替えてデコードの算術強度を回復し、溢れたリクエストをノード内外へ再配分して、バッチ全体の完了時間を最大で既存エンジン比1.46倍まで縮める。

- **2026-12 · [When Does Waiting Save Energy in Interactive LLM Serving?](2026-2612.36686-when-does-waiting-save-energy-in-interactive-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  対話型推論ゲートウェイにおける新規要求の受入判定と待機判断を切り分け実測し、外部観測のトークン受信時刻だけで進行中応答の余裕を見積もる手法と短時間待機を組み合わせることで、中負荷時に最大一〇・八八％の省電力と応答目標達成率向上を両立し、効果が逆転する高負荷境界も明らかにした。

- **2026-12 · [What Tokens per Second Hides: Load, Energy, and Goodput in LLM Serving on a Consumer GPU](2026-2612.28002-what-tokens-per-second-hides-load-energy-and-goodput-in-llm-serving-on-a.md)**  
  実装：[✓](https://doi.org/10.6084/m9.figshare.35009725) ・ リポジトリ内被引用：0  
  消費者向けGPU 1台のLLMサービング57回測定で、トークンあたりエネルギーの最小点が遅延目標を満たせない過負荷域にあり、目標適合には長いワークロードで2.34倍のエネルギーが要ること、接続再利用の有無で基盤比較が変わり得ることを示し、達成率と目標適合トークンあたりエネルギーの併記を求めた計測論文。

- **2026-12 · [Urgency: Slack-Based Request Scheduling for LLM Serving with Heterogeneous Latency SLOs](2026-2612.33869-urgency-slack-based-request-scheduling-for-llm-serving-with-heterogeneou.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  異種TTFT/E2E遅延SLOが混在するLLM推論向けに、プリフィル/デコード別閉形式O(1)実行時間予測（誤差9%以内）に基づくスラック優先・3レーン有界エイジング・被害E2E保証付き先制プリエンプション（Deadline Rescue）をvLLMへ統合したUrgencyにより…

- **2026-12 · [Unison: SLO-Driven Bandwidth Scheduling for Elastic LLM Serving](2026-2612.16457-unison-slo-driven-bandwidth-scheduling-for-elastic-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  スケーリング時の帯域配分を推論保護ではなく共同SLO達成の予測純増で決めるスケジューラ。到着と残り出力長を推定し、定数配分と切替プランを共通時間軸で模擬して配分を選び、未完了RDMAを制限してミリ秒で帯域を回収することで、厳密優先比で共同SLO達成を最大1.59倍にする。

- **2026-12 · [Two Birds, One Pass: Unified Prefill and Decode Routing for PD-Disaggregated LLM Serving](2026-2612.14893-two-birds-one-pass-unified-prefill-and-decode-routing-for-pd-disaggregat.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  入口の軽量モデルの1回の順伝播から、プリフィル用の意味ベクトルとデコード用の出力長予測の2信号を取り出す統合ルーティング。接頭辞索引を持たずプリフィラの意味的重心と負荷で割り当て、予測長でデコーダの容量と残作業量を照合することで、高負荷時のE2E P99遅延を最大95.7パーセント削減する。方式名はPrism。

- **2026-12 · [Throughput optimal batching of tokens for LLM Inference](2026-2612.08824-throughput-optimal-batching-of-tokens-for-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  混在バッチの実行時間がプリフィルとデコードの配分比に依存することを実測でモデル化し、最大到着率の上限を与える線形計画の最適解から定常ランダム化スケジューリングポリシーを構成して、仮定の下でのスループット最適性を証明した研究。実機実験で既定スケジューラより最大50.45%高い到着率を支えた。

- **2026-12 · [SurvGL: Dynamic Distributional Forecasting of Remaining Generation Length in Large Language Models](2026-2612.18160-survgl-dynamic-distributional-forecasting-of-remaining-generation-length.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模言語モデルのサービングでは、各リクエストがあと何トークン生成するかによって、遅延、メモリ使用量、処理コストが大きく変わる。長さが分かれば、リクエストの順序付け、メモリ配分、先読みの判断を的確に行える。

- **2026-12 · [StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains](2026-2612.35240-starinfer-pooling-memory-at-rack-scale-for-inference-in-large-scale-up-d.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ラック規模スケールアップドメイン（NVL16/NVL72）の超高速NVLink帯域を活用し、独立レプリカ間で重複するKV・線形状態・モデル層重みを統合プーリングしつつDeadline-Aware Chunkingで通信競合を抑える推論エンジンStarInferにより…

- **2026-12 · [Software-Defined Temporal Super-Resolution of GPU Power Sensing for LLM Inference](2026-2612.38030-software-defined-temporal-super-resolution-of-gpu-power-sensing-for-llm-.md)**  
  実装：[✓](https://github.com/Large-scale-Sustainable-Computing-LSC/gpu-power-superres) ・ リポジトリ内被引用：0  
  外部20 kHz計PowerSensor3は学習時のみ使い、運用時は1 Hz NVML(18指標)＋vLLMログ(9指標)をCPU上3万パラメータMLPで20 Hz電力波形へ時間超解像する手法を提案。

- **2026-12 · [RackRelay: Dynamic, High-Density Multi-LLM Serving on Rack-Scale GPUs](2026-2612.32713-rackrelay-dynamic-high-density-multi-llm-serving-on-rack-scale-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  多数のLLMが高速に流行交替する環境向けに、CUDA仮想メモリによる5階層重み共有（rrmgr）、KV保持休止・7.5〜68.2 msライブ移行（rrengine）、後退ホライズン干渉考慮スケジューラを統合したRackRelayにより、8GPU上で32モデルの結合SLO達成率96.16%（Prism比+8.39pt）を達成した。

- **2026-12 · [Prefix-Cache Thrashing: Stability Limits and Admission Control in LLM Agent Serving](2026-2612.29390-prefix-cache-thrashing-stability-limits-and-admission-control-in-llm-age.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェント配信のプリフィックスキャッシュ崩壊がヒット計算コストによらず全ミス容量 λc = μ λmiss を境界に永続化することを待ち行列理論で証明し、プール容量に基づくセッション数上限とターン間一時停止制御により単機および 4 レプリカクラスタでのスラッシング連鎖を防止・回復（中央値遅延 13.7 分の 1）した。

- **2026-12 · [Poppins: Why Move So Many Bytes? Accelerating Serverless LLM Cold Starts with Lossless Compression](2026-2612.15109-poppins-why-move-so-many-bytes-accelerating-serverless-llm-cold-starts-w.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  重みロード時間はチェックポイントのバイト数を物理I/O帯域で割った値で決まるため、並列度を上げても帯域の壁は越えられない。BF16重みは符号ビットと仮数ビットがほぼ一様で圧縮できない一方、8ビットの指数は狭い範囲に集中しエントロピーが約2.7ビットしかない。

- **2026-12 · [Phase-Aware Orchestration for Generative AI Serving at the Wireless Edge](2026-2612.06571-phase-aware-orchestration-for-generative-ai-serving-at-the-wireless-edge.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  無線エッジの不均一計算・有限KVキャッシュ・ユーザ移動環境において、事前予約配置・期限ガード付きチャンクプリフィル・転送可行性判定付きKV移行を統合し高負荷下SLO達成率を向上させるオンライン調停ポリシー（Globecom 2026）。

- **2026-12 · [PD Next: Reconciling Prefill and Decode for High-Goodput Sparse-Attention MoE Serving](2026-2612.26609-pd-next-reconciling-prefill-and-decode-for-high-goodput-sparse-attention.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  注意機構とFFNの全GPUの空きHBMを単一論理ページディレクトリへ統合し、CUDAグラフ境界の2段階先読みプリエンプションで既存MoEライブラリを無改変共有することで、744B〜1.6T規模の疎注意MoEサービングの同時実行数と出力有効スループットを1.73〜5.77倍へ高める。

- **2026-12 · [Online Context Distillation: Learning from a Single Forward Pass](2026-2612.26372-online-context-distillation-learning-from-a-single-forward-pass.md)**  
  実装：[✓](https://github.com/MidbrainAI/online-context-distillation) ・ リポジトリ内被引用：0  
  同じ例示、指示、文書が毎リクエストの先頭に付くサービスでは、プレフィックスキャッシュによって文書部分のプリフィルは再利用できる。しかしキャッシュが効いても無料にはならない。質問と生成の各トークンは全層で文書のキーへ注意し続け、文書のキャッシュは使われ続ける間GPUメモリを占有する。本論文のオンライン・コンテキスト蒸留は、この分業を崩す。

- **2026-12 · [Model Compression and Inference Acceleration for Large Language Models: A Survey](2026-2612.27335-model-compression-and-inference-acceleration-for-large-language-models-a.md)**  
  実装：[✓](https://github.com/MAC-AutoML/Awesome-LLM-Compression-and-Acceleration) ・ リポジトリ内被引用：0  
  モデル圧縮（5 系統）と推論高速化（4 系統＋配信基盤）を統一リクエスト遅延式（Eq. 1）で統合整理し、3 つの End-to-End 配信境界・6 粒度スキル保護・20 ペア相互作用行列・4 段階デプロイ指針を体系化したサーベイ。

- **2026-12 · [KVStripe: Load-Balanced Execution of Decode Attention in LLM Serving](2026-2612.20395-kvstripe-load-balanced-execution-of-decode-attention-in-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  デコードは、選ばれた全リクエストを1トークンずつ進める処理の繰り返しである。つまりバッチは、最も長い行がステップの遅延を決める間、注意の計算能力の大半を遊ばせている。標準的な対策は、長い履歴を範囲へ分割し、部分的な注意結果を正規化して合併することである。

- **2026-12 · [KV-Cheese: Proactive Learned KV Eviction for Long-Horizon Agents](2026-2612.22802-kv-cheese-proactive-learned-kv-eviction-for-long-horizon-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  アーキテクチャ側の圧縮や量子化はトークンあたりのKVの大きさを下げても、古い履歴を回収しなければキャッシュは軌跡の長さに比例して増え続ける。サービングでは、追い出したKVを再プリフィルなしで再利用可能な容量へ直接変えることで、弾力プール付きの無エビクション比較対象よりピークスループットを約40パーセント上げ、全量保持の約1.87倍に達した。

- **2026-12 · [Joint Routing and Reasoning-Budget Optimization for Heterogeneous LLM Services](2026-2612.25546-joint-routing-and-reasoning-budget-optimization-for-heterogeneous-llm-se.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  先入れ先出しで1件ずつ処理する構成では、長く考えた1件の後ろに並ぶ全員が待たされるため、予算の決め方は単独リクエストの精度対遅延では決まらない。本論文はこの2つを同時に最適化する枠組みを提案する。

- **2026-12 · [How Inference Changes LLMs from Black Box to White Box: Unified-Memory Prototyping, Zero-Patch vLLM and SGLang Plug-ins, and Cross-Engine Equivalence](2026-2612.33896-how-inference-changes-llms-from-black-box-to-white-box-unified-memory-pr.md)**  
  実装：[✓](https://github.com/ziozzang/livectl) ・ リポジトリ内被引用：0  
  残差流の 2 出口標準タップと内容識別 Salted-KV 隔離を軸に、mlxcel での統合メモリ試作と無改変 vLLM/SGLang プラグイン livectl の CUDA グラフ内誘導・無課税層ループを統合し、3 エンジン等価性（r=0.9998）と Lean 4 検証を完遂した。

- **2026-12 · [Hierarchical Adaptive Token Offloading for Device-Edge Collaborative LLM Inference with Speculative Decoding](2026-2612.34111-hierarchical-adaptive-token-offloading-for-device-edge-collaborative-llm.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  端末 SLM とエッジ LLM の協調投機推論向けに、負荷連動 P/D 配分・チャンク経路制御を行うタスク層と、仮想エネルギー管理・エントロピー打切り・パイプラインバッチ検証を行うトークン層を結合した HATO を提案し、高スループットと長期省電力達成（予算比 0.895）を示した。

- **2026-12 · [HeteroLLM: Efficient Deployment Framework for Fine-grained Disaggregated LLM Inference](2026-2612.15731-heterollm-efficient-deployment-framework-for-fine-grained-disaggregated-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長文脈のエージェント型ワークロードでは、疎なアテンション、検索拡張生成（RAG）、再帰型やハイブリッド型のモデルといったメモリ処理手法が中心になる。代表結果として、手作業デプロイと比べてコード行数を約3.5〜63倍削減し、FPGA段階の設計を50〜75%減らしながら、平均でさらに3%高速化した。

- **2026-12 · [EvoServe: Evolving LLM Inference Serving Systems through Recursive Self-Improvement](2026-2612.27311-evoserve-evolving-llm-inference-serving-systems-through-recursive-self-i.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  構成継承と実験証拠・失敗理由を蓄積する永続スキルを人間研究者の段階目標・採用審査と組み合わせた LLM 配信向け再帰的自己改善枠組み EvoServe を提案し、エンジニア手動最適化済みの SGLang 2 環境（122B-A10B on RTX PRO 5000 / 35B-A3B P/D 分離 on H20）からスループットを 1.88 倍（1.14→…

- **2026-12 · [EvoDP: Capacity- and Prefix-Aware Decode Rank Scheduling for Disaggregated LLM Serving](2026-2612.26085-evodp-capacity-and-prefix-aware-decode-rank-scheduling-for-disaggregated.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  プリフィルとデコードを分離するサービングでは、プロンプト処理と自己回帰生成が互いを止めない代わりに、プリフィル側で作ったKVキャッシュをデコード側へ転送する経路が性能を左右する。

- **2026-12 · [DStreamer: Acceptance-Aligned Diffusion Streaming for High-Throughput Serving and Online RLVR](2026-2612.04814-dstreamer-acceptance-aligned-diffusion-streaming-for-high-throughput-ser.md)**  
  実装：[✓](https://github.com/apple-aiml-research/ml-dStreamer) ・ リポジトリ内被引用：0  
  対象モデルのKVキャッシュを共有する単一パス並列ドラフト用アダプタを、拡散蒸留による初期化と、検証で生き残る接頭辞そのものを報酬にする強化学習で訓練し、別個のドラフト用KVキャッシュなしで高同時実行サービングとオンラインRLVRの両方を高速化した。

- **2026-12 · [DP-Prefix: Differentially Private Prefix Cache Sharing on LLM Serving Systems](2026-2612.23651-dp-prefix-differentially-private-prefix-cache-sharing-on-llm-serving-sys.md)**  
  実装：[✓](https://anonymous.4open.science/r/dp-prefix/) ・ リポジトリ内被引用：0  
  本論文のDP-Prefixは、共有キャッシュへ「どのプレフィックスを入れてよいか」を差分プライバシー（DP）の機構で決める。

- **2026-12 · [dLLMSlice: Elastic SM Partitioning and Layer-Preemptible Refresh for Diffusion LLM Serving](2026-2612.13541-dllmslice-elastic-sm-partitioning-and-layer-preemptible-refresh-for-diff.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  各出力ブロックの先頭では全コンテキストについてKVキャッシュを再計算する重いリフレッシュが走り、続くステップではキャッシュ済みの状態を使ってアクティブなブロックだけを処理する軽いリユースステップが続く。既存のdLLMサービングシステムは両フェーズを同じサービングイテレーションの中で時間共有する。

- **2026-12 · [DepthPivot: Moving the Prefill-Decode Boundary in LLM Serving](2026-2612.07221-depthpivot-moving-the-prefill-decode-boundary-in-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  プリフィル・デコード分離（Prefill-Decode disaggregation; PD分離）は、計算律速のプリフィルとメモリ律速のデコードを別々のGPUプールで実行し、長いプリフィルがデコードの次トークンを遅らせる干渉を断つ方式である。

- **2026-12 · [Dedicated Results Without Dedicated GPUs: Whole-GPU Sharing with Dresha](2026-2612.37091-dedicated-results-without-dedicated-gpus-whole-gpu-sharing-with-dresha.md)**  
  実装：[✓](https://github.com/myonie-git/PAOD) ・ リポジトリ内被引用：0  
  常駐推論や分散学習と正確な時間計測が必須の短時間カーネル試験を同一GPU上で無改造共有するため、ストリーム排出境界での瞬間移譲・予約メモリのインプレース貸借・外部目標連動スケジューリングを統合した共有基盤を提案し、専用機比誤差一％以内とサービス目標厳守・障害完全隔離を実証した。

- **2026-12 · [DeciTrain: Scheduling Decentralized LLM Training with Specialized Decision Models](2026-2612.28692-decitrain-scheduling-decentralized-llm-training-with-specialized-decisio.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  異種GPUと不均一ネットワークで構成される分散LLM学習クラスタ向けに、特化型決定モデル（Jev）を選択的に組み込んだスケジューラDeciTrainを提案した論文。

- **2026-12 · [DASH: Drafting from Activations and State of Hybrids](2026-2612.38234-dash-drafting-from-activations-and-state-of-hybrids.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GDNと全注意のハイブリッド型LLMに対し、ターゲットの4層のGDN再帰状態を直接読み出しつつ重み共有2パス・低ランク補正・棄却位置隠れ状態の繰越・16ノード木検証を統合したブロックドラフタDASHにより、Qwen3.8-27Bで公開DFlash2比1.62倍の平均7.07トークン受理と実機高速化を達成した。

- **2026-12 · [CP-KV Sharding: Breaking the KV Capacity Wall in Context Parallelism for Long-Context LLM Serving](2026-2612.26616-cp-kv-sharding-breaking-the-kv-capacity-wall-in-context-parallelism-for-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  対象モデルGLM-5.3は78層のうち21層に索引付け層を持ち、上位2048件だけへ注意する設計でも、索引スコアの計算は文脈長の二乗で増える。クエリトークンを複数GPUへ分けるコンテキスト並列はこの重複計算を解き、128K文脈のプリフィルを純粋なテンソル並列比で2.26倍速くする。

- **2026-12 · [CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving](2026-2612.33453-coordflow-taming-pcie-contention-collapse-via-time-shared-link-schedulin.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  PCIeマルチGPU環境で並列集団通信（D2D）とオフロード転送（H2D/D2H）の衝突が引き起こす帯域劣化・飢餓（競合崩壊）を解明し、BvN無競合ラウンド分解・排他ゲート・適応チャンク先取り・Zero-Idle DMAパイプラインを統合した時分割PCIeスケジューラCoordFlowをvLLM/SGLangへ実装し…

- **2026-12 · [ConServe: Decoupled Prefill-Decode Power Management as Load-Adaptive Orchestrator for High Throughput LLM Serving](2026-2612.21567-conserve-decoupled-prefill-decode-power-management-as-load-adaptive-orch.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  PD分離サービングのメモリ帯域律速なデコード側電力だけを、適合予測による分布無仮定の生成長区間・余裕度認識2段スケジューラCLASP・機会制約MPCでSLO保証付き動的制御するConServeにより、Llama-3-8Bで総電力量21.7%削減とSLO達成率98.8%を両立した。

- **2026-12 · [Closed-Book Thinking: Cutting the Decoding Cost of Long-Context Reasoning with Notes](2026-2612.28085-closed-book-thinking-cutting-the-decoding-cost-of-long-context-reasoning.md)**  
  実装：[✓](https://github.com/TiezMind/Closed-Book-Thinking) ・ リポジトリ内被引用：0  
  プリフィルで文書をKVキャッシュへ入れた後、デコードで生成する全トークンが、その文書全体を注意機構で読み直す。論文の費用モデルでは、通常の思考モードは非思考の生成に対してモデル化デコード時間が3.32倍から3.83倍になる。

- **2026-12 · [Characterizing Communication in Distributed Large Language Model Inference](2026-2612.27520-characterizing-communication-in-distributed-large-language-model-inferen.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  集約型とプリフィル・デコード分離型の大型混合エキスパート推論をA100・B200上で実測し、プリフィルが集合通信バイト数を、デコードが呼び出し回数を支配すること、並列化で呼び出しだけが2.28倍に増え得ること、KVキャッシュ転送ではバイト数とコピー回数が逆転し得ることを示した通信特性解析。

- **2026-12 · [Characterizing and Optimizing LLM Serving on Chiplet GPUs](2026-2612.39729-characterizing-and-optimizing-llm-serving-on-chiplet-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  チップレットGPU（8×MI300X）上で計算・通信重複を阻害するXCD間同期増幅・共有IODのPull輻輳・Odd/Evenポート非対称・XCD内私用L2未分離の4原因を解明し、Push型0-CU SDMA・非計算MECパイプ隔離＋イベント統合・Odd物理配置をvLLM分離PDへ適用して最大5.08倍加速と235Bクラッシュ解消を実現した。

- **2026-12 · [CENT$: Cost-Efficient Token Serving at Scale](2026-2612.07902-cent-cost-efficient-token-serving-at-scale.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  CXLハイブリッドメモリの内蔵DRAMを、接頭辞取得と転送完了に連動したステージング空間として管理し、テラバイト級の共有KVプールを小さなDRAMで賄う、費用効率を狙った遠隔KVキャッシュ基盤。

- **2026-12 · [CAR-KV: Conditional Visual KV Incremental Delivery for Disaggregated Edge VLM Serving](2026-2612.01105-car-kv-conditional-visual-kv-incremental-delivery-for-disaggregated-edge.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  視覚KVの重なりを、残した集合を条件にした再構成利得で毎回測り直して選び、同じ画像への次の質問では不足分だけを送ることで、狭いエッジ回線での転送とデコード側メモリを同時に減らす。

- **2026-12 · [Cadence: Regulating the Speculation Externality in LLM Serving](2026-2612.04294-cadence-regulating-the-speculation-externality-in-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  連続バッチ投機デコーディングの遅延外部性をARステップ比遅延元帳と単一許容ステップ時間上限で制御し、高負荷時のスループット1.26倍増とリクエスト退行率0.53%以下を両立するステップ毎コントローラ。

- **2026-12 · [BOLT-KV: Rethinking KV Movement in Confidential LLM Serving](2026-2612.22447-bolt-kv-rethinking-kv-movement-in-confidential-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  あるリクエストのキャッシュが退避・復元のために背景で動いている間も、他のリクエストは次の出力を得るための小さなCPU-GPU転送に依存してデコードを続ける。

- **2026-12 · [BLoCS-GDN: Block-Level Streaming and Cooperative Scheduling for Efficient Gated DeltaNet](2026-2612.27978-blocs-gdn-block-level-streaming-and-cooperative-scheduling-for-efficient.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ゲーテッド・デルタネット（Gated DeltaNet; GDN）は、履歴情報を固定サイズの再帰状態へ圧縮しながらトークンごとに状態を書き換える線形注意である。

- **2026-12 · [BigRabbit: Concurrent Local MoE Serving with Dynamic Right-Sized Batching](2026-2612.22935-bigrabbit-concurrent-local-moe-serving-with-dynamic-right-sized-batching.md)**  
  実装：[✓](https://github.com/ProjectDMX/BigRabbit) ・ リポジトリ内被引用：0  
  ところがMoEの重みはGPUメモリに収まらない。そこで全重みはホストメモリに置き、GPUには頻繁に使われるエキスパートだけをキャッシュするオフロードが採られる。実測では最適バッチサイズはモデルとGPUによって2から48まで広がり、文脈が1Kから30Kへ伸びると2〜4倍小さくなり、外し方次第で過小は最大6.3倍、過大は最大3.0倍の損失になる。

- **2026-11 · [ZeroGR: Filtering-First Constrained Decoding for Generative Recommendation](2026-2611.04715-zerogr-filtering-first-constrained-decoding-for-generative-recommendatio.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  生成推薦の制約付きデコードで、スコアリングより先に有効性フィルタリングを行う順序逆転を中核とするシステムZeroGR。ステップスライス型索引、共有スロット実行、ハイブリッド射影により、パイプライン遅延を最大9.9倍高速化し、GPU索引メモリを最大74.5%削減、索引再構築は278倍高速になった。

- **2026-11 · [ZenMargin: Margin-Refined Two-Limb FP4 Attention for Long-Context Language Models](2026-2611.39144-zenmargin-margin-refined-two-limb-fp4-attention-for-long-context-languag.md)**  
  実装：[✓](https://github.com/wrencanfly/ZenMargin) ・ リポジトリ内被引用：0  
  FP16予備なしでFP4注意を長文脈で成立させるZenMargin。共有スケールの2肢NVFP4とマージンゲートによる選択的精緻化で、RTX 5090でFA2の4.0〜4.4倍、KVメモリ44%減、BF16同等精度を両立した。

- **2026-11 · [When Does Decomposition Help? Empirical Study on Workload-Architecture Affinity in LLM Inference Serving](2026-2611.29104-when-does-decomposition-help-empirical-study-on-workload-architecture-af.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ハードウェアとモデルと到着条件を固定して5つのサービング構成だけを変える150条件の統制実験で、レプリカはデコード寄り、パイプラインはプリフィル寄りの負荷に相性が良いことと、静的な相分離は崩壊し得ることを示した実証研究。

- **2026-11 · [UMLoad: Fast On-Demand Model Loading on Unified Memory Architecture](2026-2611.04253-umload-fast-on-demand-model-loading-on-unified-memory-architecture.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  統合メモリで重みの複写を所有権移転と要求時再構成で消し、実行時割当てのゼロ化を図形処理側でパイプライン化する駆動層の仕組みで、三基盤の平均読み込み時間を素の方式より最大七一・九パーセント、重ね合わせ型より最大六二・七パーセント短縮し、振り分けの応答も約半分にした実測を報告した。

- **2026-11 · [ToolSched: Resource-Efficient Tool Scheduling for Shared-Host LLM Agents](2026-2611.05269-toolsched-resource-efficient-tool-scheduling-for-shared-host-llm-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  共有ホスト上の複数LLMエージェントのシェルコマンドを、MCPインターフェースに埋め込んだ資源モデルと見積もりヒントでスケジューリングするToolSched。予測補正とチェックポイント回復を備え、Terminal Benchで資源利用率148.4%・コマンドスループット29.4%の改善と、全タスク完了（無スケジューリングは85.33%）を達成した。

- **2026-11 · [TideCache: Efficient Hybrid LLM Serving with Transparent Cache Management and Layer-Wise Streaming](2026-2611.26619-tidecache-efficient-hybrid-llm-serving-with-transparent-cache-management.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ハイブリッドモデルのキャッシュ配分を仮想アドレス固定のまま物理ページ移動で動的に変え、有界状態層の計算中に全体注意層のKVを層単位で先読みすることで、TideCacheはHiCache付きSGLang比でエージェントのターン完了数を最大2.04倍にし、P50トークン当たり遅延を20から59パーセント減らした。

- **2026-11 · [SURMA: Efficient Fine-Grained Communication Offload for SuperPOD](2026-2611.21274-surma-efficient-fine-grained-communication-offload-for-superpod.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GPUダイ上の通信オフロードエンジン。共有送信キュー、接続共有と独立完了、多経路順序の3機構で、576B級の細粒度転送でもSMを占有せず帯域を飽和させる。面積0.5%未満で推論を最大1.26倍高速化。

- **2026-11 · [Semantic Caches for LLM Web Services Leave Their Error Budget Unspent](2026-2611.02498-semantic-caches-for-llm-web-services-leave-their-error-budget-unspent.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エントリ別セマンティックキャッシュが許容誤答予算の12〜55%しか使えず再利用機会を逃していた問題に対し、言い換えクラスタ間のリスク共有・48ビンのプール閾値制御・無料ラベルとマルチンゲール誤答台帳を組み合わせたサープラスを提案し、全15評価条件で予算を厳守しつつvCache比40%増のヒット率とvLLM高負荷時平均遅延31.59%削減を達成した。

- **2026-11 · [Scalable Placement for Disaggregated LLM Serving on Heterogeneous Edge Fleets](2026-2611.32881-scalable-placement-for-disaggregated-llm-serving-on-heterogeneous-edge-f.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  異種エッジデバイス群への分離型LLM配置を、混雑を分離した待ち行列目的と優越削減と注水型層分割で厳密に解く計画器で、30台規模で最適配置を441ミリ秒に得て、実機でも既存目的より最大2.44倍短い最悪待ち時間の配置を選んだ研究。

- **2026-11 · [Placing LLM Lookup Tables by Per-Layer Prefetch Deadlines](2026-2611.13413-placing-llm-lookup-tables-by-per-layer-prefetch-deadlines.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LLMのルックアップテーブル配置を層ごとのプリフェッチ期限で決める研究。DeepSeek-V4.1のEngramでは層14（窓9.3ms）はNVMe無キャッシュ可、層1（窓0.3ms）は高速階層かキャッシュが必要。

- **2026-11 · [PipeAxes: Decoupling Compute and Communication Granularities for Pipeline-Parallel LLM Serving](2026-2611.34615-pipeaxes-decoupling-compute-and-communication-granularities-for-pipeline.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  パイプライン並列のプリフィルを層スライス化し、活性値をHadamard-INT4で圧縮して行グループ単位で送ることで計算と通信の粒度を分離し、4ステージMoEでSLO内処理率をRevisit-PPの23.3倍、短いリクエストのp95 TTFTを129.8秒から512ミリ秒へ改善した。

- **2026-11 · [Multi-Turn Semantic Caching for Low-Cost LLM Serving](2026-2611.01077-multi-turn-semantic-caching-for-low-cost-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  複数ターン意味キャッシュの学習枠組み。再利用リスクを判定フィードバックから学び、回避できる生成コストと不適切再利用の価格でキャッシュ対象の会話状態を選ぶ。オフライン法とオンライン法（ほぼ√Nリグレット）で全予算で先行手法より低損失となり、生成コストの35〜41%を安全に回避した。

- **2026-11 · [ModelLess: A Serverless System for Multi-Tier LLM Inference on Shared GPUs](2026-2611.32634-modelless-a-serverless-system-for-multi-tier-llm-inference-on-shared-gpu.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  製品別に占有されたGPUの遊休を、重みをホストメモリに残す秒単位のスリープと階層別の退避セマンティクスで他階層へ貸すサーバーレス推論基盤で、1,100枚のトレース再演でGPU時間の約38%が貸出可能、一時停止方式が再キューより借り手トークンを保持サンプルあたり22%増やした。

- **2026-11 · [Making Preemption Productive in Long-Output LLM Serving](2026-2611.20106-making-preemption-productive-in-long-output-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長出力で追い出されたリクエストのKVをCPUへ正確な大きさで保存し、停止年齢で必ず復帰させて新規出力を保護することで、数分に及ぶ無界の停止を五十秒未満の有界な停止へ変え、尾の遅延と処理量を同時に改善する。

- **2026-11 · [KVGuard: A KV Cache Safety Checker for LLM Serving Systems](2026-2611.06138-kvguard-a-kv-cache-safety-checker-for-llm-serving-systems.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  PagedAttention基盤の物理KVブロックごとに権限と初期化状態を追跡する軽量シャドウブロックおよび5段階検査を備えたサニタイザKVGuardを提案し、vLLM/SGLangで既知29件＋未知8件のバグを偽陽性ゼロ・メモリ増0.11%以下で検出した。

- **2026-11 · [KEEP: Dynamic Expert Sparsification for Mixture-of-Experts Models](2026-2611.36547-keep-dynamic-expert-sparsification-for-mixture-of-experts-models.md)**  
  実装：[✓](https://github.com/IST-DASLab/keep-engine) ・ リポジトリ内被引用：0  
  プリフィルのルーティングから線形予測器でデコード用エキスパート集合をリクエストごとに選び、GPU／ホスト／ディスク階層へ配置する動的スパース化KEEP。静的剪定が崩れる50%の壁を超え、75%スパース化でも精度の90〜97%を保持し、デコードスループットは最大3倍。

- **2026-11 · [Isonomy: Isolating Every Request from Timing Side Channels at Nearly Full-Sharing Throughput in Multi-Instance LLM Prefill](2026-2611.27596-isonomy-isolating-every-request-from-timing-side-channels-at-nearly-full.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  接頭辞キャッシュのヒットが最初のトークンの到着時刻から漏れる問題に対し、キャッシュ自体は全体で共有したまま、共有グループ外のヒットだけを予測ゲートと仮想リクエスト実行の2方式で隠し、リクエスト単位の隔離でも無防備な共有の0.98のスループットを保つプリフィル防御。

- **2026-11 · [Intent-Aware Caching for Efficient LLM Serving](2026-2611.09715-intent-aware-caching-for-efficient-llm-serving.md)**  
  実装：[✓](https://github.com/hasanar1f/intent-aware-caching) ・ リポジトリ内被引用：0  
  会話の意図とターンごとに再利用統計（継続確率とターン間遅延の分布）を直近ログから推定し、サイズ考慮型オラクルの優先順位をオンラインで模倣する接頭辞キャッシュの追い出し方針。ShareChatでヒット率34.6%（LRU 12.2%、LPC 18.8%）、TTFTを最大46%削減した。

- **2026-11 · [eFAIR: Fair LLM Serving under Hourly Electricity Commitments](2026-2611.24119-efair-fair-llm-serving-under-hourly-electricity-commitments.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  1時間単位の電力約束の下で、待ち時間を含む実績を希望水準で正規化したスループットの低いリクエストから優先する辞書式の公平化を、振り分けと電力予約とGPU周波数の連動で実現し、下位側の正規化スループットを約3割改善しながら電力約束の偏差を0.26パーセント未満に抑えたサービング方式。

- **2026-11 · [Decode Token Parallelism: Memory-Efficient Distributed Attention Parallelism for Scalable LLM Decoding](2026-2611.13293-decode-token-parallelism-memory-efficient-distributed-attention-parallel.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模LLMデコードにおける「密層は単一NVLink内でバッチ償却可能・アテンションとKVはリクエスト毎に拡大」という非対称性に着目し、モデルの単一コピーをノード単位の層ブロックに分散しつつ各ノードがローカルKVのみを参照して自リクエストのアテンションを完結させるデコード・トークン並列（TKNP）を提案し…

- **2026-11 · [CHARM+: Cross-Hardware Attention with Re-Merge Multistream Mechanism](2026-2611.05906-charm-cross-hardware-attention-with-re-merge-multistream-mechanism.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Ring-注意機構の逐次通信を対数段のマージ型通信へ組み替え、クエリとKVの通信の並列化と、ハードウェアをまたぐ通信の分離で、隠せない通信時間を削る分散注意。NVLinkの複数ノード構成で逆方向最大4.3倍。

- **2026-11 · [Cap-and-Track: Optimizing LLM Inference Request Dispatch Across Shifting Capacity](2026-2611.24891-cap-and-track-optimizing-llm-inference-request-dispatch-across-shifting-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  飽和点での速やかな拒否（Cap）と拒否率だけを頼りにレートを追随させる制御（Track）、実行系の外の耐久性優先度キューを組み合わせ、固定レートの再調整なしに変動容量へ追随して分類器を43パーセント少ないH100で処理したMetaの大規模非同期LLM推論の設計。

- **2026-11 · [Beyond Query Similarity: Safety-Conditioned Cache Routing for LLM Response Reuse](2026-2611.10418-beyond-query-similarity-safety-conditioned-cache-routing-for-llm-respons.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  意味的応答キャッシュの再利用可否を、クエリ類似度ではなく応答側の安全性条件の充足で決めるSafeCache。条件単位の不一致リスク、明示的矛盾の独立ガード、照合不確実性を使い、直接再利用・選択的検証・再生成へ振り分ける較正済みルーティングで、誤ヒット率0.417%と安全ヒット率40.854%を両立し、攻撃ストレスでも危険な再利用は0%だった。

- **2026-11 · [Barter: Trading KV Retention for Workflow Progress in Tool-Interleaved LLM Serving](2026-2611.36233-barter-trading-kv-retention-for-workflow-progress-in-tool-interleaved-ll.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  受け入れとKV回収を共通の価値モデルで共同決定し、進捗の利益と再プリフィルの費用を交換として比較することで、Continuumに対しP90のジョブ完了時間をツール待ち条件の広い範囲で3.8〜19.5%短縮したツール交互型サービングの研究。

- **2026-11 · [ARoute: Task-Aligned Batch and Streaming Model Routing](2026-2611.13209-aroute-task-aligned-batch-and-streaming-model-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  タスクごとの50件のペア記録から「強モデルだけが正しい確率」と両モデルのコストを学習し、その比で生成前に振り分けるルータ。同コストで全15設定の精度首位、ストリーミング版は支出クォータの有限標本保証付き。カスケードより最大2.8倍速くバッチを終える。

- **2026-11 · [Analytical Modeling and Optimal GPU Provisioning for Disaggregated LLM Inference](2026-2611.28760-analytical-modeling-and-optimal-gpu-provisioning-for-disaggregated-llm-i.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分離推論のプリフィル・デコード間GPU配分を、タイル単位の解析的容量モデルと釣り合いの閉形式、整数探索でプロファイルなしに求め、H100で容量誤差3.5%・ステップ時間誤差約9%を達成し全配分の実測6条件全てで最適配分を選んだプロビジョニング手法。

- **2026-11 · [AegisKV: Runtime Headroom Control for Online LLM Serving via Adaptive Attention Offloading](2026-a945caef7200-aegiskv-runtime-headroom-control-for-online-llm-serving-via-adaptive-att.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  補助GPUへの注意オフロードを常時全量ではなく、両GPUのKV圧力を見るフィードバック制御で必要な分だけ有効化し、実行時のKVヘッドルームを保つvLLM統合システム。静的全オフロードの過剰・不足の両方の失敗を避け、正規化遅延をベースライン比最大1.23倍改善、コスト効率も向上させた。

- **2026-10 · [Unlocking Structured Pruning for Reasoning Language Models via Attention-Preserving MLP Trimming](2026-2610.19121-unlocking-structured-pruning-for-reasoning-language-models-via-attention.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  推論型言語モデル（Reasoning Language モデル; RLM）は、数学やプログラミング問題を解くために長い思考過程（Chain-of-Thought; CoT）を生成する。重みを構造的に枝刈り（Structured Pruning）すると、行列の幅や層数が減るため、特殊な疎行列カーネルがなくても演算量とメモリ量を削減できる。

- **2026-10 · [TokenRouter: Efficient Serving System for Token-Level LLM Routing](2026-2610.12242-tokenrouter-efficient-serving-system-for-token-level-llm-routing.md)**  
  実装：[✓](https://github.com/thu-nics/TokenRouter) ・ リポジトリ内被引用：0  
  トークン単位ルーティングを、リクエスト中心のroute-send-receive記述とモデル中心の非同期サブサーバー実行に分離し、引き継ぎ再開と遅延バッチングで同期待ちと参加遅延を消すサービングシステム。

- **2026-10 · [Stable Token-level Scheduling for Serverless LLM Inference](2026-2610.17689-stable-token-level-scheduling-for-serverless-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  トークン間遅延の実測値を混雑信号として毎デコードステップでフィードバックし、残り出力トークン総量の上限であるトークンウィンドウを開閉して新規リクエストの受け入れをトークン単位で制御する、サーバーレス推論向けスケジューラ。

- **2026-10 · [Spectral Weight Decay: Inducing Low-Rank Structure in Neural Network Weights](2026-2610.11730-spectral-weight-decay-inducing-low-rank-structure-in-neural-network-weig.md)**  
  実装：[✓](https://github.com/brain-lab-research/SpectralWD) ・ リポジトリ内被引用：0  
  核ノルム正則化に基づく post-step 分離型減衰 Spectral 重み Decay（Newton-Schulz 極因子近似）で事前学習 LLMs の有効ランクを大幅低下させ、SVD-LLM 圧縮で 500M モデル 1.89 倍圧縮・バッチ 256 GPU 推論 1.18 倍高速化を達成した。

- **2026-10 · [Scute: Exact Batched Serving for PEFT Adapters Beyond LoRA](2026-2611.01089-scute-exact-batched-serving-for-peft-adapters-beyond-lora.md)**  
  実装：[✓](https://github.com/ThomasWalker1/Scute-deploy) ・ リポジトリ内被引用：0  
  LoRA、DoRA、(IA)3、SSF、VeRA、OFTを6スロットの正規形で統一し、畳み込めるスロットは読み込み時に消し、残るスロットはバイトモデルで費用を見積もる3経路で処理することで、変換の精度損とメモリ損なしに5手法のアダプタをvLLMの1バッチで厳密に提供できるようにしたサービング系。

- **2026-10 · [RTP-LLM: Building an Evolvable and Reliable LLM Inference Engine at Alibaba Scale](2026-2611.00967-rtp-llm-building-an-evolvable-and-reliable-llm-inference-engine-at-aliba.md)**  
  実装：[✓](https://github.com/alibaba/rtp-llm) ・ リポジトリ内被引用：0  
  モデル実行（Python/PyTorch）とサービング制御（共有C++ランタイム）を明示的インターフェースで分離し、新モデル対応の変更をモデル層へ局所化することで、約100モデル・日次数百兆トークンの本番運用と継続的進化を両立させたAlibabaの推論エンジンRTP-LLMの設計・運用報告。

- **2026-10 · [Request-Adaptive Execution for Efficient Hybrid LLM Inference](2026-2610.37432-request-adaptive-execution-for-efficient-hybrid-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  注意層と状態空間モデルの層の配置をリクエストごとにプリフィルで決めて固定し、分割統合のバッチ処理と層履歴まで見る文脈キャッシュで効率的に捌く共同設計で、品質指標18件中13件で最良となりスループットはvLLM比で最大3.87倍になった。

- **2026-10 · [Quota-Based Aging for Prediction-Guided Scheduling in LLM Serving](2026-2610.17795-quota-based-aging-for-prediction-guided-scheduling-in-llm-serving.md)**  
  実装：[✓](https://github.com/Julianjiuxi/qba-llm-serving) ・ リポジトリ内被引用：0  
  短優先の受付に、短い受付を一定数こなすごとに滞留した長いリクエストを1件だけ昇格させる割当と昇格権の保持を組み合わせ、平均遅延の利得を保ちながら長いリクエストの尾部膨張を抑えるスケジューリング方針。

- **2026-10 · [Purlin: Separating Orchestration from the Datapath of Collectives](2026-2609.36954-purlin-separating-orchestration-from-the-datapath-of-collectives.md)**  
  実装：[✓](https://github.com/purlin-project/purlin) ・ リポジトリ内被引用：0  
  集団通信をレイアウトによる意味の指定、仕様から協調を導く調整手続きSNAC、コピーとリダクションだけを担うハードウェア固有のAtomへ分離し、調整を再利用したまま転送機構を世代ごとに差し替えられる通信基盤。

- **2026-10 · [PhaseGate: Phase-Aware CPU Retrieval Scheduling for On-Device LLMs on Unified Memory](2026-2610.04537-phasegate-phase-aware-cpu-retrieval-scheduling-for-on-device-llms-on-uni.md)**  
  実装：[✓](https://github.com/SeoyoonYum/PhaseGate) ・ リポジトリ内被引用：0  
  統合メモリ上でデコードが検索の干渉に弱いことを測り、プリフィルとデコードでCPU検索の同時実行上限を切り替えることで、遅延を守りながら検索処理量を2倍にした受付制御の研究。

- **2026-10 · [PairSight: Characterizing and Predicting Operator-Level Interference in GPU Sharing for DNN Inference](2026-2610.23086-pairsight-characterizing-and-predicting-operator-level-interference-in-g.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  SM空間分割によるGPU共有時の干渉正体が共有L2キャッシュおよびDRAMメモリ経路の総帯域競合にあることを73万件超の計測から解明し、演算子ペア相互作用予測と実行ウィンドウ合成によりLLMを含む6モデルで高優先度側MAPE 4.3%・低優先度側2.4%の高精度遅延予測を実現したペアサイトを提案した。

- **2026-10 · [Native Dual Pools or Shared Paging? Memory Organization for Concurrent Hybrid LLM Serving](2026-2610.15755-native-dual-pools-or-shared-paging-memory-organization-for-concurrent-hy.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ハイブリッドモデルの再帰チェックポイント内部をページ化し畳み込み状態を詰め込む共有プール改良と、種別別ネイティブプールの二択を実機で比較し、改良段の利得と、優劣が予算・負荷・受付方針で反転する条件を測定した研究。

- **2026-10 · [LIRQuant: An Efficient Locally Isolated Rotation Quantization Method for Large Language Models](2026-2610.25675-lirquant-an-efficient-locally-isolated-rotation-quantization-method-for-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  チャネルごとの量子化感度の不均一さに着目し、感度の高い部分だけに学習可能回転、残りに固定のアダマール変換を当てる分離型の量子化で、全4ビット条件の精度首位と、較正25分・20.3ギガバイトという最小の較正費用を両立した。

- **2026-10 · [LEAP: Efficient LLM Inference Scheduling with Generalizable Length Prediction](2026-2610.41359-leap-efficient-llm-inference-scheduling-with-generalizable-length-predic.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  提供モデルの入力処理の隠れ状態一層分を線形読み出しで長さ予測に再利用し完了要求で再帰最小二乗適応する軽い予測で、トークンあたり遅延を予測器群より十五点九から四十点八パーセント減らし処理能力も一点九パーセント上げたと報告した。

- **2026-10 · [Koi: Evidence-Guided, Self-Calibrating Planning for Multi-Cloud, Heterogeneous LLM Inference Fleets](2026-2610.24355-koi-evidence-guided-self-calibrating-planning-for-multi-cloud-heterogene.md)**  
  実装：[✓](https://github.com/Tandemn-Labs/tandemn-koi) ・ リポジトリ内被引用：0  
  因果の図の上で言語モデルが配置候補と仮説を提案し、決定的な予測と採点が全体計画を選び、実配置の証拠で確信度を更新し続けることで、異種混在の推論基盤で有効スループットを実機1.18倍にし費用を2割減らす計画方式。

- **2026-10 · [InferSlice: A Reference Architecture for SLO-driven LLM Inference over a Telco Wide-Area Network](2026-2610.32638-inferslice-a-reference-architecture-for-slo-driven-llm-inference-over-a-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  通信事業者の広域網でSLO駆動の推論を行う参照アーキテクチャを実テストベッドで評価し、階層差別化の成立と、並列・分離の届く範囲が通信の形で決まることを示した研究。

- **2026-10 · [From Generation to Scoring: Scaling LLM-Based Semantic Labeling at LinkedIn](2026-2610.36383-from-generation-to-scoring-scaling-llm-based-semantic-labeling-at-linked.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  独立なはずのラベル判定を回答リスト生成から切り離し、候補ごとのスコアをプリフィルのみで読み出す定式化と、共有文脈を保ったまま候補を隔離するMIS実行で、順序不変性とスループットを同時に得た本番ラベラーの作り替え。

- **2026-10 · [FluidPD: In-Place Elasticity for SLO-Aware Prefill-Decode Disaggregated LLM Serving](2026-2610.06917-fluidpd-in-place-elasticity-for-slo-aware-prefill-decode-disaggregated-l.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分離型サービングのプリフィル／デコード容量比を、デコード側へのトークン横取りと実行中ワーカーの役割切替でその場で動かし、追加GPUなしにSLO達成率を最大94.6ポイント改善する手法。

- **2026-10 · [FlowMaker: From Tasks to Cost-Efficient Generative AI Workflow Deployments](2026-2610.24861-flowmaker-from-tasks-to-cost-efficient-generative-ai-workflow-deployment.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ワークフロー構造、モデル割当て、配置構成とモデル再利用を、現在のクラスタ状態に基づいてタスク配置時に一体で選ぶ提供システム。制約の評価順序を使った段階的剪定で列挙なしに探索し、有効スループットとコストを大きく改善した研究。

- **2026-10 · [FidelityQ: Preserving Predictive Fidelity in Ultra-Low-Bit Language Model Quantization](2026-2610.14934-fidelityq-preserving-predictive-fidelity-in-ultra-low-bit-language-model.md)**  
  実装：[✓](https://github.com/AI-Efficiency/FidelityQ) ・ リポジトリ内被引用：0  
  鏡像型の四水準を二つの符号基底へ分解する解析符号化と、予測の乖離が大きい系列へ較正を集中させる仕組みで、2ビットのスカラー量子化でも予測の忠実さを保ち最良水準のパープレキシティを得る量子化。

- **2026-10 · [Experts Exhibit Structured Redundancy: Structure-Preserving Expert Pruning for Sparse Mixture-of-Experts Large Language Models](2026-2610.41236-experts-exhibit-structured-redundancy-structure-preserving-expert-prunin.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  専門家出力の実効次元と分布モード数が総数より小さい冗長性を測り、部分空間を保つ射影エネルギー最大化と分布を保つ被覆誤差最小化の二つの貪欲選択で専門家を削ると、保持率七十五パーセントの数学推論で従来最良を三点五ポイント上回り未圧縮との差が一点三ポイントにとどまったと報告した。

- **2026-10 · [Exact Memory-Time Optimization for Prefix-Cached Language Model Serving](2026-2610.02766-exact-memory-time-optimization-for-prefix-cached-language-model-serving.md)**  
  実装：[✓](https://github.com/shi1720/prefix-certificate-retention) ・ リポジトリ内被引用：0  
  後段ブロックの再利用が前段プリフィックスの残存を前提とする依存をヒット証明の閉包問題として最小カットで厳密に解き、タイムアウト保持方針の最適値と、より単純な順序付き方針との差を証明付きで certify する保持最適化モデル。

- **2026-10 · [Exact Makespan Bounds and the GPipe Homogeneity Bias for Heterogeneous LLM Inference Pipelines](2026-2610.21815-exact-makespan-bounds-and-the-gpipe-homogeneity-bias-for-heterogeneous-l.md)**  
  実装：[✓](https://github.com/ytidb6688/heteropipe) ・ リポジトリ内被引用：0  
  異種GPU推論パイプラインのメイクスパンを3つの通信体制で厳密に閉形式化し、GPipe同種式の誤差がマイクロバッチ数によらない定数の偏りであることと、通信がスループット律速へ転じる条件を明らかにしたスケジューリング理論。

- **2026-10 · [EdgePace: Deadline- and Freshness-Aware LLM Scheduling on Unified-Memory Platforms](2026-2610.37307-edgepace-deadline-and-freshness-aware-llm-scheduling-on-unified-memory-p.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  統合メモリ上の帯域競合からフォアグラウンドの締切を守るため、推論をサブレイヤー単位で止められるようにし、メモリ需要とストールの監視と鮮度制約で提出を制御するランタイムで、締切超過を最大96.1パーセント減らしつつスループットの大半を保つ。

- **2026-10 · [ECO: Energy-Oriented Configuration Optimization for Attention–FFN Disaggregated LLM Serving](2026-2610.08373-eco-energy-oriented-configuration-optimization-for-attention-ffn-disaggr.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分離サービングの配置構造と周波数などを、段階モデルのエネルギー事前分布とガウス過程補正による費用考慮つきベイズ最適化で共同探索し、少ない実測で低エネルギー構成を見つける方式。

- **2026-10 · [DySCo: Dynamic Sharding for Collaborative Edge–Cloud LLM Inference with Depth-Synchronized Batching](2026-2610.08268-dysco-dynamic-sharding-for-collaborative-edge-cloud-llm-inference-with-d.md)**  
  実装：[✓](https://github.com/Large-scale-Sustainable-Computing-LSC/dysco-artifact) ・ リポジトリ内被引用：0  
  エッジとクラウドの層分割協調推論で、常駐した重みから任意の層範囲を実行する実行器と、異なる分割点のセッションを最深点までそろえて共通後半をバッチ化する調度を備えた実行基盤。空白によるクラウド側の遅れも実測で示す。

- **2026-10 · [DuoRate: Two-Rate Per-Expert Precision Allocation for Mixture-of-Experts Serving](2026-2610.13328-duorate-two-rate-per-expert-precision-allocation-for-mixture-of-experts-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MoEの精度コストを保存レートと読解レートへ分け、1つの接頭辞可読ストリームからワークロードごとに読み幅をラグランジュ配分で選ぶことで、単一の配備物のままデコード転送量を最適化する手法。

- **2026-10 · [DolphinRouting: Cluster-Level Binary Routing for Disaggregated LLM Inference Serving](2026-2610.40292-dolphinrouting-cluster-level-binary-routing-for-disaggregated-llm-infere.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分離提供の経路選択を、生の入力長と両側のキャッシュ調整後の入力長と出力長で分けたクラスタごとの二値表として目標達成率から学び、混合負荷と実データで長さ条件の振り分けより尾の遅延を最大で約一割改善したと報告した。

- **2026-10 · [CRISP: Co-designing Pruning and Scheduling for Efficient MoE Inference on Edge Servers](2026-2610.37442-crisp-co-designing-pruning-and-scheduling-for-efficient-moe-inference-on.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  組合せの頻度と専門家の役割で実行幅を変える枝刈りと、幅の不均一を入出力の重なりに使うスケジューリングを共同設計し、縁端の混合専門家推論で同一メモリ予算の下で最大2.1倍のスループットと3.6パーセント以内の精度低下を両立した。

- **2026-10 · [CEMA-Router: Infrastructure-Aware Batch Routing for LLM Inference in Cloud-Edge Systems](2026-2610.26171-cema-router-infrastructure-aware-batch-routing-for-llm-inference-in-clou.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  クラウド・エッジのLLM推論で、品質・費用・エネルギー・完了時刻を1つの目的関数にしてバッチ単位で行き先を決めるCEMA-Routerを提案する方式。実機6ノードでUniRoute比で目的関数が最大86%下がり、エネルギーは最大33.8%、完了時刻は最大30.1%短くなった一方、品質損失と判断時間は増えた。

- **2026-10 · [Capacity Planning for Resource-Constrained Clinical LLM Serving](2026-2611.01152-capacity-planning-for-resource-constrained-clinical-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  固定GPU予算の臨床LLM提供では、振り分け規則より艦隊構成（小さいモデルと大きいモデルの台数配分）が遅延と長文脈カバレッジを決めることを、4基のA100での24構成の実測で示した容量計画研究。大1台構成のボトルネックには容量認識型の昇格抑制が効き、平均遅延を11〜13%下げた。

- **2026-10 · [Batch-Paced: Fixed-Budget Batch Decoding in Discrete Diffusion Language Models](2026-2610.17917-batch-paced-fixed-budget-batch-decoding-in-discrete-diffusion-language-m.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  拡散言語モデルのバッチデコードで、マスク位置の信頼度をバッチ全体で順位付けして確定位置を選び、固定された総デノイズ予算を系列間で融通させることで同一予算のバッチ品質を上げる訓練不要の配分方式。

- **2026-10 · [Adaptive Co-Serving LLM Watermarking on Modern Inference Engines](2026-2610.03955-adaptive-co-serving-llm-watermarking-on-modern-inference-engines.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  透かし構築を本文生成と同じLLMとvLLM基盤で非同期に同時実行し、圧力適応の受付と接頭辞キャッシュで遅延を抑えながら、検出精度99.65パーセントと実用性4.87を両立させた方式。

- **2026-10 · [Accelerated Dataflow: scaling inference in streaming data analytics with efficiency](2026-2610.22731-accelerated-dataflow-scaling-inference-in-streaming-data-analytics-with-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ストリーミング処理へ推論を埋め込み、接頭辞を意識した振り分けと推論エンジンの完了率に基づくオートスケーリングで、ジーピーユー時間を51.1パーセント削減し、フリンク比でピーク尾遅延を84.9パーセント下げた研究。

- **2026-10 · [A Shape-Adaptive Architecture with Disaggregated Quantization for Efficient LLM Serving](2026-2610.07443-a-shape-adaptive-architecture-with-disaggregated-quantization-for-effici.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  シストリックアレイのタイル形状を空間・時間の3次元でバッチ形状へ適応させ、プリフィルとデコードで量子化を使い分けることで、デコードの利用率崩壊とフェーズ間の精度方式の不一致を同時に解くアクセラレータ。

- **2026-09 · [XMerge: Cross-Axis Selection and Reconstructive Layer Merging for LLM Depth Compression](2026-2609.02083-xmerge-cross-axis-selection-and-reconstructive-layer-merging-for-llm-dep.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  層削除の失敗を「外す場所の選択」と「吸収の演算子」に分け、両軸で静かなブロックを選ぶ交差軸選択と、残存ブロックを元のペア出力へ再フィットする再構成マージで、4層削除でも品質保持率69パーセントと崩壊ゼロを達成した深さ圧縮の研究。

- **2026-09 · [Topology-Aware Data Movement for Disaggregated GPU Inference](2026-2607.28633-topology-aware-data-movement.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GPU間のNVLink・PCIe・RDMA・TCP接続を調べてKV転送経路を選び、層計算へ重ねる方式とCXL容量階層を解析し、分離推論の転送待ちとHBM容量制約を減らす。

- **2026-09 · [Tool Waiting and Re-arrival in Compile-Time-Static LLM Serving: Cost Mechanisms and Configuration Selection](2026-2609.34663-tool-waiting-and-re-arrival-in-compile-time-static-llm-serving-cost-mech.md)**  
  実装：[✓](https://github.com/dongkyeomjang/escapement) ・ リポジトリ内被引用：0  
  ツール待ちで再到着するエージェント型セッションを、設定がコンパイル時に固定されたNPUサービングで扱う際の費用機構を3つに分離し、時刻順シミュレータで2077候補から設定を選ぶことで実行費用を最大9.72パーセント下げる研究。

- **2026-09 · [SPLASH: Switching Parallel Layouts of Attention with Seamless Handoff for LLM Serving](2026-2609.37626-splash-switching-parallel-layouts-of-attention-with-seamless-handoff-for.md)**  
  実装：[✓](https://github.com/ict-agent/SPLASH-sglang) ・ リポジトリ内被引用：0  
  SPLASHは、LLM推論配信中に注意演算のGPU間並列配置を切り替えるシステムである。B200でGLM-5.3を配信する評価では、固定配置に対する端から端までの総処理量が1.3～1.73倍となる。

- **2026-09 · [Spatial LLM Workload Shifting Needs Foresight: Model Commitment for AI Data Center Operation under Power Grid Constraints](2026-2609.09787-model-commitment-spatial-llm-workload-shifting.md)**  
  実装：[✓](https://github.com/EilabDBJ/Model-Commitment) ・ リポジトリ内被引用：0  
  モデル読込の先行時間とTTFT/TPOT制約をモデル配置・拠点間配送・電力制約へ統合し、3拠点事例で100%サービス率と総運用費29.0%削減を示す。

- **2026-09 · [Scalable Context Orchestration for Serving LLMs Over Voice](2026-2609.04288-scalable-context-orchestration-for-serving-llms-over-voice.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  意味・話し方・伝送状態をモデル自身に推論させて応答の内容とターンの取り方を制御し、履歴を多段階の忠実度で予算内に収める音声向け文脈管理で、誤割り込みと長会話の費用を大きく減らす方式。

- **2026-09 · [Sample Count Is Not Enough: Candidate-Generation Strategy Shapes the Energy and Performance of LLM Test-Time Scaling](2026-2609.19499-sample-count-is-not-enough-candidate-generation-strategy-shapes-the-ener.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  同じ8件の候補でも、1回のバッチ生成と8回の逐次生成では総エネルギーが4.64倍から4.86倍も違うことをA100の実測で示し、候補数だけではテスト時スケーリングの費用を表せないと明らかにした研究。

- **2026-09 · [REVA: Reusable Evidence View Aggregation for Context-Efficient RAG Serving](2026-2609.11209-reva-reusable-evidence-view-rag-serving.md)**  
  実装：[✓](https://github.com/UIUC-MLSys/REVA) ・ リポジトリ内被引用：0  
  過去のRAG要求で対象LLMが文書のどこへ注意したかを文書単位で蓄積し、次回は保存済み重要度から普通のテキスト証拠を数十msで再構成して要求ごとの重い圧縮を避ける。

- **2026-09 · [RedKnot-MLA: Multi-Head Offline-Online Reuse for DeepSeek-V4 Long-Context Serving](2026-2609.07008-redknot-mla-multi-head-offline-online-reuse-for-deepseek-v4-long-context.md)**  
  実装：[✓](https://github.com/rednote-machine-learning/RedKnot) ・ リポジトリ内被引用：0  
  潜在KVを割らずに論理頭の寄与をオフライン成果物化し、位置直しと大域頭の再計算で結合する再利用方式で、長文脈の初回遅延を最大3.84倍速くする設計と証拠境界の報告。

- **2026-09 · [Quality-Constrained Routing over a Fixed Pool of Quantized Mixture-of-Experts Instances](2026-2609.12550-quality-constrained-routing-over-a-fixed-pool-of-quantized-mixture-of-experts-instances.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  固定常駐したW2・W3・W4量子化MoEインスタンス間で、入力時の脆弱性重み付きパープレキシティから要求別の量子化リスクを推定し、品質予算付き線形計画で高処理量側へ配分する要求ルーティング。

- **2026-09 · [Phase-Decoupled, Model-Calibrated Power Control for Disaggregated LLM Serving](2026-2609.11133-phase-decoupled-model-calibrated-power-control-for-disaggregated-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分離サービングのプリフィルには校正済みSMクロック窓、デコードには性能崖直上の電力上限を使い分け、B200実機でMax-Qより高いエネルギー効率と良好な遅延を両立する。

- **2026-09 · [MeanField Surrogate Modeling for Scalable Runtime Scheduling of Concurrent Heterogeneous AI Inference on Shared GPUs](2026-2609.02109-meanfield-surrogate-runtime-scheduling-shared-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  共有GPU上の異種LLM/視覚推論で、各モデルの局所構成＋集約GPU状態から性能を予測する平均場代理モデルにより、プロファイル数を実測で約20Nへ抑えつつ5モデル78,732構成を26msで近似探索する。

- **2026-09 · [Latency-Aware Orchestration for Multi-Agent LLM Workflows on Heterogeneous GPUs](2026-2609.03335-latency-aware-multi-agent-orchestration-heterogeneous-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  依存するエージェント処理グラフから近接後続を先読みし、モデルの常駐・読込・解放と異種GPU配置・実行順を共同で決めて、モデル待ちと不要なGPU占有を減らす。

- **2026-09 · [Kafila: Serving Large Language Models on a Trusted Set of Heterogeneous Commodity Machines](2026-2609.34045-kafila-serving-large-language-models-on-a-trusted-set-of-heterogeneous-c.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  信頼済みマシンだけの有界グループで、NAT越えにリングを組み、各デバイスの実測メモリ帯域に基づくコストモデルでパイプラインブロック分割とヘッド配置を厳密に決めることで、最遅ステージを均等分割比最大5.2倍短くする消費者向けマシン群のLLMサービング。

- **2026-09 · [HoneyRoute: Honeypot-Model Routing for Adversarial LLM Serving](2026-2609.08306-honeyroute-adversarial-llm-serving-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  悪意要求を安価なハニーポットへ分流し、本番GPU保護と攻撃指紋収集を両立するサービング層ルータ。

- **2026-09 · [HeatCache: Thermal-aware Energy-efficient LLM Inference Scheduling for Chassis-level Liquid Cooling in Sustainable Edge Server Rooms](2026-2609.12449-heatcache-thermal-aware-energy-efficient-llm-inference-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  HeatCacheはAIO液冷ループの残存熱容量を熱予算として推定し、ジョブ別の発熱予測とTTFT/TPOT制約を使ってvLLMのバッチ・GPU割当・周波数を再順位付けする。48℃級の実機環境で計算エネルギーを最大18.0%削減し、熱スロットリング曝露を大幅に抑える。

- **2026-09 · [From Saliency to Discriminability: Rank-Preserving Visual Token Pruning for VLM Rerankers](2026-2609.00667-from-saliency-to-discriminability-rank-preserving-visual-token-pruning-f.md)**  
  実装：[✓](https://github.com/ssui-liu/RaDiCal) ・ リポジトリ内被引用：0  
  リランキングでは顕著なトークンではなく順位を分けるトークンが要るという診断に基づき、弁別性スコアと顕著さスコアを注意エントロピーで校正して融合し、保持率20パーセントでも未圧縮と同等の順位品質と1.28から1.45倍の実測高速化を両立した学習不要の視覚トークン枝刈り。

- **2026-09 · [ExaServe: Large-Scale LLM Serving on Exascale HPC Systems](2026-2609.10812-exaserve-large-scale-llm-serving-exascale-hpc-systems.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エクサスケールHPC向けLLM推論展開を設定ファイルから自動化し、Aurora 256ノード・3072レプリカまで拡張して、中央ストリーミング配信とRay制御面が先に限界へ達することを実測した。

- **2026-09 · [ETCInfer: An Energy-efficient Thermal-aware Cooling-joint Scheduler for LLM Inference in AI Datacenters](2026-2609.15230-etcinfer-thermal-aware-cooling-joint-scheduler.md)**  
  実装：[✓](https://anonymous.4open.science/r/ETCInfer-2761/) ・ リポジトリ内被引用：0  
  GPU周波数・マイクロバッチと空調設定温度を熱モデル付きで共同制御し、LLM推論の総エネルギーを最大33.1%削減しつつ高温環境でもSLOと熱安全性を維持する。

- **2026-09 · [Entwine: Coordinating Tiled Computation and Fine-Grained Communication across GPUs](2026-2609.11562-entwine-tiled-computation-fine-grained-gpu-communication.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  出力タイルの生成順序・タイル単位通信・共有SM上の通信並列度を協調し、テンソル並列GEMMとReduceScatterの通信尾を抑える計算通信重畳方式。

- **2026-09 · [EMMI: Edge Multi-Modal Intelligence for Communication-Efficient MLLM Inference via Fused Representation Compression](2026-2609.11058-emmi-edge-multimodal-representation-compression.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  端末側でモダリティ別特徴を先に融合してから64次元へ学習圧縮し、固定長潜在表現だけをサーバへ送ることで通信量を32分の1、帯域制約下の推定総遅延を最大3.4倍改善する。

- **2026-09 · [DLB: Distributed Load Balancing at Scale for Generative AI Inference](2026-2609.21079-dlb-distributed-load-balancing-at-scale-for-generative-ai-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  セルを相互プローブし、推論負荷から予測する遅延と通信遅延を基に、生成AI要求を地理的に分散したサーバーへ配る本番ロードバランサー。

- **2026-09 · [Decode-Latency Feedback Prefill: A Model-Free Controller and Its Generalization Limits](2026-2609.38386-decode-latency-feedback-prefill-a-model-free-controller-and-its-generali.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  デコードと重なるプリフィルだけを、観測した反復間隔による比例フィードバックでチャンク調整するモデル不要の制御器。小さいモデルではP99トークン間隔が平均27.7パーセント下がるが、大きいモデルと複数GPUでは失敗し、その境界までを報告する研究。

- **2026-09 · [Cross-Model Autoscaling for Shared LLM Serving](2026-2609.29160-cross-model-autoscaling-for-shared-llm-serving.md)**  
  実装：[✓](https://github.com/zxzx9898/Token-service-share_Rebalancing_Engine) ・ リポジトリ内被引用：0  
  著者らは、要求1件当たりに供給される実効トークン処理能力を測り、モデルとSLOごとに定めた「健全なサービスの最低境界」で正規化するトークンサービス分配率（トークン Service Share: TSS）を設計する。二台の各4基A100 40 GBを備えた評価基盤で、AIBrixとvLLMのホット切替を利用し、3モデル・7種類の負荷トレースを測定した。

- **2026-09 · [Beyond Energy: When Sustainability Dimensions Reshape LLM Serving Decisions](2026-2609.35569-beyond-energy-when-sustainability-dimensions-reshape-llm-serving-decisio.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LLMサービングのエネルギー・炭素・水・生物多様性の4次元を統一会計で扱い、構成の順位はエネルギーで決まるが配置の順位は次元ごとに食い違うことを示し、最大後悔を抑える配置最適化を行う枠組みPRISMの研究。

- **2026-09 · [Analytical Resource Management for Fine-grained MoE Computation-Communication Overlap](2026-2609.07536-moe-overlap-resource-manager.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  入力長とMoE専門家へのトークン偏りから通信タイルへ予約するGPU資源を解析的に選び、計算と通信の重なりを調整して固定配分よりプリフィル待ちを減らす。

- **2026-09 · [An Open-Source End-to-End FHE Implementation for Privacy-Preserving Llama 3 8B Inference](2026-2609.12378-an-open-source-end-to-end-fhe-implementation-for-privacy-preserving-llam.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  問題は単一演算を高速化するだけではなく、各演算の入出力の暗号文配置を接続できるようにすることにある。arXiv:2609.12378の2026年10月14日改訂v3本文は、提案方式をThemisと呼ぶ。

- **2026-09 · [AInfer-PD: Communication-Safe In-Place Prefill-Decode Multiplexing for Distributed MoE Rollouts](2026-2609.00993-ainfer-pd-communication-safe-prefill-decode-multiplexing.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分散MoEロールアウトでプリフィルとデコードを同一GPU群へ安全に同居させ、競合する集合通信だけを順序付ける方式。8×H20-3Eで通常AInfer比の総処理時間を最大22.5%、16GPUで最大35.3%削減した。

- **2026-08 · [TrimMoE: A Communication-Aware and Adaptive-Depth Framework for Distributed Edge Inference](2026-2608.00573-trimmoe-a-communication-aware-and-adaptive-depth-framework-for-distribut.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分散エッジMoEで、層スキップと早期終了により転送を伴う実行そのものを通信感知型に削り、品質予算の保証の下で平均遅延を最大62.8パーセント下げる枠組み。

- **2026-08 · [Towards Efficient Serving of Network-intensive LLM Inferences](2026-5c9bc68e3beb-towards-efficient-serving-of-network-intensive-llm-inferences.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長い共通コンテキストを持つ要求では、過去に計算した接頭辞のKVキャッシュを別サーバから再利用することでプリフィル再計算を減らせる。実機構成を用いた評価では、読込みが単一リクエストのTTFTの90%超になるケース、ICLを1.2 QPSで処理するときの平均TTFT 81.3%超の短縮、同条件でのSLO達成率61.67%向上などを報告する。

- **2026-08 · [TokenPowerSandbox: Evidence-Gated CPU-First Screening for Energy-Aware LLM Serving](2026-2608.18149-tokenpowersandbox-evidence-gated-cpu-first-screening-for-energy-aware-ll.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  CPU投影、短いGPUプローブ、完全検証の三段階を測定前凍結と証拠ゲートで束ね、範囲外では予測を出さず棄却する、エネルギー配慮サービング向けの選別手順。H100でのエネルギー予測誤差は6〜7パーセント台だった。

- **2026-08 · [TensorCast: The Missing Tensor Management Layer in Large Language Model Infrastructure](2026-2608.06007-tensorcast-tensor-as-a-service.md)**  
  実装：[✓](https://github.com/tensorcast-ai/tensorcast) ・ リポジトリ内被引用：0  
  モデル重み・KV・チェックポイントをArtifact/Operation/Planとして統一管理し、配置・移動・変換・実体化を実行エンジンから分離することで、個別専用基盤に近い性能と横断的な状態管理方針の合成を両立する分散テンソル基盤。

- **2026-08 · [Stay Within Your Bounds: Distance-Guided Decoding for Guaranteed Context-Free Grammar Compliance](2026-2608.28229-stay-within-your-bounds-distance-guided-decoding-for-guaranteed-context-.md)**  
  実装：[✓](https://github.com/Enzossssss/SWYB) ・ リポジトリ内被引用：0  
  CFGをプッシュダウンオートマトン化して有界到達可能性・受理距離上界を事前計算し、残りトークン予算に基づく枝刈りと距離誘導スコア付きビームサーチを行うSWYBにより、JSON/SQL/LTLの全条件で100%構文適合とタスク精度向上を両立した。

- **2026-08 · [Squeezing the Cache, Preserving the Truth: Monotonic Equipotential Allocation with Geodesia-KV](2026-2608.23599-squeezing-the-cache-preserving-the-truth-monotonic-equipotential-allocat.md)**  
  実装：[✓](https://github.com/geodesia-ai/geodesia-kv) ・ リポジトリ内被引用：0  
  Geodesia-KVは、長文脈LLM推論のKVキャッシュを単に一律4ビット化するのでなく、64トークン単位のブロックごとに異なる精度を割り当て、不要になった高精度表現を保持せず低精度側へ単調に移す方式である。しかしこの差は0.39%程度で、別コーパスPG-19の11冊では同一の優位は統計的に確立されない。

- **2026-08 · [SkillZip: Contract-Preserving Graph Compression for Scalable Agent Skill Libraries](2026-2608.05604-skillzip-contract-preserving-graph-compression-for-scalable-agent-skill-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  一般のプロンプト圧縮と違い、文書の語数を減らすこと自体を最適化の終点としない。原著のSkillsBench、1,000スキル、MiniMax-M2.7という条件では、最も強い比較対象のSkillDAGに対して、タスク報酬27.3から33.3、最初の正解スキル検索率66.7から73.6、最終提示手順の平均トークン数3,103から1,941へ改善する。

- **2026-08 · [SAGE: SLO-Aware Adaptive Retrieval for Production RAG Systems](2026-2608.08237-sage-slo-aware-adaptive-retrieval-for-production-rag-systems.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  検索拡張生成（Retrieval-Augmented Generation、RAG）は、外部文書を検索してから大規模言語モデル（LLM）に回答させる。実運用では、検索文書数を一律に20件などへ固定すると、単純な質問に過剰な文書を渡して時間と費用を浪費する一方、複雑な質問では検索量が足りず正答率を落とす。

- **2026-08 · [RAC: Reference-Aware Activation Compression for Communication-Efficient Split LLM Inference](2026-2608.04991-rac-reference-aware-activation-compression-for-communication-efficient-s.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  端末からクラウドへ送る境界活性と、クラウドから端末へ返す境界活性を、そのまま低ビット量子化するのではなく、送受信側で共有可能な参照状態との差分として符号化する。原著が評価した3モデルと9種類のモデル・回線条件では、無圧縮との比較で平均初回トークン時間（TTFT）の比が1.24～2.72倍、平均出力トークン時間（TPOT）の比が1.01～2.79倍である。

- **2026-08 · [Q-First: Most of Attention Needs Only the Query in Disaggregated LLM Decoding](2026-2608.15473-q-first-disaggregated-decoding.md)**  
  実装：[✓](https://github.com/fan-wenjie/qfirst) ・ リポジトリ内被引用：0  
  KV走査に必要なのはクエリだけだと利用し、クエリを半層早く送ってKV走査と全結合処理を重ねる。既存カーネルで厳密合成でき、Qwen3では学習時の攪乱が測定分解能以下だった。

- **2026-08 · [PrefixPlace: Provable Prefix Key-Value Placement for Large Language Model Serving under Heterogeneous Compute and Transfer Costs](2026-2608.01655-prefixplace-provable-prefix-key-value-placement-for-large-language-model.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  プリフィックスKVの常駐先を、ヒット率ではなく実測の再計算・転送コストで決めるエポック単位の協調プランナー。木上の厳密な動的計画法と2分の1近似保証を持ち、厳密最適値の99.84パーセントを平均で達成する。

- **2026-08 · [Pallas: A Proactive KV Cache Migration Framework for LLM Inference in AI-RAN](2026-2608.16477-pallas-proactive-kv-cache-migration-ai-ran.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ハンドオーバー時刻を予測し、古いKVは移動先で再計算しつつ新しく増えるKVだけを送信元からストリームして、切替時の全量転送待ちと遠回り生成を減らす。

- **2026-08 · [P-PAS: Prefill-Pressure Adaptive Scheduling for Long-Context LLM Serving](2026-2608.15171-p-pas-prefill-pressure-adaptive-scheduling.md)**  
  実装：[✓](https://github.com/TimoSaemann/ppas-vllm) ・ リポジトリ内被引用：0  
  プリフィルとデコードの同時圧力を観測し、vLLMの1反復トークン予算を低圧力では大きく高圧力では小さく切り替えて、固定分割の競合待ちと過剰な起動費を減らす。

- **2026-08 · [OpScale: Operator-level Provisioning and Autoscaling for LLM Serving](2026-2608.13499-opscale-operator-level-autoscaling.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  モデル全体ではなく演算子単位で供給・配置・実行時伸縮を行い、負荷に応じて現在の律速演算子だけへGPU資源を追加するLLM配信基盤。

- **2026-08 · [M-LoRA: Efficient Serving for Concurrent LoRA Adapters with Memory-Aware Speculative Scheduler on Single GPU](2026-bbf40b71b5e2-m-lora-efficient-serving-for-concurrent-lora-adapters-with-memory-aware-speculative-scheduler-on-single-gpu.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  要求ごとの生成長をモデル別LoRA予測器で見積もり、鍵値キャッシュとアダプタのピークメモリを同時制約する整数線形計画で、単一GPUの複数LoRA要求を高並行に割り当てるサービング方式。

- **2026-08 · [Janus: Joint Prefill/Decode Disaggregation with KV-Cache-Aware Multi-Cloud Routing for Edge-Adjacent LLM Serving](2026-98d01325c44c-janus-joint-prefill-decode-disaggregation-with-kv-cache-aware-multi-cloud-routing-for-edge-adjacent-llm-serving.md)**  
  実装：[✓](https://github.com/arunakbofficial-tech/Janus) ・ リポジトリ内被引用：0  
  プリフィル/デコード配置とKV輸送方式を共同最適化し、異種マルチクラウドLLMサービングのTTFT・有効スループット・コストを同時改善する。

- **2026-08 · [HorizonServe: Coordinating Request Scheduling with GPU Sharing for Omni-Model Serving](2026-2608.01785-horizonserve-coordinating-request-scheduling-with-gpu-sharing-for-omni-model-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  単一GPU上のオムニモデルで、締切余裕に基づく経路入場制御と帯域圧力に応じたSM配分を連携し、異種出力要求のSLO達成率を高めるサービング方式。

- **2026-08 · [FleetSieve: Decision-Critical Profiling for SLO-Aware LLM Fleet Configuration](2026-2608.19659-fleetsieve-decision-critical-profiling-for-slo-aware-llm-fleet-configura.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  チャット、コード補完など異なる要求系列へ有限のGPUを配分するとき、テンソル並列度（テンソル parallelism; TP）、モデル複製数、要求負荷を変えると、処理容量と遅延の関係が複雑に変化する。ただしコード補完用途では無作為計測などの方が安く、すべての用途で優位な探索方式ではない。

- **2026-08 · [Efficient VLM Inference System With LoRA Adapters at the Edge](2026-3ed3adea8daf-efficient-vlm-inference-system-with-lora-adapters-at-the-edge.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  しかし既存のLoRAサービングシステムは主にテキストワークロード向けに設計されており、視覚用途の効率と精度の要求に応えられない。

- **2026-08 · [Efficiency and Cost Alignment in Batched LLM Serving via Resource-Fair Scheduling](2026-2608.02244-resource-fair-batched-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長短要求を同居させたバッチで短い要求まで最大KV量相当の費用を負担する外部性を定式化し、デコード進捗差を制限するISJLを提案。一般のバッチ幅で競争比3/4を保証し、LMSYS再生ではLJFより最大17%高いスループットと21%低い平均遅延を示す。

- **2026-08 · [Connex: Endpoint Mobility Primitives for Dynamic LLM Serving](2026-04a3072fd610-connex-endpoint-mobility-primitives-for-dynamic-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Connexは、分離型プリフィル・デコードやパイプライン並列化を使う大規模言語モデル（LLM）のオンライン推論で、GPUワーカーの追加・離脱・故障・移動を通信経路を全面再構築せずに扱うための通信基盤である。構成変更中の中負荷では要求完了率100%を保ち、比較対象は条件によって0～28%まで低下する。

- **2026-08 · [CacheRouter: A Dual-Path Tool Routing Architecture with Cache-Preserving Main-Model Isolation for Long-Tail Tool Discovery](2026-2608.22708-cacherouter-a-dual-path-tool-routing-architecture-with-cache-preserving-.md)**  
  実装：[✓](https://github.com/qingyiwanchen/CacheRouter) ・ リポジトリ内被引用：0  
  主モデルには固定した中核道具だけを見せ、長尾道具はルーター副モデルが検索・実行して結果だけを返す二重経路で、プロンプトキャッシュのヒット率を91〜95パーセントまで保ち入力費用を約1割へ下げる方式。

- **2026-07 · [X-CoSD: Communication-Efficient Cross-Vocabulary Collaborative Speculative Decoding](2026-2609.09166-x-cosd-cross-vocabulary-collaborative-speculative-decoding.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  端末SLMとサーバLLMの語彙が異なっても、残差分布を共通語彙・LLM専用語彙へ分け、少数の置換候補だけを通信して厳密な協調投機的デコードを行う方式。

- **2026-07 · [When Words Predict Workload](2026-2607.04951-when-words-predict-workload.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  定型特許文等の言語的曖昧性が招くエッジ推論途中のアンサンブル肥大化とOOM崩壊を防ぐため、GPU確保前に16次元文体特徴＋XGBoostと閉形式動的閾値でクラウドへ事前振り分けするLRFゲートウェイ。

- **2026-07 · [Vista-LLM: Decoupled Query-Guided Visual Token Pruning for Efficient Long-Video Large Language Models](2026-df278a30ff81-vista-llm-decoupled-query-guided-visual-token-pruning-for-efficient-long.md)**  
  実装：[✓](https://github.com/lizhenyu-123/Vista-LLM) ・ リポジトリ内被引用：0  
  LLM投入前にクエリ誘導で視覚トークンを間引く分離型枝刈りVista-LLM。動的予算配分、Q-Formerによる意味スカウト、構造アンカーへの集約補償で、Flash 注意機構互換のままトークン最大90%削減と生成2.01倍高速化を両立する。

- **2026-07 · [Structured Pruning of Large Language Models via Power Transformation and Sign-Preserving Score Aggregation with Adaptive Feature Retention](2026-2607.08027-structured-pruning-of-large-language-models-via-power-transformation-and.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  AFRの重みスコアをニューロンへ集約する際の分布ずれ、符号喪失、外れ値を3つの補正で直す構造化枝刈りは、単純平均を最大21.27ポイント上回り、50%枝刈りで1.57倍の実測高速化を達成した。

- **2026-07 · [SpecBox: Speculative Sandbox Scheduling for Efficient LLM Agent Serving](2026-2607.23933-specbox-speculative-sandbox-scheduling-agent-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  SpecBoxはLLM生成中に将来のツール利用を推測して隔離実行環境を投機起動し、依存グラフ先読み・結果キャッシュ・共有メモリ転送を組み合わせてエージェントサービングの初回起動遅延と常時予約メモリを両立改善する。

- **2026-07 · [Roomie: Interference-Aware Colocation for Efficient Model Serving](2026-2607.16784-roomie-interference-aware-colocation-for-efficient-model-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  相乗りGPU推論で問題となるカーネルの時間的重なり干渉を、計装歪みのないOccupancy解析モデルとペアワイズ貪欲予測で多項式時間推定し、A100/Jetson上のSLO違反率を最大3〜4倍削減するRoomie。

- **2026-07 · [Risk-Aware LLM Serving with Multi-Horizon Demand Forecasting, Admission Control, and Capacity Explanation Cards](2026-acddf6300955-risk-aware-llm-serving-with-multi-horizon-demand-forecasting-admission-c.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LLMサービスの需要予測・不確実性較正・容量選択・受付制御・説明カードを1つのリスク選択の連鎖として実装し、実運用トレースで評価した研究。点予測の安さと静的確保の無駄の間で、違反率とコストの対応を明示的に選べる形にした。

- **2026-07 · [QUARTZ: Quantile-Aware Routing and Queueing for TTFT SLOs in LLM Serving](2026-925996defd10-quartz-quantile-aware-routing-and-queueing-for-ttft-slos-in-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模言語モデル（LLM）のオンライン推論では、初回トークン時間（Time To First Token; TTFT）が対話の応答性を左右する。平均遅延が小さくても、長い検索拡張生成（Retrieval-Augmented Generation; RAG）の要求が先頭に並ぶと、短い対話要求まで待たされ、99パーセンタイル（P99）の遅延が悪化する。

- **2026-07 · [PDD: Unleashing Economical and Flexible Heterogeneous LLM Inference via Cross-Datacenter Prefill-Decode Disaggregation](2026-2609.13161-pdd-cross-datacenter-prefill-decode-disaggregation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  広域KV転送中だけ近傍の中継GPUでデコードを先行し、遠隔GPUへトークンIDで引き継ぐ三段PD分離により、データセンター間異種推論のTTFTと費用効率を改善する。

- **2026-07 · [Optimizing Denoising Trajectories in dLLMs: A Lightweight Evolutionary Heuristic Approach](2026-2609.26052-optimizing-denoising-trajectories-in-dllms-a-lightweight-evolutionary-he.md)**  
  実装：[✓](https://github.com/RS2002/Evo-Denoiser) ・ リポジトリ内被引用：0  
  拡散言語モデルのデノイズ順序を、信頼度と有効注意と位置の7特徴を平均場文脈で統合する393パラメータのスコアラで決め、進化戦略で学習することで、GSM8Kで67.6%など4ベンチマークで従来スケジューラを上回った研究。

- **2026-07 · [On the Limitations of Non-GPU AI Accelerators for Large-Model Inference: A Field Study of MoE and Multimodal Serving on Huawei Ascend](2026-2607.08215-on-the-limitations-of-non-gpu-ai-accelerators-for-large-model-inference-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は新しい高速化アルゴリズムを提案する研究ではない。対象は約300 GBの8ビット重み・8ビット活性化（W8A8）混合専門家モデルによる判定サービスと、約540 GBのbfloat16画像言語モデルによる画像質問応答の評価サービスである。

- **2026-07 · [Kalypso: Relational LLM Serving](2026-2607.23815-kalypso-relational-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  著者らは、段階ごとのメモリ予算、待機列の飢餓・飽和の検知、出力トークン数の予測、明示的または仮想的なKV保持を組み合わせる。利得はLLMの重みや注意機構を変更したためではなく、意味演算子の処理順とKV寿命を連動させたためである。

- **2026-07 · [Full-Pipeline Inference Optimization for MiMo-V2.5 Series: Pushing Hybrid SWA Efficiency to the Limit](2026-2607.13095-mimo-hybrid-swa-full-pipeline-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Hybrid SWAの理論的KV削減を本番へ落とすため、Full/SWA二重KVプール、層単位先読み、分散GCache、KV親和ルーティング、プリフィル・デコード・マルチモーダル処理を一体最適化する。

- **2026-07 · [FLARE: Fine-Grained Length-Aware Routing for Resource-Efficient Heterogeneous LLM Serving](2026-e2ef0dd2ed4d-flare-fine-grained-length-aware-routing-for-resource-efficient-heterogen.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  出力長からクエリごとの遅延と費用を推定し、精度閾値を満たす候補から資源目的を最小化するモデルを選ぶことで、精度を保ったまま遅延と費用を大幅に削る多モデルルータ。

- **2026-07 · [FinCacheServe: Dependency-Consistent Answer Reuse for Cost-Efficient RAG Serving over Mutable Enterprise Documents](2026-2607.26076-fincacheserve-dependency-consistent-answer-reuse-for-cost-efficient-rag-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  生成済み回答を企業意図と文書版・証拠指紋・道具指紋で守る回答キャッシュにより、更新に弱い再利用を避けながらホスト型7BトレースでLLM呼出しの53.27パーセントを省き、依存関係の古い出力は観測ゼロだった。

- **2026-07 · [EQUIP: EQUivariant preserving In-Place updates for Efficient Token Pruning](2026-803a421d69c6-equip-equivariant-preserving-in-place-updates-for-efficient-token-prunin.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  トークン枝刈りのKV詰め直しコピーとRoPE再計算を、注意の置換同変性を利用したインプレース更新と位置の再索引で消し、精度を完全一致させたままStreamingLLM比で最大で幾何平均1.62倍（CPU）に高速化したEQUIP。

- **2026-07 · [DumpsterCluster: From Dumpster Diving to Serving LLaMA-70B on $60 GPUs](2026-2608.14614-dumpstercluster-from-dumpster-diving-to-serving-llama-70b-on-60-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  中古V100を128台集めた実クラスタを1年運用し、デバイス単位のパイプライン並列で70B提供まで可能にした実証研究。費用優位は大きいが、炭素は電力条件次第で新世代機の40倍超にもなる。

- **2026-07 · [Budgeting Bytes: A Windowed Storage Roofline and Dual-Budget Architecture Ablations for Storage-Bound LLM Decoding](2026-2609.04238-budgeting-bytes-a-windowed-storage-roofline-and-dual-budget-architecture.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ストレージ律速のデコードをトークンあたりバイト数とアドレス決定性で理論化し、窓付きルーフラインと二重予算の実測で、帯域飽和下では完全予測プリフェッチでも効かず速い階層へ収めることが唯一のレバーだと示す分析研究。

- **2026-07 · [Beyond Static RAG: An Adaptive, Tri-Metric Routing Framework for Efficient Long-Context Inference on Commodity GPUs](2026-2609.17564-adaptive-rag-routing-commodity-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長文RAGの各要求を文書長・キーワード密度・異なり語率で未圧縮、ニューラル圧縮、BM25へ振り分け、T4のVRAM競合とOOMを抑える。

- **2026-07 · [An Efficient vLLM-Based Inference Pipeline for Unified Audio Understanding and Generation](2026-2607.02119-an-efficient-vllm-based-inference-pipeline-for-unified-audio-understandi.md)**  
  実装：[✓](https://github.com/whr-a/vllm/tree/opuslm) ・ リポジトリ内被引用：0  
  複数コードブックの音声トークン生成を主従分解でvLLMの単一ストリーム経路へ載せ、CFGの条件・無条件リクエストを対で同時スケジュールして、音声理解と生成を統合した高スループット推論パイプラインを実現する研究。

- **2026-07 · [Akashic: A Low-Overhead LLM Inference Service with MemAttention](2026-2607.05708-akashic-memattention-memory-service.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長期エージェント履歴を1024トークン級チャンクへ共同圧縮し、関連チャンクだけを検索・再統合してNVMe上でも近接配置することで、再入力量とメモリI/Oを減らす。

- **2026-07 · [Adaptive Inference Batching using Policy Gradients](2026-2607.05272-adaptive-inference-batching-using-policy-gradients.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  推論サービングのバッチ決定・GPU振り分けを方策勾配法で学習し、単一GPUでは静的バッチ比+0.1〜+1.0%に留まる一方、遅速混在のマルチGPU環境では負荷分離方策を獲得してHoLブロッキングを解消し、Round-Robin比3.5倍・Shortest-Queue比+48%の報酬と+60%高スループットを実現する境界条件を示した。

- **2026-07 · [3DLS: A 3D Logic-Stacked Architecture for Disaggregated LLM Serving](2026-2607.01617-3dls-disaggregated-serving-interconnect.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  プリフィル→デコードのKV転送とデコード側テンソル並列AllReduceを同じ横方向リンクで競合させず、KVだけを3D縦リンクへ物理分離するチップレット構成。等帯域条件でも最大1.49倍のスループットと60.2%の遅延削減を示す。

- **2026-06 · [STREAM: Multi-Tier LLM Inference Middleware with Dual-Channel HPC Token Streaming](2026-2606.13968-stream-multi-tier-llm-inference-middleware-with-dual-channel-hpc-token-s.md)**  
  実装：[✓](https://github.com/uicacer/STREAM) ・ リポジトリ内被引用：0  
  ローカル・機関HPC・クラウドを三層統合し、Globus Compute制御と外向きWebSocketリレーの分離によりファイアウォール越しHPC推論のTTFTを11.40秒から0.54秒へ短縮するLLM推論ミドルウェアSTREAM。

- **2026-06 · [Speculative Pre-Positioning: Decoding Stateful Sessions to the Next Decision Point Off the Critical Path](2026-2606.29565-speculative-pre-positioning-decoding-stateful-sessions-to-the-next-decis.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  状態保持セッションの待ち時間に次の決定点まで対象モデルで先行デコードし出力分布をキャッシュすることで、最初のトークンをP50で1.01ミリ秒へ短縮するが、ゲート発火は自信のある大きいモデルに限られる方式。

- **2026-06 · [PersistentKV: Page-Aware Decode Scheduling for Long-Context LLM Serving on Commodity GPUs](2026-2606.26666-persistentkv.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ページ化KV表を作り直さず長い系列を区間へ分割し、必要な区間だけ作業キューへ詰めてGPUを埋め、長文デコードの遊休と不要なカーネル起動を減らす。

- **2026-06 · [OpenPCC: Open and Confidential LLM Serving on Commodity TEEs](2026-2606.11145-openpcc-open-and-confidential-llm-serving-on-commodity-tees.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  市販Intel TDXとH100 CCモード上で複合構成証明トークンにノード公開鍵を直接束縛し、トークンキャッシュによる負荷償却のもとLlama-3 8B vLLM配信で純保護オーバーヘッド中央値6.73%を達成したオープン機密推論基盤。

- **2026-06 · [MOSAIC: Efficient Mixture-of-Agent Scheduling via Adaptive Aggregation and Inference Concurrency](2026-2606.03014-mosaic-efficient-mixture-of-agent-scheduling-via-adaptive-aggregation-an.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  混合エージェント推論で生じる専門家の人気偏りと生成長のばらつきを観測し、整数線形計画による配置・複製、出力長予測による実行順序付け、一致した質問での集約省略を組み合わせて、4基のGPUで2.7〜3.4倍の高速化を正解率をほぼ保って達成した研究。

- **2026-06 · [MOCAP: Wafer-Scale-Chip-Oriented Memory-Orchestrated Chunked Pipelining Framework for Prefill-Only LLM Inference](2026-2606.22968-mocap-wafer-scale-chip-oriented-memory-orchestrated-chunked-pipelining-f.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ウェハスケールチップ上のプリフィル専用長文脈LLM推論において、固定前後半ステージ対によるKVキャッシュ再配置（MBKR）と動的計画法＋焼きなましによる非均一チャンク分割（LBCP）を組み合わせ、GPipe比で遅延76.4%減・スループット3.24倍、Terapipe比で最大系列長1.31倍を達成したMOCAP。

- **2026-06 · [LiveServe: Interaction-Aware Serving for Real-Time Omni-Modal LLMs](2026-2606.22983-liveserve-interaction-aware-serving-for-real-time-omni-modal-llms.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  音声対話の再生進捗・発話・割込みをスケジューリングとKV配置へ反映し、不要な先行生成を抑えながら次ターンのKVを発話中に先読みし、P90初回音声遅延と無駄計算を同時に減らす。

- **2026-06 · [IroKnight: Ownership-Preserving Neural Acceleration for Inference Serving](2026-821af81d8bc3-iroknight-ownership-preserving-neural-acceleration-for-inference-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  平文をALU内部の過渡信号だけに限定し、チップ上の全保存領域を暗号化・認証するNPU設計。パッドの先行生成と積和に並行する認証で、FHE級のデータ所有権を遅延増3.3パーセントで実現する。

- **2026-06 · [IR3DE: A Linear Router for Large Language Models](2026-2606.06098-ir3de-a-linear-router-for-large-language-models.md)**  
  実装：[✓](https://github.com/gensyn-ai/IR3DE) ・ リポジトリ内被引用：0  
  トークン埋め込みへのリッジ回帰を閉形式で解く線形ルーターと、エントロピーの小さいトークンだけの投票で、追加の言語モデルもデータ集中もなしにドメイン専門家へ振り分け、Reasoning設定で正規化性能98.4%を達成した推論ルーティング手法。

- **2026-06 · [HeraSys: Collaborative Serving of Multiple LLM Workflows via Fine-Grained End-to-End Optimization](2026-2607.22578-herasys-collaborative-serving-of-multiple-llm-workflows-via-fine-grained.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  HeraSysは、複数利用者が同時に検索拡張生成（retrieval-augmented generation; RAG）や検索エージェントを実行する際の、アプリケーション全体の処理遅延を改善するサービング基盤である。提案は二層で構成される。

- **2026-06 · [Generation Quality-Latency Tradeoff-Aware Inference Offloading for Multimodal LLMs in Cloud-Edge Continuum](2026-2606.15210-generation-quality-latency-tradeoff-aware-inference-offloading-for-multi.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  生成品質と応答遅延をタスクとノードの組ごとに事前予測し、その予測を状態に使う強化学習でクラウドとエッジへのオフロードを決める枠組み。実機収集のベンチマーク上で、完了率を保ちながら遅延を最大58.14パーセント削減する。

- **2026-06 · [General Linear-Layer Algorithms for Privacy-Preserving Transformer Inference](2026-2606.25349-general-linear-layer-algorithms-for-privacy-preserving-transformer-infer.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  線形層を入力非依存の前処理とオンラインのマスク補正へ分解する一般アルゴリズムで、オンラインのキースイッチングと暗号文送信と表現変換を消し、BERT-base注意の解析評価で保存量も大幅に削減した。

- **2026-06 · [Formal schedulability analysis for LLM inference: TTFT and TBT deadline guarantees via response-time theory](2026-6dab97b83788-formal-schedulability-analysis-for-llm-inference-ttft-and-tbt-deadline-g.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LLMサービングのTTFTとTBTの期限保証を、リアルタイム理論の最悪応答時間上限と容量条件と受入制御で与え、過負荷時でも受入済みの違反ゼロを維持する枠組みChronos。

- **2026-06 · [FlexNPU: Transparent NPU Virtualization for Dynamic LLM Prefill-Decode Co-location](2026-2606.04415-flexnpu-transparent-virtualization-dynamic-pd-colocation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  AscendCL操作を仮想ハンドル経由で物理NPUへ転送し、プリフィルとデコードの待機・実行時間・帯域圧力を測って実行比率を動的に変え、静的PD配置の資源偏りとTTFT待ちを減らす。

- **2026-06 · [Energy-Efficient Multimodal Inference Serving with Tri-serve](2026-2606.29629-energy-efficient-multimodal-inference-serving-with-tri-serve.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Qwen2.5-Omni-7Bを代表例として、Thinker（理解・推論）、Talker（音声生成の中間表現）、Vocoder/Code2Wav（波形生成）をvLLM-Omniの別プロセス・別GPUへ割り当てると、後段は前段の出力待ちで停止する。

- **2026-06 · [Efficient Block-Layer Parallel Inference for Vision-Language-Action on Hybrid Architectures](2026-2608.14586-efficient-block-layer-parallel-inference-for-vision-language-action-on-h.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  VLAモデルをTransformerブロック単位でGPU前半とCPU後半に分割し、フレーム間非同期パイプラインと境界適応スケジューリングで遊休CPUを活用することで、遅延を最大30.9パーセント削減しGPUメモリ不足で動かないモデルを実車で動作可能にする異種混在推論。

- **2026-06 · [DriftSched: Adaptive QoS-Aware Scheduling under Runtime Token Drift for Multi-Tenant GPU Inference](2026-2606.02982-driftsched-adaptive-qos-aware-scheduling-under-runtime-token-drift-for-m.md)**  
  実装：[✓](https://github.com/kpalania1/driftsched) ・ リポジトリ内被引用：0  
  DriftSchedは、複数利用者が共有するGPUで大規模言語モデル（LLM）の生成要求を処理するとき、要求を受け付けた時点の予想トークン数と、実際に生成されたトークン数のずれが待ち行列の順序と遅延に及ぼす影響を検証するシステムである。

- **2026-06 · [Cluster, Route, Escalate: Cascaded Framework for Cost-Aware LLM Serving](2026-2606.27457-cluster-route-escalate-cascaded-framework-for-cost-aware-llm-serving.md)**  
  実装：[✓](https://github.com/ymoslem/CRE-Router) ・ リポジトリ内被引用：0  
  質問をクラスタ化して費用対誤りで生成前に振り分け、生成後は品質推定で不合格だけを強いモデルへ格上げする二段方式で、AIME 2024では強いモデル単独に0.7ポイント差まで迫りながら出力トークン当たり時間を18パーセント下げる。

- **2026-06 · [Bifrost: Hybrid TEE-FHE Inference for Privacy-Preserving Transformer and LLM Serving](2026-2606.17421-bifrost-hybrid-tee-fhe-inference-for-privacy-preserving-transformer-and-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  線形層だけを暗号文のままアクセラレータへ委譲し、非線形演算子とリフレッシュとプリフィルをCPUの信頼実行環境へ寄せる混在型の秘匿推論基盤。最初のトークンまでの時間を最大53.4倍短縮する。

- **2026-05 · [TriInfer: Hybrid Disaggregated Scheduling for Multimodal Large Language Model Serving](2026-a91e8d907724-triinfer-hybrid-disaggregated-scheduling-for-multimodal-large-language-m.md)**  
  実装：[✓](https://github.com/dongxianzhe/triinfer) ・ リポジトリ内被引用：0  
  マルチモーダル推論のエンコード、プリフィル、デコードを分離する方式と配分を履歴トレースから自動選択し、段階ごとのバジェットでバッチを縛ることで、サービス品質目標を満たす有効スループットを比較対象の最大2.4倍へ上げるサービングシステム。

- **2026-05 · [Trading Complexity for Expressivity Through Structured Generalized Linear Token Mixing](2026-2605.31367-trading-complexity-for-expressivity-through-structured-generalized-linea.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は、大規模言語モデルの長文脈処理で使う「過去のどの位置から情報を受け取るか」という接続構造を、注意機構と状態空間モデルの二者択一ではなく、一般化された線形再帰の設計問題として扱う。合成コピー課題では二次間隔型が99.66%、指数間隔型が92.63%、密な再帰型が100%である。

- **2026-05 · [Towards Multi-Model LLM Schedulers: Empirical Insights into Offloading and Preemption](2026-2605.19593-multi-model-offloading-preemption-schedulers.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  限られたGPUで複数モデルを切り替える推論について、GPUに置く層の割合を連続掃引し、KV退避・モデル解放・重み再読込・KV復元の費用を分解して、オフロード感度と切替ボトルネックを測定した研究。

- **2026-05 · [SwiftSNNI: Optimized Scheduling for Secure Neural Network Inference (SNNI) on Multi-Core Systems](2026-7558c762ca4b-swiftsnni-optimized-scheduling-for-secure-neural-network-inference-snni-.md)**  
  実装：[✓](https://github.com/KanwalBat00l/SwiftSNNI) ・ リポジトリ内被引用：0  
  セキュア推論の前処理とオンライン推論を別ジョブとして重ねて実行する資源配慮型スケジューラで、逐次実行の比較対象に対し平均入力遅延を最大97パーセント削減しスループットを最大5.6倍にする。

- **2026-05 · [RW-TTT: Batched Serving for Request-Owned Test-Time Training State](2026-2605.28053-rw-ttt-batched-serving-for-request-owned-test-time-training-state.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  RW-TTTはTTTの新しい学習規則ではなく、READとWRITEを区別し、要求の所有権と状態versionを保持して合法な遷移だけをまとめるサービング契約を提案する。

- **2026-05 · [Requests of a Feather Must Flock Together: Batch Size vs. Prefix Homogeneity in LLM Inference](2026-2605.06046-requests-of-a-feather-must-flock-together-batch-size-vs-prefix-homogenei.md)**  
  実装：[✓](https://github.com/networkedsystemsIITB/Feather) ・ リポジトリ内被引用：0  
  例えば共通のシステム指示や長い文書を前置きした多数の要求を同時に扱うと、複数要求の注意計算は同じキー・値キャッシュ（KV キャッシュ）を読む。著者は接頭辞を共有する負荷で、既存方式に対して最大2〜10倍のエンドツーエンド処理量を報告する。

- **2026-05 · [Relay Buffer Independent Communication over Pooled HBM for Efficient MoE Inference on Ascend](2026-2605.06055-relay-buffer-independent-communication-over-pooled-hbm-for-efficient-moe.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Ascendのプール化HBMへ宛先エキスパート窓へ直接置き遠隔窓から直接読むことで中継バッファを排し、デコードのディスパッチを最大で約31パーセント速め、DeepSeekサービングでTTFTを11,197ミリ秒から6,793ミリ秒へ下げた。

- **2026-05 · [Regulating Branch Parallelism in LLM Serving](2026-2605.06914-taper-regulating-branch-parallelism.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  各デコードステップの残余SLO余裕から追加分岐の遅延予算を作り、予算内だけを動的に実行することで、分岐並列化による他要求の遅延悪化を防ぎつつQwen3-32Bで有効スループットを最大1.77倍へ高める。

- **2026-05 · [Merlin: Deterministic Byte-Exact Deduplication for Lossless Context Optimization in Large Language Model Inference](2026-2605.09990-merlin-deterministic-byte-exact-deduplication-for-lossless-context-optim.md)**  
  実装：[✓](https://github.com/corbenicai/merlin-community) ・ リポジトリ内被引用：0  
  推論プロキシ前段で重複チャンクをバイト完全一致・決定論的に除去する3.5〜3.8MBの静的バイナリMerlinを評価し、インプロセス中央値1.10マイクロ秒の低負荷で4種商用API・40評価セルの品質劣化ゼロ（+0.0 pp）とBeIR 2,220万件での厳密等価性を実証した。

- **2026-05 · [Measurement-Driven Diagnosis and Mitigation of Host-CPU Co-location Interference in Single-GPU LLM Serving on a Multi-GPU Server](2026-2609.05425-cotail.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  CPU制御段階のP95/P99遅延からスケジューラ競合とNUMA・キャッシュ競合を診断し、リアルタイム優先度またはCPU配置分離を選んで同居ワークロードによるLLM遅延を減らす。

- **2026-05 · [Lodestar：オンライン学習によるLLM推論リクエストルータ](2026-2606.00946-lodestar-an-online-learning-llm-inference-router.md)**  
  実装：[✓](https://github.com/gangmuk/Lodestar) ・ リポジトリ内被引用：0  
  公開クラウドの同種8基A30クラスタと、A30 8基＋V100 8基の異種クラスタで評価し、強い接頭辞・負荷認識ヒューリスティックに対して平均TTFTを平均1.41倍、P99 TTFTを1.47倍改善し、条件によって異種クラスタでは4倍超の改善を示す。

- **2026-05 · [Keep What Audio Cannot Say: Context-Preserving Token Pruning for Omni-LLMs](2026-2605.11605-keep-what-audio-cannot-say-context-preserving-token-pruning-for-omni-llm.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  音声は短い特徴系列に圧縮されることが多い一方、映像はフレーム数と空間パッチ数に比例して長くなり、事前充填の計算、注意用メモリ、入力長の制限に影響する。Qwen2.5-Omni 7Bの6つの音声映像課題では、入力トークンを平均55%減らして、無圧縮を100とする正規化平均性能100.0を得た。

- **2026-05 · [Kairos: A Scalable Serving System for Physical AI](2026-2605.11381-kairos-a-scalable-serving-system-for-physical-ai.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  拡散ベース行動生成の最終更新振幅から毎ラウンドの安全な実行地平長Hを無学習で動的決定し、物理実行フェーズ時間を組み込んだ待機率スケジューリングとエッジ・クラウド連携によりマルチロボット基盤の遅延を31.8〜66.5%削減するサービングシステム。

- **2026-05 · [JacQuant: STE-Free Quantization-Aware Training via Learned Jacobian Surrogates](2026-2605.25469-jacquant-ste-free-quantization-aware-training-via-learned-jacobian-surro.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  JacQuantは、大規模言語モデル（LLM）を重み1〜2ビットまで圧縮する際の量子化考慮学習（量子化-aware 学習、QAT）を改善する。

- **2026-05 · [HybridServe: Stall-Free Distributed Disaggregated LLM Inference with Hybrid KVCache Buffering](2026-1e016ba4edaa-hybridserve-stall-free-distributed-disaggregated-llm-inference-with-hybr.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  従来のPush方式は、事前入力が終わるとキャッシュを復号側へすぐ送るため、後の復号時にノード間転送を待ちにくい。2台のV100を用いた実機では、前段停止が大きい条件で最初のトークンまでの時間が最大1.76倍高速化し、処理量は最大1.57倍改善した。

- **2026-05 · [Human-Less LLM Serving: Quantifying the Human Tax on Throughput](2026-2606.20577-human-less-llm-serving-human-tax-throughput.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  人間が逐次トークン表示を待たないエージェント処理に、対話向けの先頭トークン遅延（Time to First Token; TTFT）・出力トークン間隔（Time Per Output Token; TPOT）制約をそのまま課すと、長文脈・高並列ではGPUを小さな処理単位へ分割する費用が大きくなる。

- **2026-05 · [Fine-Tuning and Serving Gemma 4 31B on Google Cloud TPU: A Technical Comparison with GPU Baselines](2026-2605.25645-fine-tuning-and-serving-gemma-4-31b-on-google-cloud-tpu-a-technical-comp.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は、Gemma 4 31BをTPU v5p-8上で低ランク適応（LoRA）によって教師あり微調整し、TPU v6e-8上のvLLMで推論提供するための具体的な移植手順と、2基のNVIDIA H100 GPUとの実測比較をまとめる。学習ではTPU v5p-8が3.34時間、2×H100が5.39時間で、時間比は1.61倍。

- **2026-05 · [DisagFusion: Asynchronous Pipeline Parallelism and Elastic Scheduling for Disaggregated Diffusion Serving](2026-2605.25550-disagfusion-asynchronous-pipeline-parallelism-and-elastic-scheduling-for.md)**  
  実装：[✓](https://github.com/ModelTC/LightX2V) ・ リポジトリ内被引用：0  
  DisagFusionは、画像・動画を生成する拡散モデル（diffusion モデル）の配信を、符号化器（Encoder）、拡散Transformer（Diffusion Transformer、DiT）、復号器（Decoder）の三段階に分離するシステムである。

- **2026-05 · [DarkForest: Less Talk, Higher Accuracy for Multi-Agent LLMs](2026-2605.25188-darkforest-less-talk-higher-accuracy-for-multi-agent-llms.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  複数の大規模言語モデル（LLM）エージェントに同じ質問を解かせ、討論や相互修正を通じて回答を統合する方法は、単一モデルの誤りを発見できる可能性がある。論文は数学、コード生成、一般知識、科学、金融、法律の6ベンチマークで評価し、通信量の多い方式と比較して最大6.5倍のトークン使用量削減を報告する。

- **2026-05 · [C2CServe: Leveraging NVLink-C2C for Elastic Serverless LLM Serving on MIG](2026-2605.19481-c2cserve-serverless-mig-nvlink-c2c.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GH200のCPUメモリをNVLink-C2C経由の能動的な重み格納層として使い、MIGごとのHBM不足を回避するサーバレスLLM基盤。HybridGEMMと競合対応スケジューラで密モデルのコールドスタートを最大7.1倍短縮する。

- **2026-05 · [An Efficient and Privacy-Preserving Architecture for Cross-Institutional Collaborative RAG](2026-2605.25716-an-efficient-and-privacy-preserving-architecture-for-cross-institutional.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  特徴スクランブルとトークン置換で平文を出さずに注意計算を他機関ノードへ委譲する分散注意により、暗号方式の遅延なしに機関間協調RAGのプライバシーと実用スループットを両立させる枠組み。

- **2026-05 · [Adaptive Memory Decay for Log-Linear Attention](2026-2605.06946-adaptive-memory-decay-for-log-linear-attention.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  線形注意や状態空間モデルは過去を固定長の状態へ圧縮することで生成時の記憶量を一定にできるが、長い文脈の細かな情報を再び取り出すのが難しい。追加パラメータは全モデルの0.007%未満と報告する。

- **2026-04 · [Towards On-the-Fly Snapshot Memory Compression for Low-Latency Elastic Inference Serving Systems](2026-7c0010b95f86-towards-on-the-fly-snapshot-memory-compression-for-low-latency-elastic-i.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  スナップショットの保存と復元の経路へページ単位の圧縮を組み込んだCRIU-LZ4により、vLLMの起動を46〜59%短縮し、スナップショットを最大6倍小さくした研究。

- **2026-04 · [SLO-Guard: Crash-Aware, Budget-Consistent Autotuning for SLO-Constrained LLM Serving](2026-2604.17627-slo-guard-crash-aware-budget-consistent-autotuning-for-slo-constrained-l.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  落下する設定を制約違反として学習へ組み込む二段の自動調整で、vLLM設定探索の最良遅延は変えずに、固定の試行予算を速い領域へ一貫して配分できるようにする研究。

- **2026-04 · [Serving Chain-structured Jobs with Large Memory Footprints with Application to Large Foundation Model Serving](2026-2604.14993-serving-chain-structured-jobs-with-large-memory-footprints-with-application-to-large-foundation-model-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分散パイプライン型の大規模言語モデル推論を、モデルブロック配置、鍵値キャッシュ容量配分、オンライン負荷分散からなるサーバ鎖構成問題として定式化し、実サービング評価で平均応答時間を六十三から七十七パーセント削減する。

- **2026-04 · [Scheduling the Unschedulable: Taming Black-Box LLM Inference at Scale](2026-2604.06970-scheduling-the-unschedulable-taming-black-box-llm-inference-at-scale.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  内部が見えない言語モデル接口の手前で利用者が行う制御を配分・順序付け・過負荷制御の三層に分け、出力長の粗い事前推定が無いと短い要求の尾遅延が約五・八倍に膨らむこと、三層の完全構成が均衡・高混雑で完了率と期限充足率をともに一〇〇パーセントに保つことを模擬提供者の実験で示した。

- **2026-04 · [Scalable Inference Architectures for Compound AI Systems: A Production Deployment Study](2026-2604.25724-scalable-inference-architectures-for-compound-ai-systems-a-production-de.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  複合AIシステムのファンアウトや連鎖コールドスタートを本番で測り、モデル単位の独立スケーリングと協調事前ウォームで尾側遅延を50%超減らし最大約3.9倍のスループットと30から40%の費用削減を得た、本番配備の研究。

- **2026-04 · [Large Language Models Explore by Latent Distilling](2026-2604.24927-large-language-models-explore-by-latent-distilling.md)**  
  実装：[✓](https://github.com/LinesHogan/tLLM) ・ リポジトリ内被引用：0  
  浅層→深層の表現遷移を予測する軽量モジュールの予測誤差を新規性としてデコードを誘導するサンプリング手法ESamp。バッチ共有のオンライン学習で並列候補が意味的に重ならないよう協調し、Pass@k効率と多様性をオーバーヘッド5%未満で改善した。

- **2026-04 · [GLM-5 Serving Parameter Tuning for OpenClaw: Single-Deployment MaaS Inference Optimization for Long-Context Agent Workloads](2026-2607.02518-glm-5-serving-parameter-tuning-for-openclaw-single-deployment-maas-infer.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長文脈エージェント負荷に合わせ、GLM-5サービングのチャンク化プリフィル・TP/PP配分・同時実行数を実測で調整した技術レポート。推奨構成3072／TP4／PP4／同時実行24は保守的基準比でスループット約11%増、平均TTFT 25.5%減、要求あたりコスト10.4%減を記録した。

- **2026-04 · [Fast Heterogeneous Serving: Scalable Mixed-Scale LLM Allocation for SLO-Constrained Inference](2026-2604.07472-fast-heterogeneous-serving-allocation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  異種GPU・モデル・TP/PP・ルーティングを制約認識型貪欲法で共同配置し、Azure トレース較正の大規模問題で1秒未満・厳密ソルバー比260倍超高速に実行可能解を得る。

- **2026-04 · [FaaSMoE: A Serverless Framework for Multi-Tenant Mixture-of-Experts Serving](2026-2604.26881-faasmoe-a-serverless-framework-for-multi-tenant-mixture-of-experts-servi.md)**  
  実装：[✓](https://github.com/Mhwwww/FaaSMoE) ・ リポジトリ内被引用：0  
  専門家をFaaS関数として切り出してテナント間で共有し、常駐メモリとCPUを全モデル複製方式の3分の1未満へ減らす、マルチテナント向けのサーバーレスな混合専門家サービング基盤。

- **2026-04 · [Distributed Generative Inference of LLM at Internet Scales with Multi-Dimensional Communication Optimization](2026-2604.21072-bloombee-internet-scale-distributed-inference.md)**  
  実装：[✓](https://github.com/ai-decentralized/BloomBee) ・ リポジトリ内被引用：0  
  一般インターネット上の異種GPU推論で、層配置・KV退避・マイクロバッチ・無損失活性値圧縮・帯域適応型投機デコードを組み合わせ、通信ホップ数・転送量・生成段数を共同削減する。

- **2026-04 · [Bridging CPU and GPU Autoscaling for Cost-Efficient Inference Serving](2026-d025f632227b-bridging-cpu-and-gpu-autoscaling-for-cost-efficient-inference-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  CPUの垂直スケーリング、GPU割合を変えながらのCPU・GPU間移行、水平スケーリングを1つの適応ループに統合し、プロセスのフォークと重み引き継ぎでコールドスタートなしに実行資源を切り替える推論サービングシステムVCGを提案し、SLO違反の最大8倍削減とコスト約60%削減を実機プロトタイプで示した研究。

- **2026-04 · [AUTOPOIESIS: A Self-Evolving System Paradigm for LLM Serving Under Runtime Dynamics](2026-2604.07144-autopoiesis-a-self-evolving-system-paradigm-for-llm-serving-under-runtim.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  既存のシステムは負荷に応じて配置計画を更新できても、その計画を作るアルゴリズム自体は事前に人間が設計した固定方針であることが多い。実行完了時間はそれぞれ平均27%、30%、44%短縮し、全体では平均34%、最大53%の改善を報告する。

- **2026-04 · [Adaptive Parallel Monte Carlo Tree Search for Efficient Test-time Compute Scaling](2026-2604.00510-adaptive-parallel-monte-carlo-tree-search-for-efficient-test-time-comput.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  成功候補を早期発見した場合に打ち切る「正の早期終了」は効果があるが、いくら探索しても十分な報酬に達しない要求には効かず、同時処理時の長い裾の遅延が残る。推論サーバーvLLMへ統合し、4基のNVIDIA H100でLlama-3.1-8B-InstructとQwen2.5-14B-Instructを評価した。

- **2026-04 · [Accuracy Is Speed: Towards Long-Context-Aware Routing for Distributed LLM Serving](2026-2604.15732-accuracy-is-speed-towards-long-context-aware-routing-for-distributed-llm.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  誤答の再試行を含めた正答までの時間を振り分けの目的にし、長さと言語から推した成功確率で遅延を割る軽い振り分けで、正答までの時間を負荷方式より最大三十一パーセント、固着方式より最大四十九パーセント改善し最終の成功率も最高になったと報告した。

- **2026-03 · [WWW.Serve: Interconnecting Global LLM Services through Decentralization](2026-2603.20661-www-serve-decentralized-global-llm-serving.md)**  
  実装：[✓](https://github.com/Infini-AI-Lab/WWW.Serve) ・ リポジトリ内被引用：0  
  信用量・持分証明・対戦評価・ゴシップ同期を組み合わせ、独立したLLM提供者が中央管理なしで要求を相互委譲しつつ、単一ノード比でSLO達成率最大1.5倍・遅延最大27.6%改善する。

- **2026-03 · [Towards Privacy-Preserving LLM Inference via Collaborative Obfuscation (Technical Report)](2026-2603.01499-towards-privacy-preserving-llm-inference-via-collaborative-obfuscation-t.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  入力とモデル重みを連動変換する共変難読化で、秘密のトークン置換を重みの中へ隠し、既存推論基盤のまま平文同等の効率と精度損失3.5%以下、反転攻撃でのトークン復元5%未満を両立したプライバシー保護推論。

- **2026-03 · [StreamWise: Serving Multi-Modal Generation in Real-Time at Scale](2026-2603.05800-streamwise-serving-multi-modal-generation-in-real-time-at-scale.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LLM単体の推論高速化が進んでも、音声・画像・動画を含む生成アプリケーションのエンドツーエンド遅延が同じ割合で短縮するわけではない。ポッドキャスト動画のように、ユーザーが再生を開始した直後から映像を継続供給するには、全動画の生成完了を待つバッチ方式では不十分である。

- **2026-03 · [S-HPLB: Efficient LLM Attention Serving via Sparsity-Aware Head Parallelism Load Balance](2026-2603.10353-s-hplb-efficient-llm-attention-serving-via-sparsity-aware-head-paralleli.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  注意行列の全要素を計算せず重要なトークンだけを残す疎注意（sparse 注意機構）は有効だが、各注意ヘッドに同じトークン数を割り当てると、少数のトークンで十分なヘッドには過剰計算を与え、多くのトークンを必要とするヘッドでは重要な情報を捨てる。

- **2026-03 · [ParetoBandit: Budget-Paced Adaptive Routing for Non-Stationary LLM Serving](2026-2604.00136-paretobandit-budget-paced-adaptive-routing-for-non-stationary-llm-servin.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  予算上限を閉ループで守る主双対ペーサーと幾何的忘却を持つ文脈付きバンディットで、価格変動や密かな品質低下や新モデル追加に運用中適応するLLMルーター。

- **2026-03 · [Parallel In-context Learning for Large Vision Language Models](2026-2603.16092-parallel-in-context-learning-for-large-vision-language-models.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LLaVA-OV-7BのMI-Bench-ICLで、例示数8→16→32に増やすと入力長は23,318→44,027→84,959トークン、平均遅延は1.004→2.376→3.479秒へ増加する。各群の予測を重み付き専門家積（weighted product of エキスパート、PoE）で統合し、全例示を一度に読んだときの分布を近似する。

- **2026-03 · [Improving LLM performance through black-box online tuning: a case for inference-time optimization](2026-2603.11340-improving-llm-performance-through-black-box-online-tuning-a-case-for-inf.md)**  
  実装：[✓](https://github.com/Seoulsim2/SLO-Tuner) ・ リポジトリ内被引用：0  
  公開APIの測定だけを使うブラックボックスな山登り制御で同時実行・バッチ・投機幅を調整し、p99目標を満たす有効スループットを最大化するサービング調整器SLO-Tuner。

- **2026-03 · [Duration Aware Scheduling for ASR Serving Under Workload Drift](2026-2603.11273-duration-aware-scheduling-for-asr-serving-under-workload-drift.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  提案するのは、短い要求を先に処理する最短仕事優先（Shortest Job First、SJF）と、待ち時間に応じて長い要求の優先度を上げる最高応答比率優先（Highest Response Ratio Next、HRRN）である。

- **2026-03 · [Compute-Optimal Resource Allocation for Distributed Large Language Model Inference in Cloud-Scale Intelligent Systems](2026-bbf3ba61cdaa-compute-optimal-resource-allocation-for-distributed-large-language-model.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模言語モデル（LLM）の推論時に、複数の候補回答を生成して最良の回答を選ぶ手法は、単一の貪欲復号より高い正答率を得られる場合がある。Mistral-7B-v0.1とNVIDIA A4000を使った評価では、GSM8K正答率が固定best-of-16の65.1%から67.2%へ上がり、1,000要求当たり費用は0.85ドルから0.52ドルへ下がった。

- **2026-03 · [COHORT: Hybrid RL for Collaborative Large DNN Inference on Multi-Robot Systems Under Real-Time Constraints](2026-2603.10436-cohort-hybrid-rl-for-collaborative-large-dnn-inference-on-multi-robot-sy.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  視覚言語モデルのモジュールを異種ロボット群へ分散する際の実行場所を、オークション収集データによるオフライン学習と制約付きマルチエージェントPPOのオンライン適応で決めることで、実機でフレームレートと締切の同時充足率を最大約2.5倍へ高め、バッテリー消費を抑えた協調推論の枠組み。

- **2026-03 · [CALVO: Improve Serving Efficiency for LLM Inferences with Intense Network Demands](2026-2603.21257-calvo-network-aware-kv-loading-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  遠隔KV読み込みを独立した非同期段階へ分離し、通信時間と計算時間を合わせた要求費用で順序付けすることで、長文脈の高キャッシュ再利用環境で平均最初のトークン時間を81.3%以上短縮し、期限達成率を最大61.67%改善する。

- **2026-02 · [Token Management in Multi-Tenant AI Inference Platforms](2026-2603.00356-token-management-in-multi-tenant-ai-inference-platforms.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  推論容量をトークン処理量、鍵値キャッシュ、同時実行数の三単位の利用権利として定式化し、等級と借金に基づく優先度で受け入れを制御することで、過負荷時も保護対象の遅延を一・二秒未満に保ち、弾力的な作業間で公平な配分へ収束させた。

- **2026-02 · [StreamServe: Adaptive Speculative Flows for Low-Latency Disaggregated LLM Serving](2026-2604.09562-streamserve-adaptive-speculative-flows-for-low-latency-disaggregated-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分離型プリフィル・デコード上で、複数指標による要求ルーティングと実行時適応する投機深度を閉ループ連携し、4×A800評価でテンソル並列vLLM比の平均レイテンシ15.75倍短縮・平均スループット4.4倍を報告する。

- **2026-02 · [Multi-Layer Scheduling for MoE-Based LLM Reasoning](2026-2602.21626-multi-layer-scheduling-moe-reasoning.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Gimbalは、MoEサービングで実測KV使用量から要求の送り先、入力長からエンジン内の実行順、専門家の活性頻度と層間依存からGPU配置を決め、容量偏り・先頭待ち・専門家集中をまとめて減らす三層スケジューラ。

- **2026-02 · [LoRA-Squeeze: Simple and Effective Post-Tuning and In-Tuning Compression of LoRA Modules](2026-2602.10993-lora-squeeze-simple-and-effective-post-tuning-and-in-tuning-compression-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  したがって、配布後の保存量、読み込みと切り替えの費用、複数アダプタをまとめて扱うサービングでのバッチ形成のしやすさは、すべて配布時のランクで決まる。

- **2026-02 · [ExpertWeaver: Unlocking the Inherent MoE in Dense LLMs with GLU Activation Patterns](2026-2602.15521-expertweaver-unlocking-the-inherent-moe-in-dense-llms-with-glu-activatio.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  密なモデルのGLUゲート活性パターンを観測し、常時活性なニューロンを共有エキスパートへ、タスク特化の共活性ニューロンをルーティング先エキスパートへ束ねることで、学習なしに密モデルをMoEへ変換する方式。

- **2026-02 · [Dynamic Micro-Batch and Token-Budget Scheduling for IoT-Scale Pipeline-Parallel LLM Inference](2026-4b60583e1d6f-dynamic-micro-batch-and-token-budget-scheduling-for-iot-scale-pipeline-p.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  4ノードのパイプライン並列LLM推論で、入力処理と逐次生成の負荷不均衡・通信待ちを減らすため、トークン予算とマイクロバッチ数を同時に動的調整するスケジューラを提案。RTX 4070 12GB×4、Llama-2-13BとQwen2.5-14B、100/1000Mbpsのネットワークで評価。

- **2026-02 · [Data-Driven Optimization of GPU efficiency for Distributed LLM Adapter Serving](2026-2602.24044-data-driven-optimization-of-gpu-efficiency-for-distributed-llm-adapter-s.md)**  
  実装：[✓](https://github.com/FerranAgulloLopez/DistributedEfficientAdapterLLMServing) ・ リポジトリ内被引用：0  
  デジタルツインで量産した性能データでスループットと飢餓を予測するモデルを学び、貪欲配置でアダプターを詰め込む方式。必要GPU数を平均60パーセント削減した。

- **2026-02 · [Bit-serial Acceleration of LLM Inference with Mixture-of-Datatype Quantization](2026-be8124062d48-bit-serial-acceleration-of-llm-inference-with-mixture-of-datatype-quanti.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は、言語モデルの重みと鍵・値キャッシュ（KVキャッシュ）の双方を3〜4ビット程度に圧縮しても推論品質を保ち、その圧縮表現を16ビット浮動小数点へ全面展開せず計算できる専用ハードウェアを設計する研究である。端末向け単一バッチでは、損失なしの設定でFP16専用アクセラレータに対し識別課題2.1倍、生成課題2.4倍の平均高速化を報告する。

- **2026-01 · [STIP: Three-Party Privacy-Preserving and Lossless Inference for Large Transformers in Production](2026-55b2ea8d5d29-stip-three-party-privacy-preserving-and-lossless-inference-for-large-tra.md)**  
  実装：[✓](https://github.com/yuanmu97/secure-transformer-inference) ・ リポジトリ内被引用：0  
  モデル開発者、クラウド、利用者の三者構成で、重みと埋め込みを特徴空間のランダム置換で変換してクラウドへ渡し、暗号計算なしに無損失でプライバシーを守り、本番でも遅延増12%で動く推論方式。

- **2026-01 · [Mico: efficient query scheduling for multi-cloud deployed LLM inference service](2026-e363df893fb4-mico-efficient-query-scheduling-for-multi-cloud-deployed-llm-inference-s.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  クラウド間で要求を均等に割り当てても、生成長が偏れば処理終了までの時間に差が生じる。3クラウド・200要求・バッチサイズ3の代表条件では、要求数ベースの固定バッチ方式と比べて累積KVキャッシュ長が44.89%減り、システム全体の要求処理スループットが1.79倍となる。

- **2026-01 · [A BERTology View of LLM Orchestrations: Token- and Layer-Selective Probes for Efficient Single-Pass Classification](2026-2601.13288-a-bertology-view-of-llm-orchestrations-token-and-layer-selective-probes-.md)**  
  実装：[✓](https://github.com/gmeyoyan/LLM-Probing-Classifiers) ・ リポジトリ内被引用：0  
  別ガードモデルを呼ばず、凍結したサービングモデルの全層・全トークンの隠れ状態を2段階で学習的に集約する軽いプローブで、生成と同じ順伝播の中で安全性や感情の分類まで済ませる再利用方式。

### 2年前（2025-01〜2025-12）

- **2025-11 · [Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving](2024-2407.00079-mooncake-kvcache-centric-disaggregated-architecture.md)**  
  実装：[✓](https://github.com/kvcache-ai/Mooncake) ・ リポジトリ内被引用：335  
  Mooncakeは、大規模言語モデル（Large Language モデル、LLM）の推論サービスで、GPUの計算能力とメモリを同時に効率よく使うための分散サービング基盤である。中心にあるのは、KVの所在と移動費用を知る全体スケジューラ（Global Scheduler）であるConductorである。

- **2025-11 · [Continnum: Efficient and Robust Multi-Turn LLM Agent Scheduling with KV Cache Time-to-Live](2025-2511.02230-continuum-agent-kv-cache-ttl-scheduling.md)**  
  実装：[✓](https://github.com/Hanchenli/vllm-continuum) ・ リポジトリ内被引用：87  
  ツール呼出しを挟む多ターンLLMエージェントで、ツール待ち時間・KV再構築費用・残りターンを見てKVキャッシュの保持期限を動的に決め、短い待ちではGPUに固定し長い待ちでは解放してターン間待ちを減らすスケジューラ。

- **2025-08 · [InternVL3.5: Advancing Open-Source Multimodal Models in Versatility, Reasoning, and Efficiency](2025-2508.18265-internvl3-5-advancing-open-source-multimodal-models-in-versatility-reaso.md)**  
  実装：[✓](https://github.com/OpenGVLab/InternVL) ・ リポジトリ内被引用：84  
  推論効率に直接関係する二つの提案は、視覚解像度ルータ（Visual Resolution Router; ViR）と視覚・言語分離配置（Decoupled Vision-Language Deployment; DvD）である。最後の値は通常配置の4.05倍である。

- **2025-02 · [Autellix: An Efficient Serving Engine for LLM Agents as General Programs](2025-2502.13965-autellix-agent-program-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：78  
  エージェントのLLM呼び出しをプログラム単位で追跡し、累積サービス時間と動的DAGの重要経路近似で優先順位を付け、KV局所性を保つ複数GPUルーティングまで組み合わせてプログラム全体の待ち時間を削減する。

- **2025-04 · [MegaScale-Infer: Serving Mixture-of-Experts at Scale with Disaggregated Expert Parallelism](2025-2504.02263-megascale-infer-disaggregated-expert-parallelism.md)**  
  実装：✓ ・ リポジトリ内被引用：73  
  注意機構とMoE専門家FFNを別GPU群へ分離し、複数注意レプリカから専門家要求を集約して大きな専門家バッチを作り、専用多対多RDMA通信とピンポン型パイプラインで通信を隠す大規模MoEサービング方式。

- **2025-08 · [Strata: Hierarchical Context Caching for Long Context Language Model Serving](2025-2508.18572-strata-hierarchical-context-caching-for-long-context-language-model-serv.md)**  
  実装：✓ ・ リポジトリ内被引用：63  
  GPUに載りきらない接頭辞KVをCPUやSSDへ置くだけでは、復帰時の小ページ転送とロード待ちが性能を支配する。StrataはGPU支援転送、階層別メモリ配置、I/Oを資源として扱う要求スケジューリングを一体化する。

- **2025-01 · [AdaServe: Accelerating Multi-SLO LLM Serving with SLO-Customized Speculative Decoding](2025-2501.12162-adaserve-multi-slo-speculative-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：46  
  GPU検証予算を各リクエストのSLO達成用トークンへ優先配分し、残余をスループット向上へ回す投機的デコード配信で、SLO違反を最大4.3倍削減する。

- **2025-02 · [LServe: Efficient Long-sequence LLM Serving with Unified Sparse Attention](2025-2502.14866-lserve-efficient-long-sequence-llm-serving-with-unified-sparse-attention.md)**  
  実装：[✓](https://github.com/mit-han-lab/omniserve) ・ リポジトリ内被引用：43  
  長文LLMでは、プリフィルでは系列長に対して二乗で増える注意計算、デコードでは過去KVを毎トークン読み直すメモリ帯域が別々の律速になる。LServeは両者をブロック疎注意（block-sparse 注意機構）という共通の実行形式へ落とし、オフラインで決めるストリーミングヘッドと、実行時に選ぶ重要KVページを同じカーネル群で処理する。

- **2025-10 · [Aegaeon: Effective GPU Pooling for Concurrent LLM Serving on the Market](2025-3731569.3764815-aegaeon-gpu-pooling.md)**  
  実装：✓ ・ リポジトリ内被引用：41  
  トークン単位の先取り自動スケーリングと高速モデル切替で多数LLMをGPUプールへ集約し、実運用でGPU数を82%削減したマルチモデル推論基盤。

- **2025-05 · [Prism: Unleashing GPU Sharing for Cost-Efficient Multi-LLM Serving](2025-2505.04021-prism-gpu-sharing-multi-llm-serving.md)**  
  実装：[✓](https://github.com/ovg-project/kvcached) ・ リポジトリ内被引用：39  
  GPU物理メモリをモデル横断で動的再配分し、空間共有と時間共有を負荷に応じて切り替える多モデル提供基盤。

- **2025-04 · [SLOs-Serve: Optimized Serving of Multi-SLO LLMs](2025-2504.08784-slos-serve-multi-slo-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：37  
  段階別SLOを動的計画法で扱い、チャンク化プリフィル・投機的デコード・入場制御・レプリカルーティングを統合してGPU当たり容量を平均2.2倍改善する。

- **2025-02 · [SageServe: Optimizing LLM Serving on Cloud Data Centers with Forecast Aware Auto-Scaling](2025-2502.14617-sageserve-multi-timescale-cloud-autoscaling.md)**  
  実装：[✓](https://github.com/shashwatj07/SageServe) ・ リポジトリ内被引用：35  
  対話型と非対話型の要求を統合GPUプールで共有し、地域間ルーティング、需要予測、整数線形計画、遅延実行を異なる時間尺度で連携させる。Office 365の本番トレースでSLOを維持しつつGPU時間を最大25%削減した。

- **2025-04 · [JITServe: SLO-aware LLM Serving with Imprecise Request Information](2025-2504.20068-jitserve-slo-aware-llm-serving-with-imprecise-request-information.md)**  
  実装：✓ ・ リポジトリ内被引用：34  
  不確かな出力長と依存関係を逐次更新し、期限達成に必要な最小帯域で要求を選ぶことで、サービス有効処理量を1.4〜6.3倍へ改善する。

- **2025-08 · [Prefill-Decode Aggregation or Disaggregation? Unifying Both for Goodput-Optimized LLM Serving](2025-2508.01989-taichi-unified-prefill-decode-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：32  
  プリフィル重視/デコード重視インスタンスを混在させ、要求ごとのTTFT・TPOT余裕を別要求へ移すことで集約型と分離型を統一するLLM配信基盤。既存集約型比9〜47%、分離型比29〜77%グッドプットを改善する。

- **2025-02 · [HexGen-2: Disaggregated Generative Inference of LLMs in Heterogeneous Environment](2025-2502.07903-hexgen-2.md)**  
  実装：✓ ・ リポジトリ内被引用：31  
  異種GPU上の事前充填・復号分離を、グラフ分割と最大流で段階別並列化・資源配置・KV転送まで共同最適化するLLMサービング方式。

- **2025-04 · [semi-PD: Towards Efficient LLM Serving via Phase-Wise Disaggregated Computation and Unified Storage](2025-2504.19867-semi-pd-phase-wise-disaggregated-unified-storage.md)**  
  実装：✓ ・ リポジトリ内被引用：29  
  入力処理と逐次生成の計算をSM単位で分離しつつ高帯域メモリを共有し、完全分離方式のKV転送と保存容量の偏りを除いてエンドツーエンド遅延を最大2.58倍改善する。

- **2025-04 · [Optimizing LLM Inference: Fluid-Guided Online Scheduling with Memory Constraints](2025-2504.11320-fluid-guided-online-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：28  
  流体平衡からデコード進捗区間ごとのGPU常駐構成を見積もり、WAIT/Nested WAITで制御する。未知の出力長は予測せず、生成を継続する残存要求を段階分類してKV追い出し連鎖を抑えるスケジューラ。

- **2025-02 · [Universal Model Routing for Efficient LLM Inference](2025-2502.08773-universal-model-routing-for-efficient-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：28  
  新LLMを代表プロンプト群へのクラスタ別誤差ベクトルで表現し、ルータ再学習なしで動的モデルプールへ追加するUniRouteが、30超の未観測LLMを含む評価でK-NN/ZeroRouterを上回る。

- **2025-02 · [ModServe: Modality- and Stage-Aware Resource Disaggregation for Scalable Multimodal Model Serving](2025-2502.00937-modserve.md)**  
  実装：✓ ・ リポジトリ内被引用：28  
  画像処理・画像符号化とテキスト生成を独立プールへ分離し、モダリティ別ルーティングと自動拡縮でLMMの末尾遅延とGPU費用を削減する。

- **2025-01 · [Efficiently Serving Large Multimodal Models Using EPD Disaggregation](2025-2501.05460-efficiently-serving-large-multimodal-models-using-epd-disaggregation.md)**  
  実装：[✓](https://github.com/vbdi/epdserve) ・ リポジトリ内被引用：28  
  本論文は大規模マルチモーダルモデル（Large Multimodal モデル、LMM）の推論を、マルチモーダル符号化（Encode、E）、事前入力処理（プリフィル、P）、逐次復号（デコード、D）の三段階に分離するEPD分離（EPD Disaggregation）を提案する。

- **2025-05 · [AReaL: A Large-Scale Asynchronous Reinforcement Learning System for Language Reasoning](2025-2505.24298-areal-a-large-scale-asynchronous-reinforcement-learning-system-for-langu.md)**  
  実装：[✓](https://github.com/inclusionAI/AReaL) ・ リポジトリ内被引用：26  
  AReaLは、長い推論列を生成する大規模推論モデル（大規模推論モデル（Large Reasoning モデル; LRM））の強化学習（強化学習（reinforcement learning; RL））で、ロールアウト生成とパラメータ更新を同じバッチ障壁で交互実行する同期方式をやめ、生成GPU群と学習GPU群を完全に分離する学習システムである。

- **2025-01 · [DeepServe: Serverless Large Language Model Serving at Scale](2025-2501.14417-deepflow-serverless-llm-serving-at-scale.md)**  
  実装：✓ ・ リポジトリ内被引用：26  
  要求・ジョブ・タスク抽象、NPU中心FlowServe、KV局所性とPD構成を統合した分散スケジューラ、NPU-fork等の高速スケールを組み合わせたHuawei Cloud本番サーバーレスLLM基盤。

- **2025-10 · [Pie: A Programmable Serving System for Emerging LLM Applications](2025-2510.24051-pie-a-programmable-serving-system-for-emerging-llm-applications.md)**  
  実装：[✓](https://github.com/pie-project/pie) ・ リポジトリ内被引用：24  
  生成ループを細粒度APIへ分解し、Wasm inferletがKV・復号・入出力を直接制御しつつ適応一括処理でGPU効率を維持するプログラマブルLLMサービング基盤。

- **2025-07 · [Nexus: Proactive Intra-GPU Disaggregation of Prefill and Decode in LLM Serving](2025-2507.06608-nexus-proactive-intra-gpu-disaggregation.md)**  
  実装：✓ ・ リポジトリ内被引用：23  
  同一GPU内でプリフィル/デコードをproactiveにSM分割し、計算飽和とメモリ帯域競合をモデル化してvLLM比最大2.2倍スループット・20倍TTFT改善を達成する。

- **2025-03 · [throttLL’eM: Predictive GPU Throttling for Energy Efficient LLM Inference Serving](2025-778bb2a31fb4-throttll-em-predictive-gpu-throttling-for-energy-efficient-llm-inference.md)**  
  実装：[✓](https://github.com/WilliamBlaskowicz/throttLL-eM) ・ リポジトリ内被引用：23  
  固定した最大周波数でGPUを動かすと低負荷時に余分な電力を使うが、単純に周波数を下げると同時要求数やKVキャッシュ量が増えたとき遅延が悪化する。著者らは、要求の生成長を予測し、将来の各復号反復におけるバッチサイズとKVキャッシュ使用量を推定する。

- **2025-02 · [HydraServe: Minimizing Cold Start Latency for Serverless LLM Serving in Public Clouds](2025-2502.15524-hydraserve-serverless-cold-start.md)**  
  実装：[✓](https://github.com/LLMServe/hydraserve) ・ リポジトリ内被引用：23  
  起動時だけモデル層を複数サーバーへ分散して帯域を束ね、重み取得・GPU転送・実行環境初期化を重ね、起動後にワーカーを集約することでサーバーレスLLMのコールドスタートを1.7〜4.7倍短縮する。

- **2025-02 · [Demystifying Cost-Efficiency in LLM Serving over Heterogeneous GPUs](2025-2502.00722-demystifying-cost-efficiency-in-llm-serving-over-heterogeneous-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：23  
  次に、どのGPUを何台借りるか、各GPU群にモデルを何個複製しどの並列方式で載せるか、要求種別をどの複製へ何割ずつ振り分けるかを、価格上限と実際のGPU在庫を制約にした混合整数線形計画（Mixed-Integer Linear Programming; MILP）として表す。

- **2025-04 · [Towards High-Goodput LLM Serving with Prefill-decode Multiplexing](2025-2504.14489-towards-high-goodput-llm-serving-with-prefill-decode-multiplexing.md)**  
  実装：[✓](https://github.com/ykcombat/sglang/tree/slo_config) ・ リポジトリ内被引用：21  
  前者は大きな行列積を実行しやすい一方、後者は各反復で重みとキャッシュを読み出すためメモリ帯域の制約を受けやすい。両段階を別々のGPUへ割り当てる分離配信は干渉を避けられるが、要求が片方に偏ると計算資源が遊休し、キャッシュの保存先も分かれる。

- **2025-02 · [AIBrix: Towards Scalable, Cost-Effective Large Language Model Inference Infrastructure](2025-2504.03648-aibrix-towards-scalable-cost-effective-large-language-model-inference-in.md)**  
  実装：[✓](https://github.com/vllm-project/aibrix) ・ リポジトリ内被引用：21  
  GPU利用率のみで自動スケーリングすれば、入力長と出力長の差、復号負荷、KV容量圧迫を適切に反映できない。提案は、Kubernetesによる粗粒度資源管理を残しつつ、LLMのトークン処理量・接頭辞一致・KV使用量・アダプター配置・GPU別費用を観測する仕組みを導入する。

- **2025-04 · [LLM推論とAIエージェント向けスループット最適スケジューリング](2025-2504.07347-throughput-optimal-scheduling-llm-inference-ai-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：20  
  混合バッチを仕事で埋める方式がいつ最大処理量を達成するかを待ち行列理論で証明し、AIエージェントの分岐処理網への拡張と、成立しない経路構造・運用制約も示す。

- **2025-02 · [λScale: Enabling Fast Scaling for Serverless Large Language Model Inference](2025-2502.09922-lambdascale-serverless-fast-scaling.md)**  
  実装：[✓](https://github.com/lambda-scale/lambda-scale) ・ リポジトリ内被引用：20  
  モデル重みをRDMAで多段配信し、全重みの到着を待たず受信済み層から分散推論を始めるサーバレス拡張方式。実負荷トレースで末尾TTFTを最大5倍改善し、累積GPU資源を最大31.3%削減する。

- **2025-05 · [PrefillOnly: An Inference Engine for Prefill-only Workloads in Large Language Model Applications](2025-2505.07203-prefillonly-an-inference-engine-for-prefill-only-workloads-in-large-language-model-applications.md)**  
  実装：✓ ・ リポジトリ内被引用：19  
  PrefillOnlyはこの出力が一トークンで終了する要求を別の負荷クラスとして定義し、通常の生成要求と同じエンジンで処理する無駄を削減する。提案は大きく二つある。結果として、比較方式より1.4～4.0倍の要求到着率を、平均遅延と99パーセンタイル遅延を悪化させずに処理できる領域があった。

- **2025-02 · [ThunderServe: High-performance and Cost-efficient LLM Serving in Cloud Environments](2025-2502.09334-thunderserve-high-performance-and-cost-efficient-llm-serving-in-cloud-en.md)**  
  実装：✓ ・ リポジトリ内被引用：19  
  ThunderServeは、同種の高性能GPUを大量に確保できない環境で、大規模言語モデル（LLM）の推論を低コストかつ高いサービス水準で提供する分散サービング方式である。

- **2025-12 · [TraCT: Disaggregated LLM Serving with CXL Shared Memory KV Cache at Rack-Scale](2025-2512.18194-tract-rack-scale-cxl-shared-kv.md)**  
  実装：✓ ・ リポジトリ内被引用：18  
  CXL Type-3共有メモリをプリフィル・デコード間KV転送路とラック共有接頭辞キャッシュに兼用し、GPU–CXL直接DMAでRDMAのNICホップを除去するサービング方式。

- **2025-08 · [LLM Serving Optimization with Variable Prefill and Decode Lengths](2025-2508.06133-llm-serving-optimization-variable-prefill-decode-lengths.md)**  
  実装：✓ ・ リポジトリ内被引用：18  
  要求ごとのプリフィル長とデコード長を考慮し、KV容量を守るバッチをF指標で選ぶスケジューラ。Vidur時間モデルでは混合2000要求の平均遅延をFCFS比4.87倍改善した。

- **2025-03 · [Injecting Adrenaline into LLM Serving: Boosting Resource Utilization and Throughput via Attention Disaggregation](2025-2503.20552-adrenaline.md)**  
  実装：[✓](https://github.com/ASISys/Adrenaline) ・ リポジトリ内被引用：18  
  デコード注意をプリフィルGPUの余剰HBMへ動的に移し、低遅延同期・GPU資源分割・負荷連動制御で分離配信の資源偏りを解消する。

- **2025-01 · [Locality-aware Fair Scheduling in LLM Serving](2025-2501.14312-locality-aware-fair-scheduling-dlpm.md)**  
  実装：✓ ・ リポジトリ内被引用：18  
  クライアントごとの累積サービス量に上限付きのずれを許し、その範囲内ではキャッシュ済みプレフィックスと最も長く一致するリクエストを優先して、公平性を保ちながら再利用率を上げるスケジューラ。分散構成では振り分け側にも同じ不足量の仕組みを置き、局所性と負荷分散を両立させる。

- **2025-09 · [Parallax: Efficient LLM Inference Service over Decentralized Environment](2025-2509.26182-parallax-decentralized-heterogeneous-serving.md)**  
  実装：[✓](https://github.com/GradientHQ/parallax) ・ リポジトリ内被引用：17  
  地理的に離れた異種GPUでモデル層を地域・VRAM・計算性能に合わせて配置し、GPUごとの処理時間と通信遅延から要求ごとの層経路を選ぶことで、遅いGPU・低速回線によるパイプライン待ちを減らす分散LLMサービング。

- **2025-06 · [WindServe: Efficient Phase-Disaggregated LLM Serving with Stream-based Dynamic Scheduling](2025-8e0fd88d7ddc-windserve-efficient-phase-disaggregated-llm-serving-with-stream-based-dy.md)**  
  実装：✓ ・ リポジトリ内被引用：17  
  DistServeやSplitwiseのように別GPUへ二段階を分離すれば互いの干渉を抑えられるが、プリフィル GPUが混雑しデコード GPUが遊休になる場合、あるいは逆にデコード GPUがKVキャッシュで満杯なのにプリフィル GPUが空く場合、固定役割は資源を無駄にする。

- **2025-06 · [SLED: A Speculative LLM Decoding Framework for Efficient Edge Serving](2025-2506.09397-sled-a-speculative-llm-decoding-framework-for-efficient-edge-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：17  
  通常の投機的復号（投機的復号）は、小型モデルが複数候補を提案し、大型モデルが一回の前向き計算で受理・棄却を判定する。

- **2025-12 · [TokenScale: Timely and Accurate Autoscaling for Disaggregated LLM Serving with Token Velocity](2025-2512.03416-tokenscale-token-velocity-disaggregated-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：16  
  プリフィル・通信・デコードを共通の「トークン速度」で観測し、突発負荷では既存デコードGPUを一時的なプリフィル処理へ転用して、新規GPU起動の遅れを埋める自動スケーリング方式。

- **2025-08 · [Huawei Cloud Model-as-a-Service on the CloudMatrix384 SuperPod](2025-2508.02520-huawei-cloud-model-as-a-service-on-the-cloudmatrix384-superpod.md)**  
  実装：✓ ・ リポジトリ内被引用：16  
  xDeepServe（XDS）は、Huawei Cloudが大規模Mixture-of-Experts（MoE）モデルを提供するためのモデル-as-a-Service（MaaS）配信システムである。

- **2025-06 · [Beyond the Buzz: A Pragmatic Take on Inference Disaggregation](2025-2506.05508-beyond-the-buzz-a-pragmatic-take-on-inference-disaggregation.md)**  
  実装：✓ ・ リポジトリ内被引用：16  
  二つの段階を同じGPU群で混在させる同居方式は、片方を最適化するともう片方が悪化しやすい。

- **2025-03 · [Seesaw: High-throughput LLM Inference via Model Re-sharding](2025-2503.06433-seesaw-high-throughput-llm-inference-via-model-re-sharding.md)**  
  実装：✓ ・ リポジトリ内被引用：16  
  プリフィルとデコードでモデルの並列分割を動的に切り替え、CPU階層KVバッファと遷移最小化で再配置費用を償却し、vLLM比最大1.78倍・平均1.36倍のスループットを達成する。

- **2025-01 · [Hierarchical Autoscaling for Large Language Model Serving with Chiron](2025-2501.08090-chiron-hierarchical-autoscaling.md)**  
  実装：✓ ・ リポジトリ内被引用：16  
  対話型リクエストの遅延目標を守りながら余ったGPU容量をバッチリクエストへ使うため、各GPUで同時処理するリクエスト数を素早く増減する制御と、クラスタ全体のGPUインスタンス数を遅い周期で増減する制御を分けたLLM自動スケーラ。

- **2025-10 · [Accelerating Diffusion LLM Inference via Local Determinism Propagation](2025-2510.07081-accelerating-diffusion-llm-inference-via-local-determinism-propagation.md)**  
  実装：[✓](https://github.com/friedrichor/LocalLeap) ・ リポジトリ内被引用：15  
  マスクを順に外す標準的な復号では、各反復で最も確信度の高い一位置だけを確定する保守的方式が品質維持のために用いられる。LLaDA-8B-InstructのGSM8K・生成長512では、逐次確定の7.76トークン/秒を53.82トークン/秒へ、反復512回を73回へ削減し、正答率は78.24%から78.54%であった。

- **2025-11 · [Chameleon: Adaptive Caching and Scheduling for Many-Adapter LLM Inference Environments](2024-2411.17741-chameleon-adapter-caching-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：14  
  多数LoRA提供で生じるアダプタ転送競合と要求時間のばらつきを、動的GPUアダプタキャッシュとサイズ認識型複数キュースケジューリングの協調で抑え、高負荷時のP99初回トークン時間を80.7%削減する。

- **2025-07 · [PolyServe: Efficient Multi-SLO Serving at Scale](2025-2507.17769-polyserve-efficient-multi-slo-serving-at-scale.md)**  
  実装：✓ ・ リポジトリ内被引用：14  
  PolyServeは、LLM配信サービスに複数の遅延保証階層がある場合に、要求をどのサーバへ送るか、各階層へ何台のサーバを割り当てるかを共同で制御する方式である。SLO達成率90%の点で、既存方式に対する有効処理量（有効スループット）はプリフィル・デコード分離構成で平均1.23倍、同居構成で平均1.18倍である。

- **2025-04 · [Apt-Serve: Adaptive Request Scheduling on Hybrid Cache for Scalable LLM Inference Serving](2025-2504.07494-apt-serve-hybrid-cache-adaptive-scheduling.md)**  
  実装：[✓](https://github.com/eddiegaoo/Apt-Serve) ・ リポジトリ内被引用：14  
  KVキャッシュと半分の容量で済む隠れ状態キャッシュを反復ごとに切り替え、待機時間・メモリ量に基づく近似比2の適応バッチ編成でTTFTのSLO崩壊を抑え、有効スループットをvLLM比最大8.8倍へ高める。

- **2025-03 · [Teola: Towards End-to-End Optimization of LLM-based Applications](2024-2407.00326-teola.md)**  
  実装：[✓](https://github.com/NetX-lab/Ayo) ・ リポジトリ内被引用：14  
  LLMアプリをプリミティブ依存グラフへ分解し、モジュール横断の並列化・パイプライン化とトポロジ認識バッチングでエンドツーエンド遅延を短縮する。

- **2025-02 · [EcoServe: Designing Carbon-Aware AI Inference Systems](2025-2502.05043-ecoserve-carbon-aware-ai-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：14  
  運用時炭素と製造由来炭素を同時最適化し、4Rと整数線形計画でLLM配信の総炭素をSLO維持のまま最大47%削減するEcoServe。

- **2025-04 · [FlowKV: A Disaggregated Inference Framework with Low-Latency KV Cache Transfer and Load-Aware Scheduling](2025-2504.03775-flowkv-low-latency-transfer-load-aware.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  KVキャッシュを連続セグメントへ寄せてNCCL転送をまとめ、全体負荷に応じてプリフィル／デコード役割も切り替える分離推論基盤。転送遅延を最大96.8%削減し、LongBenchで15.2〜48.9%短縮。

- **2025-02 · [OmniRouter: Budget and Performance Controllable Multi-LLM Routing](2025-2502.20576-omnirouter-budget-and-performance-controllable-multi-llm-routing.md)**  
  実装：[✓](https://github.com/dongyuanjushi/OmniRouter) ・ リポジトリ内被引用：13  
  評価では、MMLU、GPQA-Diamond、Math-500、GSM8Kの合計2,698問（本文では約2.7千問）を10モデルに割り当て、OmniRouterが正答率75.19%、一問当たりの金銭費用0.0515ドルを報告した。

- **2025-10 · [MX+: Pushing the Limits of Microscaling Formats for Efficient Large Language Model Serving](2025-2510.14557-mx-pushing-the-limits-of-microscaling-formats-for-efficient-large-langua.md)**  
  実装：✓ ・ リポジトリ内被引用：12  
  しかし4ビットの浮動小数点形式では、活性の一部に現れる極端に大きな値が量子化尺度を押し上げ、他の値がゼロへ丸められることがある。

- **2025-08 · [Kairos: Low-latency Multi-Agent Serving with Shared LLMs and Excessive Loads in the Public Cloud](2025-2508.06948-kairos-multi-agent-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：12  
  動的ワークフローから残り遅延分布を学習して短く完了しやすいエージェントを優先し、将来KVメモリ需要を時間枠で予測してLLM実体へ配置するマルチエージェント配信基盤。

- **2025-05 · [SpecEdge: Scalable Edge-Assisted Serving Framework for Interactive LLMs](2025-2505.17052-specedge-edge-assisted-speculative-serving.md)**  
  実装：[✓](https://github.com/kaist-ina/specedge) ・ リポジトリ内被引用：12  
  消費者GPUをエッジ側ドラフト生成へ使い、先行ドラフトと複数要求の検証パイプラインでWAN遅延を隠しつつ、A100サーバの処理量を平均2.22倍へ高めるエッジ支援投機的配信。

- **2025-05 · [HydraInfer: Hybrid Disaggregated Scheduling for Multimodal Large Language Model Serving](2025-2505.12658-hydrainfer-hybrid-epd-disaggregation.md)**  
  実装：✓ ・ リポジトリ内被引用：12  
  画像符号化・入力処理・デコードを異種段階として扱い、負荷とSLOに応じてE+P+D、EP+D、ED+Pを選ぶ混成分離と段階別バッチ・二重ストリームを組み合わせ、マルチモーダル配信のグッドプットを高める。

- **2025-11 · [DuetServe: Harmonizing Prefill and Decode for LLM Serving via Adaptive GPU Multiplexing](2025-2511.04791-duetserve-adaptive-gpu-multiplexing.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  TBT違反が予測される時だけ単一GPUのSMをプリフィル/デコードへ動的分割し、集約方式のスループットと分離方式のisolationを両立する。

- **2025-11 · [ContextPilot: Fast Long-Context Inference via Context Reuse](2025-2511.03475-contextpilot-fast-long-context-inference-via-context-reuse.md)**  
  実装：[✓](https://github.com/EfficientContext/ContextPilot) ・ リポジトリ内被引用：11  
  ContextPilotは、検索拡張生成（Retrieval-Augmented Generation; RAG）、会話記憶、複数エージェントが同じ資料を繰り返し参照する状況で、長文脈の前処理（プリフィル）を減らす推論前段システムである。主要なRAG条件では既存方式比でプリフィル処理率が最大約3倍に改善する。

- **2025-09 · [Hetis: Serving LLMs in Heterogeneous GPU Clusters with Fine-grained and Dynamic Parallelism](2025-2509.08309-hetis-heterogeneous-gpu-dynamic-parallelism.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  異種GPUの遅い機種を密演算経路から外し、デコード注意をヘッド単位で動的分配してKVキャッシュも部分移行することで、計算・通信・メモリの不均衡を同時に抑えるLLMサービング方式。

- **2025-08 · [Optimal Scheduling Algorithms for LLM Inference: Theory and Practice](2025-2508.01002-optimal-scheduling-algorithms-for-llm-inference-theory-and-practice.md)**  
  実装：[✓](https://github.com/agrimUT/SLAI) ・ リポジトリ内被引用：11  
  理論部分の資源認識型動的スケジューラ（Resource-Aware Dynamic; RAD）は、最適な行列積タイル配置と入力・復号への動的な演算配分を組み合わせ、同質な推論ノード、確率的到着、十分なGPUメモリなどの仮定下で処理量最適性を証明する。

- **2025-04 · [Taming the Titans: A Survey of Efficient LLM Inference Serving](2025-2504.19720-taming-the-titans-a-survey-of-efficient-llm-inference-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  本論文は、これらを個別の高速化手法として列挙するだけでなく、単一インスタンス・クラスタ・新興用途・補助領域の四層に配置する。

- **2025-04 · [SLO-Aware Scheduling for Large Language Model Inferences](2025-2504.14966-slo-aware-scheduling-for-large-language-model-inferences.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  チャットとコード生成のように異なるサービス品質目標（Service Level Objective; SLO）を持つ要求を一つの先着順で処理せず、入力長・予想出力長・要求ごとのSLOから「どの順序・どのバッチなら何件が期限内に終わるか」を推定し、焼きなまし法（シミュレーション Annealing）で優先順を探索する。

- **2025-08 · [Semantic Caching for Low-Cost LLM Serving: From Offline Learning to Online Adaptation](2025-2508.07675-semantic-caching-for-low-cost-llm-serving-from-offline-learning-to-onlin.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  LLMサービングでは、同じ質問への回答を保存する通常の応答キャッシュによって再計算を減らせる。原著の評価は合成データ上の費用・後悔・切替回数が中心であり、実際の生成品質やGPU推論速度の実測改善と混同してはならない。

- **2025-05 · [Arrow: Adaptive Scheduling Mechanisms for Disaggregated LLM Inference Architecture](2025-2505.11916-arrow-adaptive-scheduling-mechanisms-for-disaggregated-llm-inference-arc.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  LLMサービングでは、入力全体を処理する入力処理と、次トークンを逐次生成する逐次生成とで、計算密度、メモリ帯域要求、許容遅延が異なる。これらを別のGPU群へ分離する構成は相互干渉を減らすが、固定のGPU配分比では、長い入力が集中した時間帯には入力処理が詰まり、長い出力が増えた時間帯には逐次生成が詰まる。

- **2025-03 · [Niyama: Breaking the Silos of LLM Inference Serving](2025-2503.22562-niyama-breaking-the-silos-of-llm-inference-serving.md)**  
  実装：[✓](https://github.com/microsoft/sarathi-serve/tree/niyama_asplos2026) ・ リポジトリ内被引用：10  
  対話・コード補完・要約などを「対話型」「バッチ型」の別GPU群へ固定せず、要求ごとの細かなサービス品質（Quality of Service; QoS）期限を同じGPUプールで扱う配信系。Niyamaはデコード要求の締切余裕を見ながらプリフィルの分割サイズを動的に変え、期限優先と残り仕事量優先を混ぜ、過負荷時には少数要求だけを低優先度へ降格する。

- **2025-01 · [Mell: Memory-Efficient Large Language Model Serving via Multi-GPU KV Cache Management](2025-2501.06709-mell-multi-gpu-kv-cache-management.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  複数GPUでLLMを提供すると、要求ごとの出力長の違いでKVキャッシュが一方のGPUだけに膨らみ、空きGPUを使えない。Mellは実行中要求をGPU間で移し、通信余力があればKV本体を転送し、演算余力があればトークンだけを送り移行先で再プリフィルして偏りを抑える。

- **2025-12 · [WarmServe: Enabling One-for-Many GPU Prewarming for Multi-LLM Serving](2025-2512.09472-warmserve-one-for-many-gpu-prewarming.md)**  
  実装：[✓](https://github.com/LLMServe/WarmServe) ・ リポジトリ内被引用：9  
  将来負荷を予測して複数モデル重みを同じGPU群へ先行配置し、解放前GPUの未使用KV領域とCUDA仮想メモリ再対応付けを使って、冷間起動を隠しながら本番推論時はGPUを専有させる複数LLM配信方式。

- **2025-10 · [TokenFlow: Responsive LLM Text Streaming Serving under Request Burst via Preemptive Scheduling](2025-2510.02758-tokenflow-responsive-llm-text-streaming-serving-under-request-burst-via-.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  TokenFlowが扱うのは、生成済みトークンを逐次ユーザーへ渡すストリーミング配信である。通常の推論器はできるだけ多くのトークンを生成するが、人が文章を読む速度はモデルの生成速度より遅い場合が多い。既に多くのトークンを生成した利用者の要求をGPU上で走らせ続ける一方、新しい利用者を長く待たせることは、総生成トークン数が高くても体感応答性を悪化させる。

- **2025-10 · [From Tokens to Layers: Redefining Stall-Free Scheduling for MoE Serving with Layered Prefill](2025-2510.08055-layered-prefill-stall-free-moe-serving.md)**  
  実装：[✓](https://github.com/scale-snu/layered-prefill) ・ リポジトリ内被引用：9  
  長い入力をトークンではなくモデル層群へ分け、各反復で一群だけに入力処理を進めながら全群のデコードを続けることで、MoE重みの再読込を減らしTTFT・電力を改善する。

- **2025-10 · [FlexPipe: Adapting Dynamic LLM Serving Through Inflight Pipeline Refactoring in Fragmented Serverless Clusters](2025-2510.11938-flexpipe-adapting-dynamic-llm-serving-through-inflight-pipeline-refactoring-in-fragmented-serverless-clusters.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  断片化したserverless GPU上でパイプライン 段を実行中に細分化・統合し、KV整合性を保ちながら負荷変動へ追随するFlexPipe。

- **2025-09 · [Amoeba: Runtime Tensor Parallel Transformation for LLM Inference Services](2025-2509.19729-gyges-cross-instance-parallelism-transformation.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  要求長に応じて稼働中インスタンスをTP1↔TP2↔TP4へ変換し、KVページ配置と重み境界を事前整列して再計算なしで並列度を変えることで、短文時の高処理量と長文対応を両立する方式。

- **2025-05 · [MorphServe: Efficient and Workload-Aware LLM Serving via Runtime Quantized Layer Swapping and KV Cache Resizing](2025-2506.02006-efficient-and-workload-aware-llm-serving-via-runtime-layer-swapping-and-kv-cache-resizing.md)**  
  実装：[✓](https://github.com/ds2-lab/MorphServe) ・ リポジトリ内被引用：9  
  負荷ピーク時だけ低影響層を低ビット版へ非同期交換し、空いたGPUメモリをKVキャッシュへ振り替えることで、平均SLO違反を92.45%削減しP95初回トークン遅延を2.2〜3.9倍改善する。

- **2025-05 · [ELIS: Efficient LLM Iterative Scheduling System with Response Length Predictor](2025-2505.09142-elis-efficient-llm-iterative-scheduling-system-with-response-length-predictor.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  応答長を50トークンごとに再予測して短い残作業を優先し、LLM servingの先頭待ちを減らすKubernetes/vLLMスケジューラ。

- **2025-02 · [TeleRAG: Efficient Retrieval-Augmented Generation Inference with Lookahead Retrieval](2025-2502.20969-telerag-efficient-retrieval-augmented-generation-inference-with-lookahead-retrieval.md)**  
  実装：[✓](https://github.com/uw-syfi/TeleRAG) ・ リポジトリ内被引用：9  
  RAGの前段生成から次のIVF検索クラスタを予測し、LLM生成とCPU→GPU先読みを重ねつつ外れクラスタをCPU検索で補完して、大規模索引をGPU常駐せず検索待ちを隠す。

- **2025-12 · [Learned Prefix Caching for Efficient LLM Inference](2025-dac9d9c660d5-learned-prefix-caching-for-efficient-llm-inference.md)**  
  実装：[✓](https://github.com/yangdsh/LPC) ・ リポジトリ内被引用：8  
  特に複数ターンの会話では、それまでの会話履歴が次の質問にも含まれるため、同じ履歴を再計算しない価値が大きい。一方、GPUメモリは有限で、実行中の要求がKV領域を増やすと保存済みの接頭辞を退避しなければならない。原著のH100・Qwen3-32B-FP8評価では、LRUと同等のヒット率に必要なキャッシュ容量を18〜47%削減した。

- **2025-11 · [DOPD: A Dynamic PD-Disaggregation Architecture for Maximizing Goodput in LLM Inference Serving](2025-2511.20982-dopd-dynamic-pd-disaggregation.md)**  
  実装：[✓](https://github.com/liao4s/DOPD) ・ リポジトリ内被引用：8  
  負荷予測と解析的な最適P/D比でプリフィル/デコード instanceを動的再構成し、8x H100実機で有効スループット最大1.5倍・SLO達成99.4%を報告。

- **2025-10 · [FairBatching: Fairness-Aware Batch Formation for LLM Inference](2025-2510.14392-fairbatching-fairness-aware-batch-formation-for-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  FairBatching-vanilla単体の有効要求処理量（有効スループット）改善は、最良の比較方式に対する幾何平均で20.0%である。

- **2025-09 · [VoltanaLLM: Feedback-Driven Frequency Control and State-Space Routing for Energy-Efficient LLM Serving](2025-2509.04827-voltanallm-feedback-driven-frequency-control-and-state-space-routing-for-energy-efficient-llm-serving.md)**  
  実装：[✓](https://github.com/Supercomputing-System-AI-Lab/VoltanaLLM) ・ リポジトリ内被引用：8  
  P/D分離配信で周波数制御・遅延予測・状態空間ルーティングを連動し、SLOを保ちながら最大36.3%省エネするVoltanaLLM。

- **2025-06 · [TD-Pipe: Temporally-Disaggregated Pipeline Parallelism Architecture for High-Throughput LLM Inference](2025-2506.10470-td-pipe-temporally-disaggregated-pipeline-parallelism-architecture-for-h.md)**  
  実装：[✓](https://github.com/MLSysU/TD-Pipe) ・ リポジトリ内被引用：8  
  PCIeのみで接続されたGPUのパイプライン並列推論において、プリフィルとデコードを時間分離し、予測型KVメモリ管理と負荷移送で遊休時間を削減する。

- **2025-04 · [Efficient LLM Serving on Hybrid Real-time and Best-effort Requests](2025-2504.09590-bros-hybrid-real-time-best-effort-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  RTのTTFT/TPOT締切を動的優先度にした反復単位スケジューリングと、RT/BEが同じKVブロックを逆方向から共有する双方向KV管理で、混在負荷の遅延と処理量を両立する。

- **2025-03 · [Optimizing LLM Inference Throughput via Memory-aware and SLA-constrained Dynamic Batching](2025-2503.05248-optimizing-llm-inference-throughput-via-memory-aware-and-sla-constrained.md)**  
  実装：[✓](https://github.com/KevinLee1110/dynamic-batching) ・ リポジトリ内被引用：8  
  ただし各要求の入力長・生成長に応じてKVキャッシュが増えるため、バッチを大きくし過ぎるとメモリ不足（OOM）、KV退避、再計算が発生する。飽和要求負荷での実験では、静的バッチ上限に比べて生成処理量が6.5〜28.2%改善した。

- **2025-11 · [Serving Heterogeneous LoRA Adapters in Distributed LLM Inference Systems](2025-2511.22880-loraserve-heterogeneous-adapter-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  LoRAのランクと需要を同時に見て動的配置・確率ルーティングし、不在アダプタはGPUDirect RDMAで遠隔取得して分散アダプタプールを構成する。

- **2025-10 · [xLLM Technical Report](2025-2510.14686-xllm-technical-report.md)**  
  実装：[✓](https://github.com/jd-opensource/xllm) ・ リポジトリ内被引用：7  
  原著のDeepSeek-R1、プリフィル/デコード分離、入力2048／出力2048トークン、TPOT上限100msの表3では、MindIEが8476.44 トークン/s、xLLMが11351.58 トークン/sとなり、同じ制約下で約33.9%の改善を示した。

- **2025-07 · [Oneiros: KV Cache Optimization through Parameter Remapping for Multi-tenant LLM Serving](2025-2507.11507-oneiros-parameter-remapping-multitenant-serving.md)**  
  実装：[✓](https://github.com/UT-SysML/Oneiros/) ・ リポジトリ内被引用：7  
  複数LLMを同じGPUで提供すると、KVキャッシュ不足をCPU退避で解決する方法は毎トークンの転送と同期でデコードを止める。Oneirosは不変なモデルパラメータをCPUへ移し、空いたGPUページをKVキャッシュへ転用し、重み読込みをGPU計算に重ねて停滞を抑える。

- **2025-05 · [Scorpio: Serving Right Requests at the Right Time for Heterogeneous SLOs in LLM Inference](2025-2505.23022-scorpio-heterogeneous-slo-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  要求ごとに異なるTTFT/TPOTのSLOを、締切順の並べ替え・達成不能要求の拒否・SLO比例の処理機会配分で共同制御し、高負荷時の有効スループットを最大14.4倍にする。

- **2025-12 · [Tangram: Accelerating Serverless LLM Loading through GPU Memory Reuse and Affinity](2025-2512.01357-tangram-serverless-llm-loading-gpu-memory-reuse.md)**  
  実装：[✓](https://anonymous.4open.science/r/Tangram) ・ リポジトリ内被引用：6  
  未使用GPUメモリにモデルのテンソルを残し、KVキャッシュの動的確保とGPU親和性スケジューリングを組み合わせ、サーバレスLLMの再読み込み量とコールドスタート遅延を削減する。

- **2025-10 · [When to Reason: Semantic Router for vLLM](2025-2510.08731-when-to-reason-semantic-router-for-vllm.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  問い合わせの処理をGPU上で実行するモデル内部へ直接埋め込むのではなく、HTTP要求の経路に配置できる点が設計上の特徴である。

- **2025-10 · [BanaServe: Unified KV Cache and Dynamic Module Migration for Balancing Disaggregated LLM Serving in AI Infrastructure](2025-2510.13223-banaserve-dynamic-module-migration.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  分離サービングの固定GPU配分と接頭辞キャッシュ偏在を、層単位の重み移動・注意ヘッド単位のKV移動・CPU/SSD共有KVストアで切り離し、負荷だけを見た再配置とルーティングを可能にする。

- **2025-08 · [Taming the Chaos: Coordinated Autoscaling for Heterogeneous and Disaggregated LLM Inference](2025-2508.19559-heteroscale-coordinated-autoscaling.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  異種GPUとRDMAネットワーク階層を考慮してプリフィル／デコードを配置し、デコードTPSを主信号に両プールを協調増減することで、P/D分離サービングの資源浪費と比率崩れを抑える。

- **2025-07 · [On Evaluating Performance of LLM Inference Serving Systems](2025-2507.09019-on-evaluating-performance-of-llm-inference-serving-systems.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  本論文は、大規模言語モデル（LLM）の推論配信システムにおける性能評価の落とし穴を体系化した方法論研究である。

- **2025-07 · [ElasticMM: Efficient Multimodal LLMs Serving with Elastic Multimodal Parallelism](2025-2507.10069-elasticmm-elastic-multimodal-parallelism.md)**  
  実装：[✓](https://github.com/hpdps-group/ElasticMM) ・ リポジトリ内被引用：6  
  テキスト要求とマルチモーダル要求を分離し、符号化・事前充填・復号ごとにGPU配分と並列度を動的変更することで、TTFTを最大4.2倍短縮しSLO内スループットを3.2〜4.5倍にする。

- **2025-07 · [BucketServe: Bucket-Based Dynamic Batching for Smart and Efficient LLM Inference Serving](2025-2507.17120-bucketserve-dynamic-batching.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  系列長バケットを負荷に応じて分割・統合し、KV容量から安全なバッチ数を動的計算して、パディング・OOM・SLO違反を抑えるLLMサービング方式。

- **2025-06 · [PCDVQ: Enhancing Vector Quantization for Large Language Models via Polar Coordinate Decoupling](2025-2506.05432-pcdvq-enhancing-vector-quantization-for-large-language-models-via-polar-.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  PCDVQは、大規模言語モデルの重みを2ビット前後まで圧縮する重み専用のベクトル量子化を扱う。著者らの観測では、LLaMA-2-7Bの重みベクトルを方向と長さへ分けて片方ずつ量子化した際、方向の量子化によるゼロショット課題の正答率低下は46.5%、長さの量子化では2.3%だった。

- **2025-04 · [Compass: SLO-aware Query Planner for Compound AI Serving at Scale](2025-2504.16397-compass-slo-aware-query-planner-for-compound-ai-serving-at-scale.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  各演算器にはモデル規模やサンプリング率の選択肢があり、端末、近傍エッジ、クラウドのどこで実行するか、どれだけGPUを割り当てるかで、品質・遅延・費用が変わる。原著の評価は5種類の複合AI応用を対象とし、強化した既存計画器と比べて、同じ計画期限でSLOを満たす要求数を2.4〜5.1倍、全要求を処理するための配備費を3.8〜4.5分の1に改善したと報告する。

- **2025-12 · [Predictive-LoRA: A Proactive and Fragmentation-Aware Serverless Inference System for LLMs](2025-2512.20210-predictive-lora-serverless-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  LoRA要求の時系列から次に必要なアダプタを先読みし、重みを2MB固定ページへ分割して異種rankの断片化を抑えることで、1000アダプタ時にS-LoRA比1.52倍のスループットと高負荷TTFT 35%短縮を達成する。

- **2025-12 · [Cornfigurator: Automated Planning for Any-to-Any Multimodal Model Serving](2025-2512.14098-cornserve-efficiently-serving-any-to-any-multimodal-models.md)**  
  実装：[✓](https://github.com/cornserve-ai/cornfigurator) ・ リポジトリ内被引用：5  
  これらを一つのGPU集合へ固定すると遅い構成要素が全体を止め、逆にすべてを分離すると使われないGPUや通信費が増える。実機評価ではQwen 3 Omni、InternVL 3、Qwen 3 VL、Qwen-Imageなどを対象に、既存方式や専門家調整配置と同等または最大6.32倍の有効スループットを報告する。

- **2025-11 · [Pre-Attention Expert Prediction and Prefetching for Mixture-of-Experts Large Language Models](2025-2511.10676-pre-attention-expert-prediction-and-prefetching-for-mixture-of-experts-l.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  そのため演算量を抑えられるが、選択後に必要な重みがGPUに載っていない場合はストレージまたはホストメモリから転送する必要がある。従来の予測方式は前層の状態から次層の選択を予測するため、層をまたぐ変化が誤りになり、最初の層では参照できる前層出力もない。

- **2025-09 · [Ranking Before Serving: Low-Latency LLM Serving via Pairwise Learning-to-Rank](2025-2510.03243-ranking-before-serving-low-latency-llm-serving-via-pairwise-ranking.md)**  
  実装：[✓](https://github.com/SPEAR-UIC/PARS) ・ リポジトリ内被引用：5  
  PARSの要点は「出力長を正確に当てる」ことではない。SJF型スケジューリングに必要なのは、待機中の要求についてどちらを先に流すべきかという相対順序である。絶対長回帰を捨て、長さ差が十分ある要求対だけから順位を学ぶことで、生成長のノイズを避けながらHOL blockingを減らす。

- **2025-09 · [Cannikin: No Lagger of SLO in Concurrent Multiple LoRA LLM Serving](2020-fa2b92104549-cannikin-no-lagger-of-slo-in-concurrent-multiple-lora-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  低ランク適応（LoRA）で微調整した多数の派生モデルを、1つの事前学習済み基盤モデルから提供する形態では、最先端の提供システムは複数のLoRAサービスを同じGPUインスタンスへ同居（コロケーション）させる。

- **2025-08 · [HFX: Joint Design of Algorithms and Systems for Multi-SLO Serving and Fast Scaling](2025-2508.15919-hfx-joint-design-of-algorithms-and-systems-for-multi-slo-serving-and-fas.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  HFX（後続版ではHyperFlexisとも表記）は、異なる遅延目標を持つLLM推論要求が同じクラスタに流入する状況で、既に処理中の要求を遅延目標違反に追い込まず、緊急な新規要求を早く投入し、必要な実行器を迅速に増やすためのシステムである。

- **2025-05 · [ServerlessLoRA: Minimizing Latency and Cost in Serverless Inference for LoRA-Based LLMs](2025-2505.14468-serverlesslora-latency-cost-lora-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  LoRAサーバレス推論で基盤重みだけを独立関数間でゼロコピー共有し、到着予測に基づく事前読み込み、SLO適応バッチ、動的退避を組み合わせ、コールドスタートとGPU重複保持を同時に削減する。

- **2025-05 · [MemOS: An Operating System for Memory-Augmented Generation (MAG) in Large Language Models](2025-2505.22101-memos-an-operating-system-for-memory-augmented-generation-mag-in-large-l.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  2025年5月の短縮版は設計と処理経路を詳述するが、推論速度、GPUメモリ削減、検索正答率、実行スループットの定量比較表を提示しないため、性能改善は未実証と区別する。

- **2025-04 · [HELIOS: Adaptive Model And Early-Exit Selection for Efficient LLM Inference Serving](2025-2504.10724-helios-adaptive-model-and-early-exit-selection-for-efficient-llm-inferen.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  早期終了方式は、Transformerの途中層に置いた出力ヘッドで十分に確信できる次トークンが得られれば、残りの層を実行せずに生成する。4基のNVIDIA A100 40GBを使う評価で、OPT-1.3B単独の早期終了方式に比べバッチ1条件のトークンスループットは平均1.48倍、OPT-6.7B単独比は2.13倍となった。

- **2025-03 · [Performance Aware LLM Load Balancer for Mixed Workloads](2025-e32383a452cd-performance-aware-llm-load-balancer-for-mixed-workloads.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  本研究の対象は、同じ大規模言語モデルを複数のGPUインスタンスで提供するとき、各要求をどのインスタンスへ送るかという負荷分散である。1インスタンス内のバッチ形成を改善する研究と異なり、要求がいったん不適切なインスタンスへ送られると、その内部のスケジューラだけでは混在負荷による干渉を解消しにくい。

- **2025-01 · [HyGen: Efficient LLM Serving via Elastic Online-Offline Request Co-location](2025-2501.14808-hygen-efficient-llm-serving-via-elastic-online-offline-request-co-locati.md)**  
  実装：[✓](https://github.com/UIUC-MLSys/HyGen) ・ リポジトリ内被引用：5  
  本研究は、オンライン要求を先にバッチへ配置し、そのバッチが消費しない遅延・トークン・KVキャッシュメモリの予算内でオフライン要求を追加する二段階スケジューラを設計した。原著の主要実機評価では、純オンラインのSarathi比で総処理量最大3.87倍、SLOを考慮してオフライン到着率を制御するHyGen比でオフライン処理量最大5.84倍を報告する。

- **2025-11 · [Cauchy: A Cost-Efficient LLM Serving System through Adaptive Heterogeneous Deployment](2025-6987e5a4e5ec-cauchy-a-cost-efficient-llm-serving-system-through-adaptive-heterogeneou.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  前者は行列積が多く演算性能に依存しやすい一方、後者はモデル重みと鍵値キャッシュ（Key-Value キャッシュ; KVキャッシュ）の読み出しが支配的になり、メモリ帯域に依存しやすい。Cauchyは、計算能力とメモリ帯域が異なるGPUを、プリフィルとデコードへ適切に割り当てる大規模言語モデル配信基盤である。

- **2025-10 · [Preserving LLM Capabilities through Calibration Data Curation: From Analysis to Optimization](2025-2510.10618-preserving-llm-capabilities-through-calibration-data-curation-from-analy.md)**  
  実装：[✓](https://github.com/BokwaiHo/COLA) ・ リポジトリ内被引用：4  
  量子化・剪定はLLMの重み容量や演算量を減らすが、圧縮前の校正データの選び方で、残る能力の種類が変わる。LLaMA3-8B-InstructのSparseGPT 50%剪定では、WikiTextのランダム校正による常識推論41.85%に対しCOLAは44.23%を報告する。

- **2025-09 · [RServe: Overlapping Encoding and Prefill for Efficient LMM Inference](2025-2509.24381-rserve-overlapping-encoding-and-prefill-for-efficient-lmm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  マルチモーダル入力の符号化が全件終わるまで言語モデルを待機させる依存を解消する。要求内では準備済み埋め込みだけを順にプリフィルへ渡し、要求間では処理可能トークンを複数要求から集めて分割パイプラインの空きを減らす。Qwen2.5-VLの評価で初回トークン遅延最大66%削減、入力トークン処理量最大109%増加を報告する。

- **2025-07 · [Towards Resource-Efficient Serverless LLM Inference with SLINFER](2025-2507.00507-towards-resource-efficient-serverless-llm-inference-with-slinfer.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  SLINFERは、個別モデルへの要求が少なく断続的に発生する私設大規模言語モデル（LLM）サービスを対象に、CPUとGPUの両方を推論実行先として扱い、同一ノードで複数モデルを弾力的に共有するシステムである。論文の事前調査では、ServerlessLLMで各インスタンスへGPU全体を割り当てたときの平均GPUメモリ利用率が23%にとどまる条件が示される。

- **2025-07 · [Toppings: CPU-Assisted, Rank-Aware Adapter Serving for LLM Inference](2025-4c4870e17ce2-toppings-cpu-assisted-rank-aware-adapter-serving-for-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  アダプタ読み込みの裏でCPUに適応計算を先行させて読み込み待ちを隠し、ランクからデコード遅延を予測する性能モデルで要求の配置先を選ぶことで、多人数向けアダプタ提供の平均遅延を最大1.7倍改善し、目標達成率99パーセントを達成した提供基盤。

- **2025-07 · [StreamVLN: Streaming Vision-and-Language Navigation via SlowFast Context Modeling](2025-2507.05240-streamvln-streaming-vision-and-language-navigation-via-slowfast-context-.md)**  
  実装：[✓](https://streamvln.github.io/) ・ リポジトリ内被引用：4  
  StreamVLNは、視覚・言語・行動を連続して扱うロボット誘導システムにおいて、動画言語モデルの文脈長と鍵・値キャッシュ（KVキャッシュ）が際限なく増える問題を解決しようとする。

- **2025-06 · [PecSched: Preemptive and Efficient Cluster Scheduling for LLM Inference](2024-2409.15104-csps-a-communication-efficient-sequence-parallelism-based-serving-system-for-transformer-based-models-with-long-prompts.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  長入力事前計算を短入力事前計算で選択的に横取りし、事前計算・復号の分離同居と高速系列並列を組み合わせて、短入力の待ち時間と長入力の飢餓を両立して抑える。

- **2025-06 · [Efficient Serving of LLM Applications with Probabilistic Demand Modeling](2025-2506.14851-efficient-serving-of-llm-applications-with-probabilistic-demand-modeling.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  Hermesは、一回のLLM生成要求ではなく、複数の生成、検索、コード実行、画像処理が連鎖するアプリケーション全体の終了時間を最適化する。既存のvLLMの要求単位の先着順や、アプリ単位でも処理量を推定しない先着順では、短いアプリが長いアプリの後ろに並ぶ。推定した分布からGittins指標でアプリの優先度を決め、次のバックエンドの事前準備を行う。

- **2025-05 · [SOLA: Optimizing SLO Attainment for Large Language Model Serving with State-Aware Scheduling](2025-f8e12a3f2fb1-sola-optimizing-slo-attainment-for-large-language-model-serving-with-sta.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  固定したスケジューリング原則がSLO達成率を下げる問題に対し、リクエスト単体の状態とシステム全体の状態を見て、初回トークン遅延とトークン間遅延の配分とリクエスト間の配分を細かく制御するスケジューリング方式。達成率は45.5%から99.4%へ上がり、捌けるリクエスト数も増えた。

- **2025-04 · [SeaLLM: Service-Aware and Latency-Optimized Resource Sharing for Large Language Model Inference](2025-2504.15720-seallm-service-aware-and-latency-optimized-resource-sharing-for-large-la.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  SeaLLMは、GPUクラスタ上で複数のLLMサービスを同居させる際、正規化応答遅延とSLO達成率を優先して配置・要求順序・KVキャッシュを共同設計するシステムである。4ノード・32枚のNVIDIA A800 80GBによる実機評価で、MuxServeに対し正規化遅延を最大13.60倍、99パーセンタイル遅延を最大18.69倍改善する。

- **2025-03 · [PipeBoost: Resilient Pipelined Architecture for Fast Serverless LLM Scaling](2025-2503.17707-pipeboost-resilient-pipelined-serverless-scaling.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  同一基盤モデルのサーバーレス立上げをGPU間のパイプライン読込・早期分散推論・障害復旧で高速化し、既存低遅延基盤比で推論遅延を31〜49.8%削減する。

- **2025-12 · [xGR: Efficient Generative Recommendation Serving at Scale](2025-2512.11529-xgr-efficient-generative-recommendation-serving-at-scale.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  通常の対話型LLMとは異なり、入力は数百〜数千トークンと長い一方、出力は商品を表す数個のトークンに限られる。著者は注意演算子xAttention、探索アルゴリズムxBeam、実行管理xScheduleの三つをxLLM上に統合する。

- **2025-12 · [MultiPath Transfer Engine: Breaking GPU and Host-Memory Bandwidth Bottlenecks in LLM Services](2025-2512.16056-multipath-transfer-engine-gpu-host-memory-bandwidth.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  複数GPUのホスト接続とGPU間リンクを透過的に束ね、ホスト・GPU間帯域を最大245GB/s、標準比4.62倍へ高め、初回トークン時間とモデル切替を最大2.38倍、2.48倍高速化。

- **2025-12 · [CascadeInfer: Length-Aware Scheduling of LLM Serving with Low Latency and Load Balancing](2025-2512.19179-l4-length-aware-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  系列長が近い要求を同じGPU段へ集め、生成で長くなった要求をKVごと後段へ移すスケジューラ。実行時の境界補正と分散負荷再均衡で偏りも抑え、16 GPU評価で主要比較対象より処理率とSLO達成率を改善する。

- **2025-11 · [FREESH: Fair, Resource- and Energy-Efficient Scheduling for LLM Serving on Heterogeneous GPUs](2025-2511.00807-freesh-fair-resource-energy-efficient-scheduling.md)**  
  実装：[✓](https://github.com/AndrewFangZequan/LLM_Serving_FREESH) ・ リポジトリ内被引用：3  
  地域別炭素強度と異種GPU特性を使った30分単位の資源配置、1秒単位の動的周波数制御、要求単位の最小余裕時間優先を組み合わせ、エネルギー28.6%・炭素排出45.45%を削減する分散LLMサービング方式。

- **2025-10 · [A Survey on Collaborating Small and Large Language Models for Performance, Cost-effectiveness, Cloud-edge Privacy, and Trustworthiness](2025-2510.13890-a-survey-on-collaborating-small-and-large-language-models-for-performanc.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  両者を単純に比較するのではなく、どの処理をどちらに割り当て、いつ結果を交換するかを設計対象とするのが協調方式である。

- **2025-09 · [FineServe: Precision-Aware KV Slab and Two-Level Scheduling for Heterogeneous Precision LLM Serving](2025-2509.06261-fineserve-precision-aware-kv-slab-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  混合精度モデル間で共有できるKVスラブと、精度別の限界メモリ効率・TTFT期限を使う二段スケジューリングにより、Prism相当方式比でSLO達成率最大2.2倍、生成スループット最大1.8倍を実現する。

- **2025-08 · [Equinox: Holistic Fair Scheduling in Serving Large Language Models](2025-2508.16646-equinox-holistic-fair-scheduling-in-serving-large-language-models.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  利用者QoSとGPU効率を別カウンタで追い、MoPEで未知の実行コストを予測して統一公平性スコア順に要求を組むEquinox。

- **2025-05 · [Thinking Short and Right Over Thinking Long: Serving LLM Reasoning Efficiently and Accurately](2025-2505.13326-thinking-short-and-right-over-thinking-long-serving-llm-reasoning-effici.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  SARTは、推論分岐を必要数より多く開始し、必要な本数が完成したら残りを停止する冗長サンプリング（redundant sampling with early stopping）と、過程報酬モデル（process reward モデル、PRM）で低品質の分岐を段階的に削る動的枝刈りを組み合わせる。

- **2025-12 · [Reliable and Resilient Collective Communication Library for LLM Training and Serving](2025-2512.25059-r2ccl-resilient-collective-serving.md)**  
  実装：[✓](https://github.com/r2cc-project/R-2CCL) ・ リポジトリ内被引用：2  
  NIC障害時に通信器を再起動せず接続を別NICへ移し、残存帯域に合わせてcollectiveを再配置する耐障害通信ライブラリ。学習1%未満・推論3%未満の障害時オーバーヘッドを報告。

- **2025-11 · [Seer Self-Consistency: Advance Budget Estimation for Adaptive Test-Time Scaling](2025-2511.09345-seer-self-consistency-advance-budget-estimation-for-adaptive-test-time-s.md)**  
  実装：[✓](https://github.com/noforit/SeerSC) ・ リポジトリ内被引用：2  
  複数の推論経路を生成して最頻回答を選ぶ自己整合（自己整合性; SC）は、数学問題などで単一路線の思考連鎖より正解率を上げられる。各問題へ一律に $N$ 経路を割り当てると、容易な問題へも大量のトークンを使う。

- **2025-11 · [Safety-Preserving PTQ via Contrastive Alignment Loss](2025-2511.07842-safety-preserving-ptq-via-contrastive-alignment-loss.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  本研究は、大規模言語モデル（Large Language モデル、LLM）の学習後量子化（Post-学習 量子化、PTQ）における目的関数の不足を扱う。LLaMA3.1-8B-Instructの重み4ビット・活性値4ビット（W4A4）条件で、安全性評価SafetyBenchは比較方式OSTQuantの57.5からCAQの60.1へ2.6ポイント改善した。

- **2025-11 · [Optimal Self-Consistency for Efficient Reasoning with Large Language Models](2025-2511.12309-optimal-self-consistency-for-efficient-reasoning-with-large-language-mod.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  しかし、全問題へ同じ回数だけ生成を繰り返すと、少数の試行で答えが安定する簡単な問題にも計算を使い続け、回答が割れる難しい問題に十分な予算を残せない。固定回数の生成、回答の信頼度に応じて停止する方式、問題間で生成回数を再配分する方式の違いを整理し、予算が少ない段階で有効な方法と、予算が大きい段階で有効な方法を組み合わせるBlend-ASCを提案する。

- **2025-11 · [C3PO: Optimized Large Language Model Cascades with Probabilistic Cost Constraints for Reasoning](2025-2511.07396-c3po-optimized-large-language-model-cascades-with-probabilistic-cost-con.md)**  
  実装：[✓](https://github.com/AntonValk/C3PO-LLM) ・ リポジトリ内被引用：2  
  すべての質問を最も高価なモデルへ送るのではなく、小型モデルが容易な質問へ回答し、難しい質問だけを高性能モデルへ順に送る方式をカスケード推論（cascaded inference）という。

- **2025-10 · [Loquetier: A Virtualized Multi-LoRA Framework for Unified LLM Fine-tuning and Serving](2025-2511.00101-loquetier-virtualized-multilora-serving.md)**  
  実装：[✓](https://github.com/NJUDeepEngine/Loquetier) ・ リポジトリ内被引用：2  
  共有基盤LLM上でLoRAごとの仮想モデルを隔離し、SMLMカーネルで微調整・評価・プリフィル・デコードを同一実行系へ統合する多数LoRA基盤。推論でFlexLLM比最大3.0倍、統一負荷でPEFT比46.4倍のSLO達成率を報告する。

- **2025-10 · [Kelle: Co-design KV Caching and eDRAM for Efficient LLM Serving in Edge Computing](2025-2510.16040-kelle-co-design-kv-caching-and-edram-for-efficient-llm-serving-in-edge-c.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  Kelleは、端末上で大規模言語モデル（LLM）を推論する際、鍵・値の中間表現（KVキャッシュ）を面積効率の高い組込みDRAM（eDRAM）へ置き、記憶内容の削除・再計算・リフレッシュ頻度・演算順序まで一体で最適化する方式である。原著の合成・モデル評価では、元のSRAM構成に対し平均3.94倍の遅延改善と4.46倍のエネルギー効率改善を報告する。

- **2025-09 · [TASP: Topology-aware Sequence Parallelism](2025-2509.26541-tasp-topology-aware-sequence-parallelism.md)**  
  実装：[✓](https://github.com/infinigence/HamiltonAttention) ・ リポジトリ内被引用：2  
  Ring 注意機構は、長いQ/K/V列を複数GPUへ分け、各GPUがローカルQを保持したままKVブロックをリングで順送りする。しかし8 GPUの全結合トポロジーで単一リングだけを使うと、各反復で利用できる方向付き通信リンクは全体の約1/7、すなわち14.3%にとどまる。

- **2025-08 · [Rethinking Caching for LLM Serving Systems: Beyond Traditional Heuristics](2025-2508.18736-rethinking-caching-for-llm-serving-systems-beyond-traditional-heuristics.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  さらに高負荷でも同じ類似度しきい値を維持すると、モデル本体へ送られる要求が多すぎて遅延目標を守れない場合がある。SISO（Similar Input? Similar Output!）は、意味クラスタの重心をキャッシュする方式、意味的な局所性に基づく置換、要求負荷に応じた検索しきい値の動的制御を組み合わせる。

- **2025-08 · [P/D-Device: Disaggregated Large Language Model between Cloud and Devices](2025-2508.09035-p-d-device-disaggregated-large-language-model-between-cloud-and-devices.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  クラウドのLLMサービングではプリフィルとデコードを別のインスタンスへ配置するP/D分離が普及している。著者のAscend NPUクラウド・Kirin SoC端末による4k～32k入力の実験では、端末が自分のプリフィルを完了するまでの平均時間が端末単独より60%短くなり、利用者にはそれより早いクラウドの第1トークン到着時点で応答を表示できる。

- **2025-07 · [LeMix: Unified Scheduling for LLM Training and Inference on Multi-GPU Systems](2025-2507.21276-lemix-unified-training-inference-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  LeMixは継続学習と推論を同一GPU群へ共置し、事前予測した空き時間・応答遅延・メモリ量でタスク配置と実行順を調整する。固定分離比でスループット最大3.53倍、SLO達成率最大2.12倍を報告。

- **2025-07 · [A Thermal-aware Workload Scheduler for High-performance LLM Inference in Cooling-regulated Datacenters](2025-a06f210bac8b-a-thermal-aware-workload-scheduler-for-high-performance-llm-inference-in.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  本研究は、データセンターの冷却設定温度を高めることで冷却電力を節約しようとすると、GPUの熱保護動作（thermal throttling）が逆に推論処理量を低下させる、という運用上の競合を扱う。従来の推論スケジューラはGPU利用率とトークン処理量を最適化しても、この熱的な履歴状態を明示的には考慮しない。

- **2025-06 · [Near-Optimal Online Deployment and Routing for Streaming LLMs](2025-2506.17254-near-optimal-online-deployment-and-routing-for-streaming-llms.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  流入するモデル群から同時稼働数の上限内で段階ごとに配備集合を楽観的に選び、段階内では予算と処理上限を満たす線形計画で問合せを振り分ける二層の方式で、後悔が問合せ数の三分の二乗の水準という理論の下限と一致する近最適性を示した。

- **2025-05 · [Recursive Offloading for LLM Serving in Multi-tier Networks](2025-2505.16502-recursive-offloading-for-llm-serving-in-multi-tier-networks.md)**  
  実装：[✓](https://github.com/wuzhiyuan2000/RecServe) ・ リポジトリ内被引用：2  
  端末→エッジ→クラウドを信頼度で再帰的に上げ、履歴分位点から閾値を自動適応してCloudServe比50%以上の通信削減を狙う多層LLMサービング。

- **2025-04 · [NoWag: A Unified Framework for Shape Preserving Compression of Large Language Models](2025-2504.14569-nowag-a-unified-framework-for-shape-preserving-compression-of-large-lang.md)**  
  実装：[✓](https://github.com/LawrenceRLiu/NoWag) ・ リポジトリ内被引用：2  
  NoWag（Normalized 重み and 活性値 Guided Compression）は、学習済みLLMの重み行列を入出力形状を保ったまま低ビット量子化または疎化するための共通枠組みである。NoWag-Pも50%非構造剪定ではWandaより低いperplexityを示す。

- **2025-03 · [AccelGen: Heterogeneous SLO-Guaranteed High-Throughput LLM Inference Serving for Diverse Applications](2025-2503.13737-accelgen-heterogeneous-slo-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  SLOから各反復のトークン予算を決める動的分割、残り猶予順の優先付け、GPU計算とKVキャッシュを同時に詰める処理群選択を組み合わせ、長短入力混在で有効処理量とSLO達成率を改善する。

- **2025-02 · [Hybrid Offline-online Scheduling Method for Large Language Model Inference Optimization](2025-2502.15763-hybrid-offline-online-scheduling-method-for-large-language-model-inferen.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  LLaMA-65B、GSM8Kの1319要求、8基のAscend計算ユニットで、ベースラインの総完了時間201.00秒・利用率80.2%を、全方式併用で190.58秒・89.06%へ改善した（原著§V、図6–9）。

- **2025-01 · [iServe: An Intent-based Serving System for LLMs](2025-2501.13111-iserve-intent-based-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  軽量なモデル・フィンガープリントで多数の並列化・圧縮構成の遅延とメモリを推定し、利用者の遅延・費用意図とGPU空き状況に合わせて配備構成を自動選択することで、遅延77.62%削減、SLO達成3.03〜7.09倍、GPUスループット4.72倍を示す。

- **2025-12 · [Splitwise: Collaborative Edge–Cloud Inference for LLMs via Lyapunov-Assisted DRL](2025-2512.23310-splitwise-collaborative-edge-cloud-inference-for-llms-via-lyapunov-assis.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  モデルを注意ヘッド単位まで細かく割ってエッジとクラウドへ振り分け、その振り分けをキューの安定性を報酬へ組み込んだ強化学習で帯域変動に追随させることで、遅延1.4から2.8倍の改善と最大41パーセントの省エネルギーを実機で示した協調推論の枠組み。

- **2025-12 · [SpaceServe: Spatial Multiplexing of Complementary Encoders and Decoders for Multimodal LLMs](2025-b801ff7cdf66-spaceserve-spatial-multiplexing-of-complementary-encoders-and-decoders-f.md)**  
  実装：[✓](https://github.com/gofreelee/SpaceServe) ・ リポジトリ内被引用：1  
  画像エンコーダは大きな行列演算を行う計算律速、デコーダの1トークン生成は重み・KVキャッシュの読み込みが支配的なメモリ律速になりやすい。SMを何基ずつ割り当てるかはオフラインの演算子プロファイルから作る資源効用曲線に基づき、要求の画像解像度・入力長・負荷に応じてオンラインで変える。

- **2025-12 · [Mesh-Attention: A New Communication-Efficient Distributed Attention with Improved Data Locality](2025-2512.20968-mesh-attention-a-new-communication-efficient-distributed-attention-with-.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Mesh-注意機構は、数十万から100万トークンの系列に対して注意機構を多数のGPUへ分割する際、各GPUが受け取る問い合わせ（Q）と鍵・値（KV）の転送量を同時に抑える分散注意アルゴリズムである。

- **2025-12 · [DynaPipe: Dynamic Layer Redistribution for Efficient Serving of LLMs with Pipeline Parallelism](2025-600ed7f01044-dynapipe-dynamic-layer-redistribution-for-efficient-serving-of-llms-with.md)**  
  実装：[✓](https://github.com/xhx1022/DynaPipe) ・ リポジトリ内被引用：1  
  そのため最終段だけ負荷が重くなり、前段のGPUが待つ「パイプラインの空隙（パイプライン bubble）」が生じる。予測器、空隙認識スケジューラ、移行調整器の三要素で構成される。

- **2025-11 · [SIMPLE: Disaggregating Sampling from GPU Inference into a Decision Plane for Faster Distributed LLM Serving](2025-2512.00719-simple-disaggregating-sampling-from-gpu-inference-into-a-decision-plane-.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  単にCPUへ処理を移すだけではCPUメモリー走査が遅くなるため、バッチ方向の並列化、履歴の増分更新、頻出語彙への確率質量集中を組み合わせ、GPUが次の計算を行う時間へ抽出を重ねる。提案方式の実機評価では、比較対象のvLLMに対して生成スループットが最大96%増加し、出力トークン時間の95パーセンタイル（P95）が20〜65%短縮したと報告する。

- **2025-11 · [MaverIQ: Fingerprint-Guided Extrapolation and Fragmentation-Aware Layering for Intent-Based LLM Serving](2025-ef9c70168212-maveriq-fingerprint-guided-extrapolation-and-fragmentation-aware-layerin.md)**  
  実装：[✓](https://github.com/UT-SysML/MaverIQ) ・ リポジトリ内被引用：1  
  MaverIQは、大規模言語モデル（Large Language モデル; LLM）の推論サービスを配備する際、利用者が「遅延を最小化したい」「費用上限を守りたい」「精度を落とせない」といった目的を指定するだけで、モデル圧縮、テンソル並列（テンソル Parallelism; TP）、パイプライン並列（パイプライン Parallelism…

- **2025-11 · [Fast LLM Post-training via Decoupled and Fastest-of-N Speculation](2025-2511.16193-fast-llm-post-training-via-decoupled-and-fastest-of-n-speculation.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  大規模言語モデルの強化学習による後学習では、各学習ステップの前半で多数の問題に対する応答を生成し、報酬を計算してからパラメータを更新する。ChengらのSpecActorは、この待ち時間を単に他の学習処理で埋めるのではなく、ロールアウトそのものを投機的復号で高速化するシステムである。

- **2025-11 · [FailSafe: High-performance Resilient Serving](2025-2511.14116-failsafe-resilient-tensor-parallel-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  GPU障害後も任意数のGPUでテンソル並列推論を継続し、KVキャッシュ配置・注意計算・要求割当を均衡化しながら状態復旧を高速化する。

- **2025-11 · [Distributed LLM Serving on Consumer-Grade GPUs by Reconciling Computation and Communication](2025-7375569eb00f-distributed-llm-serving-on-consumer-grade-gpus-by-reconciling-computatio.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  プリフィルの巨大な活性値転送がデコードを待たせる競合を、転送のチャンク分割と重み付き優先スケジューリング、空き時間に合わせたチャンク量の即時決定、マイクロバッチ拡張で解く分散サービングMoLinkを提案し、RTX 4090の3台構成でTTFTを最大46%削減した。

- **2025-11 · [Adaptive Scheduling of Multimodal Large Language Model in Intelligent Edge Computing](2025-aa3980d056fb-adaptive-scheduling-of-multimodal-large-language-model-in-intelligent-ed.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  MLLMを符号器とLLMへ分離して異種エッジデバイスへ分散配置し、符号化の構成（コンポーネント・電力・負荷）選択を安全制約付きGP-UCBバンディットで適応的に決める方式。実測駆動の評価で総エネルギーを比較対象より13〜40%削減した。

- **2025-10 · [From Principles to Practice: A Systematic Study of LLM Serving on Multi-core NPUs](2025-2510.05632-systematic-study-multicore-npu-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  マルチコアNPU向け多層シミュレータで、テンソル分割・コア配置・SRAM/HBM管理・プリフィルとデコードの分離/融合をQwen3各サイズで比較し、入力長・通信競合・負荷構成ごとに有利な設計を明らかにする研究。

- **2025-09 · [MACE: A Hybrid LLM Serving System with Colocated SLO-aware Continuous Retraining Alignment](2025-2510.03283-mace-a-hybrid-llm-serving-system-with-colocated-slo-aware-continuous-ret.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  一定時間ごとに再学習する方式はモデル更新が遅れ、更新を最優先する方式は利用者への応答を待たせる。A6000 AdaではAdaInf比で10%再学習率の推論スループット最大1.46倍、入力事前計算遅延最大63%削減を報告する。

- **2025-09 · [A Predictive and Synergistic Two-Layer Scheduling Framework for LLM Serving](2025-2509.23384-synergysched-predictive-two-layer-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  オンライン性能モデルをエンジン内SLO対応処理群形成とクラスタ先読み配送の共通信号にし、二層間の情報断絶を閉じて動的・異種LLM配信の遅延とSLO達成率を改善する。

- **2025-08 · [Pruning Long Chain-of-Thought of Large Reasoning Models via Small-Scale Preference Optimization](2025-2508.10164-pruning-long-chain-of-thought-of-large-reasoning-models-via-small-scale-.md)**  
  実装：[✓](https://github.com/SleepyWithoutCoffee/Small_Scale) ・ リポジトリ内被引用：1  
  大規模推論モデル（LRM）は、複雑な数学問題や知識問題に答えるために長いChain-of-Thought（CoT）を生成する。大規模なオンライン強化学習で長さ報酬を最適化する方式は、学習用の大量生成と複雑な実行基盤を要する。

- **2025-07 · [Resource Multiplexing in Tuning and Serving Large Language Models](2025-350ca60c84cd-resource-multiplexing-in-tuning-and-serving-large-language-models.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  推論とファインチューニングを同じGPUへ相乗りさせるため、推論の遅延制約の中で調整作業をイテレーション単位で差し込み、調整を中断可能な形に変換し、両者のリクエストをまとめて処理する多重化システム。推論のSLOを守りながら調整のスループットが最大で約15倍になった。

- **2025-07 · [Enabling Efficient GPU Communication over Multiple NICs with FuseLink](2025-72feac01c8db-enabling-efficient-gpu-communication-over-multiple-nics-with-fuselink.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  GPUとネットワークカードの静的な結び付けによる帯域の無駄を解くため、サーバ内のGPU間接続を使って空いているカードへトラフィックを中継する通信方式。バッファの再マッピングで中継し、実行中のタスクを妨げないよう優先度付きで制御する。サーバ間帯域は最大212GB/s、LLMサービングの初回トークン遅延は最大2.73倍短縮した。

- **2025-06 · [On-the-Fly Adaptive Distillation of Transformer to Dual-State Linear Attention for Long-Context LLM Serving](2025-2506.09316-on-the-fly-adaptive-distillation-of-transformer-to-dual-state-linear-att.md)**  
  実装：[✓](https://github.com/utnslab/DSLA-Serve) ・ リポジトリ内被引用：1  
  DSLA-Serveは、大規模言語モデル（LLM）の長文推論で増大する自己注意（self-注意機構）の計算量とKVキャッシュ容量を、自己注意層の一部を線形注意へ置き換えることで削減する方式である。報告された代表値は、元のLlama2-7Bに対して約2.29倍、ハイブリッドモデルZamba-7Bに対して約3.0倍の推論高速化である。

- **2025-06 · [Context-Aware CodeLLM Eviction for AI-assisted Coding](2025-2506.18796-context-aware-codellm-eviction-for-ai-assisted-coding.md)**  
  実装：[✓](https://figshare.com/s/1a30559050bc43d5fefd) ・ リポジトリ内被引用：1  
  自前ホストのCodeLLMサービングで、最終利用時刻・再読み込み時間・将来需要・タスク重要度の4要素からエビクションスコアを計算して追い出し先を決めるCACEを提案し、LRU比でTTFT最大70%減・読み込みオーバーヘッド最大31%減を実機で示した研究。

- **2025-05 · [QoS-Efficient Serving of Multiple Mixture-of-Expert LLMs Using Partial Runtime Reconfiguration](2025-2505.06481-qos-efficient-serving-of-multiple-mixture-of-expert-llms-using-partial-r.md)**  
  実装：[✓](https://github.com/hamid-74/Multi-MoE) ・ リポジトリ内被引用：1  
  混合専門家モデル（Mixture-of-Experts; MoE）は、入力ごとに少数の専門家だけを選択して計算するため、全パラメータ数が大きくても演算量を抑えられる。

- **2025-01 · [FlexQuant: Elastic Quantization Framework for Locally Hosted LLM on Edge Devices](2025-2501.07139-flexquant-elastic-quantization-framework-for-locally-hosted-llm-on-edge-.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  異なるビット幅の量子化モデルのモジュールを混ぜたハイブリッド群を木探索で生成し、約100MB粒度でメモリへ合わせられる弾性配備を小さなストレージで実現する枠組み。

- **2025-12 · [Trustworthy and Controllable Professional Knowledge Utilization in Large Language Models with TEE-GPU Execution](2025-2512.16238-trustworthy-and-controllable-professional-knowledge-utilization-in-large.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  専門知識を分離したアダプタとしてTEE内でだけ実行し、基盤モデルはGPUで実行する分割実行システムPKUSの研究。

- **2025-12 · [ProServe: Unified Multi-Priority Request Scheduling for LLM Serving](2025-2512.12928-proserve-unified-multi-priority-request-scheduling-for-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  局所ではSlideBatchingが負荷に応じて期限順と利得密度順を切り替え、割り込みで必要になるKVキャッシュの退避・復元を計算と重ねる。Qwen2-7B・Qwen3-32BとAscend 910B上の評価で、比較スケジューラに対しシステム利得最大35%、SLO達成率最大52%の改善を報告した。

- **2025-12 · [PACO: Predictive Auto-Configuration for SLO-Constrained Large Language Model Inference Serving](2025-bb64608d032b-paco-predictive-auto-configuration-for-slo-constrained-large-language-mo.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LLMサービングの構成を、負荷予測と学習済み尾遅延モデルと費用最小探索で60秒ごとに先回りして選び直すPACOは、反応型オートスケーラ比でSLO違反ウィンドウを27.6%から3.4%へ減らし、静的ピーク構成比でコストを60.5%削減する。

- **2025-12 · [MS-SSM: A Multi-Scale State Space Model for Efficient Sequence Modeling](2025-2512.23824-ms-ssm-a-multi-scale-state-space-model-for-efficient-sequence-modeling.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  状態空間モデル（state space モデル; SSM）は、過去の情報を有限次元の内部状態へ圧縮し、入力を逐次取り込むことで長い系列を効率よく処理する。ListOpsの階層演算予測ではMambaの38.02%に対してMS-SSM(S6)は63.04%、MS-SSM(S4)は62.83%を報告する。

- **2025-12 · [Efficient Multi-Model Orchestration for Self-Hosted Large Language Models](2025-2512.22402-efficient-multi-model-orchestration-for-self-hosted-large-language-model.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  キーワード規則とDistilBERT分類器でクエリの複雑さを見積もり、関連性・遅延・コストの多目的スコアでモデルとバックエンドの組を選んで、アイドルなモデルはゼロへスケールするKubernetes上の自己ホスト向け多モデルオーケストレーションで、静的配置より成功率・遅延・GPUコストを同時に改善した。

- **2025-12 · [Efficient Mixture-of-Agents Serving via Tree-Structured Routing, Adaptive Pruning, and Dependency-Aware Prefill-Decode Overlap](2025-2512.18126-efficient-mixture-of-agents-serving-via-tree-structured-routing-adaptive.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  FaSTeR-MoAは、複数の大規模言語モデル（large language モデル、LLM）が候補回答を生成し、別のモデルが統合するエージェント混合（mixture of agents、MoA）の推論処理を高速化する方式である。

- **2025-12 · [Dynamic Batch Processing with FlexiDecode Scheduler for Efficient LLM Inference in IIoT](2025-2ecac9d021b3-dynamic-batch-processing-with-flexidecode-scheduler-for-efficient-llm-in.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  出力長予測に基づいて残り生成の長いリクエストを一時停止し、新規プリフィルへ枠を譲りながらデコードバッチサイズを負荷に応じて動的に変えるスケジューラFDSを提案し、単一GPU実測でvLLM比のエンドツーエンド遅延を最大23パーセント削減し計算利用率を約10パーセント高めた研究。

- **2025-12 · [Dora: QoE-Aware Hybrid Parallelism for Distributed Edge AI](2025-2512.10990-dora-qoe-aware-hybrid-parallelism-for-distributed-edge-ai.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  体験品質の遅延とエネルギー制約を満たす候補だけを動的計画法で絞り、共有リンクの競合を入れた通信スケジューリングと実行時の計画混合で仕上げることで、エッジ分散推論と学習で最大6.3倍の高速化と最大82%の省エネルギーを得たハイブリッド並列プランナー。

- **2025-12 · [An Online Fragmentation-Aware Scheduler for Managing GPU-Sharing Workloads on Multi-Instance GPUs](2025-2512.16099-an-online-fragmentation-aware-scheduler-for-managing-gpu-sharing-workloa.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MIGの配置制約が生むフラグメンテーションに対し、到着時はしきい値付き負荷分散と断片化コスト最小の配置、終了時はジョブ移行で再編成するオンラインスケジューラ。動的分割で待ち時間を平均30%以上短縮し、全機構でメイクスパンを最大35%改善する。

- **2025-11 · [Symbiosis: Multi-Adapter Inference and Fine-Tuning](2025-2507.03220-symbiosis-multi-adapter-inference-and-fine-tuning.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Symbiosisは、基盤モデルの凍結層を共有サービスへ分離し、利用者固有の注意・アダプタ・状態を各clientに残す設計によって、推論と微調整を同じ仕組みで扱う。

- **2025-11 · [Parallel Vision Token Scheduling for Fast and Accurate Multimodal LMMs Inference](2025-2511.18875-parallel-vision-token-scheduling-for-fast-and-accurate-multimodal-lmms-i.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ParVTS（Parallel Vision Token Scheduling）は、高解像度画像を入力するマルチモーダル大規模言語モデル（MLLM）において、視覚トークンを一律に残すか捨てるかという二者択一を避ける推論時手法である。

- **2025-11 · [Optimizing Long-context LLM Serving via Fine-grained Sequence Parallelism](2025-2511.06247-optimizing-long-context-llm-serving-via-fine-grained-sequence-parallelis.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  系列並列化（sequence parallelism、SP）は一つの入力系列を複数GPUへ分けて注意計算を実行する技術だが、要求全体に固定のSP数を割り当てると、先に空いたGPUだけでは開始できず、同期相手を待つ時間が生じる。

- **2025-11 · [MoSKA: Mixture of Shared KV Attention for Efficient Long-Sequence LLM Inference](2025-2511.06010-moska-mixture-of-shared-kv-attention-for-efficient-long-sequence-llm-inf.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MoSKA（Mixture of Shared KV 注意機構）は、複数のLLM要求が共通の長大な文書・知識ベースを参照する状況で、KVキャッシュを共有して容量を節約するだけではメモリ帯域の負荷が解消しないという問題を扱う。

- **2025-11 · [Harli: SLO-Aware Co-location of LLM Inference and PEFT-based Finetuning on Model-as-a-Service Platforms](2025-2511.11729-harli-slo-aware-co-location-of-llm-inference-and-peft-based-finetuning-o.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  デコード専用GPUの遊休SMへPEFT微調整を同居させ、KVキャッシュの空き領域の貸し出しと遅延予測に基づくSM配分で、推論QoSを守りつつ微調整スループットを平均46.2パーセント高めるサービング方式。

- **2025-11 · [FastForward Pruning: Efficient LLM Pruning via Single-Step Reinforcement Learning](2025-2511.18977-fastforward-pruning-efficient-llm-pruning-via-single-step-reinforcement-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  層別疎性の配分探索を、予算充足を決定的マッピングへ分離した単一ステップ強化学習と進行カリキュラムで高速化し、リッジ回帰較正と組み合わせる構造化枝刈りフレームワーク。

- **2025-11 · [DyOrc: Efficient Serving of Dynamic Machine Learning Workflows](2025-05067fc6be56-dyorc-efficient-serving-of-dynamic-machine-learning-workflows.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  条件分岐で呼ぶ部品が変わる動的ワークフローを、部品ごとの独立サービス化とリクエストをまたぐバッチ処理、マルコフ予測による投機的スケジューリングと先行ロード、同一デバイス内のゼロコピー受け渡しで高速化し、実測で平均遅延を最大198%改善したサービングシステム。

- **2025-11 · [Automated Dynamic AI Inference Scaling on HPC-Infrastructure: Integrating Kubernetes, Slurm and vLLM](2025-2511.21413-automated-dynamic-ai-inference-scaling-on-hpc-infrastructure-integrating.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  HPCのSlurmジョブとして起動するvLLMを、Kubernetes上のマイクロサービス群が管理し、OpenAI互換ゲートウェイで同期型推論を提供するアーキテクチャ。PostgreSQLを中心にジョブ投入・ヘルス判定・メトリクス駆動の自動スケーリングを回し、RAMSES実機で同時1000リクエストまでの予備評価とゲートウェイのボトルネックを報告する。

- **2025-11 · [A Scalable NorthPole System with End-to-End Vertical Integration for Low-Latency and Energy-Efficient LLM Inference](2025-2511.15950-a-scalable-northpole-system-with-end-to-end-vertical-integration-for-low.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本研究はIBMの専用ニューラル推論アクセラレータNorthPoleを288枚組み合わせ、18台の2Uサーバからなるラックへ実装した大規模言語モデル推論システムである。2,048トークン文脈、28同時利用者の一インスタンスで、最初のトークンまでの時間64.8ミリ秒、トークン間遅延2.8ミリ秒、出力処理量10,341トークン/秒を報告する。

- **2025-10 · [Scaling Up Efficient Small Language Models Serving and Deployment for Semantic Job Search](2025-2510.22101-scaling-up-efficient-small-language-models-serving-and-deployment-for-se.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  求人検索の適合度採点を、プルーニングで4割小型化した小型モデルと強化学習で93パーセント圧縮した求人説明要約、プリフィル専用のサービング最適化で回し、オンラインスループットを10倍超へ引き上げた実運用報告。

- **2025-10 · [Improving LLM Reasoning via Dependency-Aware Query Decomposition and Logic-Parallel Content Expansion](2025-2510.24390-improving-llm-reasoning-via-dependency-aware-query-decomposition-and-log.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  回答を要点と依存グラフへ分解して独立な要点を並行展開し、複数質問間では計算集約的な要点生成とメモリ集約的な展開を重ねるパイプラインで、推論の速度と品質を両立させる枠組み。

- **2025-10 · [FIRST: Federated Inference Resource Scheduling Toolkit for Scientific AI Model Access](2025-2510.13724-first-federated-inference-resource-scheduling-toolkit-for-scientific-ai-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  高性能計算クラスタ群へOpenAI互換の推論サービスを連合提供するFIRSTを提案し、温かいノードの維持と自動増減で対話利用に応え、実配置で10か月に870万要求と100億トークン超の生成を処理した。

- **2025-10 · [Best of mini-N in-loop Sampling: A Contextual Quality Reward Model for Reliable and Efficient Best-of-N Sampling](2025-2510.04087-best-of-mini-n-in-loop-sampling-a-contextual-quality-reward-model-for-re.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Best-of-N（BoN）は、同じプロンプトに対してN個の回答候補を生成し、報酬モデルで最も高いものを採用する。多数の候補を生成すれば高品質な回答に出会いやすくなるが、生成費用が増え、さらに候補がすべて不適切でも相対順位の1位を出力してしまう。安全性と速度を同時に無償で改善する手法ではなく、明確な閾値・品質交換関係を持つ。

- **2025-09 · [SplitQuant: Resource-Efficient LLM Offline Serving on Heterogeneous GPUs via Phase-Aware Model Partition and Adaptive Quantization](2025-a2e6bfa9ec8a-splitquant-resource-efficient-llm-offline-serving-on-heterogeneous-gpus-.md)**  
  実装：[✓](https://github.com/tonyzhao-jt/LLM-PQ) ・ リポジトリ内被引用：0  
  SplitQuantは、計算能力・メモリ容量・対応する低精度演算が異なるGPUを組み合わせたクラスタで、LLMのオフラインバッチ推論を効率化するシステムである。10種類のクラスタを用いた評価では最大2.34倍、平均1.61倍のスループット向上を報告する。

- **2025-09 · [SEQR: Secure and Efficient QR-based LoRA Routing](2025-2509.18093-seqr-secure-and-efficient-qr-based-lora-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  教師なしLoRAルーティングを活性化ノルム最大化として定式化し、共有して凍結したA行列とB行列のQR分解により、ノルム最大のアダプタ選択を数学的に保証しながら計算量をアダプタ数×ランク二乗まで落とす方式。代表条件でSPECTRの約500分の1のFLOPs、正規化タスク性能は平均93.5で最高。

- **2025-09 · [Scaling Up Throughput-oriented LLM Inference Applications on Heterogeneous Opportunistic GPU Clusters with Pervasive Context Management](2025-2509.13201-scaling-up-throughput-oriented-llm-inference-applications-on-heterogeneo.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  遅延非感受のスループット指向LLM推論を異種混合の機会的GPUクラスタで動かすため、モデル等の共通計算文脈をワーカーに常駐させて再利用する遍在的文脈管理を提案し、実行時間を98.1%削減した研究。

- **2025-09 · [Intra-request branch orchestration for efficient LLM reasoning](2025-2509.24957-intra-request-branch-orchestration-for-efficient-llm-reasoning.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は、推論時に複数のChain-of-Thought（CoT）枝を生成して多数決を取る自己整合性（SC）のトークン費用とリクエスト完了遅延を同時に削減するDUCHESSを提案する。

- **2025-08 · [Pruning Large Language Models by Identifying and Preserving Functional Networks](2025-2508.05239-pruning-large-language-models-by-identifying-and-preserving-functional-n.md)**  
  実装：[✓](https://github.com/WhatAboutMyStar/LLM_ACTIVATION) ・ リポジトリ内被引用：0  
  MLPニューロンの信号に層ごとCanICAをかけて同時に活動するニューロン群（機能ネットワーク）を抽出し、そのマスクに属するニューロンを残す構造化枝刈り。Vicuna-7Bの20パーセント枝刈りでWikiText-2パープレキシティ15.85と、SliceGPTの60.88などを大きく上回った。

- **2025-08 · [Privacy-Preserving Inference for Quantized BERT Models](2025-2508.01636-privacy-preserving-inference-for-quantized-bert-models.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MPCによる秘匿推論の重さの主因である浮動小数点演算と切り捨てを、重み1ビット・活性値4ビットの層別量子化と、複数入力ルックアップテーブルによるソフトマックス・精度変換で置き換え、切り捨て負担を原理的に消したBERT秘匿推論方式。GLUE平均正解率は全精度87.2に対し82.9を保ち、推論は先行方式比で最大22倍速くなった。

- **2025-07 · [Vulnerability to Stability: Scalable Large Language Model in Queue-Based Web Service](2025-8ff4d782b598-vulnerability-to-stability-scalable-large-language-model-in-queue-based-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模言語モデルをウェブサービスとして公開すると、通常時は問題なく応答できても、同時リクエストが集中した途端に応答時間が跳ね上がり、サービス全体が応答不能に近づく。本論文の提案は、リクエストの受付とモデル実行の間にキューを挟むウェブサービス構成である。

- **2025-07 · [MoLink: Distributed and Efficient Serving Framework for Large Models](2025-2507.05043-molink-distributed-and-efficient-serving-framework-for-large-models.md)**  
  実装：[✓](https://github.com/oldcpple/MoLink) ・ リポジトリ内被引用：0  
  MoLinkは、専用の高速相互接続を持たないGPUを複数台集め、大きな言語モデルをパイプライン並列で提供するシステムである。100 Mbps・往復遅延10 ms・毎秒1要求のとき、MoLinkは196.142 トークン/sで、Petals 45.343、vLLM 135.86を上回る。

- **2025-07 · [InferLog: Accelerating LLM Inference for Online Log Parsing via ICL-oriented Prefix Caching](2025-2507.08523-inferlog-accelerating-llm-inference-for-online-log-parsing-via-icl-orien.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ログ解析の文脈内学習の例と順序を過去リクエストの接頭辞に合わせてKVキャッシュ再利用を高め、メタ学習でvLLM設定も合わせることで、精度を保ったままp95遅延とスループットを大きく改善する推論最適化。

- **2025-07 · [Exploring the Dynamic Scheduling Space of Real-Time Generative AI Applications on Emerging Heterogeneous Systems](2025-2507.14715-exploring-the-dynamic-scheduling-space-of-real-time-generative-ai-applic.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  実時間モデルと生成AIを同時実行するRTGenワークロードをAMD Ryzen AI実機で全バックエンド測定し、最適実行先がモデルと生成段階で逆転すること、EDFはLLMを飢餓させFCFSは期限違反57.6%に達すること、初回トークン優先のFTFがTTFTを保ちつつ違反率を約半減させることを示したスケジューリング空間の特性評価。

- **2025-06 · [TagRouter: Learning Route to LLMs through Tags for Open-Domain Text Generation Tasks](2025-2506.12473-tagrouter-learning-route-to-llms-through-tags-for-open-domain-text-gener.md)**  
  実装：[✓](https://huggingface.co/itpossible/TagGenerator) ・ リポジトリ内被引用：0  
  クエリをタグ集合へ圧縮し、タグ単位のモデル別勝敗スコアとコストしきい値で推論前に振り分ける再学習不要のルーティングで、実クエリで最大モデル単独より受入率を上げながら費用を17.20%削減した。

- **2025-06 · [Optimizing MoE Routers: Design, Implementation, and Evaluation in Transformer Models](2025-2506.16419-optimizing-moe-routers-design-implementation-and-evaluation-in-transform.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本稿は新しい分散MoEサービング基盤を提案するのではなく、ルーティングの設計選択がパラメータ数、トークン処理遅延、選択分布の集中度、既存モデルへの組込み難度にどう効くかを実装比較する研究である。

- **2025-06 · [Diagonal Batching Unlocks Parallelism in Recurrent Memory Transformers for Long Contexts](2025-2506.05229-diagonal-batching-unlocks-parallelism-in-recurrent-memory-transformers-f.md)**  
  実装：[✓](https://github.com/svtdanny/diagonal-batching) ・ リポジトリ内被引用：0  
  Recurrent メモリ Transformer（RMT）は入力を短いセグメントに分け、固定サイズのメモリ状態を次のセグメントへ引き継ぐことで、文脈全体を一度に注意へ載せずに処理できる。この手法は重みを削る、近似注意へ変える、再帰状態を近似する方法ではなく、既存モデルの計算順序を依存関係の許す範囲で入れ替えるランタイムスケジューリングである。

- **2025-06 · [Adaptive Request Scheduling for CodeLLM Serving with SLA Guarantees](2025-2506.19677-adaptive-request-scheduling-for-codellm-serving-with-sla-guarantees.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  SABERは、各要求の期限と現在実行中の要求を見ながら、新しい要求をバッチへ入れてよいかを予測するSLA-awareスケジューラである。

- **2025-05 · [How Many Parameters Does Your Task Really Need? Task Specific Pruning with LLM-Sieve](2025-2505.18350-how-many-parameters-does-your-task-really-need-task-specific-pruning-wit.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  一方、用途と関係の薄い行列を強く圧縮できれば、同じ品質許容差のもとで大幅な容量削減が期待できる。70Bの感情分類では品質差1%以内で55%、5%以内で75%のパラメータを削減できたと報告する。

- **2025-05 · [Harmonia: End-to-End RAG Serving Optimization](2025-2505.07833-harmonia-end-to-end-rag-serving-optimization.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Harmoniaは開発者のPythonワークフローからコンポーネント依存関係を抽出し、CPU/GPUとメモリを配置して、実行中の負荷や分岐頻度に応じて再配分する。

- **2025-04 · [BROS: Efficient LLM Serving on Hybrid Real-time and Best-effort Requests](2025-2504.0959-bros-efficient-llm-serving-on-hybrid-real-time-and-best-effort-requests.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  遅延重視のRTリクエストとスループット重視のBEリクエストを同じLLM基盤へ同居させるBROSは、SLO残り時間に基づく動的優先度スケジューリングと、KVキャッシュブロックを両種別が反対方向から共有する双方向レイアウトで、RT遅延を最大74.20%削減しつつBEスループットの低下を小さく抑える。

- **2025-03 · [SLA-Awareness for AI-assisted coding](2025-2503.19876-sla-awareness-for-ai-assisted-coding.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  混在するコーディング課題の連鎖全体へサービス品質目標から余裕時間を配分し、余裕基準のスケジューリングと違反数基準のスケーリングで、Ray Serve比で有効スループット10パーセント増と利用率41.1パーセント増を出す実行系CATO。

- **2025-03 · [Priority-Aware Preemptive Scheduling for Mixed-Priority Workloads in MoE Inference](2025-2503.09304-priority-aware-preemptive-scheduling-for-mixed-priority-workloads-in-moe.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エキスパート単位でベストエフォートジョブを横取りするMoE向け優先度スケジューラ。遅延敏感ジョブの初トークン遅延を平均65.5倍下げ、スループットは維持する。

- **2025-03 · [Alchemist: Towards the Design of Efficient Online Continual Learning System](2025-2503.01066-alchemist-towards-the-design-of-efficient-online-continual-learning-syst.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Alchemistは、LLMのサービングとオンライン継続学習を別々のGPUやプロセスで実行すると、サービングのプリフィルで既に計算した中間活性を学習側が再計算してしまうことに着目したシステムである。著者らの分析では、この重複した順伝播計算がオンライン学習時間の30～42%を占める。

- **2025-02 · [TranSQL+: Serving Large Language Models with SQL on Low-Resource Hardware](2025-2502.02818-transql-serving-large-language-models-with-sql-on-low-resource-hardware.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  計算グラフを純粋なSQLへ変換し関係データベースを推論エンジンとして使うことで、GPUなし・低メモリ機器でも大規模言語モデルを動かすコード生成方式。

- **2025-02 · [PPQformer: Privacy-Preserving Quantized Transformer for Efficient and Secure Inference.](2025-ab6ea28d1fd1-ppqformer-privacy-preserving-quantized-transformer-for-efficient-and-sec.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  RSS型の多者間計算による秘匿Transformer推論へ重み・活性値の8ビット量子化とSmoothQuant平滑化を組み込み、環を16ビット化してメモリを半減し、安全なReLU・Softmax・LayerNormプロトコルと合わせて、BERT-baseでMPCFormer比で推論時間を約半分、通信量を約3分の1にした方式PPQformer。

- **2025-01 · [Mixed-Precision Graph Neural Quantization for Low Bit Large Language Models](2025-2501.18154-mixed-precision-graph-neural-quantization-for-low-bit-large-language-mod.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本研究は、学習済み大規模言語モデルの重みを平均2ビット前後へ事後量子化する際、すべての重み列に同じビット幅を割り当てると重要な列の誤差が大きくなり、困惑度が急激に悪化する問題を扱う。原著の効率評価はRTX 4090上の量子化前処理時間であり、生成トークン/sやエンドツーエンド推論時間の改善は示していない。

- **2025-01 · [Faster, Cheaper, Just as Good: Cost- and Latency-Constrained Routing for LLMs](2025-d4cc4157cfaf-faster-cheaper-just-as-good-cost-and-latency-constrained-routing-for-llm.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  各モデルの応答品質と応答長を予測し、費用上限と遅延上限の下で純便益が最大のモデルへプロンプトを振り分けるオンラインルーティング方式で、待ち時間を含む遅延モデルにより負荷分散も同時に扱う。

### 3年前（2024-01〜2024-12）

- **2024-07 · [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving](2024-2401.09670-distserve-disaggregating-prefill-decoding-goodput.md)**  
  実装：[✓](https://github.com/LLMServe/DistServe) ・ リポジトリ内被引用：883  
  DistServeは、二段階を異なるGPU群へ分離し、事前入力処理側と逐次復号側の装置配分、モデル並列化、要求の束ね方を独立に決める。OSDI 2024の論文は、四ノード・計32台のA100 80GBを用い、OPT-13B、OPT-66B、OPT-175Bと三種のアプリケーションを評価した。

- **2024-03 · [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](2024-2403.02310-sarathi-serve-chunked-prefills-stall-free-scheduling.md)**  
  実装：[✓](https://github.com/microsoft/sarathi-serve) ・ リポジトリ内被引用：696  
  本論文の重要な点は、単純に事前入力を分割するだけでなく、デコードと事前入力を同じ反復へ混ぜるスケジューリング規則、反復あたりの総トークン予算、パイプライン並列化での仕事量の均等化を一体で設計したことである。

- **2024-03 · [Cost-Efficient Large Language Model Serving for Multi-turn Conversations with CachedAttention](2024-2403.19708-cachedattention-multi-turn-conversation-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：268  
  本研究は、対話型の大規模言語モデル（LLM）において、利用者が同じ会話を再開するたびに過去の文章を読み直して注意機構の鍵・値（KV）を作り直す無駄を、会話状態の耐久保存で削減する。原著が調べたShareGPT会話では73%が複数ターンで、長く続いた会話の新規ターンでは過去の内容に由来する再計算が事前計算時間の最大99%に達する。

- **2024-06 · [Llumnix: Dynamic Scheduling for Large Language Model Serving](2024-2406.03243-llumnix-dynamic-scheduling-live-migration.md)**  
  実装：[✓](https://github.com/AlibabaPAI/llumnix) ・ リポジトリ内被引用：252  
  Llumnixは、複数のGPU実行単位で大規模言語モデルを提供するとき、要求を最初に振り分けて終わりにせず、生成途中でも別の実行単位へ移動するスケジューラである。

- **2024-08 · [DynamoLLM: Designing LLM Inference Clusters for Performance and Energy Efficiency](2024-2408.00741-dynamollm.md)**  
  実装：✓ ・ リポジトリ内被引用：152  
  要求種別ごとのプールと階層制御でGPU数・並列度・周波数を動的最適化し、SLO維持下で推論クラスタのエネルギーを約52%削減する。

- **2024-01 · [ServerlessLLM: Low-Latency Serverless Inference for Large Language Models](2024-2401.14351-serverlessllm-low-latency-serverless-inference.md)**  
  実装：[✓](https://github.com/ServerlessLLM/ServerlessLLM) ・ リポジトリ内被引用：147  
  要求到着時にモデルをGPUへ読み込むサーバーレス環境で、チェックポイントをGPU近くのSSD / DRAMへキャッシュし、高速読み込み器とモデル所在地を考慮した要求配置、生成途中要求の移動を組み合わせてモデル起動待ちを短縮するシステム。

- **2024-05 · [Parrot: Efficient Serving of LLM-based Applications with Semantic Variable](2024-2405.19888-parrot-efficient-serving-llm-applications-semantic-variable.md)**  
  実装：[✓](https://github.com/microsoft/ParrotServe) ・ リポジトリ内被引用：138  
  複数の言語モデル呼出しから成るアプリケーションの入力・出力の関係を、意味変数という抽象化で推論提供側へ公開する。これにより要求間の依存関係、同一接頭部の再利用、アプリケーション全体の完了時間を考慮した要求配置を可能にする。単一要求の速度ではなく、複数要求を組み合わせた作業の完了時間を最適化する研究である。

- **2024-01 · [Inference without Interference: Disaggregate LLM Inference for Mixed Downstream Workloads](2024-2401.11181-tetriinfer.md)**  
  実装：✓ ・ リポジトリ内被引用：138  
  事前充填を固定長チャンク化して復号インスタンスから分離し、生成長予測付き二段階配置で混合LLM要求の干渉を抑える配信システム。

- **2024-01 · [DeepSpeed-FastGen: High-throughput Text Generation for LLMs via MII and DeepSpeed-Inference](2024-2401.08671-deepspeed-fastgen-dynamic-splitfuse.md)**  
  実装：[✓](https://github.com/deepspeedai/DeepSpeed-MII) ・ リポジトリ内被引用：126  
  長いプリフィルを小さく分割し、短いプロンプト・プリフィル 分割片・デコード トークンを毎回ほぼ同じ総トークン数になるよう混ぜることで、長いプリフィルがデコードを止める時間を抑えつつGPUを効率よく使うLLM 提供処理 システム。

- **2024-05 · [Preble: Efficient Distributed Prompt Scheduling for LLM Serving](2024-2407.00023-preble-efficient-distributed-prompt-scheduling.md)**  
  実装：[✓](https://github.com/WukLab/preble) ・ リポジトリ内被引用：125  
  共有部分のキー・バリューキャッシュ（以下、キャッシュ）を再利用すれば入力処理（プリフィル）の再計算を省けるが、従来の再利用は単一装置の中に閉じていた。本方式はこの相反する二つの要求を、要求ごとに判定して切り替える分散スケジューラである。

- **2024-08 · [NanoFlow: Towards Optimal Large Language Model Serving Throughput](2024-2408.12757-nanoflow.md)**  
  実装：[✓](https://github.com/efeslab/Nanoflow) ・ リポジトリ内被引用：123  
  異種GPU資源を使う演算をナノバッチ化して同一装置内で重畳し、自動探索で高スループットな推論パイプラインを構成する。

- **2024-04 · [A Survey on Efficient Inference for Large Language Models](2024-2404.14294-a-survey-on-efficient-inference-for-large-language-models.md)**  
  実装：✓ ・ リポジトリ内被引用：108  
  根本原因を巨大なモデルサイズ、系列長に対して二乗に増える自己注意、逐次的な自己回帰復号へ分け、それぞれが計算量、メモリアクセス量、メモリ容量を通じて遅延、スループット、ストレージ、energyへ波及すると整理する。対策taxonomyはデータ層、モデル層、システム層の3階層である。

- **2024-06 · [MemServe: Context Caching for Disaggregated LLM Serving with Elastic Memory Pool](2024-2406.17565-memserve-context-caching-disaggregated-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：105  
  プリフィルとデコードを別実行単位へ分ける推論提供で、GPU / CPU上のKVキャッシュを実行単位横断で検索・共有・転送できる共通メモリプールを作り、過去接頭部の再利用と処理段階間KV移動を同じ仕組みで扱うシステム。

- **2024-04 · [LoongServe: Efficiently Serving Long-Context Large Language Models with Elastic Sequence Parallelism](2024-2404.09526-loongserve-efficiently-serving-long-context-large-language-models-with-e.md)**  
  実装：[✓](https://github.com/LoongServe/LoongServe) ・ リポジトリ内被引用：103  
  従来の固定テンソル並列は事前充填に必要な多数のGPUを復号中にも占有し、逆に固定の事前充填・復号分離は各GPU群の遊休容量を相互利用できない。著者のSOSP 2024論文では、8基のNVIDIA A800を用いた長文脈モデルの評価で、最大処理率がチャンク化事前充填方式比で最大3.85倍、事前充填・復号分離方式比で最大5.81倍となった。

- **2024-02 · [INFERCEPT: Efficient Intercept Support for Augmented Large Language Model Inference](2024-2402.01869-infercept-intercept-aware-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：96  
  外部ツールや人間応答を待つ間に生成が中断される拡張LLMで、KVキャッシュをGPUに保持する、CPUへ退避する、破棄して再計算するという三つの選択肢を、GPUメモリの時間積で表した浪費量を基準に要求ごとに切り替える推論基盤。

- **2024-08 · [Efficient LLM Scheduling by Learning to Rank](2024-2408.15792-efficient-llm-scheduling-learning-to-rank.md)**  
  実装：[✓](https://github.com/hao-ai-lab/vllm-ltr) ・ リポジトリ内被引用：93  
  正確な生成長を当てる代わりに「どの要求が相対的に短いか」を学習し、その順位で連続バッチ処理を並べ替える。OPT-125M級の補助予測器、ListMLE、要求飢餓を防ぐ優先度昇格を組み合わせ、先着順より最短ジョブ優先に近い配信を実現する。

- **2024-04 · [RAGCache: Efficient Knowledge Caching for Retrieval-Augmented Generation](2024-2404.12457-ragcache-efficient-knowledge-caching-for-retrieval-augmented-generation.md)**  
  実装：✓ ・ リポジトリ内被引用：85  
  RAGCacheは、検索拡張生成（Retrieval-Augmented Generation; RAG）で同じ知識文書が何度も検索されることに着目し、その文書を言語モデルが処理したときの鍵・値キャッシュ（KVキャッシュ）を複数要求で再利用する推論提供システムである。

- **2024-01 · [Infinite-LLM: Efficient LLM Service for Long Context with DistAttention and Distributed KVCache](2024-2401.02669-infinite-llm-distattention-distributed-kvcache.md)**  
  実装：✓ ・ リポジトリ内被引用：78  
  注意計算とKVを系列方向に分散し、クラスタ全体のGPUメモリを共有して最大200万トークンを処理し、提供スループットを1.35〜3.4倍改善する。

- **2024-04 · [Efficient Interactive LLM Serving with Proxy Model-based Sequence Length Prediction](2024-2404.08509-ssjf.md)**  
  実装：[✓](https://github.com/James-QiuHaoran/LLM-serving-with-proxy-models) ・ リポジトリ内被引用：73  
  SSJFはBERT-base代理モデルでLLMの出力長を予測して短い要求を先に処理し、FCFS比で平均完了時間を30.5〜39.6%削減する。

- **2024-11 · [Marconi: Prefix Caching for the Era of Hybrid LLMs](2024-2411.19379-marconi-prefix-caching-for-the-era-of-hybrid-llms.md)**  
  実装：[✓](https://github.com/ruipeterpan/marconi) ・ リポジトリ内被引用：63  
  言語モデルの接頭辞キャッシュ（Prefix Caching）は、複数要求が共有するシステム指示や会話履歴の前半部分について、過去に計算した内部状態を再利用して初回トークン生成までの時間を短縮する。主要評価では、拡張vLLMに対するトークン命中率がLMSysで平均4.5倍、ShareGPTで7.3倍、SWEBenchで34.4倍となる。

- **2024-06 · [TurboSpec: Closed-loop Speculation Control System for Optimizing LLM Serving Goodput](2024-2406.14066-turbospec-closed-loop-speculation-control-system-for-optimizing-llm-serv.md)**  
  実装：✓ ・ リポジトリ内被引用：60  
  TurboSpecは、大規模言語モデル（LLM）の複数要求をまとめる連続バッチ処理と、単一要求内で複数候補を先読みする投機的復号（投機的復号）を、現在の負荷に応じて切り替える制御システムである。

- **2024-07 · [Queue Management for SLO-Oriented Large Language Model Serving](2024-2407.00047-qlm-queue-management-slo-oriented-llm-serving.md)**  
  実装：[✓](https://github.com/QLM-project/QLM) ・ リポジトリ内被引用：59  
  QLMは、対話型の低遅延要求と、数分から数時間待てる一括処理要求を、複数の言語モデルが稼働するGPU群で混在させるための待ち行列管理システムである。ShareGPTの入出力長分布を使った実験では、到着率や比較方式によって期限達成率が40～90%改善し、単一モデルでは要求処理能力が約20%、複数モデルでは最大数倍改善したと報告する。

- **2024-04 · [MuxServe: Flexible Spatial-Temporal Multiplexing for Multiple LLM Serving](2024-2404.02015-muxserve-flexible-spatial-temporal-multiplexing-for-multiple-llm-serving.md)**  
  実装：[✓](https://github.com/hao-ai-lab/MuxServe) ・ リポジトリ内被引用：57  
  LLM人気度を考慮した配置と事前充填・復号の動的共配置、共有KVキャッシュ管理を組み合わせ、複数LLM配信のGPU計算・メモリ利用率を同時に高める。

- **2024-04 · [Andes: Defining and Enhancing Quality-of-Experience in LLM-Based Text Streaming Services](2024-2404.16283-andes-qoe-text-streaming-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：49  
  提案は、理想的なトークン消費時系列と実際の消費時系列の差から体感品質（Quality of Experience、QoE）を定義し、各要求に今GPU時間を割り当てた場合のQoE改善量を予測してトークン単位で実行要求を入れ替えるもの。

- **2024-06 · [Helix: Distributed Serving of Large Language Models via Max-Flow on Heterogeneous GPUs](2024-2406.01566-helix-maxflow-heterogeneous-gpu-serving.md)**  
  実装：[✓](https://github.com/Thesys-lab/Helix-ASPLOS25) ・ リポジトリ内被引用：46  
  異種GPUとネットワークを容量付き有向グラフへ写像し、最大流を目的に層配置をMILPで決め、最大流比率に沿って要求ごとの経路を選ぶことで、固定パイプラインの遊休GPUと通信混雑を減らすLLMサービング方式。

- **2024-10 · [GraphRouter: A Graph-based Router for LLM Selections](2024-2410.03834-graphrouter-a-graph-based-router-for-llm-selections.md)**  
  実装：[✓](https://github.com/ulab-uiuc/GraphRouter) ・ リポジトリ内被引用：44  
  常に最大モデルを使うと費用が高く、常に最小モデルを使うと精度が不足する。従来の二択ルータやモデル名だけを埋め込む方式では、候補モデルが増えた場合や新しいモデルが登場した場合に適切な選択が難しい。原著の主表では、品質と費用を同等に重視した条件の報酬が0.209となり、比較対象の最高0.196を上回った。

- **2024-10 · [Don't Stop Me Now: Embedding Based Scheduling for LLMs](2024-2410.01035-embedding-based-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：42  
  TRAILはLLM内部層埋め込みで残り出力長を逐次予測し、KVキャッシュ増加前だけプリエンプトする制限付きSPRPTでvLLMの待ち時間を削減する。

- **2024-04 · [Mélange: Cost Efficient Large Language Model Serving by Exploiting GPU Heterogeneity](2024-2404.14527-m-lange-cost-efficient-large-language-model-serving-by-exploiting-gpu-he.md)**  
  実装：✓ ・ リポジトリ内被引用：41  
  本研究が最適化するのは、同じGPUでモデルを何倍速く動かせるかではなく、所定の要求量と遅延目標を満たすために、どのGPUを何台借りるかである。大規模言語モデル（LLM）のオンライン配信では、安価なGPUを多数用意する構成と高性能GPUを少数用意する構成のどちらが得かは一意に決まらない。さらに要求到着率が小さいと高性能GPUを借りても空き時間が多い。

- **2024-11 · [BatchLLM: Optimizing Large Batched LLM Inference with Global Prefix Sharing and Throughput-oriented Token Batching](2024-2412.03594-batchllm-optimizing-large-batched-llm-inference-with-global-prefix-shari.md)**  
  実装：[✓](https://github.com/microsoft/MixLLM/tree/batchllm_vllm_064) ・ リポジトリ内被引用：38  
  BatchLLMは、検索結果の説明文生成、広告文書の変換、推薦候補の採点など、数千件以上のプロンプトをまとめて処理する大規模言語モデル（LLM）の一括推論を対象とするシステムである。原著のMLSys 2026産業部門版は、NVIDIA A100とAMD MI200上で、vLLMやSGLangに対して1.3～10.8倍の端点処理率改善を報告する。

- **2024-08 · [P/D-Serve: Serving Disaggregated Large Language Model at Scale](2024-2408.08147-pd-serve-disaggregated-llm-at-scale.md)**  
  実装：✓ ・ リポジトリ内被引用：38  
  P/D-Serveは、事前充填と復号を別インスタンス群へ分け、シナリオごとにP/D比を調整し、混雑ノードを待たず要求を再送し、KV転送をまとめることで数万NPUクラスタの待ち行列と通信固定費を減らす商用基盤。

- **2024-12 · [BLITZSCALE: Fast and Live Large Model Autoscaling with O(1) Host Caching](2024-2412.17246-blitzscale-fast-and-live-large-model-autoscaling-with-o-1-host-caching.md)**  
  実装：[✓](https://github.com/blitz-serving/blitz-scale) ・ リポジトリ内被引用：31  
  一方、需要を観測してから新しい提供インスタンスを起動する従来方式では、数十GBから数百GBの重みをストレージやホストメモリからGPUへロードする時間が長く、急な要求増加に追いつけない。

- **2024-07 · [LLM Inference Serving: Survey of Recent Advances and Opportunities](2024-2407.12391-llm-inference-serving-survey-of-recent-advances-and-opportunities.md)**  
  実装：✓ ・ リポジトリ内被引用：31  
  本論文は、大規模言語モデル（Large Language モデル、LLM）の推論サービスを効率化するシステム研究を整理した総説である。

- **2024-09 · [No Request Left Behind: Tackling Heterogeneity in Long-Context LLM Inference with Medha](2024-2409.17264-no-request-left-behind-tackling-heterogeneity-in-long-context-llm-infere.md)**  
  実装：✓ ・ リポジトリ内被引用：30  
  これはオペレーティングシステムでいう隊列詰まり（convoy effect）に相当し、GPUが高い総計算量を処理していても利用者の初回応答待ち時間が極端に悪化する。非割込みの長文推論配信基盤と比べて、ある混合負荷ではスループット5.7倍、初回トークン遅延の中央値30分の1、上位側の遅延174分の1という大きな差を報告する。

- **2024-06 · [VideoLLM-online: Online Video Large Language Model for Streaming Video](2024-2406.11816-videollm-online-online-video-large-language-model-for-streaming-video.md)**  
  実装：[✓](https://github.com/showlab/videollm-online) ・ リポジトリ内被引用：29  
  VideoLLM-onlineは、動画が流れている最中に発話すべき瞬間だけ応答する仕組みを、動画ストリーム内学習（Learning-In-Video-strEam、LIVE）として設計した。

- **2024-12 · [Efficiently Scaling LLM Reasoning with Certaindex](2024-2412.20993-efficiently-scaling-llm-reasoning-with-certaindex.md)**  
  実装：[✓](https://github.com/hao-ai-lab/Dynasor) ・ リポジトリ内被引用：28  
  複雑な問題に対して大規模言語モデル（LLM）が長い思考過程を生成したり、複数経路を探索したりする場合、計算を増やすほど正答率が上がるとは限らない。本研究の焦点は、難度を入力問題の外見から事前に予測するのではなく、推論を実際に進めた結果、回答がどこまで安定したかを観測することである。

- **2024-10 · [ConServe: Fine-Grained GPU Harvesting for LLM Online and Offline Co-Serving](2024-2410.01228-conserve-fine-grained-gpu-harvesting-for-llm-online-and-offline-co-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：27  
  SLO予測付きトークン調整・層単位プリエンプション・増分KV退避で、オンライン遅延を守りながら遊休GPUをオフライン推論へ回す共同サービング方式。

- **2024-03 · [Towards Greener LLMs: Bringing Energy-Efficiency to the Forefront of LLM Inference](2024-2403.20306-towards-greener-llms-bringing-energy-efficiency-to-the-forefront-of-llm-.md)**  
  実装：✓ ・ リポジトリ内被引用：27  
  最も速い設定を常用すると、利用者の遅延制約に余裕がある時間帯でも電力を浪費する可能性がある。新しいGPUカーネルや省電力推論アルゴリズムを提案する論文ではなく、既存基盤の運用設定が作る性能・エネルギーの交換条件を定量化する研究である。

- **2024-03 · [DéjàVu：KVキャッシュ・ストリーミングによる高速・耐障害LLM配信](2024-2403.01876-dejavu-kv-cache-streaming-for-fast-fault-tolerant-generative-llm-serving.md)**  
  実装：[✓](https://github.com/msr-fiddle/dejavu) ・ リポジトリ内被引用：27  
  また各マイクロバッチのKVキャッシュをGPUに保持し続けるとメモリを過剰確保し、障害時には失われたKV状態を再計算するため復旧が遅い。DéjàVuはこれらをKVキャッシュの高速な非同期転送という一つの機構で扱う。

- **2024-11 · [Context Parallelism for Scalable Million-Token Inference](2024-2411.01783-context-parallelism-for-scalable-million-token-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：24  
  本研究は、巨大な言語モデルの推論において、長い入力を処理する最初の一回の待ち時間を短縮する文脈並列（context parallelism）の実装を扱う。提案の中心は、リング状の通信で鍵・値を巡回させるpass-KVと、逆に問い合わせを巡回させるpass-Qを、推論段階と既存キャッシュの割合に応じて切り替えることである。

- **2024-12 · [KVDirect: Distributed Disaggregated LLM Inference](2024-2501.14743-kvdirect-distributed-disaggregated-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：20  
  分離型推論（disaggregated inference）は、長い入力列を処理する入力処理（プリフィル）と、一トークンずつ出力する復号（デコード）を別のGPUワーカーに担当させる。最大4台のH100サーバを使った実験では、vLLMの一体型推論に対してarXiv論文要約負荷で要求遅延55%減、ShareGPT対話負荷で24%減を報告した。

- **2024-11 · [BlendServe: Optimizing Offline Inference for Auto-regressive Large Models with Resource-aware Batching](2024-2411.16102-blendserve-optimizing-offline-inference-for-auto-regressive-large-models.md)**  
  実装：✓ ・ リポジトリ内被引用：20  
  本論文は、応答を即時返す必要のないオフライン大規模言語モデル推論で、要求の並べ替えによってGPUの計算器とメモリ帯域を同時に使う方式を提案する。一次論文v1のA100・Llama 3.1 8B実機評価では、最良の比較対象NanoFlow-DFSに対して19.34〜22.65%の処理量改善、vLLMに対して最大1.44倍の改善を報告する。

- **2024-02 · [FlexLLM: Token-Level Co-Serving of LLM Inference and Finetuning with SLO Guarantees](2024-2402.18789-flexllm-token-level-co-serving-of-llm-inference-and-finetuning.md)**  
  実装：[✓](https://github.com/FlexLLM/artifact) ・ リポジトリ内被引用：17  
  推論要求を優先しながら、パラメータ効率微調整（PEFT）の順伝播と逆伝播をトークン窓へ分解し、同じ基盤モデルを使うGPU反復へ混載する。推論の遅延制約を満たす範囲で学習トークン数を動的に選び、分離クラスタ方式より学習処理量を増やすシステムである。

- **2024-01 · [CaraServe: CPU-Assisted and Rank-Aware LoRA Serving for Generative LLM Inference](2024-2401.11240-caraserve-cpu-assisted-lora-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：17  
  LoRA読込中にCPUでプリフィル計算を先行し、ランク依存のバッチ遅延を予測してSLO違反が少ないサーバへ配分することで、多数アダプタ提供のコールドスタートを隠す。

- **2024-03 · [LLM-PQ: Serving LLM on Heterogeneous Clusters with Phase-Aware Partition and Adaptive Quantization](2024-2403.01136-llm-pq-serving-llm-on-heterogeneous-clusters-with-phase-aware-partition-.md)**  
  実装：[✓](https://github.com/tonyzhao-jt/LLM-PQ) ・ リポジトリ内被引用：14  
  LLM-PQは、性能とメモリ容量が異なるGPUを組み合わせたクラスタで、大規模言語モデル（LLM）の一括推論を高速化するシステムである。異種構成でPipeEdgeを基準にした生成処理量の改善は平均2.26倍、最大2.88倍である。

- **2024-07 · [SLO-Aware GPU DVFS for Energy-Efficient LLM Inference Serving](2024-slo-aware-gpu-dvfs-for-energy-efficient-llm-inference-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  RPSとGPU周波数からp95/p99遅延を予測し、25生成反復ごとにSLOを満たす最低周波数へDVFSする方式。GPT-J-6B＋A100/A30の実機配信で、最大周波数運用比22.8〜45.5%のエネルギー削減を示す。

- **2024-06 · [Enabling Efficient Batch Serving for LMaaS via Generation Length Prediction](2024-2406.04785-enabling-efficient-batch-serving-for-lmaas-via-generation-length-prediction.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  入力長・アプリ・利用者特徴から生成長を予測し、近い長さを適応バッチ化してHRRNで順序付けするMagnusにより、スループット最大234%向上・応答時間最大89.7%削減を達成する。

- **2024-05 · [PerLLM: Personalized Inference Scheduling with Edge-Cloud Collaboration for Diverse LLM Services](2024-2405.14636-perllm-personalized-inference-scheduling-with-edge-cloud-collaboration-f.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  LLMの推論要求をすべてクラウドへ送ると、集中するネットワーク転送とGPU待ち行列が遅延・エネルギーを増やす。PerLLMは、要求をエッジとクラウドのどのサーバーへ割り当てるかを、処理期限・利用可能帯域・計算能力の制約の下で決める。

- **2024-03 · [Optimizing LLM Queries in Relational Data Analytics Workloads](2024-2403.05821-optimizing-llm-queries-in-relational-data-analytics-workloads.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  理論上の最適解を探す最適接頭辞ヒット再帰（Optimal Prefix Hit Recursion、OPHR）は組合せ爆発を起こすため、実用方式として貪欲群再帰（Greedy Group Recursion、GGR）を設計する。

- **2024-08 · [Intelligent Router for LLM Workloads: Improving Performance Through Workload-Aware Load Balancing](2024-2408.13510-intelligent-router-for-llm-workloads-improving-performance-through-workload-aware-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：12  
  要点: この研究は、vLLMのような各GPU内スケジューラを改良するのではなく、その一段手前の「どのLLMインスタンスへ要求を送るか」を最適化する。

- **2024-03 · [PipeRAG: Fast Retrieval-Augmented Generation via Algorithm-System Co-design](2024-2403.05676-piperag-fast-retrieval-augmented-generation-via-algorithm-system-co-desi.md)**  
  実装：[✓](https://github.com/amazon-science/piperag) ・ リポジトリ内被引用：12  
  検索拡張生成（Retrieval-Augmented Generation、RAG）では、生成開始前に一度だけ外部情報を検索する方式に加え、生成文が伸びる途中でも検索を繰り返す方式がある。1024トークン生成の端から端の遅延では、同等以上の困惑度を維持しながらRETRO比最大2.6倍の短縮を示す。

- **2024-10 · [Fast Inference for Augmented Large Language Models](2024-2410.18248-lamps.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  API待機時のKV処理方式を予測してメモリ時間積で要求を順位付けし、拡張LLM推論の遅延をINFERCEPT比27〜85%削減する。

- **2024-06 · [Slice-Level Scheduling for High-Throughput and Load-Balanced LLM Serving](2024-2406.13511-slice-level-scheduling-for-high-throughput-and-load-balanced-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  SCLS（スライス単位スケジューリング）は、LLMの応答長が要求到着時に分からないことから生じる二つの資源浪費を解消するサービング手法である。著者らはAnt GroupのCodeFuse実運用要求記録を用い、8台のNVIDIA A100 80GBでLLaMA2-13Bを動かした。

- **2024-05 · [Aladdin: Joint Placement and Scaling for SLO-Aware LLM Serving](2024-2405.06856-aladdin-joint-placement-and-scaling-for-slo-aware-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  Aladdinは、複数GPUで大規模言語モデルの推論要求を処理するとき、各要求をどのワーカーへ配置するかと、ワーカーを何台・何GPU構成で用意するかを共同で決めるクラスタスケジューラである。

- **2024-11 · [FastSwitch: Optimizing Context Switching Efficiency in Fairness-aware Large Language Model Serving](2024-2411.18424-fastswitch-optimizing-context-switching-efficiency-in-fairness-aware-lar.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  初回トークンまでの時間（time to first トークン; TTFT）や連続するトークン間隔（time between トークン; TBT）について利用者ごとのサービス水準目標（service-level objective; SLO）を満たすには、実行中の要求の優先度を調整し、低優先度の要求を一時停止して高優先度の要求へGPUメモリを譲る必要がある。

- **2024-12 · [METIS: Fast Quality-Aware RAG Systems with Configuration Adaptation](2024-2412.10543-metis-fast-quality-aware-rag-systems-with-configuration-adaptation.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  検索数を増やすと根拠が集まりやすい反面、入力長が増え、最初のトークン生成までの処理やGPUメモリ占有が大きくなる。METISは、質問ごとに必要な検索件数、文章片の統合方法、中間要約長を変えることと、同時にGPUで処理する要求を選ぶことを、一つの制御器で行う。

- **2024-08 · [SLO-aware GPU Frequency Scaling for Energy Efficient LLM Inference Serving](2024-2408.05235-slo-aware-gpu-frequency-scaling-for-energy-efficient-llm-inference-serving.md)**  
  実装：[✓](https://github.com/WilliamBlaskowicz/throttLL-eM) ・ リポジトリ内被引用：8  
  推論中に変動するバッチサイズとKVキャッシュ量から次の必要性能を予測し、サービス品質目標（service-level objective, SLO）を破らない範囲までGPU周波数を下げる。さらに負荷に合わせてテンソル並列度の異なるエンジンを切り替え、LLM配信の「使っていない性能余裕」をエネルギー削減へ変える。

- **2024-04 · [ALTO: An Efficient Network Orchestrator for Compound AI Systems](2024-01aa9dc12834-alto-an-efficient-network-orchestrator-for-compound-ai-systems.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  ALTO（Automatic Language Token Orchestrator）は、言語モデルの生成結果を複数の検索・再順位付け・追加生成段へ渡す複合AIシステムの実行基盤である。論文の実機評価では、応答遅延4秒を目標とする条件で、非逐次転送の比較方式より最大3倍の要求到着負荷を処理し、低負荷での99パーセンタイル遅延を1.8分の1にした。

- **2024-11 · [SkyServe: Serving AI Models across Regions and Clouds with Spot Instances](2024-2411.01438-skyserve-serving-ai-models-across-regions-and-clouds-with-spot-instances.md)**  
  実装：[✓](https://github.com/skypilot-org/skypilot) ・ リポジトリ内被引用：7  
  スポットインスタンスの強制終了に弱いという問題を、レプリカを複数リージョンと複数クラウドへ分散し、安いスポットを多めに確保し、不足時はオンデマンドへ切り替える方策で解くサービングシステム。コストは平均43%減り、遅延も他のシステムより大きく改善した。

- **2024-04 · [Deferred Continuous Batching in Resource-Efficient Large Language Model Serving](2024-cd0254f5f44d-deferred-continuous-batching-in-resource-efficient-large-language-model-.md)**  
  実装：[✓](https://github.com/llm-db/FineInfer) ・ リポジトリ内被引用：7  
  前者では微調整の処理率が低下し、後者では利用者の応答遅延が増える。FineInferは、凍結済みの基盤モデル重みを両仕事で共有し、微調整・推論の各反復を細粒度に切り替える。

- **2024-12 · [SYMPHONY: Improving Memory Management for LLM Inference Workloads](2024-2412.16434-symphony-improving-memory-management-for-llm-inference-workloads.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  次のリクエストの到来を予告する助言リクエストを使い、KVキャッシュを背景で先読みして配置を先に決めることで、無状態サービングの負荷分散と有状態サービングのキャッシュ再利用を両立させる。

- **2024-05 · [ENOVA: Autoscaling towards Cost-effective and Stable Serverless LLM Serving](2024-2407.09486-enova-autoscaling-towards-cost-effective-and-stable-serverless-llm-servi.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  ENOVAは、LLMを複数GPU・複数クラスタで提供する際、サービングの設定を観測データから選び、性能悪化を検出したら再設定するデプロイ・監視・オートスケーリングの統合システムである。

- **2024-04 · [Prepacking: A Simple Method for Fast Prefilling and Increased Throughput in Large Language Models](2024-2404.09529-prepacking-a-simple-method-for-fast-prefilling-and-increased-throughput-in-large-language-models.md)**  
  実装：[✓](https://github.com/siyan-zhao/prepacking) ・ リポジトリ内被引用：6  
  Prepackingは、長さの異なる複数の入力プロンプトを一括処理する際、短いプロンプトを最長プロンプトまでパディングすることで発生する無駄な計算とGPUメモリ消費を減らす方式である。論文は単一のNVIDIA A6000-48GBで、1.3Bから13Bまでのモデルを使って検証する。

- **2024-12 · [Multi-Bin Batching for Increasing LLM Inference Throughput](2024-2412.04504-multi-bin-batching-for-increasing-llm-inference-throughput.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  しかし固定バッチ方式では、バッチに含まれる要求のうち最も長い生成が終わるまで、そのバッチ全体が実行資源を占有する。2026年改訂版の実測では、単一A100 80GB上のllama.cppでDollyワークロードを処理し、推定長8ビンが固定バッチの273.53生成トークン/秒から684.02生成トークン/秒へ改善する。

- **2024-11 · [Saving GPU Hours in LLM Inference System Development and Online Workloads with Simulation and DBMS-Inspired Cache Replacement Policies](2024-2411.07447-dbms-inspired-cache-replacement-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  単純なコストモデルによる推論シミュレーションから、短い要求を先にプリエンプトするSRFを導出。vLLM/SGLang/Dynamoへ数行で実装し、オンライン負荷で遅延を最大15〜20%改善する。

- **2024-11 · [Ensuring Fair LLM Serving Amid Diverse Applications](2024-2411.15997-ensuring-fair-llm-serving-amid-diverse-applications.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  本論文はMicrosoft Copilotの34アプリ、数千利用者、数百万件のLLM要求から利用パターンを調べ、要求回数による制限と一律なトークン受益量に基づく配分が、アプリの負荷特性や多段対話を十分に反映できないことを示した。提案するFairServeは二つの機構を組み合わせる。

- **2024-10 · [SplitLLM: Collaborative Inference of LLMs for Model Placement and Throughput Optimization](2024-2410.10759-splitllm-collaborative-inference-of-llms-for-model-placement-and-through.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  提案方式は、層ごとの端末推論時間、端末からサーバーへの上り転送時間、サーバーから端末への下り転送時間、サーバー資源消費量を測定し、モデルの順方向の依存関係を守りながら配置する。

- **2024-02 · [RelayAttention for Efficient Large Language Model Serving with Long System Prompts](2024-2402.14808-relayattention-for-efficient-large-language-model-serving-with-long-syst.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  共有システムプロンプトのKVをバッチで一度だけ読むよう因果注意を厳密に再定式化し、vLLMでリクエスト率を最大約2.2倍へ上げるRelayAttentionを提案する。

- **2024-02 · [Efficient Prompt Caching via Embedding Similarity](2024-2402.01173-efficient-prompt-caching-via-embedding-similarity.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  本論文は、言語モデルの生成済み応答そのものを再利用するプロンプトキャッシュの判定精度を改善する研究である。以前の質問に対する回答がキャッシュにあれば、新しい質問を言語モデルへ送らず、その回答を返すことができる。ただし、質問文の意味が近いことと、同じ回答で両方の質問に正しく答えられることは一致しない。

- **2024-12 · [GreenLLM: Disaggregating Large Language Model Serving on Heterogeneous GPUs for Lower Carbon Emissions](2024-2412.20322-greenllm-disaggregating-large-language-model-serving-on-heterogeneous-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  GreenLLMは、新型A100と旧世代T4/V100を組み合わせ、要求の種類と負荷に応じて推論処理の一部を旧GPUへ割り当てる配信基盤である。

- **2024-09 · [GLITCHES: GPU-FPGA LLM Inference Through a Collaborative Heterogeneous System](2024-f2a8773c290e-glitches-gpu-fpga-llm-inference-through-a-collaborative-heterogeneous-sy.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  プリフィルをGPU、デコードをFPGAへ分担させ、KVキャッシュをPCIeで受け渡す異種混在推論で、FPGA側のデータプリフェッチによる帯域改善と合わせて、同価格帯のGPUのみの構成よりスループットとコスト効率を上げる。

- **2024-01 · [Inferflow: an Efficient and Highly Configurable Inference Engine for Large Language Models](2024-2401.08294-inferflow-an-efficient-and-highly-configurable-inference-engine-for-larg.md)**  
  実装：[✓](https://github.com/inferflow/inferflow) ・ リポジトリ内被引用：3  
  Inferflowは、言語モデルの構造が頻繁に変化する状況で、モデルごとに推論エンジンのソースコードを書き足す負担を減らすことを主目的とした推論基盤である。この拡張性に加え、低ビット量子化と複数GPU分割による実行効率を追求する。

- **2024-12 · [Centaur: Bridging the Impossible Trinity of Privacy, Efficiency, and Performance in Privacy-Preserving Transformer Inference](2024-2412.10652-centaur-bridging-the-impossible-trinity-of-privacy-efficiency-and-perfor.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  モデルパラメータはランダム置換、推論データは秘密分散で守る使い分けにより、精度を平文と同等に保ちながら既存の秘密保持Transformer推論を5.0倍から30.4倍高速化し、再構成攻撃への耐性も示すハイブリッド方式。

- **2024-06 · [ME-Switch: A Memory-Efficient Expert Switching Framework for Large Language Models](2024-2406.09041-me-switch-a-memory-efficient-expert-switching-framework-for-large-langua.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  基盤モデル1つと、顕著チャネルだけ全精度で残す混合精度圧縮した差分重みで多数の専門モデルを切り替え提供する枠組み。領域分類ルーターが質問に合う専門モデルを自動選択する。

- **2024-04 · [Performance Characterization of Expert Router for Scalable LLM Inference](2024-2404.15153-performance-characterization-of-expert-router-for-scalable-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  MoE層内部で複数のFFNエキスパートをtop-k選択する方式とは異なり、リクエスト全体を一つの独立したLLMへルーティングする。評価には8基のNVIDIA H100（各80GB）を搭載したDGX H100を用い、Llama 3 70Bと8Bの量子化・非量子化構成を比較する。

- **2024-02 · [LoraRetriever: Input-Aware LoRA Retrieval and Composition for Mixed Tasks in the Wild](2024-2402.09997-loraretriever-input-aware-lora-retrieval-and-composition-for-mixed-tasks.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  動的に増減するLoRAプールから入力プロンプトに応じて上位k個のLoRAを指示付き埋め込み検索器で動的に選択し、Mixture/融合統合とLoRAマッピング行列による異種バッチ一括推論で混在タスクの精度とスループットを両立するLoraRetriever。

- **2024-10 · [DARE the Extreme: Revisiting Delta-Parameter Pruning For Fine-Tuned Models](2024-2410.09344-dare-the-extreme-revisiting-delta-parameter-pruning-for-fine-tuned-model.md)**  
  実装：[✓](https://github.com/vengdeng/DAREx.git) ・ リポジトリ内被引用：1  
  差分パラメータ剪定DAREの極限崩壊原因を活性化変化の高確率上界から解明し、再スケーリング緩和(DAREx-q)と差分正則化最適化(AdamR/DAREx-L2)および重要度剪定併用で99%剪定下でも性能を維持した研究。

- **2024-07 · [ScaleLLM: A Resource-Frugal LLM Serving Framework by Optimizing End-to-End Efficiency](2024-2408.00008-scalellm-a-resource-frugal-llm-serving-framework-by-optimizing-end-to-en.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  推論エンジンだけでなくゲートウェイまで含めてエンドツーエンドで最適化するサービング基盤で、エンジン側の並列化と量子化と連続バッチング、ゲートウェイ側のRust化とgRPC化を組み合わせ、同時64リクエストでvLLM比4.3倍を出す方式。

- **2024-07 · [A Tale of Two Scales: Reconciling Horizontal and Vertical Scaling for Inference Serving Systems](2024-2407.14843-a-tale-of-two-scales-reconciling-horizontal-and-vertical-scaling-for-inf.md)**  
  実装：[✓](https://github.com/mehransi/Themis) ・ リポジトリ内被引用：1  
  推論パイプラインの負荷急増時は100ms未満で追従するインプレース垂直スケーリングで吸収し、LSTMが負荷安定を検知すると高効率な1コア多数の水平スケーリングへ移行する二段階オートスケーリング基盤Themis。

- **2024-06 · [VELO: A Vector Database-Assisted Cloud-Edge Collaborative LLM QoS Optimization Framework](2024-2406.13399-velo-a-vector-database-assisted-cloud-edge-collaborative-llm-qos-optimiz.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  エッジにベクトルデータベースを置いて過去の質問応答を再利用し、多エージェント強化学習がリクエスト特徴と検索結果を見て即答・増強・直接依頼を使い分けることで、モデルを改変せずに報酬を最大14.59パーセント上げたクラウドとエッジの協調枠組み。

- **2024-06 · [PrivacyRestore: Privacy-Preserving Inference in Large Language Models via Privacy Removal and Restoration](2024-2406.01394-privacyrestore-privacy-preserving-inference-in-large-language-models-via.md)**  
  実装：[✓](https://github.com/wjw136/PrivacyRestore) ・ リポジトリ内被引用：1  
  クライアントで機微スパンを削除し単一ノイズ付きメタベクトル経由でサーバの共通上位K注意ヘッドをステアリング復元することで定数プライバシー予算2εと元速度の64〜78%を両立するPrivacyRestore。

- **2024-11 · [Xinference: Making Large Model Serving Easy](2024-41bad074b1b0-xinference-making-large-model-serving-easy.md)**  
  実装：[✓](https://github.com/xorbitsai/inference) ・ リポジトリ内被引用：0  
  コード記述なしの起動と全ライフサイクル管理、複数推論エンジン統合、アクター方式の複製管理と自前の継続バッチングで、素のエンジン比3.64%以内の損失と16複製までのほぼ線形な拡張を両立する大規模モデルサービング基盤Xinference。

- **2024-11 · [Multilayer Dataflow: Orchestrate Butterfly Sparsity to Accelerate Attention Computation](2024-2411.00734-multilayer-dataflow-orchestrate-butterfly-sparsity-to-accelerate-attenti.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  バタフライ疎性の交換パターンを多層データフローグラフへ編成し直し、処理要素アレイ上をデータが流れる形で再利用を最大化することで、GPUではキャッシュ効率が崩れる注意の疎性計算を最大14.34倍高速化しエネルギー効率を11.14倍にした再構成可能データフロー方式。

- **2024-11 · [In Defense of Structural Sparse Adapters for Concurrent LLM Serving](2024-372ed2e92fcc-in-defense-of-structural-sparse-adapters-for-concurrent-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  構造的疎アダプタの形が揃う性質を使い、多数のアダプタを統合レイアウトで一括計算するSpartanServeにより、アダプタ96個の同時提供でS-LoRA比2.12倍の高速化を達成した研究。

- **2024-11 · [EconoServe: Maximizing Multi-Resource Utilization with SLO Guarantees in LLM Serving](2024-2411.06364-econoserve-maximizing-multi-resource-utilization-with-slo-guarantees-in-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  EconoServeはLLMサービングでGPUの演算能力とKVキャッシュ（KVC）容量を同時に活用するための、プリフィルとgenerationの責任分離・時間同期バッチ・KVCの時間的再利用を組み合わせたスケジューラである。

- **2024-10 · [MESS+: Energy-Optimal Inferencing in Language Model Zoos with Service Level Guarantees](2024-2411.00889-mess-energy-optimal-inferencing-in-language-model-zoos-with-service-leve.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  モデルズーからのリクエスト単位のモデル選択を、平均精度のSLAを制約とするオンライン制御問題として定式化し、仮想キューと精度予測器でエネルギー消費を最大モデル固定比で最大4.6倍分削減した研究。

- **2024-10 · [DLP-LoRA: Efficient Task-Specific LoRA Fusion with a Dynamic, Lightweight Plugin for Large Language Models](2024-2410.01497-dlp-lora-efficient-task-specific-lora-fusion-with-a-dynamic-lightweight-.md)**  
  実装：[✓](https://github.com/) ・ リポジトリ内被引用：0  
  文単位のタスク分類で複数LoRAを動的に選び融合する軽量プラグインDLP-LoRA。トークン単位ゲーティングをやめ、文頭でのみ働く500万パラメータのmini-MLPと、HBM上に連続配置したLoRA行列の並列計算で、推論時間を単一LoRAの平均1.20倍に抑えた。26タスクで単一LoRAに匹敵する品質を動的選択のまま維持する。

- **2024-07 · [Model Agnostic Hybrid Sharding For Heterogeneous Distributed Inference](2024-2407.19775-model-agnostic-hybrid-sharding-for-heterogeneous-distributed-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  モデルをブロック列へ分けて位相と能力を見て選んだ分散ノード列へ順に配置し、量子化で転送とメモリを減らす、モデル非依存の分散推論シャーディング方式。

- **2024-07 · [Loki: A System for Serving ML Inference Pipelines with Hardware and Accuracy Scaling](2024-2407.03583-loki-a-system-for-serving-ml-inference-pipelines-with-hardware-and-accur.md)**  
  実装：[✓](https://github.com/UMass-LIDS/Loki) ・ リポジトリ内被引用：0  
  ハードウェア増減とパイプライン全体の精度バリアント選択を統合MILPで最適化し、分岐負荷乗数と機会的リルーティングにより固定クラスタ容量を2.7倍・SLO違反を10分の1へ改善した推論パイプラインサービングシステム。

- **2024-06 · [Fast Graph Vector Search via Hardware Acceleration and Delayed-Synchronization Traversal](2024-2406.12385-fast-graph-vector-search-via-hardware-acceleration-and-delayed-synchroni.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  グラフ型ベクトル検索専用のFPGAアクセラレータFalconと、同期を遅らせて探索パイプラインを埋め続けるDSTにより、CPU比で最大4.3倍の低遅延と再現率の同時改善を示した共同設計。

- **2024-05 · [Turnip: A "Nondeterministic" GPU Runtime with CPU RAM Offload](2024-2405.16283-turnip-a-nondeterministic-gpu-runtime-with-cpu-ram-offload.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  計算グラフを依存関係だけのグラフへ変換し、CPUオフロードの転送完了順に実行順をその場で適応させるGPUランタイム。固定順序より速く、厳しいメモリ制約でも動作する。

- **2024-05 · [Enhancing QUIC: Quality-of-Service LLM Serving and MASQUE Proxy Scheduling](2024-3b2cb4b6d247-enhancing-quic-quality-of-service-llm-serving-and-masque-proxy-schedulin.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  QUICのストリームスケジューリングに期限・優先度・多段の意味を持たせ、強化学習ルータによるモデル選択と組み合わせてLLMサービングのサービス品質を制御し、同じ仕組みをMASQUEプロキシのトンネル多重化にも効かせる実装研究。

- **2024-05 · [Efficient Distributed LLM Inference with Dynamic Partitioning](2024-2326b3d5db35-efficient-distributed-llm-inference-with-dynamic-partitioning.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  テンソル並列の全分割戦略を記号探索してパレート最適な3方式を残し、入力長とGPU特性の閾値で実行時に切り替える動的分割で、L4上のLlama 2で初回トークンまでの時間を最大40パーセント、遅延を最大18パーセント削減する修士論文。

- **2024-05 · [Accelerating Transformers with Spectrum-Preserving Token Merging](2024-2405.16148-accelerating-transformers-with-spectrum-preserving-token-merging.md)**  
  実装：[✓](https://github.com/hchautran/PiToMe) ・ リポジトリ内被引用：0  
  エネルギースコアで冗長なトークンだけを統合対象に選び情報量の多いトークンを保護することで、スペクトル性質を保ちながら再学習なしに演算量を40〜60%削減し、精度低下を平均0.5%程度に抑えるトークン統合方式。

- **2024-04 · [Model Selection for Latency-Critical Inference Serving](2024-975923784296-model-selection-for-latency-critical-inference-serving.md)**  
  実装：[✓](https://github.com/dmmendo/RAMSIS) ・ リポジトリ内被引用：0  
  推論サービングシステム（ISS）は、有限のワーカー群に載せた学習済みモデルの集合の中から、各クエリに対してレイテンシSLO（サービスレベル目標）を満たしつつ最も精度の高いモデルを選び、割り当てる必要がある。

- **2024-03 · [SEVEN: Pruning Transformer Model by Reserving Sentinels](2024-2403.12688-seven-pruning-transformer-model-by-reserving-sentinels.md)**  
  実装：[✓](https://github.com/xiaojinying/SEVEN) ・ リポジトリ内被引用：0  
  勾配ノイズに惑わされず一貫して感度が高い重みを見張りとして残すTransformer向け非構造化枝刈りで、学習前と学習中の二形式を持ち、CLIPとBERTの多課題で疎さが高いほど先行手法との差が広がることを示した研究。

- **2024-02 · [Trillion Parameter AI Serving Infrastructure for Scientific Discovery: A Survey and Vision](2024-2402.03480-trillion-parameter-ai-serving-infrastructure-for-scientific-discovery-a-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  1兆パラメータ級モデルを科学研究へ提供する基盤について、答えだけではない埋め込みや中間表現へのアクセスを含む三つの推論形態と八つの課題群を整理し、柔軟さと効率を両立する基盤への投資を提言する調査と将来像。

- **2024-01 · [OTAS: An Elastic Transformer Serving System via Token Adaptation](2024-2401.05031-otas-an-elastic-transformer-serving-system-via-token-adaptation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  モデル版を増やさず、プロンプトトークンの追加と冗長トークンの統合で精度と速度を1モデルのまま調整するトークン適応と、SLOが似たクエリの選択的バッチング、効用最大化の動的計画法を組み合わせた弾力的トランスフォーマーサービング方式。

### 4年前（2023-01〜2023-12）

- **2023-09 · [Efficient Memory Management for Large Language Model Serving with PagedAttention](2023-2309.06180-vllm-pagedattention-efficient-memory-management.md)**  
  実装：[✓](https://github.com/vllm-project/vllm) ・ リポジトリ内被引用：2404  
  vLLMは、要求ごとに大きな連続領域を予約していたKVキャッシュを固定長ブロックへ分解し、論理的な並びとGPU上の物理配置を分離する。必要なブロックだけ動的に割り当て、同じ接頭辞のKVを共有することで、限られたGPUメモリへより多くの要求を同時に載せる。

- **2023-12 · [SGLang: Efficient Execution of Structured Language Model Programs](2023-2312.07104-sglang-efficient-execution-structured-language-model-programs.md)**  
  実装：[✓](https://github.com/sgl-project/sglang) ・ リポジトリ内被引用：1138  
  複数のLLM呼び出しや条件分岐をランタイムが1つのプログラムとして理解し、共有接頭辞のKV再利用・並列実行・構造化出力生成をまとめて効率化する推論システム。

- **2023-11 · [Splitwise: Efficient Generative LLM Inference Using Phase Splitting](2023-2311.18677-splitwise-efficient-generative-llm-inference-phase-splitting.md)**  
  実装：[✓](https://github.com/Mutinifni/splitwise-sim) ・ リポジトリ内被引用：727  
  プリフィルとデコードを別の計算機群へ分け、それぞれに向くGPU世代・電力設定・台数を使い分けて、クラスタ全体のスループット・コスト・消費電力を改善するサービング設計。

- **2023-08 · [SARATHI: Efficient LLM Inference by Piggybacking Decodes with Chunked Prefills](2023-2308.16369-sarathi.md)**  
  実装：✓ ・ リポジトリ内被引用：225  
  プリフィル分割とデコード最大化混合バッチでデコードを重み読込みへ相乗りさせ、単一GPUとパイプライン並列の双方で推論スループットを改善する。

- **2023-02 · [AlpaServe: Statistical Multiplexing with Model Parallelism for Deep Learning Serving](2023-2302.11665-alpaserve.md)**  
  実装：[✓](https://github.com/alpa-projects/mms) ・ リポジトリ内被引用：217  
  複数モデルへ届くリクエスト数が時間ごとに偏る環境で、モデルを複数GPUへ分割して置き、空いているGPUをモデル間で共有しやすくすることで、特定モデルだけ待ち行列が伸びるのを抑えるサービング配置手法。

- **2023-05 · [FastServe: Iteration-Level Preemptive Scheduling for Large Language Model Inference](2023-2305.05920-fastserve-iteration-level-preemptive-scheduling.md)**  
  実装：[✓](https://github.com/LLMServe/FastServe) ・ リポジトリ内被引用：183  
  出力トークンを1つ生成する区切りで要求（リクエスト）を一時停止・再開できるようにし、短い要求を優先しながらKVキャッシュ（KV キャッシュ）をCPUへ退避・先読みして待ち時間を減らすLLMサービングスケジューラ（serving スケジューラ）。

- **2023-12 · [Fairness in Serving Large Language Models](2024-2401.00588-fairness-in-serving-large-language-models-vtc.md)**  
  実装：[✓](https://github.com/Ying1123/VTC-artifact) ・ リポジトリ内被引用：110  
  仮想 トークン Counter（VTC）は、要求数ではなくクライアントごとに実際に処理した入力・出力トークンをサービス量として数え、累積サービス量が少ないクライアントから新しい要求を実行バッチへ入れる。空きGPUを意図的に遊ばせず、公平性と高い利用率を両立することを狙う。

- **2023-11 · [SpotServe: Serving Generative Large Language Models on Preemptible Instances](2023-2311.15566-spotserve-preemptible-instance-serving.md)**  
  実装：[✓](https://github.com/Hsword/SpotServe) ・ リポジトリ内被引用：102  
  一覧用要約：スポットGPUの回収・獲得に合わせて並列構成を再最適化し、既存の重みとKVキャッシュを最大限再利用する配置・移行と、トークン単位の状態付き途中再開によって分散LLMの長尾遅延と運用費を抑える。

- **2023-12 · [Stateful Large Language Model Serving with Pensieve](2023-2312.05516-pensieve-stateful-large-language-model-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：88  
  Pensieveは、会話型の大規模言語モデルを複数往復にわたって提供するとき、前回までの履歴を毎回最初から入力処理する重複計算を減らす状態保持型の推論提供システムである。

- **2023-10 · [Punica: Multi-Tenant LoRA Serving](2023-2310.18547-punica-multitenant-lora-serving.md)**  
  実装：[✓](https://github.com/punica-ai/punica) ・ リポジトリ内被引用：82  
  異なるLoRAアダプタの要求をSGMVカーネルで同一バッチ処理し、基盤LLMを共有したまま多テナント推論を集約するサービング基盤。固定GPU資源で最大12倍のスループットを報告。

- **2023-12 · [Towards Efficient Generative Large Language Model Serving: A Survey from Algorithms to Systems](2023-2312.15234-towards-efficient-generative-large-language-model-serving-a-survey-from-.md)**  
  実装：✓ ・ リポジトリ内被引用：62  
  本論文はこの問題を機械学習システム（MLSys）の観点から整理し、アルゴリズム側のモデル圧縮・効率的復号と、システム側のメモリ管理・バッチ化・並列化・スケジューリングを同じサービング設計空間に置く。

- **2023-05 · [Response Length Perception and Sequence Scheduling: An LLM-Empowered LLM Inference Pipeline](2023-2305.13144-response-length-perception-and-sequence-scheduling-an-llm-empowered-llm-inference-pipeline.md)**  
  実装：✓ ・ リポジトリ内被引用：61  
  Vicuna自身を軽量な応答長予測器として使い、生成前に要求を長さ別へ並べ替える。予測外れを失敗回収・再計算で隔離し、短い要求には大きなバッチを使うことで、可変長生成に特有のバッチ内遊休を減らす。

- **2023-11 · [HexGen: Generative Inference of Large Language Model over Heterogeneous Environment](2023-2311.11514-hexgen-generative-inference-of-large-language-model-over-heterogeneous-devices.md)**  
  実装：[✓](https://github.com/Relaxed-System-Lab/HexGen) ・ リポジトリ内被引用：32  
  HexGenは、性能もメモリ容量も異なるGPUが複数のデータセンターに分散し、拠点間ネットワークの帯域と遅延も不均一な環境で、大規模言語モデル（LLM）の生成推論を提供する分散実行システムである。

- **2023-09 · [LLMCarbon: Modeling the End-To-End Carbon Footprint of Large Language Models](2023-2309.14393-llmcarbon-modeling-the-end-to-end-carbon-footprint-of-large-language-mod.md)**  
  実装：[✓](https://github.com/SotaroKaneda/MLCarbon) ・ リポジトリ内被引用：24  
  LLMCarbonは、大規模言語モデル（LLM）を設計・運用する前に、モデル構造とハードウェア、データセンター条件から二酸化炭素換算排出量（CO2eq）を推定するシステムである。T5、GPT-3、GShard、Switch、XLMの5モデルで既報の学習運用排出量と比較すると、LLMCarbonの推定誤差は-3.54%～+8.2%の範囲だった。

- **2023-12 · [DeltaZip: Efficient Serving of Multiple Full-Model-Tuned LLMs](2023-2312.05215-deltazip-efficient-serving-of-multiple-full-model-tuned-llms.md)**  
  実装：[✓](https://github.com/eth-easl/deltazip) ・ リポジトリ内被引用：10  
  全パラメータ調整済みモデルの多数同時提供を可能にするため、ベースモデルからの差分だけを2ビット量子化と50%プルーニングで強く圧縮し、ベースと差分の計算を分離して共有ベースのリクエストをまとめるサービング方式。精度をFP16並みに保ったまま差分を最大約14倍に圧縮し、スループットは2〜12倍になった。

- **2023-12 · [Unicron: Economizing Self-Healing LLM Training at Scale](2023-2401.00134-unicron-economizing-self-healing-llm-training-at-scale.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  しかし、通常時の学習速度を犠牲にする方式や、障害を受けた一つのジョブだけを回復させる方式では、複数ジョブが共存するクラスタの長期的な総計算量が最適になるとは限らない。論文が示す最大1.9倍という値は、128枚のA800 GPUを用いた高頻度障害シナリオでの累積重み付き有効演算量のMegatron比である。

- **2023-05 · [Large Language Models as Tool Makers](2023-2305.17126-large-language-models-as-tool-makers.md)**  
  実装：[✓](https://github.com/ctlllll/LLM-ToolMaker) ・ リポジトリ内被引用：4  
  大規模言語モデルへ複雑な推論を毎回直接依頼すると、同じ種類の問題に対して高価な推論を繰り返すことになる。Large Language Models as Tool Makers（LATM）は、問題の解き方をPython関数として保存する機能キャッシュ（functional キャッシュ）を提案する。

- **2023-08 · [Symphony: Optimized DNN Model Serving using Deferred Batch Scheduling](2023-2308.07470-symphony-optimized-dnn-model-serving-using-deferred-batch-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  集中型スケジューラが期限内で発送を遅らせてバッチを太らせる非仕事保存型の調度と、エポック単位のモデル配置最適化で、混合モデル負荷の有効スループットを最大4.7倍にする推論サービング基盤。

- **2023-06 · [Computron: Serving Distributed Deep Learning Models with Model Parallel Swapping](2023-2306.13835-computron-serving-distributed-deep-learning-models-with-model-parallel-s.md)**  
  実装：[✓](https://github.com/dlzou/computron) ・ リポジトリ内被引用：1  
  モデル並列で分散した複数大規模モデルのパラメータシャードを、クラスタ全体のCPU-GPUリンク帯域を使ってCPUメモリとGPUメモリの間で並列スワップすることで、GPUメモリ容量を超えるモデル集合を共有クラスタでサービングし、入れ替え時間を並列度に応じて短縮するシステム。

- **2023-12 · [Linear Attention via Orthogonal Memory](2023-2312.11135-linear-attention-via-orthogonal-memory.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  線形注意はその費用を下げる有力な手段だが、双方向の文脈全体を一度に圧縮する設計を、そのまま因果的な次トークン予測へ移すと、問い合わせごとに圧縮を作り直すことになり得る。A100 80GBの測定では、16,384トークン時のLAVOメモリは9,337MB、相対速度は通常注意比22.0倍と記載されている。

- **2023-12 · [ASPEN: Breaking Operator Barriers for Efficient Parallelization of Deep Neural Networks](2023-4ae69342b457-aspen-breaking-operator-barriers-for-efficient-parallelization-of-deep-n.md)**  
  実装：[✓](https://github.com/cakeng/ASPEN/tree/ASPEN_NeurIPS/) ・ リポジトリ内被引用：0  
  DNNの演算子完了を待つ同期バリアをなくし、テンソルをタイルへ割った依存グラフを各コアが独立に辿って実行することで、演算子をまたいだ並列計算の機会を動的に拾い上げる実行方式ASPENを提案し、CPU推論で既存フレームワーク比で最大3.2〜6.2倍の高速化を示した研究。

- **2023-11 · [Keep Your Friends Close: Leveraging Affinity Groups to Accelerate AI Inference Workflows](2023-2312.11488-keep-your-friends-close-leveraging-affinity-groups-to-accelerate-ai-infe.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  各段は推論や分類を時間制約のもとで実行するが、どのモデルやデータベースへアクセスするかはトリガーイベントの内容で変わる。本論文のアフィニティグルーピングは、この相関を開発者が表明できるようにする機構である。

- **2023-10 · [WattWiser: Power & Resource-Efficient Scheduling for Multi-Model Multi-GPU Inference Servers](2023-c61edccd1967-wattwiser-power-resource-efficient-scheduling-for-multi-model-multi-gpu-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  クラウドの推論サーバは、複数のモデルを同時に載せ、各モデルへ専用のGPU集合を割り当てて運用されることが多い。第一に、各モデルの毎秒リクエスト数（リクエスト per second; RPS）を1秒間隔で監視し、その負荷を捌ける最小のGPU集合だけを稼働させ、余ったGPUを止める動的割当を行う。

- **2023-10 · [CoFRIS: Coordinated Frequency and Resource Scaling for GPU Inference Servers](2023-3a8afdfe7b84-cofris-coordinated-frequency-and-resource-scaling-for-gpu-inference-serv.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GPU推論サーバの遅延スラックを、周波数スケーリングとCU資源スケーリングの協調で電力削減へ変えるCoFRIS。RPSごとの最適構成表を実行時に参照し、MI50実機と電力モデルで平均電力28%削減（無対策比）を示した。

- **2023-05 · [PruMUX: Augmenting Data Multiplexing with Model Compression](2023-2305.14706-prumux-augmenting-data-multiplexing-with-model-compression.md)**  
  実装：[✓](https://github.com/yushansu/PruMUX) ・ リポジトリ内被引用：0  
  PruMUXは、Transformerを使う文章分類・照合の推論で、入力多重化（data multiplexing）と構造化枝刈り（structured 枝刈り）を組み合わせて処理量を高める研究である。MNLIの正解率下限を80%から74%の範囲で変えたとき、BERT-base比7.5～29.5倍の処理量を報告する。

- **2023-05 · [Flover: A Temporal Fusion Framework for Efficient Autoregressive Model Parallel Inference](2023-2305.13484-flover-a-temporal-fusion-framework-for-efficient-autoregressive-model-pa.md)**  
  実装：[✓](https://github.com/YJHMITWEB/Flover) ・ リポジトリ内被引用：0  
  到着したリクエストを単一推論ストリームのイテレーション境界で融合し、終了分の孤立メモリを移動量最小のシャッフルで詰めることで、ポアソン到着でFasterTransformer比最大11.2倍、出力長ばらつき条件で6.8倍を達成した自己回帰モデル向け推論枠組み。

### 5年前（2022-01〜2022-12）

- **2022-07 · [Orca: A Distributed Serving System for Transformer-Based Generative Models](2022-osdi22-orca-iteration-level-scheduling-selective-batching.md)**  
  実装：✓ ・ リポジトリ内被引用：868  
  出力トークンを1個生成するたびにスケジューラへ制御を戻し、終わった要求を外して新着要求を追加する。さらに、長さの違う要求を同じバッチで処理できるよう、注意機構だけを要求ごとに分け、それ以外の演算はトークン単位でまとめて実行する分散LLMサービングシステム。

- **2022-11 · [Efficiently Scaling Transformer Inference](2022-2211.05102-efficiently-scaling-transformer-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：388  
  TPU v4上の大規模Transformer推論を通信・メモリ・計算モデルから設計し、2D重み固定/重み収集の切替とバッチ分割MQAで540B級の低遅延・高MFU・長文脈を両立する。

- **2022-04 · [Accelerating Attention through Gradient-Based Learned Runtime Pruning](2022-2204.03227-accelerating-attention-through-gradient-based-learned-runtime-pruning.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  本論文は、Transformerの自己注意における「どの単語対の関連度が小さいかは入力が来るまで分からない」という制約を、学習可能な層別閾値と専用演算器の共同設計で解く。

- **2022-07 · [Serving Heterogeneous Machine Learning Models on Multi-GPU Servers with Spatio-Temporal Sharing](2022-86ae29947ea5-serving-heterogeneous-machine-learning-models-on-multi-gpu-servers-with-.md)**  
  実装：[✓](https://github.com/casys-kaist/glet) ・ リポジトリ内被引用：3  
  GPUの空間分割（MPS）で仮想GPU「gpulet」を作り、バッチサイズ・時間共有・空間共有の3次元を、L2とDRAM帯域から予測する干渉モデル付きで探索するマルチモデル推論スケジューラ。SLOを守りながら従来の時間共有方式より平均61.7%高いスループットを実機で達成した。

- **2022-02 · [PARIS and ELSA: An Elastic Scheduling Algorithm for Reconfigurable Multi-GPU Inference Servers](2022-2202.13481-paris-and-elsa-an-elastic-scheduling-algorithm-for-reconfigurable-multi-.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  A100を大きさの異なる区画の混成へ自動で切り分けるPARISと、品質目標までの余裕を予測して一番小さい間に合う区画へ割り当てるELSAで、一律構成では両立しない低遅延と高いGPU利用率を実機で両立させた研究。

- **2022-10 · [EFA-Trans: An Efficient and Flexible Acceleration Architecture for Transformers](2022-37529f12d426-efa-trans-an-efficient-and-flexible-acceleration-architecture-for-transf.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  設定可能な行列計算アレイ、ソフトマックス／層正規化の専用コア、転置を済ませるメモリ設計とスパース前処理で、Transformer層全体の推論を密・スパース両対応で実行するFPGAアクセラレータ。ZCU102実装でCPU比23.74倍・GPU比7.58倍のエネルギー効率を報告する。

- **2022-07 · [DVABatch: Diversity-aware Multi-Entry Multi-Exit Batching for Efficient Processing of DNN Services on GPUs](2022-16865377ba08-dvabatch-diversity-aware-multi-entry-multi-exit-batching-for-efficient-p.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  実行中のバッチへクエリが途中から参加し、終わったクエリから抜け、演算子ごとにバッチを割り直せる「多入口多出口」のバッチ処理を、new・stretch・splitの3つのメタ操作で実現し、DNNサービングの平均遅延46.4%削減と最大2.12倍のスループット改善を示した研究。

- **2022-06 · [PAME: precision-aware multi-exit DNN serving for reducing latencies of batched inferences](2022-04cb6c841249-pame-precision-aware-multi-exit-dnn-serving-for-reducing-latencies-of-ba.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  バッチ推論で簡単なクエリだけを途中の出口から先に返す複数出口提供系で、ブリッジと規則ベースの出口判定、実負荷に基づく出口選択を組み合わせ、テイル遅延を増やさず平均遅延を約4割削減する。

### 6年前（2021-01〜2021-12）

- **2021-07 · [Long-Short Transformer: Efficient Transformers for Language and Vision](2021-2107.02192-long-short-transformer-efficient-transformers-for-language-and-vision.md)**  
  実装：[✓](https://github.com/NVIDIA/transformer-ls) ・ リポジトリ内被引用：18  
  Transformer-LSは、系列長を長くしたときの自己注意の二乗計算量を減らしながら、近傍の細部と遠方の関係を同じ層で扱うための注意機構である。ただし実験の中心は2021年当時の文字単位言語モデルと画像分類モデルであり、現代の数十億パラメータ級LLMサービングにおける鍵・値キャッシュ削減や連続バッチ処理を直接評価したものではない。

- **2021-10 · [OneFlow: Redesign the Distributed Deep Learning Framework from Scratch](2021-2110.15032-oneflow-redesign-the-distributed-deep-learning-framework-from-scratch.md)**  
  実装：[✓](https://github.com/Oneflow-Inc/oneflow) ・ リポジトリ内被引用：3  
  論文は分散学習を二つの問題に分解する。OneFlowはコンパイラと実行系を一体で設計し、これらを明示的に扱う。

- **2021-09 · [Multi-model Machine Learning Inference Serving with GPU Spatial Partitioning](2021-2109.01611-multi-model-machine-learning-inference-serving-with-gpu-spatial-partitio.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  複数モデルを時間順に切り替えるだけでは、この遊休部分を他モデルへ同時に渡せない。提案の干渉考慮版「gpulet+int」は、同一4 GPU実機で既存の時間共有方式SBPに対し、5種類の複数モデル推論シナリオにおける最大処理量を平均102.6%改善した。

- **2021-10 · [DCT: Dynamic Compressive Transformer for Modeling Unbounded Sequence](2021-2110.04821-dct-dynamic-compressive-transformer-for-modeling-unbounded-sequence.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  DCTは、系列が長くなっても古い情報を保持したい言語モデルに対し、記憶から押し出される過去の隠れ状態を必ず保存するのではなく、必要性を判定してから圧縮記憶へ追加する仕組みを提案した研究である。この改善は予測品質の比較であり、GPU推論スループット、TTFT、TPOT、メモリ消費量が実測で何倍改善したという結果ではない。

### 7年前（2020-01〜2020-12）

- **2020-11 · [Serving DNNs like Clockwork: Performance Predictability from the Bottom Up](2020-2006.02464-serving-dnns-like-clockwork-performance-predictability-from-the-bottom-u.md)**  
  実装：✓ ・ リポジトリ内被引用：59  
  Clockworkは、深層ニューラルネットワーク（DNN）のオンライン推論で、平均速度ではなく要求ごとの締切と尾部遅延を中心に設計した分散モデル提供システムである。

- **2020-08 · [Pollux: Co-adaptive Cluster Scheduling for Goodput-Optimized Deep Learning](2020-2008.12260-pollux-co-adaptive-cluster-scheduling-for-goodput-optimized-deep-learnin.md)**  
  実装：[✓](https://github.com/petuum/adaptdl) ・ リポジトリ内被引用：13  
  共有GPUクラスタで深層学習ジョブを実行するとき、割り当てたGPUを多く使うことと、目標精度へ早く到達することは同じではない。OSDI 2021の実験では、16ノード64基のNVIDIA T4 GPUを用い、十分に手作業調整されたOptimus+OracleとTiresiasに対して平均ジョブ完了時間をそれぞれ50%と37%短縮した。

### 8年前（2019-01〜2019-12）

- **2019-01 · [Pay Less Attention with Lightweight and Dynamic Convolutions](2019-1901.10430-pay-less-attention-with-lightweight-and-dynamic-convolutions.md)**  
  実装：[✓](https://github.com/pytorch/fairseq) ・ リポジトリ内被引用：16  
  自己注意（self-注意機構）は各時刻の問い合わせと文脈中の鍵を比較して重みを求めるため、系列長に対して二次の計算費用が生じる。速度面でも高度に最適化された自己注意方式より約20%速い実行を報告するが、この倍率は特定の実験設定の結果であり、全ての系列長やGPUで保証されない。
<!-- survey:auto:end -->
