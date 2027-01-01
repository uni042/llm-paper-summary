# 新LLMリリース一覧

主要LLMの新規公開・一般提供を**model family別**に整理する。

- 初回バックフィル対象: **2026-03-04〜2026-09-05**
- リリース情報の最終確認: **2027-01-02**（FW/LLM更新が7日滞ったため巡回でミューズが代行。対象期間は2026-12-27〜2027-01-02で、未収録だった12-21 Voxtral 3.1と12-23 GLM-5.4重み公開も拾い上げ）。2027-01-02にユーザー承認を受け、River-1-Baseを新規系列として追加
- 用語・可読性の最終監査: **2026-09-07**

2026-09-24に主要提供元の公式公開を再確認し、OpenAIのGPT-6 Sol / LunaとAnthropicのClaude Opus 5.5を追加した。GPT-6 Sol / LunaはAstra世代の能力をより低cost帯へ展開し、Claude Opus 5.5はOpus 5比の性能・効率・安全性を更新する。トップ表は各model familyの最新リリースを示す。

噂・リーク・単なる軽微variantは原則含めない。著名なmodel familyで直近半年に主要リリースがない場合は、その系統自体が一覧から消えないよう**直近の主要モデル1件だけ**を期間外として残す。

2026-10-22の確認でRecursive Flint 40B-A2.5Bを追加した。公式BF16配布、Apache-2.0、モデル規模とcontext設定、Ollama v0.40.8のmacOS限定対応を分けて記録する。

## この一覧の読み方

modelを比較するときは「flagship」「frontier」のような宣伝上の呼称だけでなく、以下を分けて見る。

- **API modelか重み公開（open-weight）か**: 自前hardwareへdownloadできるか
- **denseかMoEか**: 全weightを毎token使うか、一部expertだけ使うか
- **総パラメータ数（total parameters） / 有効パラメータ数（active parameters）**: 保存容量とtokenごとの主な演算量を分ける
- **文脈長（context length）**: 1 requestで参照できるtoken履歴の上限
- **マルチモーダル（multimodal）**: text以外にimage / audio / video等を扱えるか
- **提供段階**: 正式提供、preview、public beta、experimentalを区別する
- **tool / agent用途**: code生成だけか、browser・terminal・file等を使うmulti-step taskまで想定するか

## 各系統の最新リリース

