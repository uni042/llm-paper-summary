# Qwen系 LLMリリース

Qwenファミリーの主要な新規公開・一般提供モデルを、新しいものから順に記録する。

収録対象期間: **2026-03-04〜2026-09-08**

このページでは、API専用モデルと重み公開モデル（open-weight）を区別する。MoEでは総パラメータ数だけを見ると実行costを誤解しやすいため、公開されている場合は**1 tokenで実際に使う有効パラメータ数（active parameters）**も併記する。

| リリース日 | モデル | 簡単な説明 | 公式リンク |
|---|---|---|---|
| 2026-12-30 | Qwen-Audio-4（ASR / ASR-Streaming / TTS / Live） | Alibaba Cloud Model StudioでAPI提供開始した音声モデル群（重み公開なし）。ASRは153言語・話者分離・timestamp、ASR-Streamingはrealtime文字起こしと任意の話者分離、TTSは138言語・24方言でtimbreとspeaking styleを分離制御、Liveはnative full-duplexのspeech-to-speechで割込み・相槌・Standby mode（待機時の推論 overhead削減）を持つ。価格・対応言語等の数値はAlibaba公表値。 | https://docs.modelstudio.console.alibabacloud.com/en/model-studio/newly-released-models |
| 2026-12-30 | Qwen-Image-3.5 | Alibaba Cloud Model StudioでAPI提供開始した画像生成・編集統合モデル（重み公開なし）。参照画像は1 request最大10枚、100回超の反復編集でもpixel-level一貫性を保つとAlibabaが報告。4-channel RGBA出力で透明背景画像を直接生成。国際価格は入力画像$0.008 / 1K出力$0.012 / 2K出力$0.024。 | https://docs.modelstudio.console.alibabacloud.com/en/model-studio/newly-released-models |
| 2026-12-04 | Qwen4-35B-A3B | Qwen4系列初の重み公開（open-weight）モデル。ネイティブマルチモーダルMoE（text / image / video入力→text出力）。主モデル約35B・1 tokenあたり有効約3B（HFブログは約3.8Bと併記）に、Per-Layer N-gram Embedding約20.5Bと複数トークン予測（MTP）約2Bを含み、総量は約56B。256 routed experts、40 layers、隠れ次元2048。線形注意（Gated DeltaNet）とQwen Sparse AttentionのハイブリッドにGatedResidualを組み合わせ、ネイティブcontext 1,048,576-token。ライセンスはApache-2.0。checkpointはBF16 / FP8 / OMLX / GGUF（Q4_K_M・Q6_K・Q8_0）で、Transformers・llama.cpp・vLLM・SGLang・MLX等へday-0対応。Apple Silicon M5・Q4量子化・draft 3-token条件でMTP投機的デコードにより生成速度+22%と発表（Qwen/HF側の自己申告値で独立検証なし）。Qwen Cloud API（モデル名 `qwen4-35b-a3b`）はモデルカード上で「soon」扱い。 | https://huggingface.co/blog/qwen4 |
| 2026-11-16 | Qwen4-Max | Qwen4世代のflagshipが一般提供（GA）。11月11日のToken Plan限定previewを経て、従量課金API（Model Studio / QwenCloud）でも利用可能に。context length 1,000,000-token、text / image / video入力、thinkingは既定で有効、最大出力は131,072-token（thinking時は262,144-token）。総parameterは2.4T級とされるがactive parameter等の内訳は未公表。**重みは非公開で、fine-tuningも不可のAPI専用モデル**としてopen-weightと区別する。価格はシンガポールregionで入力$1.50 / 出力$4.50（各100万token）。 | https://www.alibabacloud.com/help/en/model-studio/qwen4-max |
| 2026-09-02 | Qwen3.8-Max-0902 | Qwen3.8-Maxの更新snapshot。software開発、長時間tool実行、複数toolをまたぐ処理、chart / document / image / video理解を強化したAPIモデル。基盤は2.4T級MoEで、最大1M-token contextとmultimodal入力を維持する。**0902 snapshot自体のopen-weight checkpointは確認されておらず、ローカル実行用weightの公開とは別扱い。** | https://www.qwencloud.com/models/qwen3.8-max-0902 |
| 2026-08-26 | Qwen3.8-Flash-Next | Qwen4へ向けた次世代architectureを先行採用したopen-weight multimodal MoE。非常に大きい総parameterを持ちながら、各tokenで選択するexpertを絞ってactive parametersを小さくし、dense modelより計算量を抑える設計。長contextとtext / visual入力を対象とする。 | https://qwen.ai/blog?id=qwen3.8-flash-next |
| 2026-08-02 | Qwen3.8-Max | Qwen3.8世代の最大級モデル。Max-classのweight公開も発表され、Qwen3.8-2.4T-A95Bなど大規模MoEへ展開。`2.4T-A95B`のような表記では、前半が総parameter規模、`A95B`がtokenあたり約95Bを有効化する構成を表す。 | https://qwen.ai/blog?id=qwen3.8 |
| 2026-04-21 | Qwen3.6-27B | 約27B parameterを毎token使用するdense model。MoEのように一部expertだけを選ぶ構造ではないため、同程度の総parameterを持つMoEより1 tokenあたりの演算量は大きくなりやすい一方、実行構造は単純。量子化すれば単一workstationでのローカル利用も検討できるサイズ帯。 | https://qwen.ai/blog?id=qwen3.6-27b |
| 2026-04-18 | Qwen3.6-Max-Preview | Qwen3.6世代の最大級APIモデルのpreview。複雑な推論、tool利用、長いmulti-step taskを主対象とする。preview提供であり、open-weight modelとは区別する。 | https://qwen.ai/blog?id=qwen3.6-max-preview |
| 2026-04-15 | Qwen3.6-35B-A3B | 総約35Bのweightを持つ一方、1 tokenでは約3B相当のexpertだけを使うopen-weight MoE。model file自体は35B級の保存容量を必要とするが、tokenごとの主なexpert演算量は約3B級まで抑える設計。 | https://qwen.ai/blog?id=qwen3.6-35b-a3b |

