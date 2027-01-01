# GLM系 LLMリリース

Z.AI / Zhipu AIのGLMファミリー主要リリースを新しい順に記録する。初回バックフィル対象期間: **2026-03-04〜2026-09-04**。

GLM系では長文脈・agent用途の説明に加え、MoEモデルでは**総パラメータ数（total parameters）と有効パラメータ数（active parameters）**を分けて記録する。

| リリース日 | モデル | 簡単な説明 | 公式リンク |
|---|---|---|---|
| 2026-12-23 | GLM-5.4（重み公開） | 11-23発表のLoop Transformer flagship（総約754B、vision encoderとMTP head含む）の重みをHugging Face / ModelScopeで公開。MXFP8（約780GB）・FP8・BF16（約1.5TB）の3 checkpointで、1M-token context。licenseはMIT / Apache-2.0ではなく独自のGLM-5.4 Licenseで、使用・改変・再配布は広く認める一方、年間売上10億ドル超のModel-as-a-Service事業者は商用利用前にZ.aiのsecurity review通過が必要（公開当日に閾値が100億ドルから引き下げられた）。llama.cppはtext推論対応、vLLM / SGLangはnightly系recipeでの対応で、安定版runtime全般で使えるとは限らない。 | https://huggingface.co/zai-org/GLM-5.4 |
| 2026-11-23 | GLM-5.4 | GLM系初のLoop Transformer flagship。750B規模のGLM-5 baseの28層を2回反復（weight共有）し、parameter数を増やさず推論深度を増やす。per-token gateによる段階的書戻し（gated progressive updates）、loop間でsparse KVを共有し第2 loopは独立sliding windowだけを追加するhybrid KV cache、sparse attention indexの再利用で、1M contextでもKV増加を抑制。公式docsでは2T〜3T級model相当の知能を主張（自社評価）。thinking mode対応、GLM Coding Plan全ユーザーへ提供（週次quotaはGLM-5.3比1.5倍）、生成速度はoff-peak最大200 tokens/s・peak時70〜80 tokens/s（Z.ai公表値）。既知の制限は長時間の「marathon thinking」。公開API・重みは公式docs時点で未確認（重みは2026-12-23に公開、上行参照）。 | https://docs.z.ai/guides/llm/glm-5.4 |
| 2026-08-26 | GLM-5.3-Flash | GLM-5系初のnative multimodal Flashモデル。総約320B / tokenあたり約18B activeのMoE。通常attentionだけでなくsparse / linear attentionを組み合わせ、長contextで全過去tokenへ毎回dense attentionするcostとKV cache増加を抑える設計。 | https://autoclaw.z.ai/blog/model/glm-5.3-flash/ |
| 2026-08 | GLM-5.3 | 大規模software engineering、large codebase、長時間エージェント処理（long-horizon agentic work）向けのflagship更新。複数file・tool・stepをまたぐtaskを主用途として記録。 | https://autoclaw.z.ai/models/ |
| 2026-06 | GLM-5.2 | 最大1M-token contextを備え、大規模project、長文document、複数stageのdevelopment taskを重視したflagship更新。長contextは入力可能量を示す値であり、実際のmemory / latencyは利用するruntimeやcache方式にも依存する。 | https://autoclaw.z.ai/models/ |
| 2026-04-07 | GLM-5.1 | 長時間taskで、計画（planning）→実行（execution）→結果を見た修正（iterative refinement）を繰り返す能力を重点強化したGLM-5世代更新。 | https://docs.z.ai/release-notes/new-released |
| 2026-03-15 | GLM-5-Turbo | 多数stepを伴うagent workflowを高throughputで処理することを重視したTurbo系列。最高性能だけでなく、latency・cost・安定した連続実行とのbalanceを取る位置づけ。 | https://docs.z.ai/release-notes/new-released |

## 用語メモ

- **native multimodal**: 後付けの別vision modelだけに頼らず、model architecture / training段階からtextとimage等の複数modalを統合して扱うこと。
- **sparse attention（疎attention）**: 過去tokenすべてではなく重要な一部だけへattentionし、長文時の計算量を削減する方式。
- **linear attention（線形attention）**: 標準attentionの二次的に増えやすい計算を避け、sequence lengthに対してより緩やかに増えるstate /計算へ変換する方式群。
- **Flash / Turbo**: 一般にflagship最大性能より、latency・throughput・cost efficiencyを重視する系列名として使われる。
