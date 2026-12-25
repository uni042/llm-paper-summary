# KV Cache Offload / Recomputation

local GPU HBMに収まらないKV cacheを**CPU DRAM・別GPUのHBM・storageなどへ置く、KVを使うattention計算をdataの近くへ移す、またはKVを運ぶ代わりに一部をGPUで作り直す**研究をまとめる。

`KV Cache Optimization / Compression` が「どのKVを残すか・どれだけ小さくするか」を主に扱うのに対し、この系統は**KVをlocal HBM以外へ置いたとき、どこから読み、どこでattentionを計算し、転送と再計算をどう使い分けるか**が中心課題である。

weightやexpert全般を含む汎用memory hierarchyは `Offload / Hierarchical Memory` に残し、KV cache固有の配置・attention実行場所・再計算を主題とする論文はこちらへ分類する。

## 主な技術の分岐

- **KVのある場所でattentionする:** FastDecode / NEO / APEXはKVがあるCPUへattentionを寄せ、InstAttentionは同じ発想を計算機能付きSSDまで進める。
- **CPU attentionを前倒ししてGPU待ちを隠す:** ScoutAttentionは次layerのCPU attentionを予測queryで早く開始する。
- **KV転送の一部を再計算へ置き換える:** KVPR / CAPTUREは小さいactivationからGPUでKVを作り直す。
- **別GPUの空きHBMを借りる:** Aquaは別GPUの余剰HBMを高速な退避先として使う。
- **使う直前にCPUからGPUへ先読みする:** Pieはlayer順、SpeCacheは次tokenのattention予測を使ってKV転送を計算と重ねる。
- **CPU上のKVを検索する:** RetroInfer / ParisKVは全KVを戻さず必要subsetだけを選択する。
- **SSDへのI/O制御をGPUへ移す:** TuttiはI/O request発行・管理をGPU側へ寄せる。
- **複数SSDの帯域を束ねる:** Swarmは同時参照KVを複数SSDへ分散する。
- **attention sparsityと3階層storageを協調させる:** KVDriveはHBM/DRAM/SSDの配置とselection/fetch/computeをpipeline化する。

実行場所やmemory tierは異なるが、共通して**KVをlocal GPU HBMだけへ固定すると容量や転送帯域が限界になる問題を避ける、またはその限界を定量化する**研究として扱う。

<!-- survey:auto:start -->
## 自動生成の論文一覧（161本）

