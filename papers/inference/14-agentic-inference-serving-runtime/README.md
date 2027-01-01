# Agentic Inference / Serving Runtime

ツール呼出し、長寿命セッション、複数LLM・複数エージェントのワークフロー、長い待機時間と再入場を前提に、エージェント推論の資源・状態・GPU配置・KV再利用を最適化するシステム研究をまとめる。

## 分類境界

主要貢献がtool-usingまたはmulti-agent workflowの実行特性を利用した資源管理、状態管理、スケジューリング、配置、KV再利用、OS/runtime制御である研究を含め、単にagentを評価対象に使うだけの一般serving・一般KV手法は含めない。

### 含める研究

- ツール待機・再入場を含む長寿命agent session管理
- multi-agent／multi-LLM workflowのGPU配置・スケジューリング
- agent workflow固有のKV・OS・sandbox資源管理

### 含めない研究

- 独立requestだけを扱う一般LLM serving
- agentを単なるワークロードとして使うだけでagent固有機構を持たない研究

## 近傍系統

- [11-llm-serving-scheduling-disaggregation](../11-llm-serving-scheduling-disaggregation/)
- [07-kv-cache-optimization-compression](../07-kv-cache-optimization-compression/)
- [10-kv-cache-offload-recomputation](../10-kv-cache-offload-recomputation/)

<!-- survey:auto:start -->
## 自動生成の論文一覧（172本）

