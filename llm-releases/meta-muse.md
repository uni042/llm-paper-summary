# Meta Muse系 LLMリリース

Meta Superintelligence LabsのMuse系主要モデルを新しい順に記録する。初回バックフィル対象期間: **2026-03-04〜2026-09-05**。

Muse系はmodel capabilityだけでなく、**どのproduct / APIで使えるか、public previewか一般提供か**を分けて記録する。

| リリース日 | モデル | 簡単な説明 | 公式リンク |
|---|---|---|---|
| 2026-12-18 | Muse Glimmer 1.5 | Muse系のopen-weightローカルモデル新版（前回確認で未収録だった分を今回拾い上げ）。総約29.6B（視覚encoder約1.8B含む）dense、52層でlocal 3層＋global 1層の繰り返し（sliding window 2,048、GQA 32/2）。text / image / video入力・text出力、context 1M+ token（1.0の131,072から拡張、video入力も新規）。BF16に加え、quantization-aware distillationで学習したINT4 / NVFP4 checkpointとDFlash-2 drafter（約2.8B）をApache-2.0で公開（利用規約policy併記）。4-bit KV cache併用で32GB RAMに1M contextが収まるというのはMeta報告値。ローカル推論package `muse-inference` も同時公開し、llama.cpp / ExecuTorch対応、vLLM / SGLangでのserving、TorchTitanでのfine-tuningを案内。hosted API提供は発表時点でなし。benchmarkはMeta報告値として扱う。 | [Meta発表](https://research.meta.ai/blog/muse-glimmer-1-5) / [公式重み](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) |
| 2026-12-17 | Muse Realtime Voice | Museの音声を担うspeech-to-speechモデルを開発者向けに公開（前回確認で未収録だった分を今回拾い上げ）。model IDは`muse-realtime-voice-1.0`、Meta Model API（WebSocket、session最大60分）とLiveKit / Pipecat経由で提供。会話自体は音声モデルが担い、検索・深い推論・actionはMuse系textモデルまたは開発者自身のagentへ非同期に委譲して結果を会話へ戻す構成。200超のpreset voice、検証済み11言語（学習は70言語超）、endpointing delay 200〜1,000ms調整可。価格は接続session時間$0.02/分（秒単位課金、無音含む）＋委譲先の推論token。Artificial Analysis Speech-to-Speech Index 87（Muse Ember 1.0 Max backend、入力音声1時間あたり$1.41）はMeta報告値（private evaluation）。重みは非公開。 | https://ai.meta.com/blog/muse-realtime-voice/ |
| 2026-11-09 | Muse Ember | Muse系の最小・最効率モデル（closed、重み非公開、parameter数非公表）。tool call、coding subtask、routing、抽出、長文書解析などagentが繰り返す作業向け。model IDは`muse-ember-1.0`。context 1,048,576-token、最大出力524,288-token、text / image / audio / video / PDF入力。Meta Model APIとMuse Codeで提供。価格は入力$0.10 / cached $0.004 / 出力$0.50（各100万token。入力200K-token超のrequestは3倍のtier）。 | https://research.meta.ai/blog/muse-ember |
| 2026-10-15 | Muse Spark Open | Muse Spark 1.3 API版とは別のopen-weightモデル。総816B / 有効42B、256 expertsから8を選択、視覚encoder 1.8B、最大1M context。text / image / video / audio入力とtext出力を公式model cardに記載。NVFP4 / BF16重みを公開し、公式カードの最低GPU memory案内は700GB / 2TB。Muse Model Licenseには表示条件があり、一定規模のMaaSは別契約が必要。 | [Meta発表](https://research.meta.ai/blog/muse-spark-open) / [公式重み](https://huggingface.co/collections/meta-models/muse-spark-open) |
| 2026-09-02 | Muse Spark 1.3 | codingとエージェント型タスク（agentic tasks）を中心に更新したMuse Spark系モデル。Muse CodeとMeta APIへ展開され、file編集・tool利用・複数step実行を伴うpersonal-agent系productの基盤として利用される位置づけ。 | https://ai.meta.com/ |
| 2026-07-09 | Muse Spark 1.1 | tool / computer use、coding、multimodal理解を強化した更新。Meta Model APIで**公開preview（public preview）**として提供され、stable一般提供とは区別する。 | https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/ |
| 2026-04-08 | Muse Spark | Metaのpersonal superintelligence路線に向けたMuse model familyの初期モデル。単発chatだけでなく、利用者の作業を継続的に補助するagent用途を主眼として記録。 | https://ai.meta.com/blog/ |

## 用語メモ

- **エージェント型タスク（agentic tasks）**: plan作成、tool呼び出し、結果確認、再試行を複数step行うtask。
- **computer use（コンピュータ操作）**: browserやdesktop UIをmodelが操作し、click・入力・画面確認を繰り返す能力。
- **公開preview（public preview）**: 一般利用者が試せるが、正式提供までにAPI・model仕様が変わる可能性がある段階。
- **personal agent（個人向けagent）**: 利用者のcontextやtoolへ接続し、複数回の操作を通じてtaskを完了するassistant型system。

MuseのAPI提供状況とweight公開は別問題なので、open-weight提供が確認された場合は個別に明記する。
