# Claude系 LLMリリース

Anthropic Claudeファミリーの主要リリースを新しい順に記録する。初回バックフィル対象期間: **2026-03-04〜2026-09-04**。

Claude系はmodel名だけでは用途差が分かりにくいため、このページでは**どの程度長いtaskを想定するか、coding・専門知識・研究など何へ重点を置くか**を中心に記述する。

| リリース日 | モデル | 簡単な説明 | 公式リンク |
|---|---|---|---|
| 2026-12-21 | Claude Opus 5.6 / Claude Sonnet 5.6 | 5.5世代の後継モデル群（API ID: `claude-opus-5-6` / `claude-sonnet-5-6`）。両モデルとも最大1M-token context・最大128K-token output、価格は5.5と同額のOpus 5.6 入力$4 / cached read $0.20 / 出力$20、Sonnet 5.6 入力$2 / cached read $0.10 / 出力$10（各100万token；Opus 5.6のfast modeはGoogle Cloudで提供・platform予定で入力$8 / 出力$40・最大2.5倍速）。adaptive thinkingが常時ONとなり、thinking無効化や`temperature`/`top_p`/`top_k`指定は400エラーとなる。Opus 5.6は調査・自己検証と視覚/空間推論を強化し（FrontierCode 2.0 Main 57.6% Xhigh、Terminal-Bench 4.1 73.0%、BenchCAD 2.1 91.4%、いずれもAnthropic報告値）、Sonnet 5.6はclaude.ai Freeプランの既定モデルへ採用（FrontierCode 2.0 Main 52.1%、Terminal-Bench 4.1 67.9%、同社報告値）。高リスク領域（生物CB-2判定に基づくOpus 5.6保護、暗号・数論・複雑性理論研究、Opus 5.6でのLLM事前学習研究）のclassifierは該当要求をOpus 5.5 / Sonnet 5.5等へリダイレクトする。両モデルともClaude DuetとClaude 3D Buildsに対応。 | https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 |
| 2026-12-10 | Claude Duet（agent製品・GA） | 新規の基盤LLM重みではなく、**Claude Opus 5.5を基盤にしたproactive agent製品**（10/21開始のresearch previewからGAへ移行、waitlist撤廃、日本含む150超の国・地域で展開、EEA/UK/スイスは未提供）。Pro / Max / Ultra / Teamプランに追加料金なしで含まれ、利用枠は既存Claude枠を共有（Enterpriseはprivate beta）。cloud上の専用VMとbrowserを持ち、朝ブリーフ配信や接続app監視・バックグラウンド作業を自律実行し、外部送信・決済等はclassifierと人間承認で制御する。 | https://claude.com/resources/articles/claude-duet |
| 2026-11-09 | Claude Fable 5.2 / Claude Mythos 5.2 | 同一基盤モデルの2構成。Fable 5.2は一般提供でcybersecurity / biology面のsafeguardが強め、Mythos 5.2はsafeguardを緩和した構成で審査済み組織のみ（Cyber / Life Sciences Verification Program経由）。価格は入力$8 / 出力$40（各100万token）で5.1世代から20%引下げ。出力は5.1比で最大30%高速とAnthropicが報告し、任意のfast modeは最大2.5倍速（$16 / $80）。著者評価ではFrontierCode 2.0で49.1%（Fable 5.2、Xhigh effort）。数値はいずれもAnthropic報告値で独立検証ではない。 | https://www.anthropic.com/claude-fable-and-mythos-5-2 |
| 2026-09-22 | Claude Opus 5.5 | Claude 5.5 familyの最初のmodel。agentic coding、computer use、knowledge workを重点更新し、Anthropicは通常workloadでOpus 5より約40%低cost、出力速度30%以上高速と報告。API価格は入力$4 / 出力$20、cache read $0.20（各100万token）。prompt injection耐性や長時間taskを含むalignment評価も強化。 | https://www.anthropic.com/claude-opus-5-5 |
| 2026-09-01 | Claude Fable 5.1 / Claude Mythos 5.1 | 5.1世代の上位モデル群。coding、knowledge work、科学研究など長いmulti-step taskを重点更新。Mythos 5.1は特にcybersecurity / biologyなど専門領域を重視する位置づけ。 | https://www.anthropic.com/news |
| 2026-07-24 | Claude Opus 5 | 長時間動くエージェント（long-running agents）、software development、専門的なknowledge workを主対象とするOpus系上位モデル。単発回答より、複数file・tool・stepをまたぐ仕事を想定する。 | https://www.anthropic.com/news/claude-opus-5 |
| 2026-06-30 | Claude Sonnet 5 | planning、browser / terminal tool use、長時間の自律実行を強化したSonnet系。Opusよりcost / latencyとのbalanceを取りながら、codingやtool-based workflowへ使う位置づけ。 | https://www.anthropic.com/news/claude-sonnet-5 |
| 2026-06-09 | Claude Fable 5 / Claude Mythos 5 | Anthropicの上位研究・専門用途モデル群。Fableは幅広い高度業務、Mythosはcybersecurity / biologyなど一部専門領域を重点対象とする。一般的な高速モデル系列とは用途を分けて見る必要がある。 | https://www.anthropic.com/system-cards |

## 用語メモ

- **長時間エージェント（long-running agent）**: 1回のpromptだけで終わらず、file編集、terminal、browser、外部toolなどを使いながら多数stepを継続する処理。
- **knowledge work（知識労働）**: 調査、分析、文書作成、企画、software設計など、情報を統合して成果物を作る業務。
- **system card（システムカード）**: modelの能力評価、安全性評価、制約、提供条件などをmodel提供者が整理した技術資料。

model family内の優劣は単純なbenchmark順位だけで決めず、API cost、latency、tool対応、提供範囲なども分けて記録する。
