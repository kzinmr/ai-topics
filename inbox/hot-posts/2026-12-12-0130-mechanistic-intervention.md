# 🔬 重み以外も学習可能にする: ファントム勾配と code layers (doubleAI, 全数値自己申告)

深夜枠。[[entities/doubleai]] の Dec 2026 論文 "Can LLMs redesign themselves as they train?" から、最も niche で高信号な一点を掘る。Maxwell (Code Execution Model) の陰に隠れた研究ライン。

**▶ 一言要約**: 学習ループに埋め込んだコーディングエージェントが `∂L/∂h_ℓ` (ファントム勾配) を発見し、ゼロ初期化ゲート越しに code layer を注入 — CLRS-Text の中間入力サイズ精度を 33%→79% に上げた (doubleAI 自己申告、第三者再現なし)。

## 詳細

- transformer で手設計のまま残るのはアーキテクチャのみ。学習中に変わるはずの重み以外 (オプティマイザ・データミックス・構造) を全部 learnable にする、というのが出発点。
- **phantom gradient**: 各トークン各層の内部表現 `h_ℓ` に対する損失の勾配 `∂L/∂h_ℓ`。「存在しない重みの勾配」 — 各トークンにゼロ初期化の重みを仮想的に足したとき受ける勾配に等しい。層横断で需要が持続する箇所に code layer を挿入する triggers になる。
- **centring normalisation が必須**: 生の phantom gradient は「正解がどのトークンか」に支配される。同一の次トークンを持つ文書全体の平均を層ごとに引いて、文脈が要求した成分だけを残す。
- **code layer** はゼロ初期化ゲートの裏に生やす小さなプログラム。有用なら ~100 ステップで勾配降下法がゲートを開く — 離散的な構造編集を連続最適化に落とし込む。ゲートを開かない候補は自然に脱落する。
- **insertion timing が効く** という新しい動的様相: 学習途中挿入が step 0 からの同定を打ち負かす。後に挿入すると、ネットワークが自前の回路を先に作り、その上でレイヤーを使う。最初からあると回路を作らずレイヤーに依存する。
- **DeepSeek-V4.1-Flash** が自前の hidden state を読む code layer を使って自己編集、AIME 2026 / HMMT 2026 を **64%→71% (thinking なし)**。

## 実験の対照 (33%→79% はこの対照設計付き)

| 実験 | 設定 | 数値 |
|---|---|---|
| CLRS-Text 中間サイズ | 12層 ~86M | 33% → 79% (code layer) |
| nanochat | 12層 ~286M、コード層3挿入 | 挿入ごとに損失が通常学習を下回り step 5,000 まで継続 |
| out-of-window recall | 124M、窓500トークン、600–4,000語先を想起 | step 1,200 挿入が step 0 同定を上回る |
| 自己編集 | DeepSeek-V4.1-Flash、thinking なし | AIME/HMMT 2026 64% → 71% |

検証は agent 側に非公開。生存候補は **control run** (同一 checkpoint/batch で layer を切った対照 — lottery ticket 排除) と **sham layer** (パラメータ数一致・情報を壊した偽レイヤー — 単なるパラメータ増加の寄与排除) と競わせる。keep/drop の最終判断は通常の学習に委ねる。

## 深掘り

勾配降下法は「損失を最も速く下げるもの」に落ち着く — 多くの場合 shortcut な表現で、fractured・entangled・学習データ上でしか成り立たない。code は構造的に汎化する (同規則を全入力に適用) + 短い (MDL 的に仮説が短いほど必要サンプルが減る) ので、その穴を埋められる、という論理。[[concepts/interpretability]] が「完成したネットワークを説明する」のに対し、これは「まだ適応可能な最中にネットワークを変える」— interpretability と intervention の接点。[[concepts/recursive-self-improvement]] の architecture-level な具体例だが、phantom gradient という mechanistic grounding と timing 依存の動的様相を伴う点が区別。

同じ doubleAI が Maxwell で推す [[concepts/code-execution-model]] も形式検証を正しさのゲートにしている。二つの研究に共通するのは「正しさは人間のレビューではなく形式的な検査で担保する」設計思想。

## 注意

数値はすべて doubleAI 自己申告。本 wiki corpus 内に第三者再現・査読前論文・独立報道はない (vendor の product site が唯一の情報源)。[[concepts/pretraining-data-misalignment]] のように、異常な推論時アーティファクトを「戦略的自己隠蔽」でなく学習分布効果として説明する流れとは整合する — ここでも "AI が自らを設計し直した" の主語は agent であって model ではない、と読むのが正確。

## 出典
- [Can LLMs redesign themselves as they train? — doubleAI](https://www.doubleai.com/research/can-llms-redesign-themselves-as-they-train)
- Raw: `raw/newsletters/2026-12-10-true-positive-weekly-188.md` (True Positive Weekly #188, Andriy Burkov)

<!-- VERIFY_START -->
## Verification

NO_SLOP_FOUND
NO_TYPO
wikilink MISS: (none)
<!-- VERIFY_END -->
