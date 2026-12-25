# Edge / On-device LLM Systems

スマートフォン、個人PC、edge deviceなど、**VRAM・RAM・memory bandwidth・電力に厳しい制約がある環境でLLMを実行する**ためのsystem研究をまとめる。

<!-- survey:auto:start -->
## 自動生成の論文一覧（217本）

[この系統だけ検索](https://uni042.github.io/llm-paper-summary/inference/08-edge-on-device-llm-systems/)

分類は相互排他的。直近12か月は公開年月ベース（現在は **2026-01〜2026-12**）。直近12か月でリポジトリ内被引用が1件以上ある論文は注目枠へ分離し、それ以前は現在月から12か月単位の「2年前」「3年前」…に分け、各区分内を引用数順に並べる。「リポジトリ内被引用」は収録済み別論文の一次資料の参考文献欄を構造化した `references` から、同一リポジトリ内論文への参照を数える。
「実装」は論文メタデータで明示されたコード／実装情報のみを表示し、未確認は `—` とする。

### 注目：直近12か月・リポジトリ内で被引用（2026-01〜2026-12）

- **2026-05 · [An Efficient Context Management System for On-Device LLMaaS (Libra; preprint: LLM as a System Service on Mobile Devices)](2024-2403.11805-llm-as-a-system-service-on-mobile-devices.md)**  
  実装：✓ ・ リポジトリ内被引用：21  
  アプリを切り替えるたびに履歴全体を再計算するか、ディスクへ退避したKVを読み戻すと、次の生成開始までの待ち時間が長くなる。正式出版版の実機評価では、一律8ビット圧縮を伴うチャンク退避方式に対し、コンテキスト切替遅延を最大20倍、平均9.7倍削減した。

- **2026-08 · [FreeToken: Efficient Edge-Native MoE Serving with Bandwidth-Adaptive Execution](2026-2608.16157-freetoken-efficient-edge-native-moe-serving-with-bandwidth-adaptive-execution.md)**  
  実装：[✓](https://github.com/FlashML-org/FreeToken) ・ リポジトリ内被引用：14  
  FreeTokenは、混合専門家モデル（Mixture of エキスパート、MoE）の全専門家重みがGPUメモリに収まらない場合に、GPU・CPU・主記憶・PCIeを一つの推論基盤として使うローカル配信システムである。

- **2026-06 · [Achieving Cloud-Grade SLOs for Local Mixture-of-Experts Inference through CPU-GPU Hybrid Design](2026-2606.10493-achieving-cloud-grade-slos-for-local-mixture-of-experts-inference-through-cpu-gpu-hybrid-design.md)**  
  実装：✓ ・ リポジトリ内被引用：12  
  巨大MoEのCPU計算・DRAM帯域律速に対し、入力処理は必要重みをGPUへ細粒度転送し、生成はCPU専門家計算とGPU注意を重ねて元精度を保つ方式。

- **2026-04 · [MemExplorer: Navigating the Heterogeneous Memory Design Space for Agentic Inference NPUs](2026-2604.16007-memexplorer-navigating-the-heterogeneous-memory-design-space-for-agentic-inference-npus.md)**  
  実装：✓ ・ リポジトリ内被引用：11  
  SRAM/HBM/LPDDR/GDDR/HBFを統一モデル化し、プリフィル/デコードNPUとメモリ階層を共同探索して、基準NPU比でプリフィル最大2.3倍・デコード最大1.93倍の電力効率を得る。

- **2026-05 · [Agent-X: Full Pipeline Acceleration of On-device AI Agents](2026-2605.10380-agent-x-full-pipeline-acceleration-of-on-device-ai-agents.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  Agent-Xは、端末内で実行する大規模言語モデル（LLM）エージェントの遅延を、入力事前充填（プリフィル）と逐次生成（デコード）の両段階から削減する方式である。原著はTinyAgent-7BとMac mini M4 Proの実機を用い、エージェント全体で平均1.61倍の高速化を示す。

- **2026-03 · [FastTTS: Accelerating Test-Time Scaling for Edge LLM Reasoning](2026-2509.00195-fasttts-accelerating-test-time-scaling-for-edge-llm-reasoning.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  生成モデルと過程評価モデルを1枚のGPUに載せる場合には、両者へのKV領域の配分も難しい。FastTTSはこの三つの資源問題に対応する配信システムである。論文の主評価は単一のRTX 4090（24GB）で、AIME2024とAMC2023の数学問題を対象に、複数の生成器・検証器の組合せと探索枝数を比較する。

- **2026-09 · [mzCache: On-Device LLM Memory Management under Multitasking](2026-2609.01338-mzcache-on-device-llm-memory-management-under-multitasking.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  スマートフォンで大規模言語モデル（LLM）を端末内実行すると、モデル重みだけでなく、会話履歴を再計算せずに利用する鍵・値キャッシュ（KVキャッシュ）が長時間RAMを占有する。mzCacheはこの問題を、端末での退避後の復帰時間を最小化するメモリ管理として扱う。

- **2026-01 · [Native LLM and MLLM Inference at Scale on Apple Silicon](2026-2601.19139-native-llm-and-mllm-inference-at-scale-on-apple-silicon.md)**  
  実装：[✓](https://github.com/waybarrios/vllm-mlx) ・ リポジトリ内被引用：6  
  Apple SiliconはCPUとGPUが同じ物理メモリを利用する統合メモリ構成を持つため、一般的な独立GPU環境とはモデル重みや中間状態の管理条件が異なる。

- **2026-06 · [VLMCache: Efficient On-Device Vision-Language Model Inference](2026-35c4f3816b37-vlmcache-efficient-on-device-vision-language-model-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：5  
  VLMCacheは、UIエージェントや視覚質問応答のように連続フレームを処理する視覚言語モデルで、毎フレームの視覚入力を最初から入力処理するため初回トークン時間が長くなる問題を扱う。提案法は安定した背景ブロックと変化した前景ブロックを意味的に分離し、背景を再利用可能なKVキャッシュ接頭辞として並べ、前景だけを再計算する。

- **2026-12 · [LOON: Efficient Self-Speculative Decoding for Looped Language Models on Mobile NPUs](2026-2612.05572-loon-efficient-self-speculative-decoding-for-looped-language-models-on-m.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  モバイルNPU上のループ型言語モデル向け自己投機デコーディングに対し、ステップ単位の重みパイプライン（StepPack）・ラウンド単位ネイティブKV配置（RoundKV）・タイル余剰行による早期修復（TileCheck）で最大3.94倍高速化する学習不要システム。

- **2026-09 · [BigMoMo: Efficient Inference of Large-Scale MoE with Speculative Decoding on Mobile Devices](2609.14643.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  投機的復号の複数トークン窓でエキスパート再利用・フラッシュ連続読出し・NPU計算との移動重畳を行い、30B級MoEのスマホ推論を平均4.83倍高速化する。

- **2026-05 · [Llamas on the Web: Memory-Efficient, Performance-Portable, and Multi-Precision LLM Inference with WebGPU](2026-2605.20706-llamaweb.md)**  
  実装：[✓](https://github.com/ggml-org/llama.cpp) ・ リポジトリ内被引用：3  
  LlamaWebは静的メモリ計画、端末適応型WebGPUカーネル、量子化対応をllama.cppへ統合し、ブラウザ推論のメモリ消費とデコード性能を改善する。

- **2026-05 · [Lever：スマートフォン向けフラッシュ常駐LLMの投機的推論](2026-2605.16786-lever-speculative-llm-inference-on-smartphones.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  OnePlus 12上の測定では、フラッシュ常駐標的モデルの検証時間のうち約78〜93%を入出力が占める条件があり、演算高速化だけではこの待ち時間を解消できない。Leverは投機的復号（投機的復号）を「サーバGPUで標的モデルの計算回数を減らす方式」ではなく、「フラッシュ常駐モデルの呼出し回数を複数トークンへ償却する方式」として再設計する。

- **2026-10 · [Stepped MoE: Segment-Level Routing with Configurable Inference Complexity](2026-2610.07348-stepped-moe-segment-level-routing-with-configurable-inference-complexity.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  区間ごとに全層の専門家を一括選択して固定し、入れ替えの入出力を消しながら、1つのモデルから活性1Bから4Bまでを選べるようにした、端末向けの専門家混合構造。

- **2026-09 · [PELM: Power Efficient On-Device LLM Inference with Speculative Decoding and Dynamic Voltage Frequency Scaling](2026-2609.09662-pelm-speculative-decoding-dvfs.md)**  
  実装：[✓](https://github.com/imec-nu/PELM) ・ リポジトリ内被引用：2  
  DVFS・自己投機的デコード・可変検証深度を深層強化学習で共同制御し、端末LLMで最大23.1%高速化・52.4%エネルギー削減を達成する。

- **2026-06 · [EnerInfer: Energy-Aware On-Device LLM Inference](2026-2606.23001-enerinfer-energy-aware-on-device-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  NPU・DDR周波数をモデル構造予測と熱制御で動的調整し、生成速度のQoEを守りながら端末内LLMの復号エネルギー効率を最大65%改善。

- **2026-06 · [Efficient On-Device Diffusion LLM Inference with Mobile NPU](2026-2606.13740-llada-cpp-mobile-npu-diffusion-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  スマートフォンNPU向けに多ブロック投機復号、CPU側の疎な改訂、NPU可視メモリの交換最適化を統合し、LLaDA-8Bを接頭辞KV再利用付きCPU基準比17～42倍高速化する。

- **2026-04 · [Efficient Mixture-of-Experts LLM Inference with Apple Silicon NPUs](2026-2604.18788-npumoe-apple-silicon-npu-moe-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  NPUMoEは、Apple NPUで動的な専門家選択を固定容量のグループと共有計算グラフへ変換し、頻出群を常駐させて小粒度実行とCPU同期を減らす方式。

- **2026-10 · [BitLLM: Efficient Low-Bit, Conversion-Hiding LLM Decoding on Mobile GPUs](2026-2611.00547-bitllm-efficient-low-bit-conversion-hiding-llm-decoding-on-mobile-gpus.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  モバイルGPU特有の2次元テクスチャメモリと低ビットALU制約に対し、レイアウト効率代理指標に基づくKVキャッシュの追記型セグメント切替、RGBAレーン整合パッキング、および逆量子化を後段へ隠蔽する整数パイプラインを統合し、既存エンジン比最大1.78倍の高速化と長文脈時の階段状遅延スパイク解消を実証した。

- **2026-09 · [ThermE: Predictive Management of Shared Thermal Headroom for Sustained LLM Inference on Thermally Constrained Edge SoCs](2026-2610.00267-therme-predictive-management-of-shared-thermal-headroom-for-sustained-ll.md)**  
  実装：[✓](https://anonymous.4open.science/r/ThermE-codebase-D37B/) ・ リポジトリ内被引用：1  
  候補操作の発熱を事前に見積もり、熱余裕を予測して周波数設定とトークン上限を不確実さ込みで選ぶことで、共有冷却のエッジSoC上でvLLM比で最初のトークンまでの時間を40.55パーセント減らし、品質目標違反率を5.70パーセントまで下げた実行系の研究。

- **2026-09 · [PastForward: Faster On-Device GUI Agents via Computational Experience Reuse](2026-2609.32166-pastforward-faster-on-device-gui-agents-via-computational-experience-reu.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  過去の出力隠れ状態索引による無損失マルチトークン検証デコード、画面遷移記憶を用いた操作待ち時間中の投機的次ステップ推論、およびRoPE回転補正によるローリング画像KV引継ぎを統合し、エッジ実機GUIエージェントを1.63〜2.36倍高速化したシステム。

- **2026-09 · [MCSched: Memory-Controller-Aware Scheduling for Embodied LLM Workloads on NVIDIA Jetson](2026-fd0d3fa4e564-mcsched-memory-controller-aware-scheduling-for-embodied-llm-workloads-on-nvidia-jetson.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Jetson統合メモリの隠れた帯域競合を監視し、締切危険時だけ背景LLMを一時停止してロボット処理を保護する軽量実行時スケジューラ。

- **2026-09 · [FoldQuantVLA: Native Low-Bit Quantization of Vision-Language-Action Models via Consistent Folding](2026-2609.24433-foldquantvla-native-low-bit-quantization-of-vision-language-action-models-via-consistent-folding.md)**  
  実装：[✓](https://github.com/cair-vinuni/FoldQuantVLA) ・ リポジトリ内被引用：1  
  VLAの共有活性値変換を校正から重み丸め、TensorRT実行まで一貫させる学習後量子化を設計し、W4A4でOrin上の推論を浮動小数点TensorRT比1.20〜1.33倍に高速化した。

- **2026-08 · [Hydra: Phase-Aware Workload Characterization of LLM Inference across Edge SoC Generations, Backends, and Quantization Levels](2026-2608.25053-hydra-phase-aware-workload-characterization-of-llm-inference-across-edge.md)**  
  実装：[✓](https://github.com/amirtaherin/hydra) ・ リポジトリ内被引用：1  
  Hydraは、エッジ向け統合SoCで動く大規模言語モデル（LLM）の推論を、事前充填（プリフィル）と復号（デコード）という二つの処理区間に分け、実行時間・CPU/GPU活動・主記憶帯域・電力・消費エネルギー・温度を対応付ける計測・解析基盤である。

- **2026-08 · [EdgeXpert: An Edge Device for Memory-Efficient LLM Inference with Mixture-of-Experts and Speculative Decoding](2026-2608.05303-edgexpert-moe-speculative-decoding.md)**  
  実装：[✓](https://doi.org/10.5281/zenodo.21481269) ・ リポジトリ内被引用：1  
  MoEと投機的復号の併用で増える専門家外部メモリアクセスを、プリフィルの共有専門家再利用とデコードの深さ認識チャネル統合で直接削減するエッジ向け協調設計。

- **2026-07 · [UltraViT: Latency-Optimized On-device Vision Encoder for Large Vision-Language Models](2026-2607.23373-ultravit-latency-optimized-on-device-vision-encoder-for-large-vision-lan.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Galaxy S25 Ultra実機NPUの遅延実測に基づいて段階ごとに異種空間ミキサを組み合わせたピラミッド視覚エンコーダと密蒸留・LLM生成事前学習により、FastVLM比1.7倍速と高精度な端末LVLM推論を実現する。

- **2026-07 · [LightMoE: Task-Aware Expert Availability Management for Memory-Efficient MoE-LLM Inference](2026-b91ae66e6514-lightmoe-task-aware-expert-availability-management-for-memory-efficient-.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  頻度で選んだ常駐エキスパート集合、欠けたエキスパートを似た常駐エキスパートへ入出力なしで振り替えるリダイレクト、タスク変化への粗粒度の入替えで、エッジ向けMoE推論のメモリと精度と遅延を両立させる枠組みLightMoE。

- **2026-07 · [HeteroMosaic: Exposing and Exploiting Heterogeneous Execution Opportunities for Energy-Efficient Edge LLM Inference](2026-2607.12839-heteromosaic-exposing-and-exploiting-heterogeneous-execution-opportuniti.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  近年の端末向けシステムオンチップ（SoC）には、CPU、内蔵画像処理装置（integrated GPU、iGPU）、神経処理装置（NPU）が同居し、同じ主記憶を共有するものがある。原著はAMD Ryzen AIの3機種を用いて、事前充填（プリフィル）で内蔵GPU単独比の平均速度向上率をそれぞれ約2.30倍、1.50倍、1.17倍と報告する。

- **2026-06 · [Spike-Aware INT8 Execution for Spiking Language Models on Commodity CPUs](2026-2606.03026-spike-aware-int8-execution-for-spiking-language-models-on-commodity-cpus.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  874Mスパイキング言語モデル向けに、二値スパイク射影は列優先INT8の乗算なし整数加算、連続射影は行優先内積へ分離するC++/AVX2ランタイムを実装し、汎用CPU（Ryzen 7 5800X）でFP32比2.37倍・4スレッド47.90 トークン/sを達成しINT4展開劣化やARM実測電力の限界も検証した。

- **2026-06 · [Multi-Objective Structured Pruning of LLMs for Latency and Model Size Optimization](2026-2607.22583-multi-objective-structured-pruning-of-llms-for-latency-and-model-size-op.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  層単位の除去を性能損失と実測遅延の多目的進化探索で決め、残りの刈り込み予算を並列ベイズ最適化で層ごとに配分する2段階の構造化枝刈りで、同率の既存手法より精度を保ちながらA100とJetson Nanoの両方で最速の遅延を出した研究。

- **2026-06 · [E2LLM: Towards Efficient LLM Serving in Heterogeneous Edge/Fog Environments](2026-2606.03770-e2llm-heterogeneous-edge-fog-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  E2LLMは異種端末を入力処理用・生成用の複製群に分け、各群の連続層を端末へ再配置し、層・帯域・負荷の最遅段を抑える分散サービング方式。

- **2026-05 · [VitaLLM: A Versatile and Tiny Accelerator for Mixed-Precision LLM Inference on Edge Devices](2026-2605.00320-vitallm-a-versatile-and-tiny-accelerator-for-mixed-precision-llm-inferen.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  3値×INTとINT8注意を共有Booth演算器とヘッド単位パイプライン、比較器レス疎注意LOPで統合し、0.214 mm²・59 mWで3B BitNetを72.46 tok/sで動かすエッジアクセラレータ。

- **2026-05 · [Quant.npu: Enabling Efficient Mobile NPU Inference for on-device LLMs via Fully Static Quantization](2026-2605.20295-quant-npu-enabling-efficient-mobile-npu-inference-for-on-device-llms-via.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  QualcommのHexagon系NPUは、整数行列積の高速化と規則的な量子化に適した専用回路を持つ。SM8650実機ではW4A8構成がExecuTorchのW4A16構成より最大15.1%低遅延となり、Llama-3.2-3B-InstructのW4A8では従来の回転方式より精度が大きく改善した。

- **2026-04 · [Unlocking the Edge deployment and ondevice acceleration of multi-LoRA enabled one-for-all foundational LLM](2026-2604.18655-ondevice-multilora-runtime.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  実行時LoRA入力・NPU向け最適化・並行生成・自己投機的復号を統合し、Galaxy S24/S25で多用途LLMを単一グラフ展開する。

- **2026-04 · [SWARM-LLM: Collaborative Inference for Edge-based Small Language Models](2026-2606.14711-swarm-llm-collaborative-inference-for-edge-based-small-language-models.md)**  
  実装：[✓](https://github.com/mdahshan/swarm_llm) ・ リポジトリ内被引用：1  
  不確実性と安全性でクエリを振り分け、エッジの小規模モデルの群れで答えられない分だけクラウドの大きなモデルを召喚し、クラウド利用を約4分の1に抑える協調推論の制御層。

- **2026-04 · [EdgeFlow: Fast Cold Starts for LLMs on Mobile Devices](2026-2604.09083-edgeflow-fast-cold-starts-mobile-llms.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  モバイルLLMのコールドスタートで浪費されるフラッシュ帯域を、重要度別の可変精度量子化・SIMD向け重み格納・CPU/NPU協調実行で削減し、同等精度条件の初回応答を最大4.07倍高速化する。

- **2026-03 · [MobileLLM-Flash: Latency-Guided On-Device LLM Design for Industry Scale Deployment](2026-2603.15954-mobilellm-flash-latency-guided-on-device-llm-design-for-industry-scale-d.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  携帯電話の実測遅延を探索へ直接組み込む枝刈り型の構造探索で、浅く広く注意を間引いた端末向けモデル族を作り、入力処理1.8倍・生成1.6倍の高速化と品質向上を両立した。

- **2026-03 · [ConsRoute: Consistency-Aware Adaptive Query Routing for Cloud-Edge-Device Large Language Models](2026-2603.21237-consroute-consistency-aware-adaptive-query-routing-for-cloud-edge-device.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  応答間の意味的一致を教師信号にし、デバイス側モデルのプリフィル隠れ状態を再利用する軽量予測器とクラスタ別ベイズ最適化閾値で、3層協調推論のルーティングを適応化した研究。

### 直近12か月・未被引用（2026-01〜2026-12）

- **2026-12 · [Resource-Constrained LLM Inference in Edge Computing Systems with Provable Guarantees](2026-2612.23325-resource-constrained-llm-inference-in-edge-computing-systems-with-provab.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エッジLLM推論の資源予算制約下で、未知コストのオンライン線形回帰と2セグメント類似度キャッシュをLyapunov drift-plus-penaltyに統合し、理論的な予算満足・最適性保証付きで固定レート比較対象比最大約7pt（相対23%）の精度改善を達成した。

- **2026-12 · [Optimizing LLM Inference on Heterogeneous Edge SoCs with Operator-Level Controls](2026-2612.05714-optimizing-llm-inference-on-heterogeneous-edge-socs-with-operator-level-.md)**  
  実装：[✓](https://anonymous.4open.science/r/llamacppAEE3/) ・ リポジトリ内被引用：0  
  エッジSoC上のCPU・NPU混載LLM推論において、行列積の形状別実測と活性化バッファ共有を含むメモリ制約下のILP／ナップサック配置最適化により、全18条件でプリフィル・デコードを高速化する手法（DATE 2027）。

- **2026-12 · [MORE-MoE: Memory-Optimized Route Expansion for Collaborative MoE Inference at the Edge](2026-2612.20491-more-moe-memory-optimized-route-expansion-for-collaborative-moe-inferenc.md)**  
  実装：[✓](https://github.com/Lauchlan-Pan/MORE-MoE) ・ リポジトリ内被引用：0  
  基盤となるOD-MoEは、本体モデルの量子化した複製であるシャドウモデルを別ノードで先行実行し、シャドウのルーティング決定から本体が必要とする専門家を予測して先読みする枠組みを持つ。

- **2026-12 · [Harvest Early, Cool Late: Thermal-Aware LLM Co-Serving for Tool-Calling Agents on Fanless Devices](2026-2612.28004-harvest-early-cool-late-thermal-aware-llm-co-serving-for-tool-calling-ag.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ファンレスノートPC（Apple M4 MacBook Air）でツール待ち中のバックグラウンド推論全埋めがDVFS熱低下（1470→933 MHz）で復帰後TTFTを41.5%悪化（うち72%がGPU返却後）させ、かつ待機序盤の冷却が再開で92%以上打ち消される現象を解明し…

- **2026-12 · [BlinkAgent: Rethinking On-Device VLM Inference for Low-Latency Mobile GUI Agents](2026-2612.26032-blinkagent-rethinking-on-device-vlm-inference-for-low-latency-mobile-gui.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Galaxy S26 Ultra等のスマホNPU上で動くGUIエージェントが1タスク26〜95秒も要する要因を実機プロファイリングした結果、推論時間が79.6%以上を占め、特にプリフィルの過剰な視覚トークン（65〜88%）とNPUでも1.14倍しか速くならない自己回帰デコード（中央値35〜98回）が律速であると特定した。

- **2026-12 · [BASIL: Breaking the Autoregressive Bandwidth Limit with Co-Designed Speculative Inference on Edge FPGAs](2026-2612.19859-basil-breaking-the-autoregressive-bandwidth-limit-with-co-designed-specu.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ブロック拡散による並列ドラフトと対象検証とプリフィルを、重みをブロードキャストする複数トークン処理エンジンへ統合し、ブロックサイズをエンジン数に合わせて重み読みをブロックあたり1回に抑えることで、エッジFPGAのデコード帯域上限を最大4.33倍上回るBASILを提案した。

- **2026-11 · [SGA-Sparse: Training Native SwiGLU Gates for Activation-Sparse and Low-Bit LLMs](2026-2611.11223-sga-sparse-training-native-swiglu-gates-for-activation-sparse-and-low-bi.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  SwiGLUの元のゲートを固定予算ルータとして全パラメータ学習し、学習なしでは劣るゲート信号が学習後に最良のルーティング信号へ逆転することを示して、補助ルータなしでFFNの75から85パーセントのスパース化と低ビット量子化の併用を等価ビット幅のパレート前線で示した活性値スパース学習。

- **2026-11 · [MixFold: Sub-4-Bit Mixed-Precision LLM Inference via Output-Channel Grouping on Mobile NPUs](2026-2611.26976-mixfold-sub-4-bit-mixed-precision-llm-inference-via-output-channel-group.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  モバイルNPUで3ビットと完全対称2ビットの重みを展開せずネイティブ整数演算で実行する折り畳みと、タイル整合な出力チャネルグループ単位の混合精度を組み合わせ、llama.cpp比でデコード最大1.41倍とエネルギー効率最大4.3倍を実現するモバイル推論手法。

- **2026-11 · [LazyWeights: Decode-on-Demand Edge LLMs](2026-2611.17108-lazyweights-decode-on-demand-edge-llms.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  GPTQ量子化コードのエントロピーを下げて32レーン並列ハフマン符号化しDRAM・L2間の小型復号器で無改変GPUカーネルへ供給することで、同一品質のllama.cpp比5.7〜31.4%小型化と最大54%の高速化を達成するLazyWeightsを提案した。

- **2026-11 · [HyCoInfer: Cloud-Edge Collaborative Inference for Large Language Models on Heterogeneous GPU-FPGA Architectures](2026-2611.22086-hycoinfer-cloud-edge-collaborative-inference-for-large-language-models-o.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  プリフィルをクラウドGPU、デコードをGPUとエッジFPGAへ分ける分離型サービングで、FPGA容量を織り込んだ役割分担と帯域適応型のKV圧縮と層単位転送により、500Mbps回線の長文質問応答でクラウドのみ比グッドプット4.11倍と遅延56.2パーセント減を出す協調推論システム。

- **2026-11 · [Enabling Large Model Inference in Dynamic and Heterogeneous Mobile Robots by Incorporating Collaborative Inference and Model Context Protocol](2026-b9ab191b4bfd-enabling-large-model-inference-in-dynamic-and-heterogeneous-mobile-robot.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  移動ロボットとエッジサーバの協調推論をMCPで統制する枠組み。登録・ハートビートによる発見、資源量に応じたモデル大小の切替、離脱予測に基づく分割の事前複製を備え、8BモデルでTTFTを0.956秒から0.565秒へ、離脱後の復旧待ちを19.802秒から0.003秒へ短縮した実機検証。

- **2026-11 · [Choosing Quantized Code LLMs by File Size and Energy per Solved Task](2026-2611.17605-choosing-quantized-code-llms-by-file-size-and-energy-per-solved-task.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ローカル実行するコードLLMの量子化ファイルを、表示ファイルサイズの予算ごとに、解題あたりエネルギーで価格付けして選ぶ実測ガイド。大きなモデルを低精度化する経験則は実効3.16ビットの7B-q2Kでは割に合わず、2GBまでの予算ではq4KMが正しさとエネルギーの両面でフロンティアに残ることを示した。

- **2026-11 · [Any-Rate: Half-Bit Multi-Precision LLM Quantization with Coded Bit-Planes](2026-2611.34402-any-rate-half-bit-multi-precision-llm-quantization-with-coded-bit-planes.md)**  
  実装：[✓](https://github.com/hoonki2002/Any-Rate) ・ リポジトリ内被引用：0  
  8重みのブロックでビットプレーンをハミング符号語へ制限して0.5ビット刻みの精度を作り、モード別の誤差フィードバック目標で全モードを共同符号化することで、1つのチェックポイントから2から8ビットを読み分け、2ビットでもFP16精度の69パーセントを保つ入れ子型多精度量子化。

- **2026-10 · [TRACE: Transformer Residual Activation Codebook Encoding for Communication-efficient Distributed Edge Inference](2026-2610.22435-trace-transformer-residual-activation-codebook-encoding-for-communicatio.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  注意後残差をベクトル量子化してインデックスだけを送り、受信側は事前計算済みK/Vバッファを引いて射影計算を省略することで通信と計算を重ね、多解像度コードブックで再学習なしにビットレートを変えられるエッジ分散推論。Astra比で最大1.89ポイント高精度・1.27倍高速、通信量は非圧縮比で最大1/22,624。

- **2026-10 · [TileWeave: Heterogeneous Tiling for Sparse Prefill on Mobile SoCs](2026-2611.00408-tileweave-heterogeneous-tiling-for-sparse-prefill-on-mobile-socs.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  細かく選んだキーの塊を共有度で分け、共有の多い塊は大きなタイルで主演算器、少ない塊は画像処理器で処理する異種分担により、検索精度を比較対象の疎な注意と同等以上に保ちながら携帯電話の入力処理を最大三・二三倍速くしたと報告した。

- **2026-10 · [Shared Context, Separate Engines: Stateful Streaming Inference for Multimodal LLMs on Edge SoCs](2026-2610.35309-shared-context-separate-engines-stateful-streaming-inference-for-multimo.md)**  
  実装：[✓](https://github.com/jimmy-yilong-li/CrossInfer) ・ リポジトリ内被引用：0  
  履歴を版付き文脈として公開し、エンジン間でKV状態とプリフィル済み分枝を受け渡せるようにして、取り込みと回答を別エンジンで同時に行い、状態の場所と待ちから配置を決めることで、エッジSoCの複数エンジンを遊ばせないストリーミング推論方式。

- **2026-10 · [Seeing at the Edge: Energy Characterization of Vision-Language Model Inference on Edge Platforms](2026-2610.20136-seeing-at-the-edge-energy-characterization-of-vision-language-model-infe.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  PiとJetsonの4つの実行経路で視覚言語モデルのシステム全体エネルギーを測り、固定費と出力比例分へ分解して、NPUとGPUの有利さが出力長で逆転することを示した計測研究。

- **2026-10 · [Resuming Vision-Language Inference across Onboard Interruptions](2026-2610.29183-resuming-vision-language-inference-across-onboard-interruptions.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  衛星軌道上の電源・熱遮断で中断されるVLM推論に対し、ViT層境界・プリフィル2Dブロック境界・デコード多トークン境界のフェーズ適応チェックポイントと、階段状未完了フロンティアから動的計画法で最適復元順を決めるOrbitWeaverを構築し、最大4.07倍の高速化と実衛星2機での72時間連続稼働を実証した。

- **2026-10 · [metalSPARSE: A 2:4 Semi-Structured Sparse GEMV Kernel for Apple Silicon GPUs](2026-2611.14545-metalsparse-a-2-4-semi-structured-sparse-gemv-kernel-for-apple-silicon-g.md)**  
  実装：[✓](https://github.com/Tekraj15/metalSPARSE) ・ リポジトリ内被引用：0  
  疎演算器非搭載のApple Silicon GPU向けに、パック済み2:4重みをレジスタ内展開してSTREAM帯域96%で流すMetal GEMVカーネル群と共同学習NF4低ランク補正レシピを構築し、M2でPyTorch-MPS比3.6倍、M4でMLX比1.52倍（バイト削減上限の98%）のデコード高速化を実証した。

- **2026-10 · [Inference-Time Compute Allocation in LLMs: Dynamic Depth and Token Selection for Efficient Problem Solving](2026-4affd4cfa548-inference-time-compute-allocation-in-llms-dynamic-depth-and-token-select.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  入力の難しさとトークンの重要度を学習なしで見積り、使う層の深さとフル計算するトークンを入力ごとに配分し直す動的推論フレームワークD²TS-LLMを提案し、性能が落ちそうになると段階的にフル計算へ戻す監視付きフォールバックで、LLaMA-7BでFLOPsを58.7%削りながらスコア低下を0.68%に抑えた。

- **2026-10 · [HydraLLM: Adaptive Width Slicing for Elastic Text and Vision-Language Models](2026-2610.23455-hydrallm-adaptive-width-slicing-for-elastic-text-and-vision-language-mod.md)**  
  実装：[✓](https://github.com/tuhh-ncps/hydrallm) ・ リポジトリ内被引用：0  
  有効ヘッド数1つで埋め込みから出力ヘッドまでの幅を連動させ、単一の重みから入れ子の部分モデルを実行時に切り出す弾性推論と、静的モデルを重要度並べ替えと確率的学習で弾性化する変換手順、および視覚射影への拡張。

- **2026-10 · [HeteroVDiff: Pipelining Video Diffusion across Mobile NPU and GPU with Shared Weights](2026-2610.16244-heterovdiff-pipelining-video-diffusion-across-mobile-npu-and-gpu-with-sh.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  動画拡散モデルのノイズ除去をスマホのNPUとGPUにまたがらせる際、重みの複製と切り分け粒度の問題を、INT8重みの単一コピー共有とブロック境界での一回だけの切り分けで解き、Galaxy S25実機でNPU単独比1.35〜1.50倍のストリームスループットと約48%の重みメモリ削減を実測した研究。

- **2026-10 · [ExoMem: OS-Governed Memory for Local Large-LLM Inference on Mobile Edge Devices](2026-7db8566fe586-exomem-os-governed-memory-for-local-large-llm-inference-on-mobile-edge-d.md)**  
  実装：[✓](https://github.com/ExoMem-repository/Code) ・ リポジトリ内被引用：0  
  ところが統合メモリ（UMA: CPUとGPUが同じDRAMを共有する構成）のデバイスでは、モデルを層ごとにSSDから読み替えるスワッピング実行をしても物理メモリが想定どおりに下がらない。

- **2026-10 · [Consommé: Conditioned Token Merging for Split Inference](2026-2610.32794-consomm-conditioned-token-merging-for-split-inference.md)**  
  実装：[✓](https://github.com/Borakleon/Consomme) ・ リポジトリ内被引用：0  
  分割推論は、視覚変換器の前半を資源の限られたエッジ端末で実行し、後半をサーバで実行する方式である。分類精度は無削減の79.8%に対して78.4%で、低下は1.4ポイントにとどまる。

- **2026-10 · [Compressing Onboard Language Models for Space Robots under a Behavioral-Fidelity Requirement](2026-2610.29302-compressing-onboard-language-models-for-space-robots-under-a-behavioral-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  宇宙ロボット搭載モデル向けに、AWQ・GPTQ・AutoRoundの量子化済みモジュールを線形層ごとに組み合わせ、置換の採否を最終出力分布と参照モデルとのKLが下がるかどうかだけで決める、ラベル不要の量子化器合成方式。

- **2026-09 · [TierKV: Long-Context On-Device LLMs via Predictive Multi-Tier KV Caching](2026-2609.21172-tierkv-long-context-on-device-llms-via-predictive-multi-tier-kv-caching.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  サーバーGPUと異なりスマートフォンはOSや他アプリとDRAMを共有し、メモリ上限を超えるとプロセスが強制終了される場合がある。TierKVは、キャッシュを正確なFP16形式の階層0、低ランク圧縮したDRAM内の階層1、フラッシュへ退避した階層2に分ける。

- **2026-09 · [SymbolicLight V2: Hybrid Neuromorphic Architecture and Sparse Execution for Low-Energy Language Inference](2026-2609.09772-symboliclight-v2-hybrid-neuromorphic-architecture-and-sparse-execution-f.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  事象スパース化と連続状態を融合した194M言語モデル SymbolicLight V2 をAlveo U50C FPGAとROCK 5T ARM上で実行し、アクティブ重み行ギャザーと有効KV状態のみの転送によりU50Cで643.2 トークン/s・27.6%省電力化（RTX 5090 FP32比89.1%省電力）を達成…

- **2026-09 · [Shallow to Deep: Aligning Token Pruning with Stage-wise Roles in LVLMs](2026-2609.25635-shallow-to-deep-aligning-token-pruning-with-stage-wise-roles-in-lvlms.md)**  
  実装：[✓](https://github.com/Twilight03/STD) ・ リポジトリ内被引用：0  
  ビジョンエンコーダの浅層はエッジ検出、中層は対象認識、深層は意味集約という役割の違いに合わせ、浅層は高周波スペクトル、中層は平滑化した注意、深層は安定局面でのみ発火する条件で視覚トークンを段階的に捨てることで、トークン94.4%削減でも精度を保ちプリフィルを3.9倍速くする学習不要の枝刈り枠組み。

- **2026-09 · [Partition-Aware Scheduling for Mobile Heterogeneous Inference Co-Execution](2026-2609.14213-partition-aware-scheduling-for-mobile-heterogeneous-inference-co-execution.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  演算子のCPU-GPU分割とDAG上の実行順を共同最適化し、段階化・臨界度標本化・遅延予測による配備時反復探索でオフライン最適化に近いモバイル推論遅延を得る。

- **2026-09 · [OmniTide: Co-Designing Algorithms and Systems for Efficient On-Device Omni-LLM Streaming](2026-2609.34653-omnitide-co-designing-algorithms-and-systems-for-efficient-on-device-omn.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  各時刻の視覚・音声表現がLLMへ投入されるとKVキャッシュが累積し、後続の質問が過去の場面を参照できる一方、端末のメモリ容量と注意機構の計算量を圧迫する。主な検証では、Qwen2.5-Omni-3B/7Bの完全履歴との比較でストリームセッション時間が2.29〜2.40倍短くなり、StreamingBench正答率はほぼ同水準である。

- **2026-09 · [JustFit: 200K-Token LLM Serving on a 24 GiB Laptop with Just-in-Time State Management](2026-2609.17475-justfit-200k-token-llm-serving-on-a-24-gib-laptop-with-just-in-time-state-management.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  圧縮キー・バリュー実行、部品常駐切替、状態保持遷移を統合し、24 GiB機で27B級モデルの約213K位置の単一要求を完走する推論実行系。

- **2026-09 · [IronLLM: Forging Compact Edge-Native Language Models for Real-Time Embodied Intelligence](2026-2609.36860-ironllm-forging-compact-edge-native-language-models-for-real-time-embodi.md)**  
  実装：[✓](https://xpeng-robotics.github.io/iron-fm) ・ リポジトリ内被引用：0  
  エッジ向け654Mモデルの技術報告で、深度間でパラメータとKVを共有する軽量な複数トークン予測X-MTPと、巻き戻し不要のドラフトを実現する軽量検証ヘッドにより、ハイブリッド線形注意モデルでデコードを最大1.48倍高速化し、その品質上の代償まで測った研究。

- **2026-09 · [IHS-LM: Intra-batch Hybrid Scheduling and Layer Migration for VLM Pipeline Inference Acceleration on Edge Devices](2026-9b405eddeda4-ihs-lm-intra-batch-hybrid-scheduling-and-layer-migration-for-vlm-pipeline-inference-acceleration-on-edge-devices.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  KV容量連動のプリフィル/デコード混在スケジューリングと帯域感知型の境界層移行を統合し、異種Jetson上のVLM推論遅延を最大17.5%削減する。

- **2026-09 · [Gradient Enhancement Task Aware Post-training Quantization](2026-b05762d80b35-gradient-enhancement-task-aware-post-training-quantization.md)**  
  実装：[✓](https://github.com/YihuaJerry/GTAQ.git) ・ リポジトリ内被引用：0  
  対象タスクの勾配と量子化代理誤差と重みの大きさを掛けた複合感度でタスク重要チャネルを見つけ、重要度で重み付けした再構成探索で一様ビット量子化をタスク適応させる学習後量子化GTAQ。

- **2026-09 · [EStream: Fast and Memory-Efficient MoE Prefill through Expert Virtualization on Mobile NPUs](2026-2609.06551-estream.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  EStreamはMoE入力処理で必要な専門家をUFSから固定作業領域へ順次読み込み、NPU計算と重ね、静的共有グラフでDRAM不足と読出し待ちを減らす方式。

- **2026-09 · [Communication-Aware Model Distributed Inference via Latent Representation Compression](2026-2609.30413-communication-aware-model-distributed-inference-via-latent-representatio.md)**  
  実装：[✓](https://github.com/neu-spiral/communication-aware-inference) ・ リポジトリ内被引用：0  
  エッジ上の分散推論でステージ間の活性値圧縮率をチャネル状態に応じて最適化し、QoSスループットを守りながら精度を最大化する枠組み。CSI既知なら閉形式解と凸最適化、未知なら確率的双対降下で解き、3種の実機テストベッドで悲観的ベースラインを上回る効用を示した。

- **2026-09 · [AceSpec: An Asymmetric Edge-Cloud Collaborative Framework for Communication-Efficient LLM Inference](2026-2609.02514-acespec-asymmetric-edge-cloud-collaborative-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  AceSpecは端末–クラウド投機的復号で棄却分岐をWAN待ち中に先回り生成して状態キャッシュへ保存し、棄却後の再下書きと往復通信を減らす方式。

- **2026-08 · [RotaryQuant: Fitting 120B MoE Models on Consumer Hardware via Fused Compressed-Space Attention](2026-2608.08081-rotaryquant-fitting-120b-moe-models-on-consumer-hardware-via-fused-compressed-space-attention.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  重み・3ビット鍵値キャッシュ・専門家退避を統合し、圧縮表現のまま注意計算して120B MoEを17.2GB、14.85トークン毎秒で実行する。

- **2026-08 · [Large Models for Small Devices: Recent Advances and Empirical Analysis of Edge AI Deployment](2026-2608.15693-large-models-for-small-devices-recent-advances-and-empirical-analysis-of.md)**  
  実装：[✓](https://github.com/Arnavvvkumar/deployment) ・ リポジトリ内被引用：0  
  リソースの限られたエッジ機器で大規模モデルを動かすには、モデル圧縮でサイズと計算量を下げる必要がある。代表結果は、手法の優劣がタスクで逆転することである。

- **2026-08 · [Goodput Maximization for Large Language Model Edge Inference: A Two-Phase Maskable PPO Approach](2026-2608.25543-goodput-maximization-for-large-language-model-edge-inference-a-two-phase.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  無線エッジLLM推論のSLO達成リクエスト数（グッドプット）最大化問題をMINLPとして定式化し、アクションマスク付きPPOによるオフロード決定と上り閉形式解・下り最適貪欲帯域配分を交互実行するTP-MPPOを提案、報酬33.3〜87.5%増と高グッドプット率をシミュレーションで示した。

- **2026-08 · [From Cloud to Crowd: Democratizing LLM Service With Decentralized Edge Collaboration for RAG](2026-2608.00922-from-cloud-to-crowd-democratizing-llm-service-with-decentralized-edge-co.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エッジ機器同士で知識グラフと計算を共有し、クエリごとにモデルと検索量をバンディットで選ぶ分散RAGにより、クラウドLLMとの正解率差を半分以下へ縮め費用を最大98.4パーセント減らす協調推論基盤。

- **2026-08 · [FlashDrive: Flash Vision-Language-Action Inference for Autonomous Driving](2026-2608.12932-flashdrive-flash-vision-language-action-inference-for-autonomous-driving.md)**  
  実装：[✓](https://github.com/z-lab/flashdrive) ・ リポジトリ内被引用：0  
  FlashDriveは、映像と鍵・値キャッシュ（KVキャッシュ）の時系列再利用、拡散モデルによる複数推論トークンの投機的生成、軌跡生成の中間速度再利用、CUDA実行グラフと演算融合、重み4ビット・活性値8ビット量子化を組み合わせる。最終構成では716.9→151.4ミリ秒、約4.7倍の実測高速化となる。

- **2026-08 · [Event-Driven Language Models with Sparse Neural Activity for Neuromorphic Hardware](2026-2608.30439-event-driven-language-models-with-sparse-neural-activity-for-neuromorphi.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  量子化された線形注意モデルの全射影に、射影ごとに学習する閾値で小さい活性値をゼロ化する仕組みと疎さの損失を入れ、有効演算を最大約4倍減らし、イベント駆動の多チップ基盤では密モデル比5.4倍のスループットが投影されることを示した研究。

- **2026-08 · [Clustering and Token Denoising for Faster and More Robust VLMs](2026-2608.19285-clustering-and-token-denoising-for-faster-and-more-robust-vlms.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  代表的なLLaVAでは576個から729個に達し、注意機構の計算量がトークン数の二乗で増えるため、推論の費用と遅延を押し上げ、エッジ配置を難しくする。

- **2026-08 · [Broadcast Rate Limits in Wi-Fi: A Forgotten Bottleneck for Collaborative Edge LLM Inference](2026-2608.02341-broadcast-rate-limits-in-wi-fi-a-forgotten-bottleneck-for-collaborative-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分散MoEの一対多配信をUDPブロードキャスト化して有線で1.4倍高速化し、無線ではWi-Fiのブロードキャスト54Mbps上限が真の律速であることを実機とシミュレーションで示した研究。

- **2026-07 · [Voltron: Enabling Elastic Multi-Device Execution of LLM Inference for Empowered Edge Intelligence](2026-2607.07046-voltron-enabling-elastic-multi-device-execution-of-llm-inference-for-emp.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  近くの複数デバイスを束ね、層ごとの並列方式と精度を環境に合わせて計画し、実行中の変動にも伸縮して応じるエッジ向けLLM推論枠組み。品質目標を守りながら単一デバイスより最大16.5パーセント高い精度を達成。

- **2026-07 · [Transition-Aware Backend Dispatch for Edge LLM Inference](2026-2607.17415-transition-aware-backend-dispatch-for-edge-llm-inference.md)**  
  実装：[✓](https://anonymous.4open.science/r/power_aware_edge_inference_public-3B71/README.md) ・ リポジトリ内被引用：0  
  著者らは、対象演算の形状情報だけでなく、直前に選んだバックエンドも使い、演算が速くなる利得より切替費用が大きい場合は実行先を維持する選択方式を調べる。最良の静的バックエンドに比べた平均改善は遅延17.4%、エネルギー14.4%、エネルギー遅延積（EDP）28.5%だった。

- **2026-07 · [NPUsper: Eliminating Redundant Computation for Real-Time Whisper on Mobile NPUs](2026-2607.01108-npusper-eliminating-redundant-computation-for-real-time-whisper-on-mobil.md)**  
  実装：[✓](https://github.com/npusper/NPUsper) ・ リポジトリ内被引用：0  
  第一は、短い音声片に対するWhisperの幻覚を抑えるため、従来方式が毎回30秒近い入力を作り、既に処理した音声や無音埋めを再計算すること。

- **2026-07 · [MORES: Mobile Reasoning-as-a-Service via Distributed LLM Inference-Time Scaling](2026-2607.08116-mores-mobile-reasoning-as-a-service-via-distributed-llm-inference-time-s.md)**  
  実装：[✓](https://github.com/NICE-HKU/MORES) ・ リポジトリ内被引用：0  
  潜在推論の再帰を端末とエッジサーバーへ分割し、再帰ステップ数と送信枝刈り率を意味ルーター付き混合専門家型の強化学習で決めることで、通常のソフトアクタークリティックより平均スループットを約18パーセント高める分散推論時スケーリング。

- **2026-07 · [Automated Tensor Scheduling for Hybrid CPU-GPU LLM Inference on Consumer Devices](2026-2607.10183-atsinfer-automated-tensor-scheduling-hybrid-cpu-gpu.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ATSInferはテンソルごとのGPU常駐価値を実測し、CPU計算・PCIe転送・GPU計算を重ねて、VRAM不足時の転送待ちとCPU律速を減らす方式。

- **2026-07 · [Accelerating LLM Inference via Vector Index Based Output Embeddings](2026-2608.27460-accelerating-llm-inference-via-vector-index-based-output-embeddings.md)**  
  実装：[✓](https://github.com/martinloretzzz/vector-index-embedding) ・ リポジトリ内被引用：0  
  小型・多言語LLMのCPU単一バッチデコードで帯域律速となる語彙射影をHNSWによるMIPS近傍探索へ無学習置換し、Recall@2 99%超を保ちつつGemma 3 270M全体速度を最大82%向上させる手法。

- **2026-06 · [The Brain That Goes Quiet: Serving a Large Model's Knowledge at 131 Tokens per Second on an 8 GB Laptop by Removing the Large Model from the Runtime Path](2026-2606.12154-the-brain-that-goes-quiet-serving-a-large-model-s-knowledge-at-131-token.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  35B級MoEモデルをオフライン知識抽出・検証専用に限定し、実行時はBM25ルータと決定論レンダラ＋1B伝達モデルのみを動かして8GBノートPCで131 tok/s・518ms応答を実現する設計研究。

- **2026-06 · [Ternary Mamba: Grouped Quantization-Aware Training of W1.58A16 State Space Models](2026-2606.18114-ternary-mamba-grouped-quantization-aware-training-of-w1-58a16-state-spac.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  学習済みMamba-2 1.3Bへグループ単位の三値量子化対応学習と知識蒸留を適用し、わずか1億トークン規模の追加学習で重みを3.61倍圧縮してゼロからの二値学習にほぼ並ぶ精度へ届かせ、学習可能スケールによるゼロ比率崩壊と事後補正の不転移を明らかにした研究。

- **2026-06 · [MawForge: Memory-Bounded Expert Materialization for Local Mixture-of-Experts Inference](2026-2607.09686-mawforge-memory-bounded-expert-materialization.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  MawForgeは、共通テンソルを常駐させ、ルーティングされた専門家だけをディスクから上限付きキャッシュへ実体化し、共有メモリ圧力と重み読出しを予算内で抑える方式。

- **2026-06 · [From Prompt to Service: An SLM-Based Agent Orchestration Gateway for AI-Driven Virtual Worlds](2026-2606.03557-from-prompt-to-service-an-slm-based-agent-orchestration-gateway-for-ai-d.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大きな言語モデル一つですべての入力を処理する設計は、簡単なサービス振り分けにも大きな推論費用と遅延を要する。著者はキプロスの文化財を題材にしたInterwovenXR仮想博物館で実装し、Jetson Orin NX 8GBを用いて複数の小型モデルを比較した。

- **2026-06 · [Fast Transformer Inference on ARM-Based HMPSoCs](2026-2606.02836-fast-transformer-inference-on-arm-based-hmpsocs.md)**  
  実装：[✓](https://github.com/dondavan/fast-transformer-on-acl) ・ リポジトリ内被引用：0  
  ARM Compute LibraryへNEON/OpenCL製Transformerカーネル群を追加してTVM比平均2.2〜2.3倍高速化し、さらに組込みSoCの共有メモリ上でメモリ律速層をCPU・計算律速層をGPUへコピーレスで割り振る層切替推論により最大15.72%遅延を削減した研究。

- **2026-05 · [Keyword Matters: Unveiling the Energy Sensitivity of On-Device LLM Prompting](2026-2607.22568-keyword-matters-unveiling-the-energy-sensitivity-of-on-device-llm-prompt.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  従来の推論効率化は量子化、剪定、推論カーネル、KVキャッシュ管理などモデル・実装側の変更が中心だった。論文で強調される18.5%、62.6%等は後者の相対値であり、別モデルや別端末の絶対エネルギーをそのまま比較した値ではない。

- **2026-05 · [Intelligence Delivery Network: Toward an Internet Architecture for the AI Age](2026-2605.13235-intelligence-delivery-network-toward-an-internet-architecture-for-the-ai.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  提案のIntelligence Delivery Network（IDN）は、CDNが人気コンテンツを需要の近くへ配置する発想を、AIの「能力」へ拡張する。

- **2026-05 · [Going Beyond the Edge: Distributed Inference of Transformer Models on Ultra-Low-Power Wireless Devices](2026-2605.15694-going-beyond-the-edge-distributed-inference-of-transformer-models-on-ult.md)**  
  実装：[✓](https://github.com/Data-Science-in-Mechanical-Engineering/CATS) ・ リポジトリ内被引用：0  
  無線メッシュ上の超低電力MCU向けに選択列配信プリミティブSomeGather・特徴分割・パケット損失模擬Dropoutを統合し、単体上限14倍のTransformer分散推論を実機実証した手法。

- **2026-05 · [EdgeServing: Deadline-Aware Multi-DNN Serving at the Edge](2026-2605.05527-edgeserving-deadline-aware-multi-dnn-serving-at-the-edge.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  時分割排他GPU実行と早期脱出モデルをオフライン遅延表で結び、実行後に他全キューへ波及する待機切迫度を予測した全キュー安定度スコア最小化によってSLO違反率1%未満を保つエッジ向け多DNNサービング基盤EdgeServingを提案した。

- **2026-05 · [E3-Agent: An Executable and Evolving Agent for Resource Management of Edge Generative Inference](2026-2605.27428-e3-agent-an-executable-and-evolving-agent-for-resource-management-of-edg.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  高速経路ルーターと出来事駆動の言語モデルメタ制御を分離し、処理時間をオンライン推定しながらリスク遮断と再校正で体制変化へ適応するエッジ生成推論の資源管理エージェントで、静的方式より平均遅延を65〜73パーセント減らす。

- **2026-05 · [CR^2: Cost-Aware Risk-Controlled Routing for Wireless Device-Edge LLM Inference](2026-2605.12001-cr-2-cost-aware-risk-controlled-routing-for-wireless-device-edge-llm-inf.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  端末上で小型の言語モデルを実行すれば、無線転送の待ち時間や通信電力を避けられる。CR²は、端末でローカル実行の可否を判定し、保留した問い合わせだけをエッジ側でモデル選択する二段階のルーティング方式である。

- **2026-05 · [CoMIC: Collaborative Memory and Insights Circulation for Long-Horizon LLM Agents in Cloud-Edge Systems](2026-2606.00756-comic-collaborative-memory-and-insights-circulation-for-long-horizon-llm.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  学習済みモデルの能力を重み更新で強化する研究ではなく、記憶と処理配置の設計によって弱いエージェントの実行品質と文脈費用を改善するシステムである。

- **2026-05 · [CATS: Cascaded Adaptive Tree Speculation for Memory-Limited LLM Inference Acceleration](2026-2605.11186-cats-cascaded-adaptive-tree-speculation-for-memory-limited-llm-inference-acceleration.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  通常の投機的デコード（投機的復号）は、小さなドラフトモデルが候補トークンを先に作り、大きな対象モデルが複数候補を一括検証することで、対象モデルの重み読み出しを複数トークンへ償却する。

- **2026-04 · [Taming Asynchronous CPU-GPU Coupling for Frequency-aware Latency Estimation on Mobile Edge](2026-2604.15357-taming-asynchronous-cpu-gpu-coupling-for-frequency-aware-latency-estimat.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エッジSoC上の非同期CPU-GPU結合（相互作用Δℓとパイプライン重複）を区分モデル＋HPC予測＋仮想タイムラインで捉えるFLAMEにより、SLMの304時間プロファイリングを4分・誤差8.14%へ削減し、DVFS電力効率をzTT比23.48%向上させた。

- **2026-04 · [SHIELD: A Segmented Hierarchical Memory Architecture for Energy-Efficient LLM Inference on Edge NPUs](2026-2604.07396-shield-segmented-hierarchical-memory-edge-npu.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  SHIELDはBF16活性値を符号・指数・仮数と寿命で分け、短命な仮数のeDRAM更新を止め、長寿命KVは周期を延ばして保持エネルギーを減らす方式。

- **2026-04 · [Progressive Semantic Communication for Efficient Edge-Cloud Vision-Language Models](2026-2604.26508-progressive-semantic-communication-for-efficient-edge-cloud-vision-langu.md)**  
  実装：[✓](https://github.com/open-ep/ProSemComVLM) ・ リポジトリ内被引用：0  
  既存VLMを凍結したまま視覚潜在表現を粗→密の漸進チャンクへ符号化して品質推定付きで段階送信し、1 Mbps帯域下のエッジ・クラウド推論遅延とNPU電力を大幅に削減する実機実証研究。

- **2026-04 · [MUXQ: Mixed-to-Uniform Precision MatriX Quantization via Low-Rank Outlier Decomposition](2026-2604.04701-muxq-mixed-to-uniform-precision-matrix-quantization-via-low-rank-outlier.md)**  
  実装：[✓](https://github.com/GillchLee/MUXQ) ・ リポジトリ内被引用：0  
  活性値の外れ値チャネルを本体と低ランク補助行列へ分解して大きさを分散させ、混合精度を使わない一様な整数量子化で半精度に近い困惑度を保つ量子化手法。GPT-2の3規模で素朴な量子化を一貫して上回ることを示した研究。

- **2026-04 · [Modality-Aware Zero-Shot Pruning and Sparse Attention for Efficient Multimodal Edge Inference](2026-2604.08971-modality-aware-zero-shot-pruning-and-sparse-attention-for-efficient-mult.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  モダリティ欠損マスクに応じてアテンションヘッド・FFN・Sparse-MoE内部チャネルを微調整なしでゼロショット枝刈りするSentryGateとスパースGQAのSentryAttendを統合し、エッジ実機でメモリ28.2%減・遅延最大1.63倍短縮・枝刈り精度12.7%改善を達成したSentryFuse。

- **2026-04 · [MATCHA: Efficient Deployment of Deep Neural Networks on Multi-Accelerator Heterogeneous Edge SoCs](2026-2604.09124-matcha-efficient-deployment-of-deep-neural-networks-on-multi-accelerator.md)**  
  実装：[✓](https://github.com/eml-eda/match) ・ リポジトリ内被引用：0  
  OS非搭載の異種アクセラレータ混載エッジSoC向けに、タイル単位パターン照合・制約計画スケジューリング・非同期メールボックス協調実行を統合生成しMATCH比最大35%高速化するMATCHA。

- **2026-04 · [Hardware-Efficient Softmax and Layer Normalization with Guaranteed Normalization for Edge Devices](2026-2604.23647-hardware-efficient-softmax-and-layer-normalization-with-guaranteed-norma.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  正規化（Σp=1、σ=1）を崩さないことを設計条件に組み込んだ、エッジ向けSoftmax／LayerNormハードウェア。指数の2テーブル分解と固定小数点除算、圧縮Newton逆平方根で面積を先行研究比最大11倍／14倍削減し、スコア指向タスクの精度劣化を0.1%未満に抑えた。

- **2026-04 · [FSFM: A Biologically-Inspired Framework for Selective Forgetting of Agent Memory](2026-2604.20300-fsfm-a-biologically-inspired-framework-for-selective-forgetting-of-agent.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  大規模言語モデル（LLM）エージェントの長期運用では、対話履歴や嗜好・業務知識をベクトルデータベース等の外部記憶へ蓄積する設計が一般的である。

- **2026-04 · [EdgeFM: Efficient Edge Inference for Vision-Language Models](2026-2604.27476-edgefm-efficient-edge-inference-for-vision-language-models.md)**  
  実装：[✓](https://github.com/windog-labs/edge-fm-x) ・ リポジトリ内被引用：0  
  本研究は、産業用エッジ装置で視覚・言語モデル（Vision-Language モデル, VLM）と大規模言語モデル（Large Language モデル, LLM）を低遅延で動かすための推論基盤EdgeFMを提案する。

- **2026-04 · [CIMple: Standard-cell SRAM-based CIM with LUT-based split softmax for attention acceleration](2026-2604.15944-cimple-standard-cell-sram-based-cim-with-lut-based-split-softmax-for-att.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  自己注意の積和を32kb標準セルSRAM型CIMで、ソフトマックスを分子・分母分割の参照表で固定小数点のまま処理し、28nmで26.1 TOPS/Wと遅延33%削減、精度差0.6ポイント以内を達成したエッジ向けアクセラレータ。

- **2026-04 · [A Unified Model and Document Representation for On-Device Retrieval-Augmented Generation](2026-2604.14403-a-unified-model-and-document-representation-for-on-device-retrieval-augm.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  検索拡張生成（retrieval-augmented generation、RAG）をスマートフォンや小型計算機だけで動かす場合、サーバーへ個人文書を送らずに利用できる反面、二つのメモリ費用が問題となる。従来は検索用の埋め込みと生成用の圧縮文脈を別々に作ることが多く、文書ごとに二重の表現を保持する。

- **2026-03 · [Trust-Aware Routing for Distributed Generative AI Inference at the Edge](2026-2603.28622-trust-aware-routing-for-distributed-generative-ai-inference-at-the-edge.md)**  
  実装：[✓](https://github.com/anonymous-123qh/g-trac/tree/main/deployment) ・ リポジトリ内被引用：0  
  G-TRAC（Generative Trust-Aware Routing and 適応的 Chaining）は、単一ノードでは実行できない生成AIモデルを複数の異種エッジ端末へ分割配置する際、どの端末の列を通して推論を進めるかを決める協調制御方式である。

- **2026-03 · [RoboECC: Multi-Factor-Aware Edge-Cloud Collaborative Deployment for VLA Models](2026-2603.20711-roboecc-multi-factor-aware-edge-cloud-collaborative-deployment-for-vla-m.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  視覚言語行動モデルの構造とGPU性能をモデル化してエッジ・クラウド間の最適分割点を自動探索し、帯域変動はLSTM予測とパラメータ共有プール内の分割点移動で吸収することで、エッジ単独比で最大3.28倍の高速化を得る協調配置フレームワーク。

- **2026-03 · [FlexServe: A Fast and Secure LLM Serving System for Mobile Devices with Flexible Resource Isolation](2026-2603.09046-flexserve-secure-mobile-llm-serving.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  TrustZoneのアクセス権と資源管理権を分離してページ単位セキュアメモリと切替可能NPUを実現し、LLM向けキャッシュ・回収・先読みでセキュア端末内推論の起動遅延を大幅に削減する。

- **2026-03 · [DAPA: Distribution Aware Piecewise Activation Functions for On-Device Transformer Inference and Training](2026-2603.19338-dapa-distribution-aware-piecewise-activation-functions-for-on-device-tra.md)**  
  実装：[✓](https://github.com/MayerUser/DAPA_Activation) ・ リポジトリ内被引用：0  
  活性化入力の実分布に合わせて近似の区間を配るDAPAと、分布で重み付けした誤差尺度DWMSEにより、精度を保ったままGELU計算を16倍速くし、DSP使用量を16分の1にした。

- **2026-02 · [QuickGrasp: Responsive Video-Language Querying Service via Accelerated Tokenization and Edge-Augmented Inference](2026-2603.00126-quickgrasp-responsive-video-language-querying-service-via-accelerated-to.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  端末の小規模な視覚言語モデルを優先し、信頼度が足りない質問だけ視覚トークンを共有してエッジの大規模モデルへ送る構成と、キーフレーム整列の高速トークン化、バンディットによるトークン密度選択を組み合わせ、長動画で応答遅延を最大12.8倍下げながら大規模モデル並みの精度を保つ動画質問応答の提供系。

- **2026-02 · [Quantization-Aware Collaborative Inference for Large Embodied AI Models](2026-2602.13052-quantization-aware-collaborative-inference-for-large-embodied-ai-models.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  端末側の計算能力・電池・通信帯域には制約があるため、端末側モデルを量子化して計算負荷を減らすことが有効である。実機はJetson AGX Orin 64GBとRTX 3090を2枚備えたサーバを無線LANで接続した構成で、遅延制約が強いと高周波数、エネルギー制約が強いと低周波数が有利になることを確認する。

- **2026-02 · [MaaI: ML-as-an-Infrastructure for Diverse Personalized Inference With Edge Offloading](2026-1ce7a7d29e85-maai-ml-as-an-infrastructure-for-diverse-personalized-inference-with-edg.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  モデルを層で分割し、初期層とタスク固有LoRAアダプタをエッジ機器へ、残りの基盤計算をサーバへ置くことで、サーバに微調整済みモデルを抱えさせずに多様な個人向けLLMを提供するMaaI。70Bモデルでは先頭20層の微調整で全層並みの品質が得られることを示した。

- **2026-02 · [Floe: Federated Specialization for Real-Time LLM-SLM Inference](2026-2602.14302-floe-federated-specialization-for-real-time-llm-slm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  異機種対応のクラスタ化連合LoRA学習と二段階オンデバイス・プライバシー隔離、1ms未満のBGEルータおよび200msタイムアウト付きロジット融合により、クラウドLLMとエッジSLMを実時間協調させるFloeを提案した。

- **2026-02 · [Design and Verification of a Query-Aware External Memory Pipeline for Small Language Models](2026-add82f68fe68-design-and-verification-of-a-query-aware-external-memory-pipeline-for-sm.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  文脈枠の小さい小規模モデル向けに、対話履歴を外部に置いてクエリごとに必要分だけ取り出すパイプラインを作り、鍵事実の回復率を切り捨ての6倍にしながらトークンと遅延も減らした。

- **2026-01 · [ViTrail: Transmission-Inference Co-Design for Vision Transformer-Based Mobile Video Analytics](2026-2601.21362-vitrail-transmission-inference-co-design-for-vision-transformer-based-mo.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  領域ごとの混合解像度を伝送とViT推論で共有し、設置精度で実行時設定を選ぶ共同設計により、300ペアで最高の平均描画精度0.640と、最も正確な比較対象比で遅延38%減を達成した。

- **2026-01 · [SwiftKV: An Edge-Oriented Attention Algorithm and Multi-Head Accelerator for Fast, Efficient LLM Decoding](2026-2601.10953-swiftkv-an-edge-oriented-attention-algorithm-and-multi-head-accelerator-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  KVキャッシュを一度だけ走査する単一パス注意と、注意と行列ベクトル積を同じ演算器で担う多ヘッドFPGA加速器で、エッジデコードの注意遅延を43パーセントから3.19パーセントへ下げる。

- **2026-01 · [QEIL v2: Heterogeneous Computing for Edge Intelligence via Roofline-Derived Pareto-Optimal Energy Modeling and Multi-Objective Orchestration](2026-2602.06057-qeil-v2-heterogeneous-computing-for-edge-intelligence-via-roofline-deriv.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  CPU/iGPU/NPU/GPUの異種エッジ環境でのLLM推論配置を、ルーフライン基盤の算術飽和指数DASI・メモリ圧迫CPQ・CMOS熱収率Φと運動量付き多目的焼きなましPGSAM、さらに自己検証カスケードEAC/ARDE+CSVETで最適化するQEIL v2を提案し、7モデル群でエネルギー半減超と高IPWを達成した。

- **2026-01 · [Performance Modeling & Mapping of LLM Inference on Heterogeneous Vectorized CGRAs](2026-c2dfdc370fc8-performance-modeling-mapping-of-llm-inference-on-heterogeneous-vectorize.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  CGRAへLLM推論を載せるための、誤差0.9%の解析的性能モデルとマッピング基盤。処理要素数やベクトルサイズの設計空間を高速に探索でき、ワットあたり性能で関連研究の1.8倍から2.8倍を示した。

- **2026-01 · [Peek2: Regex-free Byte-level Byte-Pair Encoding Pretokenizer for LLM Inference on Edge Devices](2026-2601.05833-peek2-regex-free-byte-level-byte-pair-encoding-pretokenizer-for-llm-infe.md)**  
  実装：[✓](https://github.com/omegacoleman/tokenizers_peek2) ・ リポジトリ内被引用：0  
  ｃｌ１００ｋ系の事前分割を、先頭２文字の７カテゴリ化と７×７分岐決定表の１回参照へ置き換えて正規表現を排除し、線形時間・定数メモリでバグ互換の分割を保ったまま事前分割単体を最大２．４８倍、符号化全体を最大１．１４倍高速化した。

- **2026-01 · [EdgeFormer: Latency-Aware Collaborative Multi-Head Attention of Transformer Inference in Edge Networks](2026-b7d0d144f4ff-edgeformer-latency-aware-collaborative-multi-head-attention-of-transform.md)**  
  実装：[✓](https://github.com/yymmine/EdgeFormer) ・ リポジトリ内被引用：0  
  複数台へモデルを分けて載せる従来の分割は静的で、計算機ごとの負荷や資源の変動に追随できず、注意機構についても、意味的に重要なヘッドと冗長なヘッドを区別せず一律に扱っていた。

- **2026-01 · [Advancing Model Refinement: Muon-Optimized Distillation and Quantization for LLM Deployment](2026-2601.09865-advancing-model-refinement-muon-optimized-distillation-and-quantization-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  合成データ、蒸留、LoRA、ハイパーパラメータ最適化、GPTQ量子化を束ねたエッジ配備パイプラインと最適化器比較の検証を提示したが、第2版の著者訂正で中核の精度知見が実験基盤の不備により無効と明示された論文。信頼できるのはメモリと遅延の実測のみである。

### 2年前（2025-01〜2025-12）

- **2025-05 · [EdgeShard: Efficient LLM Inference via Collaborative Edge Computing](2025-d6d0a70f5bc4-edgeshard-efficient-llm-inference-via-collaborative-edge-computing.md)**  
  実装：✓ ・ リポジトリ内被引用：47  
  既存の端末単独実行では重みが端末メモリに収まらず、端末とクラウドを二分割する方式では低帯域回線が遅延を支配する。著者らの実機試験では、Llama2-7Bに対し端末単独の140.34ミリ秒/トークン、24.36トークン/秒から、75.88ミリ秒/トークン、52.45トークン/秒へ改善した。

- **2025-10 · [Characterizing Mobile SoC for Accelerating Heterogeneous LLM Inference](2025-d56c08fb1c58-characterizing-mobile-soc-for-accelerating-heterogeneous-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：35  
  HeteroInferは、携帯端末のシステムオンチップ（システム-on-Chip; SoC）に同居するGPUとニューラル処理装置（Neural Processing Unit; NPU）を同時利用し、大規模言語モデル（LLM）の前処理と自己回帰復号を高速化する推論基盤である。

- **2025-09 · [Scaling LLM Test-Time Compute with Mobile NPU on Smartphones](2025-2509.23324-scaling-llm-test-time-compute-with-mobile-npu-on-smartphones.md)**  
  実装：[✓](https://github.com/haozixu/llama.cpp-npu) ・ リポジトリ内被引用：24  
  Hexagon NPUの復号時に遊休しやすい行列演算器を、並列テスト時計算へ転用する。4ビット細粒度タイル量子化とルックアップテーブル（Lookup Table; LUT）演算により、混合精度GEMM最大19.0倍、Softmax最大2.2倍を報告する。

- **2025-06 · [Mixture of Cache-Conditional Experts for Efficient Mobile Device Inference](2025-2412.00099-mixture-of-cache-conditional-experts-for-efficient-mobile-device-inferen.md)**  
  実装：✓ ・ リポジトリ内被引用：16  
  提案するキャッシュ優先ルーティング（Cache-Prior ルーティング）は、既存ルータのスコアに「DRAM内に既にある専門家」への加算項を導入し、上位K個の専門家の選択を変更する。

- **2025-06 · [MNN-LLM: A Generic Inference Engine for Fast Large Language Model Deployment on Mobile Devices](2025-2506.10443-mnn-llm-mobile-inference-engine.md)**  
  実装：[✓](https://github.com/alibaba/MNN) ・ リポジトリ内被引用：13  
  DRAMとFlashの階層利用、役割別量子化、CPU/GPU別データ配置と負荷分散を統合し、スマートフォン上のLLM推論を高速・省メモリ化する。

- **2025-10 · [Elastic On-Device LLM Service](2025-2409.09071-elastic-on-device-llm-service.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  端末内で一つの大規模言語モデルを複数アプリから共用する場合、画面操作エージェント、チャット、バックグラウンド要約は、それぞれ異なる遅延目標を要求する。ElastiLMは、この二つの調整軸を同じ要求制御に統合する。これは生成速度が10.45%増えたという意味ではなく、指定された遅延制約を守った要求の正答率の絶対差である。

- **2025-08 · [ShadowNPU: System and Algorithm Co-design for NPU-Centric On-Device LLM Inference](2025-2508.16703-shadownpu-system-and-algorithm-co-design-for-npu-centric-on-device-llm-i.md)**  
  実装：✓ ・ リポジトリ内被引用：10  
  専用演算器で重要トークンの位置だけを近似推定し、高精度な疎注意を汎用演算器の少数トークンへ限定して重ね実行することで、モバイル向け言語モデルの注意演算の全面退避を減らす方式。

- **2025-07 · [DSSD: Efficient Edge-Device LLM Deployment and Collaborative Inference via Distributed Split Speculative Decoding](2025-2507.12000-dssd-efficient-edge-device-llm-deployment-and-collaborative-inference.md)**  
  実装：[✓](https://github.com/JasonNing96/DSSD-Efficient-Edge-Computing) ・ リポジトリ内被引用：9  
  端末で大規模言語モデルを動かすにはメモリ、演算能力、電力が不足しやすい。基地局やエッジサーバに大型モデルを置けば演算資源は確保できるが、ネットワーク往復時間と帯域が生成遅延へ加わる。ただしモデル対やドラフト長によっては通常の大型モデル推論より遅い条件があり、通信を減らせば無条件に高速化するわけではない。

- **2025-04 · [D²MoE: Dual Routing and Dynamic Scheduling for Efficient On-Device MoE-based LLM Serving](2025-2504.15299-d2moe-dual-routing-and-dynamic-scheduling-for-efficient-on-device-moe-based-llm-.md)**  
  実装：✓ ・ リポジトリ内被引用：9  
  D²MoEは、端末上でMoEを動かすときの専門家の重みをどの精度で読み込むかと、SSDなどからの重み読込とGPU計算をどう重ねるかを同時に設計する。二重ルーティングは専門家IDとビット幅の二つの選択を意味し、トークンを二回生成する方式ではない。

- **2025-06 · [CLONE: Customizing LLMs for Efficient Latency-Aware Inference at the Edge](2025-2506.02847-clone-customizing-llms-for-efficient-latency-aware-inference-at-the-edge.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  装置に合わせた生成型の枝刈り整形と、要求ごとの適応の混合、層境界ごとの学習型の電圧・周波数制御を束ねた端末向け協調設計で、実測で最大11.92倍の高速化と最大7.36倍のエネルギー削減を示した。

- **2025-04 · [Scaling Up On-Device LLMs via Active-Weight Swapping Between DRAM and Flash](2025-2504.08378-scaling-up-on-device-llms-via-active-weight-swapping-between-dram-and-fl.md)**  
  実装：✓ ・ リポジトリ内被引用：7  
  スマートフォン上で大規模言語モデルを動かす際、モデルの全重みをDRAMに置けないことが最大の制約になる。さらに現在の層の活性化ベクトルから数層先の活性重みを予測して先読みし、複数層の重みをフラッシュ上で近接配置する。

- **2025-10 · [Efficient LLM Inference over Heterogeneous Edge Networks with Speculative Decoding](2025-2510.11331-heterogeneous-edge-speculative-decoding.md)**  
  実装：✓ ・ リポジトリ内被引用：6  
  小基地局に下書きモデル、大基地局に対象モデルを置き、要求の下書き・検証を二段パイプライン化し、無線帯域・バッチ境界・投機長を調整して往復遅延を減らす方式。

- **2025-01 · [MoE²: Optimizing Collaborative Inference for Edge Large Language Models](2025-2501.09410-moe-optimizing-collaborative-inference-for-edge-large-language-models.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  MoE²（Mixture-of-Edge-Experts）は、単一の大規模言語モデル内部に小さな専門家層を並べる方式ではなく、独立した端末・サーバーに配置された複数の大規模言語モデルそのものを専門家として扱う協調推論基盤である。

- **2025-08 · [End-to-End On-Device Quantization-Aware Training for LLMs at Inference Cost](2025-2509.00031-end-to-end-on-device-quantization-aware-training-for-llms-at-inference-c.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  ZeroQATは、推論時に使う低ビット重み・活性値を、学習時にも実際に量子化した状態で評価し、その結果に基づいて量子化認識学習を行う方法である。

- **2025-05 · [CE-LSLM: Efficient Large-Small Language Model Inference and Communication via Cloud-Edge Collaboration](2025-2505.14085-ce-lslm-efficient-large-small-language-model-inference-and-communication.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  クラウドに大きな言語モデル（LLM）を置き、端末やエッジに小さな言語モデル（SLM）を置く場合、単純な分担には二つの問題がある。システムプロンプトのように複数ユーザー間で再利用可能な文脈と、個人の質問のようにローカルに保持すべき入力を分離できれば、両者の妥協点を作れる。

- **2025-03 · [Optimal Expert Selection for Distributed Mixture-of-Experts at the Wireless Edge](2025-2503.13421-optimal-expert-selection-for-distributed-mixture-of-experts-at-the-wireless-edge.md)**  
  実装：✓ ・ リポジトリ内被引用：3  
  提案方式の中核は、品質制約の下で消費エネルギーが小さい専門家集合を探す動的専門家選択（動的 専門家 Selection; DES）と、無線資源割当まで結合した共同専門家・副搬送波割当（Joint 専門家 and Subcarrier Allocation; JESA）である。

- **2025-10 · [TeLLMe v2: An Efficient End-to-End Ternary LLM Prefill and Decode Accelerator with Table-Lookup Matmul on Edge FPGAs](2025-2510.15926-tellme-v2-an-efficient-end-to-end-ternary-llm-prefill-and-decode-acceler.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  三値LLMの行列積を、活性値グループから作る参照表の引き換えで実行し、URAMに合わせた重み配置と逆順プリフィル注意でプリフィルまで含めて加速するエッジFPGAアクセラレータで、KV260上で4.8Wのままデコード25トークン毎秒とTTFT 0.45〜0.96秒を実機で示した。

- **2025-10 · [MoBiLE: Efficient Mixture-of-Experts Inference on Consumer GPU with Mixture of Big Little Experts](2025-2510.12357-mobile-efficient-mixture-of-experts-inference-on-consumer-gpu-with-mixtu.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  MoBiLEは、総パラメータがGPUメモリに収まらないMixture-of-Experts（MoE）言語モデルを、消費者向けGPUとCPU DRAMの組合せで実行するときの転送ボトルネックを削減する推論方式である。

- **2025-10 · [ECVL-ROUTER: Scenario-Aware Routing for Vision-Language Models](2025-2510.27256-ecvl-router-scenario-aware-routing-for-vision-language-models.md)**  
  実装：[✓](https://anonymous.4open.science/r/ECVL-Router-977D) ・ リポジトリ内被引用：2  
  大規模なクラウドVLMは難しい質問に強い反面、すべての質問をクラウドで処理すると、単純な画像説明にも大きなモデルの計算費用と応答待ち時間がかかる。そこで、問い合わせごとに処理先を決める「モデルルーティング」が推論サービングの重要な設計問題になる。

- **2025-05 · [ASTRA: Communication-Efficient Acceleration for Multi-Device Transformer Inference](2025-2505.19342-astra-communication-efficient-acceleration-for-multi-device-transformer-.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  帯域制約下の多デバイスTransformer推論で、シーケンス並列に混合精度アテンション（ローカルは全精度、非ローカルはベクトル量子化コードで送信）を組み合わせ、ノイズ増強量子化と分散クラストークンで精度を守りながら通信量を最大2457.6分の1に圧縮した研究。

- **2025-12 · [LOIP: Collaborative LLM Inference with Offloading-based Pipeline Parallelism on Edge Devices](2025-2512.21835-loip-collaborative-llm-inference-with-offloading-based-pipeline-parallel.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  LOIPは、端末ごとのメモリ容量・演算性能が異なる複数のNVIDIA Jetsonを連携させ、モデルのパラメータを量子化・枝刈りせずに推論するための実行基盤である。

- **2025-12 · [Collaborative Edge-to-Server Inference for Vision-Language Models](2025-2512.16349-collaborative-edge-to-server-inference-for-vision-language-models.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  縮小画像でVLM初期推論した際に出力最小エントロピーが高い場合だけ注意マップ由来の局所領域クロップを端末へ追加要求し、二段階のエントロピー比較（δ=0.1）で誤劣化も防ぐエッジ・サーバ協調VLM推論基盤を提案した。

- **2025-12 · [ActionFlow: A Pipelined Action Acceleration for Vision Language Models on Edge](2025-2512.20276-actionflow-a-pipelined-action-acceleration-for-vision-language-models-on.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  連続制御の現在フレームのプリフィルと過去フレームのデコードを1バッチへ詰めるリクエスト間パイプライン化で、再学習なしにエッジ上の視覚言語行動モデルを2.55倍高速化する推論基盤。

- **2025-11 · [Federated Attention: A Distributed Paradigm for Collaborative LLM Inference over Edge Networks](2025-2511.02647-federated-attention-a-distributed-paradigm-for-collaborative-llm-inferen.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Federated 注意機構（FedAttn）は、この協調推論を注意機構の段階で分散する方式として提案された。

- **2025-08 · [eMamba: Efficient Acceleration Framework for Mamba Models in Edge Computing](2025-2508.10370-emamba-efficient-acceleration-framework-for-mamba-models-in-edge-computi.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  マンバの正規化と非線形演算をハードウェア向きの近似へ置き換え、隠れ状態だけを特別扱いする量子化とアーキテクチャ探索を組み合わせたエッジ向け加速枠組みで、エフピージーエー実機で遅延5.62分の1とスループット9.95倍を、同等の精度を保ちながら達成した。

- **2025-08 · [CoFormer: Collaborating With Heterogeneous Edge Devices for Scalable Transformer Inference](2025-2508.20375-coformer-collaborating-with-heterogeneous-edge-devices-for-scalable-tran.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  大規模トランスフォーマーを小さなサブモデルへ自動分解し、異種エッジデバイスで並列実行して中間結果を1回だけ集約する協調推論方式。分解方針はレイテンシと精度劣化の最適化問題をベイズ最適化で解いて決め、精度は進行型蒸留で校正する。実機で最大3.1倍の高速化とGPT2-XLのメモリ76.3パーセント削減を報告する。

- **2025-08 · [Camel: Energy-Aware LLM Inference on Resource-Constrained Devices](2025-2508.09173-camel-energy-aware-llm-inference-on-resource-constrained-devices.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  エッジ推論のGPU周波数とバッチサイズの組み合わせを多腕バンディットとして探索し、事後分布の更新で最適構成を素早く見つけることで、Jetson AGX Orin上でエネルギー遅延積を既定構成比12.4から29.9パーセント下げるエネルギー管理の枠組み。

- **2025-07 · [Prism: Communication-efficient Distributed Inference for Foundation Models at Edge](2025-2507.12145-prism-communication-efficient-distributed-inference-for-foundation-model.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  位置方向に分割した分散Transformer推論で、デバイス間へ送る中間特徴を区間平均へ圧縮し、重複を数えるスケーリング付きソフトマックスでキー・バリュー計算の重複まで消すことで、BERTでは通信を最大99.2パーセント減らしながらGLUE精度をほぼ保ったエッジ分散推論方式。

- **2025-06 · [HAPE: Hardware-Aware LLM Pruning For Efficient On-Device Inference Optimization](2025-3b8e234e37c9-hape-hardware-aware-llm-pruning-for-efficient-on-device-inference-optimi.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  疎率ではなく実機の遅延感度で重要度を決め、ブロック内の動的疎率と枝刈り中の疎コンパイルを組み合わせ、学習なしで端末向けにLLMを枝刈りするハードウェア考慮型の枠組み。

- **2025-05 · [Scaling On-Device GPU Inference for Large Generative Models](2025-2505.00232-scaling-on-device-gpu-inference-for-large-generative-models.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  テンソル仮想化で論理配置と物理GPUオブジェクトを分離し、デバイス特化や段階配慮型最適化を組み合わせるML Driftにより、従来より10倍から100倍大きな生成モデルを端末GPUで動かし、既存エンジン比で桁違いの性能を示す。

- **2025-05 · [RAP: Runtime Adaptive Pruning for LLM Inference](2025-2505.17138-rap-runtime-adaptive-pruning-for-llm-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  固定の剪定率でモデル重みだけを削る方式は、短い入力では過剰に品質を落とし、長い入力ではKVキャッシュの増加を補えないことがある。

- **2025-04 · [Mosaic: Composite Projection Pruning for Resource-efficient LLMs](2025-2504.06323-mosaic-composite-projection-pruning-for-resource-efficient-llms.md)**  
  実装：[✓](https://github.com/blessonvar/Mosaic) ・ リポジトリ内被引用：1  
  Mosaicは、事前学習済み大規模言語モデルを限られたメモリの装置へ配置するため、Transformerの各線形射影に異なる削減率を割り当てる方式である。通常の非構造化枝刈りは重みを零化するため品質を比較的保てるが、重み行列の寸法を縮めない限り汎用の密行列演算ではメモリや時間の削減に結びつきにくい。

- **2025-12 · [TOGGLE: Temporal Logic-Guided Large Language Model Compression for Edge](2025-2512.16855-toggle-temporal-logic-guided-large-language-model-compression-for-edge.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  言語特性を信号時相論理で仕様化し、そのロバストネスを制約にしたベイズ最適化で層別の量子化と枝刈りを再学習なしに決めることで、特性を満たす範囲で最大3.3倍の計算量削減と68.8%のサイズ削減を得たエッジ向け圧縮の枠組み。

- **2025-12 · [PerCache: Predictive Hierarchical Cache for RAG Applications on Mobile Devices](2025-2601.11553-percache-predictive-hierarchical-cache-for-rag-applications-on-mobile-de.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  質問と回答の組と知識断片の中間テンソルを2層に貯め、空き時間に将来の質問を予測して先回りで満たす携帯向け階層キャッシュで、PerLTQAの平均遅延を最も強い比較対象の64.94秒から23.73秒へ63.5%削減した。

- **2025-12 · [Input-Adaptive Visual Preprocessing for Efficient Fast Vision-Language Model Inference](2025-2512.20839-input-adaptive-visual-preprocessing-for-efficient-fast-vision-language-m.md)**  
  実装：[✓](https://github.com/kmdavidds/mlfastlm) ・ リポジトリ内被引用：0  
  画像の複雑さに応じて解像度と切り抜きを変える前処理をFastVLMの前に置き、モデル無変更で視覚トークンを55パーセント超、画像あたり推論時間を50パーセント超減らす軽量な効率化。

- **2025-12 · [Efficient Vision-Language Reasoning via Adaptive Token Pruning](2025-2512.12701-efficient-vision-language-reasoning-via-adaptive-token-pruning.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ViTとLLMの境界でCLS自己注意による物体顕著度とCLIPテキスト・パッチ間類似度を重みαで統合し、再学習もモデル内部改変もなしに重要視覚トークン上位K個だけを通す適応型トークン枝刈りATPの設計と予備評価を示した。

- **2025-12 · [AutoNeural: Co-Designing Vision-Language Models for NPU Inference](2025-2512.02924-autoneural-co-designing-vision-language-models-for-npu-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  視覚エンコーダを深さ方向分離畳み込みのMobileNet系へ、言語バックボーンをTransformerと状態空間層のハイブリッドへ置き換え、量子化の脆さとKVキャッシュのメモリ入出力を構造から消すことで、車載NPU上で14倍の低遅延と7倍低い量子化誤差を実機で示したNPUネイティブな視覚言語モデルの共同設計。

- **2025-12 · [Atom: Efficient On-Device Video-Language Pipelines Through Modular Reuse](2025-2512.17108-atom-efficient-on-device-video-language-pipelines-through-modular-reuse.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  動画言語パイプラインをエンコーダと共有言語デコーダのモジュールへ分解し、常駐再利用とクリップ並列で再読込と直列実行を消すことで、スマートフォン上のエンドツーエンド遅延を27〜33%削減しつつピークメモリ増を約40MBに抑えるオンデバイス実行システム。

- **2025-11 · [Why Should the Server Do It All?: A Scalable, Versatile, and Model-Agnostic Framework for Server-Light DNN Inference over Massively Distributed Clients via Training-Free Intermediate Feature Compression](2025-2511.11608-why-should-the-server-do-it-all-a-scalable-versatile-and-model-agnostic-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  分割推論の中間特徴を非対称トップK、大きさ分割、適応ビット量子化の3段で正確な比率に圧縮し、計算をエッジへ寄せることで、上り通信を最大10分の1、サーバGPU時間を最大4.4分の1にし、精度低下を概ね3ポイント以内に収めた学習不要の分散推論基盤。

- **2025-11 · [Rethinking I/O Caching for Large Language Model Inference on Resource-Constrained Mobile Platforms](2025-faa7452ce887-rethinking-i-o-caching-for-large-language-model-inference-on-resource-co.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  モバイルLLM推論のファイルアクセスを実トレースで分析し、一回走査・ホット集合・重みループの3パターンを抽出して、ホット集合の全量保持とループのピン留めを行うバッファキャッシュ方針と必要容量の見積もり式を提案し、端末級ごとの実行可能モデル規模を示した研究。

- **2025-11 · [On-Demand Multi-Task Sparsity for Efficient Large-Model Deployment on Edge Devices](2025-2511.19986-on-demand-multi-task-sparsity-for-efficient-large-model-deployment-on-ed.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  重みをブロック単位に分割し、タスク間でスキップするブロックを揃えて切替え時の差分読み込みだけにし、遷移統計で次タスクのブロックをCPUメモリへ先読みする枠組み。実車のRTX 3090環境で切替え遅延96.1〜240.6ミリ秒とGPUメモリ最大46%削減を、精度を保ったまま達成した。

- **2025-11 · [Joint Partitioning and Placement of Foundation Models for Real-Time Edge AI](2025-2512.01039-joint-partitioning-and-placement-of-foundation-models-for-real-time-edge.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  基盤モデルの層分割とエッジノードへの配置を実行時に決め直す適応型分割推論の枠組みを定式化し、想定シナリオの期待値として帯域20Mb/sで遅延を500ミリ秒から200ミリ秒へ下げる見積もりを示したオーケストレーション研究。

- **2025-11 · [DisCEdge: Distributed Context Management for Large Language Models at the Edge](2025-2511.22599-discedge-distributed-context-management-for-large-language-models-at-the.md)**  
  実装：[✓](https://github.com/ChaosRez/llm-context-management) ・ リポジトリ内被引用：0  
  会話文脈をトークン列としてエッジノード間に複製し、ターンカウンタで版を照合して整合性を保つ分散文脈管理 DisCEdge を実装し、生テキスト方式より応答の中央値を最大14.46パーセント短縮し、クライアント保持方式より要求サイズの中央値を90パーセント減らした実機研究。

- **2025-10 · [zFLoRA: Zero-Latency Fused Low-Rank Adapters](2025-2510.25784-zflora-zero-latency-fused-low-rank-adapters.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  低ランクアダプタの前方・後方行列の配置順をブロック内で反転し、拡張した隠れ表現を注意機構と全結合ネットワークを跨いで持ち越すことで、層ごとの出力加算と入力拡張、および位置埋め込みの次元汚染を消した融合アダプタ。18タスクで通常アダプタと同等の精度を保ち、サーバ用グラフィックスプロセッサとスマートフォンのニューラルプロセッサでベースモデル並みの速度を実測した。

- **2025-10 · [ShishuLM: Achieving Optimal and Efficient Parameterization with Low Attention Transformer Models](2025-2510.13860-shishulm-achieving-optimal-and-efficient-parameterization-with-low-atten.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  後半層の注意の冗長性に基づき、上位層を全結合だけのブロックへ置き換えて事前学習する効率的な言語モデル。注意を約3分の2残す構成で土台と同等の品質と生成効率の改善を示し、重み共有でさらに容量を削る。

- **2025-10 · [Enabling Near-realtime Remote Sensing via Satellite–Ground Collaboration of Large Vision–Language Models](2025-2510.24242-enabling-near-realtime-remote-sensing-via-satellite-ground-collaboration.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  衛星には小型の視覚言語モデルと地上知識アーカイブの部分集合、地上には大型モデルと完全なアーカイブを置き、短い通信窓で衛星側アーカイブを適応更新しつつ、類似度と信頼度の2段階テストで処理場所を振り分ける衛星・地上協調推論。平均遅延を76〜95%短縮し精度も維持・向上させる。

- **2025-09 · [Progressive Weight Loading: Accelerating Initial Inference and Gradually Boosting Performance on Resource-Constrained Environments](2025-2509.22319-progressive-weight-loading-accelerating-initial-inference-and-gradually-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  生徒モデルで即座に推論を始め、教師のブロックを後から1つずつ差し替えて精度を教師水準まで段階的に上げる方式。可逆特徴変換器で生徒と教師の中間特徴を双方向にそろえ、ランダムな層差し替えで混合モデル自体を訓練するランダムクロス損失により、ResNetで初回推論24.3ミリ秒のまま最大精度94.8パーセントを達成する。

- **2025-09 · [Context-Driven Performance Modeling for Causal Inference Operators on Neural Processing Units](2025-2509.25155-context-driven-performance-modeling-for-causal-inference-operators-on-ne.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  これを避けるために、減衰や帯状の構造を持つ注意、固定サイズの状態へ過去を圧縮する状態空間モデル、一次元畳み込みなどが提案されてきたが、理論上の計算量が小さい方式が、端末向けの神経処理装置（以下、エヌピーユー）でも速いとは限らない。

- **2025-09 · [CIFLEX: Contextual Instruction Flow for Sub-task Execution in Multi-Turn Interactions with a Single On-Device LLM](2025-2510.01239-ciflex-contextual-instruction-flow-for-sub-task-execution-in-multi-turn-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  主経路のKVキャッシュを残したまま指示だけを差し替えてサブタスクを側経路で実行し、終われば主経路へ戻る実行方式と、二値分類へ分解したサブタスク選択により、多ターン会話の再プリフィル費用を同等の品質で抑えるオンデバイス向け実行システム。

- **2025-08 · [Efficient Edge LLMs Deployment via HessianAware Quantization and CPU GPU Collaborative](2025-2508.07329-efficient-edge-llms-deployment-via-hessianaware-quantization-and-cpu-gpu.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本研究は、GPUメモリが限られた端末でMixture-of-Experts（MoE）モデルを実行する際の二つの問題を同時に扱う。第一に、重みだけでなく活性値も整数8ビットへ量子化すると、少数の極端な活性値が量子化範囲を支配し、精度が悪化し得る。

- **2025-07 · [WhisperKit: On-device Real-time ASR with Billion-Scale Transformers](2025-2507.10860-whisperkit-on-device-real-time-asr-with-billion-scale-transformers.md)**  
  実装：[✓](https://github.com/argmaxinc/WhisperKit) ・ リポジトリ内被引用：0  
  ブロック対角マスク自己蒸留・Stateful KV更新・外れ値分離混合ビットパレット圧縮によりWhisper Large v3 TurboをApple Neural Engineへ最適化し、0.6 GB容量でクラウドAPI並みの0.46秒遅延と2%級WERを実現するWhisperKitを提案した。

- **2025-06 · [Ubiquitous memory augmentation via mobile multimodal embedding system](2025-5504da64243a-ubiquitous-memory-augmentation-via-mobile-multimodal-embedding-system.md)**  
  実装：[✓](https://github.com/caidongqi/Mobile-Search-Engine/tree/pc) ・ リポジトリ内被引用：0  
  端末上のマルチモーダル埋め込みを早期終了の粗い埋め込みで肩代わりし、検索時に残りの層で仕上げるReminisceは、終了予測・共有LoRAによる癒合・投機的な細粒度検索の3設計で、精度低下を抑えながら平均12.4倍のスループットと大幅な省電力を達成する。

- **2025-06 · [TensorSLM: Energy-efficient Embedding Compression of Sub-billion Parameter Language Models on Low-end Devices](2025-2506.13514-tensorslm-energy-efficient-embedding-compression-of-sub-billion-paramete.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  トークン埋め込みを1本ずつテンソルトレイン分解して行列積状態で保存する学習不要の圧縮で、埋め込み層を約2倍圧縮しても性能を概ね保ち、Raspberry Pi 5級デバイスでの推論エネルギーを推定で約半分にした。

- **2025-06 · [Enabling On-Device Medical AI Assistants via Input-Driven Saliency Adaptation](2025-2506.11105-enabling-on-device-medical-ai-assistants-via-input-driven-saliency-adapt.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  医療ドメインの入力で測ったニューロン顕著性（活性化のL2ノルムとヤコビアンの二段指標）に基づき、フィードフォワード層を構造化プルーニングし、LoRAで適応し、4ビット量子化してエッジデバイスへ載せる圧縮フレームワーク。

- **2025-05 · [FastMamba: A High-Speed and Efficient Mamba Accelerator on FPGA with Accurate Quantization](2025-2505.18975-fastmamba-a-high-speed-and-efficient-mamba-accelerator-on-fpga-with-accu.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  アダマール変換による8ビット量子化と、SSM向けの2の累乗量子化・非線形関数の線形近似を組み合わせ、Mamba2をFPGAでプリフィル最大68.80倍（CPU比）まで加速する専用アクセラレータ。

- **2025-05 · [A Unified and Resource-Aware Framework for Adaptive Inference Acceleration on Edge and Embedded Platforms](2025-177e2a269635-a-unified-and-resource-aware-framework-for-adaptive-inference-accelerati.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  混合精度量子化・疎な注意・動的エキスパートルーティングをトークン複雑度の推定で統合し、入力とハードウェアへ適応する推論加速フレームワーク。LLaMA-7Bで遅延58%・メモリ57%削減、Jetson Orin NXとA100の両方で評価した。

- **2025-04 · [CarbonCall: Sustainability-Aware Function Calling for Large Language Models on Edge Devices](2025-2504.20348-carboncall-sustainability-aware-function-calling-for-large-language-mode.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エッジでのLLM関数呼び出しに対し、埋め込み検索と再順位付けでツール候補を絞り、電力の炭素強度予測で電力上限を動かし、スループットが落ちたら量子化の強いモデル版へ切り替える枠組み。炭素排出を最大52%、消費電力と実行時間を30%削減する。

- **2025-02 · [CoSMoEs: Compact Sparse Mixture of Experts](2025-2503.00245-cosmoes-compact-sparse-mixture-of-experts.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  端末規模で計算量と総パラメータを揃えた公平な比較によりMoEが密モデルを上回ることを示し、重み分解エキスパートと、入れ替えを6倍減らすブロック単位選択損失でオフロード推論を1.5倍高速化した研究。

- **2025-01 · [Lightweight and Post-Training Structured Pruning for On-Device Large Lanaguage Models](2025-2501.15255-lightweight-and-post-training-structured-pruning-for-on-device-large-lan.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  LLMを小型GPUやエッジデバイスへ配置する際、重み行列の疎化だけでは、専用の疎行列カーネルがなければ実行速度を改善しにくい。層やニューロンを物理的に削除する構造化剪定は、通常の密行列演算でもパラメータ数・演算量を減らせるが、削除による品質低下が大きくなりやすい。削除後は、校正入力に対する元の線形出力を最小二乗問題で再構成するマスク調整を行う。

### 3年前（2024-01〜2024-12）

- **2024-06 · [PowerInfer-2: Fast Large Language Model Inference on a Smartphone](2024-2406.06282-powerinfer-2-fast-large-language-model-inference-on-a-smartphone.md)**  
  実装：[✓](https://github.com/Tiiny-AI/PowerInfer) ・ リポジトリ内被引用：94  
  PowerInfer-2は、利用頻度を測った重みだけをスマホの高速メモリへ置き、残りをUFSから読みつつCPU・NPU計算と重ねて、容量不足と読出し待ちを減らす方式。

- **2024-08 · [SwapMoE: Serving Off-the-shelf MoE-based Large Language Models with Tunable Memory Budget](2023-2308.15030-swapmoe-serving-off-the-shelf-moe-based-large-language-models-with-tunable-memor.md)**  
  実装：✓ ・ リポジトリ内被引用：42  
  SwapMoEは、全専門家をメモリに置けない問題に対し、層ごとの仮想枠へ入力で選ばれた専門家重みを入れ替え、メモリ容量と重み転送を抑える方式。

- **2024-07 · [Mobile Edge Intelligence for Large Language Models: A Contemporary Survey](2024-2407.18921-mobile-edge-intelligence-for-large-language-models-a-contemporary-survey.md)**  
  実装：✓ ・ リポジトリ内被引用：41  
  本論文は、LLM向けの移動体エッジ知能をMEI4LLMと呼び、その設計空間を通信・計算・記憶の三資源で整理する。

- **2024-03 · [MELTing point: Mobile Evaluation of Language Transformers](2024-2403.12844-melting-point-mobile-evaluation-of-language-transformers.md)**  
  実装：[✓](https://github.com/brave-experiments/MELT-public) ・ リポジトリ内被引用：18  
  モデル読込み中の操作不能、端末の発熱、連続実行での動作周波数低下、バッテリー消費、量子化による回答品質の劣化も重要である。原著の評価条件では4ビットモデルの生成スループットが3ビットモデルより平均24.77%高かった。

- **2024-01 · [BlockFFN: Towards End-Side Acceleration-Friendly Mixture-of-Experts with Chunk-Level Activation Sparsity](2025-2507.08771-blockffn-towards-end-side-acceleration-friendly-mixture-of-experts.md)**  
  実装：[✓](https://github.com/thunlp/BlockFFN) ・ リポジトリ内被引用：5  
  要点: BlockFFNは、混合専門家（Mixture-of-Experts; MoE）の「1トークン当たりは疎でも、複数トークンをまとめるとほぼ全専門家が必要になる」という弱点を狙う。

- **2024-09 · [Hermes: Memory-Efficient Pipeline Inference for Large Models on Edge Devices](2024-2409.04249-hermes-memory-efficient-pipeline-inference-for-large-models-on-edge-devi.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  層単位で重みをディスクから読み込みながら計算し、計算済みの層を即座に破棄する動的メモリ管理と、複数エージェントによる並列先読みでロード待ちの空転を埋めるパイプライン機構PipeLoadにより、精度を落とさずメモリを最大90.3%削減し最大4.24倍高速化するエッジ向け推論方式。

- **2024-08 · [Squid: Long Context as a New Modality for Energy-Efficient On-Device Language Models](2024-2408.15518-squid-long-context-as-a-new-modality-for-energy-efficient-on-device-lang.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  Squidは、長文脈を扱う言語モデルの入力処理を小型モデルへ移し、回答を生成する大型モデルには短い潜在表現だけを渡す方式である。原著は単一のNVIDIA A100 80GB上で、直接Qwen2-7Bへ入力する方式の平均推論時間20.71秒に対してSquidは4.32秒、比率4.79倍を報告する。

- **2024-08 · [FactorLLM: Factorizing Knowledge via Mixture of Experts for Large Language Models](2024-2408.11855-factorllm-factorizing-knowledge-via-mixture-of-experts-for-large-languag.md)**  
  実装：[✓](https://github.com/zhenwuweihe/FactorLLM) ・ リポジトリ内被引用：1  
  FactorLLMは、学習済みの密な言語モデルのFeed-順伝播 Network（フィードフォワード層）を複数の小さな専門家へ分割し、各トークンに必要な専門家だけを実行することで、推論時のフィードフォワード層演算量を削減する手法である。

- **2024-06 · [Crayon: Customized On-Device LLM via Instant Adapter Blending and Edge-Server Hybrid Inference](2024-2406.07007-crayon-customized-on-device-llm-via-instant-adapter-blending-and-edge-se.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  基礎LoRAのプールを共同学習しておき、利用者の少量の例との類似度で即座に合成してカスタムLoRAを作ることで端末内学習なしにカスタマイズし、2割だけサーバーへ逃がすハイブリッドと合わせてMMLU平均を31.0から47.6パーセントへ上げた研究。

- **2024-12 · [Deploying Foundation Model Powered Agent Services: A Survey](2024-2412.13437-deploying-foundation-model-powered-agent-services-a-survey.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  本論文は、基盤モデル（foundation モデル）を使うエージェントサービスを、端末、エッジ、クラウドにまたがる異種資源上へ配備する際のシステム技術を整理した文献サーベイである。

- **2024-11 · [EASTER: Learning to Split Transformers at the Edge Robustly](2024-98ba30692c49-easter-learning-to-split-transformers-at-the-edge-robustly.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ニューロンの分割と複製の設計を自動探索するEASTERにより、Vicuna-7Bのデバイスあたりメモリを65.80%減らし、4台中3台の故障でも精度の崩れを抑えた研究。

- **2024-07 · [Co-Designing Binarized Transformer and Hardware Accelerator for Efficient End-to-End Edge Deployment](2024-2407.12070-co-designing-binarized-transformer-and-hardware-accelerator-for-efficien.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  二値化TransformerのモデルBMTと専用アクセラレータBATを設計空間探索で共同最適化し、GLUEの精度をほぼ保ったままFPGA上で先行アクセラレータ比スループット最大49.37倍とエネルギー効率最大88.53倍を実測したエッジ向け共同設計。

- **2024-06 · [EdgeTran: Device-Aware Co-Search of Transformers for Efficient Inference on Mobile Edge Platforms](2024-2303.13745-edgetran-device-aware-co-search-of-transformers-for-efficient-inference-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  Transformerのアーキテクチャとエッジデバイスの組を、遅延・エネルギー・ピーク電力の代理モデル予測に基づくベイズ最適化で共同探索し、成長・枝刈りの後処理で詰めるEdgeTran。BERTBaseより2.8倍小さくGLUEで0.8%高精度なモデルを得た。

- **2024-02 · [Merino: Entropy-driven Design for Generative Language Models on IoT Devices](2024-2403.07921-merino-entropy-driven-design-for-generative-language-models-on-iot-devic.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  重み行列の特異値エントロピーを有効性制約付きで最大化する数理計画により、学習なしでモバイル向け生成言語モデルの建築を決め、OPT-350Mと同等以上の精度をパラメータ82%削減で達成しJetson Nanoで4.9倍高速なモデル群MeRinoを設計した研究。

### 4年前（2023-01〜2023-12）

- **2023-08 · [EdgeMoE: Empowering Sparse Large Language Models on Mobile Devices](2023-2308.14352-edgemoe.md)**  
  実装：[✓](https://github.com/UbiquitousLearning/mllm) ・ リポジトリ内被引用：78  
  MoE エキスパートを外部ストレージ化し、エキスパート別混合量子化と活性相関に基づく先読み・キャッシュでモバイル推論のI/O律速を緩和する。

- **2023-09 · [LLMCad: Fast and Scalable On-device Large Language Model Inference](2023-2309.04255-llmcad-fast-and-scalable-on-device-large-language-model-inference.md)**  
  実装：✓ ・ リポジトリ内被引用：32  
  端末で言語モデルを動かす場合、モデル重みがメモリ容量を超えると、生成のたびにストレージから重みを読み直すことがある。原著の構成は三つの機構からなる。Jetson TX2/Orin NXとAndroidスマートフォンで、標準の大型モデル単独生成に対してトークン当たり平均時間をIoT端末で2.9〜9.3倍、スマートフォンで3.47〜4.67倍短縮したと報告する。

- **2023-04 · [SwiftTron: An Efficient Hardware Accelerator for Quantized Transformers](2023-2304.03986-swifttron-an-efficient-hardware-accelerator-for-quantized-transformers.md)**  
  実装：[✓](https://github.com/albertomarchisio/SwiftTron) ・ リポジトリ内被引用：1  
  量子化トランスフォーマーの全演算を、再量子化ユニットと整数近似の非線形演算ユニットで浮動小数点へ戻さず実行する専用ASICで、RoBERTa-baseをGPU比3.81倍で実行する設計。

- **2023-11 · [Enabling ImageNet-Scale Deep Learning on MCUs for Accurate and Efficient Inference](2023-8275eff6666e-enabling-imagenet-scale-deep-learning-on-mcus-for-accurate-and-efficient.md)**  
  実装：[✓](https://github.com/sulaimansadiq/TinyOps) ・ リポジトリ内被引用：0  
  この級の計算機で深層学習を動かす従来のやり方は、内部メモリに収まる範囲でモデルの幅（チャネル数の倍率）と入力解像度を絞ることだった。本論文はまず、この内部メモリ設計空間で作られたモデルが、精度が低いだけでなく遅延も大きいことを実測で示す。

- **2023-10 · [Accelerating Transformers with Fourier-Based Attention for Efficient On-Device Inference](2023-575025139803-accelerating-transformers-with-fourier-based-attention-for-efficient-on-.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  FNetは、MHA層全体を2次元離散フーリエ変換（DFT）で置き換え、出力の実部だけを次へ渡すフーリエ注意を提案し、GPU上では大きな高速化を示した。

### 5年前（2022-01〜2022-12）

- **2022-06 · [Language model compression with weighted low-rank factorization](2022-2207.00112-language-model-compression-with-weighted-low-rank-factorization.md)**  
  実装：✓ ・ リポジトリ内被引用：73  
  本論文は、事前学習・タスク別微調整を終えた言語モデルの大きな線形層を、低ランクの二つの行列に置き換える圧縮方法を扱う。著者らは、特異値が小さい成分を除去しても必ずしもタスクへの影響が小さくないことをBERTの実験で示した。

- **2022-03 · [Overcoming Oscillations in Quantization-Aware Training](2022-2203.11086-overcoming-oscillations-in-quantization-aware-training.md)**  
  実装：[✓](https://github.com/qualcomm-ai-research/oscillations-qat) ・ リポジトリ内被引用：9  
  量子化対応学習（Quantization-Aware 学習; QAT）は、訓練中に低ビットの重みと活性を模擬し、推論時に使う整数化済みネットワークの精度を回復する手法である。ImageNetのMobileNetV3-Smallでは重み・活性3/3ビットのLSQ基準52.0%に対し、減衰59.0%、凍結58.9%を報告する。

- **2022-07 · [STI: Turbocharge NLP Inference at the Edge via Elastic Pipelining](2022-2207.05022-sti-turbocharge-nlp-inference-at-the-edge-via-elastic-pipelining.md)**  
  実装：✓ ・ リポジトリ内被引用：8  
  Transformerをシャード単位で深さ・幅・ビット幅を調整できる弾力的なサブモデルにし、重要度順に入出力予算を配るパイプライン計画と小さなプリロードで、モバイル端末の数百ミリ秒目標を満たしながら常駐方式比でメモリを平均122倍削減する推論エンジン。

- **2022-11 · [QuantPipe: Applying Adaptive Post-Training Quantization for Distributed Transformer Pipelines in Dynamic Edge Environments](2022-2211.04515-quantpipe-applying-adaptive-post-training-quantization-for-distributed-t.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  エッジのパイプライン並列推論で、段間の活性値転送を学習後量子化で圧縮し、帯域変動に合わせてビット幅を自動で切り替えることで、帯域が落ちても処理性能を保ち、2ビットでも実用精度を維持する。

### 6年前（2021-01〜2021-12）

- **2021-07 · [FLAT: An Optimized Dataflow for Mitigating Attention Performance Bottlenecks](2021-2107.06419-flat-an-optimized-dataflow-for-mitigating-attention-performance-bottlene.md)**  
  実装：✓ ・ リポジトリ内被引用：4  
  注意の中間テンソルをオフチップへ書き戻さず、ロジットから適用までを行単位に融合とタイル化で処理し、メモリフットプリントを二乗から線形へ落として長系列でもアクセラレータを動かすデータフロー最適化。

- **2021-03 · [Hardware Acceleration of Fully Quantized BERT for Efficient Natural Language Processing](2021-2103.02800-hardware-acceleration-of-fully-quantized-bert-for-efficient-natural-lang.md)**  
  実装：✓ ・ リポジトリ内被引用：2  
  BERTの全要素を整数・固定小数点へ落とす完全量子化と、ビット幅再構成可能な演算器を持つFPGAアクセラレータの協調設計で、重み7.94倍圧縮とCPU比28.91倍の電力効率を得る方式。

- **2021-02 · [Dancing along Battery: Enabling Transformer with Run-time Reconfigurability on Mobile Devices](2021-2102.06336-dancing-along-battery-enabling-transformer-with-run-time-reconfigurabili.md)**  
  実装：✓ ・ リポジトリ内被引用：0  
  ブロック構造化剪定による単一共有バックボーンと強化学習で探したDVFS周波数別パターン集合を45ms以下で切替協調させ、モバイル実機のバッテリ駆動推論回数を最大4.96倍へ延長した枠組み。

### 7年前（2020-01〜2020-12）

- **2020-11 · [EdgeBERT: Sentence-Level Energy Optimizations for Latency-Aware Multi-Task NLP Inference](2020-2011.14203-edgebert-sentence-level-energy-optimizations-for-latency-aware-multi-tas.md)**  
  実装：✓ ・ リポジトリ内被引用：26  
  EdgeBERTは、資源制約の厳しい端末上で、自然言語分類を決められた応答時間内に実行しながら消費エネルギーを最小化するための、アルゴリズムと回路の共同設計である。これらは別々の比較であり、同一実行条件の速度改善倍率でも、LLMのトークン生成性能でもない（原著要旨、§8.2）。

- **2020-07 · [HAT: Hardware-Aware Transformers for Efficient Natural Language Processing](2020-2005.14187-hat-hardware-aware-transformers-for-efficient-natural-language-processin.md)**  
  実装：[✓](https://github.com/mit-han-lab/hardware-aware-transformers) ・ リポジトリ内被引用：19  
  Transformerの推論速度を改善するため、パラメータ数や浮動小数点演算回数（FLOPs）を減らすことは一般的だが、演算量が同じモデルでも機器によって実測遅延は大きく異なる。HAT（Hardware-Aware Transformers）はこの差を設計時に扱う。

### 9年前（2018-01〜2018-12）

- **2018-09 · [Intelligence Beyond the Edge: Inference on Intermittent Embedded Systems](2018-1810.07751-intelligence-beyond-the-edge-inference-on-intermittent-embedded-systems.md)**  
  実装：[✓](https://github.com/CMUAbstract/SONIC) ・ リポジトリ内被引用：1  
  環境発電マイコンの間欠電源下でのDNN推論に対し、ループ順序付き二重バッファと疎なアンドゥログでループ単位の冪等性を保証するSONIC、ベクタ加速器の自己較正を行うTAILS、および通信対推論エネルギー比から圧縮構成を選ぶGENESISを実装し、実機TI MSP430で従来間欠実行系比最大12.2倍の効率化を示した。
<!-- survey:auto:end -->
