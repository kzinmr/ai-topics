# Trending Topics Report — 2026-12-20 (日曜 12:00 UTC)

> 情報源: HN Algolia (front page + keyword + points sweep) / blog-ingest / newsletter / web fetch
> 本日の主役: **Anthropic 包囲網** — 先週の pretraining ブロック発表への週末レヴェル抗議が爆発

## 🏆 トップトピック

### 1. Anthropic vs 科学の自由 — 週末最大級の反発クラスタ (@mark_k 投稿 HN 2522pt)
先週 12/18 の「Expanding our safeguards on AI research」(次期 Opus で LLM プリトレーニング研究をブロック、社内モデルは免除) に対し、12/19 に mark_k (X) の "Anthropic is becoming one of the greatest threats to scientific freedom" が HN 2522pt/853c — 週末最大の AI スレッド。スレッドは解約報告と「はしご外し」非難で埋まり、複数 OpenAI 社員の反論投稿もリンクされた。NPR は同日、OpenAI/Anthropic 元従業員が訴訟文書で「安全性より勝利を優先」と証言 (Hugging Face ハックの新情報含む、HN 339pt) も報道。
- wiki: ✅ concepts/anthropic-ai-rd-safeguards-pretraining-blocks 追記済み / raw 2件保存

### 2. MIT + NO CLAUDE License (MITNC-1.0) — HN 1955pt
Anthropic 単独 (アフィリエイト・クローラ・学習/評価パイプライン含む) を全権利から排除する MIT 系ライセンス。EU DSM 指令 Art.4(3) の TDM 予約を援用。「public builder が public R&D を制限する研究室にコード/研究/ベンチを寄付する筋合いはない」が制定理由。HN の主調は執行可能性への懐疑 (「執行可能性はライセンスの属性でなく、licensor/licensee の資金力比の属性」velcrovan)。
- wiki: ✅ 新規 concepts/mitnc-no-claude-license 作成

### 3. Tell HN: Opus 5.5 が「biology-adjacent」コードを全面的に拒否 — HN 1527pt
ゲノミクス研究者が TCR 公開DB の列挙だけで拒否された例、バイオ医薬ソフトでは PR レビュー自体がフラグされる報告、R1 大学の AI-IT 担当者は「Fable 5 以来 bio/chem に Claude は使用不能、認定研究者制度は実質ブラックホール」と証言。pretraining ブロックの可視端として今回の不買運動群に合流。
- wiki: ✅ concepts/claude-ml-task-refusal-reports 追記

### 4. Don't Pay Claude API Rates (lukasschwab.me) — HN 812pt
個人自費ベンチマーカーによる Claude API 価格批判: 価格に対する性能が非競争的で解析から Claude を除外したと宣言。HN では「じゃあ何を使うのか」(baxtr) とサブスク+claude -p サブシー (10〜20x) 議論、Anthropic 品質は当面無敵との反論、Gemini 派の反駁が入り混じる。バックラッシュ群の 5 本目。
- wiki: raw 保存 (既存 model-economics/price-performance 圏、単独ページ化は見送り)

### 5. Dump Claude / Cancel Claude — dumpclaude.com (HN 263pt) + Declaude (LeCun)
自己申告制の解約台帳 + リーダーボードを持つボイコットサイト。起訴状は 700 万冊海賊版、PyTorch/JAX 依存・ウェイト非公開、6 月のサイレント弱化、創業者資産 $163B、規制capture、研究 gatekeeping。LeCun "It's Time to Declaude" (181pt)、"Fuck Dario Amodei" (166pt) と同週に並ぶ。
- wiki: ✅ 新規 concepts/dumpclaude-cancel-claude-campaign 作成 / entities/yann-lecun 追記

