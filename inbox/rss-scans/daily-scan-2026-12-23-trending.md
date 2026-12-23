# Trending Topics Report — 2026-12-23 (12:00 UTC)

> 収集元: HN Algolia（front page + keyword + points スイープ、直近 24-48h）、blog_ingest / newsletter triage（朝パイプラインとクロスチェック）、xurl 簡易チェック
> 収録済み（朝〜11:00 UTC の sibling ジョブで確認済み、重複作成なし）: METR Anthropic コントロール監査、Cloudflare「LLM に学習しない」約束の削除、Gradiated 意思決定モデル、Claude Opus/Sonnet 5.6 モデルページ、DeepSeek 規制捕獲テーゼ、commontraces、Kimi K3.2 Flash、OpenAI Voyager

## 🏆 本日のトップトレンド

### 1. Mistral Discovery — 「科学フロンティアを科学者の手に」、反ゲートキーピング宣言（NJ 5/5）
- Mistral が 12/22 に新研究組織 **Mistral Discovery** を発表（HN **1513 pts / 311c**, item 51008586 — 本日 AI 部門 1 位）。「科学の進展をつくった研究者が、自分たちの研究が生んだモデルにアクセス保証を持てない。アクセスと"聞いてよいこと"は、発見の道具をゲートキーピングする一握りの企業が決定している」という宣戦布告文で始まり、CNRS / INRIA / CERN との共同、Bell Labs 気取りのドメイン科学者チーム（約 12 名→拡充予定）を掲げる。
- ベンダー主張: Mistral 5 Flash/Nano が **CritPt・RiemannBench で Claude Fable 5.1 を上回りオープンウェイト首位**、Kimi K3.1 の 1/7 サイズ、Nano は単一ノート PC で研究級数学推論。手法・データセット・思考トレースを公開する「オープンウェイト文化」を明示。
- スレッド: 「Mistral が巨人の鎧の隙間を突くのが上手くなっている」「1 年前の Anthropic のポジションだ」（反 Anthropic 感情の Mindshare 移転を指摘）。懐疑側は「米中でもなくオープンウェイトだから持て囃されるだけで、中国系オープンウェイトにも勝てていない」「ベンチマークの cherry-pick」。
- **収録**: 新規 `concepts/mistral-discovery.md` + `entities/mistral-ai.md` 追記（raw 保存済み）

### 2. Opus 5.6 がセルフサーブ API に 30 日データ保持を義務化 — EFS という脱出口（NJ 5/5）
- Anthropic が 12/21（12/22 更新）の changelog で、**セルフサーブ Claude Platform ユーザーは Opus 5.6 を 30 日データ保持なしでは使えない**と規定（HN **652 pts / 273c**, item 51009951）。消費者プラン（Free/Pro/Max/Ultra・Claude Code 含む）は不変、エンタープライズは ZDR 継続、セルフサーブは「Verification Portal に申請して ZDR を得る」格下げ。
- 理由付けはクロスセッション攻撃の検知。脱出口として **Enterprise Frontier Safeguards (EFS)** — 顧客側で暗号化・保管し、Anthropic の自動システムだけが悪用監視に触れる方式 — を「推奨（必須ではない）」。
- スレッドは「Altman が sociopath と思っていたが Codex に移った」「オフィス全体が Neon に移行した（セキュリティ部門）」という解約報告と、「OpenAI も同様の保持をやっている」「技術者圏Outsideでは反響は薄い」「高値の方が信頼喪失より経営リスク」という反論の綱引き。政府圧力説（adverbly）と「800 億ドルの戦費を掴んだ以上消費者は要らない」戦略読み（AmVess/daze42）も。
- **収録**: 新規 `concepts/anthropic-opus-5-6-enterprise-data-retention-efs.md` + `concepts/claude/opus-5-6.md` / `entities/anthropic.md` 追記（raw 保存済み）

### 3. Anthropic 消費者離脱の「波」が可視化 — 300 pts 超スレッド 5 本が同時発生（NJ 4/5）
- 12/21-23 に「Anthropic Max を解約する」（**1282**, 51002983）、「Claude Code からどこへ引っ越した？」（**1328**, 51002896）「仕事で Claude をやめるか」（**509**, 51010756）「Anthropic は trust 問題を speedrun している」（**325**, 51010557）「Claude Is Stopping My Everything」（**393**, 51019938）が揃って front page に。
- 移行先の実測マップ: Codex（嫌々組含む）、Gemini 4 Neon（オフィス単位）、Mistral（理念買い）、$20 OpenAI + 99% オープンモデル（GLM 5.3/DeepSeek）、可能ならローカル。反証シグナルも併記: 非プログラマー利用は増加中、エンタープライス/政府への転身説、全フロンティアラボ同水準のガードレールに収斂するだけという等価論。
- **収録**: 新規 `concepts/anthropic-consumer-defection-wave-dec-2026.md` + `concepts/dumpclaude-cancel-claude-campaign.md` 追記

