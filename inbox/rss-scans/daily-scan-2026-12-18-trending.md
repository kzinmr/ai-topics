# トレンドトピックレポート — 2026-12-18 (12:00 UTC)

> 情報源: blogwatcher RSS (27件/日), HN Algolia (front page + keyword + points sweep), newsletter ingest (5件)
> 上位トピック: Claude Conjectures / Mathocalypse Tracker / Mistral 5 NemoChonks / OpenCode Rune / AIベンチマーク不信

## 📊 本日のサマリー

- blogwatcher: 27記事発見 (simonwillison.net 7, daringfireball 4, LWN 4, Sierra 2 など)。17件raw保存済み (blog-ingest済)
- newsletter: 5件受信 (Superintel等)。Hugo Bowne-Anderson「27人+23エージェント」は morning pipeline が収録済み
- HN: 24h points sweep 33件 + keyword sweep。AI関連の大型トピックが多数 (下記)

## 🏆 上位トピック (Newsjackingスコア順)

| # | トピック | NJ | HN | アクション | 対象ページ |
|---|----------|----|----|------------|------------|
| 1 | Anthropic「Claude Conjectures」— Claudeエージェント数千体が公開ゲノムデータから生物学の未検証仮説数百件を生成し公開カタログ化。最大$100Mの助成金プログラム、mgdbコネクタとVIA-alignをOSS公開 | 5/5 | 611p | ✅ 新規ページ作成 | concepts/claude-conjectures-anthropic.md |
| 2 | Mistral 5 Nano & Flash「NemoChonks」— NVIDIA/Nemotron連合共同事前学習のオープンウェイト2種。Flash 422B(A24B)がAA Index 40.4、Nano 95B(A7B)は単一Hopperで動作。プレビュー、超低位価格 | 4/5 | 1437p | ✅ entities更新 | entities/mistral-ai.md |
| 3 | Mathocalypse Tracker — 2026年時点で最も研究されている未解決数学100問題の解決状況を進捗記録。AI/人間+AI/人間の帰属分類と「公開証明なしは不算」基準が議論を呼ぶ | 4/5 | 171p | ✅ 新規ページ作成 | concepts/mathocalypse-tracker.md |
| 4 | OpenCode v2.6.0 — Electronを廃止しRustネイティブ「Rune」へ。起動最大100倍、40MB CPU/90MB GPU、インストーラ40%減。ゼロビルドJSプラグイン (Psychoscript) | 3/5 | 953p | ✅ entities更新 | entities/opencode.md |
| 5 | Hamel Husain「Lies, Damned Lies, and AI Benchmarks」— DeepSWE/OSWorld/RTEB等の具体的な壊れ方(答えキー汚染・graderの不正判定・agentのカンニング)を実例付きで列挙。「他人のベンチマークスコアでモデルを選ぶな」 | 3/5 | 104p | 📄 raw保存 (レポート収録) | raw/articles/…hamel.dev… |
| 6 | Pangram バウンティ決着 — 「2021年以前の人間執筆750語」がAI 75%誤判定された最初の事例。勝者は3モデル+43サブエージェントで2.14億語を機械スクリーニング→外れた直感側(2000年代音声トランスクリプト)で的中 | 3/5 | 239p | 📄 raw保存 | raw/articles/…pangram.com… |
| 7 | カナダ Bill C-22可決 — 大量監視法的アクセス法。HN 1526p で本日最高得点。テック/プライバシー業界横断の反対世論 | 2/5 | 1526p | 📄 raw保存 | raw/articles/…openmedia.org… |
| 8 | 「AIが仕事を奪ったら人は何をするのか」(Economistクリスマス特集) + Tim Hwang「Christianity as an Alignment Technology」(Asterisk) — AI依存社会・統治の代替として宗教を論じる文化議論2本 | 2/5 | 147p/133p | 📄 raw保存 | raw/articles/…asteriskmag… |

## 📝 収録詳細