## Qwen4-35B-A3B 詳細

Qwen TeamとHugging Faceの共同発表（2026-12-04）で公開された、Qwen4系列初の重み公開モデル。テキスト・画像・動画を入力しテキストを出力するネイティブマルチモーダルMoEで、線形注意（Gated DeltaNet）とQwen Sparse Attentionを層ごとに組み合わせるハイブリッド構成にGatedResidualを加え、長い文脈でも全位置へ同じ注意計算をかけ続けない設計を採る。主モデル約35B（有効約3B）とは別に、Per-Layer N-gram Embedding約20.5BとMTP約2Bを持つため、保存容量の見積もりは主モデルの数字だけでは足りない点に注意する。MTPは別draftモデルなしの投機的デコードに使え、発表条件（Apple Silicon M5・Q4量子化・draft 3-token）では生成速度+22%とされる（自己申告値）。

- 公式blog: https://huggingface.co/blog/qwen4
- Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B

## Qwen4-35B-A3B 更新

### 2026-12-07 — MTP weights更新

- 既収録モデルQwen4-35B-A3B（2026-12-03公開）の **MTP weights更新（変更詳細・性能差は一次情報に未公表）**。BF16版 `Qwen/Qwen4-35B-A3B` のcommit "Update MTP weights (1207)"（2026-12-07 12:22 UTC）と、FP8版 `Qwen/Qwen4-35B-A3B-FP8` のcommit "Update MTP weights and model card (1207)"（同日12:20 UTC、model card更新を含む）を1件として記録する。MTP（Multi-Token Prediction）は投機的デコード用の複数token予測の重みであり、その差し替えである点はcommitタイトルから具体的だが、どの重みがどう変わったかや性能差は一次情報に明記されていないため、数値や効果は記録しない。新規モデル公開ではない。
- 一次資料: https://huggingface.co/Qwen/Qwen4-35B-A3B ; https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8

## Qwen3.8-Flash-Next 詳細

Qwen公式の2026-08-26公開版を2026-09-08に再確認した。**重み公開（open-weight）**のマルチモーダル混合エキスパート（Mixture of Experts; MoE）で、主モデル125Bに51BのN-gram embeddingを加え、1 tokenあたりの有効パラメータは6B。Gated DeltaNetとQwen Sparse Attentionを組み合わせ、長い履歴の全位置へ常に同じ計算をかけるのではなく、圧縮状態と重要部分の選択を使って長文脈のattention費用を抑える。

N-gram embeddingはhost memoryへ退避し、非同期先読み（asynchronous prefetch）でmodel計算と重ねられる設計。公式配布先はHugging FaceとModelScope。公式READMEではTransformers、llama.cpp（text / vision）、SGLang、vLLMでの実行手順が示されている。SGLang / vLLMの例は262,144 tokenで起動する設定だが、これはmodel自体の上限値と同義ではない。

- 公式repository: https://github.com/QwenLM/Qwen3.8-Flash-Next
- Hugging Face: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- ModelScope: https://www.modelscope.cn/organization/Qwen
- 公式blog: https://qwen.ai/blog?id=qwen3.8-flash-next

## 用語メモ

- **重み公開（open-weight）**: model weightをdownloadして自前hardwareで実行できる提供形態。source codeやtraining dataまで完全公開される「open source」とは同義ではない。
- **MoE（Mixture of Experts; エキスパート混合）**: 多数のFFN expertを持ち、各tokenではrouterがその一部だけを選んで実行するarchitecture。
- **総パラメータ数（total parameters）**: model file全体に含まれるparameter数。主に保存容量・RAM/VRAM容量へ効く。
- **有効パラメータ数（active parameters）**: 1 tokenのforwardで実際に使われるparameter数。MoEでは主に演算量の目安になる。
- **context length（文脈長）**: 1 requestでmodelが参照できる入力・履歴token数の上限。長くするとKV cache等のmemory使用量も増える。

重要なopen-weight MoEについては、公開情報がある範囲で総parameter数、active parameters、expert数、Top-k routing、context length、vision対応、license、Hugging Face / ModelScope / API、主要runtime対応状況、量子化時のmemory目安も記録する。

公式open-weight collection: https://huggingface.co/collections/Qwen/qwen38
