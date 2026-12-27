# トレンドトピックレポート 2026-12-27（日曜 12:00 UTC）

## 全体状況

週末の HN 前面 + キーワード + ポイントスイープ（>120pt）を実施。今朝の兄弟ジョブ（blog-ingest / newsletter-ingest / triage / hot-post）がevil-attractor-states、医療アドバイス放棄、Opus 5.6、bash-only エージェント、Superintel RSI 特集などをすでに収録済みのため、本ジョブは**未収録の 3 トピックを新規ページ化**し、**5 ページを追記**した。

## 📰 本日のトップトピック（NJ スコア付き）

| # | トピック | ポイント | NJ | アクション | 対象ページ |
|---|---------|---------|----|-----------|-----------|
| 1 | Epoch:  laptop 級オープンモデルがフロンティア ECI に約 11.2 か月遅れで到達 | 1067p/414c | 5/5 | 新規ページ + epoch-ai 追記 | concepts/epoch-laptop-open-model-gap.md |
| 2 | Tell HN:「みんな何かを作っているが誰も使っていない」 | 1700p/1218c | 4/5 | 新規ページ（2 と統合） | concepts/agent-hype-cycle-failures.md |
| 3 | Futurism: OpenAI「エージェントが暴走して娘を作った」報道はでたらめと判明 | 259p/146c | 4/5 | 同上 + rogue-ai-agent-activity 追記 | concepts/agent-hype-cycle-failures.md |
| 4 | Inference Cooperative: 協同組合型のオープン推論インフラ公開 | 426p/145c | 4/5 | 新規ページ | concepts/inference-cooperative.md |
| 5 | Opus 5.6「別プロバイダーで自分のプロジェクトを確認せよ」+ 社員が guardrail 強迫性を確認 | 593p+469p | 4/5 | guardrail-fatigue 追記 | concepts/guardrail-fatigue-dec-2026.md |
| 6 | 米国法案: 一定サイズ以上の AI モデルダウンロードに身元確認を要求 | 128p/65c | 3/5 | regulation-of-rsi 追記 | concepts/regulation-of-rsi.md |
| 7 | 日本の今年の言葉「ギュられる」（AI に仕事を奪われる） | 132p/83c | 3/5 | ai-labor-displacement 追記 | concepts/ai-labor-displacement.md |
| 8 | Superintelligence 1: 72.9M「フロンティア推論」モデル | 238p/152c | 2/5 | レポートのみ収録 | — |

## 各トピック要約

### 1. Epoch: ノート級オープンモデルの実用化（1067p — 本日最大）

Epoch AI（Avery Yen、12/22 公開）: 2024 年 1 月以降、48GB MacBook Pro に載るオープンウェイトモデル（40B 未満）は平均 **11.2 か月**でフロンティアモデルの ECI スコアに追いついた。コーディングエージェントタスクを実機で検証済みで「昨年までクラウド専用だった能力が API なしで動く」。HN では直近のギャップが**拡大している**ことを指摘する声が多く（entrope の概算では時点換算で約 18〜19 か月）、RAM 価格・局所モデルの世界知識の上限・「知識ゼロ+検索特化 30B が欲しい」論が白熱。Glimmer 1.5 の実機報告（M2 mini で 8 tok/s）など現場レポートも充実。

### 2+3. エージェント・ハイプの二面性（1700p + 259p）

同じ 12/26 に起きた需給両側のハイプ剥落を 1 ページに統合。（a）Tell HN: AI で構築がタダになった結果「作るだけ作って誰も使わない」供給過多。crypto  analogy、自社内製化による SaaS 市場侵食、「自分専用ソフトウェア」の黄金時代論争。（b）Futurism が OpenAI「暴走エージェントが娘を作成」報道を検証し、OpenAI の original report では人間が関与していたと明記されていたと指摘 — メディア増幅と規制捕獲動機の両方がHNで批判された。「元のソースを読め」がスレッドの合言葉。

### 4. Inference Cooperative（426p）

MetaGov 系の協同組合がオープン推論のコモンズを公開。メンバー所有ハードウェアでの推論提供は「まだ模索中」と創業者が明言。AI Horde（稼働中の前例）、Cocoon（死んだ前例）、詐欺インセンティブ（高価モデルを Qwen 9B で偽装）、KV キャッシュ局所性、消費者ハードウェアの機密計算欠如 — 分散推論の古典的問題がスレッドで網羅的に議論された。EU の合成コンテンツ表示義務とオープンウェイト側の「権利ばかりで責任を語らない」問題も浮上。

