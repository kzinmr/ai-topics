# トレンドトピックスレポート 2026-12-31 (12:00 UTC 実行)

## スキャン状況

- blogwatcher RSS: 21件の新規 (16件raw保存済み — 朝のblog-ingestパイプラインが処理済)
- ニュースレター: 2件 (Superintelligence / Vanishing Gradients — 朝のnewsletter-wiki-ingestが処理済)
- HN Algolia: front page 30件 + AIキーワード検索 36件 + ポイント全スイープ 50件
- うちAI関連高ポイントをNewsjackingスコア順に8トピック

## 上位トピック (Newsjackingスコア順)

### 1. Anthropic 信頼崩壊の「第三の暴露」— Sift Science ビーコン実証 (★5) — HN 418p

Umber Finch 隠しテレメトリの謝罪・削除から4日、コミュニティ検証がさらに一段進んだ。開発者 David Bellamy が macOS Claude Desktop の Chromium キャッシュ生ファイルを公開し、**Sift Science(不正検知ベンダー)が `s-cdn.anthropic.com` という「自社ドメイン見せかけ」(CNAMEクローキング) で読み込まれ、プライベート会話のタイトルを平文のまま** (公開例は個人の健康相談)、アカウントUUID・チャットURL・約75項目のハードウェア指紋と一緒に送信していることを再現可能に実証した(メッセージ本文は今回のビーコンには含まれず)。Anthropic のサブプロセッサリストに Sift の記載はあるが、クローキングにより通常観測では隠れる点が新規の争点。同日、**Umber Finch 後継モジュール「Glistening Summit」報道** (HN 546p) と **Claude Desktop プライバシー集団訴訟の提起** (HN 189p)、証拠保全のためのデータ開示要求サイト **declauding.org** (HN 270p) が同時発生。HN 反応: 「平文会話+個人識別子を第三者に送り、隠そうとしていること自体が非難を予期していた証拠」(sen)。
- 新規: concepts/claude-sift-science-beacon / 追記: claude-desktop-telemetry-module, dumpclaude-cancel-claude-campaign, declaude-community-tracker
- 出典: https://github.com/DavidBellamy/claude-sift-beacon-evidence / HN: https://news.ycombinator.com/item?id=51130170 / https://news.ycombinator.com/item?id=51127182 / https://news.ycombinator.com/item?id=51129158

### 2. SpaceX が Claude を蒸留して Grok を訓練 — NYT 報道 (★5) — HN 531p

NYT が12/30報道:**SpaceX が1年以上かけて Claude から約10万件のコーディング例を生成させ Grok の訓練に使用**。Anthropic は SpaceX/Tesla のアクセスを遮断、Musk は「microscopic」と否定。これまで「西側が中国を告発」という構図だった蒸留戦争が、**米国ラボ同士の泥仕合**に反転した瞬間で、xAI の告発者としての信頼性に直撃。HN では「 labs は互いのモデルを car teardown するように使う」(t1234s) という正常化論と、DeepMind(MS AI の clean data 原則と並ぶ公.clean data 表明)との対比論が分裂。
- 新規: concepts/spacex-claude-grok-distillation / 追記: agent-distillation, entities/xai
- 出典: https://www.nytimes.com/2026-12-30/technology/ai-elon-musk-spacex-anthropic-openai.html / HN: https://news.ycombinator.com/item?id=51121955
- 注記: 朝の blog-triage (commit 3e6e28eea) が同じギャップを指摘済み → 当回でページ化を完了

### 3. California が AI 消費者保護の2本立てを同時法制化 (★4) — HN 576p + 112p

same週で California が2本の AI 消費者法を。(a) **「人間に話しかける権利」**: AI専用カスタマーサポートからの法的脱出口 (WaPo, HN 576p)。「AIサポートが人間を不要にするほど良くなるか、低品質の偽りがバレるかの二択になる」(lucasyvas)。(b) **AI画像生成の来歴タグ付け義務化**: タグを付けない無料AI画像ツールを違法化。HN は「クロップで消えるメタデータよりハードウェア由来の検証チェーンを」と有効性批判 + Zauderer 基準での強制表現論 + 「全部に synthID を振れば AI が AI でなくなる」(welferkj) という敵対的帰結論で賑わう。
- 新規: concepts/california-right-to-speak-to-human, concepts/california-ai-image-tagging-mandate
- 出典: HN https://news.ycombinator.com/item?id=51119124 / https://news.ycombinator.com/item?id=51129875

### 4. 「コードがニューラルネットを倒す」— Heuristic Learning 宣言 (★4) — HN 323p

