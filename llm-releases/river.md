# River

River-1-Baseは、River AIが2026-12-31に公開したopen-weightのbase modelである。instruction tuningやchat templateを持たない純粋な事前学習checkpointで、code・math・scientific reasoning・long contextを主対象とする（同社説明）。

## River-1-Base（2026-12-31）

- **規模・構造**: 総2,661.50B（2.66T）パラメータ、tokenごとのactive 52.8B（non-embedding matmul換算、50.4× sparsity）のMoE Transformer。62層すべてがLatent MoE（dense層なし、hidden size 8,192）で、各層1,536 routed expertsからtop-16を選ぶ（expert中間次元2,048、latent次元4,096）ほか、共有expert 2基（中間次元4,096）を常時使う。routed expertsが約2,401.53B、共有expertが12.48Bを占める。
- **注意機構・context**: 46層がsliding-window GQA（window 2,048、64 Q heads / 16 KV heads）、16層がProjected MLA（latent 512、NoPE＋Clipped SSMax）の3:1 hybrid構成で、native contextは1,048,576 tokens。FP8 serving時のglobal層KV cacheは576 bytes/tokenと案内される。
- **Engram conditional memory**: 第1層と第30層に、hashed 2-/3-/4-gram lookup table（各約733.3M行×160次元、合計約234.98Bパラメータ）を置く。推論時はhost CPU DRAMへ置き、sparse row gatherで参照する設計。
- **残差・その他**: 4-stream DS-mHC（Doubly-Stochastic Hyper-Connections）、gated RMSNorm、short convolution、語彙128,256（BOS 128000 / EOS 128001）。tokenizerはBOSを自動付与しないため、利用側で明示的に付ける必要がある。
- **学習**: 15.42T tokensで事前学習（16K contextで14.05T、262Kへ1.19T、native 1Mで178Bのcooldown）。同社は2,304基のNVIDIA GB300で57.3% MFU、97.7% rolling 24-hour goodput、約1.38M GPU-hours（例示単価$5.45/hrで約$7.5M）と報告する。いずれも同社報告値で、独立検証ではない。
- **開発者報告の評価・限界**: 同社は自社Private Eval Set（2026-12作成の新規code・arXiv、bits per byte換算）で比較対象open model中最低lossを報告する一方、初期20層のSwiGLU unitの25.5%がdormantであること、closed-book triviaと非英語web recallが33T-token学習のDeepSeek-V4-Pro-Baseに劣ることを限界として開示する。model card自体にbenchmark score表はない。
- **ライセンス・配布**: 独自のRiver Open Model License Agreement。組織規模を問わず商用利用・研究・fine-tuning・RL・蒸留・再配布が可能で、条件は配布する派生・downstreamモデルの名前に「River」を明確に含めること。重みはHugging Face `riverai-org/River-1-Base` で公開（254 safetensors shards、4,957.64 GiB / 5.32 TB、BF16中心で一部FP32）。参照実装は `trust_remote_code=True` が必要。
- **推論上の制約**: NVFP4 / MXFP8へpackedしてもGPU側重みは約1.71 TiB（EP16前提）＋Engram table約437.1 GiBをhost DRAMに置く構成が案内されており、単一nodeの `device_map="auto"` 前提ではない。consumer GPU単体での実行を意味しない。vLLM / SGLang等の推奨runtime手順はmodel cardで確認できていない。

## 一次資料

- [River公式発表（2026-12-31）](https://river.ai/river-1-base)
- [River-1-Base model card](https://huggingface.co/riverai-org/River-1-Base)
