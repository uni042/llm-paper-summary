# Mistral系 LLMリリース

Mistral AIの主要な汎用・coding向けLLMを新しい順に記録する。初回バックフィル対象期間: **2026-03-04〜2026-09-04**。

Mistral系はAPI提供だけでなく重み公開（open-weight）も多いため、**context length、multimodal対応、license、ローカル実行可能性**を分けて記録する。

| リリース日 | モデル | 簡単な説明 | 公式リンク |
|---|---|---|---|
| 2026-12-31 | Codestral 25.08（retired） | fill-in-the-middle code completion向けAPI model `codestral-2508` / `codestral-latest` が2026-12-31にretire。Mistralは代替modelを案内していない。重み公開はなかった。 | https://docs.mistral.ai/getting-started/changelog |
| 2026-12-21 | Voxtral 3.1（Public Preview） | 音声モデル4種がMistral API / AI StudioでPublic Preview（GAではない、重み公開の案内なし）。Mini Transcribe 3.1とSmall Transcribe 3.1は54言語のoffline文字起こし・話者分離（$0.0035 / $0.004 per minute）、Mini Transcribe Realtime 3.1は46言語・方言でsub-500ms streaming（$0.008/min）、Mini TTS 3.1は39言語・50超方言、43 preset voiceとvoice cloning（$13/100万字）。広東語対応、複数言語候補のforcing、offline speaker_references、API経由2GBまでの長音声file、realtimeのon-demand flushを追加。精度等の数値はMistral報告値。 | https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family |
| 2026-12-17 | Mistral 5 Nano Preview / Mistral 5 Flash Preview（NemoChonk、重み公開） | NVIDIAとのNemotron Coalitionで共同事前学習しMistralが事後学習したopen-weight MoE preview 2種。Nanoは総95.2B / active 6.7B、MXFP4、H100/H200 1枚で実行可能とmodel cardに記載。Flashは総422.1B / active 24.1B、必要hardwareは8×H100 / 4×H200 / 2×B200・B300。いずれもtext + image入力・text出力、1M-token context、reasoning effort low / high（既定）/ max。licenseはMistral 5 Ecosystem Open-Weight License（modified MITで、model-as-a-service事業者と年間売上10億ドル超の組織は別契約が必要）。API preview価格はNanoが入力$0.105 / 出力$0.30、Flashが入力$0.21 / 出力$0.60（各100万token、Mistral発表値）。Artificial Analysis Intelligence Index v5.0.2でFlash（max）40.4、Nano（max）35.7はMistralのmodel card報告値で独立検証ではない。previewであり正式版ではない。 | [Nano](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) · [Flash](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) |
| 2026-10-29 | Mistral Large 4（重み公開） | 10月6日のpublic previewを経て、改良版checkpointの重みを公開しopen-weight化。総約1.05T / active 52Bのgranular MoE（routed experts 128から4/token＋shared 1）、text + imageのnative multimodal、最大1M-token context。licenseはMistral Ecosystem Open-Weight License。配布はFP8（約1,061GB）とNVFP4（約610GB）のcheckpointで大規模GPU環境向けであり、consumer GPU向けではない。preview比でcoding / cybersecurity向けRLを3週間追加し、著者評価ではTerminal-Bench 4.0が41%（previewは28.3%）、FrontierCode 2.0が19.7%（いずれもMistral報告値）。DSpark投機的デコード用draft headを内蔵。 | https://mistral.ai/news/mistral-large-4-oss/ |
| 2026-10-20 | Voxtral 3 音声モデル群 | Small / Mini Transcribe 3（Miniは4B）、Realtime Transcribe 3、Speech / Mini TTS 3とvoice-agent SDK。Transcribeは50以上の言語、話者分離、文脈語彙補正に対応。Realtimeは公式発表で35言語以上・500ms未満を掲げる一方、モデル資料の設定範囲は80〜2400msで、固定遅延ではない。API公開previewと導入相談が案内されるが、一般配布weight・licenseは未確認。音声認識/合成の系列であり汎用text LLMではない。 | [発表](https://mistral.ai/news/voxtral-3/) · [Small Transcribe](https://docs.mistral.ai/models/voxtral-small-transcribe-3-0) · [Mini Transcribe](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0) · [Realtime](https://docs.mistral.ai/models/voxtral-mini-transcribe-realtime-3-0) · [Mini TTS](https://docs.mistral.ai/models/voxtral-mini-tts-3-0) |
| 2026-10-06 | Mistral Large 4 | 約1.05T total / 52B activeのnative multimodal flagship（2026-10-12公式情報再照合）。APIのpublic previewが利用可能で、model weightsは10月末公開予定のためopen-weight配布済みとは扱わない。coding、agentic workflows、multimodal understandingを重点化。 | https://mistral.ai/news/mistral-large-4/ |
| 2026-04-28 | Mistral Medium 3.5 | codingやtool利用を伴うエージェント用途（agentic use）を重視したmultimodalモデル。最大256K-token contextを持ち、weightも公開されるためAPIだけでなく自前環境での実行対象にできる。 | https://docs.mistral.ai/models/mistral-medium-3-5-26-04 |
| 2026-03-16 | Mistral Small 4 | 通常指示応答（instruct）、推論（reasoning）、multimodal理解、agentic codingを1 modelへ統合した小型側モデル。Apache 2.0 licenseのopen modelとして公開され、再配布・改変条件が比較的明確。 | https://mistral.ai/news/mistral-small-4/ |

## 用語メモ

- **重み公開（open-weight）**: model weightをdownloadできる提供形態。license条件はmodelごとに別途確認する。
- **Apache 2.0**: commercial use、改変、再配布を広く認める代表的なpermissive software license。model weightへ適用される場合も、付随条件やmodel cardを併せて確認する。
- **256K-token context**: 最大約26万tokenを1 requestの文脈として扱える仕様。長context時のKV cache memoryや実速度はruntime・hardwareに依存する。
- **エージェント型coding（agentic coding）**: code生成だけでなく、repository探索、file編集、test実行、error確認、修正を複数step繰り返すsoftware development task。

「frontier-class」のような比較的曖昧な宣伝表現だけで性能を判断せず、必要に応じて個別benchmark・license・runtime対応を別途確認する。