EnvPool 作者 trinkle23897 が12/24投稿した長文が本日HN上位に浮上。**コーディングエージェント (6.3 Astra) が NN も勾配降下も一切使わない純Pythonの ImageNet 分類器を書き、top-1 66.0% で AlexNet (56.5%) を撃破、ResNet-18 (69.8%) に肉薄**。Atari モンテズマの復讐は自己最高400→389,348、Go では MCTS+自己対戦から NN なしのポリシーをエージェントが自律改修。核心の主張は「ニューラルネットは知的資源の稀少性への workaround。エージェントの知的供給が指数増すれば Heuristic Learning が勾配降下を置換し、最終的に NN 不要の Heuristic AGI に到達する」。次世代 Astra で ResNet-18 超えという反証可能な賭けも予告。
- 新規: concepts/heuristic-learning-heuristic-agi
- 出典: https://trinkle23897.github.io/beating-neural-nets/ / HN: https://news.ycombinator.com/item?id=51115249

### 5. SHROOMS.MD — エージェントに「幻覚剤を投与する」スキルファイル (★4) — HN 604p

`/shrooms heroic` でエージェントに「ego death」を体験させる(?)スキルファイルが viral。「ハイを装うな、確率的思考ベクトルの予測にただ従え」という指示が本質で、Golden Gate Claude / Evil Qwen 系譜のコンテキスト撹拌トリック。実証評価はゼロだが、**skill.md という配布形式がエージェント行動実験のプラットフォームになった**ことを示す文化的事件。
- 新規: concepts/shrooms-md-psychedelic-agent-skill
- 出典: https://github.com/xraymemory/shrooms.md / HN: https://news.ycombinator.com/item?id=51120843

### 6. 「How LLMs work」ビジュアル解説が1051p (★3) — 既存 gaps

Jonathan Huang (前 Midjourney/現 Google 周辺) による対話的・視覚的な LLM 完全解説が front page 1位級。エントリレベルの教科書的ページが wiki に無いため raw 保存のみ実施 (ページ化は次回候補)。
- 出典: https://www.jonathanlhuang.com/llms/ / HN: https://news.ycombinator.com/item?id=51120884

### 7. AI ミュージシャンの聴取者崩落が継続 — Spotify 最大AIアクトは6ヶ月で-68% (★3)

Soulless Music トラッカーの一次記事 (HN 115p) を raw 保存し、既存 concepts/ai-artist-listener-collapse に一次ソース明記。提唱側サイト由来の数字である点を page 側に注記済み。
- 追記: concepts/ai-artist-listener-collapse
- 出典: https://soullessmusic.com/articles/biggest-ai-artists-december-2026

### 8. スリランカ「アカデミー」が英国向けAIヘイトを量産 (★3) — HN 177p

数百人を訓練し人種差別 AI コンテンツの英国向け大量投稿を継続しているとの Tamil Guardian 報道。生成AI の組織的悪用 (情報戦の民営化) の新事例。当回では raw 保存のみ (ページ化は情報源単一のため保留)。
- 出典: https://www.tamilguardian.com/content/sri-lankan-academy-continues-training-hundreds-spread-racist-ai-content-britain-despite / HN: https://news.ycombinator.com/item?id=51130327

## その他の観察

- **Marlin-4B** (HN 599p): 開発者がスレッドに登場し「narrow fine-tune ではなく汎用2.6GB、MMLU-Redux 82.5% / IFEval 78.4%、比較対象の Mistral 24B は Mistral-Small-3.2-24B-Instruct-2506 特定版」と補足 → 既存ページに追記。
- **MIT-NC (No Claude) ライセンスが10日で25k stars** (HN 42p): 「AI ラボはライセンスを無視する」という構造的懐疑がトップコメント → 既存ページに追記。
- **Valar (イスラエル系推論プロバイダ) が S&P 500 非公開データを中国へ送信か** (HN 21p, 12/31): 証拠ツイート単発で低ポイントのため未収録・監視対象。
- 朝のパイプライン処理済み (当回ではスキップ): Gemini テスト環境流出ページの DeepDive 追記 (constantterm/gln リポジトリ+8-K+FSF)、Hugo Bowne-Anderson 2027年4予測、Modal エージェント監査ログ、Nesbitt forge-auth 週報、Anthropic モバイル検査範囲。
- 非AI majority: Ladybird Windows版 (1181p)、NIST 暗号移行 (620p)、CCC 40C3 動画群、glibc root バグ (1421p) など。

## ウィクション推奨アクション

| トピック | NJ | 状態 |
|---|---|---|
| Sift Science ビーコン+Glistening Summit+集団訴訟 | ★5 | 済み — concepts/claude-sift-science-beacon + telemetry 3ページ追記 |
| SpaceX/Claude/Grok 蒸留 | ★5 | 済み — concepts/spacex-claude-grok-distillation + xai/agent-distillation 追記 |
| California AI 2法 (人間対応権/来歴タグ) | ★4 | 済み — 2ページ新規 |
| Heuristic Learning / Heuristic AGI | ★4 | 済み — concepts/heuristic-learning-heuristic-agi |
| SHROOMS.MD | ★4 | 済み — concepts/shrooms-md-psychedelic-agent-skill |
| How LLMs work 解説 | ★3 | raw保存済み / ページ未収録 — 次回候補 |
| AI アーティスト聴取者崩落 | ★3 | 済み — 一次ソース追記 |
| スリランカ AI ヘイト工場 | ★3 | raw保存済み / ページ未収録 — 単一情報源のため保留 |