### 4. OpenRouter「Verified ZDR」— ZDR を監査可能な属性に変換する試み（NJ 4/5）
- OpenRouter が 12/22、四半期再監査必須の **Verified ZDR** ティア開始（HN **493 pts / 216c**, item 51012951）。承認済み監査法人のみ、定義は公開 1 本（ディスク/ログ/トレース/メトリクス/クラッシュダンプへ書かない、学習・評価・人力レビュー使用禁止、例外は endpoint に保持期間付きで明示）、監査費はプロバイダ直接払い（買収不可）、レポート全文を OpenRouter にも同時提出、24 か月内の利益相反開示。
- スレッド: 「もっと早くあるべきだった」（Fergusonb）vs 「例外条項があるなら ZDR ではない」「監査人に来る前に LOG_ALL_PROMPTS=0 すればいいでは」（auditor capture 懸念）、「ゼロ・データ・リテンションに例外があるのは矛盾」。Dragos の honeypot 研究（ZDR 偽装作例）の続報としての文脈。
- **収録**: 新規 `concepts/openrouter-verified-zdr.md` + `concepts/zero-data-retention.md` 追記（raw 保存済み）

### 5. その他追い風トピック（今回はレポートのみ）
- **Kimi K3.2 Flash API 版登場**: $0.30/$1.20 per MTok（1M コンテキスト全長フラット）、キャッシュ入力 98% 割引。K3.1 Pro + Flash サブエージェント 10 並列で Blender 72 シーン再構成を 3.5h→1.8h・トークン 65% 削減というオーケストレーション事例が公式。→ 昨日の `concepts/kimi/kimi-k3-2-flash.md` に raw を追補保存。
- **Cloudflare の「LLM に学習しない」削除**（583 pts）と **METR Anthropic 監査**（155 pts）は 11:00 の active-crawl が収録済み ✅（report 記載のパスは find で実在確認済み: `concepts/cloudflare-removes-llm-training-promise-dec-2026.md`, `concepts/metr-anthropic-agent-control-assessment-dec-2026.md`）。
- 「Ask HN: Will "AI Safety and Guardrails" ultimately lead us to a dystopia?」（130 pts）— ガードレール疲れの世相スレッド。閾値未満、監視継続。
- 「The bitter lesson is still upon us」（plicara, 209 pts）— ハーネス過剰投資の徒労を語る良質な一次記事だが、既存 `concepts/bitter-lesson-harnessing.md` が主題をカバー済み。次回の追記候補。
- Nvidia/SpaceXAI の Frontier Model Forum 加盟（186 pts）— 前回同様、低〜中優先のまま見送り。

## 📊 本日のアクション一覧

| トピック | NJ | ステータス | 対象ページ |
|---|---|---|---|
| Mistral Discovery | 5 | ✅ 本日新規 | concepts/mistral-discovery.md, entities/mistral-ai.md |
| Opus 5.6 保持義務化 + EFS | 5 | ✅ 本日新規 | concepts/anthropic-opus-5-6-enterprise-data-retention-efs.md, concepts/claude/opus-5-6.md, entities/anthropic.md |
| Anthropic 離脱の波 | 4 | ✅ 本日新規 | concepts/anthropic-consumer-defection-wave-dec-2026.md, concepts/dumpclaude-cancel-claude-campaign.md |
| OpenRouter Verified ZDR | 4 | ✅ 本日新規 | concepts/openrouter-verified-zdr.md, concepts/zero-data-retention.md |
| Kimi K3.2 Flash API 版 | 3 | ✅ 追補（raw） | raw/articles/2026-12-23_kimi_k3-2-flash-quickstart.md |
| Cloudflare 学習約束削除 / METR 監査 | — | ✅ 済み（active-crawl） | 上記 2 ページ |
| Bitter lesson エッセイ | 2 | 👁 監視（追記候補） | concepts/bitter-lesson-harnessing.md |

## 📰 ニュースレター / 朝パイプライン
- 本日 2 誌のみ（Opus 5.6首位 beehiiv＝全リンク 403 で skip、Lenny's Suno CPO＝reference）。即 ingest 可能 take は 0 件で、上記は全て HN 側からの収集。
- blog_ingest 13 candidates は triage 済み（Marcus METR 告発 / Hofstadter 回答 / TLA+ チェンジャー挑発の 3 take は 10:00 台の blog-wiki-ingest が収録済み）。

## 変更ファイル
- 新規 wiki ページ 4（上表）+ 既存ページ追記 5 + SCHEMA mint 1（dumpclaude-cancel-claude-campaign → Domain Concepts）
- raw 4 本: mistral-discovery / opus-5-6-data-retention-changelog / openrouter-verified-zdr / kimi-k3-2-flash-quickstart
- index.md（Concepts 2571→2574）、log.md
