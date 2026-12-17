# Gemini系 LLMリリース

Google Geminiファミリーの主要リリースを新しい順に記録する。初回バックフィル対象期間: **2026-03-04〜2026-09-05**。

このページでは、単に「性能強化」と書くのではなく、**どの入力形式を扱えるか、最大文脈長（context length）、一般API提供か限定提供か、主な用途が何か**を優先して記述する。

| リリース日 | モデル | 簡単な説明 | 公式リンク |
|---|---|---|---|
| 2026-12-16 | Gemini Live 1 / Gemini Live Duplex 1 | real-time音声・動画対話モデル2種（前回確認で未収録だった分を今回拾い上げ）。Live 1（`gemini-live-1`、stable / GA）はproduction voice agent向けで70言語超・2,000超のpreset voice、Live Interactions API（WebRTC / WebSocket）と従来のBidiGenerateContentの両対応、Gemini appのGemini Liveへ展開。Live Duplex 1（`gemini-live-duplex-1`、v1beta）はGoogle初のfull-duplexモデルで、聞く・見る・話すを同時に行い相槌や割り込みに対応、Live Interactions APIのみ。両モデルともimplicit context cachingでcached input 95%割引。Artificial Analysis Speech-to-Speech IndexでDuplex 1が1位、Live 1が3位という順位はGoogle報告値。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/ |
| 2026-12-10 | Gemini Transcribe 1 | Gemini初の「Gemini Audio」命名系の音声認識（speech-to-text）モデル。Gemini 3.5 Transcribeのdrop-in後継で、最大8時間の音声、word-level timestamp、15分未満の録音で最大8話者の話者分離、最大1,000語のcustom vocabulary、93言語対応、Smart transcription（voice editing）。有料tier価格は音声入力$1.25 / text出力$7.50（各100万token）で前世代より37%低い。Artificial Analysisのnon-streaming WER 2.2%（前世代2.6%）はGoogle報告値。Gemini API（Interactions API / generateContent）とGoogle AI Studioで提供開始。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/ |
| 2026-12-10 | Gemini Transcribe Live 1 | real-time streaming音声認識モデル。Gemini 3.5 Transcribe Liveのdrop-in後継で、8 kHz電話音声・騒音環境での精度とturn-taking latencyを改善。88言語対応、最大1,000語のcustom vocabulary、session最大10分のSmart transcription（multi-turn voice editing）。Voice ArenaのstreamingでWER・entity accuracyとも1位、Artificial Analysisのstreaming WER 2.6%はいずれもGoogle報告値。Gemini Live APIで提供開始。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/ |
| 2026-11-18 | Gemini 4 Neon | Gemini 4世代の新モデル。複雑なsoftware engineering、knowledge work、科学workflow向けで、frontier級の性能と高速なend-to-end task完了の両立を位置付けとする。最大1M-token context、価格は入力$3 / cached $0.15 / 出力$15（各100万token）。thinkingは4段階で調整可能。Gemini API（Google AI Studio）、Gemini for business、Google Antigravity、Gemini app（Pro / Ultra）へ展開し、cyber版はFairwind Programの審査済みdefender向けに順次提供。著者評価ではArtificial Analysis Intelligence Indexがxhigh thinkingで61（Google報告値、独立検証ではない）。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ |
| 2026-11-12 | Gemini 4 Hydrogen | 高速・実行tierの新モデル。日常のcodingとagentic workflow向けで、SearchのAI ModeではGemini 3.8 Flashのデフォルトを置き換える。最大1M-token contextで、window全域一律の入力$1.50 / 出力$7.50（各100万token）。著者評価ではArtificial Analysis Intelligence Indexがdefault high thinkingで51（Argonの50を上回る）、xhighで54（いずれもGoogle報告値）。AI Studio、Gemini API、Gemini app、Search等へ展開。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-Hydrogen/ |
| 2026-11-10 | Gemini 4 Carbon | Gemini 4世代の最上位モデルが一般提供（GA）。約2週間前のFairwind Program経由のcyber defender向け限定提供を経て、API（有料開発者・企業）とGoogle AI Ultra向けに展開。長時間agentic workflow、cybersecurity、科学的推論を重点とする。導入価格は入力$2 / 出力$10（各100万token）でArgonと同額。評価値はGoogle報告値で独立検証ではない。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/ |
| 2026-09-15 | Gemini 3.8 Live | Live API向けの低latency audio-to-audioモデル。real-time voice agentと対話を主用途とし、interleaved reasoning、既定のasynchronous function calling、session client content updateを備える。一般提供（GA）。 | https://ai.google.dev/gemini-api/docs/changelog |
| 2026-09-15 | Gemini 3.8 Live Extended Thinking | Live API向けの高reasoning audio-to-audioモデル。live audio interaction中のbackground reasoningを支援し、より深い推論が必要な音声agent用途を対象とする。一般提供（GA）。 | https://ai.google.dev/gemini-api/docs/changelog |
| 2026-09-02 | Gemini 3.8 Flash | software engineering、エージェント型タスク（agentic tasks）、複数段階推論を3.7 Flashから強化した高速・汎用モデル。text / image / audio / video入力に対応し、最大1M-token入力文脈と64K-token出力を持つ。Gemini API等で一般利用できるproduction向けモデル。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/ |
| 2026-09-02 | Gemini 3.8 Flash Cyber | Gemini 3.8 Flash系の基盤能力を、脆弱性探索（vulnerability discovery）や自動patch作成などcybersecurity用途へ調整した限定提供モデル。一般用途モデルではなく、Fairwind Program経由のtrusted defender向け提供として区別する。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/ |
| 2026-08-13 | Gemini 3.7 Flash | codingとtoolを組み合わせるエージェント型workflowを中心に3.6 Flashから更新したFlash系モデル。Flash系は最大性能だけでなく、latency・cost・throughputとのbalanceを重視する位置づけ。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/ |
| 2026-07-21 | Gemini 3.6 Flash | coding、knowledge work、multimodal処理とtoken効率を改善した汎用Flashモデル。大量requestを低latencyで処理するworkhorse用途を想定する。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-6-flash-3-5-flash-lite-3-5-flash-cyber/ |
| 2026-07-21 | Gemini 3.5 Flash-Lite | 3.5世代の低latency・低cost側モデル。高価な上位modelを毎request使わずに済むよう、分類・抽出・軽量tool利用など大量処理向けの位置づけ。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-6-flash-3-5-flash-lite-3-5-flash-cyber/ |
| 2026-05-19 | Gemini 3.5 Flash | Gemini 3.5世代のFlashモデル。推論だけでなくtool executionを含むエージェント型処理を統合した世代として公開。 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5/ |
| 2026-05-19 | Gemini Omni Flash | text・image・audio・videoを同じmodel familyで扱うmultimodalモデル。単に複数形式を入力できるだけでなく、異なるmodalをまたいだ理解・生成を狙うGemini Omni系の第一弾。 | https://blog.google/innovation-and-ai/technology/ai/google-io-2026-all-our-announcements/ |

## 用語メモ

- **Flash**: Gemini系で、最高性能だけでなくlatency・throughput・API costを重視する高速モデル系列。
- **Flash-Lite**: Flashよりさらに低cost・高throughput側へ寄せた系列。
- **マルチモーダル（multimodal）**: text以外にimage、audio、video等を同じmodelへ入力し、複数形式を横断して処理できること。
- **エージェント型タスク（agentic tasks）**: 1回回答して終わるのではなく、計画、tool呼び出し、結果確認、再試行を複数stepにわたって行うtask。
- **一般提供（general availability / production-ready）** と **限定提供**: API利用者全般が使えるmodelと、特定program・審査対象だけが使えるmodelを区別する。