| リリース日 | モデル | 系統 | 概要 | 詳細 |
|---|---|---|---|---|
| 2026-12-31 | Grok 5（beta） | Grok | SpaceX Super Intelligenceの新frontier modelが申請制betaで公開（一般提供ではない）。1.8T parameterのlooped transformer、coding・engineering・knowledge work向け。API価格は入力$2 / cached $0.2 / 出力$6（各100万token）でbeta期間は50%割引、1M-token long contextはbeta後3倍価格で提供予定。性能・速度は同社報告値。 | [Grok系](grok.md) |
| 2026-12-31 | River-1-Base（重み公開） | River | River AIの新規系列。2.66T総パラメータ／52.8B active（50.4× sparsity）のMoE base modelで、native 1,048,576-token context、15.42T tokensで事前学習。instruction tuningなしの純base checkpointをHugging Faceで公開。licenseは独自のRiver Open Model Licenseで、商用利用・fine-tuning・再配布可、配布する派生モデル名に「River」を含めることが条件。評価値は同社報告値。 | [River系](river.md) |
| 2026-12-30 | Qwen-Audio-4 / Qwen-Image-3.5 | Qwen | Alibaba Cloud Model StudioでAPI提供開始（重み公開なし）。Audio-4はASR（153言語）・ASR-Streaming・TTS（138言語）・native full-duplexのLiveの4種。Image-3.5は生成・編集統合で参照画像最大10枚、100回超の反復編集でのpixel-level一貫性とRGBA透明出力（Alibaba報告）。 | [Qwen系](qwen.md) |
| 2026-12-29 | MiniCPM-o 5.5（重み公開） | MiniCPM | OpenBMBのnative full-duplex omni-modal agent model。35B-A3B MoEでlive video・audioを処理しながら発話・推論・tool実行を並行。BF16 / GGUF / GPTQ / AWQ / INT4をApache-2.0で公開。評価値とLES 2.0のmemory削減はOpenBMB報告値。 | [MiniCPM系](minicpm.md) |
| 2026-12-28 | Kimi K3.2 Flash API開始 | Kimi | 12-22発表モデルのAPI提供（`kimi-k3.2-flash`）が開始。1M-token context、入力$0.30 / cached $0.006 / 出力$1.20、reasoning effort 5段階（既定max）。重み公開はこの時点で未実施。 | [Kimi系](kimi.md) |
| 2026-12-23 | GLM-5.4（重み公開） | GLM | 11-23発表のLoop Transformer flagship（約754B）の重みをMXFP8 / FP8 / BF16で公開。licenseは独自のGLM-5.4 Licenseで、年間売上10億ドル超のMaaS事業者は商用利用前にZ.aiのsecurity reviewが必要。 | [GLM系](glm.md) |
| 2026-12-21 | Voxtral 3.1（Public Preview） | Mistral | 音声モデル4種（Mini / Small Transcribe、Mini Transcribe Realtime、Mini TTS）がMistral API / AI StudioでPublic Preview。54言語の文字起こし、sub-500ms realtime、39言語TTS。重み公開の案内なし。 | [Mistral系](mistral.md) |
| 2026-12-21 | GPT-Ada（Voyager限定） | OpenAI GPT | 招待制プログラム「OpenAI Voyager」向けの限定frontier model（一般API/ChatGPT非公開）。半導体設計やkernel最適化等を対象とし、OpenAIはCodex上のGPT-6.3 Astraのスループット30%超向上などを報告。 | [OpenAI GPT系](openai-gpt.md) |
| 2026-12-21 | GPT-6.2 Cyber（限定公開） | OpenAI GPT | `GPT-6.2 Astra` のcybersecurity特化バリアント（一般公開ではなく審査済みDaybreak Redメンバー限定、API / Codex提供）。脆弱性探索・exploit開発・web pentesting向けに事後学習され、Preparedness評価はCybersecurity Critical、Bio-Chem High、AI Self-Improvement High（同社報告）。 | [OpenAI GPT系](openai-gpt.md) |
| 2026-12-18 | Muse Glimmer 1.5 | Meta Muse | open-weightローカルモデル新版。総約29.6B dense、text / image / video入力、context 1M+ token。BF16＋QAD学習のINT4 / NVFP4＋DFlash-2 drafterをApache-2.0で公開し、`muse-inference` も同時公開。 | [Meta Muse系](meta-muse.md) |
| 2026-12-18 | Nemotron-Labs Cascade-3-30B-A3B | NVIDIA Nemotron | agentic coding向けopen-weight MoE。総約31.6B / active約3B、最大1,048,576-token context、OpenMDW-1.1。Cascade RL＋multi-domain on-policy distillation、数値はNVIDIA報告値。 | [NVIDIA Nemotron系](nvidia.md) |
| 2026-12-18 | Gemini Helium | Gemini | Gemini 4 Hydrogen後継の高速・高効率モデル。1M-token context、入力$1.50 / 出力$7.50でHydrogenと同額、minimal thinking levelを再導入。Gemini agentの既定モデル。 | [Gemini系](gemini.md) |
| 2026-12-18 | GPT-Live-1.2 / Quip | OpenAI GPT | full-duplex音声にlive video・画面共有を追加。1.2は有料plan既定、QuipはFree / Go既定。APIでもvideo付きで提供し`speech_eagerness`を新設。 | [OpenAI GPT系](openai-gpt.md) |
| 2026-12-17 | Muse Realtime Voice | Meta Muse | speech-to-speechモデルを開発者公開。`muse-realtime-voice-1.0`、Meta Model API / LiveKit / Pipecat、$0.02/分＋委譲token、200超voice・検証済み11言語。 | [Meta Muse系](meta-muse.md) |
| 2026-12-17 | Mistral 5 Nano / Flash Preview（NemoChonk） | Mistral | NVIDIAと共同事前学習したopen-weight MoE preview。Nano総95.2B / active 6.7B（H100 1枚）、Flash総422.1B / active 24.1B。1M-token context、text + image入力、Mistral 5 Ecosystem Open-Weight License。 | [Mistral系](mistral.md) |
| 2026-12-16 | Gemini Live 1 / Live Duplex 1 | Gemini | real-time音声・動画対話モデル。Live 1はstable / GAで70言語超、Duplex 1は初のfull-duplexでv1beta。implicit caching 95%割引。 | [Gemini系](gemini.md) |
| 2026-12-11 | GPT-6.3 Astra | OpenAI GPT | GPT-6世代の新flagship。音声・動画の直接知覚と、Codex / Responses APIのpersistent mode（単一taskへ1日超も可）を新設。API価格は入力$8 / 出力$40で据え置き、serving速度25%向上（OpenAI報告）。同日、GPT-5系 / o3系がAPIでshutdown。 | [OpenAI GPT系](openai-gpt.md) |
| 2026-12-10 | Gemini Transcribe 1 / Transcribe Live 1 | Gemini | Gemini Audio命名系の音声認識モデル2種。batch版は最大8時間・最大8話者の分離・93言語、Live版は電話音声向けstreaming。batch版価格$1.25 / $7.50で前世代比37%低下。 | [Gemini系](gemini.md) |
| 2026-11-18 | Gemini 4 Neon | Gemini | Gemini 4世代の新モデル。最大1M-token context、入力$3 / 出力$15。複雑なcoding・分析・科学workflow向けで、高速なtask完了を重視。 | [Gemini系](gemini.md) |
| 2026-11-17 | Microsoft MAIモデル群 | Microsoft MAI | Ignite 2026で7モデルを発表。MAI Code 2 / Code 2 FlashとDecision 1.1が一般提供。数値はMicrosoft報告値。 | [Microsoft MAI系](microsoft-mai.md) |
| 2026-11-17 | GPT-6.2 Astra / Sol | OpenAI GPT | GPT-6世代の更新。Astraは入力$8 / 出力$40へ20%値下げし、ChatGPT Work / CodexとAPIで提供（通常のChatには追加されない）。最大1,050,000-token context。 | [OpenAI GPT系](openai-gpt.md) |
| 2026-12-04 | Qwen4-35B-A3B | Qwen | Qwen4系列初の重み公開モデル。ネイティブマルチモーダルMoE、主約35B・有効約3BにN-gram Embedding約20.5BとMTP約2Bを加え総量約56B。1,048,576-token context、Apache-2.0。 | [Qwen系](qwen.md) |
| 2026-11-16 | Qwen4-Max | Qwen | Qwen4世代flagshipの一般提供。最大1M-token context、text / image / video入力。重み非公開・fine-tuning不可のAPI専用。 | [Qwen系](qwen.md) |
| 2026-11-16 | Liquid AI d1.2 / d1.2-ultra | Liquid AI | 判断モデルの新版。音声入力と新task 5種を追加したhostedモデル（重み非公開）。旧d1系は非推奨化。 | [Liquid AI系](liquid-ai.md) |
| 2026-11-12 | Gemini 4 Hydrogen | Gemini | 高速・実行tierの新モデル。最大1M-token context、一律価格$1.50 / $7.50。SearchのAI Modeで3.8 Flashのデフォルトを置換。 | [Gemini系](gemini.md) |
| 2026-12-21 | Claude Opus 5.6 / Sonnet 5.6 | Claude | 長時間coding・分析・視覚/空間推論を強化した更新。1M-token context、max output 128K、Opus $4 / $20（fast mode $8 / $40）、Sonnet $2 / $10（claude.ai Free既定）。adaptive thinking常時ON、LLM事前学習研究・暗号等のsafeguardを導入。 | [Claude系](claude.md) |
| 2026-12-10 | Claude Duet（agent製品・GA） | Claude | Claude Opus 5.5基盤のproactive agent製品（waitlist撤廃でGA、150超の国・地域）。Pro/Max/Ultra/Teamに同梱し既存枠を共有、cloud VMで朝ブリーフ・バックグラウンド作業を実行。 | [Claude系](claude.md) |
| 2026-11-09 | Claude Fable 5.2 / Mythos 5.2 | Claude | 同一基盤の2構成。Fableは一般提供、Mythosは審査済み組織向け。$8 / $40へ値下げし出力は最大30%高速（Anthropic報告）。 | [Claude系](claude.md) |
| 2026-11-09 | Muse Ember | Meta Muse | Muse系最小のclosedモデル。agentの反復作業向けで、1,048,576-token context、$0.10 / $0.50。 | [Meta Muse系](meta-muse.md) |
| 2026-12-22 | Kimi K3.2 Flash | Kimi | Kimi K3系初の軽量・高速小型モデル（パラメータ規模・ライセンスは発表時未公開）。1M-token context、text / image / videoネイティブ入力、Kimi Work / Code等で順次提供中。API（$0.30 / $1.20、cached $0.006）および重み公開は数週間以内に順次予定。 | [Kimi系](kimi.md) |
| 2026-11-04 | Ripple-65B Preview | Recursive | Ricursive Intelligence初の汎用公開モデル。65B dense、Apache-2.0、最大1,048,576-token context。 | [Recursive系](recursive.md) |
| 2026-10-29 | Mistral Large 4（重み公開） | Mistral | previewを経て改良版checkpointの重みを公開しopen-weight化。約1.05T / 52B active、最大1M-token context。 | [Mistral系](mistral.md) |
| 2026-10-15 | Nemotron 3.5 Super VL | NVIDIA Nemotron | 総120B / 有効12Bのopen-weight視覚言語MoE。Mamba-2 / TransformerとC-RADIOを組み合わせ、最大1M context。 | [NVIDIA Nemotron系](nvidia.md) |
| 2026-10-15 | Nemotron 3.5 Bolt 74B-A9B 24GB | NVIDIA Nemotron | 総74B / 有効9Bの視覚言語MoE。24GB GPU向け設計値と約25GBの配布ファイル表示を区別する。 | [NVIDIA Nemotron系](nvidia.md) |
| 2026-09-20 | Step 5 Preview | StepFun | 総600B / 有効27Bの疎MoE。公式BF16重みのrepo commitは2026-09-20、最大1M context。画像入力は仕様表に記載。 | [StepFun系](stepfun.md) |
| 2026-11-23 | GLM-5.4 | GLM | GLM系初のLoop Transformer flagship。750B規模baseの28層を2回反復しparameter増なしで推論深度を増やす。hybrid KV cacheとsparse attention index再利用で1M context対応。GLM Coding Planで提供。 | [GLM系](glm.md) |
| 2026-12-14 | DeepSeek-V4.1-Flash-1214 | DeepSeek | V4.1-Flashの後継snapshot。並列tool callでend-to-endのtask時間を短縮し、computer useとcodingを強化。Web / App / APIで提供し、重みはMIT licenseで公開、context 1M-token。公式評価は著者報告値で、hardware実測tokens/sの倍率とは区別する。 | [DeepSeek系](deepseek.md) |
| 2026-12-15 | Nemotron 3.5 Decision 8B | NVIDIA Nemotron | NVIDIA初のdecision model。総8.49B、text生成をせず選択肢ごとの確率を1回のforwardで返す。最大131,072-token入力、BF16 / NVFP4重みをOpenMDW-1.1で公開。 | [NVIDIA Nemotron系](nvidia.md) |
| 2026-08-12 | Grok 4.6 | Grok | 長時間agent、coding、visual / interactive taskを重点にした上位model。最大500K-token context。 | [Grok系](grok.md) |
| 2026-06-03 | Gemma 4 12B Unified | Gemma | Gemma 4世代の12B級open-weight Unified model。大規模MoEよりweight規模が小さく、量子化時のローカル利用も検討しやすい帯域。 | [Gemma系](gemma.md) |
| 2026-06-01 | MiniMax M3 | MiniMax | 1M contextとimage / video入力を持つopen-weight multimodal model。coding・multi-step agent workを対象。 | [MiniMax系](minimax.md) |
| 2026-03-04 | Phi-4-reasoning-vision-15B | Phi | 約15B parameterのopen-weight multimodal reasoning model。math / science、UI・image理解を重点対象。 | [Phi系](phi.md) |
| 2025-04-05 | Llama 4 Scout / Maverick | Llama | **期間外最新**。Meta Llama初のnative multimodal MoE世代。Scout / Maverickとも約17B activeでopen weights。 | [Llama系](llama.md) |

