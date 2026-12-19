# Pipeline-Native CPU Inference

CPU向け単一トークン推論で、Transformerの層間依存構造、重み配置、実行スケジュールを共同設計する研究を収録する。標準モデルのまま行う量子化やカーネル高速化とは異なり、推論時のデータ移動順序を変えるためにモデル構造そのものを設計する研究を扱う。

## 収録論文

- [Pipeline-Native Transformers: Co-Designing Model Architecture and CPU Inference for Bandwidth-Efficient Autoregressive Decode](2026-2608.23841-pipeline-native-transformers.md) — 層間依存を緩めたモデルとCPUタイル型ストリーミングランタイムを共同設計する。

<!-- survey:auto:start -->
## 自動生成の論文一覧（1本）

[この系統だけ検索](https://uni042.github.io/llm-paper-summary/inference/18-pipeline-native-cpu-inference/)

分類は相互排他的。直近12か月は公開年月ベース（現在は **2026-01〜2026-12**）。直近12か月でリポジトリ内被引用が1件以上ある論文は注目枠へ分離し、それ以前は現在月から12か月単位の「2年前」「3年前」…に分け、各区分内を引用数順に並べる。「リポジトリ内被引用」は収録済み別論文の一次資料の参考文献欄を構造化した `references` から、同一リポジトリ内論文への参照を数える。
「実装」は論文メタデータで明示されたコード／実装情報のみを表示し、未確認は `—` とする。

### 注目：直近12か月・リポジトリ内で被引用（2026-01〜2026-12）

- **2026-08 · [Pipeline-Native Transformers: Co-Designing Model Architecture and CPU Inference for Bandwidth-Efficient Autoregressive Decode](2026-2608.23841-pipeline-native-transformers.md)**  
  実装：✓ ・ リポジトリ内被引用：1  
  既存のCPU向け量子化ランタイムは、既存モデルの重み形式や演算カーネルを効率化するが、層間依存グラフそのものは維持するため、読み込み順の自由度には限界がある。

### 直近12か月・未被引用（2026-01〜2026-12）

該当なし。
<!-- survey:auto:end -->
