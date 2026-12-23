# Adaptive Expert Computation / Compression

MoEで毎回同じ数のexpertを実行するのではなく、**token・layer・expertの重要度や実行コストに応じて、実際に使うexpert数やexpert構成を変える**研究をまとめる。簡単なtokenではexpert計算を減らし、重要なtokenやlayerには多くの計算を割り当てるほか、役割が似たexpertを統合したり、GPUにないexpertを似た常駐expertで代替したりして、品質低下を抑えながら計算量・転送量・モデル容量を減らす。

`Expert Prefetch` が「この先必要になるexpertを予測して早めにGPUへ用意する」ことを主眼とするのに対し、この系統は**そもそもどのexpertを何個実行するか、あるいはexpert構成そのものをどう小さくするか**が中心となる。

<!-- survey:auto:start -->
## 自動生成の論文一覧（149本）

[この系統だけ検索](https://uni042.github.io/llm-paper-summary/inference/02-adaptive-expert-computation-compression/)

分類は相互排他的。直近12か月は公開年月ベース（現在は **2026-01〜2026-12**）。直近12か月でリポジトリ内被引用が1件以上ある論文は注目枠へ分離し、それ以前は現在月から12か月単位の「2年前」「3年前」…に分け、各区分内を引用数順に並べる。「リポジトリ内被引用」は収録済み別論文の一次資料の参考文献欄を構造化した `references` から、同一リポジトリ内論文への参照を数える。
「実装」は論文メタデータで明示されたコード／実装情報のみを表示し、未確認は `—` とする。

### 注目：直近12か月・リポジトリ内で被引用（2026-01〜2026-12）

- **2026-04 · [REAM: Merging Improves Pruning of Experts in LLMs](2026-2604.04356-ream-router-weighted-expert-merging.md)**  
  実装：[✓](https://github.com/SamsungSAILMontreal/ream) ・ リポジトリ内被引用：11  
  重要専門家を代表として保護し、低重要度専門家をルータ・活性依存の類似度で統合するMoE圧縮。校正データ構成による選択式／生成性能のトレードオフも分析する。

- **2026-02 · [XShare: Collaborative in-Batch Expert Sharing for Faster MoE Inference](2026-2602.07265-xshare-inbatch-expert-sharing.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  バッチ全体のルーター得点を集約して専門家集合を動的共有し、再学習なしで専門家混合推論の活性数・GPU負荷・投機デコード性能を改善する。

- **2026-04 · [Alloc-MoE: Budget-Aware Expert Activation Allocation for Efficient Mixture-of-Experts Inference](2026-2604.08133-alloc-moe-budget-aware-expert-activation-allocation-for-efficient-mixture-of-exp.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  本論文は混合専門家（Mixture-of-Experts、MoE）モデルで、各層・各トークンが起動する専門家数を一律に減らすと品質が大きく悪化する問題に対し、モデル全体の専門家起動回数を固定したまま、層間とトークン間で予算を再配分するAlloc-MoEを提案する。

- **2026-03 · [EvoESAP: Non-Uniform Expert Pruning for Sparse MoE](2026-2603.06003-evoesap-non-uniform-expert-pruning-for-sparse-moe.md)**  
  実装：[✓](https://github.com/ZongfangLiu/EvoESAP) ・ リポジトリ内被引用：8  
  EvoESAPは、疎な混合専門家モデル（MoE）の推論に必要な総重み容量を減らすため、どの専門家を削るかだけでなく、層ごとに何個の専門家を削るかを最適化する手法である。OLMoE、DeepSeek-V2-Lite、ERNIE-4.5、Qwen3-30Bなどの疎MoEに対し、総枝刈り率25%と50%で評価する。

- **2026-02 · [Unveiling Super Experts in Mixture-of-Experts Large Language Models](2025-2507.23279-super-experts-pruning-sensitivity.md)**  
  実装：[✓](https://github.com/ZunhaiSu/Super-Experts-Profilling) ・ リポジトリ内被引用：8  
  全専門家の0.5%未満しかないスーパー専門家が巨大活性と注意シンクの起点であり、Qwen3-30B-A3Bでは6144個中わずか3個を削るだけで推論課題平均が69.37から4.02へ崩壊することを示す。

- **2026-02 · [SERE: Similarity-based Expert Re-routing for Efficient Batch Decoding in MoE Models](2026-2602.07616-sere-similarity-expert-rerouting.md)**  
  実装：[✓](https://github.com/JL-Cheng/SERE) ・ リポジトリ内被引用：8  
  バッチ内で重複して活性化するMoEエキスパートを類似する主要エキスパートへ動的に再ルーティングし、品質を保ちながら復号を最大2倍高速化する。

- **2026-07 · [PuzzleMoE: Efficient Compression of Large Mixture-of-Experts Models via Fine-Grained Expert Merging and Bit-packed Inference](2025-2511.04805-puzzlemoe-efficient-compression-of-large-mixture-of-experts-models-via-s.md)**  
  実装：[✓](https://github.com/Supercomputing-System-AI-Lab/PuzzleMoE) ・ リポジトリ内被引用：7  
  混合専門家モデルの重みを要素ごとに共有・固有成分へ分け、復元用のマスクと符号をBF16指数部へ格納することで、圧縮容量の節約をGPUでの実行速度へ結び付ける。

- **2026-05 · [ReMoE: Boosting Expert Reuse through Router Fine-Tuning in Memory-Constrained MoE LLM Inference](2026-2605.27081-remoe-router-finetuning-expert-reuse.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  ReMoEはルータだけを追加学習し、直前トークンで使った専門家へ確率を寄せて再利用を増やし、端末MoEのキャッシュミスと低速階層からの重み再読込を減らす。

- **2026-09 · [Training-Free Halving of Activated Experts in Fine-Grained Mixture-of-Experts Models](2026-2609.04575-training-free-halving-activated-experts.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  本研究は実行する専門家数k1とルータ正規化集合k2を分離し、k2を保ったままk1だけ半減して、細粒度MoEの計算削減とルータ利得を両立する学習不要手法。

- **2026-01 · [LatentMoE: Toward Optimal Accuracy per FLOP and Parameter in Mixture of Experts](2026-2601.18089-latentmoe-accuracy-per-flop-parameter.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  MoEエキスパートを低次元潜在空間で計算し、削減した帯域・通信コストを総エキスパート数と活性エキスパート数の拡大へ再投資して、計算量当たり精度とパラメータ当たり精度を同時に改善する設計。

- **2026-01 · [Dynamic Expert Sharing: Decoupling Memory from Parallelism in Mixture-of-Experts Diffusion LLMs](2026-2602.00879-dynamic-expert-sharing.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  並列dLLMのトークン群で専門家コア集合を共有し、MoEのユニーク重み転送を約55%削減しつつ相対精度99.5%を維持、MoE層遅延を最大38%短縮する。

- **2026-06 · [How to Score Experts for One-Shot MoE Expert Pruning: A Unified Formulation and Selection Principle](2026-2606.15716-how-to-score-experts-for-one-shot-moe-expert-pruning-a-unified-formulati.md)**  
  実装：[✓](https://github.com/ZongfangLiu/unified-expert-pruning) ・ リポジトリ内被引用：5  
  本論文は、混合専門家（Mixture-of-Experts; MoE）モデルを一回の校正だけで静的に枝刈りする際、「どの専門家を消すか」を決める重要度指標を統一的に整理する。4種類の代表的MoEモデル、16ベンチマークのタスク非依存評価でMAN/MSANは平均順位の上位2基準となり、最強比較基準に対する平均性能を最大8.8ポイント改善した。

- **2026-06 · [DTop-p MoE: Sparsity-Controlled Dynamic Top-p MoE for Foundation Model Pre-training](2025-2512.13996-dtop-p-dynamic-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  比例積分制御でTop-p閾値を動かして平均専門家数を予算へ追従させ、層別正規化でトークン・深さごとに計算を再配分する事前学習MoE。

- **2026-01 · [KBVQ-MoE: KLT-guided SVD with Bias-Corrected Vector Quantization for MoE Large Language Models](2026-2602.11184-kbvq-moe-klt-guided-svd-with-bias-corrected-vector-quantization-for-moe-.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  MoEの重みから入力統計に基づく共有成分を抜いて全精度で残し、固有成分だけをベクトル量子化して出力の偏りを補正することで、3ビットでも全精度並みの正解率を保った量子化方式。

- **2026-11 · [Multi-GPU MoE Inference with Adaptive Expert Offloading](2026-2611.10219-multi-gpu-moe-inference-with-adaptive-expert-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  複数GPUのMoEオフロードが伸びない原因である分割・競合・負荷の不均一を、GPUとCPUで別々の分割、競合込みコストモデル、実行時観測による方針適応で解き、最大15.5倍のデコード高速化を示した実行エンジン。

- **2026-09 · [ACE: Adaptive Calibration-Free Expert Skipping for MoE-based LLMs](2026-2609.05228-ace.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  ACEはルータ重みと専門家変換能力の事前統計を組み合わせ、Top-k内でも寄与の小さいスロットだけをトークン単位で省く。元重みとTop-1を保ち、追加学習なしでFFN計算を減らす。

- **2026-08 · [ExFold: Unified Expert Folding for Training-Free MoE Prefill-Decode Acceleration](2026-2608.24938-exfold-training-free-expert-folding.md)**  
  実装：[✓](https://github.com/Time-Rune/ExFold-MoE) ・ リポジトリ内被引用：4  
  除外エキスパートの出力を保持エキスパートへスカラー射影して、事前充填と復号を共通機構で高速化する再学習不要のエキスパート Folding。

- **2026-05 · [SlimQwen: Exploring the Pruning and Distillation in Large MoE Model Pre-training](2026-2605.08738-slimqwen-pruning-distillation.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  Qwen3-Next 80A3Bを深さ・幅・専門家の段階的剪定と多トークン蒸留で23A2Bへ約4倍圧縮し、剪定初期化と段階的圧縮の優位性を示す。

- **2026-04 · [Temporally Extended Mixture-of-Experts Models](2026-2604.20156-temporally-extended-moe-expert-persistence.md)**  
  実装：[✓](https://github.com/princeton-polaris-lab/temporal-moe) ・ リポジトリ内被引用：4  
  専門家集合を複数トークン維持する選択肢として学習し、gpt-oss-20bの切替率を50%以上から数%へ抑えてオフロード向けの時間的連続性を作る方式。

- **2026-09 · [You Only Need 2/3 of the Chosen Experts: An Empirical Study of Dynamic Expert Pruning in Fine-Grained MoE LLMs](2026-2609.25809-you-only-need-2-3-of-the-chosen-experts-an-empirical-study-of-dynamic-ex.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  専門家をさらに間引けば推論時の行列積と重み転送を減らせるが、選択数を全トークンで同じように減らすだけで十分なのか、それともトークンや層ごとに専門家数を変える複雑な方式が必要なのか、共通条件での比較が不足していた。9モデルと3課題群を平均すると、元の選択数$K$の約3分の2を残すだけで元性能の98.8%を維持した。

- **2026-09 · [Distribution-Consistent Inference for Dynamic Sparse Mixture-of-Experts](2026-2609.09241-distribution-consistent-dynamic-sparse-moe.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  動的MoE推論で専門家数を減らすと出力分散と尺度が増える問題を特定し、層・次元ごとの平均と分散を学習時分布へ戻す軽量補正で、同じ専門家予算の精度を大幅に回復する。

- **2026-08 · [Shape Mutating Expert Compression: LorExperts and BTExperts](2026-2608.07814-lorexperts-btexperts-shape-mutating-compression.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  共活性クラスタごとに完全精度代表を残し他専門家を整列済み低ランク補正化、ルータを維持したまま約50%圧縮するLorExpertsと計算共有用BTExperts。

- **2026-06 · [Sticky Routing: Training MoE Models for Memory-Efficient Inference](2026-2607.08780-sticky-routing-memory-efficient-inference.md)**  
  実装：[✓](https://github.com/alikayyam/sticky_moe) ・ リポジトリ内被引用：3  
  隣接トークンのルータ分布の差へ学習時に罰則をかけ、専門家表現ごと経路の時間局所性を身につけさせることで、推論時の重み入れ替えを減らす混合専門家モデルの学習法。

- **2026-05 · [Post-Trained MoE Can Skip Half Experts via Self-Distillation](2026-2605.18643-zeda-post-trained-dynamic-expert-skipping.md)**  
  実装：[✓](https://github.com/TsinghuaC3I/ZEDA) ・ リポジトリ内被引用：3  
  ゼロ出力専門家の挿入と二段階自己蒸留で既存MoEを動的化し、専門家計算を半減しつつ約1.2倍高速化する後処理法ZEDA。

- **2026-05 · [EMO: Pretraining Mixture of Experts for Emergent Modularity](2026-2605.06663-emo-emergent-modularity.md)**  
  実装：[✓](https://github.com/allenai/EMO) ・ リポジトリ内被引用：3  
  文書単位の共有専門家プール制約を事前学習へ導入し、領域ラベルなしで意味的モジュールを形成して少数専門家だけの領域別推論を可能にする。

- **2026-05 · [dMoE: dLLMs with Learnable Block Experts](2026-2605.30876-dmoe-block-level-experts.md)**  
  実装：[✓](https://github.com/fscdc/dMoE) ・ リポジトリ内被引用：3  
  ブロック内のトークン別ルータ得点を集約して適応的な専門家候補集合を作り、MoE拡散LLMの固有専門家数と重み読出しを大幅に減らす。

- **2026-04 · [Does a Global Perspective Help Prune Sparse MoEs Elegantly?](2026-2604.06542-global-perspective-moe-pruning.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  層間で異なる専門家冗長性を全体最適化し、エントロピー制約付き貪欲統合で枝刈り予算を非一様配分して同一圧縮率の精度保持を改善する。

- **2026-03 · [Expert Threshold Routing for Autoregressive Language Modeling with Dynamic Computation Allocation and Load Balancing](2026-2603.11535-expert-threshold-routing.md)**  
  実装：[✓](https://github.com/MasterGodzilla/Expert-Threshold-Routing) ・ リポジトリ内被引用：3  
  専門家ごとの得点分位点を指数移動平均で追跡し、未来トークンを参照せず可変数の専門家を起動して負荷均衡と動的計算を両立する。

- **2026-10 · [What We Keep of What We Forget: Replacement Operators and Routing Semantics in Training-Free MoE Expert Pruning](2026-2610.41366-what-we-keep-of-what-we-forget-replacement-operators-and-routing-semanti.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  専門家の選択マスクを固定して置換演算子だけを統制比較し、最大の効果が生き残りのゲート尺度にあることと、入力への低ランク写像による置換が損害の一部を安く回復することを示した。

- **2026-09 · [PRIME: Frequency-Aware Unified Pruning and Merging for MoE Compression](2026-2610.13982-prime-frequency-aware-unified-pruning-and-merging-for-moe-compression.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  エキスパートの枝刈りと統合を別々に決める従来法をやめ、使用頻度で重み付けした目的関数の整数線形計画で割当てを一括決定し、頻度重み付き集約とルーターの線形再構成で仕上げる、再学習なしのMoE圧縮枠組み。

- **2026-09 · [Higher-order pruning of experts in mixture-of-experts language models](2026-2609.18916-higher-order-pruning-of-experts-in-mixture-of-experts-language-models.md)**  
  実装：[✓](https://github.com/awslabs/HOPE) ・ リポジトリ内被引用：2  
  エキスパート対の協調を相互作用行列で記録し、削除誤差の上限を2次計画で最小化して消すエキスパートを決める枝刈り方式で、50パーセント削除時に既存手法中最高の平均順位1.58を得た。

- **2026-07 · [On the Utility and Factual Reliability of Pruned Mixture-of-Experts Models in the Biomedical Domain](2026-2607.01444-on-the-utility-and-factual-reliability-of-pruned-mixture-of-experts-mode.md)**  
  実装：[✓](https://github.com/gucci-j/moe-pruning-reliability) ・ リポジトリ内被引用：2  
  しかし推論に必要な全専門家の重みを保持しなければならず、VRAMやホストメモリへの常駐負担は大きい。専門家枝刈り（専門家 枝刈り）は、校正データで重要度の低い専門家を削除し、モデルの静的重み容量を下げる手段である。

- **2026-07 · [It Takes a MAESTRO To Prune Bad Experts](2026-2607.08601-maestro-expert-pruning.md)**  
  実装：[✓](https://github.com/parmanu-lcs2) ・ リポジトリ内被引用：2  
  自己回帰生成時の層間専門家遷移をマルコフ連鎖として集計し、定常分布が小さい専門家を構造的に削除してMoEの常駐メモリを縮小する。

- **2026-05 · [BitsMoE: Efficient Spectral Energy-Guided Bit Allocation for MoE LLM Quantization](2026-2606.00079-bitsmoe-spectral-bit-allocation.md)**  
  実装：[✓](https://github.com/zjiayu064/BitsMoE) ・ リポジトリ内被引用：2  
  共有スペクトル基底をFP16保持し、専門家固有成分へ活性・スペクトルエネルギー依存でビットを整数最適配分する超低ビットMoE量子化。

- **2026-03 · [SiftMoE: Similarity-Aware Energy-Efficient Expert Selection for Wireless Distributed MoE Inference](2026-2603.23888-siftmoe-similarity-aware-expert-selection.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  エキスパートの機能類似度から置換・スキップ時の誤差上界を求め、無線路状態・遅延・精度制約を同時に扱う最適化で、分散MoE推論の通信エネルギーをTop-K系手法より削減する。

- **2026-03 · [LightMoE: Reducing Mixture-of-Experts Redundancy through Expert Replacing](2026-2603.12645-lightmoe-expert-replacing.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  枝刈りは知識を不可逆に捨て、統合は異なる専門性を平均化しやすい。OLMoE-1B-7B-SFTを5種類の下流課題で評価した結果、30%圧縮では非圧縮モデルへのLoRA微調整とほぼ同等の平均性能を維持し、50%圧縮では同じ学習予算の既存圧縮法を平均5.6%、単純置換を3.8%上回った。

- **2026-02 · [Certain Head, Uncertain Tail: Expert-Sample for Test-Time Scaling in Fine-Grained MoE](2026-2602.02443-expert-sample-test-time-scaling.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  細粒度MoEの高確信専門家を固定し低確信尾部だけを確率的に選ぶことで、単発品質を崩しにくいまま複数推論経路の多様性とpass@nを高める。

- **2026-01 · [Improving MoE Compute Efficiency by Composing Weight and Data Sparsity](2026-2601.15370-composing-weight-data-sparsity.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  ヌル専門家をトークン選択型MoEへ組み込み、因果性を保ったまま情報量に応じて実専門家数を変え、同一期待計算量で損失・下流性能の効率前線を改善する。

- **2026-01 · [ConceptMoE: Adaptive Token-to-Concept Compression for Implicit Compute Allocation](2026-2601.21420-conceptmoe-token-concept-compression.md)**  
  実装：[✓](https://github.com/ZihaoHuang-notabot/ConceptMoE) ・ リポジトリ内被引用：2  
  意味類似トークンを概念へ適応圧縮し、同一パラメータ・同一平均演算量下で節約計算を専門家混合モデルへ再配分して性能と長文脈推論効率を同時改善する。

- **2026-10 · [SPARE: Sparsity Allocation via Routing Entropy for Efficient MoEs](2026-2610.29662-spare-sparsity-allocation-via-routing-entropy-for-efficient-moes.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  エキスパート枝刈りの層ごとの個数配分をルーティングエントロピーで決め、分散した層を厚く、集中した層を薄く刈る学習不要の配分法で、同じ選択器と予算のまま50パーセント枝刈り時の精度をQwen3-30B-A3Bで57.2パーセントから63.8パーセントへ上げる。

- **2026-10 · [Reconstruction-Optimized Expert Pruning for Mixture-of-Experts Language Models](2026-2610.27123-reconstruction-optimized-expert-pruning-for-mixture-of-experts-language-.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  残す専門家の集合全体の再構成誤差を連続緩和で直接最適化して専門家を選び、選択後に重みも再構成で適応させる枝刈りで、個別得点方式より最大で絶対16.2点高い精度を保った。

- **2026-10 · [GS-MoE: Training-Free MoE Compression via Groupwise Subspace Sharing and Pruning](2026-2610.32009-gs-moe-training-free-moe-compression-via-groupwise-subspace-sharing-and-.md)**  
  実装：[✓](https://github.com/cbacary/GS-MoE) ・ リポジトリ内被引用：1  
  エキスパートを誤差基準でグループ化してグループ共有の低ランク部分空間を持たせ、同時にニューロン選択で各エキスパートの中間幅を削ることで、再学習なしにMoEの保存量を大きく減らす圧縮方式。予算は層・グループ・エキスパートへ階層的に配分する。

- **2026-10 · [Fine-Grained Units, Flat Decisions: Hierarchical Micro-Experts](2026-2610.25717-fine-grained-units-flat-decisions-hierarchical-micro-experts.md)**  
  実装：[✓](https://github.com/xzktx003/UC_RAMP) ・ リポジトリ内被引用：1  
  マイクロエキスパート枝刈りを容量配分とチャネル構成の2決定に分け、複数ドメイン証拠で幅を再配分するケープと相互作用を入れて幅固定で交換するランプで解くことで、50パーセント枝刈りでも数学とコードの能力を大きく残し、遅延も2割前後削れることを示した研究。

- **2026-09 · [OMP-MoE: Efficient Expert Pruning for Mixture-of-Experts LLMs via Orthogonal Matching Pursuit](2026-2609.31631-omp-moe-efficient-expert-pruning-for-mixture-of-experts-llms-via-orthogo.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  MoEは各トークンに少数の専門家だけを起動するため演算量を抑えられる一方、全専門家の重みを保持する必要があり、GPUメモリ容量とロード・配置が問題になる。単純に利用頻度が低い専門家を削除すると、他専門家が代替できるか、あるいは特定専門家の組合せで初めて再構成できるかという相互依存を見落とす。組合せを総当たりすると専門家数に対して探索空間が指数的に増える。

- **2026-09 · [BASE: Batch-Aware Selection of Experts Using Predicted Removal Error for Efficient MoE Decoding](2026-2609.36222-base-batch-aware-selection-of-experts-using-predicted-removal-error-for-.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  逐次生成の律速が高帯域メモリから演算器近傍への重み転送にある場合、トークン単位の疎性はそのまま高速化へ結び付かない。Qwen3-30B-A3Bでは、厳しい専門家予算M=10のBASEが8課題平均76.38点・1463.5トークン/秒であり、速度が近い最良の既存方式Lynxの46.87点・1304.9トークン/秒を大きく上回る。

- **2026-07 · [TENP: Trapezoidal Expert Neuron Pruning For Mixture-of-Experts](2026-2606.09885-tenp-trapezoidal-expert-neuron-pruning.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  重要専門家と元ルーティングを残しつつ、浅層ほど強く専門家内部ニューロンを構造剪定する台形型MoE圧縮。

- **2026-06 · [SHAPE: Coalition-Aware Expert Pruning for Sparse Mixture-of-Experts LLMs](2026-2606.09886-shape-coalition-aware-expert-pruning.md)**  
  実装：[✓](https://github.com/Alizen-1009/Shapley-Moe) ・ リポジトリ内被引用：1  
  Top-kで同時起動する専門家集合を協力ゲームとして評価し、Shapley風の貢献度と層別品質カバレッジで再学習なしの専門家枝刈りを行う。

- **2026-06 · [Beyond Uniform Experts: Cost-Aware Expert Execution for Efficient Multi-Device MoE Inference](2026-2606.29982-beyond-uniform-experts-cost-aware-expert-execution-for-efficient-multi-device-mo.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  本研究は、混合専門家（Mixture of エキスパート、MoE）言語モデルの推論で、ルータが選んだ専門家をすべて実行することが、ハードウェアの費用対効果という観点では最適とは限らない問題を扱う。一方、ルータが割り当てた重みが小さい専門家であっても、転送するパラメータ量は他の専門家とほぼ変わらない。

- **2026-05 · [Uncovering Intra-expert Activation Sparsity for Efficient Mixture-of-Expert Model Execution](2026-2605.08575-intra-expert-activation-sparsity.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  既存MoEのエキスパート内活性値 sparsityをvLLMへ統合し、再学習なしでMoE 層最大2.5倍・エンドツーエンド最大1.2倍を実現する。

- **2026-05 · [HodgeCover: Higher-Order Topological Coverage Drives Compression of Sparse Mixture-of-Experts](2026-2605.13997-hodgecover-topological-compression.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  専門家ペアだけでは見えない三つ組の統合障害をホッジ調和成分として抽出し、重要な辺・三角形を被覆するよう生存専門家を選ぶ学習不要MoE圧縮。

- **2026-05 · [Extracting Small Translation Specialists from LLMs by Aggressively Pruning Experts](2026-2605.28042-translation-specialist-expert-pruning.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  翻訳時のルーティング質量と層別言語特化度から専門家を選び、GPT-OSS-20Bの専門家50%を再学習なし、75%を短い回復学習付きで削除しつつ翻訳品質と実VRAMを大きく維持・削減する。

- **2026-05 · [BEAM: Binary Expert Activation Masking for Dynamic Routing in MoE](2026-2605.14438-beam-binary-expert-activation-masking.md)**  
  実装：[✓](https://github.com/Time-Rune/BEAM) ・ リポジトリ内被引用：1  
  固定Top-K候補を学習二値マスクでトークンごとに削り、vLLM CUDA実装で実際の専門家計算を省略する動的MoEルーティング。

- **2026-02 · [MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models](2026-2602.06154-mose-mixture-of-slimmable-experts-for-efficient-and-adaptive-language-mo.md)**  
  実装：[✓](https://github.com/tnurbek/mose) ・ リポジトリ内被引用：1  
  MoSEは、混合専門家モデル（Mixture-of-Experts; MoE）の「専門家を何個選ぶか」に加え、「選んだ各専門家を何割の中間幅で実行するか」を推論時に変える研究である。主指標は一トークン当たり浮動小数点演算量（FLOPs/トークン）と品質であり、実機処理率は補助的な検証である。

- **2026-02 · [Extending Puzzle for Mixture-of-Experts Reasoning Models with Application to GPT-OSS Acceleration](2026-2602.11937-extending-puzzle-for-mixture-of-experts-reasoning-models-with-applicatio.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  事後学習NAS基盤PuzzleをMoE・長文脈推論モデルへ拡張し、活性化差分による不均一エキスパート枝刈りとAA-LCR基準の選択的窓注意化・強化学習重み統合・FP8 KV量子化を組み合わせ、gpt-oss-120Bを8x H100で最大1.63倍（単一H100で2.82倍）高速化する手法。

### 直近12か月・未被引用（2026-01〜2026-12）

- **2026-12 · [PeekTok: Pre-Encoder Nested Tokenization for High-Resolution Transformers](2026-2612.28346-peektok-pre-encoder-nested-tokenization-for-high-resolution-transformers.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  高解像度4K〜8K画像や密文書・3DボリュームでViTプリフィルが計算・メモリ限界に達する課題に対し、エンコーダ実行前に粗い重要度マップから最適粒度を決める事前分割器PeekTokを提案した。

- **2026-12 · [M^3MoE: Multi-Level Routing Capacity Allocation for Extremely Sparse Multimodal MoE Inference](2026-2612.33424-m-3moe-multi-level-routing-capacity-allocation-for-extremely-sparse-mult.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  マルチモーダルMoEの層別JS感度差と視覚トークン間の重み集中差に着目し、ラベル不要校正の感度比例・層容量配分（SLA）と層内大域トークン-エキスパート上位選抜（TAR）を統合したM3MoEにより、視覚エキスパート活性化を91%超削減しながら96〜97%台の精度維持とプリフィル最大1.41倍高速化（ICLR 2027採択）を達成した。

- **2026-12 · [How Flexible Is Mixture-of-Experts Routing? Feasibility, Complexity, and Empirical Limits](2026-2612.28906-how-flexible-is-mixture-of-experts-routing-feasibility-complexity-and-em.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MoEの負荷分散向けに「出力分布を保ったままどれだけルーティングを変えられるか」を理論（因子分解ルート集合の最大流判定・結合ルートのNP完全性・静的厳密配置の常駐メモリ下限）とOLMoE-1B-7B上742万回の4層連結監査で検証し、単一層フィルタの合成破綻と必須コア増大（Certificate-Core Dilemma）を実証した研究。

- **2026-12 · [CMoE: Coarse-Grained Structured Sparsity in LLMs for Efficient Compute and Data Movement](2026-2612.09817-cmoe-coarse-grained-structured-sparsity-in-llms-for-efficient-compute-an.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  総パラメータ数を増やさずFFN列ブロックと注意機構ヘッドを粗粒度MoE化し、前トークン選択へのロジットバイアスで重み再読込を抑えて計算・DMAデータ移動を同時削減する手法。

- **2026-11 · [Matching the Training-Time Weight Rule in Inference-Time Expert Deactivation](2026-2611.05804-matching-the-training-time-weight-rule-in-inference-time-expert-deactiva.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  同一の無効化集合でMoEの4つの無効化実装を比べ、最も有害な実装が学習時の重み規則で決まることを重み和モデルと5チェックポイントの実験で示し、規則を外すとパープレキシティが最大28,740倍まで悪化することを確認した分析。

- **2026-10 · [Spectral-MoE: Heterogeneous Per-Layer Expert Utilization in Dense-to-MoE Conversion](2026-2610.19232-spectral-moe-heterogeneous-per-layer-expert-utilization-in-dense-to-moe-.md)**  
  実装：[✓](https://github.com/ZacharyBroveak/Spectral-MoE) ・ リポジトリ内被引用：0  
  密モデルから混合専門家モデルへの変換で、トークンあたり総予算を厳密に保ちながら層ごとのエキスパート使用数を静的またはトークン動的に学習して配分し直し、同じ使用率の一律配分より品質を改善する手法。

- **2026-10 · [One Model, Multiple Compute Budgets: Multi-Ratio ConceptMoE for Flexible Compute Across Turns](2026-2610.14074-one-model-multiple-compute-budgets-multi-ratio-conceptmoe-for-flexible-c.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  マルチターン対話のターンごとに変わる計算需要へ、大きさの違うモデルを使い分けるのではなく、トークンを意味単位へ圧縮する比率を切り替えて1つのモデルで応える方式。共有バックボーンのまま圧縮率2・4・8を使い分けられるため、モデル切替時に必要だった履歴の作り直しが発生せず、混合比率の推論では精度を上げながら計算量を大きく減らせる。

- **2026-10 · [CED-MoE: Reversible Service Tiers from Frozen Expert Routers](2026-2611.34983-ced-moe-reversible-service-tiers-from-frozen-expert-routers.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  凍結MoEルーターでエキスパートを間引く際に残存重みを再正規化せず元の混合係数を保ち、先頭累積比スコアと単一較正閾値だけでvLLM上でバッチ単位に可逆な計算ティア切替（GSM8K呼出60.8%減で96.7%精度維持、プリフィル最大1.44倍）を実現した。

- **2026-09 · [Residual Sparsification via Output Importance for Compressing Mixture-of-Experts LLMs](2026-2609.00575-parser-residual-sparsification-output-importance.md)**  
  実装：[✓](https://github.com/OSSS-KU/PARSER) ・ リポジトリ内被引用：0  
  MoE残差疎化の選択基準を行列誤差から専門家出力への影響へ変更し、層内全専門家で低影響な隠れ次元を選んで削ることで、同等メモリ削減時の精度低下を抑える。

- **2026-09 · [PCoMoE: Shifting MoE Inference from Monolithic Expert Selection to Fine-Grained Path Composition](2026-2609.01024-pcomoe-fine-grained-path-composition.md)**  
  実装：[✓](https://github.com/gzyyy0/PCoMoE) ・ リポジトリ内被引用：0  
  MoE専門家を展開側と射影側へ分け、異なる専門家の内部部品を適合度に基づき組み合わせ、共通の展開計算を複数経路で再利用することで、専門家単位の削減より細粒度に計算を減らす方式。

- **2026-09 · [MoEP: Compact and efficient sparsity with modular expert paths](2026-moep-modular-expert-paths.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MoEPの重要点は「層全体を専門家化すれば、FFNだけを専門家化するMoEよりさらに計算を省ける」という単純な主張ではない。自己注意まで含む低次元Transformer経路をトークンごとに選ぶことで固定パラメータ予算内の表現多様性を増やせる一方、注意の系列依存性によって未選択経路の計算を物理的に省きにくくなり、1B規模では密モデルより遅く・大きくなる。

- **2026-09 · [GeMoE: Gating Entropy is All You Need for Uncertainty-aware Adaptive Routing in MoE-based Large Vision-Language Models](2026-2606.26287-gemoe-gating-entropy-adaptive-routing.md)**  
  実装：[✓](https://github.com/caichaoxiang/GeMoE) ・ リポジトリ内被引用：0  
  ゲート分布のエントロピーを不確実性指標として各トークンの専門家数を予測し、固定Top-kに近い品質を保ちながら専門家活性化と実測推論時間を削減する動的MoEルーティング。

- **2026-09 · [EAT: Expert Account Tracker for Efficient MoE Inference](2026-2609.33614-eat-expert-account-tracker-for-efficient-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は混合専門家モデル（Mixture-of-Experts、MoE）の推論時に、各トークンで何個の専門家ネットワークを実行するかを決める問題を扱う。固定個数選択（Top-K）では容易なトークンにも同じ数の専門家を割り当てる。

- **2026-09 · [Beyond Retraining-Free MoE Compression: A Cost-Normalized Study of Post-Compression Adjustment](2026-2609.06076-post-compression-adjustment-cost-normalized.md)**  
  実装：[✓](https://github.com/AIDASLab/Post-Compression-Adjustment) ・ リポジトリ内被引用：0  
  圧縮済みMoEを小規模調整の初期値と再定義し、3000例・1エポックの全パラメータ微調整で平均37.3%の性能差を回復するコスト正規化研究。

- **2026-08 · [UniMoMo: Expert Merging-Based MoE Acceleration for Large Recommendation Models](2026-2608.08627-unimomo-expert-merging.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  推薦向け混合エキスパートの機能的類似度と経路利用量を同じ校正データから推定し、重要なエキスパートを保護しつつグラフ粗視化で配備時の専門家数を削減する事後圧縮。

- **2026-08 · [TuringLLM: Efficiently Scaling Foundation Models Toward Physical AI](2026-2608.30567-turingllm-dynamic-topk.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  平均約8エキスパートの計算予算を保ったままトークンごとに動的top-kを変え、分位点追跡で負荷分散し、プリフィル容量制約で長文MoE実行を規則化する20B-A2Bモデル。

- **2026-08 · [Share First, Route What Remains: A Unified Framework for Token-Adaptive MoE Computation](2026-2608.10392-share-first-route-what-remains.md)**  
  実装：[✓](https://github.com/existence0420/UniF-MoE) ・ リポジトリ内被引用：0  
  共有ブロックを先にトークン適応で選び、残余需要だけを可変数の専門家へ累積確率で回すUniF-MoEにより、精度を高めながら推論計算・遅延・メモリを削減する。

- **2026-08 · [REFLEX: Rethinking MoE Inference as Refinement-Aware Compute Allocation in Diffusion Language Models](2026-2608.01784-reflex-refinement-aware-compute-allocation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  拡散言語モデルの各位置の洗練状態に応じて専門家数を再配分し、既定ルータの順位を保ったまま平均約15%の専門家計算を削減しつつ品質を維持・改善する。

- **2026-08 · [Meta-Learning Where to Allocate Experts: Task-Conditioned Layer-Wise Compression for MoEs](2026-2608.26650-metanet-task-conditioned-layer-wise-expert-allocation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  支援集合から層別エキスパート数と弱いルーティング補正を推定し、凍結DeepSeek-MoEで平均active エキスパートを最大62%削減するタスク条件付きMetaNet。

- **2026-08 · [MAPLE: MoE Adaptive Plug-and-play Layer-wise Expert allocation](2026-2608.15299-maple-moe-adaptive-plug-and-play-layer-wise-expert-allocation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  層によって専門家数を減らしたときの精度劣化が異なるにもかかわらず、一律に削ると重要な層の計算能力まで失う。DeepSeek-MoE-16B、DeepSeek-V2-Lite、Moonlight-16B-A3B、OLMoE-1B-7Bの4モデルを、ルーティング対象専門家の総活性数を元の75%とする条件で評価した。

- **2026-08 · [Beyond Global Routing Aggregation: Phase-Aware Expert Merging for MoE Vision-Language Models](2026-2608.04454-phase-aware-expert-merging.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  画像・質問・回答のフェーズ別ルーティング役割を保持してMoE-VLMエキスパートを学習不要で統合するRoleMerge。

- **2026-07 · [TriRoute: Unified Learned Routing for Joint Adaptive Attention, Experts, and KV-Cache Allocation](2026-2607.06601-triroute-joint-adaptive-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  注意機構・MoE専門家・KVキャッシュ精度を単一制御器で共同配分し、同一計算・メモリ予算で独立最適化より品質と希少事例の頑健性を改善する。

- **2026-06 · [From Observation to Intervention: A Causal Audit of Expert Importance in Mixture-of-Experts Models](2026-2606.10703-causal-audit-expert-importance.md)**  
  実装：[✓](https://github.com/callmeloui/observational_metrics) ・ リポジトリ内被引用：0  
  3種の高冗長MoEで観測的なルーティング統計と専門家除去の因果効果を直接照合し、60条件すべてで重要度予測が成立せず、既存剪定の成功は主に初期層の冗長性で説明できると示した。

- **2026-06 · [FlexMoE: One-for-All Nested Intra-Expert Pruning for MoE Language Models](2026-2606.27866-flexmoe-one-for-all-nested-intra-expert-pruning-for-moe-language-models.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  FlexMoEは、事前学習済みの混合専門家（Mixture-of-Experts、MoE）言語モデルを、複数のメモリ・計算予算に合わせて動かせる入れ子状の小型モデル族へ変換する手法である。従来の専門家枝刈りや低ランク分解は、例えば40%削減版を一つ作り、別の予算では再度圧縮や回復を行う固定予算方式が多い。

- **2026-06 · [Depth-Aware Sensitivity Analysis of Mixture-of-Experts Models via Magnitude-Based Expert Masking](2026-2608.13565-depth-aware-moe-sensitivity.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Qwen3.6-35B-A3Bを実測し、MoE専門家削減は全層一律ではなく後段、とくに35-39層へ集中させる方が品質を保てることを500件の保持検証まで示す。

- **2026-05 · [DECO: Sparse Mixture-of-Experts with Dense-Comparable Performance on End-Side Devices](2026-2605.10933-deco-end-side-sparse-moe.md)**  
  実装：[✓](https://github.com/thunlp/DECO) ・ リポジトリ内被引用：0  
  総パラメータ数と学習量を密モデルと揃えたまま、ReLUルーティングとNormSiLUで専門家活性を約20%に抑え、Jetson AGX Orinで密推論比2.93倍のデコード速度を示す端末向けMoE設計。

- **2026-02 · [VersatileFFN: Achieving Parameter Efficiency in LLMs via Adaptive Wide-and-Deep Reuse](2025-2512.14531-versatileffn-adaptive-wide-deep-reuse.md)**  
  実装：[✓](https://github.com/huawei-noah/noah-research/tree/master/VersatileFFN) ・ リポジトリ内被引用：0  
  同一FFNを仮想専門家として幅方向に分割し、難しいトークンには深さ方向に再帰利用することで、追加パラメータをほぼ増やさず計算量を適応配分し、1.21Bで8タスク平均60.47%を達成する。

- **2026-02 · [OmniMoE: An Efficient MoE by Orchestrating Atomic Experts at Scale](2026-2602.05711-omnimoe-atomic-experts.md)**  
  実装：[✓](https://github.com/HKUSTDial/omni-moe) ・ リポジトリ内被引用：0  
  ベクトル単位Atomic エキスパート、直積ルータ、専門家中心スケジューリングを統合し、PEER比10.9倍高速で7ベンチ平均50.9%を達成する細粒度MoE。

### 2年前（2025-01〜2025-12）

- **2025-10 · [REAP the Experts: Why Pruning Prevails for One-Shot MoE compression](2025-2510.13999-reap-one-shot-moe-compression.md)**  
  実装：[✓](https://github.com/CerebrasResearch/reap) ・ リポジトリ内被引用：53  
  ルーターゲート値と活性ノルムを組み合わせ、生成性能への寄与が小さい専門家をone-shotで削除し、最大1T級MoEでも50%圧縮を高品質に実現する。

- **2025-09 · [LongCat-Flash Technical Report](2025-2509.01322-longcat-flash-zero-computation-experts.md)**  
  実装：[✓](https://github.com/meituan-longcat/LongCat-Flash-Chat) ・ リポジトリ内被引用：27  
  ゼロ計算専門家でトークンごとの活性計算量を18.6B～31.3Bへ動的配分し、ScMoEで専門家通信を密計算へ重ね、560B MoEの学習・推論効率を高める。

- **2025-04 · [Finding Fantastic Experts in MoEs: A Unified Study for Expert Dropping Strategies and Observations](2025-2504.05586-finding-fantastic-experts.md)**  
  実装：✓ ・ リポジトリ内被引用：25  
  MoEエキスパート重要度を4視点・16指標で比較し、反復再評価＋軽量微調整なら50%以上削減でも性能を保ちやすく、指示追従能力の回復が鍵と示す。

- **2025-06 · [Sub-MoE: Efficient Mixture-of-Expert LLMs Compression via Subspace Expert Merging](2025-2506.23266-sub-moe-subspace-expert-merging.md)**  
  実装：[✓](https://github.com/siruihan2024/Sub-MoE) ・ リポジトリ内被引用：24  
  機能類似度クラスタリングと共有部分空間SVDでMoE専門家を整列し、活性頻度重み付きV統合でパラメータ衝突を抑える学習不要の専門家統合。

- **2025-09 · [DiEP: Adaptive Mixture-of-Experts Compression through Differentiable Expert Pruning](2025-2509.16105-diep-differentiable-expert-pruning.md)**  
  実装：✓ ・ リポジトリ内被引用：22  
  層ごとに異なるエキスパート冗長性を微分可能な探索で学習し、重要度に応じた非一様プルーニングでMoEの推論コストを削減する。

- **2025-04 · [Domain-Specific Pruning of Large Mixture-of-Experts Models with Few-shot Demonstrations](2025-2504.06792-domain-specific-pruning-of-large-mixture-of-experts-models-with-few-shot-calibration.md)**  
  実装：[✓](https://github.com/RUCAIBox/EASYEP) ・ リポジトリ内被引用：22  
  少数のドメイン内例だけで、その領域で繰り返し使われる専門家集合を同定し、ゲート値だけでなく専門家出力の大きさとトークン表現の変化量まで使って枝刈りするEASY-EP。DeepSeek-R1で256専門家のうち128個だけを残し、平均性能67.20→66.55を保ちながら、同一メモリ予算で2.99倍のスループットを報告する。

- **2025-09 · [Dropping Experts, Recombining Neurons: Retraining-Free Pruning for Sparse Mixture-of-Experts LLMs](2025-2509.10377-dern-dropping-experts-recombining-neurons.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  低重要度エキスパートを削除後、内部ニューロンをセグメントとして互換な残存エキスパートへ再配置・クラスタ統合し、再学習なしで知識を回収するMoE圧縮法。

- **2025-11 · [Opportunistic Expert Activation: Batch-Aware Expert Routing for Faster Decode Without Retraining](2025-2511.02237-opportunistic-expert-activation.md)**  
  実装：✓ ・ リポジトリ内被引用：12  
  各トークンの必須上位専門家を確保した後、同じバッチですでにロードされる専門家へ追加相乗りする再学習不要ルーティングで、MoEデコード遅延を最大39%削減する。

- **2025-11 · [MoDES: Accelerating Mixture-of-Experts Multimodal Large Language Models via Dynamic Expert Skipping](2025-2511.15690-modes-dynamic-expert-skipping.md)**  
  実装：[✓](https://github.com/ModelTC/MoDES) ・ リポジトリ内被引用：12  
  層重要度のKL較正と画像・テキスト別閾値で、重要なエキスパートだけを残し、高省略率でもマルチモーダル性能を保つ学習不要の動的エキスパート省略法。

- **2025-08 · [MoBE: Mixture-of-Basis-Experts for Compressing MoE-based LLMs](2025-2508.05257-mobe-mixture-of-basis-experts.md)**  
  実装：[✓](https://github.com/inclusionAI/MoBE) ・ リポジトリ内被引用：12  
  エキスパート固有の小行列と層共有basis行列の組合せでup/gate重みを再構成し、巨大MoEをdata-freeに24〜30%圧縮しながら性能低下を1〜2%程度へ抑える。

- **2025-09 · [LExI: Layer-Adaptive Active Experts for Efficient MoE Model Inference](2025-2509.02753-lexi-layer-adaptive-active-experts-for-efficient-moe-model-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  重みを削除する枝刈りとは異なり、元の専門家集合は保持する。OLMoE-1B-7Bでは、専門家内部の50%枝刈りと同等の処理率に対し平均正答率が10%高い。

- **2025-02 · [Analytical FFN-to-MoE Restructuring via Activation Pattern Analysis](2025-2502.04416-analytical-ffn-to-moe-restructuring.md)**  
  実装：[✓](https://github.com/JarvisPei/CMoE) ・ リポジトリ内被引用：10  
  ニューロン活性統計から共有・経路選択エキスパートと経路選択器を解析的に構築し、数分の変換と少量微調整で既存の密モデルまたはMoEへ階層的な疎計算を後付けする。

- **2025-05 · [Faster MoE LLM Inference for Extremely Large Models](2025-2505.03531-faster-moe-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  細粒度MoEで活性専門家数と総専門家数を別々に削減して実測し、活性専門家スキップは負荷依存で高速化できる一方、総専門家枝刈りは品質損失が大きいという実用境界を示す。

- **2025-10 · [MergeMoE: Efficient Compression of MoE Models via Expert Output Merging](2025-2510.14436-mergemoe-output-merging.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  エキスパート統合を出力近似問題として行列表現し、使用頻度重みの理論最適性と最小二乗による内部圧縮行列を組み合わせて、同圧縮率の既存統合法を改善する。

- **2025-12 · [MoE Pathfinder: Trajectory-driven Expert Pruning](2025-2512.18425-moe-pathfinder-trajectory-pruning.md)**  
  実装：[✓](https://github.com/xicyang/MoE-Pruning) ・ リポジトリ内被引用：7  
  MoEを層横断の重み付き専門家グラフとして扱い、再構成誤差・ルーティング・活性値を統合した大域経路計画で層ごとに非一様なエキスパート 枝刈りを決める。

- **2025-11 · [BuddyMoE: Exploiting Expert Redundancy to Accelerate Memory-Constrained Mixture-of-Experts Inference](2025-2511.10054-buddymoe-exploiting-expert-redundancy-to-accelerate-memory-constrained-mixture-o.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  しかしルータが選び得る専門家の重みをすべてGPUに保持できなければ、選択された専門家をCPUメモリからPCIe経由で転送しなければならない。先読み（プリフェッチ）が当たれば転送を隠せるが、外れたときの同期読み込みは生成を止める。

- **2025-09 · [Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts](2025-2509.21892-elastic-moe-inference-time-scalability.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  学習時と異なる活性エキスパート数でも性能が崩れないよう、多様な共活性組合せと階層的ルーター順位を学習し、単一MoEを2〜3倍の推論予算範囲へ弾性化する。

- **2025-09 · [HEAPr: Hessian-based Efficient Atomic Expert Pruning in Output Space](2025-2509.22299-heapr-atomic-expert-pruning.md)**  
  実装：[✓](https://github.com/LLIKKE/HEAPr) ・ リポジトリ内被引用：5  
  MoE エキスパートをatomic エキスパートへ分解し、出力空間の二次情報で全層を大域順位付けして剪定することで、20〜25%程度の圧縮を多くのモデルでほぼ無損失に実現する。

- **2025-04 · [Cluster-Driven Expert Pruning for Mixture-of-Experts Large Language Models](2025-2504.07807-cluster-driven-expert-pruning.md)**  
  実装：[✓](https://github.com/Fighoture/MoE_unsupervised_pruning) ・ リポジトリ内被引用：5  
  MoE内の似たエキスパートを層ごとにクラスタ化し、層横断の冗長性も見ながらクラスタ単位で枝刈り・統合して、20%圧縮時の性能低下を既存方式より抑える。

- **2025-11 · [Efficiently Editing Mixture-of-Experts Models with Compressed Experts](2025-2503.00634-efficiently-editing-mixture-of-experts-models-with-compressed-experts.md)**  
  実装：[✓](https://github.com/yifei-he/Compressed-Experts) ・ リポジトリ内被引用：4  
  混合専門家モデル（Mixture-of-Experts; MoE）は、各トークンについて多数の専門家から一部を選択して実行するため、総パラメータ数の大きさに比べて計算を抑えられる。Phi-MoEでは活性パラメータを7.45Bから4.93Bへ削減し、推論遅延を5.59秒から4.35秒へ短縮した。

- **2025-08 · [Grove MoE: Towards Efficient and Superior MoE LLMs with Adjugate Experts](2025-2508.07785-grove-moe-heterogeneous-experts.md)**  
  実装：[✓](https://github.com/inclusionAI/GroveMoE) ・ リポジトリ内被引用：4  
  専門家群ごとに小型の随伴専門家を共有して通常の上位k個ルーティングのまま計算量を動的化し、33B総パラメータ・3.14〜3.28B活性のGroveMoEを構築する。

- **2025-11 · [Route Experts by Sequence, not by Token](2025-2511.06494-seqtopk-route-by-sequence.md)**  
  実装：[✓](https://github.com/Y-Research-SBU/SeqTopK) ・ リポジトリ内被引用：3  
  系列全体で同じ総エキスパート予算を保ちながら、容易なトークンから難しいトークンへ計算を再配分し、高スパースMoEの品質を改善するSeqTopKを提案。

- **2025-05 · [Mixture of Lookup Experts](2025-2503.15798-mixture-of-lookup-experts.md)**  
  実装：[✓](https://github.com/JieShibo/MoLE) ・ リポジトリ内被引用：3  
  学習時エキスパート入力を語彙埋め込みへ固定して推論前にFFN出力を検索表化し、巨大エキスパート重みではなく小さな出力ベクトルだけをストレージから読むことでMoEのVRAMと転送遅延を削減する。

- **2025-03 · [SEAP: Sparse Expert Activation Pruning Unlocks the Brainpower of Large Language Models](2025-2503.07605-seap-sparse-expert-activation-pruning-unlocks-the-brainpower-of-large-la.md)**  
  実装：[✓](https://github.com/IAAR-Shanghai/SEAP) ・ リポジトリ内被引用：3  
  SEAPは、密な大規模言語モデルの内部でタスクごとに異なるニューロン群が強く活性化することを利用し、タスクに必要な経路を残しながら不要なニューロンを構造単位で削る圧縮手法である。

- **2025-10 · [Expert Merging in Sparse Mixture of Experts with Nash Bargaining](2025-2510.16138-namex-nash-expert-merging.md)**  
  実装：[✓](https://github.com/anh147/NAMEx) ・ リポジトリ内被引用：2  
  専門家差分をナッシュ交渉で重み付けして統合し、複素運動量で層間伝播を加速することで、言語・画像・14〜16B級MoEで既存統合を上回る。

- **2025-09 · [Ban&Pick: Enhancing Performance and Efficiency of MoE-LLMs via Smarter Routing](2025-2509.06346-ban-pick-smarter-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  重要専門家をKL影響度でPickし、層・トークン感度に応じて冗長専門家をBanする学習不要のMoE推論時ルーティング補正。

- **2025-10 · [MoE-Prism: Model and System Support for Request-Level Compute Elasticity in MoE Serving](2025-2510.19366-moe-prism-elastic-services.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  専門家を4分割してtop-k動作点を4倍に増やし、予算別バッチングと分割CUDAグラフで要求ごとの計算予算をvLLM上で効率的に実行する。

- **2025-09 · [Breaking the MoE LLM Trilemma: Dynamic Expert Clustering with Structured Compression](2025-2510.02345-dynamic-expert-clustering-structured-compression.md)**  
  実装：[✓](https://github.com/szdtzpj/Breaking_the_moe_trilemma) ・ リポジトリ内被引用：1  
  パラメータ＋活性類似度で専門家を動的再編し、共有基底＋低ランク残差、階層ルーティング、INT4残差、NVMeオフロードを共同設計するMoE構造圧縮。

- **2025-08 · [DualSparse-MoE: Coordinating Tensor/Neuron-Level Sparsity with Expert Partition and Reconstruction](2025-2508.18376-dualsparse-moe-coordinating-tensor-neuron-level-sparsity-with-expert-par.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  DualSparse-MoEはこの二種類の疎性を同時に使い、重要なニューロンの計算を残しながら、影響の小さいトークン・専門家演算を省くシステムである。原著のSGLang/H20評価では、約25%のMoE演算省略に対しMixtral・OLMoE・DeepSeekの平均精度低下は0.08〜0.28ポイントにとどまる。

- **2025-11 · [HookMoE: A learnable performance compensation strategy of Mixture-of-Experts for LLM inference acceleration](2025-6f8f63691373-hookmoe-a-learnable-performance-compensation-strategy-of-mixture-of-expe.md)**  
  実装：[✓](https://github.com/KerwinKai/HookMoE) ・ リポジトリ内被引用：0  
  MoEの活性化エキスパートを半分以下へ減らす代わりに、感度の高い1層へ小さな学習可能モジュールを挿入して表現のずれを補い、512件の較正だけで精度低下の大半を回復させる事後補償の枠組み。

- **2025-11 · [AnyExperts: On-Demand Expert Allocation for Multimodal Language Models with Mixture of Expert](2025-2511.18314-anyexperts-on-demand-expert-allocation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  トークン重要度から実専門家と仮想専門家の可変スロットを割り当て、固定Top-Kより細粒度にマルチモーダルMoEの計算予算を配分する。

- **2025-10 · [SliceMoE: Routing Embedding Slices Instead of Tokens for Fine-Grained and Balanced Transformer Scaling](2025-2510.04286-slicemoe-routing-embedding-slices-instead-of-tokens-for-fine-grained-and.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  トークンの隠れ状態ベクトルを連続したS個のスライスへ分割して共有MLPルーターで個別にTop-kエキスパートへルーティングし、スライス容量損失と融合バッチGEMMカーネルによりMoEの負荷均一性・PPL・推論速度を同時に改善する手法。

- **2025-10 · [GatePro: Parameter-Free Expert Selection Optimization for Mixture-of-Experts Models](2025-2510.13079-gatepro-parameter-free-expert-selection.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ゲート重みが最も似る専門家同士をトークンごとに局所競争させ、追加パラメータなしで冗長な同時活性化を抑えて専門家多様性とモデル品質を改善する。

- **2025-09 · [MoE-PHDS: One MoE checkpoint for flexible runtime sparsity](2025-2509.23012-moe-phds-flexible-runtime-sparsity.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  複数top-kを混ぜたSFTと低kアンカーにより、一つのMoEチェックポイントを複数の実行時疎性へ対応させ、SLA・エネルギー要求に応じてkを直接切り替える。

- **2025-09 · [FURINA: Free from Unmergeable Router via LINear Aggregation of mixed experts](2025-2509.14900-furina-router-free-linear-expert-aggregation.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  離散ルータを出力ノルムによる自己ルーティングへ置換し、学習時はMoE-LoRAの容量を使いながら推論前に全エキスパートを単一LoRA・基盤重みへ完全統合する方式。

- **2025-09 · [Faster, Smaller, and Smarter: Task-Aware Expert Merging for Online MoE Inference](2025-2509.19781-task-aware-expert-merging-online.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  タスクタグなしのオンラインMoEでタスク分布を文脈に連続な専門家統合重みを木構造ニューラルバンディットで探索し、単一統合専門家により推論時間とメモリを削減する。

- **2025-09 · [Dynamic Experts Search: Enhancing Reasoning in Mixture-of-Experts LLMs at Test Time](2025-2509.22572-dynamic-experts-search.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MoEの活性化エキスパート数をTTSの探索軸に加え、推論軌跡ごとに構成を継承して同程度の計算量で推論多様性と正解率を高める。

- **2025-07 · [Accelerating Dense LLMs via L0-regularized Mixture-of-Experts](2026-2609.21672-accelerating-dense-llms-via-l0-regularized-mixture-of-experts.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  既存の密な大規模言語モデル（LLM）を高速化するには、量子化・枝刈り・知識蒸留が使われるが、強い圧縮では能力低下が生じやすい。MMLU、GSM8K、HumanEval、BBHの4課題平均はほぼ維持され、推論速度は2.0〜2.5倍となる。

- **2025-02 · [DSMoE: Matrix-Partitioned Experts with Dynamic Routing for Computation-Efficient Dense LLMs](2025-2502.12455-dsmoe-matrix-partitioned-experts-with-dynamic-routing-for-computation-ef.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  事前学習済み密モデルのFFN行列を分割してエキスパート化し、入力に応じて活性化するエキスパート数を動的に変えることで、知識を削除せずに計算量を削減する手法の研究。

### 3年前（2024-01〜2024-12）

- **2024-02 · [Not All Experts are Equal: Efficient Expert Pruning and Skipping for Mixture-of-Experts Large Language Models](2024-2402.14800-not-all-experts-are-equal-efficient-expert-pruning-and-skipping-for-mixture-of-e.md)**  
  実装：[✓](https://github.com/Lucky-Lance/Expert_Sparsity) ・ リポジトリ内被引用：151  
  本研究は、学習済みモデルを大規模に再学習せず、①各層の出力をできるだけ保つ専門家の集合を探索して重みを恒久的に削除する事後専門家枝刈り、②実行時にルータが選んだ2専門家のうち寄与の小さい第2専門家だけをトークン単位で省く動的専門家省略を組み合わせる。

- **2024-10 · [MoE-Pruner: Pruning Mixture-of-Experts Large Language Model using the Hints from Its Router](2024-2410.12013-moe-pruner-router-hints.md)**  
  実装：✓ ・ リポジトリ内被引用：59  
  重み・入力活性・ルータ重みを組み合わせたMoE専用重要度でエキスパート 重みをone-shot枝刈りし、エキスパート-wise蒸留で50%疎性でも元性能の約99%まで回復する。

- **2024-07 · [Efficient Expert Pruning for Sparse Mixture-of-Experts Language Models: Enhancing Performance and Reducing Inference Costs](2024-2407.00945-efficient-expert-pruning-for-sparse-mixture-of-experts-language-models-e.md)**  
  実装：[✓](https://github.com/imagination-research/EEP) ・ リポジトリ内被引用：47  
  効率的専門家枝刈り（Efficient 専門家 枝刈り、EEP）は、疎な混合専門家（Sparse Mixture of エキスパート、SMoE）言語モデルを推論用途へ圧縮する研究である。

- **2024-11 · [MoE-I²: Compressing Mixture of Experts Models through Inter-Expert Pruning and Intra-Expert Low-Rank Decomposition](2024-2411.01016-moe-i2-compressing-mixture-of-experts-models-through-inter-expert-pruning-and-intra-expert-low-rank-decomposition.md)**  
  実装：[✓](https://github.com/xiaochengsky/MoEI-2) ・ リポジトリ内被引用：43  
  MoEの冗長性を「専門家どうし」と「専門家内部」の二段階で削る。層ごとの感度に応じて削除数を変え、遺伝探索（Genetic Search）とブロック横断探索で削除専門家を選んだ後、残存専門家へ重要度に応じた低ランク分解を適用する。

- **2024-10 · [Retraining-Free Merging of Sparse MoE via Hierarchical Clustering](2024-2410.08589-hc-smoe-retraining-free-merging.md)**  
  実装：[✓](https://github.com/wazenmai/HC-SMoE) ・ リポジトリ内被引用：36  
  専門家の平均出力を用いる階層的クラスタリングと頻度重み付き統合により、再学習なしでQwen/Mixtralの専門家を最大50%削減しつつ比較手法より高い性能保持を示す。

- **2024-01 · [MoE-LLaVA: Mixture of Experts for Large Vision-Language Models](2024-2401.15947-moe-llava-mixture-of-experts-for-large-vision-language-models.md)**  
  実装：[✓](https://github.com/PKU-YuanGroup/MoE-LLaVA) ・ リポジトリ内被引用：36  
  混合専門家（mixture of エキスパート、MoE）は、複数の専門家を持ちながらトークンごとに少数だけ活性化することで、総パラメータ数と一度の計算に使うパラメータ数を切り離せる。

- **2024-10 · [ExpertFlow: Efficient Mixture-of-Experts Inference via Predictive Expert Caching and Token Scheduling](2024-2410.17954-expertflow-efficient-mixture-of-experts-inference-via-predictive-expert-caching-.md)**  
  実装：✓ ・ リポジトリ内被引用：34  
  一方、GPUメモリに置く重みの総量は大きく、単一GPUでは容量不足になりやすい。使わない専門家をCPU主記憶に退避し、必要なものだけGPUへ移す方式は容量問題を緩和するが、どの専門家が選ばれるかは入力トークンと各層のルータに依存する。

- **2024-06 · [AdaMoE: Token-Adaptive Routing with Null Experts for Mixture-of-Experts Language Models](2024-2406.13233-adamoe-token-adaptive-routing-with-null-experts-for-mixture-of-experts-language-.md)**  
  実装：[✓](https://github.com/CengZihao/AdaMoE) ・ リポジトリ内被引用：29  
  単純なトークンにも固定のk個を実行すると計算が余り、逆に難しいトークンへ多く割り当てる自由度がなくなる。原著は既存のMixtral-8x7Bを微調整した6課題で、通常の上位2専門家選択の平均実行数2.00に対し、AdaMoEの設定m=8、k=3では1.66へ低下し、浮動小数点演算量（FLOPs）が平均15.21%減ったと報告する。

- **2024-10 · [MoE++: Accelerating Mixture-of-Experts Methods with Zero-Computation Experts](2024-2410.07348-moe-accelerating-mixture-of-experts-methods-with-zero-computation-experts.md)**  
  実装：[✓](https://github.com/SkyworkAI/MoE-plus-plus) ・ リポジトリ内被引用：28  
  さらに前の層で選ばれた経路をルータ得点に反映する経路認識ルータと、FFNと軽量専門家へ異なる容量を割り当てる負荷均衡を導入する。例えば1B規模・100B学習トークン・τ=0.75では、通常MoEの専門家順伝播610.9ミリ秒に対しMoE++は500.3ミリ秒で、処理能力は22.1%向上した。

- **2024-09 · [STUN: Structured-Then-Unstructured Pruning for Scalable MoE Pruning](2024-2409.06211-stun-structured-then-unstructured-pruning-for-scalable-moe-pruning.md)**  
  実装：[✓](https://github.com/thnkinbtfly/STUN) ・ リポジトリ内被引用：26  
  重みを個別にゼロ化する非構造化枝刈り（unstructured 枝刈り）は高い自由度を持つが、強く削ると数学的な文章生成能力が急落し、不規則なゼロ配置はGPUの実行時間削減にも直結しない。原著のACL 2025版では、Snowflake Arcticを40%疎化したとき、数学文章題GSM8Kの正解率は未圧縮70.74から70.28となった。

- **2024-07 · [Diversifying the Expert Knowledge for Task-Agnostic Pruning in Sparse Mixture-of-Experts](2024-2407.09590-task-agnostic-expert-pruning.md)**  
  実装：✓ ・ リポジトリ内被引用：25  
  共有入力上の専門家知識類似度で冗長専門家をグループ化し、専門家とルータを同時統合することで、タスク非依存にMoEのメモリと推論時間を削減する。

- **2024-03 · [Harder Tasks Need More Experts: Dynamic Routing in MoE Models](2024-2403.07652-harder-tasks-need-more-experts-dynamic-routing-in-moe-models.md)**  
  実装：[✓](https://github.com/ZhenweiAn/Dynamic_MoE) ・ リポジトリ内被引用：24  
  多くの方式では、ルータが計算した専門家の確率上位K個を固定的に選ぶ。24層・16専門家/層のLLaMA型モデルをRedPajama 100Bトークンで訓練した評価では、Top-2方式の5課題平均41.6に対し、動的方式は42.3を達成した。

- **2024-02 · [XMoE: Sparse Models with Fine-grained and Adaptive Expert Selection](2024-2403.18926-xmoe-sparse-models-with-fine-grained-and-adaptive-expert-selection.md)**  
  実装：[✓](https://github.com/ysngki/XMoE) ・ リポジトリ内被引用：20  
  XMoEは、混合専門家モデル（Mixture-of-Experts、MoE）の計算を、専門家を細かく分割することとトークンごとに選ぶ専門家数を変えることで適応的に配分する手法である。

- **2024-05 · [Dynamic Mixture of Experts: An Auto-Tuning Approach for Efficient Transformer Models](2024-2405.14297-dynamic-mixture-of-experts-an-auto-tuning-approach-for-efficient-transfo.md)**  
  実装：[✓](https://github.com/LINs-lab/DynMoE) ・ リポジトリ内被引用：19  
  DynMoE（動的 Mixture of エキスパート）は、混合専門家モデル（Mixture of エキスパート、MoE）を構成するときに通常手作業で指定する二つの数、すなわち各層に置く専門家の総数Kと、各トークンが使う専門家数kを、学習の過程で調整する方式である。

- **2024-08 · [Harder Task Needs More Experts: Dynamic Routing in MoE Models](unknown-7f27cb4187bc-harder-task-needs-more-experts-dynamic-routing-in-moe-models.md)**  
  実装：[✓](https://github.com/ZhenweiAn/Dynamic_MoE) ・ リポジトリ内被引用：18  
  HuangらのACL 2024論文は、ルータの専門家確率を高い順に累積し、閾値を超えた時点で専門家の追加を止める動的ルーティング（動的 ルーティング）を提案する。

- **2024-07 · [Mixture of A Million Experts](2024-2407.04153-mixture-of-a-million-experts.md)**  
  実装：✓ ・ リポジトリ内被引用：18  
  混合専門家（Mixture of エキスパート、MoE）は多数の専門家のうち一部だけを活性化することで、総パラメータ容量と各トークンの計算を分離する。

- **2024-03 · [Outrageously Fast LLMs: Faster Inference and Fine-Tuning with Moefication and LoRA](2024-cdf8e588e197-outrageously-fast-llms-faster-inference-and-fine-tuning-with-moefication.md)**  
  実装：[✓](https://github.com/chiyotsai/MoEfication-with-LoRA) ・ リポジトリ内被引用：0  
  重要な結果は、モデル規模によって高速化の符号が逆転することである。著者の表4では、単一の画像処理用計算機ではなく、エヌビディアのRTX 3090で測った相対推論時間が、小型のT5-smallでは元の135.1%、T5-baseでは101.4%、T5-largeでは88.9%、T5-3Bでは71.1%となった。

### 4年前（2023-01〜2023-12）

- **2023-10 · [Merge, Then Compress: Demystify Efficient SMoE with Hints from Its Routing Policy](2023-2310.01334-merge-then-compress-demystify-efficient-smoe-with-hints-from-its-routing-policy.md)**  
  実装：[✓](https://github.com/UNITES-Lab/MC-SMoE) ・ リポジトリ内被引用：91  
  MC-SMoEはルータ履歴で似た専門家を代表へ統合し、統合重みを低ランク成分と疎な残差へ圧縮して、専門家数とメモリ使用量を減らす。

- **2023-07 · [Memory-efficient NLLB-200: Language-specific Expert Pruning of a Massively Multilingual Machine Translation Model](2022-2212.09811-nllb-language-specific-expert-pruning.md)**  
  実装：[✓](https://github.com/naver/nllb-pruning) ・ リポジトリ内被引用：24  
  翻訳時ゲート統計で言語別に重要な専門家を選び、NLLB-200の専門家を最大80%枝刈りして単一32GB GPU推論を可能にする方式。

- **2023-03 · [Sparse MoE as the New Dropout: Scaling Dense and Self-Slimmable Transformers](2023-2303.01610-smoe-dropout-self-slimmable.md)**  
  実装：[✓](https://github.com/VITA-Group/Random-MoE-as-Dropout) ・ リポジトリ内被引用：15  
  固定ランダム経路選択器と学習中の活性エキスパート数漸増により、1回の事前学習から推論資源に応じて容量を可変化できる自己スリム化SMoEを作る。

- **2023-06 · [Soft Merging of Experts with Adaptive Routing](2023-2306.03745-smear-soft-merging-adaptive-routing.md)**  
  実装：[✓](https://github.com/r-three/smear) ・ リポジトリ内被引用：14  
  経路選択確率でエキスパート重みを入力ごとに合成して離散選択を消し、標準的な誤差逆伝播のまま適応的な専門化と単一エキスパート相当の活性計算を両立する。

- **2023-10 · [Merging Experts into One: Improving Computational Efficiency of Mixture of Experts](2023-2310.09832-merging-experts-into-one-improving-computational-efficiency-of-mixture-o.md)**  
  実装：[✓](https://github.com/Shwai-He/MEO) ・ リポジトリ内被引用：12  
  混合専門家（Mixture of エキスパート; MoE）モデルは、入力ごとに一部の専門家だけを選んで計算することで、全パラメータを常に実行する密モデルより計算費用を抑える。

### 5年前（2022-01〜2022-12）

- **2022-01 · [DeepSpeed-MoE: Advancing Mixture-of-Experts Inference and Training to Power Next-Generation AI Scale](2022-2201.05596-deepspeed-moe-inference-compression.md)**  
  実装：[✓](https://github.com/microsoft/DeepSpeed) ・ リポジトリ内被引用：184  
  PR-MoE/MoSでMoEサイズを最大3.7倍縮小し、多次元並列・通信・融合カーネルを統合してPyTorch比最大7.3倍、同等品質dense比最大4.5倍高速な推論を実現。

- **2022-02 · [Mixture-of-Experts with Expert Choice Routing](2022-2202.09368-expert-choice-routing.md)**  
  実装：✓ ・ リポジトリ内被引用：110  
  専門家側が固定容量ぶんの上位トークンを選ぶことで完全な負荷均衡とトークンごとの可変計算量を同時に実現するMoEルーティング。

- **2022-06 · [Task-Specific Expert Pruning for Sparse Mixture-of-Experts](2022-2206.00277-task-specific-expert-pruning.md)**  
  実装：✓ ・ リポジトリ内被引用：59  
  下流タスク微調整中のゲート寄与から専門家を段階的に1つまで削り、混合専門家事前学習の利得をほぼ保った密モデルへ変換する方式。

- **2022-05 · [MoEfication: Transformer Feed-forward Layers are Mixtures of Experts](2021-2110.01786-moefication.md)**  
  実装：[✓](https://github.com/thunlp/MoEfication) ・ リポジトリ内被引用：48  
  密なTransformerのフィードフォワード層を共活性化するニューロン単位で専門家化し、入力ごとに一部だけを実行する疎推論方式。

- **2022-01 · [One Student Knows All Experts Know: From Sparse to Dense](2022-2201.10890-one-student-knows-all-experts-know-from-sparse-to-dense.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  事前学習済みMoEの専門家FFNを上位K抽出またはSVDで単一の密モデルへ統合し、MoE教師による蒸留で補正するOneSを提案。NLPでMoE利得88.2%を保持し、TPU v3-8上でWideNet比3.7倍の推論高速化を示す。

### 6年前（2021-01〜2021-12）

- **2021-12 · [GLaM: Efficient Scaling of Language Models with Mixture-of-Experts](2021-2112.06905-glam-efficient-scaling-of-language-models-with-mixture-of-experts.md)**  
  実装：✓ ・ リポジトリ内被引用：108  
  総パラメータ数と一トークンで実際に使用するパラメータ数を分離することで、巨大な容量を持ちながら密なモデルほどの計算を必要としない。最大構成GLaM（64B/64E）は総1.2兆パラメータを持つが、トークン当たり活性化するのは約96.6B、全体の約8%である。
<!-- survey:auto:end -->
