# Cost-Aware Model Routing and Cascaded Inference

推論時に独立して実行できる複数の言語モデルの計算を、要求、生成途中の不確実性、品質、費用、利用者の選好に応じて選択または段階化し、品質と推論費用の関係を制御するルーティング／カスケード研究をまとめる。

## 分類境界

入力ごとの品質・費用・難度・不確実性・選好に基づいて、独立して実行できる言語モデルから一つを選ぶ、または小型モデルの結果に応じて強いモデルへ段階的に引き継ぐ方式を含める。生成中のtoken/trajectory単位のモデル切替と、分類入力に対する独立encoder model間の完全モデルcascadeも、同じ要求内でモデル選択を行い品質対計算量を変える場合に含める。単一モデル内のlayer/token early exitやpruning、draft/target検証、複数要求間のreplica・queue・GPU配置、tool/agent workflow、MoE内部expert選択、全候補モデルを毎回実行して回答を集約する品質only ensemble、費用または計算量の選択を評価しない同費用モデルの品質順位付けは除く。

### 含める研究

- 要求単位で独立した言語モデルを選ぶquality/cost-aware router
- 小型モデルの応答品質や不確実性を使い完全モデル間を段階的に委譲するcascade
- 生成tokenまたはtrajectoryの途中で独立モデル間の生成主体を切り替える方式
- 完全encoder model間の入力単位cascadeでquality-efficiencyを変える方式
- routerのcalibration、学習、model-skill推定、cost-quality frontierの評価

### 含めない研究

- 同じmodel内の層・token・early-exit条件付き計算（04）
- draft tokenをtarget modelで検証するspeculative decoding（05）
- 複数request、replica、GPU、queue、KV cache間の配信・配置（11）
- tool呼出しやagent workflowを主対象とする実行制御（14）
- 単一MoE model内のexpert routing
- 全modelを実行して回答をaggregate/rerankする品質only ensemble
- 同費用候補の品質順位だけを最適化し、model計算の選択費用を扱わない方式

## 近傍系統

- [04-conditional-computation](../04-conditional-computation/)
- [05-speculative-decoding-moe](../05-speculative-decoding-moe/)
- [11-llm-serving-scheduling-disaggregation](../11-llm-serving-scheduling-disaggregation/)

この系統は複数論文からなる明確な近傍クラスタとしてDiscoveryの昇格ゲートを通過した。単一論文だけを理由に細分化せず、上記の分類境界を維持する。

<!-- survey:auto:start -->
## 自動生成の論文一覧（60本）