## 系統別ページ

- [Liquid AI系](liquid-ai.md)
- [Recursive系](recursive.md)
- [Qwen系](qwen.md)
- [Llama系](llama.md)
- [OpenAI GPT系](openai-gpt.md)
- [Claude系](claude.md)
- [Gemini系](gemini.md)
- [Gemma系](gemma.md)
- [DeepSeek系](deepseek.md)
- [Mistral系](mistral.md)
- [Grok系](grok.md)
- [Kimi系](kimi.md)
- [GLM系](glm.md)
- [MiniMax系](minimax.md)
- [MiniCPM系](minicpm.md)
- [Phi系](phi.md)
- [Meta Muse系](meta-muse.md)
- [StepFun系](stepfun.md)
- [NVIDIA Nemotron系](nvidia.md)

## 更新ルール

各modelについて最低限、**model名 / release日 / 何が変わったか / 提供形態 / 公式link**を記録する。各系統ページは新しい順に並べ、新規model追加時はこのトップページの「各系統の最新リリース」も必ず更新する。

重み公開（open-weight）modelでは、重要な場合に以下も追記する。

- 総parameter数とactive parameters
- expert数 / Top-k routingなどMoE構造
- context length
- vision / audio / video対応
- license
- Hugging Face / ModelScope等の入手先
- llama.cpp / Ollama / vLLM等の主要runtime対応状況
- 量子化時のRAM / VRAM目安

### 用語上の方針

- **open-weight** と **open source** を同義にしない。
- **total parameters** と **active parameters** を混同しない。
- 「agentic」「frontier」「workhorse」だけで説明を終えず、何をするmodelなのかを具体化する。
- preview / beta / experimentalの性能値や提供条件をstable releaseと混同しない。
- context lengthが大きくても、実際に長contextを高速に動かせるかはKV cache、runtime、hardware memoryに依存することを必要に応じて明記する。
