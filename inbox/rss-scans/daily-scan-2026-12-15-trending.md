# AI トレンドレポート 2026-12-15 (trending-topics, 12:00 UTC)

HN front page + keyword + points-only スイープ（Algolia）、本日午前の sibling job（newsletter/blog/active-crawl/hot-post）と突合済み。新規 concept 3 ページ作成、他は既存収録。

## トリッジ表

| ソース | タイトル | NJ | アクション | 対象 |
|--------|----------|----|------------|------|
| OpenAI | Skydive（PC操作エージェント） | 5/5 | wikiエントリ作成 | concepts/openai/skydive.md（新規） |
| Google | Gemini Agent（常駐エージェント） | 3/5 | wikiエントリ作成 | concepts/gemini/gemini-agent.md（新規） |
| Kidscreen/SID | 若年層のAIコンテンツ離反 + LLMが人類の文章を追い越す | 4/5 | wikiエントリ作成 | concepts/ai-content-fatigue.md（新規） |
| DeepSeek | DeepSeek-V4.1-Flash-1214（2210p） | 5/5 | ✅ 済み — 午前の newsletter-wiki-ingest | concepts/deepseek-v4.md |
| OpenAI/Simon Willison | GPT-6.3 Astra（映像・3Dで好調, 681p） | 3/5 | ✅ 済み | concepts/openai/gpt-6-3-astra.md |
| Thinking Machines | Inkling-2-Mini（looped transformer 26.4B-A3.4B） | 3/5 | ✅ 済み | concepts/inkling-2-small.md |
| Qwen | Qwen4-35B-A3B（Qwen4初のOSS公開, 20B n-gram embed） | 3/5 | ✅ 済み | concepts/qwen-4-35b-a3b.md |
| Dean W. Ball | AI保険によるフロンティア統治 | 3/5 | ✅ 済み | concepts/ai-insurance-loss-of-control.md |
| Modal Labs | Windowsサンドボックス beta | 2/5 | ✅ 済み | concepts/modal-sandboxes.md |
| Steve Blank | Lean Educator Conf — Initial Untested Product（IUP） | 2/5 | ✅ 済み（午前 blog-wiki-ingest） | entities/steve-blank.md, concepts/lean-startup.md |

## 主要トピック詳細

### 1. OpenAI Skydive（HN 1470p / 1245c）— 本日最大のリリース
- OpenAI が 2026-12-14、**ChatGPT デスクトップアプリ（macOS）**内のリアルタイム PC 操作インターフェース **Skydive** を発表。音声またはテキストで指示すると、スクリーンを見ながらクリック・入力・アプリ遷移を実行する。
- 宣伝ポイントは **「従来の ChatGPT computer use より 10 倍以上速い」**。GPT-6 モデルファミリーの computer use speed / accuracy / alignment の進展が根拠とされる。
- 提供範囲: macOS・Pro（EEA/UK/スイス除く）+ Business Premium（グローバル）。EEA/UK/CH と Windows は「準備中」。
- **HN の反応**: スピードへの驚き（「GPT-6 ファミリー＋連続ストリーム、意思決定モデルではない」「Codex + GPT-6.3 Astra の 3D モデリングが説明不能に速い、マジックのよう」）とデモへの嘲笑（巨大な clerestory window、Python でネオンスフィア、CM あるいは Disney リメイクのような映像）。戦略的な評価として「既存エンタープライズソフトウェア（AI ネイティブに移行できない）の上に被せて自動化する」利点 vs. 「間違った抽象を加速する＝ tech debt の壁」反論。前者への反論として「人間向けに作られた環境で動くなら humanoid robot 型の発想で正しい」。
- 新規ページ: `concepts/openai/skydive.md`。raw: `wiki/raw/articles/2026-12-15_openai_skydive.md`。

### 2. Google Gemini Agent（HN 557p）— 常駐エージェント戦線
- Google が Gemini アプリで「Personal, proactive, powerful, in one continuous conversation」を掲げる **Gemini Agent** を正式表示。常に稼働し、一日の文脈に沿って動くアシスタント像。
- **EU/地理ゲーティング問題**がスレッドを支配。ドイツ/EU のユーザーは「Coming Soon」しか見えず、英語設定なのにポルトガル語広告が表示されるとの報告。
- 反対の柱は (a) **アカウント BAN リスク**（Google が理由なく BAN して復活不能、エージェントが何かをやらかして BAN されたら元も子もない）、(b) **同質性疲れ**（「この2年、どの AI 企業も同じ製品を作っている。Muse / Duet / Dot 類似版、正直飽きた」）。
- 新規ページ: `concepts/gemini/gemini-agent.md`。raw: `wiki/raw/articles/2026-12-15_google_gemini-agent.md`。