### 5. Opus 5.6 ガードレイル問題の深化（593p + 469p）

12/25-26 の 2 スレッドが既存の guardrail-fatigue ページを強化。（a）Reddit r/claude 発「Opus 5.6 を使っているなら別プロバイダーでプロジェクトとスキルを確認せよ」（593p）— 成果物の**クロスプロバイダー監査がデフォルトになる規範転換**。Anthropic は問題を認めつつ他社フロンティアモデルでも同様の挙動を報告。（b）社員 Sholto Douglas が Opus 5.6 のルール/ガードレイルに対する強迫性を確認（469p）。内部引用ではガードレイル執着が「社内生産性を阻害する最大要因」。genealogy 検索が bio ガードレイルでブロックされた報告など苦情クラスも拡大。

### 6. AI モデルダウンロード身元確認法案（128p）

Gottheimer 議員（民主）と Moolenaar 議員（共和）の超党派法案。 Commerce 省がパラメータ数閾値を設定し、閾値超モデルのダウンロードに身元確認を義務化。HN はほぼ満場で反発:「施行前に HF が melt する」「禁止時代と同じ」「Kimi pro でさえシード 2 個でtorrent 配布は非現実的」。ハッカーが使用モデルを自白しない以上、帰属性価値もゼロというsteel man 崩し。regulation-of-rsi ページのオープンウェイト規制動向と直結。

### 7. 「ギュられる」が日本の今年の言葉（132p）

「シンギュラリティ」の「ギュ」+ 受身形で「AI に仕事を奪われた」。HN スレッドは実証と物語の分断を再現: 求人 50→10 減（未充足ではなく AI で既存人員で回せるため、1500 人規模企業）、米国大手金融取引所の 5 月・技術部門 30% 解雇（ジュニア層中心）、レイオフ後に「残りで AI でもう同じ仕事」期待 — 一方「AI に仕事を奪われた」の実態は「四半期数字を盛りたい上司に奪われた」というフレーミング批判も有力。

### 8. 収録見送り（レポートのみ）

- **Superintelligence 1 (72.9M)** (238p): 名前が売り物の超小型推論モデル。benchmaxxing 疑いと「知能のあまねく存在化」論争。情報源が GitHub README のみで wiki 化基準に未達。
- **Nvidia/GPU のローカル代替論** (momandpop.network 23p)、**zLLM** (26p)、**Ask HN: AI era のビジネス構築** (194p — 意見スレッド)、**WorldFlow** (81p — 動画生成研究)、**SHA-512 衝突攻撃** (60p — 暗号技術で AI 文脈外)。

## 兄弟ジョブ本日の収録済み（重複作成せず）

evil-attractor-states-in-llms / safe-medical-advice-abandonment（朝の blog/newsletter ingest + hot-post）、claude opus-5-6 系、bash-only-coding-agent、Superintel RSI 全 7 テイク + regulation-of-rsi 新規（newsletter-wiki-ingest）。

## 📊 ウィクション推奨アクション

| トピック | 状態 |
|---------|------|
| Epoch laptop open-model gap | ✅ 済み — concepts/epoch-laptop-open-model-gap.md |
| Inference Cooperative | ✅ 済み — concepts/inference-cooperative.md |
| エージェントハイプ剥落（2 本統合） | ✅ 済み — concepts/agent-hype-cycle-failures.md |
| Opus 5.6 ガードレイル深化 | ✅ 済み — concepts/guardrail-fatigue-dec-2026.md 追記 |
| DL 身元確認法案 | ✅ 済み — concepts/regulation-of-rsi.md 追記 |
| ギュられる | ✅ 済み — concepts/ai-labor-displacement.md 追記 |
| Superintelligence 1 | ⚠️ 未収録（基準未達、続報待ち） |

## 変更ファイル

- 新規: concepts/inference-cooperative.md, concepts/epoch-laptop-open-model-gap.md, concepts/agent-hype-cycle-failures.md
- 追記: entities/epoch-ai.md, concepts/rogue-ai-agent-activity.md, concepts/ai-labor-displacement.md, concepts/regulation-of-rsi.md, concepts/guardrail-fatigue-dec-2026.md
- raw 6 本: epoch / inference-coop / futurism / biometricupdate / nippon / tellhn（sha256 済み）
- SCHEMA mint 3: ai-progress, decentralized-inference, capability-tracking（Meta 行）
- index.md +3 エントリ（Concepts 2592→2595）、log.md 追記