[この系統だけ検索](https://uni042.github.io/llm-paper-summary/inference/10-kv-cache-offload-recomputation/)

分類は相互排他的。直近12か月は公開年月ベース（現在は **2026-01〜2026-12**）。直近12か月でリポジトリ内被引用が1件以上ある論文は注目枠へ分離し、それ以前は現在月から12か月単位の「2年前」「3年前」…に分け、各区分内を引用数順に並べる。「リポジトリ内被引用」は収録済み別論文の一次資料の参考文献欄を構造化した `references` から、同一リポジトリ内論文への参照を数える。
「実装」は論文メタデータで明示されたコード／実装情報のみを表示し、未確認は `—` とする。

### 注目：直近12か月・リポジトリ内で被引用（2026-01〜2026-12）

- **2026-08 · [HiSparse: Scaling Sparse-Attention Decoding with Hierarchical KV Cache Management](2026-2608.07009-hisparse-hierarchical-kv-sparse-attention.md)**  
  実装：[✓](https://github.com/sgl-project/sglang) ・ リポジトリ内被引用：24  
  疎注意が実際に読むtop-k KVだけを固定サイズHBMキャッシュへ置き、全履歴はホストDRAMに保持してLRU・融合CUDA取得・共有選択の正確な先読みで補うことで、出力を変えず長文デコードのHBM容量壁を外す方式。

- **2026-08 · [Cross-Model KV Cache Transfer in LLM Families: A Closed-Form Linear Mapping for Prefill Reuse](2026-2608.03893-cross-model-kv-cache-transfer.md)**  
  実装：✓ ・ リポジトリ内被引用：22  
  大小モデル間でKVを内容空間のヘッド単位線形写像へ変換し、受信モデルの長文再プリフィルを省く方式。対応層を選びRoPEを付け直して形状差による誤差を抑える。

- **2026-05 · [Tutti: Making SSD-Backed KV Cache Practical for Long-Context LLM Serving](2026-2605.03375-tutti-making-ssd-backed-kv-cache-practical-for-long-context-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：22  
  長い入力文脈や過去の会話を再利用する大規模言語モデル（LLM）の配信では、過去の入力を処理した際の鍵・値キャッシュ（KVキャッシュ）を保存しておけば、同じ接頭辞を再計算せずに済む。提案するのは、KVブロックに対応するGPU向けオブジェクト、GPUから非同期で要求を発行・完了確認する待ち行列、推論カーネルの実行余裕に応じて読み書きを配置する制御の三つである。

- **2026-02 · [DualPath: Breaking the Storage Bandwidth Bottleneck in Agentic LLM Inference](2026-2602.21548-dualpath-storage-bandwidth-agentic-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：22  
  プリフィル側だけに集中していたKVキャッシュのストレージ読出しをデコード側NICにも分散し、RDMA転送と負荷認識スケジューリングでエージェント型LLM推論のストレージ帯域ボトルネックを緩和する。

- **2026-07 · [No Buffer, No Bottleneck: Efficient Zero-Copy KV Cache Offloading for Long-Context LLMs](2026-osdi26-directkv-no-buffer-no-bottleneck-efficient-zero-copy-kv-cache-offloading-for-long-context-llms.md)**  
  実装：[✓](https://github.com/shutianluo/DirectKV) ・ リポジトリ内被引用：14  
  注意機構の計算を毎回最初からやり直さずに済む反面、数万トークンの文脈と複数の同時要求を抱えるとGPUの高帯域メモリ（HBM）を圧迫する。既存のオフロード方式と比べ、CPU–GPU間の転送量を最大50%減らし、GPUメモリ使用量を43%削減し、端点の性能を最大1.2倍改善した。

- **2026-07 · [Learning Agent Execution for KV-Cache Management in Agentic Serving](2026-2608.14624-cachescout.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  CacheScoutはエージェント遷移をオンライン学習し、次に呼ばれそうな固定プレフィックスKVをGPUへ残し、空き時間に先読みして再プリフィルと追い出しを減らす方式。

- **2026-04 · [TokenDance: Scaling Multi-Agent LLM Serving via Collective KV Cache Sharing](2026-2604.03143-tokendance-collective-kv-sharing-multi-agent.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  全収集型マルチエージェントの共有文脈をラウンド単位で一括再利用し、兄弟KVキャッシュを1本のマスターと疎な差分だけで保存する。A100実機で同時エージェント数をvLLM比最大2.7倍、KV保存量を最大17.5倍圧縮する。

- **2026-05 · [SplitZip: Ultra Fast Lossless KV Compression for Disaggregated LLM Serving](2026-2605.01708-splitzip-lossless-kv-compression.md)**  
  実装：[✓](https://github.com/Intelligent-Microsystems-Lab/SplitZip) ・ リポジトリ内被引用：11  
  BF16の指数が少数値へ集中する性質を使い、頻出指数を4ビット化し例外だけ位置付きで別保存することで、KVキャッシュを無損失かつGPU上で高速圧縮し、分離LLM配信の転送待ちを削減する方式。

- **2026-04 · [KV Packet: Recomputation-Free Context-Independent KV Caching for LLMs](2026-2604.13226-kv-packet-recomputation-free-context-independent-kv-caching-for-llms.md)**  
  実装：[✓](https://github.com/ChuangtaoChen-TUM/KVPacket) ・ リポジトリ内被引用：11  
  KV Packetは、検索拡張生成（Retrieval-Augmented Generation; RAG）で同じ文書が異なる問い合わせや異なる文書順序で繰り返し現れる状況に向けた、鍵・値キャッシュ（Key–Value Cache; KVキャッシュ）の再利用方式である。

- **2026-01 · [SuperInfer: SLO-Aware Rotary Scheduling and Memory Management for LLM Inference on Superchips](2026-2601.20309-superinfer-slo-aware-rotary-scheduling-and-memory-management-for-llm-inference-on-superchips.md)**  
  実装：[✓](https://github.com/Supercomputing-System-AI-Lab/SuperInfer) ・ リポジトリ内被引用：11  
  SuperInferはTTFT/TBTのSLO遅れを監視し、要求KVをGH200のHBMとCPU DRAM間で入れ替え、KVブロックを集約転送してヘッドオブライン待ちとC2C帯域浪費を抑える方式。

- **2026-05 · [SYMPHONY: Enabling Compute-Memory Disaggregation in LLM Serving Systems](2026-0fd53670e945-symphony-enabling-compute-memory-disaggregation-in-llm-serving-systems.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  将来要求の助言信号でKVキャッシュを事前移動し、層優先度と協調HBM管理で不確実性を吸収して計算・メモリ分離を低遅延化する。

- **2026-09 · [HBFlex: A Flexible Memory System for Bridging Fine-Grained LLM States and Coarse-Grained HBF Parallel Execution](2026-2609.18675-hbflex.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  全HBF構成でKV配置・書戻し・寿命認識GCを共同最適化し、FlashAccel比最大1.58倍、H3比最大3.30倍の平均スループット向上。

- **2026-09 · [CacheBridge: Efficient Cross-Model KV Cache Transfer](2026-2609.00891-cachebridge.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  CacheBridgeは出典モデルのKVを受信モデルのヘッド局所表現へ線形変換し、注意感度で係数を学習・GPU融合して、モデル切替時の再プリフィル計算と変換器容量を減らす方式。

- **2026-05 · [VeriCache: Turning Lossy KV Cache into Lossless LLM Inference](2026-2605.17613-vericache-lossless-kv-compression.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  VeriCacheは圧縮KVで候補を生成し、完全KVをCPU／共有ストアから読み込んで最初の不一致を検証・訂正し、品質を保ったまま復元帯域とGPU計算を要求間で重ねる方式。

- **2026-07 · [LinearKV: One Cached State Suffices for Position-Independent Caching in Hybrid LLMs](2026-2608.11231-linearkv-position-independent-caching-hybrid-llms.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  ハイブリッドLLMの位置非依存キャッシュで、複数の再帰状態を厳密合成せず単一チャンク状態から再計算する方式。Mamba-2ではEPIC併用時の完全プリフィル比品質を46.6%から86.8%へ改善し、合成処理の追加遅延も避ける。

- **2026-05 · [KVDrive: A Holistic Multi-Tier KV Cache Management System for Long-Context LLM Inference](2026-2605.18071-kvdrive-holistic-multi-tier-kv-cache-management.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  KVDriveは、自己回帰生成中に蓄積される鍵・値キャッシュ（KVキャッシュ）をGPUの高帯域メモリ（HBM）だけでなく、CPU主記憶（DRAM）と不揮発性記憶装置（SSD）へ分散配置する推論基盤である。疎性を強くするだけでは回答精度が落ちるため、重要KVをどれだけ再利用するか、取得待ちをどの計算と重ねるか、SSDから何を読むかを共同設計する必要がある。

- **2026-03 · [InfoFlow KV: Information-Flow-Aware KV Recomputation for Long Context](2026-2603.05353-infoflow-kv-information-flow-aware-kv-recomputation-for-long-context.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  InfoFlow KVは、文書単位で事前計算したキー・バリュー（Key-Value; KV）キャッシュを再利用する長文脈の検索拡張生成（Retrieval-Augmented Generation; RAG）で、問い合わせから文脈への注意質量を使って再計算すべきトークンを選ぶ。

- **2026-02 · [ParisKV: Fast and Drift-Robust KV-Cache Retrieval for Long-Context LLMs](2026-2602.07721-pariskv-fast-drift-robust-kv-cache-retrieval.md)**  
  実装：[✓](https://github.com/amy-77/ParisKV) ・ リポジトリ内被引用：8  
  長文脈の大規模言語モデル（LLM）では、生成が進むほど過去の鍵・値（KV）キャッシュが長くなり、全ての過去KVを毎ステップ読み込む注意計算が帯域と容量を圧迫する。過去KVの大部分をCPU主記憶へ退避し、現在の問い合わせに重要な上位k件だけを読み込めば、GPUの高帯域メモリを節約できる。

- **2026-02 · [Efficient Remote KV Cache Reuse with GPU-native Video Codec](2026-2602.09725-kvfetcher-gpu-native-media-asic.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  KVFetcherは遠隔KVの取得・展開・逆量子化をGPU近傍メディアASICで処理し、推論GPUとの資源競合を分離してネットワーク転送と復元待ちを減らす方式。

- **2026-01 · [Sutradhara: An Intelligent Orchestrator-Engine Co-design for Tool-based Agentic Inference](2026-2601.12967-sutradhara-an-intelligent-orchestrator-engine-co-design-for-tool-based-a.md)**  
  実装：[✓](https://github.com/microsoft/sutradhara) ・ リポジトリ内被引用：8  
  Sutradharaは、ツール利用型エージェントの性能問題を「LLM推論エンジン単体の高速化」ではなく、エージェントを制御するオーケストレータと推論エンジンの協調設計として扱う。著者らが6,000件の生産相当エージェント要求を分析すると、ツール実行はFTRの中央値で約32%、90パーセンタイルで61%、99パーセンタイルで85%を占める。

- **2026-06 · [SAC: Disaggregated KV Cache System for Sparse Attention LLMs with CXL](2026-2606.19746-sac-sparse-attention-cxl-disaggregated-kv.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  疎注意で実際に使うtop-k KVだけをCXL共有メモリから層ごとに直接読み込み、RDMAの接頭辞全量転送とローカルKV常駐をなくして長文高並行デコードを高速化する。

- **2026-04 · [HybridGen: Efficient LLM Generative Inference via CPU-GPU Hybrid Computing](2026-2604.18529-hybridgen-efficient-llm-generative-inference-via-cpu-gpu-hybrid-computing.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  HybridGenはKVをCPU/GPUへ分けて各側で注意を計算しGPUで正規化し、次層CPU計算・PCIe転送・GPU計算も重ねて長文デコードの転送／CPU律速を減らす方式。

- **2026-02 · [ForesightKV: Optimizing KV Cache Eviction for Reasoning Models by Learning Long-Term Contribution](2026-2602.03203-foresightkv-long-term-contribution-eviction.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  ForesightKVは将来の注意履歴から数百〜数千トークン後に参照されるKVを教師化し、軽量評価器で長期寄与を予測して追い出し、早すぎる削除を減らす方式。

- **2026-09 · [SPLASH: Co-Designing Sparse Attention with High-Bandwidth Flash for Efficient Long-Context Inference](2026-2609.23816-splash-high-bandwidth-flash-long-context.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  長文脈LLMでは、復号のたびに過去のキー・値（KV）キャッシュを読み直すため、文脈長と同時要求数の増加に伴って容量と帯域の双方が問題になる。CPU DRAM、CXL、SSDへ退避すれば容量は増えるが、HBMとの大きな帯域差が復号を律速する。

- **2026-05 · [Not All Tokens Are Worth Caching: Learning Semantic-Aware Eviction for LLM Prefix Caches](2026-2605.18825-saecache-semantic-aware-prefix-eviction.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  接頭辞ブロックを再利用様式とトークン種別で複数キューへ分け、追い出し後の再参照を使って優先度をオンライン学習し、異質な会話負荷でKV再利用率を高める。

- **2026-04 · [CacheFlow: Efficient LLM Serving with 3D-Parallel KV Cache Restoration](2026-2604.25080-cacheflow.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  CacheFlowは退避接頭辞KVをトークン・層・GPU方向に分割し、一部を再計算し残りをI/O復元して同時進行させ、復元待ちを減らす3次元スケジューラ。

- **2026-02 · [Agent Memory Below the Prompt: Persistent Q4 KV Cache for Multi-Agent LLM Inference on Edge Devices](2026-2603.04428-persistent-q4-agent-kv-cache.md)**  
  実装：[✓](https://github.com/yshk-mxim/agent-memory) ・ リポジトリ内被引用：6  
  複数エージェントのKVをQ4ブロックとしてSSDへ永続化し、再プリフィルせず注意機構へ直接復元することで、固定KV容量あたり約4倍の文脈を保持し先頭トークン遅延を最大136倍短縮する。

- **2026-09 · [EfficientAgent: What Makes KV Cache Offloading Work for Concurrent Agents?](2026-2609.33762-efficientagent-what-makes-kv-cache-offloading-work-for-concurrent-agents.md)**  
  実装：[✓](https://github.com/KunmingSHAO/efficientagent_release) ・ リポジトリ内被引用：5  
  個々の鍵・値を主記憶から再読込する費用が再計算より安くても、再利用時までキャッシュに残っていなければ高速化は実現しない。一方、高い演算能力を持つH800では退避・再読込が一貫して不利であり、容量を増やせば必ず得になるわけではない。

- **2026-07 · [DualDecoder: Accelerate Long Context LLM Inference by Predictive Prefetch](2026-2607.26475-dualdecoder-predictive-prefetch.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  DualDecoderは投機トークンから次の疎KV位置を予測し、層計算より先にCPUから必要KVを転送する。GPUには現在・次層の二層だけを保持し補助状態の容量を減らす方式。

- **2026-03 · [Swarm: Co-Activation Aware KVCache Offloading Across Multiple SSDs](2026-2603.17803-swarm-co-activation-aware-kvcache-offloading-across-multiple-ssds.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  Swarmは、長文脈の大規模言語モデル推論で鍵・値キャッシュ（KV キャッシュ）を大容量のSSDへ退避するとき、SSDの入出力帯域が注意計算を待たせる問題に取り組む。

- **2026-03 · [ScoutAttention: Efficient KV Cache Offloading via Layer-Ahead CPU Pre-computation for LLM Inference](2026-2603.27138-scoutattention-efficient-kv-cache-offloading-layer-ahead-cpu-precomputation.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  ScoutAttentionはGPUにない重要KVの注意をCPUで計算し、次層のCPU注意を一層先に開始して、KV転送とCPU計算をGPU層処理へ重ねる方式。

- **2026-02 · [KEEP: A KV-Cache-Centric Memory Management System for Efficient Embodied Planning](2026-2602.23592-keep-kv-cache-centric-embodied-memory.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  KEEPは更新頻度で具身記憶を群分けし、文脈依存の重要度伝播で必要KVだけを再計算し、層をまたぐ先読みでCPU→GPU読込み待ちを減らす方式。

- **2026-04 · [ForkKV: Scaling Multi-LoRA Agent Serving via Copy-on-Write Disaggregated KV Cache](2026-2604.06370-forkkv-copy-on-write-disaggregated-kv-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  LoRA由来KVを共有基底キャッシュと低ランク残差キャッシュへ分け、コピーオンライト型DualRadixTreeとSRAM内ResidualAttentionで共有文脈のKV重複を減らすマルチエージェント配信方式。

- **2026-10 · [Gandalf: Flash Shall Not Die! Increasing Flash Storage Lifetime for KV Cache Offloading in LLM Serving](2026-2610.30791-gandalf-flash-shall-not-die-increasing-flash-storage-lifetime-for-kv-cac.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  KVキャッシュのSSDオフロードで、注意の種類を将来再利用の代理指標として線形注意状態をDRAMへ、全注意KVをSSDへ振り分け、再計算利益と書き込み・追い出し費用を比べる容量対応ゲートで書き込みを絞り、ヒット率を保ったままSSD寿命を平均7.3倍へ延ばす手法。

- **2026-08 · [OasisKV: Scaling In-Decode KV Cache Beyond HBM with Lookahead Sparse Prefetching](2026-2608.08097-oasiskv-lookahead-sparse-prefetching.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  OasisKVは投機トークンと圧縮キー要約で次に必要なKVブロックを予測し、GPUへ疎な作業集合だけを非同期先読みして、CPU／遠隔メモリ転送とHBM容量を抑える方式。

- **2026-08 · [Heterogeneous LLM Serving with General-Purpose Processing-Near-Memory for Retrieval-Based Sparse Attention](2026-2608.03555-karat-pnm-retrieval-sparse-attention.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  KARATはKVと索引をLPDDR搭載の汎用処理近傍メモリへ移し、GPUを重み計算へ専念させ、検索型疎注意をマイクロバッチ化して大容量KVの転送とGPU容量制約を減らす方式。

- **2026-07 · [A CXL Memory Rack for Multi-Turn LLM Serving](2026-2607.18141-hymcache-cxl-hybrid-memory-kv-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  HyMCacheはCXL背後の小容量DRAMと大容量SSDを一体化し、接頭辞KVをリクエスト単位でDRAMへ先読み、読出しを優先してSSD容量と再利用遅延を両立する方式。

- **2026-06 · [SwiftCache: Efficient LLM Serving for Multi-turn Conversations with Heterogeneous KV Cache Sharing](2026-2606.16135-swiftcache-heterogeneous-kv-cache-sharing.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  SwiftCacheはKV需要の小さいモデルの空きHBMを借り、主モデルの接頭辞KVをNVLinkで共有し、層単位でストリーム転送してCPU／SSD退避のTTFTを減らす方式。

- **2026-06 · [SpectrumKV: Per-Token Mixed-Precision KV Cache Transfer for Prefill-Decode Disaggregated LLM Serving](2026-2606.08635-spectrumkv-mixed-precision-pd-kv-transfer.md)**  
  実装：[✓](https://github.com/YangSteve1223/kvcache-lab) ・ リポジトリ内被引用：3  
  KV転送をトークンの残す/捨てる二値選択ではなくFP16/INT8/INT4の精度配分として扱い、モデル別INT4耐性probeで安全性を切替え、同一転送量でPPL・検索精度を保ちながら転送経路TTFTを50〜62%削減する。

- **2026-06 · [SparseX: Efficient Segment-Level KV Cache Sharing for Interleaved LLM Serving](2026-2606.01751-sparsex-segment-level-kv-sharing.md)**  
  実装：[✓](https://github.com/MemTensor/SparseX) ・ リポジトリ内被引用：3  
  任意位置の再利用区間をRoPEで位置整合し、新しく追加された質問側の注意から重要トークンだけを選んでKVを再計算することで、会話・検索拡張生成・複数エージェントの文脈共有を高速化するvLLM統合方式。

- **2026-05 · [Runtime-Certified Bounded-Error Quantized Attention](2026-2605.20868-runtime-certified-bounded-error-quantized-attention.md)**  
  実装：[✓](https://github.com/DeanoC/certified-quantized-attention) ・ リポジトリ内被引用：3  
  GPUではINT8/INT4 KV、CPUではFP16原本を保持し、各生成ステップで注意誤差上界を検証して危険時だけ高精度へ段階復帰する品質保証付きKV圧縮。

- **2026-05 · [Adaptive KV Cache Reuse for Fast Long-Context LLM Serving](2026-2605.24022-cachetune-adaptive-kv-reuse.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  CacheTuneは文書断片KVを周波数成分で選別し、重要部分だけ全体文脈で再計算、残りをストレージから再利用して、品質と再計算・転送時間を両立する方式。

- **2026-03 · [PCR: A Prefetch-Enhanced Cache Reuse System for Low-Latency RAG Serving](2026-2603.23049-pcr-prefetch-cache-reuse-rag-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  RAGの共有接頭辞KVをDRAM・SSDへ階層保存し、待機列を使う先読みLRU、層単位の転送・計算重畳、SSD→DRAMプリフェッチで再利用待ちを隠し、平均TTFTを最大2.47倍高速化する。

- **2026-12 · [XPool: A Zero-Redundancy, Near-Zero-Overhead Multi-Tier KV Pool for Sparse-Attention LLM Serving](2026-2612.05921-xpool-a-zero-redundancy-near-zero-overhead-multi-tier-kv-pool-for-sparse.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  GPU HBMとホストDRAM間の重複保持を廃したゼロ冗長KVプール（容量C+G）と、CUDAグラフ内バケット追い出し・MoE計算窓での交換重畳・一時停止ゲート付きPCIe制御により、疎注意LLMのPD分離推論で高バッチと低オーバーヘッドを両立する基盤。

- **2026-12 · [MFlashKV: LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving](2026-2612.09588-mflashkv-llm-model-and-storage-infrastructure-co-design-for-high-perform.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  2層先読みインデクサの継続学習・Softmax Pool FP4索引・4 KiBページ整合KV・GPU直接RDMA-NVMeエンジンを協調設計し、DRAM階層なしで3T級疎注意LLMをSSDからHBM並み速度で稼働させるシステム。

- **2026-09 · [Enabling High-Bandwidth Flash for Generative Recommendation Serving with Write-Aware KV Cache Policy](2026-2609.07175-high-bandwidth-flash-write-aware-kv-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  生成推薦の利用者KVキャッシュをHBFへ置く際、LRU-Kで低再利用利用者のキャッシュ書込みを抑え、HBMのみより3.8〜4.7倍のスループットを得つつフラッシュ寿命を約1年から6年以上へ延ばす方式を分析した。

- **2026-08 · [Preserving Admission Responsibility in Multi-Tenant Large Language Model Prefix Caches](2026-2608.01657-prefixshield-admission-responsibility.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  共有KVキャッシュで新規ブロックを作った利用者に持続的な回収責任を持たせ、負債中の再利用昇格を抑えつつ、その利用者の低価値ブロックから追い出すことで、固定分割なしに他利用者の接頭辞再利用を守る方式。

- **2026-06 · [PolyKV: Heterogeneous Retention and Allocation for KV Cache Compression](2026-2606.15157-polykv-heterogeneous-kv-retention-allocation.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  PolyKVは層・プリフィル／デコード段階ごとに追い出し方式と容量を校正評価で選び、感度の高い層へKV予算を再配分して固定規則の品質低下を減らす方式。

- **2026-05 · [ObjectCache: Layerwise Object-Storage Retrieval for KV Cache Reuse](2026-2605.22850-objectcache-layerwise-object-storage-retrieval.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  細粒度KVチャンクをS3互換ストレージへ保存したまま、複数物体の同一層範囲をサーバ側で集約して層順にRDMA転送し、GPU計算とI/Oを重ね、計算窓に応じて共有帯域も配分する大容量接頭辞キャッシュ方式。

- **2026-04 · [DUAL-BLADE: Dual-Path NVMe-Direct KV-Cache Offloading for Edge LLM Inference](2026-2604.26557-dual-blade-nvme-direct-kv-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  DUAL-BLADEはKVをページキャッシュとNVMe直接経路へ分け、連続論理ブロックとGPU DMAを使い、mmapのスラッシングとファイル層処理によるSSD待ちを減らす方式。

- **2026-02 · [HillInfer: Efficient Long-Context LLM Inference on the Edge with Hierarchical KV Eviction using SmartSSD](2026-2602.18750-hillinfer-smartssd-hierarchical-kv-eviction.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  HillInferはSmartSSD内FPGAでKV全体ではなく重要度内積だけを評価し、CPUの高温KVとSSDの低温KVを選択転送・GPU計算と重ねてI/O待ちを減らす方式。

- **2026-01 · [Understanding Bottlenecks for Efficiently Serving LLM Inference With KV Offloading](2025-2601.19910-understanding-bottlenecks-kv-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  本論文は、長文脈の大規模言語モデル推論で鍵値キャッシュ（KVキャッシュ）をCPUメモリへ退避し、後でGPUへ読み戻す方式が、どの条件で高速化ではなく性能低下を招くかを定量的に分析する。公称64GB/秒のホストからGPUへの転送帯域に対して、実効継続帯域は約15GB/秒であった。

- **2026-09 · [UNISON: A Co-Designed Near-Memory Scheduler of Session KV Residency for LLM Agents](2026-2609.09643-unison-agent-session-kv-residency.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  エージェントのツール待ち間隔と終了しやすさからセッション単位のKV再利用順位を作り、追い出しとSRAM/HBM間移動を同じ近メモリ制御器で決めることで、再プリフィルと階層アクセス遅延を減らす方式。

- **2026-09 · [PulseInfer: I/O-Centric Sparse KV Cache Offloading for Efficient Long-Context LLM Decoding](2026-2609.34555-pulseinfer-i-o-centric-sparse-kv-cache-offloading-for-efficient-long-con.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  PulseInferは、長文脈LLMのデコードでKVキャッシュがGPUメモリを占有し、十分な同時要求を処理できない問題を扱う。KVキャッシュの大部分をCPU DRAMへ退避し、必要なブロックだけGPUへ戻す疎なオフロード方式は、GPU側の容量制限を緩和する。

- **2026-09 · [Interface-Aware KV Cache Quantization for Dense On-Chip NVM in Long-Context LLM Decoding](2026-2609.05764-interface-aware-kv-quantization-nvm.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  本研究は固定Hadamard回転・正規化・4ビット符号帳でKVをオンチップNVM向けに量子化し、補助情報と読み出し再構成を減らして長文脈KVの面積・エネルギーを抑える。

- **2026-09 · [Bridging LLM Serving and CXL-SSDs with Chunk-Aware KV Cache Management](2026-2609.26828-lm-cxd.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  LM-CXDは、CXL接続のNAND基盤記憶装置へKVチャンクの識別子と要求進捗を共有し、装置内DRAMをGPUから直接読める一時領域として使う。計算非同期先読みと層単位先読みを使い分け、標準CXL-SSDに対する初回トークン時間を最大4.03倍改善する。

- **2026-08 · [SPECTRA: Pushing the KV Cache Beyond the 2-Bit Cliff via Spectral Transform Coding](2026-2608.07915-spectra-pushing-the-kv-cache-beyond-the-2-bit-cliff-via-spectral-transfo.md)**  
  実装：[✓](https://github.com/nokia-applied-research/SPECTRA) ・ リポジトリ内被引用：1  
  単純に全値を2ビットまで量子化すると、外れ値が量子化範囲を占有し、小さな値が同じ離散レベルへ潰れて品質が急激に悪化する場合がある。Llama-3.1-8B-InstructのLongBench英語8課題平均はFP16で53.24、SPECTRAの7.66倍KV圧縮で54.00、8.84倍で51.89、11.12倍で48.81である。

- **2026-08 · [Minima-KV: Retention-Preserving KV Cache Compression with Mixed-Format Paged Attention](2026-2608.23834-minima-kv-mixed-format-paged-attention.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Minima-KVは最近・保護ページをFP8、古い非保護ページを3ビット級へ変換し、形式別注意カーネルを共通softmaxで統合して、KV削除と高精度影コピーを避ける方式。

- **2026-07 · [A Photonic-CXL Memory Appliance for Scalable KV Cache Management in LLM Inference](2026-2607.27187-photonic-cxl-memory-appliance-kv-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  フォトニックCXL装置は共有KVを受動光網で16ホストへ接続し、電気スイッチの多段遅延を避けて共有容量を2TBから32TBへ広げ、再計算と転送待ちを減らす方式。

- **2026-06 · [SIFT — 注意不変性を利用したRAG入力処理の選択索引](2026-2606.09441-sift-selective-index-for-fast-compute-of-rag-prefill-by-exploiting-attention-invariance.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  SIFTは、検索拡張生成で同じ文書が異なる問い合わせに繰り返し現れるのに、毎回長い文書全体の注意を再計算する無駄を減らす方式である。索引容量はKVテンソルより最大24,000倍小さく、平均精度を完全再計算から1%以内に保ちながら初回トークン時間を最大1.71倍改善する。

- **2026-06 · [HERALD: High-Throughput Block Diffusion LLM Serving via CPU-GPU Cooperative KV Cache Retrieval](2026-2606.21633-herald-high-throughput-block-diffusion-llm-serving-via-cpu-gpu-cooperative-kv-cache-retrieval.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  ブロック拡散LLMのKV再利用性を利用し、CPUで1回選択した疎KVをGPUへ先読みしてデノイズと重畳し、5% KV予算で最大2.28倍の処理量を実現する。

- **2026-05 · [Move the Query, Not the Cache: Characterizing Cross-Instance Latent Attention Redistribution Across GPU Fabrics](2026-2606.01502-move-the-query-not-the-cache-characterizing-cross-instance-latent-attention-redistribution-across-gpu-fabrics.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  約1KBの問い合わせを遠隔キャッシュへ送り注意計算する方式を実H100で測定し、約3msのキャッシュ再適応より数十µsの往復が有利となる条件を閉形式化する。

- **2026-05 · [LLM-PILOT: SLO-Aware and Cost-Efficient LLM Serving on Public Cloud VM Clusters via Offloading](2026-25a73d593e80-llm-pilot-slo-aware-and-cost-efficient-llm-serving-on-public-cloud-vm-cl.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  KV退避・注意計算退避・VM構成をSLO制約下で同時探索し、I/Oと待ち行列まで校正した性能モデルでAWSの費用効率を既存方式比最大2.31倍へ改善するLLM-PILOTを提案。

- **2026-05 · [Enabling KV Caching of Shared Prefix for Diffusion Language Models](2026-2606.07571-enabling-kv-caching-of-shared-prefix-for-diffusion-language-models.md)**  
  実装：[✓](https://github.com/OSSS-KU/BiCache) ・ リポジトリ内被引用：1  
  自己回帰型言語モデルでは、先頭のシステムプロンプトが同じ要求を何度も処理するとき、その接頭辞のKVを一度だけ計算して別要求へ渡せる。LLaDA、NVIDIA B200、4ベンチマークの主評価では、無キャッシュに対し処理量が36.3〜82.8%向上し、正解率差は主に−0.8〜+0.6ポイントの範囲に収まる。

- **2026-04 · [Transactional Attention: Semantic Sponsorship for KV-Cache Retention](2026-2604.11288-transactional-attention-semantic-sponsorship-for-kv-cache-retention.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  こうしたトークンは普段の注意重みが低いため、重要度スコアによる削除方式では優先順位が下がりやすい。4Kトークン文脈のLlama-3.2-1Bで、16トークンだけKVを残す人工的な認証文字列検索では、TAは50試行で100%正確に回収し、H2O、TOVA、SnapKV、StreamingLLM、PyramidKV、DynamicKVは0%だった。

- **2026-04 · [Predictive Multi-Tier Memory Management for KV Cache in Large-Scale GPU Inference](2026-2604.26968-predictive-multi-tier-memory-management-for-kv-cache-in-large-scale-gpu-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  注意機構ごとの鍵・値キャッシュ（KV キャッシュ）容量を正しく見積もり、GPUから遠隔ストレージまでの6階層へ再利用予測で配置する。重要なのは、部品検証の実測と64 GPUクラスタの解析的な性能投影を明確に分けることである。

- **2026-03 · [TTKV: Temporal-Tiered KV Cache for Long-Context LLM Inference](2026-2604.19769-ttkv-temporal-tiered-kv-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  TTKVは最近KVをHBM、古いKVを差分量子化してDRAMへ置き、重要ブロックを非同期先読みしながら注意を計算して転送量と長文遅延を減らす方式。

- **2026-03 · [RetroLM: Retrieval-Augmented KVs for Long-Context Processing](2026-2502.11444-retrolm-retrieval-augmented-kvs-for-long-context-processing.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  検索拡張をテキストではなくKVキャッシュのページ単位で行い、ブックマークトークンの表現で重要ページを検索する学習可能な検索器と、疎なKVへの適応訓練で、KV予算2Kでも全注意を上回る長文脈処理を実現したRetroLM。

- **2026-02 · [PAM: Processing Across Memory Hierarchy for Efficient KV-centric LLM Serving System](2026-2602.11521-pam-processing-across-memory.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  PAMはHBM・DDR・SSD各層にメモリ内処理を置き、重要KVを上位へ寄せつつ各層で注意を局所計算し、全KVをGPUへ戻す帯域と下位層集中を減らす方式。

- **2026-02 · [CHESS: Context-aware Hierarchical Efficient Semantic Selection for Long-Context LLM Inference](2026-2602.20732-chess-context-aware-hierarchical-selection.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  CHESSはKVをGrid・Chunk・Pageの三階層で要約し、生成文脈との類似度で必要ページだけを再構成し、不確実時だけ修復して全KV走査と容量を減らす方式。

- **2026-02 · [Adaptive Multi-Objective Tiered Storage Configuration for KV Cache in LLM Service](2026-2603.08739-kareto-adaptive-tiered-storage-kv-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  実負荷を再生するシミュレータでDRAM・SSD容量と保持時間のパレート前線を探索し、固定1TB DRAM比で処理量最大9.3%向上・平均初回トークン時間最大58.3%短縮・費用最大20.2%削減する階層KV構成最適化。

### 直近12か月・未被引用（2026-01〜2026-12）

- **2026-12 · [ZipBack: Agentic LLM Serving with Lossless KV Compression and Write-Back](2026-2612.34404-zipback-agentic-llm-serving-with-lossless-kv-compression-and-write-back.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェント推論で既定write-throughが包含階層ゆえ早期に再計算崩壊する構造を解明し、write-back＋64チャネルクラス別固定長BF16指数部可逆圧縮＋GPU遊休時圧縮＆256ブロック上限制限UVA復号カーネルを組み合わせたZipBackにより…

- **2026-12 · [Your Cache Leaves a Trail: Prompt Leakage through CPU-GPU KV-Cache Management](2026-2612.27785-your-cache-leaves-a-trail-prompt-leakage-through-cpu-gpu-kv-cache-manage.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  CPU-GPU KV オフロードとクエリ駆動選択が作る HIT/読み込み/EVICT 管理足跡からプロンプト秘密を推定する攻撃 KvTrail を提示し、メタデータ経路（最大 96.3%）と共有 GPU サイドチャネル（最大 89.9%、H2D 転送競合単独でも 85.2%）でドメインや意図・キーワード（89.2%/82.2%）を高精度復元できること…

- **2026-12 · [TokenBox: Reusing Vision Tokens for Fast and Efficient VLM Serving](2026-2612.40534-tokenbox-reusing-vision-tokens-for-fast-and-efficient-vlm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  既存のキャッシュ最適化（LMCacheやCacheGen等）はLLM側のKVキャッシュのみを圧縮・オフロードして再利用するが、1時間（1fps）の動画に対してBF16のKVキャッシュは135.9GB、CacheGen圧縮後でも19.61GBを消費するため、多数の動画を保持するにはキャッシュ容量と10Gbps級の転送帯域が即座にボトルネックとなる。

- **2026-12 · [StrideKV: Accelerating Batched Long-Context Decoding via Periodic Reuse of Retrieved KV Cache](2026-2612.35527-stridekv-accelerating-batched-long-context-decoding-via-periodic-reuse-o.md)**  
  実装：[✓](https://github.com/iPPLab/StrideKV) ・ リポジトリ内被引用：0  
  同期バッチ処理で破綻する適応的KV検索再利用（バッチ補正率89%増幅・投機重複率3.6%崩壊）を定量的プロファイリングで解明し、全リクエスト共通の固定ストライドsでCPUオフロードKVを周期検索・一斉再利用するStrideKVにより、精度劣化0.6pt以内でShadowKV比34.4〜66.0%・既存再利用手法比4.5〜26.2倍の高速化を達成した。

- **2026-12 · [Sluice: Scheduling Host Memory for KV-Cache Reloads on Multi-GPU Nodes](2026-2612.36934-sluice-scheduling-host-memory-for-kv-cache-reloads-on-multi-gpu-nodes.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  マルチGPUサーバでのKVキャッシュ再ロードにおいて、既存マルチパス転送が単一ソケットDRAM帯域で頭打ちになる原因を突き止め、KV管理層側でプールをNUMAソケット分割配置しローカルPCIe経由の協調リレーとリロード優先調停を統合してTTFTを4.3〜4.4倍短縮した研究。

- **2026-12 · [SIEVE: Estimate-Aware Clustering in the Query-Induced Space for Sparse Attention](2026-2612.40324-sieve-estimate-aware-clustering-in-the-query-induced-space-for-sparse-at.md)**  
  実装：[✓](https://github.com/nguyenngocbaocmt02/SIEVE) ・ リポジトリ内被引用：0  
  長文コンテキスト推論や思考連鎖モデルのデコード高速化手法として、過去のKVキャッシュをクラスタリングして上位クラスタのみを読み出すクラスタベース疎アテンション（RetroInferやClusterKV、ShadowKVなど）が広く使われている。

- **2026-12 · [Rivus: Out of HBM? Serving Infinite Remote CPU KV Cache at Local GPU Speed](2026-2612.40458-rivus-out-of-hbm-serving-infinite-remote-cpu-kv-cache-at-local-gpu-speed.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  送信元CPUのLLC常駐集約とGPUDirect RDMA直接プッシュ、層別実行時間ベースの帯域スケジューリングにより遠隔CPU KVキャッシュをローカルGPU速度の95〜99%で供給する分散KV基盤Rivusを提案した。

- **2026-12 · [REPRISE: Efficient Long-Context Diffusion Inference via Distillation through Reused KV Caches](2026-2612.34146-reprise-efficient-long-context-diffusion-inference-via-distillation-thro.md)**  
  実装：[✓](https://anonymous.4open.science/r/REPRISE-1454/) ・ リポジトリ内被引用：0  
  長文拡散言語モデルの疎注意＋プロンプト KV 長期再利用による品質劣化と全履歴逆伝播の OOM 壁を、更新周期分離＋上書き依存性を利用した選択的リプレイ蒸留（REPRISE）で解決し、UltraLLaDA-8B（RULER 32K）で Dual Cache 比 5.05× 高速化・+8.59 点向上を達成した。

- **2026-12 · [NexKV: Cost-Efficient Long-Context LLM Serving with SmartNIC-Based Context Memory Storage](2026-2612.33383-nexkv-cost-efficient-long-context-llm-serving-with-smartnic-based-contex.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  スマートネットワークカード直結フラッシュ筐体を用いた文脈メモリ基盤 NexKV により、省メモリなハイブリッド基数ハッシュ索引と帯域需要に応じたカード内ページ選別転送を統合し、全量転送比最大 6.6× の初回応答高速化と 1.90× のコスト効率向上を達成した。

- **2026-12 · [Magnet: Cache-Aware Push&Pull Scheduling for Serverless Inference Services](2026-2612.39965-magnet-cache-aware-push-pull-scheduling-for-serverless-inference-service.md)**  
  実装：[✓](https://github.com/DispersaLab/Magnet) ・ リポジトリ内被引用：0  
  需要変動の激しいLLM推論にはサーバーレス（FaaS）の弾力的なスケーリングが適しているように見えるが、従来のFaaSスケジューラは関数インスタンスを「処理中か待機中かの2値」および「完全に無状態」とみなすため、連続バッチングとプレフィックスKVキャッシュ再利用が命であるLLM推論と根本的に衝突する。

- **2026-12 · [Layer-first Prefix KV Cache Loading for Low-latency Inference on Huawei CloudMatrix](2026-2612.05370-layer-first-prefix-kv-cache-loading-for-low-latency-inference-on-huawei-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Huawei CloudMatrixのUnifiedBus上で、一括SDMA転送を層優先スケジュール＋AIVコアのロード／ストア融合転送へ置き換え、第0層到着即計算と後続層の計算重畳によりウォームスタートTTFTを11.4%短縮する手法。

- **2026-12 · [KV Revisit — Write Less, Reuse More on Multi-User Ascend Appliances](2026-2612.36911-kv-revisit-write-less-reuse-more-on-multi-user-ascend-appliances.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  マルチユーザ向け推論アプライアンスでCPUオフロードDRAMキャッシュが逼迫する際、セッションの前回停止中にプール全体で観測されたプロンプトブロック数を再訪問距離として計測し、ホスト回転率が容量閾値以上の圧力下でのみ再訪問距離がDRAM容量D未満のセッションへ優先的に書込み許可を与える仕組みを提案し、高負荷リプレイでDRAM書込みを五七・五七％…

- **2026-12 · [Keys Before Queries: Predicting Key Importance for Long-Context LLM Inference](2026-2612.40067-keys-before-queries-predicting-key-importance-for-long-context-llm-infer.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  前層のソフトマックス前注意スコアから次層の重要キーをクエリ計算前に予測し、ホストメモリ上のKVキャッシュからの先読み転送を前層実行と重複させる予測型疎注意PSAを提案した。

- **2026-12 · [Coda: Efficient Long-Context LLM Serving via Lossless KV Cache Offloading](2026-2612.22688-coda-efficient-long-context-llm-serving-via-lossless-kv-cache-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  容量対策としてホストメモリへKVを退避する階層KVキャッシングがあるが、ホスト-GPU相互接続の帯域はHBMより桁違いに小さい（PCIe 5.0 x16の片方向64GB/sはH100 NVLのHBM 3.9TB/sの61分の1）ため、毎トークン全KVを読み直すと接続が律速になる。

- **2026-12 · [Building Agentic Inference Platforms: The Case for Storage](2026-2612.29155-building-agentic-inference-platforms-the-case-for-storage.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エージェント型 LLM 推論の容量・帯域モデルを構築し、アクティブ 5% 基準の GPU 群では付随 DRAM 込みでも全セッション KV 状態の 8〜31% しか収容できず（不足 29.4〜503.1 TiB）…

- **2026-11 · [Keep the Reasoning, Read the Image: On-Demand Visual KV for Multi-Turn Reasoning VLMs](2026-2611.23769-keep-the-reasoning-read-the-image-on-demand-visual-kv-for-multi-turn-rea.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長い推論が画像のKVエントリを押し出す問題に対し、全視覚エントリをCPUメモリに退避して削除を防ぎ、各ステップで現在のクエリが必要とする分だけをテキストの低評価スロットと交換して読む、既存の保持方針へ被せる学習不要のオンデマンド読み出し方式。

- **2026-11 · [FrontierReplay: Split-Free Exact Prefix Caching for Hybrid Language Models](2026-2611.26020-frontierreplay-split-free-exact-prefix-caching-for-hybrid-language-model.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ハイブリッドモデルでプリフィックス再利用が終わる位置はターンの境界など予測可能だと実測し、プリフィルを切断せず回帰層の入力ログから状態だけを再計算して正確なチェックポイントを作ることで、有効スループットを最大4.26倍にし初回トークン時間を最大89パーセント減らしたキャッシュ方式。

- **2026-10 · [uGDS: A User-Space Development Kit for High-Performance GPU Direct Storage](2026-2610.30868-ugds-a-user-space-development-kit-for-high-performance-gpu-direct-storag.md)**  
  実装：[✓](https://github.com/ScaleX-IO/uGDS) ・ リポジトリ内被引用：0  
  NVMeの制御経路全体をユーザ空間へ移し、同期・バッチ・ストリーム順序の3種の入出力を特権設定だけのカーネル補助で支えるGPUダイレクトストレージ基盤。小さい入出力の遅延とバッチ帯域、LMCacheでの先頭トークン時間を大きく改善する。

- **2026-10 · [SparPR: Runtime KV-Cache Recovery for Resource-Constrained LLM Inference on Consumer Hardware](2026-2610.18140-sparpr-runtime-kv-cache-recovery-for-resource-constrained-llm-inference-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  消費者向けGPUのオフロード推論で、クエリとの関連で履歴ブロックを選び、コピーと再計算の費用で保持量と回復方式を実行時に決めることで、KVキャッシュ回復の遅延を大きく下げる実行時機構。

- **2026-10 · [DualPace: Decoupled Scheduling and Cooperative GPU--CPU Decoding for LLM Serving](2026-2610.33501-dualpace-decoupled-scheduling-and-cooperative-gpu-cpu-decoding-for-llm-s.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  スケジューリング権限をGPUエンジンとCPUエンジンに分離し、ホストメモリとAMX対応CPUを独立したデコード段として回すことで、CPUオフロードの断続的な進捗と尾の遅延を解消するサービング実行系。

- **2026-10 · [ACCT: Asymmetric Cross-LLM Context Transfer](2026-2610.42116-acct-asymmetric-cross-llm-context-transfer.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  元モデルが計算した文脈を対象モデルが読める疎なキー値へ選別・配分・変換の三段で写し、キー値を四分の一にしても開放型質問応答で素の処理を上回り、約一万九千トークンでは変換が入力処理より最大二十一・二倍速かったが、読解や多段推論では低下が残ると報告した。

- **2026-09 · [PolarKV: Tier Locally, Serve Globally–A KV Cache over Cloud Memory and Storage](2026-4820586f504d-polarkv-tier-locally-serve-globally-a-kv-cache-over-cloud-memory-and-storage.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分散メモリを帯域層、クラウドブロックストレージを容量層とし、対応シャードを同一VMへ共置してKVの階層移動をローカル化することで、クラウドのネットワーク帯域と費用の制約を抑えるKVキャッシュ基盤。

- **2026-09 · [Physically Partitioned KVCache Format for CPU–GPU Load Balancing in MoE Inference](2026-2609.14507-physically-partitioned-kvcache-format-for-cpu-gpu-load-balancing-in-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  KVを書込時にCPU計算用・GPU転送用の物理領域へ固定配置し、ルーフラインで系列を動的分担することで、単一GPUの長文MoE推論を高速化する。

- **2026-09 · [KVMem: Virtualizing Million-Token Agent Workspaces on a Consumer GPU](2026-2609.04852-kvmem-virtualizing-million-token-agent-workspaces.md)**  
  実装：[✓](https://github.com/kvmem/kvmem-qw3) ・ リポジトリ内被引用：0  
  KVMemは百万トークン級の履歴KVをGPU・CPU・NVMeの論理ワークスペースに保持し、質問に必要なブロックだけをモデル文脈窓へ戻すことで、全履歴の再プリフィルとGPU容量制約を減らす方式。

- **2026-09 · [Composable CXL Memory as a Kubernetes-Native Shared Memory for LLM Serving](2026-2609.10790-composable-cxl-memory-kubernetes-native-shared-memory-llm-serving.md)**  
  実装：[✓](https://github.com/Seagate) ・ リポジトリ内被引用：0  
  共有CXLメモリをKubernetesの動的資源として割り当て、複数ノードから同じKVキャッシュを再利用して長い接頭辞の初動遅延を5.5〜36.6倍短縮する実現可能性研究。

- **2026-08 · [Elastic KV Cache for LLM Serving: A Working Reclamation Mechanism, and Why Chunked Prefill Already Closes the Gap](2026-2608.23658-elastic-kv-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Elastic KVキャッシュはCUDA仮想メモリでデコード中だけ活性値予約領域をKVへ貸し、プリフィル直前に返す。単純な小分割とTTFT・容量を比較し、機構の実用優位の範囲を測る分析。

- **2026-08 · [Bounded-State Restoration: Decoupling Local Restore Capacity from External LLM State](2026-2608.17826-bounded-state-restoration-decoupling-local-restore-capacity-from-external-llm-state.md)**  
  実装：[✓](https://github.com/StarkLeeSunny/Flexkv-doublenode) ・ リポジトリ内被引用：0  
  外部KV状態の全ヒットを先に把握しつつ、復元はWチャンク窓だけを順次ステージングして解放することで、長大な外部状態とローカル復元メモリを分離する方式。

- **2026-07 · [WitCert: Sound Runtime Risk Observability and Gating for KV-Cache Quantization](2026-2607.28699-witcert-runtime-kv-quantization-risk-gating.md)**  
  実装：[✓](https://github.com/metask-ai/witcert-kv-certificates) ・ リポジトリ内被引用：0  
  KV量子化の実行時リスクを層・ヘッド・ステップ単位で証明付き観測し、危険なKVだけ正確値から修復することで品質崩壊を検出・回復しつつ、INT8で同一メモリのKV容量を1.88倍にする。

- **2026-07 · [AdaptiveKV: Accelerating KV Cache Offloading with a Bandwidth-Adaptive Memory Allocation Mechanism](2026-96d0bc7068f2-adaptivekv-accelerating-kv-cache-offloading-with-a-bandwidth-adaptive-me.md)**  
  実装：[✓](https://github.com/TianheMICALab/AdaptiveKV) ・ リポジトリ内被引用：0  
  KVをCPU側のDDRメモリへ退避すると容量を拡張できるが、複数GPUが同じホストメモリを読むと帯域が競合し、デコードが転送待ちになる。単一H100を用いた制限帯域の評価でOPT-1.3B/30BのTPP比スループットを1.32～1.80倍へ、ShareGPT由来の連続3,200要求では1.90倍へ改善した。

- **2026-06 · [Context-Driven Incremental Compression for Multi-Turn Dialogue Generation](2026-2606.12411-context-driven-incremental-compression-for-multi-turn-dialogue-generatio.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  マルチターン対話を話題別の書き換え可能な潜在記憶スロットで管理し、検索・凍結生成・逐次圧縮・書戻しループと1ホップTBPTTにより428ターンまで安定遅延3〜3.5秒と最低PPLを保つC-DIC。

- **2026-04 · [MTServe: Efficient Serving for Generative Recommendation Models with Hierarchical Caches](2026-2604.22881-mtserve-efficient-serving-for-generative-recommendation-models-with-hier.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  膨大なユーザー別履歴KVを持つ生成型推薦向けにGPU 32トークンページ×CPU 1024トークンチャンクの二層レイアウトと4ストリーム非同期転送・ゼロコピー追い出しを統合し、GPU限定比で最大1.83倍（再計算比3.10倍）・ヒット率98.71%を実現する階層KVサービング基盤。

- **2026-01 · [LLM KV Cache Storage Using CXL Memory](2026-4885970e907b-llm-kv-cache-storage-using-cxl-memory.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  vLLMとLMCacheのKVキャッシュを4種類のCXLメモリへ退避して実機比較し、DRAM型・プール型CXLが長文脈でシステムDRAMに近い性能を保ち、122K入力でGPU VRAM比約9倍の要求スループットを示す。

### 2年前（2025-01〜2025-12）

- **2025-10 · [LMCache: An Efficient KV Cache Layer for Enterprise-Scale LLM Inference](2025-2510.09665-lmcache.md)**  
  実装：[✓](https://github.com/LMCache/LMCache) ・ リポジトリ内被引用：233  
  LMCacheはKVを独立オブジェクトとしてページ集約し、複数要求・推論エンジン・保存階層間で検索／転送し、接頭辞再計算とGPU・I/O待ちを減らす基盤。

- **2025-02 · [KVLink: Accelerating Large Language Models via Efficient KV Cache Reuse](2025-2502.16002-kvlink.md)**  
  実装：[✓](https://github.com/UCSB-NLP-Chang/KVLink) ・ リポジトリ内被引用：68  
  文書ごとの事前計算済み鍵・値キャッシュを位置再符号化と学習可能リンクトークンで安全に連結し、再計算を避けながら精度低下を抑える長文脈推論方式。

- **2025-05 · [RetroInfer: A Vector Storage Engine for Scalable Long-Context LLM Inference](2026-vldb-retroinfer-vector-storage-engine-scalable-long-context-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：39  
  RetroInferはCPU上のKVをベクトル索引で検索し、注意に重要なトークンだけGPUへ取り出して、全KV走査の容量・帯域を減らしつつ検索近似誤差を抑える方式。

- **2025-04 · [OmniKV: Dynamic Context Selection for Efficient Long-Context LLMs](2025-6264cfc484ad-omnikv-dynamic-context-selection-for-efficient-long-context-llms.md)**  
  実装：[✓](https://github.com/antgroup/OmniKV) ・ リポジトリ内被引用：36  
  OmniKVは、長文脈の大規模言語モデルで、鍵・値キャッシュ（KVキャッシュ）をGPUにすべて置くと容量不足になる一方、CPUに退避した全量を各層で読み直すと転送が律速になる問題を扱う。単一A100 80GB、128K文脈で退避なしの復号は毎秒21.0トークン、完全注意比1.68倍である。

- **2025-10 · [TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications](2025-2510.18586-tokencake-agent-kv-cache-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：33  
  関数待機中のKVを予測退避・先読みし、重要エージェント向けGPU KV領域を動的予約することで、複数エージェント処理の再計算とメモリ競合を抑える。

- **2025-03 · [KVShare: An LLM Service System with Efficient and Effective Multi-Tenant KV Cache Reuse](2025-2503.16525-kvshare.md)**  
  実装：✓ ・ リポジトリ内被引用：26  
  要求間KV再利用を可変長断片・DHD再計算・ヒット率別バッチングで安全に広げ、TTFT最大9.39倍短縮と平均1.2倍のスループット向上を示す。

- **2025-03 · [Accelerating LLM Serving for Multi-turn Dialogues with Efficient Resource Management](2025-flashgen-accelerating-llm-serving-for-multi-turn-dialogues-with-efficient-resource-management.md)**  
  実装：✓ ・ リポジトリ内被引用：23  
  多輪会話の履歴KV再計算と長プロンプトによるFCFS ヘッド-of-line blockingを、GPU/DRAM/SSDの多段KV保持と飢餓なし要求reorderingで同時に解くFlashGen。2×A100のShareGPT評価でOPT-30B 1.63倍、Llama-2 70B 2.85倍のスループットを報告する。

- **2025-10 · [CacheClip: Accelerating RAG with Effective KV Cache Reuse](2025-2510.10129-cacheclip-rag-kv-cache-reuse.md)**  
  実装：✓ ・ リポジトリ内被引用：18  
  問い合わせごとに補助モデルの注意から再計算する文書位置を選び、連結したKVキャッシュのチャンク間情報を回復するRAGプリフィル方式。L20上の16K入力では全注意比3.33倍速く、品質との調整に再計算率を使う。

- **2025-03 · [SpeCache: Speculative Key-Value Caching for Efficient Generation of LLMs](2025-2503.16163-specache-speculative-kv-caching.md)**  
  実装：✓ ・ リポジトリ内被引用：18  
  SpeCacheは16-bit KV正本をCPUに残し、GPUには重要位置の低ビット索引と少数の正確KVだけを置く。次トークンの参照先を予測して一段先読みし、容量と転送待ちを減らす方式。

- **2025-02 · [HeadInfer: Memory-Efficient LLM Inference by Head-wise Offloading](2025-2502.12574-headinfer-head-wise-kv-offloading.md)**  
  実装：[✓](https://github.com/wdlctc/headinfer) ・ リポジトリ内被引用：16  
  HeadInferはKVをヘッド単位でCPU DRAMからGPUへ読み、次ヘッドの転送を現在ヘッドの注意計算へ重ねることで、層単位転送より必要VRAMと長文容量を抑える方式。

- **2025-12 · [EVICPRESS: Joint KV-Cache Compression and Eviction for Efficient LLM Serving](2025-2512.14946-evicpress-joint-compression-eviction.md)**  
  実装：✓ ・ リポジトリ内被引用：15  
  コンテキスト別の圧縮感度とアクセス頻度を用い、KV圧縮方式・圧縮率・CPU/SSD等への退避を統一効用で共同最適化し、同等品質でTTFTを大幅短縮する階層KV管理方式。

- **2025-11 · [SwiftKV: Fast Prefill-Optimized Inference with Knowledge-Preserving Model Transformation](2025-swiftkv.md)**  
  実装：[✓](https://github.com/snowflakedb/arctictraining ; https://github.com/snowflakedb/arcticinference) ・ リポジトリ内被引用：14  
  後半層の入力トークン計算を省き中間層出力からKVだけを生成する軽量蒸留方式で、プリフィル計算を25〜50%削減し処理量を最大2倍にする。

- **2025-08 · [TokenLake: A Unified Segment-level Prefix Cache Pool for Fine-grained Elastic Long-Context LLM Serving](2025-2508.17219-tokenlake-segment-prefix-cache-pool.md)**  
  実装：✓ ・ リポジトリ内被引用：13  
  TokenLakeは接頭辞KVを独立セグメントへ分割して全GPUの共有プールへ置き、頻出セグメントだけ複製し、負荷偏り・重複保存・断片化と通信量を減らす方式。

- **2025-09 · [SparseServe: Unlocking Parallelism for Dynamic Sparse Attention in Long-Context LLM Serving](2025-2509.24626-sparseserve-dynamic-sparse-attention-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：12  
  動的疎注意で未使用KVをDRAMへ逃がし、断片化転送・HBM競合・長文プリフィルを専用機構で抑えることで、vLLM比で初回トークン時間を最大9.26倍短縮し生成スループットを最大3.14倍高めた長文LLMサービング基盤。

- **2025-07 · [HGCA: Hybrid GPU-CPU Attention for Long Context LLM Inference](2025-2507.03153-hgca-hybrid-gpu-cpu-attention.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  HGCAは最近のKVをGPUで密注意、古いKVをCPUでヘッド別の疎注意にし、部分出力だけを統合してPCIeでKV全量を戻す待ちを減らす。

- **2025-12 · [HiFC: High-efficiency Flash-based KV Cache Swapping for Scaling LLM Inference](2026-f52f99f3360a-hifc-high-efficiency-flash-based-kv-cache-swapping-for-scaling-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  GPUとNVMe SSDをGDSで直結し、pSLCと順次KVブロック配置でDRAMなしのKV交換を実現し、長文脈推論の性能を保ちながら容量費用を削減する。

- **2025-12 · [CXL-SpecKV: A Disaggregated FPGA Speculative KV-Cache for Datacenter LLM Serving](2025-2512.11920-cxl-speckv-fpga-disaggregated-kv.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  CXL-SpecKVは低温KVをCXLメモリへ置き、FPGAで圧縮・展開とDMAを処理し、将来トークンを予測し、予測トークンに対応すると論文が説明する将来位置のKVを先読みすることで容量と転送待ちを減らす方式。論文は投機先読みを報告するが、公開実装ではLSTM重み読込・実DMA・予測トークン別address生成を確認できず性能寄与未検証。

- **2025-11 · [KVSwap: Disk-aware KV Cache Offloading for Long-Context On-device Inference](2025-2511.11907-kvswap-disk-aware-kv-cache-offloading-for-long-context-on-device-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  長文脈推論ではKVキャッシュが系列長とバッチ数に比例して増え、モデル重みを量子化してもメモリ容量壁が残る。サーバ向け方式はGPUメモリから大容量CPUメモリへ退避できるが、モバイルや組込み機器ではCPUとGPU/NPUが8〜32GB程度の統合メモリを共有し、逃がし先がない。

- **2025-09 · [ShadowServe: Interference-Free KV Cache Fetching for Distributed Prefix Caching](2025-2509.16857-shadowserve-smartnic-kv-fetching.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  ShadowServeは遠隔圧縮KVの展開・逆量子化をSmartNICへ移し、GPUを推論計算に専念させて、KV取得時のGPU競合とCPU処理待ちを減らす方式。

- **2025-06 · [APEX: Asynchronous Parallel CPU-GPU Execution for Online LLM Inference on Constrained GPUs](2025-2506.03296-apex-asynchronous-parallel-cpu-gpu-execution-for-online-llm-inference-on-constrained-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  メモリの小さいGPUで一部のリクエストのアテンションをCPUへ逃がす際、線形計算は全リクエスト分を一つのバッチにまとめ、CPU側の結果を待つ同期を必要直前まで遅らせることで、遅いCPU計算をGPU処理の裏へ隠してスループットを上げる方式。

- **2025-11 · [SpeContext: Enabling Efficient Long-context Reasoning with Speculative Context Sparsity in LLMs](2025-2512.00722-specontext-enabling-efficient-long-context-reasoning-with-speculative-context-sparsity-in-llms.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  蒸留言語モデルの注意分布を「本体LLMがどの過去トークンを見るか」の安価な予測器として使い、重要KVを推論前に選択する。これによりKV検索とCPU-GPU転送を本体計算から切り離し、非同期先読み・差分更新・適応オフロードまで一体化する。

- **2025-11 · [Efficient Multi-Adapter LLM Serving via Cross-Model KV-Cache Reuse with Activated LoRA](2025-2512.17910-activated-lora-cross-model-kv-reuse.md)**  
  実装：[✓](https://github.com/tdoublep/vllm/tree/alora) ・ リポジトリ内被引用：7  
  aLoRAの起動前KVを基盤モデル・別aLoRA間で共有できるようvLLMのブロックハッシュと実行時マスクを改修し、長文の多アダプタ処理で再プリフィルを避け、65K文脈で標準LoRA比E2E最大58倍・TTFT 100倍超を報告する。

- **2025-10 · [Scalable Processing-Near-Memory for 1M-Token LLM Inference: CXL-Enabled KV-Cache Management Beyond GPU Limits](2025-2511.00321-cxl-pnm-kv-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  CXL-PNMはKVをGPUへ呼び戻さず、CXLメモリ近傍でページ要約・重要度選択・注意を計算する。PnG-KVはGPUも注意を分担し、長文脈のKV転送とGPU容量制約を減らす。

- **2025-08 · [AdaptCache: KV Cache Native Storage Hierarchy for Low-Delay and High-Quality Language Model Serving](2025-2509.00105-adaptcache-adaptive-kv-storage-hierarchy.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  KV項目ごとの内容・再利用頻度・品質劣化とDRAM/SSD転送遅延を推定し、圧縮方式・率・配置を限界効用で共同最適化して高速階層への命中率を高める。

- **2025-06 · [Breaking the Boundaries of Long-Context LLM Inference: Adaptive KV Management on a Single Commodity GPU](2025-2506.20187-breaking-the-boundaries-of-long-context-llm-inference-adaptive-kv-manage.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  KV容量は系列長・バッチ数にほぼ比例し、GPUのメモリを超えるとCPUメモリやSSDへ退避せざるを得ない。論文はRTX 4090を用いた単一PC上で平均3.46倍、バッチ8で最大5.47倍の推論遅延改善を報告するが、比較対象は特定のH2O類似・先読み類似のオフロード実装であり、通常のvLLMやllama.cppの全ての設定を上回るとの主張ではない。

- **2025-12 · [MatKV: Trading Compute for Flash Storage in LLM Inference](2025-2512.22195-matkv-trading-compute-for-flash-storage-in-llm-inference.md)**  
  実装：[✓](https://github.com/kunwooshin/MatKV) ・ リポジトリ内被引用：4  
  MatKVは、検索拡張生成（Retrieval-Augmented Generation、RAG）の質問ごとに同じ文書を何度もGPUで事前処理する無駄を、文書単位の鍵・値（KV）キャッシュをストレージへ永続化することで減らす方式である。

- **2025-11 · [LiteCache: A Query Similarity-Driven, GPU-Centric KVCache Subsystem for Efficient LLM Inference](2025-2511.14510-litecache-gpu-centric-kv-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  LiteCacheはクエリ類似度で再利用価値の高いKVヘッドを選び、CPUの索引処理をGPU中心の一括取得へ置き換えて、細粒度管理・同期・カーネル起動のオーバーヘッドを減らす方式。

- **2025-11 · [DynaKV: Enabling Accurate and Efficient Long-Sequence LLM Decoding on Smartphones](2025-2511.07427-dynakv-enabling-accurate-and-efficient-long-sequence-llm-decoding-on-sma.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  キャッシュをフラッシュへ退避して必要な部分だけ読み出す方式では、鍵の類似度でまとめたクラスタの代表ベクトルをDRAMに置き、クエリに近いクラスタだけを検索する。論文の主要な結果は、比較したPQCacheに対して端から端までの遅延が平均1.47倍高速、ClusterKVに対して平均1.31倍高速である。

- **2025-06 · [StoreLLM: Energy Efficient Large Language Model Inference with Permanently Pre-stored Attention Matrices](2026-d42c81b62392-storellm-energy-efficient-large-language-model-inference-with-permanently-pre-stored-attention-matrices.md)**  
  実装：[✓](https://github.com/StoreLLM/StoreLLM/) ・ リポジトリ内被引用：4  
  語彙トークンの注意行列を先に計算してSSDへ蓄え、頻出分だけDRAMへ置き、要求ごとに遅延を守りながら読出しか再計算かを選ぶ方式である。

- **2025-01 · [Throughput-Oriented LLM Inference via KV-Activation Hybrid Caching with A Single GPU](2025-2501.01792-throughput-oriented-llm-inference-via-kv-activation-hybrid-caching-with-a-single-gpu.md)**  
  実装：[✓](https://github.com/casys-kaist/Capture) ・ リポジトリ内被引用：4  
  過去トークンをKVまたは小さい中間活性値で混在保存し、重み転送中に活性値からKVを再生成して、PCIe転送量とGPU再計算量の大きい方を抑える方式。

- **2025-09 · [TRACE: Unlocking Effective CXL Bandwidth via Lossless Compression and Precision Scaling](2025-2509.03377-cxl-ndp-transparent-near-data-processing.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  TRACEはCXLメモリ装置内で重み・KVをビット面再配置して無損失圧縮し、精度別別名で不要ビット面を読まず、CXL帯域・DRAM読出し・エネルギーを減らす方式。

- **2025-02 · [HACK: Homomorphic Acceleration via Compression of the Key-Value Cache for Disaggregated LLM Inference](2025-2502.03589-hack-homomorphic-acceleration-via-compression-of-the-key-value-cache-for.md)**  
  実装：[✓](https://anonymous.4open.science/r/HKVQ) ・ リポジトリ内被引用：3  
  分離型LLM推論のKV転送と逆量子化負荷をなくすため、2ビット量子化KV上の準同型整数行列積・整数和再利用・末尾FP16退避をFlashAttention-2へ統合しJCTを最大70.9%短縮するHACK。

- **2025-12 · [Sim-LLM: Optimizing LLM Inference at the Edge through Inter-Task KV Reuse](2025-5e060858489e-sim-llm-optimizing-llm-inference-at-the-edge-through-inter-task-kv-reuse.md)**  
  実装：[✓](https://github.com/CGCL-codes/SimLLM) ・ リポジトリ内被引用：2  
  キー・値キャッシュ（KV キャッシュ）は、一つの生成要求の過去トークンを再計算しないための標準的な手段だが、通常は要求をまたいでキャッシュを共有しない。従来のH2OやStreamingLLMは同一要求内の重要トークンを選び、ZipCacheは保存数値を圧縮するが、異なる要求の意味的な重複を直接利用しない。

- **2025-02 · [Exploiting Sparsity for Long Context Inference: Million Token Contexts on Commodity GPUs](2025-2502.06766-exploiting-sparsity-for-long-context-inference-million-token-contexts-on.md)**  
  実装：[✓](https://github.com/ryansynk/topk-decoding) ・ リポジトリ内被引用：2  
  長文脈の推論では、モデル重みだけでなく過去のkey/valueを保持するKVキャッシュがGPUメモリを圧迫する。すべてのKVをCPUへオフロードしても、生成トークンごとに全量をGPUへ戻せばPCIe転送がボトルネックになる。特に重要なのは、100万トークン文脈のプリフィルを16GB級GPUだけで実行した研究ではないという点である。

- **2025-10 · [AsyncSpade: Efficient Test-Time Scaling with Asynchronous Sparse Decoding](2025-2510.07486-asyncspade-efficient-test-time-scaling-with-asynchronous-sparse-decoding.md)**  
  実装：[✓](https://github.com/UNITES-Lab/AsyncSpade) ・ リポジトリ内被引用：1  
  疎注意で参照トークン数を減らしても、現在のクエリを計算してから参照ページを選ぶ方式では、選別処理が注意計算の直前に直列化される。長文推論の性能を比較する際には、生成品質を維持したまま演算量を減らせるかと、実際のトークン生成遅延が短くなるかを分けて見る必要がある。

- **2025-08 · [Accelerating LLM Inference via Dynamic KV Cache Placement in Heterogeneous Memory System](2025-2508.13231-accelerating-llm-inference-via-dynamic-kv-cache-placement-in-heterogeneous-memory-system.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  大規模言語モデルのデコード段階では、過去トークンの鍵・値キャッシュ（KV キャッシュ）を繰り返し参照するため、メモリ帯域が処理率を制約しやすい。ただし、これは実用可能な予測スケジューラの実測高速化ではなく、未来を知る理想条件での性能改善余地を示す。

- **2025-03 · [FastCache: Optimizing Multimodal LLM Serving through Lightweight KV-Cache Compression Framework](2025-2503.08461-fastcache-multimodal-kv-compression-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  軽量な画像/テキスト別KV圧縮と、プリフィル・圧縮・デコードをメモリ量に応じて動的バッチ化するメモリプールを統合し、TTFT最大19.3倍短縮・スループット最大12.1倍を達成する。

- **2025-12 · [KVReviver: Reversible KV Cache Compression with Sketch-Based Token Reconstruction](2025-2512.17917-kvreviver-reversible-kv-cache-compression-with-sketch-based-token-recons.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  長文LLMの推論では、Transformerの各層が過去トークンのKey/Value（KV）を保持するため、系列長と同時要求数に比例してGPUメモリを消費する。H2OやSnapKVなどのトークン選択方式は、過去の注意重みから重要と推定したKVだけを残し、それ以外を捨てる。

- **2025-10 · [HA-RAG: Hotness-Aware RAG Acceleration via Mixed Precision and Data Placement](2025-2510.20878-ha-rag-hotness-aware-rag-acceleration-via-mixed-precision-and-data-place.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  HA-RAGは、検索拡張生成（RAG）で繰り返し参照される外部文書のKVキャッシュを、検索頻度に応じた数値形式とメモリ階層の組合せで管理する推論システムである。

- **2025-07 · [Boosting Long-Context Information Seeking via Query-Guided Activation Refilling](2025-dfdc64e55769-boosting-long-context-information-seeking-via-query-guided-activation-re.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  文脈を要約代理する小さなL1 KVキャッシュと詳細なL2 KVキャッシュに分け、質問との注意スコアで必要なL2区間だけをL1へ戻してデコードすることで、原生窓を超える長文脈を少ないGPUメモリと遅延で扱う二層キャッシュ方式。

- **2025-02 · [Round Attention: A Novel Round-Level Attention Mechanism to Accelerate LLM Inference](2025-2502.15294-round-attention-a-novel-round-level-attention-mechanism-to-accelerate-ll.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  対話型LLMを長期間利用すると、過去の質問・回答を含むKVキャッシュが増え、GPUメモリ容量とCPUからの転送帯域が推論の制約になる。通常のトークン単位KV圧縮や選択は、注意スコアを層ごとに評価したり、小さなKV片を何度も転送したりする費用を生む。

### 3年前（2024-01〜2024-12）

- **2024-05 · [CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion](2024-2405.16444-cacheblend-fast-rag-kv-cache-fusion.md)**  
  実装：[✓](https://github.com/LMCache/LMCache) ・ リポジトリ内被引用：276  
  複数RAG文書の事前計算KVを連結し、交差注意の影響が大きい5〜18%程度のトークンだけを層ごとに再計算する方式。SSD読出しと再計算を重ね、完全再計算比でTTFTを2.2〜3.3倍短縮した。

- **2024-10 · [ShadowKV: KV Cache in Shadows for High-Throughput Long-Context LLM Inference](2024-2410.21465-shadowkv-low-rank-key-value-offload.md)**  
  実装：[✓](https://github.com/ByteDance-Seed/ShadowKV) ・ リポジトリ内被引用：163  
  ShadowKVはキーを低ランク要約と代表値としてGPUに残し、値だけCPUへ置いて重要チャンクの値を選択転送し、長文KVの容量とPCIe転送量を減らす方式。

- **2024-02 · [InfLLM: Training-Free Long-Context Extrapolation for LLMs with an Efficient Context Memory](2024-2402.04617-infllm-training-free-long-context-extrapolation-for-llms-with-an-efficie.md)**  
  実装：[✓](https://github.com/thunlp/InfLLM) ・ リポジトリ内被引用：122  
  InfLLMは、短い文脈長で事前学習された大規模言語モデル（LLM）を、重みの追加学習なしに非常に長い入力へ適用する方式である。

- **2024-10 · [EPIC: Efficient Position-Independent Caching for Serving Large Language Models](2024-2410.15332-epic-position-independent-caching.md)**  
  実装：[✓](https://github.com/DerekHJH/epic) ・ リポジトリ内被引用：81  
  独立事前計算した文書チャンクを位置に依存せず再利用し、連結時は各チャンク先頭の少数トークンだけを再計算して注意シンクを修正することで、CacheBlend比で最大8倍の初回トークン時間短縮と7倍のスループットを得る。

- **2024-11 · [NEO: Saving GPU Memory Crisis with CPU Offloading for Online LLM Inference](2024-2411.01142-neo-saving-gpu-memory-crisis-with-cpu-offloading-for-online-llm-inference.md)**  
  実装：[✓](https://github.com/NEO-MLSys25/NEO) ・ リポジトリ内被引用：67  
  オンラインの大規模言語モデル推論では、要求をまとめて実行することでGPUの行列積を効率化できる。MLSys 2025正式論文は、同一ホストのCPUを使う条件で、GPUのみの実行と比べてT4で最大7.5倍、A10Gで最大26%、H100で最大14%の処理率改善を報告する。

- **2024-03 · [FastDecode: High-Throughput GPU-Efficient LLM Serving using Heterogeneous Pipelines](2024-2403.11421-fastdecode-high-throughput-gpu-efficient-llm-serving-using-heterogeneous-pipelines.md)**  
  実装：✓ ・ リポジトリ内被引用：54  
  FastDecodeは、言語モデルの逐次生成で巨大化する鍵・値キャッシュ（KVキャッシュ）をGPU外へ置くだけでなく、キャッシュを読む注意計算そのものを複数のCPUノードへ移す推論配信システムである。

- **2024-10 · [Fast State Restoration in LLM Serving with HCache](2024-2410.05004-hcache-fast-state-restoration-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：39  
  GPUから追い出した会話状態を、巨大なKVキャッシュそのものでも元トークン列でもなく中間活性として保存し、I/Oと再計算を重ねて高速にKVへ復元する状態再利用方式。

- **2024-12 · [ArkVale: Efficient Generative LLM Inference with Recallable Key-Value Eviction](2024-001c0516e00c-arkvale-efficient-generative-llm-inference-with-recallable-key-value-evi.md)**  
  実装：[✓](https://github.com/pku-liang/ArkVale) ・ リポジトリ内被引用：34  
  大規模言語モデル（Large Language モデル; LLM）が長い文章を扱うと、注意機構の鍵・値キャッシュ（Key-Value キャッシュ; KVキャッシュ）は入力文脈の長さと同時処理要求数に比例して増える。

- **2024-09 · [InstAttention: In-Storage Attention Offloading for Cost-Effective Long-Context LLM Inference（preprint: InstInfer）](2024-2409.04992-instattention-instinfer-in-storage-attention-offloading.md)**  
  実装：✓ ・ リポジトリ内被引用：34  
  InstAttention（プレプリント名InstInfer）は、長文脈・大バッチの大規模言語モデル推論で、鍵・値キャッシュをSSDへ退避するとGPUへの読戻し転送が律速になる問題を扱う。OPT-13BをNVIDIA A6000と組み合わせた評価では、従来のSSD退避システムFlexGenと比べて最大11.1倍の処理量を報告する。

- **2024-10 · [Compute Or Load KV Cache? Why Not Both?](2024-2410.03065-cake-compute-or-load-kv-cache.md)**  
  実装：✓ ・ リポジトリ内被引用：31  
  Cakeは保存済み接頭辞KVの先頭をGPUで再計算し末尾をストレージから逆順読込みし、両方をチャンク並行化してTTFTを支配する計算・I/O待ちを減らす方式。

- **2024-11 · [KVPR: Efficient LLM Inference with I/O-Aware KV Cache Partial Recomputation](2024-2411.17089-kvpr-efficient-llm-inference-with-io-aware-kv-cache-partial-recomputation.md)**  
  実装：[✓](https://github.com/chaoyij/KVPR) ・ リポジトリ内被引用：25  
  ホスト側へ退避した過去トークンの鍵と値について、一部は小さい入力活性値だけを送って計算装置側で作り直し、残りはその間に転送することで、接続バス待ちを計算へ置き換える無損失な方式である。

- **2024-11 · [Pie: Pooling CPU Memory for LLM Inference](2024-2411.09317-pie-pooling-cpu-memory-for-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：24  
  Pieが扱う問題は、言語モデル推論で鍵・値キャッシュ（KVキャッシュ）をGPUの高帯域メモリからCPUメモリへ退避すると、同時処理可能な要求は増えるものの、必要時の読み戻しが逐次生成を停止させることである。物理GPU KV領域が同じvLLMとの比較では、ShareGPTで最大1.9倍、Alpacaで最大1.5倍の処理能力を示す。

- **2024-11 · [Do Large Language Models Need a Content Delivery Network?](2024-2409.13761-do-large-language-models-need-a-content-delivery-network.md)**  
  実装：[✓](https://github.com/LMCache/LMCache) ・ リポジトリ内被引用：13  
  外部知識を毎回文章としてプリフィルするのではなく、その文章をモデルが一度処理して得たKVキャッシュを「配送できる知識オブジェクト」として扱う。

- **2024-07 · [Aqa (Aqua): Network-Accelerated Memory Offloading for LLMs in Scale-Up GPU Domains](2024-2407.21255-aqua-network-accelerated-memory-offloading-for-llms-in-scale-up-gpu-domains.md)**  
  実装：[✓](https://github.com/aquaml/aqua) ・ リポジトリ内被引用：12  
  一覧用要約：Aqa（リポジトリではAqua）は同一NVLink/NVSwitch領域内の余剰GPUメモリを、他の推論ジョブのKVキャッシュや推論状態の高速退避先として貸し借りする。貸し手・借り手の事前分類、モデル配置、弾力的テンソル管理、公平な先取りスケジューリングを組み合わせ、要求集中時の初回応答時間と処理率を改善する。

- **2024-11 · [Memorize Step by Step: Efficient Long-Context Prefilling with Incremental Memory and Decremental Chunk](2024-fa73d8b64a60-memorize-step-by-step-efficient-long-context-prefilling-with-incremental.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  既存の反復圧縮方式は文書を複数の入力塊へ分け、圧縮済みKVを一定サイズのメモリとして引き継ぐ。NVIDIA A800上のLLaMA2-7BとSnapKVを用いた条件では、固定サイズのメモリ方式に比べて初回トークン時間（Time To First Token; TTFT）を最大1.45倍改善し、GPUメモリを最大23.3%削減した。

### 4年前（2023-01〜2023-12）

- **2023-10 · [CacheGen: KV Cache Compression and Streaming for Fast Large Language Model Serving](2024-2310.07240-cachegen.md)**  
  実装：[✓](https://github.com/UChi-JCL/CacheGen) ・ リポジトリ内被引用：231  
  KVキャッシュを差分・層別量子化・算術符号化で転送用ビットストリーム化し、帯域適応ストリーミングで長文脈再利用のTTFTを削減する。

- **2023-11 · [Prompt Cache: Modular Attention Reuse for Low-Latency Inference](2023-2311.04934-prompt-cache.md)**  
  実装：[✓](https://github.com/yale-sys/prompt-cache) ・ リポジトリ内被引用：218  
  複数要求で再利用されるプロンプト断片のKV状態をモジュール単位で事前計算し、位置整合を保って合成することで初回トークン遅延を削減する。
<!-- survey:auto:end -->