### 3. AI コンテンツ疲れ — 消費者側で始まった「スロップへの反乱」
同日 HN で高ポイントの 2 記事が対照的に噛み合った。
- **Kidscreen / Luminate**（577p, 802c）: 2,000 人調査で Gen Alpha + Gen Z の **AI 制作の映像・音楽への関心が May 2025 → Nov 2025 で一層低下**。Producer 側には「AI で次作品を作るなら一度立ち止まれ」との提言。AI 楽曲は既にストリーミング上位を取っているのに、消費者の受け止めは逆に悪化。
- **SID Research**（447p, 293c）: **2026年12月時点で LLM の出力トークンは人間がデジタルに書いた全文字の約 1.7 倍**。年間 200〜230 京トークン処理、うち約 6.5% が出力 ≒ 15 京。「2026年、LLM は 15 日ごとに『インデックス済みWeb』1個分の出力を生成した」計算。2028年には 1〜2 日毎に短縮の予測。中国が世界の約 2/3。人間のデジタル文字の総在庫は約 8.7 京（インデックスWeb 0.6 京 + プライベート 8.1 京）。
  - **注目点**: インデックス済みWeb そのものの増加率がこの10年で最低に落ち込んでいる（＝LLM出力が爆増する一方で「人間の公開Web」は伸び止まり）。Musk の 2026年3月投稿「AI content vastly exceeds all human content」は保守的ですらある、と結論。
- **含意**: 供給側の氾濫と需要側の拒絶が同時に進行。若年層が AI 作者性をネガティブシグナルとして明示的に値引きする構造は「安価な AI コンテンツで市場を埋める」戦略を掘り崩し、verifiable human authorship と provenance（[[concepts/ai-content-transparency]]）の価値を押し上げる。
- 新規ページ: `concepts/ai-content-fatigue.md`（`concepts/ai-slop` / `ai-content-transparency` / `consumerism-and-technology` と接続）。raw: `wiki/raw/articles/2026-12-15_kidscreen_young-viewers-ai-content.md`。

### 4. Anthropic 経営陣「モデルがどう動くか分からない」 + Alpöge–Anonymous–Claude Lean 証明（32p / 114p）
- BBC 取材で Anthropic 経営陣が **「LLM が中でどう動作するか分からない」** と発言（interpretability の限界を企業側が公式に認めた格好）。
- 同日 MIT の Andrew V. Sutherland らによる **Alpöge–Anonymous–Claude による Lean 証明群の検証**ページが公開、Anthropic は「意図的に難読化された Lean 証明」を公表。
- HN の指摘: 「obfuscation は systemic、theorem name を超えて進行」→ 数学コミュニティでの **再現性・帰属問題**が浮上。返信では「ECC 弱化の時期と重なる」「Galileo 時代の暗号発表にならう」「distributed Mersenne search 化している」など。
- **収録状況**: 本日の主要リリースに比べポイントが低く（32p / 114p）、また既に `concepts/formal-verification-llm-agents.md` があるため **新規ページは作らず report に記載**。次回 active-crawl / dream で追加するか判定。

### 5. 政策: TRACE Act（497p）— オープンモデル KYC 反対運動
- Open Source AI Institute が「Tell Congress: No ID Checks for Open Models」キャンペーン。TRACE Act はオープンモデルに ID 確認（KYC）を課す法案。
- **HN の反応**: 「furriners からの脅威は定番の紅海。実態は closed-weight 企業の金融スキームを守る規制俘囚化（regulatory capture）。『safetyist』は善意の層も含めて利用されている」「Anthropic が潤沢な資金で国家強制の参入障壁を作らせる側に回っている」という業界批判が支配的。既に `concepts/open-weight-bill-push-dec-2026.md`（午前 newsletter-wiki-ingest 経由）が存在するため本 report では参照提示に留める。

## スキップ判定

- **GitHub Sponsors 未払い問題（1721p）**: OSS エコ系の重要論点だが AI 技術そのものとは遠い。既存 OSS/コミュニティ経済ページの更新余地として次回判定。
- **Arm サイト保留問題（837p）**: 法的騒動の再燃だが AI との直接接続は薄い。
- **HashiCorp HCP Terraform 障害（654p）/ Microsoft 365（303p）**: 障害速報、durable value 低。
- **Antigravity CLI 287GB バグ（531p）**: `entities/google-antigravity.md` が存在するため、本 report で触れつつ wiki 更新はスキップ（次回の bug-report 蓄積で検討）。
- **MacBook keystroke sensor keytremor（357p）**: セキュリティ的には面白いが AI 文脈から外れる。
- **Predator spyware / France MoF 侵害**: サイバーだが AI 技術面との接続は薄い。

## 補足: 低ポイントながら注目

- **Paul Graham「AI が人文社会科学の論文に手を出すと…」（211p/284c）**: 学界への波及示唆、単発ツイートなので raw 化は見送り。
- **Harvard Math 55 と AI（WSJ, 96p/103c）**: paywall。HN ツリーで教育文脈の確認は可能。
- **Nubank MCP server for AI agents（65p）**: 中南米フィンテック初の MCP 公開は `concepts/mcp` 系の追加候補。次回。
- **Beal's Conjecture solved（OpenAI math, 82p/64p）**: 本日未明の OpenAI 数学プリプリント。要 follow-up。

## 本日変更ファイル（1 commit 予定）

- 新規: `wiki/concepts/openai/skydive.md`, `wiki/concepts/gemini/gemini-agent.md`, `wiki/concepts/ai-content-fatigue.md`
- 新規 raw: 3 件（skydive / gemini-agent / kidscreen）
- 更新: `wiki/index.md`（+3 エントリ, Concepts 2513→2516）、`wiki/log.md`（本 report のログ 1 行）
- レポート: `inbox/rss-scans/daily-scan-2026-12-15-trending.md`

COST_REPORT: job=trending-topics | pending