[この系統だけ検索](https://uni042.github.io/llm-paper-summary/inference/23-model-routing-cascades/)

分類は相互排他的。直近12か月は公開年月ベース（現在は **2026-01〜2026-12**）。直近12か月でリポジトリ内被引用が1件以上ある論文は注目枠へ分離し、それ以前は現在月から12か月単位の「2年前」「3年前」…に分け、各区分内を引用数順に並べる。「リポジトリ内被引用」は収録済み別論文の一次資料の参考文献欄を構造化した `references` から、同一リポジトリ内論文への参照を数える。
「実装」は論文メタデータで明示されたコード／実装情報のみを表示し、未確認は `—` とする。

### 注目：直近12か月・リポジトリ内で被引用（2026-01〜2026-12）

- **2026-04 · [Task-Aware LLM Routing with Multi-Level Task-Profile-Guided Data Synthesis for Cold-Start Scenarios](2026-2604.09377-task-aware-llm-routing-with-multi-level-task-profile-guided-data-synthes.md)**  
  実装：[✓](https://github.com/less-and-less-bugs/ColdStartLLMRouter) ・ リポジトリ内被引用：4  
  ドメイン内学習データがないコールドスタートでもLLMルーティングを可能にするため、階層タスク分類から質問応答データを合成して学習し、潜在タスクタイプ変数と分類由来の事前分布による正則化で回帰型ルーターの汎化を高めた研究。

- **2026-01 · [GlimpRouter: Efficient Collaborative Inference by Glimpsing One Token of Thoughts](2026-2601.05110-glimprouter-efficient-collaborative-inference-by-glimpsing-one-token-of-.md)**  
  実装：[✓](https://github.com/Zengwh02/GlimpRouter) ・ リポジトリ内被引用：3  
  大規模推論モデルは長い思考過程を生成するため、回答までの待ち時間と計算費用が大きい。トークン単位で常時切り替えると、判定とモデル切替が頻繁になりやすい。

- **2026-07 · [WISERouter: LLM Routing with Workload Budget Constraint](2026-2607.23765-wiserouter-llm-routing-with-workload-budget-constraint.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  常に最高性能のモデルを呼ぶと料金が膨らむ一方、全問い合わせに固定額を課すと、容易な問い合わせで節約した予算を難しい問い合わせへ振り向けられない。過去のモデル応答をすべて持つWR-Offlineと、限られた応答だけを逐次観測するWR-Onlineの二方式がある。

- **2026-05 · [UCCI: Calibrated Uncertainty for Cost-Optimal LLM Cascade Routing](2026-2605.18796-ucci-calibrated-uncertainty-for-cost-optimal-llm-cascade-routing.md)**  
  実装：[✓](https://github.com/varunkotte6/ucci) ・ リポジトリ内被引用：1  
  トークン単位の上位2候補確率マージンを等張回帰で真の誤り確率へ校正（ECE 0.12→0.03）した上で制約付きコスト最小閾値を選び、H100実測カスケード評価で31%コスト削減とコスト最適理論保証を示す手法。

- **2026-05 · [SynConfRoute: Syntax-Aware Routing for Efficient Code Completion with Small CodeLLMs](2026-2605.04894-synconfroute-syntax-aware-routing-for-efficient-code-completion-with-sma.md)**  
  実装：[✓](https://doi.org/10.5281/zenodo.19882218) ・ リポジトリ内被引用：1  
  小型CodeLLMの先頭3トークン確信度と軽量パーサによる構文検証を組み合わせ、ローカル端末の秘密保持・低遅延と社内大型モデルの高精度を両立して単独大型モデルも上回るpass@1を達成する学習不要ルーターSynConfRoute。

- **2026-03 · [Robust Batch-Level Query Routing for Large Language Models under Cost and Capacity Constraints](2026-2603.26796-robust-batch-level-query-routing-for-large-language-models-under-cost-an.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  バッチ全体の割当てを整数線形計画で解いて費用と容量を直接守る経路選択の枠組みで、敵対的なバッチ構成では問い単位の方式より最大24パーセント高い精度を示した。

- **2026-01 · [Models Under SCOPE: Scalable and Controllable Routing via Pre-hoc Reasoning](2026-2601.22323-models-under-scope-scalable-and-controllable-routing-via-pre-hoc-reasoni.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  250問のアンカー行動指紋を検索し、GRPO強化学習した4B推定器で実行前に各モデルの正誤とトークン消費を推論予測することで、未知モデルへの無学習適応と予算制御可能なモデルルーティングを実現し最大+25.7%精度向上または95.1%コスト削減を達成する手法。

### 直近12か月・未被引用（2026-01〜2026-12）

- **2026-11 · [Scout Before You Route: Predicting Task Success and Token Count from a Small LLM Prefill](2026-2611.09028-scout-before-you-route-predicting-task-success-and-token-count-from-a-sm.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  凍結した小さいモデルのプリフィル活性値から候補ごとの成功確率と出力長を線形プローブで予測するルータを提案し、中央値価格付けに対して精度をそろえた支出を9データセット中8つで9.4%から33.0%削減した。

- **2026-10 · [Whose Turn Is It? Context-Guided Model Routing for Stateful Agents](2026-2610.19292-whose-turn-is-it-context-guided-model-routing-for-stateful-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  状態を持つエージェントのターン単位ルーティングを比較し、履歴を見ることが同じ振り分け率で成功率を3.3ポイント上げることと、切替の費用が方向で非対称であり下方の切替だけが短期間で元を取ることを示した分析研究。

- **2026-10 · [TokenRouter: Uncertainty-Guided Token-Level Routing for Efficient LLM Reasoning](2026-014810a06b54-tokenrouter-uncertainty-guided-token-level-routing-for-efficient-llm-rea.md)**  
  実装：[✓](https://github.com/sznnzs/TokenRouter) ・ リポジトリ内被引用：0  
  小さいモデルの出力エントロピーを平滑化して難所を検出し、予算へ追従する自己較正型の閾値制御と区間持続型の介入で、トークン単位に大きいモデルへ切り替えるルーティング制御器TokenRouterの研究。大きいモデル単独の精度の99%以上を保ち、その担当トークンを最大で約6割まで減らした。

- **2026-09 · [Signed Rescue Routing: Harm-Aware Cascades for Efficient LLM Inference](2026-2609.07786-signed-rescue-routing-harm-aware-cascades-for-efficient-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模言語モデル（Large Language モデル; LLM）の多段推論では、全問い合わせを高価な大型モデルへ送る代わりに、まず小型モデルで回答し、難しいと判断したものだけ大型モデルへ送る。大型モデルの呼出し回数に予算があるとき、純利得が大きい問い合わせから優先して切り替える。

- **2026-09 · [Pretrain Once, Route Anywhere: Towards a Foundation Model for LLM Routing](2026-2609.37362-pretrain-once-route-anywhere-towards-a-foundation-model-for-llm-routing.md)**  
  実装：[✓](https://github.com/LAMDA-Model-Reuse/RouteFM) ・ リポジトリ内被引用：0  
  候補モデルを少数の行動観測から作る匿名の能力プロファイルで表し、異種環境をまたぐエピソード型事前学習で凍結まま適応できる基盤ルータを作り、未見のMMR-Benchで候補あたり8観測で最強比較対象を2.23ポイント上回る。

- **2026-09 · [HARISSA: Inference-Time Self-Checks for Efficient and Safe Local Language Model Deployment](2026-2609.38006-harissa-inference-time-self-checks-for-efficient-and-safe-local-language.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  プリフィル状態と回答状態から正しさを予測するようモデルを微調整し、安い答え方から順に試して失敗予測を飛ばし、誤答の恐れが高い回答は人へ回すカスケードで、思考連鎖に近い正解率を2.7倍低い遅延で得たローカル配備の研究。

- **2026-09 · [CORAL: Co-Evolutionary Optimization of Routing and Adaptive Prompts for Cost-Efficient LLM Deployment](2026-ca88519757de-coral-co-evolutionary-optimization-of-routing-and-adaptive-prompts-for-c.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  プロンプトとモデルの割当てを別々に最適化する従来法の限界を示し、プロンプト集団とルータ集団を多目的共進化で同時に育てることで、同一精度での推論コストを最大31.4パーセント削減した研究。

- **2026-09 · [Calibration-Aware Uncertainty Cascades for Efficient Heterogeneous Model Collaboration](2026-2609.11446-calibration-aware-uncertainty-cascades-for-efficient-heterogeneous-model.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  異種モデルの確信度を独立温度スケーリングで共通正解率尺度へ較正し、相補性符号テスト付き信頼度融合および再帰蓄積（CAUC-RF）で制御するカスケードCAUCを提案し、言語6タスクで強モデル呼出約47%削減・+1.9%相対精度向上、画像で最大57% GFLOPs削減を12〜20秒設定で実現した。

- **2026-07 · [VDAR-Router: Adaptive LLMs Routing via Verbalized Query Difficulty Analysis Retrieval](2026-2607.18098-vdar-router-adaptive-llms-routing-via-verbalized-query-difficulty-analys.md)**  
  実装：[✓](https://github.com/NYCU-NLP-Lab/VDAR-Router) ・ リポジトリ内被引用：0  
  クエリ本文ではなく、必要な能力と難易度を言語化した分析文を検索キーにして似た難易度の過去事例を引き、その事例での性能と費用から報酬でモデルを選ぶ、学習不要の難易度認識型ルーティング。

- **2026-07 · [Optimal Model Activation Policies for Inference Networks of Large Language Models](2026-2609.15992-optimal-model-activation-policies-for-inference-networks-of-large-langua.md)**  
  実装：[✓](https://github.com/anonym-conf/inf-nets) ・ リポジトリ内被引用：0  
  安いモデルを先に呼び確信度がしきい値未満のときだけ高いモデルへ委ねる方策が、直列の専門家モデル構成では最適であることを証明し、分類と生成で費用削減を実証する推論ネットワークの理論研究。

- **2026-07 · [HybridInfer: Thermal-Aware Reinforcement-Learning Tier Routing for On-Device, Edge, and Cloud LLM Inference](2026-2609.30270-hybridinfer-thermal-aware-reinforcement-learning-tier-routing-for-on-dev.md)**  
  実装：[✓](https://github.com/SimranKoul2026/HybridInfer) ・ リポジトリ内被引用：0  
  実スマートフォン上の熱余裕度APIとクエリ複雑度を用いるQ学習ルーターに局所性ボーナスを組込み、端末GPUの不安定性を回避しながら品質・コスト・遅延を両立する。

- **2026-06 · [EntroRouter: Learning Efficient Model Routing via Entropy Regulation](2026-2606.29424-entrorouter-learning-efficient-model-routing-via-entropy-regulation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Soft Supervisionによる高エントロピーSFT初期化とオフライン能力参照Soft Anchor付きGRPO制御により、多段階崩壊を回避して最強モデルの98.3%精度・コスト48.25%削減を達成する単発LLMルータ。

- **2026-05 · [When Should LLMs Reason? Adaptive Inference Routing via Entropy Dynamics](2026-2605.22873-when-should-llms-reason-adaptive-inference-routing-via-entropy-dynamics.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  先頭64トークンのエントロピー軌跡（累積値・単調傾向・局所変動比）に基づく学習不要3分岐ルーティング基盤EDRMにより、7種のLLM・15課題でCoT同等精度を保ちつつ16〜55%のトークン削減を達成した。

- **2026-05 · [Semantic-Aware Intelligent Request Routing in Multi-Model LLM Backend Gateways](2026-5c886960494f-semantic-aware-intelligent-request-routing-in-multi-model-llm-backend-ga.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  APIRouterは異種LLMを接続するAPIゲートウェイで、要求の軽量特徴抽出、66MパラメータのDistilBERTによる難易度3分類、負荷・価格・品質を考慮する文脈付きバンディットの三段階でバックエンドを選択する。

- **2026-05 · [Policy-Guided Stepwise Model Routing for Cost-Effective Reasoning](2026-2605.06116-policy-guided-stepwise-model-routing-for-cost-effective-reasoning.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  思考連鎖の中間状態ごとに小型モデル継続か大型モデルへの昇格かを決める段階的ルーティングを制約つき決定問題として定式化し、小型制御ポリシーの強化学習と閾値較正を同時に行うことで、過程報酬モデルなしに精度とコストのトレードオフを改善した研究。

- **2026-05 · [OrcaRouter: A Production-Oriented LLM Router with Hybrid Offline–Online Learning](2026-2605.30736-orcarouter-a-production-oriented-llm-router-with-hybrid-offline-online-l.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  424次元軽量特徴とLinUCB文脈付きバンディットに、オフライン全情報リッジ初期化とオンライン部分情報更新を統合し、RouterArenaで2位を達成した本番向けLLMルータ。

- **2026-05 · [LatentRouter: Can We Choose the Right Multimodal Large Language Model Before Seeing Its Answer?](2026-2605.11301-latentrouter-can-we-choose-the-right-multimodal-large-language-model-bef.md)**  
  実装：[✓](https://github.com/LabRAI/LatentRouter) ・ リポジトリ内被引用：0  
  画像と質問から作るルーティングカプセルと、候補モデルの能力トークンを潜在空間で照合して各モデルの反実仮想的な品質を予測するルータで、MMR-BenchとVL-RouterBenchの性能志向と費用条件の全4条件で最良の非オラクル結果を出す。

- **2026-05 · [Beyond Query Memorization: Large Language Model Routing with Query Decomposition and Historical Matching](2026-2605.25558-beyond-query-memorization-large-language-model-routing-with-query-decomp.md)**  
  実装：[✓](https://github.com/lvbotenbest/DecoR) ・ リポジトリ内被引用：0  
  入力クエリをスキル・知識・難易度の構造化能力プロファイルへ分解し、GRPO学習済み評価器を含む3段階階層ログ選別で一致する過去実行記録の性能・コストからモデルを選ぶことで、OOD汎化崩壊と再学習を回避するLLMルーティング枠組み。

- **2026-04 · [RouteLMT: Learned Sample Routing for Hybrid LLM Translation Deployment](2026-2604.22520-routelmt-learned-sample-routing-for-hybrid-llm-translation-deployment.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模言語モデルを用いた翻訳では、高品質な大型モデルをすべての要求に適用すると推論費用と遅延が大きくなる。小型モデルで大半を処理し、必要な要求だけ大型モデルへ振り分ける混成配備（hybrid deployment）は、一定の品質を維持しながら大型モデルの利用率を抑えるための基本的な方式である。

- **2026-04 · [RankGuide: Tensor-Rank-Guided Routing and Steering for Efficient Reasoning](2026-2604.16694-rankguide-tensor-rank-guided-routing-and-steering-for-efficient-reasonin.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  隠れ状態のテンソルランクの崩壊を小さい推論モデルの失敗信号として使い、過信型の誤りを大きいモデルへ回し、高ランク校正だけで作ったステアリングベクトルで再検証を減らす協調推論の枠組み。

- **2026-04 · [Belief-Guided Inference Control for Large Language Model Services via Verifiable Observations](2026-2604.27536-belief-guided-inference-control-for-large-language-model-services-via-ve.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ブラックボックスLLMの応答信頼性を検証可能チェックと代理スコアのベイズ信念更新で推定し、POMDPの予算制約下アクター・クリティック制御でエスカレーションを最適化するVeroicにより、7タスクの品質対コスト比とリスク較正を改善した。

- **2026-03 · [SEMIROUTER: Sparse-Data Enhanced Routing for Adaptive Multi-LLM System](2026-4a7e96134b89-semirouter-sparse-data-enhanced-routing-for-adaptive-multi-llm-system.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本手法は、ルータを「アンカーモデル用に完全データで学習して凍結するバックボーン」と「新規モデル用に疎なデータだけで学習する小さなアダプタ（Rアダプタ）」に分けることで、この2つを同時に解く。Rアダプタの学習可能パラメータは変種により2.07M〜2.53Mで、バックボーン全体（109.6M）の約2%しかない。

- **2026-03 · [Reward-Based Online LLM Routing via NeuralUCB](2026-2603.30035-reward-based-online-llm-routing-via-neuralucb.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  選択したモデルの結果しか見えない条件で、効用予測とNeuralUCBの不確実性ボーナスによりクエリごとにLLMを選ぶオンラインルーティングを学習し、最高品質モデル常時選択の約3分の1のコストで競合する報酬を得た。

- **2026-03 · [ReLope: KL-Regularized LoRA Probes for Multimodal LLM Routing](2026-2603.24787-relope-kl-regularized-lora-probes-for-multimodal-llm-routing.md)**  
  実装：[✓](https://github.com/Spinozaaa/ReLope) ・ リポジトリ内被引用：0  
  画像で弱まる隠れ状態の正解信号を、注意集約とKL正則化付きLoRAで作り直し、マルチモーダルモデルのルーティングAUCを標準プローブから平均4ポイント以上引き上げる。

- **2026-03 · [Confidence-Calibrated Small-Large Language Model Collaboration for Cost-Efficient Reasoning](2026-2603.03752-confidence-calibrated-small-large-language-model-collaboration-for-cost-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は、小型言語モデル（SLM）にまず問題を解かせ、答えへの自己申告確信度が低いときだけ大型言語モデル（LLM）へ委譲する二段推論方式COREAを提案する。大型モデル単独との比較で、領域外の数理問題では推定費用21.5%減・正答率1.7ポイント減、非数理問題では16.8%減・正答率1.7ポイント減となった。

- **2026-02 · [MentorCollab: Large-to-Small Inference-Time Mentorship for Concise Reasoning in Language Models](2026-2602.05307-mentorcollab-large-to-small-inference-time-mentorship-for-concise-reason.md)**  
  実装：[✓](https://github.com/haojinw0027/Mentorcollab) ・ リポジトリ内被引用：0  
  大型推論モデルは複雑な問題を解ける反面、解答までの思考列が長く、生成トークンの費用が増える。大型モデルが出力するトークンを小型モデルへ逐次注入する従来の協調方式では、大型モデルの「考え直し」「前段階への後戻り」まで取り込んでしまい、小型モデルの簡潔さを損なう場合がある。メンター由来のトークンが最終生成列に占める割合は平均18.4%と記述される。

- **2026-02 · [Confidence-Driven Multi-Scale Model Selection for Cost-Efficient Inference](2026-2602.22090-confidence-driven-multi-scale-model-selection-for-cost-efficient-inferen.md)**  
  実装：[✓](https://github.com/NYCU-NLP-Lab/ConfDrivenInference) ・ リポジトリ内被引用：0  
  小さいモデルの選択肢確率P(T)と隠れ状態から学習した正答可能性P(IK)で自信度を測り、不確かなクエリだけを大きいモデルへ引き上げることで、MMLUで最大モデル並みの精度を保ちながら計算量を最大で約44パーセント、GPT-4oのトークンを約60パーセント削減した多段階モデル選択の研究。

- **2026-02 · [Accuracy-Delay Trade-Off in LLM Offloading via Token-Level Uncertainty](2026-2602.07958-accuracy-delay-trade-off-in-llm-offloading-via-token-level-uncertainty.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  端末SLMの先頭トークン確率マージンから測る不確実性と無線干渉・サーバー帯域分割遅延を同時に最適化し、2段階貪欲法（GOA）でマルチユーザー環境におけるLLMオフロードの精度と平均遅延を両立させる制御手法。

- **2026-01 · [Conditional Performance Guarantee for Large Reasoning Models](2026-2601.22790-conditional-performance-guarantee-for-large-reasoning-models.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  推論モデルと非思考モデルの振り分け保証を全体平均から集団単位へ細かくし、集団ごとに閾値を較正するG-PACと不確かさのクラスタリングで集団を学ぶC-PACで、集団ごとの性能損失を許容範囲に収めながら思考トークンを節約する統計的枠組み。

### 2年前（2025-01〜2025-12）

- **2025-02 · [LLM Bandit: Cost-Efficient LLM Generation via Preference-Conditioned Dynamic Routing](2025-2502.02743-llm-bandit-cost-efficient-llm-generation-via-preference-conditioned-dyna.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  安価なモデルだけを使えば費用を抑えられるが、難しい質問で誤答が増える。複数モデルを順番に呼び出すカスケード方式は品質を確認してから高価なモデルへ移れる一方、複数回の推論が必要になる。

- **2025-08 · [Cost-Aware Contrastive Routing for LLMs](2025-2508.12491-cost-aware-contrastive-routing-for-llms.md)**  
  実装：[✓](https://github.com/rezashkv/cscr) ・ リポジトリ内被引用：5  
  CSCR（コスト-Spectrum Contrastive Router）は、質問の特徴と候補モデルの能力を同じベクトル空間へ配置し、正答できるモデルを費用帯ごとに区別する対照学習を行うことで、この選択を軽い近傍検索へ置き換える。

- **2025-07 · [R-Stitch: Dynamic Trajectory Stitching for Efficient Reasoning](2025-2507.17307-r-stitch-dynamic-trajectory-stitching-for-efficient-reasoning.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  R-Stitchは、長い思考過程（Chain-of-Thought、CoT）を生成する際、小型言語モデル（SLM）が確信を持って生成できる部分は小型側に任せ、難しいトークンだけ大型言語モデル（LLM）へ移す方式である。

- **2025-11 · [Confidence-Guided Stepwise Model Routing for Cost-Efficient Reasoning](2025-2511.06190-confidence-guided-stepwise-model-routing-for-cost-efficient-reasoning.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  外部の判定模型を使わず、小さい模型のロジット最大値から段ごとの確信度を測り、混合正規分布の事後確率で次の段を小さい模型に任せるか大きい模型へ回すかを決める段単位の振り分けで、難関数学課題では大きい模型だけより正解率が二割上がり計算量が四八パーセント減ったと報告した。

- **2025-09 · [IPR: Intelligent Prompt Routing with User-Controlled Quality-Cost Trade-offs](2025-2509.06274-ipr-intelligent-prompt-routing-with-user-controlled-quality-cost-trade-o.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  入力文だけから各候補モデルの応答品質を連続値で予測し、利用者が許容度で決める閾値以上の候補から最も安いものを選ぶ振り分けで、クロード系列で最強モデルと品質同等を保ちながら費用を四十三・九パーセント削減し、新モデル追加も凍結した符号器への軽い適合だけで済むようにしたと報告した。

- **2025-06 · [SPECS: Faster Test-Time Scaling through Speculative Drafts and Dynamic Switching](2025-2506.15733-specs-faster-test-time-scaling-through-speculative-drafts-and-dynamic-sw.md)**  
  実装：[✓](https://github.com/mert-cemri/SPECS) ・ リポジトリ内被引用：2  
  第二に、最初は大型モデルで推論経路を確立し、途中報酬が十分高くなった時点で小型モデルへ切り替えることで、難しい初期推論と比較的容易な続きを分担する。原著v2のQwen2.5モデル対によるMATH500・ビーム幅8の評価では、大型モデルのみのビーム探索が正答率71.3%、平均13.6秒に対し、SPECSは79.5%、11.3秒であった。

- **2025-06 · [Arch-Router: Aligning LLM Routing with Human Preferences](2025-2506.16655-arch-router-aligning-llm-routing-with-human-preferences.md)**  
  実装：[✓](https://github.com/katanemo/archgw) ・ リポジトリ内被引用：2  
  Domain-Action二階層の自然言語ルート方針への生成型マッチングとモデル割り当て分離により、再学習なしで新モデルを追加でき商用大型モデルを上回る嗜好整合ルーティングを1.5Bモデルで実現する。

- **2025-02 · [GATEKEEPER: Improving Model Cascades Through Confidence Tuning](2025-2502.19335-gatekeeper-improving-model-cascades-through-confidence-tuning.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  GATEKEEPERは、軽量な小型モデルと高精度だが高価な大型モデルを組み合わせる二段推論カスケードに対して、小型モデルの確信度そのものを委譲判断に適した形へ学習し直す方式である。評価は正答率と委譲率の曲線を主軸としており、実サービング基盤におけるGPU処理量や末尾遅延の改善を直接測ったものではない。

- **2025-11 · [PRISM: Privacy-Aware Routing for Adaptive Cloud-Edge LLM Inference via Semantic Sketch Collaboration](2025-2511.22788-prism-privacy-aware-routing-for-adaptive-cloud-edge-llm-inference-via-se.md)**  
  実装：[✓](https://github.com/Junfei-Z/PRISM) ・ リポジトリ内被引用：1  
  エッジのエンティティ感度解析と3経路ルーティング、重み適応2層LDP、および平文の意味スケッチを介したクラウド・エッジ再構成を統合し、従来LDP協調推論比で遅延・電力を半減しつつ品質を向上させた枠組み。

- **2025-05 · [Automatic Transmission for LLM Tiers: Optimizing Cost and Accuracy in Large Language Models](2025-2505.20921-automatic-transmission-for-llm-tiers-optimizing-cost-and-accuracy-in-lar.md)**  
  実装：[✓](https://github.com/hyudsl/LLM-AT) ・ リポジトリ内被引用：1  
  過去の推論履歴と擬似正解ラベルを用いる学習不要の精度推定器で適切な初期LLM階層を選び、判定が不正解のときのみ上位階層へ昇格してAPI費用と遅延を抑える。

- **2025-09 · [From Deferral to Learning: Online In-Context Knowledge Distillation for LLM Cascades](2025-2509.22984-from-deferral-to-learning-online-in-context-knowledge-distillation-for-l.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  強モデルが解いた問題から再利用可能な解法方略を蓄え、類似クエリで弱モデルの文脈へ差し込むInter-Cascade。静的なカスケードを推論中に学ぶ仕組みへ変え、強モデル呼出しを最大48.05%削減した。

- **2025-05 · [LLM-MS: A Multi-Model LLM Search Engine](2025-fa0fa1f7bd52-llm-ms-a-multi-model-llm-search-engine.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  複数のオープンLLMへトークン予算を動的に配分する検索エンジンで、埋め込み類似度の採点で有望モデルへ生成を寄せて打ち切りを行うOUAと、UCB1バンディットで配分するMABにより、単体モデルより高い応答品質を少ないトークンで得る。

- **2025-04 · [Bi-directional Model Cascading with Proxy Confidence](2025-2504.19391-bi-directional-model-cascading-with-proxy-confidence.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  モデルカスケードの回送判断を、小モデルの中間層由来の自信と、大モデルを呼ばずに自信を予測する補助モデルの双方向で決める方式を提案し、LLaMA-2 13B→70Bで同等精度の回送率を最大42.5%削減した研究。

### 3年前（2024-01〜2024-12）

- **2024-04 · [Hybrid LLM: Cost-Efficient and Quality-Aware Query Routing](2024-2404.14618-hybrid-llm-cost-efficient-and-quality-aware-query-routing.md)**  
  実装：[✓](https://github.com/m365-core/hybrid_llm_routing) ・ リポジトリ内被引用：110  
  同じ大規模言語モデル（LLM）を全要求へ使うと、単純な質問にも高価な推論計算を割り当てる。小型Llama-2 7B／大型Llama-2 13Bの組合せでは、検証集合で品質低下を1%以下にするしきい値を選んだ確率的ルータが、テスト集合で96.80%の要求を小型へ送ったが、品質低下は1.42%となった。

- **2024-02 · [Large Language Model Cascades with Mixture of Thought Representations for Cost-efficient Reasoning](2024-2310.03094-large-language-model-cascades-with-mixture-of-thought-representations-fo.md)**  
  実装：[✓](https://github.com/MurongYue/LLM_MoT_cascade) ・ リポジトリ内被引用：29  
  強力な言語モデルをすべての要求へ使用すると、簡単な算数問題にも難しい因果推論にも同じ高価なAPIを呼ぶことになる。一方、安価なモデルだけに切り替えると難問で正答率が落ちる。

- **2024-04 · [Language Model Cascades: Token-level uncertainty and beyond](2024-2404.10136-language-model-cascades-token-level-uncertainty-and-beyond.md)**  
  実装：✓ ・ リポジトリ内被引用：27  
  本論文は、入力ごとに必要な推論計算量を変える「モデル段階実行」（モデル cascade）の委譲規則を、生成言語モデルに合わせて設計する研究である。

- **2024-10 · [Efficiently Deploying LLMs with Controlled Risk](2024-2410.02173-efficiently-deploying-llms-with-controlled-risk.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模言語モデルの運用費用を下げるために、小型モデルで簡単な質問へ回答し、難しい質問だけを大型モデルへ渡す階層的ルーティングが利用される。しかし、従来の費用最適化型ルータは「自信がないときには回答しない」という選択的予測の運用要件を、ルーティングの設計変数として十分に扱っていなかった。

- **2024-06 · [Improving Large Models with Small models: Lower Costs and Better Performance](2024-2406.15471-improving-large-models-with-small-models-lower-costs-and-better-performa.md)**  
  実装：[✓](https://github.com/Anfeather/Data-Shunt) ・ リポジトリ内被引用：0  
  小モデルの確信度で入力を振り分け、大モデルへの呼び出しを必要分だけに絞る協働の枠組みDS+により、感情分析で精度を94.43%から95.64%へ上げながら費用を31.18%まで下げた研究。

- **2024-03 · [SMART: Automatically Scaling Down Language Models with Accuracy Guarantees for Reduced Processing Fees](2024-2403.13835-smart-automatically-scaling-down-language-models-with-accuracy-guarantee.md)**  
  実装：[✓](https://github.com/saehanjo/smart-llms) ・ リポジトリ内被引用：0  
  最上位モデルの出力との一致率に統計的な保証を付けたうえで、安いモデルへの置き換えと混合配分を自動決定するAPI推論の費用削減枠組み。プロファイリングの早期打ち切りで検証費用自体も最適化し、GPT-4単独比で最大25.6倍の費用削減を達成する。

### 4年前（2023-01〜2023-12）

- **2023-05 · [FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](2023-2305.05176-frugalgpt-how-to-use-large-language-models-while-reducing-cost-and-impro.md)**  
  実装：[✓](https://github.com/stanford-futuredata/FrugalGPT) ・ リポジトリ内被引用：174  
  FrugalGPTは、価格・正確さ・誤答の種類が異なる複数の大規模言語モデル（LLM）を、予算を超えずに組み合わせる推論時のサービス選択方式である。

- **2023-11 · [Routing to the Expert: Efficient Reward-guided Ensemble of Large Language Models](2023-2311.08692-routing-to-the-expert-efficient-reward-guided-ensemble-of-large-language.md)**  
  実装：✓ ・ リポジトリ内被引用：33  
  本論文が解こうとする問題は、異なる得意分野を持つ既製の大規模言語モデル（LLM）を組み合わせる際、問い合わせごとに候補すべてを実行すると生成計算量が膨らむことである。一方、回答をすべて生成して報酬モデル（reward モデル）で順位付けする方式は品質の良い候補を後から選べるが、候補数に比例する生成費用を必要とする。

- **2023-05 · [Tabi: An Efficient Multi-Level Inference System for Large Language Models](2023-1685e89adb79-tabi-an-efficient-multi-level-inference-system-for-large-language-models.md)**  
  実装：✓ ・ リポジトリ内被引用：25  
  Tabiは、大型の言語モデルを用いた分類・回帰サービスで、すべての要求に同じ大きなモデルを実行する無駄を削減する推論システムである。サービスが例えば分類正答率95%以上という精度下限を指定すると、従来の推論基盤は平均精度が下限を超える単一モデルを選び、簡単な入力にも難しい入力にも同じ計算を行う。

### 5年前（2022-01〜2022-12）

- **2022-03 · [E-LANG: Energy-Based Joint Inferencing of Super and Swift Language Models](2022-2203.00748-e-lang-energy-based-joint-inferencing-of-super-and-swift-language-models.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  大きなSuperと小さなSwiftを、Swiftの自由エネルギーで入力ごとに振り分ける動的推論で、再学習なしにT5で最大3.3倍、BERTで3.2倍の計算量削減とSuper同等以上の精度を両立する方式。

### 7年前（2020-01〜2020-12）

- **2020-12 · [CascadeBERT: Accelerating Inference of Pre-trained Language Models via Calibrated Complete Models Cascade](2020-2012.14682-cascadebert-accelerating-inference-of-pre-trained-language-models-via-ca.md)**  
  実装：[✓](https://github.com/lancopku/CascadeBERT) ・ リポジトリ内被引用：15  
  提案するCascadeBERTは、単一モデルの途中で終了する代わりに、小型でも事前学習を完了した独立モデルを最初に走らせる。6つのGLUE分類課題で、BERT-baseを基準に実行層数を約4分の1へ減らす条件では、論文の課題平均はCascadeBERTが78.3、動的早期終了DeeBERTが67.8であり、差は10.5点、相対的には約15.5%である。
<!-- survey:auto:end -->