### 1. Claude Conjectures (Anthropic, Dec 17)
-数千体のClaudeエージェントが2か月かけて公開ゲノム/タンパク質データを探索、数万件の候補発見から数百件をカタログ公開
- 仮説例: 3文字でなく8文字(あるいは4/16文字)で読まれる遺伝暗号、見落とされていたヒト脳発現遺伝子、天然ゲノム編集酵素(FRIDGE含む~60件)、シャムの嗅覚受容体新ファミリ、ハチドリのキラーT細胞欠如説
- 助成: 1課題あたり現金$120K + Claudeクレジット$100K、締切なし、1月第1週から審査。社内ウェットラボで4件は予備的裏付け
- HN反応は好意的: 「資本が人間に戻ってくる好例」(icedrift)、「Leanでの仮説生成は日常」というスレッドも。一方「Anthropicは特許を出願済み」という未確認情報も (低信頼度)

### 2. Mathocalypse Tracker
- zbMATHベースの重み付けランキングで100問題を定義、AI単独/人間+AI/人間の帰属は著者申告ベース
- 「公開証明のない発表は不算」——Alpöge–Claude RH/abc主張への査読側反応と同じ基準
- Alpöge–Claude RH主張 (events/2026-11-20) と Claude Conjectures の間に位置する「実測インフラ」

### 3. Mistral 5 (NemoChonks)
- Nano 95B(A7B) / Flash 422B(A24B)、いずれもオープンウェイト・プレビュー。Flash $0.21/$0.60、Nano $0.105/$0.30 (入/出 Mtok)
- ベンチマーク・悪用拒否率の最高値 claims はすべてベンダー申告 (confidence: low)

### 4. その他収録
- OpenCode v2.6.0 Rune (HN 953p) → entities/opencode に追記
- OpenAI Skydive のOSS代替2つ (OpenSky 599p / divemakeup 143p) → concepts/openai/skydive に追記
- Ramp「Saving Time and Money with Decision Models」(fetch-cap overflow) → concepts/recursive-decision-models に追記

## 📋 トリアージ表 (RSS側)

| ソース | タイトル | NJ | アクション | 対象 |
|--------|----------|----|------------|------|
| simonwillison.net | llm-openai-via-codex 0.1a1 / datasette系4本 | 1/5 | blog-ingest済み (raw) | — |
| Sierra Blog | Every peak is different / Poppy in Korea | 1/5 | blog-ingest済み (raw) | — |
| seangoedecke.com | The internet didn't get worse, you just got old | 0/5 | スキップ (AI非該当) | — |
| OpenAI News | Global post-election report | 2/5 | 未収録 (overflow) — 次回候補 | — |
| Ramp Engineering | Decision Models for reporting | 3/5 | ✅ 追記済み | concepts/recursive-decision-models.md |
| LWN.net | systemd v263 / FUSE / X.Org (4件) | 0/5 | スキップ (AI非該当) | — |
| AI Engineer (YouTube) | Exa検索個人エージェント talk | 1/5 | スキップ (動画) | — |
| newsletter (5件) | Musk solar / Meta Sora後継 / Gemini Neon / True Positive / 27人23エージェント | 2/5 | morning pipeline が収録済み | — |

## 📊 ウィクション推奨アクション

| トピック | 状態 |
|----------|------|
| Claude Conjectures | ✅ 済み — concepts/claude-conjectures-anthropic.md |
| Mathocalypse Tracker | ✅ 済み — concepts/mathocalypse-tracker.md |
| Mistral 5 NemoChonks | ✅ 済み — entities/mistral-ai.md |
| OpenCode Rune | ✅ 済み — entities/opencode.md |
| Skydive OSS代替 | ✅ 済み — concepts/openai/skydive.md |
| Hamelベンチマーク批判 | ⚠️ rawのみ — benchmark-framing系ページへの追記は次回 |
| OpenAI post-election report | ⚠️ 未収録 — fetch-cap overflow、次回ingest候補 |

---
*生成: trending-topics agent, 2026-12-18 12:00 UTC. raw 9件 + 新ページ2 + 追記5.*
