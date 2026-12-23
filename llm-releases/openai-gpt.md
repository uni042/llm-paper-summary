# OpenAI GPT系 LLMリリース

OpenAI GPT系の主要モデルを新しい順に記録する。初回バックフィル対象期間: **2026-03-04〜2026-09-04**。

このページでは、model名だけでなく、**APIでのmodel ID、主な用途、最大文脈長（context length）、出力上限、一般用途か高計算量用途か**を公開情報の範囲で記録する。

| リリース日 | モデル | 簡単な説明 | 公式リンク |
|---|---|---|---|
| 2026-12-21 | GPT-Ada（OpenAI Voyager限定） | 研究者・企業向けの招待制プログラム「OpenAI Voyager」で提供される最初のfrontier model。一般のChatGPTや標準APIでは提供されない限定公開（あわせて一部法人向けにGitHub Copilotでのprivate previewも案内）。半導体設計（RTL）・kernel最適化・ロボティクス・物理工学・宇宙論・素粒子物理など長期の難題を対象とし、OpenAIの初期報告ではゼロからLinuxが起動するRISC-Vコアを設計したほか、GPT-AdaエージェントがCodex上のGPT-6.3 Astraのスループットを同等遅延で30%以上向上させたとされる（いずれも同社報告値で独立検証ではない）。 | https://community.openai.com/t/introducing-openai-voyager-and-gpt-ada/1444596 |
| 2026-12-21 | GPT-6.2 Cyber（Daybreak Red限定公開） | `GPT-6.2 Astra` のcybersecurity特化バリアントで、脆弱性発見、exploit開発、web penetration testing等の認可済みセキュリティ業務向けに強化学習等で事後学習し、認可範囲内のcyber作業における拒否（cyber refusals）を低減した。**一般提供ではなく、審査済みDaybreak Redメンバー向けにOpenAI API / Codexで限定提供**され、API利用時はIP allowlistingまたはworkload identity federationが必須、Zero Data Retention利用者は原則Private Safety Processingによる自動安全審査が必須となる。OpenAIのPreparedness Framework評価ではGPT-6.2 Astraと同等のCybersecurity Critical、Biological and Chemical High、AI Self-Improvement Highとされる（いずれも同社報告値で独立検証ではない）。 | https://deploymentsafety.openai.com/gpt-6-2-cyber |
| 2026-12-18 | GPT-Live-1.2 / GPT-Live-1.2 Quip | full-duplex音声モデルGPT-Live系の更新で、聞く・話すに加えてlive video（camera / phone画面共有）を見ながら同時に対話できる。GPT-Live-1.2はChatGPTのPlus / Pro / Business / Enterpriseで既定のvoice modelとなり（live video・画面共有はiOS / Android）、Codexとdot通話の音声も担う。Free / Go向け既定は音声のみのGPT-Live-1.2 Quipで、GPT-Live-1.1比でintelligence・音声知覚・指示追従を改善したとされる。ChatGPTへ15 voice追加（計41 voice / 11言語）、APIへ10 voice追加（計40）。APIでもfull-duplex video付きで提供し、応答速度を調整する`speech_eagerness` parameterを新設。video benchmark 5件中4件で最高または同率最高、voice benchmark 5件中4件で最高という結果はOpenAI報告値。 | https://openai.com/index/introducing-gpt-live-1-2/ |
| 2026-12-11 | GPT-6.3 Astra | GPT-6世代の新flagship。API model IDは`gpt-6.3-astra`。Astraとして初めて音声・動画を直接知覚（audioをtokenとして処理し、複数video frameをまとめて符号化。従来の文字起こし・静止画frame経由ではない）し、Responses API / Agents APIで提供。CodexとResponses APIにpersistent modeを新設し、単一taskへ数時間〜1日超をかけて仮説検証と反復改善を行える。API serving速度は標準・fast両modeで25%向上、ChatGPT Plus / Pro / BusinessではGPT-6.2 Astra比で利用量3倍（いずれもOpenAI報告）。API価格はGPT-6.2 Astraから据え置きで入力$8 / cached $0.40 / 出力$40（各100万token）。提供はChatGPTとCodexのPlus / Pro / Business / Edu / EnterpriseおよびAPI。条件付きの同社報告値として、Terminal-Bench 4.1で67.3%、長尺動画理解LVBenchで90.6%かつ1回答あたり$0.26（GPT-6.2 Astraは89.5%・$5.11）、persistent mode（最大24時間/task）では未解決の数学研究問題の解決率78.5%（通常のMax設定67.3%）。Preparedness Frameworkではcybersecurity Critical（同社報告）。 | https://community.openai.com/t/introducing-gpt-6-3-astra-stronger-coding-native-audio-and-video-understanding-and-persistent-mode/1429732 |
| 2026-12-11 | GPT-5系 / o3系（API提供終了） | OpenAI APIで `gpt-5`、`gpt-5-mini`、`gpt-5-nano`、`gpt-5-pro`、`o3`、`o3-pro`（各dated snapshotを含む）が2026-12-11にshutdownし、標準APIではrequestを受け付けなくなった（2026-06-11通知済みの退役が到来）。公式の推奨移行先は、gpt-5 / o3が `gpt-6.2-sol`、gpt-5-miniが `gpt-6.1-terra`、gpt-5-nanoが `gpt-6-luna`、gpt-5-pro / o3-proが `gpt-6.2-sol`（Responses APIの `reasoning.mode: pro`）。あわせてself-serve fine-tuningの新規job受付終了が2027-01-06から2026-12-15へ前倒しされた（到来前の予定変更として記録）。 | https://developers.openai.com/api/docs/deprecations |
| 2026-11-17 | GPT-6.2 Astra / GPT-6.2 Sol | GPT-6世代の更新。Astraはprofessional work / science向け上位、Solは日常業務向け。ChatGPT WorkとCodex（Plus / Pro / Enterprise / Edu）およびAPIで提供し、通常のChatには追加されない。API価格はAstraが入力$8 / cached $0.40 / 出力$40、Solが入力$2 / cached $0.10 / 出力$10（各100万token）で、AstraはGPT-6 Astra比で入出力20%引下げ。最大1,050,000-token context、最大128,000-token output（公式モデルページ）。Astraは外部公開モデルとして初めてAI自己改善でHigh評価とOpenAIが報告するが、評価は同社報告値。 | https://community.openai.com/t/gpt-6-2-astra-and-sol-are-now-available/1417531 |
| 2026-11-05 | GPT-6 Cyber | GPT-6 Astraのcybersecurity特化バリアント（脆弱性の発見・再現・修正検証）。**一般提供ではなく、Daybreak Redの審査済み顧客のみ**（Codex / API）。trusted-access価格は入力$20 / 出力$100（各100万token）。Preparedness Framework上の評価は同社報告で、cybersecurity Critical、生物・化学High。 | https://deploymentsafety.openai.com/gpt-6-cyber/gpt-6-cyber.pdf |
| 2026-09-23 | GPT-6 Sol / Luna | GPT-6 Astraと同系統の学習手法を使い、professional work、factuality、coding、computer use、alignmentの改善を高速・低cost帯へ展開。API model IDは`gpt-6-sol` / `gpt-6-luna`。API価格はSolが入力$2 / 出力$10、Lunaが入力$0.10 / 出力$0.50（各100万token）で、GPT-5.6 promotional pricingから大幅に低価格化。prompt cachingも改善され、cached input readは90% discount。 | https://openai.com/index/introducing-gpt-6-sol-and-luna/ |
| 2026-09-03 | GPT-6 Astra | GPT-6世代の上位モデルとして、computer use、browser操作、software engineering、cybersecurity、science、professional workなどtoolを伴う長いtaskを重点強化。API model IDは`gpt-6-astra`。最大1,050,000-token context、最大128,000-token outputとして記録。 | https://openai.com/index/gpt-6-astra/ |
| 2026-07-09 | GPT-5.6 Sol / Terra / Luna | GPT-5.6世代のmodel群。Solは高能力側、Terraは性能・latency・costのbalance、Lunaは高速・低cost側という役割分担で、coding、knowledge work、science、エージェント型処理（agentic work）を対象とする。 | https://openai.com/index/gpt-5-6/ |
| 2026-04-23 | GPT-5.5 / GPT-5.5 Pro | 複雑な実務、agentic coding、online research、文書・spreadsheet作成、tool useを重点にした世代。Proはより多い計算量を使う高難度task向けvariantとして区別する。API提供は4月24日開始として記録。 | https://openai.com/index/introducing-gpt-5-5/ |

## 読み方

- **API model ID**: applicationからAPIを呼ぶ際に指定する識別子。ChatGPT上の表示名やproduct内のmode名と完全に一致するとは限らない。
- **文脈長（context length）**: 1 requestでmodelが参照できる入力・履歴のtoken量。大きいほど長文を扱えるが、実際のlatency・costは入力長に応じて増える。
- **最大出力（max output）**: 1 responseで生成できるtoken数の上限。context length全体とは別の制約。
- **エージェント型処理（agentic work）**: browser、terminal、file、外部API等を複数step使い、途中結果を見ながら計画を更新するtask。
- **Pro variant**: 通常variantより多い推論計算を許容する代わりに、latencyや利用costが大きくなる高難度task向けmodel / modeを指す場合がある。

OpenAIのChatGPT product上のmodel名称・利用上限と、APIのmodel ID・料金・context仕様は別々に変更されることがあるため、この一覧では可能な限りAPI / model releaseとしての情報を記録する。