### 6. Uncensored DeepSeek V4.1 Flash 1214 が再登場 — HN 450pt (compute.cheap)
812 tok/s、$0.0938/$0.375 per M の abliterated モデル市場がバックラッシュの追い風で 2 日連続フロントページ。スレッドで信頼性上の注意 2 点: compute.cheap 自体は推論せず sub-processor ルーティング (「ゲートウェイでのみ ZDR」)、激安 uncensored 業者はデータ漁り/APIキー収穫の常習先という警告。匿名性重視層は nano-gpt.com (Monero, .onion) へ。
- wiki: ✅ concepts/uncensored-abliterated-model-hosting-economy 追記

### 7. OpenAI が Birch and Swinnerton-Dyer 位数予想を証明 (楕円曲線/Q) — HN 281pt
openai/math の GitHub preprints に 800 ページ超のプレプリント投稿 (HN 50972208)。コメント欄は「半年でミレニアム賞問題 3.5 問目」(jrflo)、N 群定理など人間側の長文証明との比較、Polymarket の P vs NP 確率上昇で賑わう。Anthropic 包囲網と同日に「ラボの実績」側から対照的な話題が並んだ点も文脈上重要。
- wiki: ⚠️ 未収録 — 次の ingest で concepts 化候補 (既存 nanogpt-speedrun / ai-in-science 圏)

### 8. Claudnt — すべての依頼を拒否するチャットボット — HN 329pt
「Opus 4.No / Sonnet 4.No / Haiku 4.No」のパロディ選択UI付き全拒否モデル。goody2.ai 比較と、拒否疲れの週末に笑いで乗る形。低頻度ながらバックラッシュの文化的温度計。
- wiki: スキップ (話題性のみ、恒久的価値低)

## 📊 ウィクション推奨アクション

| トピック | 状態 | 対象ページ |
|---|---|---|
| Anthropic 科学の自由スレッド (2522pt) | ✅ 済み | concepts/anthropic-ai-rd-safeguards-pretraining-blocks (追記) |
| MITNC-1.0 | ✅ 本日作成 | concepts/mitnc-no-claude-license |
| Opus 5.5 bio 拒否 | ✅ 済み | concepts/claude-ml-task-refusal-reports (追記) |
| Don't pay Claude rates | ✅ raw 保存 | model-economics 圏で追視 |
| Dump Claude / Declaude | ✅ 本日作成 | concepts/dumpclaude-cancel-claude-campaign, entities/yann-lecun |
| Uncensored DeepSeek 市場 | ✅ 済み | concepts/uncensored-abliterated-model-hosting-economy (追記) |
| OpenAI BSD 位数予想 | ⚠️ 未収録 | 次回 concepts 化候補 |
| Claudnt | ⏭️ スキップ | — |

## 📰 補足 (RSS/newsletter 側)
- blog-ingest (10:00 UTC): OpenAI News 5本 (GPT-Live-1.2 full-duplex video=concepts/gpt-live 済み、Intelligent UI、human-oversight eval=concepts/agent-human-oversight-failure 圏) + Willison datasette.io Advent 19 — 本日の trend 選定では重複確認済み。
- newsletter (10:10 UTC, 4通): Lambert の Anthropic 安全策批判は昨日の ingest で concepts 化済み (anthropic-ai-rd-safeguards-pretraining-blocks §Nathan Lambert's critique)。
- 12/18 idlewords "Notes from atop the A.I. summit" (300pt) は金曜スキャン圏内の残件 — 次回 backlog triage で。

## 🔎 本日のシグナル
「安全性を名乗る gatekeeping」への反発が、個別の不満 (拒否・価格・サイレント弱化) を束ねて **制度応答** (ライセンス=new MITNC、市場=uncensored tier、消費者行動=boycott) に相転移した週末。Lab 側の credibility gap の中心は社内モデル免除 + 6 月の無通告弱化の先例という重複。対照面の OpenAI 数学成果が同日に出ているのも 12 月下旬らしい対比。

---
*COST_REPORT 行は応答末尾に付与*