[この系統だけ検索](https://uni042.github.io/llm-paper-summary/inference/14-agentic-inference-serving-runtime/)

分類は相互排他的。直近12か月は公開年月ベース（現在は **2026-02〜2027-01**）。直近12か月でリポジトリ内被引用が1件以上ある論文は注目枠へ分離し、それ以前は現在月から12か月単位の「2年前」「3年前」…に分け、各区分内を引用数順に並べる。「リポジトリ内被引用」は収録済み別論文の一次資料の参考文献欄を構造化した `references` から、同一リポジトリ内論文への参照を数える。
「実装」は論文メタデータで明示されたコード／実装情報のみを表示し、未確認は `—` とする。

### 注目：直近12か月・リポジトリ内で被引用（2026-02〜2027-01）

- **2026-02 · [ThunderAgent: A Simple, Fast and Program-Aware Agentic Inference System](2026-2602.13692-thunderagent-a-simple-fast-and-program-aware-agentic-inference-system.md)**  
  実装：[✓](https://github.com/ThunderAgent-org/ThunderAgent) ・ リポジトリ内被引用：32  
  エージェントの推論・ツール実行を独立要求ではなく永続プログラムとして追跡し、KVキャッシュの一時停止・復帰、GPU間移動、ツール環境の先行準備と回収を協調させ、配信スループットを最大3.58倍改善する。

- **2026-07 · [Agentic Coding in the Wild: Characterizing GitHub Copilot Traces at Production Scale](2026-2608.00101-agentic-coding-production-scale-characterization.md)**  
  実装：✓ ・ リポジトリ内被引用：27  
  1350万GitHub Copilotセッションを解析し、直列的なLLM↔ツール連鎖、入力偏重、KVキャッシュの境界崩壊、長いターン間遊休を定量化してエージェント向け資源管理の設計根拠を示す。

- **2026-05 · [Idleness is Relative: Exploiting Tool-Call Idle Windows for Offloading in Agentic Systems with MORI](2026-2606.00866-mori.md)**  
  実装：✓ ・ リポジトリ内被引用：24  
  MORIはエージェントの直近の推論・ツール待機時間から相対アイドル度を求め、KVキャッシュをGPUとCPU DRAMへ容量適応的に配置して、高負荷時のスループットと応答性を改善する。

- **2026-06 · [CacheWise: Understanding Workloads and Optimizing KVCache Management for Efficiently Serving LLM Coding Agents](2026-2606.16824-cachewise-understanding-workloads-and-optimizing-kvcache-management-for-efficiently-serving-llm-coding-agents.md)**  
  実装：[✓](https://github.com/cachewise-project/cachewise-coding-traces) ・ リポジトリ内被引用：22  
  実コーディングエージェントの接頭辞局所性とツール待ち時間を利用し、接頭辞優先スケジューリングと予測型KV追い出しでセッション完了を最大3.5倍改善。

- **2026-03 · [Efficient LLM Serving for Agentic Workflows: A Data Systems Perspective](2026-2603.16104-efficient-llm-serving-agentic-workflows-helium.md)**  
  実装：[✓](https://github.com/mlsys-io/helium_demo) ・ リポジトリ内被引用：21  
  エージェントワークフローを問い合わせ計画として解析し、共通部分削除、結果・KVの先行キャッシュ、接頭辞構造を見た費用認識スケジューリングを統合して、KVFlow比最大1.56倍、複合Tradingで最大1.34倍高速化する。

- **2026-05 · [Agentic AI Workload Characteristics](2026-2605.26297-agentic-ai-workload-characteristics.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  ReAct型エージェントを追跡し、高い文脈再利用により実行がデコード支配となる一方、長寿命KV状態・再入場・ツール失敗が主要なシステム負荷になることを実測した研究。

- **2026-02 · [RelayCaching：協調LLMの生成KVキャッシュ再利用](2026-2603.13289-relaycaching-accelerating-llm-collaboration-via-decoding-kv-cache-reuse.md)**  
  実装：✓ ・ リポジトリ内被引用：12  
  前段エージェントのデコードKVを後段プリフィルへ渡し、位置補正と中間層・重要トークンだけの疎な再計算で80%以上を再利用し、TTFTを最大4.7倍短縮する。

- **2026-05 · [Leyline: KV Cache Directives for Agentic Inference](2026-2606.01065-leyline-kv-cache-directives-for-agentic-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  従来のKVキャッシュ管理は、プロンプト到着後は末尾へトークンが追加され続けるチャット型負荷を暗黙に前提とする。そのため完全一致する接頭辞を再利用する接頭辞キャッシュや、古いKVを前から追い出す方式が成立する。

- **2026-03 · [AVO: Agentic Variation Operators for Autonomous Evolutionary Search](2026-2603.24517-avo-agentic-variation-operators-for-autonomous-evolutionary-search.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  AVOは進化的プログラム探索の変異演算子を固定的なLLM生成呼出しから、過去の実装、ハードウェア資料、実行・性能測定へ自律的にアクセスしてコードの修正・検証を反復するエージェントへ置き換える。NVIDIA B200上のBF16注意カーネルを7日間自律改善し、40の成功版を記録。

- **2026-11 · [When Cache Pressure Becomes a Trap: Metastability in Agent Serving](2026-2611.02543-when-cache-pressure-becomes-a-trap-metastability-in-agent-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  短い流入急増が接頭辞キャッシュの溢れとセッション滞留のフィードバックで持続障害になる準安定障害を実機で示し、流体モデルで脆弱条件を導いた上で、固定優先度・予測ピークによる受付制限・デコードメモリ貸し出しで防ぐ方式を提案した。

- **2026-04 · [MARS: Efficient, Adaptive Co-Scheduling for Heterogeneous Agentic Systems](2026-2604.26963-mars-efficient-adaptive-co-scheduling-for-heterogeneous-agentic-systems.md)**  
  実装：[✓](https://github.com/Afterglow231/MARS_preview) ・ リポジトリ内被引用：7  
  MARSは、複数の大規模言語モデル（LLM）エージェントが同じホストで稼働する際、モデル推論のGPU時間だけでなく、ツール呼び出しで消費されるCPU時間と鍵・値キャッシュ（KV キャッシュ）の保持費用まで同時に制御するサービング方式である。

- **2026-04 · [KAIROS: Stateful, Context-Aware Power-Efficient Agentic Inference Serving](2026-2604.16682-kairos-stateful-context-aware-power-efficient-agentic-inference-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  エージェントの文脈成長を見てGPU周波数・同時実行数・配置を共同制御し、スラッシングを避けながら単一インスタンス平均27%、複数インスタンス46.3%の電力を削減する。

- **2026-02 · [AgentCgroup: Understanding and Controlling OS Resources of AI Agents](2026-2602.09345-agentcgroup-understanding-and-controlling-os-resources-of-ai-agents.md)**  
  実装：[✓](https://github.com/eunomia-bpf/agentcgroup) ・ リポジトリ内被引用：6  
  AIエージェント144課題のOS資源変動を測定し、OS処理55〜60%、メモリピーク最大15.4倍を確認。ツール呼出し単位cgroupとeBPF制御で競合時の生存率100%と高優先度P95割当遅延29%削減を示す。

- **2026-09 · [RR-Evict: Fine-Grained Prefix Cache Eviction beyond LRU for Agentic LLM Serving](2026-2609.32278-rr-evict-fine-grained-prefix-cache-eviction-beyond-lru-for-agentic-llm-s.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  通常の最近最少使用方式（Least Recently Used、LRU）では、同じエージェントのキャッシュ木に属するノードの最近使用時刻がほぼ同時に更新され、削除対象が特定のエージェントに偏る。

- **2026-07 · [Rethinking AI Cloud Infrastructure for Agentic Serving Systems with the Aries Experimentation Framework](2026-2607.29069-rethinking-ai-cloud-infrastructure-for-agentic-serving-systems-with-the-aries-experimentation-framework.md)**  
  実装：[✓](https://github.com/hyscale-lab/aries) ・ リポジトリ内被引用：5  
  AriesはLLM推論、ハーネス、状態付きツールを一つのエージェント軌跡として計測し、ツール待ち、長期文脈、サンドボックスの瞬間的な資源需要を同じタスク進捗へ結び付ける実験基盤である。

- **2026-11 · [Contexture: Runtime Context Eviction for High-Throughput Agent Serving](2026-2611.26980-contexture-runtime-context-eviction-for-high-throughput-agent-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  エージェント履歴のトークンをツール操作の置き換え関係でたどって削除候補を特定し、共有KVキャッシュの圧力と残留を見て確定する実行時エビクションで、サービス品質目標下のスループットを最良比較対象比20から73パーセント高めるエージェント提供手法。

- **2026-11 · [Bursts That Outlast Themselves: Persistent Degradation in Prefix-Cached Agent Serving](2026-2611.13412-bursts-that-outlast-themselves-persistent-degradation-in-prefix-cached-a.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  数分のバーストがKVプールを溢れさせ、ヒット率約1割の劣化が負荷回復後も続く準安定故障を対照実験で示し、受付済みセッションの一時停止とKV需要の予算制御が回復と予防に効くことを示した研究。

- **2026-10 · [HiState: Hierarchical Prefix Cache Management for Hybrid LLM Serving in Agentic Workloads](2026-2610.41508-histate-hierarchical-prefix-cache-management-for-hybrid-llm-serving-in-a.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  混成模型の接頭辞再利用で、鍵と値は全て要るが再帰の保存点は一つで足りる非対称性を使い、保存点を SSD に置く階層化と間隔の適応と統一した追い出しで、実在の代理人軌跡の第九十九百分位の最初のトークンまでの時間を最大で五・七三倍速くしたと報告した。

- **2026-05 · [Irminsul: MLA-Native Position-Independent Caching for Agentic LLM Serving](2026-2605.05696-irminsul-mla-native-position-independent-caching-for-agentic-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  Irminsulは、複数ターンのエージェント型LLMサービングで、トークン内容は同じなのにプロンプト内の位置が変わるためKVキャッシュを再利用できない問題を扱う。システム変数、検索文書、ツール出力、会話の圧縮結果が途中に挿入されると、残りの大部分が以前と同じ内容でも、最初の不一致以降は再計算になる。

- **2026-03 · [SpecEyes: Accelerating Agentic Multimodal LLMs via Speculative Perception and Planning](2026-2603.23483-speceyes-accelerating-agentic-multimodal-llms-via-speculative-perception.md)**  
  実装：[✓](https://github.com/MAC-AutoML/SpecEyes) ・ リポジトリ内被引用：4  
  本研究は、画像を一度だけ入力して答える通常の視覚言語モデルではなく、画像の拡大、切り出し、追加観察などの視覚ツールを複数回呼び出すエージェント型マルチモーダル大規模言語モデルの応答遅延を対象とする。提案方式SpecEyesは、ツールを必要としない質問を早期に見つけ、軽量な視覚言語モデルの回答をそのまま返す。

- **2026-09 · [CliffCompaction: Cost-Efficient Compaction for Long-Horizon Coding Agents](2026-2609.26779-cliffcompaction-cost-efficient-compaction-for-long-horizon-coding-agents.md)**  
  実装：[✓](https://github.com/nguyenvuthientrang/cliffcompaction) ・ リポジトリ内被引用：3  
  上限予算まで履歴を自然成長させてKVキャッシュを再利用した上で、言い換えなしの切り詰めと前回圧縮結果の完全破棄により文脈ドリフトを防ぐエージェント向け文脈圧縮CliffCompactionを提案し、費用半減・自ホストvLLM最大2.62倍高速化・KernelBench 3.58倍を達成した。

- **2026-08 · [AOSpec: Action and Observation Co-Speculation for Low-Latency Agent Serving](2026-2608.00881-aospec-action-and-observation-co-speculation-for-low-latency-agent-servi.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  単純な投機的生成はモデル内部のトークン列を先読みするが、エージェント全体の遅延ではモデル外の実行時間が残る。同じ記録済み軌跡を再生する評価で、通常の逐次実行に比べた平均総遅延削減率は11.8〜32.5%、10ms/トークン条件のp99遅延削減率は42.8%である。

- **2026-03 · [The Missing Memory Hierarchy: Demand Paging for LLM Context Windows](2026-2603.09023-pichay-demand-paging-context-windows.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  エージェント文脈を仮想メモリとしてページングし、古いツール結果を追い出して再参照時に復元する透明プロキシ。139万追い出しで0.0254%フォルト率を報告。

- **2026-10 · [In-Model Context Compression with Agentic Soft Tokens for Long-Horizon LLM Agents](2026-2610.41291-in-model-context-compression-with-agentic-soft-tokens-for-long-horizon-l.md)**  
  実装：[✓](https://github.com/RISE-X-Lab/Agentic-Soft-Token) ・ リポジトリ内被引用：2  
  実行中モデルの再帰状態で吸収済みと判定した観測を連続値の柔らかいトークンへ畳み正確な値は通常トークンで保護する学習不要の圧縮で、長期課題の精度を未圧縮同等以上に保ち注意の組を最大で五十九点八四パーセント減らしたと報告した。

- **2026-08 · [OpRAG: A Resource-Deterministic Runtime for GPU-Backed Multi-Stage RAG Workflows](2026-2608.08340-oprag-resource-deterministic-rag-runtime.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  RAG各段階を資源・通信付き演算子へ変換し、ゼロコピー通信とCPU/GPU重畳で復号外のオーケストレーション律速を削減する。

- **2026-06 · [Libra: Efficient Resource Management for Agentic RL Post-Training](2026-2606.03077-libra-efficient-resource-management-for-agentic-rl-post-training.md)**  
  実装：[✓](https://github.com/NetX-lab/Libra) ・ リポジトリ内被引用：2  
  Libraは、ツール呼び出しを伴う大規模言語モデル（LLM）の強化学習後学習において、軌跡生成（Rollout）と勾配更新（学習）の双方を対象とする資源管理システムである。原著の最大改善はパイプライン処理能力4.2倍、報酬収束までの実時間2.7倍であり、初版の3.0倍・2.5倍と混同してはならない。

- **2026-05 · [Parallel Context Compaction for Long-Horizon LLM Agent Serving](2026-2605.23296-parallel-context-compaction-for-long-horizon-llm-agent-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  長期LLMエージェントの逐次コンテキスト要約が入力長・指示不感かつ高遅延・高ばらつきである問題を実測解明し、プレフィックスKV共有と対象末尾XML配置を用いた並列ブロック圧縮により要約量・精度の制御性と最大2.13倍の圧縮スループット向上を達成する研究。

- **2026-05 · [GraphFlow: A Graph-Based Workflow Management for Efficient LLM-Agent Serving](2026-2605.22566-graphflow-agent-workflow-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  共有操作グラフからエージェント手順を動的生成し、操作単位の差分KV状態で約4倍のメモリ削減を狙うエージェント・サービング基盤。

- **2026-04 · [Scepsy: Serving Agentic Workflows Using Aggregate LLM Pipelines](2026-2604.15186-scepsy-serving-agentic-workflows-using-aggregate-llm-pipelines.md)**  
  実装：[✓](https://github.com/anon/Scepsy) ・ リポジトリ内被引用：2  
  LLMごとの安定した相対負荷を集約パイプライン化し、GPU分数・テンソル並列・複製数・配置を共同探索して任意の複数LLMエージェント処理を効率化する。

- **2026-04 · [Recursive Multi-Agent Systems](2026-2604.25917-recursive-multi-agent-systems.md)**  
  実装：[✓](https://github.com/RecursiveMAS/RecursiveMAS) ・ リポジトリ内被引用：2  
  通常の複数エージェントシステムでは、計画役が文章を生成し、批評役がその文章を読み、解答役が批評を受け取る。文章媒介型の同じ再帰的協調構造（Recursive-TextMAS）に対し、再帰1、2、3ラウンドで平均推論実行時間の相対改善が1.2、1.9、2.4倍へ広がり、外部トークン使用量は34.6%、65.5%、75.6%少なくなると報告する。

- **2026-03 · [HeRo: Adaptive Orchestration of Agentic RAG on Heterogeneous Mobile SoC](2026-2603.01661-hero-adaptive-orchestration-of-agentic-rag-on-heterogeneous-mobile-soc.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  携帯SoC上のエージェント型検索拡張生成を、段階ごとの処理装置適性と共有帯域の混雑をモデル化して動的に割り振るHeRoで、市販端末のエンドツーエンド遅延を最大10.94倍削減するシステム。

- **2026-02 · [Learning Query-Aware Budget-Tier Routing for Runtime Agent Memory](2026-2602.06025-learning-query-aware-budget-tier-routing-for-runtime-agent-memory.md)**  
  実装：[✓](https://github.com/ViktorAxelsen/BudgetMem) ・ リポジトリ内被引用：2  
  従来の記憶方式は履歴全体を事前に要約・索引化することが多いが、将来どの質問が来るかを知らずに情報を圧縮するため、不要な部分へ計算を費やしたり、後で必要になる詳細を失ったりする。

- **2026-11 · [Octopus: One Brain, Many Branches for Latent-KV Multi-Agent Reinforcement Learning](2026-2611.06956-octopus-one-brain-many-branches-for-latent-kv-multi-agent-reinforcement-.md)**  
  実装：[✓](https://github.com/shatianming5/octopus) ・ リポジトリ内被引用：1  
  エピソードを不変カーソル上の分岐DAGとしてGPU上で実行し、枝ごとの文脈分離、全注意層だけへの兄弟KVマウント、接頭辞重複排除付きのDAG-GRPO学習を組み合わせて、4Bモデルで深い検索の正解率を26.0パーセントから49.6パーセントへ上げる統合基盤。

- **2026-10 · [vLLM-Omni Technical Report: A Unified Serving Runtime for Omni-Modality Generation](2026-2610.09307-vllm-omni-technical-report-a-unified-serving-runtime-for-omni-modality-g.md)**  
  実装：[✓](https://github.com/vllm-project/vllm-omni) ・ リポジトリ内被引用：1  
  自己回帰・拡散・全二重音声・ロボット行動等の異種マルチステージ生成を、中央オーケストレータ・StagePool レプリカ群・OmniConnector（共有メモリ／RDMA データプレーン）と asyncchunk・セッション制御で統合する vLLM-Omni のアーキテクチャおよび H100/H200 実機評価を体系報告した。

- **2026-10 · [Taking Tokenization off the Host for Agentic LLM Serving](2026-2610.13325-taking-tokenization-off-the-host-for-agentic-llm-serving.md)**  
  実装：[✓](https://github.com/Msiavashi/GraphTok) ・ リポジトリ内被引用：1  
  符号化の全工程を1つのCUDAグラフとしてGPUで実行するトークン化器で、参照と同一のトークン番号を保ったまま、接頭辞活用時の応答開始を2倍以上速くし、前面の供給能力を大きく広げた。

- **2026-09 · [Speculative Macro Commit for Faster Tool-Using Agents](2026-2609.03236-speculative-macro-commit-for-faster-tool-using-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  ドラフトモデルが隔離環境でツール操作列を先行実行し、権威モデルが先頭操作を確認したマクロだけ後続操作と観測をまとめて確定して、大型モデル呼出しとツール待ちを減らす。

- **2026-09 · [SARA: SLO-Aware Resource Allocation for Disaggregated Agentic LLM Services](2026-2609.26763-sara.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  大規模言語モデルの分離型推論では、入力をまとめて処理する事前充填（プリフィル）、生成された鍵・値キャッシュ（KV キャッシュ）の転送、出力を逐次生成する復号（デコード）を別々の装置群へ配置する。原著の要旨は段階別SLO予測の平均誤差5%未満、同じ配備費用で既存比較方式より平均26.6%高い有効処理率を報告する。

- **2026-09 · [PackServe: SLO-Aware Request Scheduling for Agentic LLM Serving at Scale](2026-2609.33224-packserve-slo-aware-request-scheduling-for-agentic-llm-serving-at-scale.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  PackServeは、エージェント型大規模言語モデル（LLM）の複数要求をGPU推論インスタンスへ振り分けるゲートウェイ型スケジューラである。64台のNVIDIA H20を使った再生実験では、比較方式より13.0～24.6%少ない稼働GPU時間で評価したTPOT目標を満たした。

- **2026-09 · [Attuner: Recomputation-Free Agentic Context KV Reuse](2026-2609.36722-attuner-recomputation-free-agentic-context-kv-reuse.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  エージェントがスキルの説明、検索した文書、過去の記憶をリクエストごとに組み立てると、同じ資料を何度もプリフィルすることになる。再計算を減らす代わりに、複数資料から正しい証拠を選ぶ能力が落ちる問題がある。学習済みQuery更新を投影重みに統合するため、推論時にFull teacherや保存済み資料KVの再計算は不要である。

- **2026-08 · [Read Less, Solve More: Token-Efficient Sparse Reading for AI Agents](2026-2608.22237-read-less-solve-more-token-efficient-sparse-reading-for-ai-agents.md)**  
  実装：[✓](https://github.com/Zedong-Liu/SparseReadingOfficial) ・ リポジトリ内被引用：1  
  これにより入力処理の計算費用と遅延が増えるだけでなく、重要な根拠が埋もれて道具選択や停止判断を誤る場合がある。全文を読むべき表計算や小さいファイルへ無理に適用すると、逆にトークン量が大きく増える例も確認しており、読解判定器はこの負の条件を避けるための主要機構である。

- **2026-08 · [AsymSpec: Context-Asymmetric Speculative Decoding for Agentic LLMs](2026-2608.26004-asymspec-context-asymmetric-speculative-decoding-for-agentic-llms.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  軽量ドラフターだけが完全文脈を読み、完全/圧縮文脈のロジット差δと文脈発散連動の受理ゲートで、圧縮文脈しか見ない大規模検証器の精度を回復する非対称推測復号。

- **2026-08 · [Adaptive KV Retention for LLM Agents at Human-Approval Timescales](2026-2608.30830-adaptive-kv-retention-for-llm-agents-at-human-approval-timescales.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  人間承認で長時間停止するエージェントのKVをHBM・CPU DRAM・破棄の三段階で管理し、各選択をGPU機会費用へ換算して負荷に応じた保持期限を決める。

- **2026-06 · [Towards Direct Latent-Space Synthesis for Parallel Branches in LLM-Agent Workflows](2026-2606.14672-towards-direct-latent-space-synthesis-for-parallel-branches-in-llm-agent-workflows.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  並列エージェントの生成済みKVを位置再符号化・キャッシュ写像・合成器LoRAで直接統合し、再プリフィルを省いて9課題中7課題で品質を維持・改善しつつ最初のトークンまでを2.5〜11倍高速化する。

- **2026-06 · [Ling and Ring 2.6 Technical Report: Efficient and Instant Agentic Intelligence at Trillion-Parameter Scale](2026-2606.15079-ling-and-ring-2-6-technical-report-efficient-and-instant-agentic-intelli.md)**  
  実装：[✓](https://github.com/inclusionAI/Ling-V2.5) ・ リポジトリ内被引用：1  
  学習済み1兆モデルを線形注意とMLAの7対1ハイブリッドへ移植し、トークン効率の事後学習とKPopによるエージェント強化学習で、長文脈の推論効率と実務エージェント能力を同時に高めた技術報告。

- **2026-05 · [Stateful Inference for Low-Latency Multi-Agent Tool Calling](2026-2605.26289-stateful-inference-for-low-latency-multi-agent-tool-calling.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  本論文は、複数のエージェントが道具呼出し（tool calling）を繰り返す大規模言語モデル（LLM）推論で、各ターンの会話履歴がほぼ前ターンの接頭辞になっている点を利用する推論サーバー設計を提案する。

- **2026-05 · [MVR-cache: Optimizing Semantic Caching via Multi-Vector Retrieval and Learned Prompt Segmentation](2026-2605.24914-mvr-cache-optimizing-semantic-caching-via-multi-vector-retrieval-and-lea.md)**  
  実装：[✓](https://github.com/PKU-SDS-lab/MVR-Cache) ・ リポジトリ内被引用：1  
  学習型ポインタネットワークでプロンプトを句読点境界から適応分割し対称正規化 MaxSim（SMaxSim）で多ベクトル照合する MVR-cache を提案し、vCache 誤り上界制約下の強化学習訓練と HNSW Top-20 再ランクにより、保証を守ったままキャッシュヒット率を最大 37% 向上（ICML 2026 採択）。

- **2026-05 · [Energy per Successful Goal: Goal-Level Energy Accounting for Agentic AI Systems](2026-2605.22883-energy-per-successful-goal-goal-level-energy-accounting-for-agentic-ai-s.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  しかしエージェント型のシステムでは、利用者の一つの目的を達成するまでに計画の生成、道具の呼び出し、途中結果の検査、失敗後の再試行、最終回答の生成など、複数回の推論が連鎖する。x86の対応した目標集合でOOIは4.34倍、GraceのCPUとGPUを含めたローカル測定では7.63倍となった。

- **2026-04 · [EvolveRouter: Co-Evolving Routing and Prompt for Multi-Agent Question Answering](2026-2604.05149-evolverouter-co-evolving-routing-and-prompt-for-multi-agent-question-ans.md)**  
  実装：[✓](https://github.com/J-Huang01/EvolveRouter) ・ リポジトリ内被引用：1  
  あるモデルが低い正答率を示す原因は、モデル本体の能力不足だけでなく、与えられた役割指示の不適合にもある。逆に、すべてのエージェントを毎回呼び出す方式は、回答の質が低い参加者まで計算し、応答の待ち時間と呼出費用を増やす。

- **2026-03 · [Orla: A Library for Serving LLM-Based Multi-Agent Systems](2026-2603.13605-orla-a-library-for-serving-llm-based-multi-agent-systems.md)**  
  実装：[✓](https://github.com/dorcha-inc/orla) ・ リポジトリ内被引用：1  
  分類段階をQwen3-4B、重い段階をQwen3-8Bへ割り当てた異種構成は、単一Qwen3-8Bの比較対象に対し壁時計時間38%、平均完了時間60%、推定推論費用35%を削減した。

- **2026-03 · [CUCo: An Agentic Framework for Compute and Communication Co-design](2026-2603.02376-cuco-an-agentic-framework-for-compute-and-communication-co-design.md)**  
  実装：[✓](https://anonymous.4open.science/r/CUCo-06EC/) ・ リポジトリ内被引用：1  
  既存の分散処理では、行列積や注意計算を高速化する担当と、NCCL通信を高速化する担当が分離されやすい。続いて性能探索の低速経路（slow-path）で、コンパイル・数値照合・実機ベンチマークを通した候補だけを残し、進化的な探索で転送と計算の重なり方を改善する。

- **2026-02 · [LongVideo-R1: Smart Navigation for Low-cost Long Video Understanding](2026-2602.20913-longvideo-r1-smart-navigation-for-low-cost-long-video-understanding.md)**  
  実装：[✓](https://github.com/qiujihao19/LongVideo-R1) ・ リポジトリ内被引用：1  
  長尺動画を階層木として粗い要約から掘り下げ、答えに足りると判断したら探索を止めるエージェントで、網羅処理より大幅に少ないモデル呼出しでLVBench最高水準の正解率を得た。

- **2026-02 · [HyFunc: Accelerating LLM-based Function Calls for Agentic AI through Hybrid-Model Cascade and Dynamic Templating](2026-2602.13665-hyfunc-accelerating-llm-based-function-calls-for-agentic-ai-through-hybr.md)**  
  実装：[✓](https://github.com/MrBlankness/HyFunc) ・ リポジトリ内被引用：1  
  大規模モデルの最初の1トークンの隠れ状態で関数検索と小規模モデルの生成を誘導し、固定構文はテンプレート注入で済ませる方式で、BFCL精度80.1パーセントと最速の0.828秒を両立した。

### 直近12か月・未被引用（2026-02〜2027-01）

- **2026-12 · [When to Remember: Working-Set Scheduling for Agentic RL Rollouts](2026-2612.22039-when-to-remember-working-set-scheduling-for-agentic-rl-rollouts.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文のQwenKeepは、この問題を2つの決定に分ける2フェーズのワーキングセットスケジューラである。

- **2026-12 · [TreeChunk: Memory-Efficient Prefix-Tree Training via Chunked Backpropagation](2026-2612.35191-treechunk-memory-efficient-prefix-tree-training-via-chunked-backpropagat.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分岐接頭辞木を動的計画法で可変長 DFS スパンへ分割し逆順チャンク逆伝播で共有祖先 KV を再利用・枝活性化を即解放する TreeChunk により、Qwen3（0.6B〜8B）エージェント強化学習で密配置比 7.76×〜9.19×・SplitTree 比最大 1.24× の学習高速化を達成した。

- **2026-12 · [ToolKV: Turning Tool Waits into Scheduling Opportunities for Programmatic Tool-Calling Agents](2026-2612.27994-toolkv-turning-tool-waits-into-scheduling-opportunities-for-programmatic.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  検索、コード実行、テスト、外部サービスの呼び出しが動いている間、直前のモデルリクエストが作ったKVキャッシュは次のリクエストで再利用できるにもかかわらず、GPUメモリに置かれたまま使われない。CPUメモリへ退避すればGPU側は空くが、戻りの際に転送や再計算が遅延として現れる。

- **2026-12 · [SymbioSys: Co-Adapting Agentic Workflows and LLM Serving Capacity](2026-2612.32668-symbiosys-co-adapting-agentic-workflows-and-llm-serving-capacity.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェントワークフロー構造・努力度・モデル割当とサービング計算容量・混雑状況を協調適応させる SymbioSys により、8×B200 環境で品質 66%・平均 JCT 34 秒（最速比 2.5× 高速）および商用 API コスト 2.1× 削減を達成した。

- **2026-12 · [SpecSched: A Coordinated Speculative Decoding Control Plane for Multi-Agent Workflows on Edge GPUs](2026-2612.19820-specsched-a-coordinated-speculative-decoding-control-plane-for-multi-age.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  投機的デコードの検証予算を、候補1件がワークフロー完了時間へ与える限界便益で配分し、クリティカルパス確率の推定と目的関数の重み付けにより完了時間・優先度・公平性を単一の貪欲配分器で扱う制御プレーンSpecSchedを提案した。

- **2026-12 · [Resource-Compatible Elision of Speculative Value Construction for Semantic JSON Decoding](2026-2612.26115-resource-compatible-elision-of-speculative-value-construction-for-semant.md)**  
  実装：[✓](https://github.com/research-repo-bai/semantic-json-elision) ・ リポジトリ内被引用：0  
  意味的JSON制約デコードの候補トークン検査で「値完了・イベント発火なし」を証明しつつメモリ制限挙動を保存して一時的な値構築とundo記録を省略し、再生2.34〜3.76倍・3Bモデル実生成1.16〜1.32倍高速化した。

- **2026-12 · [REINFORCE-K: Stable Asynchronous RL with KL-Regularized Importance Sampling](2026-2612.27713-reinforce-k-stable-asynchronous-rl-with-kl-regularized-importance-sampli.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  非同期LLM強化学習で、クリップなし重要度サンプリングにロールアウト方策との逆KL罰則項を1項加えるだけでカーネル移植なしに重み lagとカーネル mismatch双方の分散爆発を抑え、35B MoEエージェントで最良精度・推論課題でTII並みの安定学習を実現する。

- **2026-12 · [RedRSI-Serve: A Trustworthy, High-Efficiency, and Self-Evolving Multi-Agent RSI System for Production LLM Serving](2026-2612.18163-redrsi-serve-a-trustworthy-high-efficiency-and-self-evolving-multi-agent.md)**  
  実装：[✓](https://github.com/redai-studio/RedRSI-Serve) ・ リポジトリ内被引用：0  
  SGLang・vLLM・vLLM-Ascend上に3階層ホットスワップ（約1秒設定更新・約10秒カーネル／グラフ入替・約30秒ゼロディスク再起動）とゼロトラスト改変境界・二重進化マルチエージェント統合環境を構築し、GPU/Ascend NPUの6クラスタ・4モデル群で試行あたり検証遅延を最大90%削減…

- **2026-12 · [Recovering Tool Caches from Mutable Contexts via Projection Steering](2026-2612.25827-recovering-tool-caches-from-mutable-contexts-via-projection-steering.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長時間動くエージェントは、ツール呼び出しを何十回も繰り返して課題を解く。軌跡が長くなると文脈圧縮が入り、要約に置き換えられた履歴の後ろへ、以前と同じツール応答が別のプリフィックス・別の位置で再び現れる。

- **2026-12 · [Premix: Towards Optimal Caching for Hybrid LLM Serving](2026-2612.17776-premix-towards-optimal-caching-for-hybrid-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ハイブリッドLLMのKVキャッシュと線形回帰状態・窓キャッシュの間の再利用依存および価値依存を2種辺（requires／derives）のRadixGraphで統合表現し、階層メモリ追い出し・協調スケジューリング・データ並列ルート制御を統合することで再計算を最小化するPremixを提案。

- **2026-12 · [ORAS: Opportunistic Runahead for Memory-Constrained Agent Serving](2026-2612.31797-oras-opportunistic-runahead-for-memory-constrained-agent-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェント推論のFCFS待ち中に遊休するGPUメモリと残存プレフィックスを活用し、フルヒット迂回受付＋重要セグメント限定ピン留め＋層別CPU読出し検証による部分KV投機先読み実行（Runahead）を行うORASをvLLM+LMCacheへ実装し、平均タスク完了時間を最大2.73倍短縮した。

- **2026-12 · [Once Generated, Many Times Served: Characterizing and Exploiting Content Recycling in Deep Research Agent Inference](2026-2612.09298-once-generated-many-times-served-characterizing-and-exploiting-content-r.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ディープリサーチエージェントは、監督役が課題を分解して調査役へ割り当て、各調査役がWebを検索して要約を書き、監督役が要約を見て追加調査を判断し、最後に執筆役が全要約を読んで引用付きの長いレポートを書く多段システムである。

- **2026-12 · [Mark Now, Sweep Later: Scheduling Context Edits under Prefix Caching in LLM Agents](2026-2612.28038-mark-now-sweep-later-scheduling-context-edits-under-prefix-caching-in-ll.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェントは、課題とこれまでの経緯を読み、ツール呼び出しを出し、結果を文脈へ追加する循環で動く。本論文は、何が死んだかを決めるマーキングと、いつ取り除くかを決めるスイープを分離し、後者だけを最適化する。

- **2026-12 · [Lossless but Meaningless: A Diagnostic for Latent Communication in Multi-Agent LLMs](2026-2612.28783-lossless-but-meaningless-a-diagnostic-for-latent-communication-in-multi-.md)**  
  実装：[✓](https://github.com/zqinglin/latent-audit) ・ リポジトリ内被引用：0  
  KV キャッシュや隠れ状態を受け渡す潜在マルチエージェント通信を 3 プローブ監査指標 LCU で再検証し、学習不要チャネルが Δ≈0・アテンション 0.6〜0.8% で実質機能せず、学習済み C2C もタスク間不安定かつ CoT 付き単体モデルに劣ることを示した（AAAI 2027 採択）。

- **2026-12 · [LatentJoin: Subspace RoPE-Phase Repair and Spectral Anomaly Governance for Fork-Join KV Reuse in Autonomous Network Agent Systems](2026-2612.21308-latentjoin-subspace-rope-phase-repair-and-spectral-anomaly-governance-fo.md)**  
  実装：[✓](https://github.com/batistado/latentjoin) ・ リポジトリ内被引用：0  
  ところが近年のオープンウェイト推論モデルが採用するMulti-Head Latent 注意機構（MLA）では、KV再利用に3つの結びついた困難がある。

- **2026-12 · [iMS Priority: A Resilient Scheduler for Chains of Intelligent Microservices](2026-2612.29803-ims-priority-a-resilient-scheduler-for-chains-of-intelligent-microservic.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェント内の部分実行DAGとKV共有率からメタ訓練GCNが計算リズムを識別し、ハザードラダーMLFQと100 ms帯域外サイドカー上の有界TD3残差（±1段補正）でHoLブロッキングを防ぐiMSスケジューラを提案し、Qwen3-4B N-300負荷でAutellix比13.1%・vLLM比15.2%の平均遅延削減とラベルなし10.8%超改善を達成した。

- **2026-12 · [Eidolon: Accelerating OS Agent Serving with Speculative Action Execution](2026-2612.21689-eidolon-accelerating-os-agent-serving-with-speculative-action-execution.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  提案システムEidolonは、方策が思考している間にドラフタが候補操作を早期に作り、隔離されたデスクトップ分岐の上でその操作を実行しておく投機的アクション実行を行う。

- **2026-12 · [Copying Verbatim Is Not Trivial: Token Misalignment in Substring-Constrained Decoding](2026-2612.28536-copying-verbatim-is-not-trivial-token-misalignment-in-substring-constrai.md)**  
  実装：[✓](https://github.com/KNOT-FIT-BUT/extractively_guided_decoding) ・ リポジトリ内被引用：0  
  バイト列接尾辞オートマトンをO(n)でトークン遷移へ変換して部分文字列制約のトークン不一致を解消し、6モデル・6タスクでSQuAD暴落回避（15.2→48.6）と根拠付き生成におけるプロンプト効果との切り分けを実証。

- **2026-12 · [CoKV: Accelerating Multi-Agent Serving with KV Page Ownership](2026-2612.23532-cokv-accelerating-multi-agent-serving-with-kv-page-ownership.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  セッションを空いているランクへ移せば待ち行列は減るが、移行先にプリフィックスがないため、親和性を守るか負荷分散を取るかのトレードオフがスケジューラに残る。

- **2026-12 · [Co-Optimizing Compute and Network for Fast KV Cache Migration Across LLM Agents](2026-2612.34363-co-optimizing-compute-and-network-for-fast-kv-cache-migration-across-llm.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  マルチLLMエージェント間の異種モデルKVキャッシュ移行において、送信側KV射影（SP）を含む4経路と3資源DAG（送信GPU・ネットワーク・受信GPU）を品質ゲート付分枝限定（CROSS）で協調スケジューリングするHandoffにより…

- **2026-12 · [Build on Recall: Query-reusable Just-in-Time Construction for On-Device Agent Memory](2026-2612.21580-build-on-recall-query-reusable-just-in-time-construction-for-on-device-a.md)**  
  実装：[✓](https://github.com/N-E-E/Build-On-Recall) ・ リポジトリ内被引用：0  
  オンデバイスLLMエージェント記憶でクエリ初回検索時のみ記憶構築し再利用するJIT設計と、応答・構築のプロンプト先頭を揃えてKVキャッシュ再利用・非同期分離するBuild on Recallを提案し、6ベンチマークで最小構築コスト・サブ秒応答・Orin構築電力72.5%減を達成した。

- **2026-12 · [BRACE: Distortion-Budgeted KV-Cache Communication and Repair for Efficient Multi-Agent LLM Serving](2026-2612.17590-brace-distortion-budgeted-kv-cache-communication-and-repair-for-efficien.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  マルチエージェントLLMサービングにおいて、他エージェントが生成したメッセージを受信側が異なる文脈下で毎回テキストから再プリフィルする冗長計算に対し、読み出し単位の正規化注意重み付き値誤差を基準に、送信側トークン順位付けと受信文脈ごとの歪み予測・仮想キュー制御を用いて「テキスト転送」か「KV転送＋選択的トークン・層深さ修復」かを動的に選ぶBRACEを提案。

- **2026-12 · [AttuneKV: Receiver-Aware KV-Cache Handoff for Efficient Multi-Agent Inference](2026-2612.37607-attunekv-receiver-aware-kv-cache-handoff-for-efficient-multi-agent-infer.md)**  
  実装：[✓](https://github.com/hungchun0201/attunekv-release) ・ リポジトリ内被引用：0  
  マルチエージェントLLMのKVキャッシュ引き継ぎで、受信側プロンプト末尾の既存トークン1個だけを再計算前に順伝播し、その注意重みで再計算トークンを、除去時出力変化量で保持トークンを同時選別することで、TTFTと保持KVメモリの双方をDenseプリフィル未満へ削減する手法。

- **2026-11 · [Warpline: Binary-Level Tracing and Unified Evidence for Agentic GPU Kernel Optimization](2026-2611.04331-warpline-binary-level-tracing-and-unified-evidence-for-agentic-gpu-kerne.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GPUカーネル最適化エージェント向けに、コンパイル済みバイナリを解析して再コンパイルなしでプローブを自動挿入し、トレースとハードウェアプロファイルを統一タイムラインへ統合する証拠生成基盤Warpline。オーバーヘッド中央値1.2%・命令保持率99.9%で既存トレーサを大きく上回り、エージェントの最適化は幾何平均7.69倍の高速化に到達した。

- **2026-11 · [Towards Fair Resource Sharing in Agentic LLM Serving](2026-2611.23558-towards-fair-resource-sharing-in-agentic-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  単独実行に対する遅延を理想的な均等共有で正規化したエージェント単位の公平性指標を定義し、その遅れをオンラインで追跡してルーターの受け入れとランタイムの実行順を協調させることで、99パーセンタイルの不公平を幾何平均44.4パーセント減らしながらスループットをほぼ保つエージェント向け提供方式。

- **2026-11 · [RebaseKV: Hiding Prefill Latency in Multi-Agent LLMs via Optimistic Cache Alignment](2026-2611.35764-rebasekv-hiding-prefill-latency-in-multi-agent-llms-via-optimistic-cache.md)**  
  実装：[✓](https://github.com/jiayujack/rebasekv) ・ リポジトリ内被引用：0  
  前任のキャッシュで楽観的に下書きしながら正確なプリフィルを並行実行し、再生して正確な状態へ戻すことで、5エージェントGSM8Kで引き継ぎのTTFTを2.95倍短縮し、形式固定エージェントの正確経路化で精度を再計算と同等に保った研究。

- **2026-11 · [Presage: Server-Aware Configuration and Predictive Scheduling for LLM Agent Serving](2026-2611.36851-presage-server-aware-configuration-and-predictive-scheduling-for-llm-age.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LLMエージェントサービング向けに、サーバ状態を意識した構成適応と予測的スケジューリングを統合したPresage。品質予測とレイテンシ推定で構成を選び、残り時間予測とモデル需要予測で実行を制御し、レイテンシを最大97.1%削減しながら品質も改善した。

- **2026-11 · [PACE: Keeping the Right Tokens in the KV Cache Is Not Enough for Long-Horizon LLM Agents](2026-2611.10240-pace-keeping-the-right-tokens-in-the-kv-cache-is-not-enough-for-long-hor.md)**  
  実装：[✓](https://github.com/CURRENTF/SparseEngine) ・ リポジトリ内被引用：0  
  長期エージェント対話では必要トークンを残すだけではRoPE距離増大で機能低下することを解明し、計画依存グラフによる先見保持と上限8K以下の厳密再回転位置詰めを統合したKV管理エンジンPACE（SparseEngine上流統合済み）を提案、単一24 GB GPUで2Mトークン動作を実証した。

- **2026-11 · [MORTIS: Compiler-Guided KV-Cache Management for LLM Agent Programs](2026-2611.08638-mortis-compiler-guided-kv-cache-management-for-llm-agent-programs.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  型付きLLMエージェントプログラムのコンパイラ解析で変数ごとの共有類型・生存期間・呼出グラフを抽出し、実行時遷移統計と結合してプロンプト要素を共有順へ再配置するとともに4帯域のKVキャッシュ保持・退避制御を行うことで、SGLang比最大1.99倍のJCT短縮を達成した。

- **2026-10 · [Thought Blocks: Non-Autoregressive Latent Communication for Multi-Agent Systems via Trajectory-to-State Compilation](2026-2610.23056-thought-blocks-non-autoregressive-latent-communication-for-multi-agent-s.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  マルチエージェント間の潜在メッセージを、自己回帰的な潜在軌跡を実行せず固定サイズのKVブロックとして一括構築する方式で、テキスト通信と比べて平均遅延を8.6倍削減する。

- **2026-10 · [Request Order Matters: Cache-History Sensitivity in Selective KV-Cache Reuse for Rolling Agents](2026-2610.05833-request-order-matters-cache-history-sensitivity-in-selective-kv-cache-re.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ローリング更新を行う長期エージェントの非プレフィックス KV 再利用でリクエスト処理順序により同一プロンプトの出力が変質する「キャッシュ履歴依存性」を明らかにし、連続性を保つ文書整列再計算で回答変動を 69.0%→26.1% へ抑制した（5.74倍高速化維持）。

- **2026-10 · [LADS: Lease-Aware Delivery Scheduling of Tool Results for Language Model Agents](2026-2611.00881-lads-lease-aware-delivery-scheduling-of-tool-results-for-language-model-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Webエージェントのツール結果の配送順序を、プリフィックスキャッシュのリース所有状態と再開遅延の推定で制御し、再開が保護枠を解放する回転効果を使って、FIFO配送に対して平均完了ワークフロー遅延をバースト条件で44.6%、実ワークフロー再生で50.6%削減した配送スケジューラ。

- **2026-10 · [Context as Infrastructure: Knowledge Compilation for Retrieval in Agentic Systems with Harnesses](2026-2610.41172-context-as-infrastructure-knowledge-compilation-for-retrieval-in-agentic.md)**  
  実装：[✓](https://github.com/infiniflow/ragflow) ・ リポジトリ内被引用：0  
  取り込み時に主張と逐語証拠の組などを用意する知識編纂を供給層として提案し、構造だけでは正確さが上がらない一方で、証拠の置換は総トークンを証拠が足りる場合に九十一パーセント、平均で三十八パーセント減らし、損益分岐の充足率は約二パーセントだと実測と費用模型で示した。

- **2026-10 · [AgentWeave: Efficient Distributed Agent Serving via Flow Decomposition](2026-2610.14804-agentweave-efficient-distributed-agent-serving-via-flow-decomposition.md)**  
  実装：[✓](https://github.com/Guodanding/agentweave) ・ リポジトリ内被引用：0  
  集約型配置のブロッキングを、データを単位とする意味保存型のフロー分解と利得と費用を釣り合わせる適応スケジューラで解き、4種のエージェントでスループットを最大1.81倍へ上げる分散サービング方式。

- **2026-09 · [Where Should Agents Live? Energy-Memory Characterization of Agentic AI for the Edge-Cloud Continuum](2026-2609.18283-where-should-agents-live-energy-memory-characterization-of-agentic-ai-fo.md)**  
  実装：[✓](https://github.com/sensorlab/a-eCAL) ・ リポジトリ内被引用：0  
  マルチエージェントLLMワークフロー向けのper-bitエネルギー・メモリモデルagentic-eCALを構築し、テキスト通信は全体の0.25%未満で真の支配要因は文脈再プリフィルとKV容量であり、安易な多エージェント化が電力のみ最大23.9倍増大させ得ることを示した。

- **2026-09 · [When Can Agents Forget Their Reasoning? ICLR for Long-Horizon Agent Context Compression](2026-2609.29875-when-can-agents-forget-their-reasoning-iclr-for-long-horizon-agent-conte.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  実行済み推論を代理エントロピーで選んでオンラインに削除する学習不要の圧縮で、260課題の報酬を上げながら入力トークンを25.5パーセント削り、推論が忘れられるのは由来状態が外部化された後だと示した。

- **2026-09 · [Pull: Lazy Materialization of Working Memory for Stateful LLM Conversations](2026-2609.14773-pull-lazy-working-memory-materialization.md)**  
  実装：[✓](https://github.com/wulun811/kongmen-pull) ・ リポジトリ内被引用：0  
  長期対話を決定論的な索引で管理し、質問ごとに必要な原文ターンだけを可逆的に実体化して入力トークンを削減するセッションルータ。

- **2026-09 · [PipeSwift: Revisiting Pipeline Parallelism for Large-Scale Completion-Oriented Agentic LLM Serving](2026-2609.16491-pipeswift-pipeline-parallel-agentic-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェント推論のJCTをプリフィルとデコードの均衡問題として捉え直し、JCT指向スケジューリングとMTP統合パイプライン並列で64基H800上の360B級MoE処理を高速化する。

- **2026-09 · [Memory Compression for High-Fanout Agent Sandboxes](2026-2609.11294-agentzip-memory-compression-high-fanout-agent-sandboxes.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  AgentZipは共有テンプレートと兄弟サンドボックスの類似性を使ってページを圧縮し、LLM応答待ちに圧縮、再利用前に復元先読みする。16並列ロールアウトでサンドボックス所有メモリを88.55%削減した。

- **2026-09 · [LIMBO: Lifelong Inference-Time Memory and Budget Optimization for LLM Agents](2026-2609.14138-limbo-lifelong-inference-time-memory-and-budget-optimization-for-llm-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  経験再生方式と生成予算を軽量な文脈付きバンディットでタスクごとにオンライン選択し、生涯学習エージェントの精度を保ちながら推論コストを削減する。

- **2026-09 · [From Monolithic Blending to Agentic Orchestration: Dynamic Response for Conversational Assistants at Scale](2026-2609.05758-from-monolithic-blending-to-agentic-orchestration-dynamic-response-for-c.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本研究は、月間数百万件の会話を扱う宿泊予約サービスの顧客支援において、回答方針の選択と文章の生成を一つの大規模言語モデルに任せる方式から、二つのモデルと型付きツールで役割を分ける方式への移行を報告する。対象は11言語、全体応答時間の90パーセンタイルを10秒以内に抑える本番システムである。

- **2026-09 · [End-to-End Latency-Minimizing and Load-Balanced Request Scheduling for Edge LLM Inference in Agentic AI Services](2026-2609.17193-end-to-end-latency-minimizing-and-load-balanced-request-scheduling-for-edge-llm-inference-in-agentic-ai-services.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  キー・バリューの量と滞在時間、リアプノフ長期制約、遅延報酬再配分を組み合わせ、分散エッジ推論の遅延と負荷分散を同時最適化する割当方式。

- **2026-09 · [DynBranch: Speculative Subgraph Reuse for Dynamic Agentic LLM Serving](2026-2609.31047-dynbranch-speculative-subgraph-reuse-for-dynamic-agentic-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  DynBranchは、エージェント型大規模言語モデルの推論基盤で生じる分岐解決障壁（branch-resolution barrier）を短縮するサービング方式である。4枚のH200 NVLでQwen3-32Bを提供する評価では、4種類のエージェント処理の各条件で、外部比較方式のうち最良のものに対して低負荷時の平均遅延を14～32%削減した。

- **2026-09 · [DISCO: Distributed Long Context Scaling with Grounding-Reasoning Disaggregation](2026-2609.33485-disco-distributed-long-context-scaling-with-grounding-reasoning-disaggre.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長文文脈をシャード化して軽量ワーカ群に並列で根拠抽出させ、強化学習で訓練した中央ドライバが抽出と統合の計画グラフを反復再計画する分離型の長文文脈推論で、100万トークンでも精度を保ち、 frontier級モデルと同精度を費用6分の1で得た。

- **2026-09 · [DeepEdu-v1: Efficient and Scalable Agentic LLMs for Vietnamese Education](2026-2609.31568-deepedu-v1-efficient-and-scalable-agentic-llms-for-vietnamese-education.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  教育アプリケーション論文という題名だが、SCRはLLM推論基盤へ独立に適用できる方式であり、本サーベイではこちらを中心に扱う。

- **2026-09 · [BIO-MEMART: Biometric-Aware KV Cache Memory for Multi-User LLM Agents](2026-2609.08566-bio-memart-biometric-aware-kv-cache-memory-for-multi-user-llm-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  共有KVキャッシュ記憶を意味類似度だけで検索せず、生体認証で所有者候補を先に絞ってからMemArtの検索・KV再利用を行う物理ユーザー認可層。

- **2026-09 · [AttnCompress: Dynamic Attention-Guided Trajectory Compression for Software Engineering Agents](2026-2609.08318-attncompress-dynamic-attention-guided-trajectory-compression-for-softwar.md)**  
  実装：[✓](https://github.com/ZZR0/AttnCompress) ・ リポジトリ内被引用：0  
  SEエージェント軌道のPPLスパイク構造分割・プロキシ注意重み評価・プリフィックスキャッシュ維持型3層ローリング再評価を組み合わせたAttnCompressにより、SWE-Bench-Verifiedで53.17%の解決率を保ちつつトークン21.6%・コスト33.6%削減を実現した。

- **2026-08 · [TideRL: Boosting Agentic RL Goodput with Readiness-Aware Scheduling](2026-2608.10402-tiderl-boosting-agentic-rl-goodput-with-readiness-aware-scheduling.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  TideRLは、言語モデルを外部環境と何度も対話させて強化学習する際、GPUを稼働させるだけでは学習の進捗が増えないという問題を扱う。さらに一つの課題が終了するまでのターン数は予測しにくい。

- **2026-08 · [Ready Cohorts: Bounding GPU Opportunity and Avoiding Host Round Trips in LLM-Agent Control](2026-2608.12123-ready-cohorts-bounding-gpu-opportunity-and-avoiding-host-round-trips-in-.md)**  
  実装：[✓](https://github.com/josefchen/ready-cohorts) ・ リポジトリ内被引用：0  
  LLMエージェントの制御遷移をGPUでまとめる前提として、期限内に集まる仕事量の上限を厳密パッキングで測り、判断をホストへ戻さないデバイス常駐の効果を実測で切り分けた研究。

- **2026-08 · [MobiInfer: Accelerating On-Device GUI Agents with Workload-Aware Inference](2026-2611.08496-mobiinfer-accelerating-on-device-gui-agents-with-workload-aware-inferenc.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  オンデバイスGUIエージェント向けに、寿命別プロンプト正規化KV再利用、オートマトン位相別語彙ヘッド縮退、および操作・座標を保護して構文・推論のみドラフトするスキーマ誘導投機的デコードをMNNへ統合し、Android実機3機種でE2E遅延2.4倍短縮とメモリ約32%削減を成功率劣化1%未満で達成した。

- **2026-08 · [MERA: Model Evolution and Routing with Skill Adaptation for Agentic Systems at Scale](2026-2608.10333-mera-model-evolution-and-routing-with-skill-adaptation-for-agentic-syste.md)**  
  実装：[✓](https://github.com/yh-yao/MERA-Evolve) ・ リポジトリ内被引用：0  
  失敗したエージェント呼出しの実行検証トレースからSkillBook・LoRA・ルーターを順番に更新し、小型モデル自体の能力を引き上げて配備コストを約4割削減する適応基盤MERA。

- **2026-08 · [AsmEvo: Agentic Assembly-Level Optimization of AMD GPU Kernels with Functional Equivalence Verification](2026-2608.20711-asmevo-agentic-assembly-level-optimization-of-amd-gpu-kernels-with-funct.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  コンパイル済みAMDGPUバイナリだけを正しさの基準として、復元・ABI保持の再構築・差分検証のゲートの下でLLMエージェントがアセンブリを編集するコンパイル後最適化器で、ベンチマークとvLLM等の生産カーネルの両方で検証付きの高速化を示した研究。

- **2026-07 · [Tool-Relevance-Aware Cache Eviction with Conformal Guarantees for Agentic Inference](2026-2611.34954-tool-relevance-aware-cache-eviction-with-conformal-guarantees-for-agenti.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェント推論でKVキャッシュの79〜92%を占めるツールスキーマに対し、ターン毎の関連度ランキングとConformal Risk Control（CRC）による保持数校正を組み合わせたTRACEにより、タスク成功率劣化を統計的に抑えながら3.9〜6.2倍のスキーマKVキャッシュ削減を実現した。

- **2026-07 · [The Harness Effect: How Orchestration Design Sets the Token Economics of Enterprise Agentic AI](2026-2607.06906-the-harness-effect-how-orchestration-design-sets-the-token-economics-of-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  課題とモデルを固定して編成層だけを入れ替える対照実験で、接頭辞の安定化や履歴圧縮などの6機構を持つ編成基盤が、品質を保ったまま費用を41パーセント、トークンを38パーセント減らすことを示し、編成層がモデル選択より大きな費用の決定要因になり得ると明らかにした。

- **2026-07 · [Scalable LLM Agent Tool Access in the Cloud](2026-2607.15593-scalable-llm-agent-tool-access-in-the-cloud.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は、LLMエージェントが数百から数千の外部操作を利用する際に、ツール定義を全件プロンプトへ詰め込む方式と、各ツールのMCPサーバへ個別接続する方式の両方が規模の壁に直面することを扱う。

- **2026-07 · [ORACLE: Agentic AI Orchestrator Routing via Adaptive Verifier Calibration Feedback](2026-2607.22465-oracle-agentic-ai-orchestrator-routing-via-adaptive-verifier-calibration.md)**  
  実装：[✓](https://github.com/ORACLE-org/ORACLE) ・ リポジトリ内被引用：0  
  課題種別に合った検証器の割当て、検証を経路から外す遅延フィードバック、ピークKV予約による受付と振替を組み合わせ、異種混在の流れで精度を最大7ポイント上げ、同時実行のスループットを最大1.8倍にした。

- **2026-07 · [No Time Like the Present: Agentic Test-Time Training for LLM Agents](2026-2607.03441-no-time-like-the-present-agentic-test-time-training-for-llm-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  同一エピソード内の継続LoRA更新で反復n-gramトークンの損失重みを下げて自己強化ドリフトを防ぎ、vLLM非同期LoRA切替でALFWorldやSWE-benchを改善するaTTT。

- **2026-07 · [Keeping the Cache Warm Pays: Keepalive Economics for Agentic Workloads](2026-2607.19214-keeping-the-cache-warm-pays-keepalive-economics-for-agentic-workloads.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェントの停止中にプロンプトキャッシュを定期的に読み直して温め続ける方法を4事業者で実測し、最適な読み直し間隔は有効期限直前の約4分、損益分岐は約46分までという運用方針を導いた経済分析。

- **2026-07 · [HACO: Hedged Agent Computing for Reliable LLM Systems](2026-2607.19215-haco-hedged-agent-computing-for-reliable-llm-systems.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  役割呼び出しごとに品質・成功確率・遅延の見積もりから目標信頼度を満たす最小の冗長実行集合を選び、実行痕跡で候補と回線の見積もりを更新することで、劣化した実行ゾーンから自動で離れるエージェント実行制御の研究。

- **2026-07 · [ContextSniper: AntTrail's Token-Efficient Code Memory for Repository-Level Program Repair](2026-2607.01916-contextsniper-anttrail-s-token-efficient-code-memory-for-repository-leve.md)**  
  実装：[✓](https://github.com/Calluking/ContextSniper) ・ リポジトリ内被引用：0  
  リポジトリ修復エージェント向けに3階層AGFS記憶・4信号ハイブリッド検索・意図認識型出力ゲート・2段階同期を備えた介入層 ContextSniper を提案し、ホストエージェントの推論ループを変えずにSWE-bench Lite/Proで総トークンを40〜51.5%・コストを最大36.4%削減した。

- **2026-07 · [Compute Globally, Materialize Locally: The Memory Contract of Sparse Event-KV](2026-2607.23693-compute-globally-materialize-locally-the-memory-contract-of-sparse-event-kv.md)**  
  実装：[✓](https://github.com/oklen/Compute-Globally-Materialize-Locally) ・ リポジトリ内被引用：0  
  長い会話を続けるエージェントでは、過去の発話やツール結果を一度モデルに読み込ませ、各イベントのKV行を再利用する設計が考えられる。一方、意図的な値非明示の計算指示イベントを追加すると、同じモデルの追随回復率は6%から51%へ増えるが、二値以外の大きな値は保持しにくい。

- **2026-07 · [Auto: The AGI Compiler](2026-2607.04542-auto-the-agi-compiler.md)**  
  実装：[✓](https://github.com/RightNow-AI/auto) ・ リポジトリ内被引用：0  
  エージェントの振る舞いを記録して決定的な部分を測り、検証済みプログラムや蒸留専門家へ抽出して能力を物理的に封じたWebAssembly成果物として出し、校正済みガードと参照エージェントへのフォールバックで再コンパイルを回すコンパイラを提案し、560スパンの87.1パーセントの決定性と、300件ストリームでの限界コスト59から2マイクロドルへの低下を実測した。

- **2026-06 · [Toward Scalable LLM-Based Multi-Agent Collaboration: A Dynamic Task Graph Approach with Asynchronous Parallel Execution](2026-80a8722a219c-toward-scalable-llm-based-multi-agent-collaboration-a-dynamic-task-graph.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  意味選別型文脈管理（Semantic-Aware Context Management システム; SACMS）は受信者に関係する文脈のみを配送し、適応型ワークフロー管理器（適応的 Workflow Manager; AWM）が観測負荷を使って優先順位・割当を調整する。

- **2026-06 · [SwarmX: Agentic Scheduling for Low-Latency Agentic Systems](2026-2606.21401-swarmx-agentic-scheduling-for-low-latency-agentic-systems.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  従来のクラスタ管理では、GPUの現在負荷や平均処理時間から次の要求を割り当て、一定の利用率や待ち行列長に応じてレプリカを増減することが多い。128基のNVIDIA H20を使うテストベッドでは、Deep ResearchのエンドツーエンドP95遅延をRay Core比61.5%削減した。

- **2026-06 · [Streaming Communication in Multi-Agent Reasoning](2026-2606.05158-streaming-communication-in-multi-agent-reasoning.md)**  
  実装：[✓](https://github.com/EnVision-Research/StreamMA) ・ リポジトリ内被引用：0  
  従来の逐次転送（Serial）は、各エージェントが全推論段階を終えた後に回答全文を渡すため、処理経路が深くなるほど待ち時間が積み上がる。全文を受け取る方式では後期の誤りまで強く条件付けられるが、段階別転送では下流が信頼できる初期部分から独自の推論を始められる。

- **2026-06 · [Omni-Flow: A Unified Workflow Orchestration and Distributed KV Cache Sharing Framework for Multimodal Inference](2026-2606.31093-omni-flow-a-unified-workflow-orchestration-and-distributed-kv-cache-sharing-framework-for-multimodal-inference.md)**  
  実装：[✓](https://github.com/meituan-longcat/omni-flow) ・ リポジトリ内被引用：0  
  マルチモーダル推論を制御・データ・計算の3層へ分離し、Python DSL、GPU/CPU/SSD分散KV、SGLang互換実行を統合する。LongCat-NextやHunyuanImage-3を同じ配信抽象へ載せる基盤。

- **2026-06 · [LLM Agents Are Latent Context Managers: Eliciting Self-Managed Context via State Proprioception](2026-2606.30005-llm-agents-are-latent-context-managers-eliciting-self-managed-context-vi.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェントに自分の文脈の状態を示すダッシュボードと、原文を失わない保管・復旧の道具を与える学習不要の層で、長期課題の成功率をLOCA-Benchで22.7から50.7パーセントへ引き上げた。

- **2026-06 · [Learning to Route LLMs from Implicit Cost-Performance Preferences via Meta-Learning](2026-2606.06178-learning-to-route-llms-from-implicit-cost-performance-preferences-via-me.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  少数の応答ペア比較からメタ学習済みエンコーダが利用者の暗黙なコスト・品質嗜好zを推論し、Gated Residual変調方策で再学習なしに最適LLMへ振り分けるMetaRouter。

- **2026-05 · [Share More, Search Less: Collaborative Parallel Thinking for Efficient Test-Time Scaling](2026-2605.27030-share-more-search-less-collaborative-parallel-thinking-for-efficient-tes.md)**  
  実装：[✓](https://github.com/WangXinglin/CPT) ・ リポジトリ内被引用：0  
  並列Test-Time Scalingでの重複再探索を解消するため、固定ステップ境界で簡潔な中間知見を抽出・重複排除して共有配信し適応スケジュール制御する学習不要枠組みCPTにより、数学推論での精度–遅延パレートフロンティアを向上させた。

- **2026-05 · [Predictive Prefetching for Retrieval-Augmented Generation](2026-2605.17989-predictive-prefetching-for-retrieval-augmented-generation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LLM中上層の隠れ状態・アテンション・値ベクトルから将来の知識不足を8〜16トークン先読みし、待機長とキャッシュ重複を判定してT5で検索クエリを先行実行することでRAGのTTFTを62.4%・E2E遅延を43.5%削減する非同期先読み基盤。

- **2026-05 · [ParaCell: Paravirtualized Secure Containers with Lightweight Intra-Container Isolation and Intent-Driven Memory Management](2026-2605.20906-paracell-paravirtualized-secure-containers-with-lightweight-intra-contai.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MPK によるコンテナ内軽量隔離（XGates）とゲストカーネル PCP 意図連動の 4KB 事前バインド・即時解放調停（Pager）により、ネスト環境 RunV 比最大 88% 低遅延化と LLM エージェント実行時のメモリ浪費 0.4%（HyperAlloc 比最大 35.6% 削減）を実現した。

- **2026-05 · [MemReread: Enhancing Agentic Long-Context Reasoning via Memory-Guided Rereading](2026-2605.10268-memreread-enhancing-agentic-long-context-reasoning-via-memory-guided-rer.md)**  
  実装：[✓](https://github.com/iiGray/MemReread) ・ リポジトリ内被引用：0  
  MemRereadは、長い文書を固定容量の作業メモリへ逐次要約するエージェントに、不足した証拠を後から原文で再読する処理を加える研究である。履歴メモリを検索する方式でも、捨てられた情報が履歴に保存されていなければ検索対象にならない。

- **2026-05 · [Coordination as an Architectural Layer for LLM-Based Multi-Agent Systems](2026-2605.03310-coordination-as-an-architectural-layer-for-llm-based-multi-agent-systems.md)**  
  実装：[✓](https://github.com/ForesightFlow/coordination-experiment) ・ リポジトリ内被引用：0  
  本番運用されるマルチエージェントLLMシステムは41〜87%という高い失敗率を抱えており、その多くは基盤モデル能力の不足ではなく、仕様の曖昧さ・エージェント間の意図乖離・検証漏れといった「協調の欠陥」に起因する。

- **2026-05 · [Concurrency without Model Changes: Future-based Asynchronous Function Calling for LLMs](2026-2605.15077-concurrency-without-model-changes-future-based-asynchronous-function-cal.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  一般的な同期方式では、モデルがツール呼出しを出力すると、その処理が完了するまで次の生成を止める。GPT-4oを用いたBFCL v4の検索ツール評価では、逐次同期呼出しと比べてタスク完了時間を1.26倍高速化した。

- **2026-05 · [Compiling Agentic Workflows into LLM Weights: Near-Frontier Quality at Two Orders of Magnitude Less Cost](2026-2605.22502-compiling-agentic-workflows-into-llm-weights-near-frontier-quality-at-tw.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  この論文が扱うのは、複雑な業務フローチャートに従う対話型エージェントを、毎回外部の制御プログラムから指示される大規模言語モデルとして実装する必要があるのか、という問題である。別の構成としてフローチャート全体を毎回のシステム入力に含める方法もあるが、手順が長くなるほど入力トークンが増える。

- **2026-05 · [Agent Capsules: Quality-Gated Granularity Control for Multi-Agent LLM Pipelines](2026-2605.00410-agent-capsules-quality-gated-granularity-control-for-multi-agent-llm-pip.md)**  
  実装：[✓](https://github.com/aray-17/agent-capsules) ・ リポジトリ内被引用：0  
  マルチエージェントLLMパイプラインにおいて、協調オーバーヘッド等の行動指紋と移動平均品質ゲートで実行粒度を適応制御し、3段エスカレーション梯子とトポロジー文脈制御により品質を保ったままLangGraph比最大51%・MIPROv2比68%のトークン削減を達成したランタイム。

- **2026-04 · [VineLM: Trie-Based Fine-Grained Control for Agentic Workflows](2026-2605.23914-vinelm-trie-based-fine-grained-control-for-agentic-workflows.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  モデル選択の接頭辞の木を安く推定し、段階ごとに残りを再探索する細かい制御により、同じ予算で正解率を最大18パーセント上げ、遅延違反も減らした。

- **2026-04 · [Networking-Aware Energy Efficiency in Agentic AI Inference: A Survey](2026-2604.07857-networking-aware-energy-efficiency-in-agentic-ai-inference-a-survey.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は、エージェント型人工知能（Agentic AI）の推論時エネルギーを、単一のLLM呼び出しではなく、知覚・推論・行動（Perception–Reasoning–Action）の循環と、端末・エッジ・クラウド間の通信まで含めて分析するサーベイである。著者は計算・メモリ・通信を別々に数え、これらを跨いだ共同設計の必要性を論じる。

- **2026-04 · [Hive: A Multi-Agent Infrastructure for Algorithm- and Task-Level Scaling](2026-2604.17353-hive-a-multi-agent-infrastructure-for-algorithm-and-task-level-scaling.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  一方、複数エージェントが交互に動く場合は、頻繁に再開する重要エージェントの鍵・値キャッシュ（KVキャッシュ）を残し、まれに呼ばれるエージェントのキャッシュを先に退避する方が有利なことがある。

- **2026-04 · [ClawVM: Harness-Managed Virtual Memory for Stateful Tool-Using LLM Agents](2026-2604.10352-clawvm-harness-managed-virtual-memory-for-stateful-tool-using-llm-agents.md)**  
  実装：[✓](https://github.com/mpi-dsg/clawvm) ・ リポジトリ内被引用：0  
  ClawVMは、長時間稼働し外部ツールを使うLLMエージェントで、プロンプト文脈を高速・小容量の作業メモリ、永続ファイルを低速・大容量の退避先とみなし、状態の常駐・縮退・書戻しをエージェント実行基盤（agent harness）に強制する仕組みである。

- **2026-04 · [CascadeDebate: Multi-Agent Deliberation for Cost-Aware LLM Cascades](2026-2604.12262-cascadedebate-multi-agent-deliberation-for-cost-aware-llm-cascades.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は、問い合わせを小型LLMから大型LLMへ段階的に委譲するカスケード（cascade）に、必要なときだけ複数エージェントの討論（multi-agent deliberation）を挿入するCascadeDebateを提案する。Llama-3.2のMedQAでは標準カスケード68.20%に対し提案法86.44%を報告する。

- **2026-03 · [The Y-Combinator for LLMs: Solving Long-Context Rot with λ-Calculus](2026-2603.20105-the-y-combinator-for-llms-solving-long-context-rot-with-calculus.md)**  
  実装：[✓](https://github.com/lambda-calculus-LLM/lambda-RLM) ・ リポジトリ内被引用：0  
  従来RLMのモデル生成自由REPL制御を、λ計算（不動点Yコンビネータ）と事前検証済み記号コンビネータ群による決定的実行基盤へ置換したλ-RLMを提案し、停止性・コスト上限の理論保証に加え9モデル×4長文課題でRLM比勝率81%・平均精度+19.4pp・4.0倍高速化を実証した。

- **2026-03 · [KAIJU: An Executive Kernel for Intent-Gated Execution of LLM Agents](2026-2604.02375-kaiju-an-executive-kernel-for-intent-gated-execution-of-llm-agents.md)**  
  実装：[✓](https://github.com/compdeep/kaiju) ・ リポジトリ内被引用：0  
  LLM推論層から依存解決・並列ツール起動・4変数認可ゲートを切り離す実行カーネルKAIJUにより、エージェントの二乗コンテキスト膨張と対話ループ依存の安全脆弱性を解消する。

- **2026-03 · [From Inference Routing to Agent Orchestration: Declarative Policy Compilation with Cross-Layer Verification](2026-2603.27299-from-inference-routing-to-agent-orchestration-declarative-policy-compila.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  非チューリング完全なSemantic Router DSL（.sr）を推論ゲートウェイ・LangGraph/OpenClaw・MCP/A2A境界・Kubernetes/NETCONFへ同時コンパイルし、層間の設定乖離をコンパイラ不変条件として防ぐ検証基盤を提案した。

- **2026-02 · [Search More, Think Less: Rethinking Long-Horizon Agentic Search for Efficiency and Generalization](2026-2602.22675-search-more-think-less-rethinking-long-horizon-agentic-search-for-effici.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  重要なのはモデル内部の注意計算を高速化することではなく、モデルが外部情報を収集するための逐次対話回数と検索の依存鎖を減らす点にある。Qwen3-30B-A3B-Instruct-2507を基盤として学習したSMTL-300は、BrowseComp 48.6%、GAIA 75.7%、XBench-DeepSearch 82.0%を報告する。

- **2026-02 · [LatentMem: Customizing Latent Memory for Multi-Agent Systems](2026-2602.03036-latentmem-customizing-latent-memory-for-multi-agent-systems.md)**  
  実装：[✓](https://github.com/KANABOON1/LatentMem) ・ リポジトリ内被引用：0  
  しかし全エージェントへ同じ履歴や要約を渡すと、役割に無関係な情報が増え、似た指示を共有することで同じ誤りを繰り返す危険がある。これらは同一実験内の比較であり、別のエージェント基盤やGPUで同じ改善が得られる保証ではない。

- **2026-02 · [ClawMobile: Rethinking Smartphone-Native Agentic Systems](2026-2602.22942-clawmobile-rethinking-smartphone-native-agentic-systems.md)**  
  実装：[✓](https://github.com/ClawMobile/ClawMobile) ・ リポジトリ内被引用：0  
  一般的な画面操作型エージェントは、画面を解釈してタップや入力を決めるが、アプリ起動の遅延、画面遷移の非同期性、同じ場所に現れる別の操作対象などにより、言語モデルの計画が正しくても操作が失敗し得る。ClawMobileは、上位の計画と端末制御を分離し、構造化された端末命令を優先して使い、必要な場合だけ画面解釈型のエージェントへ処理を渡す。

- **2026-02 · [AMV-L: Lifecycle-Managed Agent Memory for Tail-Latency Control in Long-Running LLM Systems](2026-2603.04443-amv-l-lifecycle-managed-agent-memory-for-tail-latency-control-in-long-ru.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェント永続メモリの「総保持量」と「検索適格ワーキングセット」を分離し、オンライン効用値とヒステリシス付き3層（Hot/Warm/Cold）で類似度走査対象を有界化することで、TTL比スループット3.1倍・p99遅延4.4倍削減（2秒超過0.007%）とLRU比極端テール98%削減を実証した。

- **2026-02 · [AgenticOCR: Parsing Only What You Need for Efficient Retrieval-Augmented Generation](2026-2602.24134-agenticocr-parsing-only-what-you-need-for-efficient-retrieval-augmented-.md)**  
  実装：[✓](https://github.com/OpenDataLab/AgenticOCR) ・ リポジトリ内被引用：0  
  AgenticOCRは、画像を含む長いPDF文書から回答を生成する検索拡張生成（Retrieval-Augmented Generation、RAG）において、検索されたページを丸ごと大規模な生成モデルへ渡す代わりに、質問に必要な領域を選んで拡大・回転・文字認識する方式である。

### 2年前（2025-02〜2026-01）

- **2025-07 · [KVFlow: Efficient Prefix Caching for Accelerating LLM-Based Multi-Agent Workflows](2025-2507.07400-kvflow.md)**  
  実装：✓ ・ リポジトリ内被引用：97  
  エージェント実行グラフから将来再利用を予測してKV追出しとCPU→GPU先読みを制御し、SGLang HiCache比最大2.19倍高速化。

- **2025-04 · [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](2025-2504.19413-mem0-building-production-ready-ai-agents-with-scalable-long-term-memory.md)**  
  実装：[✓](https://mem0.ai/research) ・ リポジトリ内被引用：48  
  Mem0は、長期にわたり対話を続ける大規模言語モデル（LLM）エージェントに対し、毎回の質問で過去の全会話を読み直す代わりに、今後も必要になる事実だけを抽出・統合・検索する外部記憶基盤を提案する。

- **2025-02 · [A-Mem: Agentic Memory for LLM Agents](2025-2502.12110-a-mem-agentic-memory-for-llm-agents.md)**  
  実装：[✓](https://github.com/WujiangXu/A-mem-sys) ・ リポジトリ内被引用：46  
  従来の記憶システムでは、いつ保存し、どの形式で整理し、どの条件で取り出すかを開発者が固定する場合が多い。NeurIPS 2025正式掲載論文では、長期会話の質問応答データで六つの基盤モデルを評価し、特に時間推論や複数会話をまたぐ質問で改善を示した。

- **2025-06 · [The Cost of Dynamic Reasoning: Demystifying AI Agents and Test-Time Scaling from an AI Infrastructure Perspective](2025-2506.04301-cost-dynamic-reasoning.md)**  
  実装：✓ ・ リポジトリ内被引用：17  
  この構造は能力を上げる一方、通常の単一ターン推論を前提に設計されたGPUサービングでは、長い逐次依存、外部ツール待ち、繰り返しプリフィル、可変長生成を生み、平均利用率だけでは実コストを捉えにくい。代表結果では、HotpotQAやMATHのCPU・外部ツール待ちが実行時間の最大54.5%を占める条件があり、LLM実行中も復号がGPU時間の74.1%を占める。

- **2025-06 · [Agent.xpu: Efficient Scheduling of Agentic LLM Workloads on Heterogeneous SoC](2025-2506.24045-agent-xpu-efficient-scheduling-of-agentic-llm-workloads-on-heterogeneous.md)**  
  実装：[✓](https://github.com/xinming-wei/LLM.xpu) ・ リポジトリ内被引用：14  
  Agent.xpuは、個人端末で複数の言語モデル利用エージェントを同時に動かす際、中央処理装置、統合画像処理装置、ニューラル処理装置を協調させる推論実行基盤である。

- **2025-05 · [HEXGEN-FLOW: Optimizing LLM Inference Request Scheduling for Agentic Text-to-SQL](2025-2505.05286-hexgen-flow-optimizing-llm-inference-request-scheduling-for-agentic-text.md)**  
  実装：[✓](https://github.com/Relaxed-System-Lab/Hexgen-Flow) ・ リポジトリ内被引用：13  
  本研究は、一つの利用者問い合わせが約20回の大規模言語モデル（LLM）呼び出しを誘発するエージェント型Text-to-SQL処理に対し、問い合わせ全体の応答期限を守る推論スケジューラを設計する。

- **2025-10 · [Speculative Actions: A Lossless Framework for Faster Agentic Systems](2025-2510.04371-speculative-actions-a-lossless-framework-for-faster-agentic-systems.md)**  
  実装：[✓](https://github.com/naimengye/speculative-action) ・ リポジトリ内被引用：11  
  本研究は、LLMを使うエージェント（agentic systems）が環境へ問い合わせを行うたびに待機し、その結果を見てから次の操作を決めるという逐次的なツール呼び出しの待ち時間を短縮する。通常の投機的復号（投機的復号）は、小型モデルが次のトークンを予測し、対象モデルがそれを検証することで生成を高速化する。

- **2025-09 · [Batch Query Processing and Optimization for Agentic Workflows](2025-2509.02121-batch-query-processing-and-optimization-for-agentic-workflows.md)**  
  実装：[✓](https://anonymous.4open.science/r/Halo_Demo-BC86/) ・ リポジトリ内被引用：10  
  Haloは「LLM呼出しを1件ずつ速くする」のではなく、同時に走るエージェントワークフロー全体を実行計画として扱う。最新版v2では、同一ツール要求の統合とCPU-GPU協調を加え、強いエージェント基盤に対してバッチ推論最大3.6倍、オンライン処理量最大2.58倍を報告する。

- **2025-12 · [Optimizing Agentic Language Model Inference via Speculative Tool Calls](2025-2512.15834-optimizing-agentic-language-model-inference-via-speculative-tool-calls.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  ツール呼出しを「LLMが確定してから実行する」直列経路から外し、小型モデルが次の呼出しを先読みして外部処理を本体生成と重ねる。クライアント側だけでも6〜21%の時間短縮を報告し、ツールが短い条件では推論エンジン統合がさらに2〜3%を削る。

- **2025-09 · [ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory](2025-2509.25140-reasoningbank-scaling-agent-self-evolving-with-reasoning-memory.md)**  
  実装：[✓](https://github.com/google-research/reasoning-bank) ・ リポジトリ内被引用：8  
  長期間にわたってウェブ操作やソフトウェア修正を行う大規模言語モデル（LLM）エージェントは、過去に成功した手順を別の課題で再発見したり、既に失敗した操作を繰り返したりする。過去の実行軌跡を丸ごと検索する方式では、現在の課題に関係ない画面遷移や局所的な操作が混ざる。

- **2025-11 · [Sherlock: Reliable and Efficient Agentic Workflow Execution](2025-2511.00330-sherlock-reliable-and-efficient-agentic-workflow-execution.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  反実仮想故障注入で脆弱節点へだけ検証器を置き、検証中に後続処理を投機実行して必要時だけ巻き戻すSherlock。平均精度+18.3%、検証費用-26.0%、検証完了時間最大-48.7%。

- **2025-10 · [FlowMesh: A Service Fabric for Composable LLM Workflows](2025-2510.26913-flowmesh-a-service-fabric-for-composable-llm-workflows.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  LLMワークフローをDAG演算子へ分解し、完全一致の重複排除・実行互換バッチ化・異種GPU配置・無状態ワーカーを一体化して、金銭コスト1.8〜3.8倍、エネルギー1.3〜2.0倍の改善を示す。

- **2025-09 · [Dynamic Speculative Agent Planning](2025-2509.01920-dynamic-speculative-agent-planning.md)**  
  実装：[✓](https://github.com/guanyilin428/Dynamic-Speculative-Planning) ・ リポジトリ内被引用：7  
  動的 投機的 Planning（DSP）は、大規模言語モデル（LLM）を用いたエージェントが一連の計画・操作を逐次生成する際、弱い近似エージェントが未来の複数ステップを先読みし、強い対象エージェントが並列に検証することで全体の完了時間を短縮する方式である。

- **2026-01 · [Nalar: Workflow-Aware Management of Agentic Applications](2026-2601.05109-nalar-workflow-aware-management-of-agentic-applications.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  複数の言語モデルエージェントが計画、検索、コード生成、試験などを繰り返す処理では、一つの利用者要求が多段階の作業へ分かれ、途中結果によって分岐や再試行が発生する。個々の言語モデルの生成速度だけを改善しても、外部ツールの待機、複数エージェントの依存関係、GPUメモリに残る鍵・値キャッシュ、資源の偏りによって、要求全体の終了時間が長くなる。

- **2025-11 · [Aragog: Just-in-Time Model Routing for Scalable Serving of Agentic Workflows](2025-2511.20975-aragog-just-in-time-model-routing-for-scalable-serving-of-agentic-workfl.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  エージェント型ワークフローは、生成、批評、修正、ツール呼び出し、結果統合などを有向非巡回グラフ（Directed Acyclic Graph; DAG）で結んだ実行系列である。

- **2025-11 · [AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization](2025-2511.15915-accelopt-a-self-improving-llm-agentic-system-for-ai-accelerator-kernel-o.md)**  
  実装：[✓](https://github.com/zhang677/AccelOpt) ・ リポジトリ内被引用：5  
  機械学習演算カーネルの実行速度は、同じ演算を表すコードでも、タイル形状、メモリ配置、命令選択、演算融合、パイプラインの設計によって大きく変わる。理論ピークに対する平均達成率は、Trainium 1で49%から61%、Trainium 2で45%から59%へ改善した。

- **2026-01 · [Agentic Memory: Learning Unified Long-Term and Short-Term Memory Management for Large Language Model Agents](2026-2601.01885-agentic-memory-learning-unified-long-term-and-short-term-memory-manageme.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  長時間動作するLLMエージェントには、会話や作業をまたいで残す長期記憶（Long-Term メモリ; LTM）と、現在のプロンプト内で参照する短期記憶（Short-Term メモリ; STM）がある。従来は、長期記憶の追加・更新を外部の記憶管理器に任せ、短期文脈の検索・要約は一定間隔や文脈長しきい値で動かすことが多かった。

- **2025-12 · [Accelerating Language Model Workflows with Prompt Choreography](2025-2512.23049-accelerating-language-model-workflows-with-prompt-choreography.md)**  
  実装：[✓](https://github.com/tjbai/choreo) ・ リポジトリ内被引用：2  
  文章ごとの鍵と値の符号化を全体で共有し、各呼び出しが任意の文章を任意の順序で参照できるようにして、追加学習でずれを直すことで、最初のトークンまでの時間を二・〇倍から六・二倍、全体でも二・二倍超速くしたと報告した。

- **2025-11 · [Tree Training: Accelerating Agentic LLMs Training via Shared Prefix Reuse](2025-2511.00413-tree-training-accelerating-agentic-llms-training-via-shared-prefix-reuse.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  エージェント型大規模言語モデルの学習軌跡が共有接頭辞を持つ木になることを利用し、各枝を独立学習する際の順伝播・逆伝播の重複を除く。深さ優先直列化、木に沿った注意・状態伝播、枝数に応じた損失重み付け、微分可能な分割境界を組み合わせ、学習目的を保ちながら計算を一度にする。

- **2025-09 · [Nova: Real-Time Agentic Vision-Language Model Serving with Adaptive Cross-Stage Parallelization](2025-2509.21301-nova-real-time-agentic-vision-language-model-serving-with-adaptive-cross.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  Novaは、画面画像を見て操作命令を生成する視覚言語エージェント（Vision-Language モデル agent、VLMエージェント）を、単一のGPUで低遅延に提供する推論基盤である。さらに、画像符号器の全重みをGPUへ常駐させず、CPUメモリから層ごとに先読みする。

- **2025-06 · [Earley-Driven Dynamic Pruning for Efficient Structured Decoding](2025-2506.01151-earley-driven-dynamic-pruning-for-efficient-structured-decoding.md)**  
  実装：[✓](https://github.com/Dan-wanna-M/formatron) ・ リポジトリ内被引用：2  
  アーリーアイテム間の予測・読み取り・完了依存グラフで最新集合から到達不能な死状態を圧縮操作で即時削除するザップフォーマットと、それで正規化された状態を再利用する状態キャッシュを中核とする制約付きデコーディングエンジンであるフォーマトロン（Formatron）を提案し、構文解析・マスク生成段階のスループットと100%の構造準拠を測って高速化を示した論文。

- **2026-01 · [A Two-Stage GPU Kernel Tuner Combining Semantic Refactoring and Search-Based Optimization](2026-2601.12698-a-two-stage-gpu-kernel-tuner-combining-semantic-refactoring-and-search-b.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  カーネルを意味を保つテンプレートへ書き換えてから資源制約下でパラメータ探索を行う二段階方式で、SGLangの実カーネルを最大3.55倍まで高速化した。

- **2025-12 · [Transcending Cost-Quality Tradeoff in Agent Serving via Session-Awareness](2025-d84a0fae3606-transcending-cost-quality-tradeoff-in-agent-serving-via-session-awarenes.md)**  
  実装：[✓](https://github.com/robinren03/agserve) ・ リポジトリ内被引用：1  
  従来の単純な接頭辞一致キャッシュや最近使用順の退避では、この特徴を活かしにくい。NeurIPS 2025の実機評価では、AWエージェントでGPT-4oと近い品質を16.5%の費用で達成し、同一費用の費用・品質曲線に対して1.8倍の品質を報告する。

- **2025-12 · [Reaching Agreement Among Reasoning LLM Agents](2025-2512.20184-reaching-agreement-among-reasoning-llm-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  マルチエージェントの洗練を分散合意として形式化し、クォーラムと安定地平で確定するAegeanと、合意検出をサービング層へ埋め込むAegean-Serveで、遅延を最大20倍削減しながら精度を2.5パーセント以内に保つ研究。

- **2025-12 · [A Plan Reuse Mechanism for LLM-Driven Agent](2025-2512.21309-a-plan-reuse-mechanism-for-llm-driven-agent.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  意図分類と重要パラメータ抽出でパラメータを除いた文面の類似度を測り、構造化計画へ現在のパラメータを差し込む再利用で、エージェントの計画生成遅延を93パーセント減らす計画キャッシュ方式。

- **2025-10 · [Staircase Streaming for Low-Latency Multi-Agent Inference](2025-2510.05059-staircase-streaming-for-low-latency-multi-agent-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  前段の提案者が最初の8トークン程度を生成した時点で集約者を起動し、後続の生成と集約を重ねる。提案者の全出力を待たないため、MoAでTTFTを10.6秒から0.47秒、MADで6.70秒から0.45秒へ削減する条件がある。

- **2025-09 · [Cortex: Achieving Low-Latency, Cost-Efficient Remote Data Access For LLM via Semantic-Aware Knowledge Caching](2025-2509.17360-cortex-achieving-low-latency-cost-efficient-remote-data-access-for-llm-v.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  LLMエージェントの遠隔ツール取得結果を、近似近傍探索と小規模LLMの意味判定の2段で意味的に再利用する知識キャッシュで、検索負荷で最大3.6倍のスループットと85%超のヒット率を正確さを落とさず達成したシステム。

- **2025-11 · [Scaling Graph Chain-of-Thought Reasoning: A Multi-Agent Framework with Efficient LLM Serving](2025-2511.01633-graph-cot-multi-agent-efficient-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Graph-CoTを分類・推論・行動・検索へ分業し、頂点単位KV再利用、優先度追い出し、検索と生成の重畳を組み合わせ、遅延最大90.3%減・スループット最大15.1倍を報告。

- **2025-11 · [O-Mem: Omni Memory System for Personalized, Long Horizon, Self-Evolving Agents](2025-2511.13593-o-mem-omni-memory-system-for-personalized-long-horizon-self-evolving-age.md)**  
  実装：[✓](https://github.com/OPPO-PersonalAI/O-Mem) ・ リポジトリ内被引用：0  
  過去の対話を意味的に近い断片へまとめ、質問に近い断片だけ検索する従来方式にも問題がある。主な結果は、長期対話ベンチマークLoCoMoのGPT-4.1条件でF1がLangMemの48.72から51.67へ、人物記憶のPERSONAMEMでA-Memの59.42から62.99へ改善したことである。

- **2025-04 · [HERA: Hybrid Edge-cloud Resource Allocation for Cost-Efficient AI Agents](2025-2504.00434-hera-hybrid-edge-cloud-resource-allocation-for-cost-efficient-ai-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェントのサブタスク連鎖では振り分けが後続へ波及することに着目し、類似度予測・S-L距離・収束検出・サブタスク分解を階層化した振り分けで、サブタスクの約46パーセントをローカル小モデルへ逃がしてクラウド費用を19〜30パーセント削減する。

### 3年前（2024-02〜2025-01）

- **2025-01 · [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](2025-2501.13956-zep-a-temporal-knowledge-graph-architecture-for-agent-memory.md)**  
  実装：✓ ・ リポジトリ内被引用：18  
  長期エージェントの記憶を、単なる「過去文書の検索」ではなく「時間とともに変わる事実の履歴」として扱う。LongMemEvalsではgpt-4oの全履歴投入60.2%に対して71.2%へ精度を上げつつ、平均文脈長を115k→1.6kトークン、応答遅延を28.9→2.58秒へ削減した。
<!-- survey:auto:end -->
