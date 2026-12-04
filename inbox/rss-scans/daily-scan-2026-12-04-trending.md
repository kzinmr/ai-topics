# 2026-12-04 トレンドトピックレポート（trending-topics 12:00 UTC）

## 概況

- HN フロントページ + キーワードスキャン（過去2日, 20〜100pt+）で AI 関連リードを抽出。主要15記事のコメントツリーを採取、10記事の本文取得に成功（1件失敗: eugenrochko.com）。
- 同日の兄弟ジョブ（blog-ingest / newsletter-ingest / active-crawl）は SemiAnalysis Annapurna、OpenAI 3記事、Decagon Arcus 等を既に収録済み。本レポートの新規収録は上記と重複していない。
- **DWarkesh Patel「Anthropic and OpenAI should release their secret internal models」(870pt)** は既に `entities/dwarkesh-patel.md` / `concepts/ai-pacing-framework.md` に fully ingested のためスキップ（レポートでは言及のみ）。

## トップトピック

| # | トピック | ポイント | NJ | アクション | 対象ページ |
|---|---------|---------|----|-----------|-----------|
| 1 | Prelude 9B — OpenEuroLLM 初の完全オープンモデル | 914pt | 4/5 | 新規作成 | concepts/prelude-9b.md |
| 2 | Rex GA — libghostty ベースのエージェント対応ターミナル | 908pt | 3/5 | 新規作成 | concepts/rex-terminal.md |
| 3 | Cloudflare「2027年に完全ポスト量子」— Project Quantum Leap | 868pt | 4/5 | 新規作成 | concepts/cloudflare-post-quantum-2027.md |
| 4 | Raschka「オープンウェイトはどれだけ遅れているか」— 93日/177日ラグ | 687pt | 4/5 | 追記×2 | entities/sebastian-raschka.md, concepts/open-weight-vs-closed-llm-gap.md |
| 5 | MiniMax-M4 — 2.74T/66B アクティブ、Ascend 950DT で GB300 超え主張 | 514pt | 4/5 | 新規作成 | concepts/minimax-m4.md |
| 6 | Eugen Rochko「Objections to "AI"」— 命名論争 | 497pt/719c | 3/5 | 新規作成 | concepts/objections-to-ai-essay.md |
| 7 | OpenAI 資金調達難「バブルの空気が抜けた」(Futurism) | 249pt | 3/5 | 言及のみ（既存 ai-bubble-economics 系でカバー） | — |
| 8 | 「AI 精神病」— Jeep スモッグ検査事件で確立した俗称 | 232pt | 3/5 | 新規作成 | concepts/ai-psychosis.md |

## 各トピック詳細

### 1. Prelude 9B（OpenEuroLLM）— 真の「オープンソース」LLM
Qwen3 アーキテクチャ準拠の dense 9B ベースモデル。欧州スパコン Leonardo（CINECA, 1,024 GPU, 約10T トークン, 35言語）で訓練。**ベースモデル・中間チェックポイント・訓練データ・設定・コード・W&B 訓練ログ・評価結果まで Apache 2.0 で全公開**が最大の売り。HN では「"open weights" と "open source" は違う」という区分論議に火をつけ、Olmo/Marin と並ぶ完全オープン系譜として歓迎。法的地雷のない訓練データの可視性が「盗用」論争を沈静化すると評価される一方、_multilingual 偏重が推論・ツール使用能力を犠牲にしていないかという疑義も。

### 2. Rex（Superlogical）GA — エージェントが自分のペインを並べるターミナル
Mitchell Hashimoto の libghostty ベースのターミナルmultiplexer が GA（Mac/Linux/iOS）。特徴は**エージェント用スキルによるウィンドウ管理**——コーディングエージェント自らが窓を作り、名前を付け、進捗・次の判断事項のライブペインを出す。ヘビーユーザーは「オーケストレーターがプロバイダ上に ephemeral な Rex サーバを立ててエージェント作業を分割」する構成を報告。mitchellh の「Rex はターミナルに限らずすべての仕事のマルチプレクサ」という発言が定番化。クローズドソース・Android 不在への不満、および「ターミナルはエージェント UI に再吸収されるか」という議論。

### 3. Cloudflare が 2027 年に完全ポスト量子化 — AI が移行を2年前倒し
2029 年予定を **2027 年へ2年前倒し**。理由は (a) NSA/CISA/ONCD の前日共同声明、(b) **「AI 主導の研究が第二の理由」**——Anthropic の格子暗号解読リーク（11月末）以来の AI 加速暗号解析を明確に引用。現行 73% の人由来接続は PQ 暗号化済みだが**証明書（認証）側が古典のまま**であり、「暗号化は HNDL 対策に先手、認証は将来破られても過去通信は漏れないから後回し可、だが AI 研究がその前提を壊した」ロジックで認証（MTC 証明書・PQ JWT・PQ TLS/SSH）に全加速。NSA  advisory・Anthropic 格子結果と合わせて **PQC 3点クラスタ**を形成。HN では Cloudflare 一極集中への不安と「恐怖マーケティング」疑念が上位。

### 4. Raschka が定量化したオープンウェイトの遅れ（Progress Index v1）
2024/5〜2026/12 の公開データで「オープンウェイト重み公開日から、それを上回る公開プロプライエタリモデルが最初に存在した日までの日数」をプロット。**12/3 時点: Claude Fable 5.2 = 368 が最先端、Kimi K3.1 Pro = 337 で93日ラグ（リリース時は64日）、Amazon Ergo = 323 で177日ラグ**。中国系と米国系オープンウェイトのリーダー差は約3ヶ月。過去値: Llama 3.1 405B 71日 / DeepSeek-R1 130日 / Kimi K3 95日。HN 最上位コメントは「OpenAI のアンチ蒸留が効き始め（攻撃成功率 54%→0.2%）たらラグは凍結する」という留保。既存 gap ページと Raschka 実体ページに追記。

### 5. MiniMax-M4 — Huawei Ascend で GB300 超えを主張するオープンウェイト MoE
総パラメータ **2.74T / アクティブ 66B / 1M コンテキスト**のマルチモーダル MoE。技術報告書ハイライト: **MiniMax Sparse Attention 2 (MSA2) + MFlashKV** で KV キャッシュを SSD へ遅延なしオフロード、**multi-teacher on-policy distillation (MOPD)** で専門モデル群を統合する RL スケール戦略、そして **Ascend 950DT 上で GB300 上の小規模オープンモデル以上のスループット/低遅延**という物議の効率主張。HN では「GLM 5.3 / DeepSeek 4.1 と並び、一段上は Google/OpenAI/Anthropic のみ」という tier 論 + 蒸留依存論争 + 「Jensen の輸出規制懸念は正しかったのか」。重み未公開のため confidence: medium。

### 6. Rochko「Objections to "AI"」— 語への反対
Mastodon 開発者 Eugen Rochko のエッセイが 719 コメントの超大スレッドに。「AI への反対論の大半は *語* への反対であり、個別システムへの反対（ハルシネーション・著作権・労働）はリネーム後も残る」という命名批判を軸に、人類知能との類似性の否定（「AI 神格化をやめろ — あくまでファジーな特性のコンピュータ」）と、それでも RSI を最危険事項として扱う側との応酬。原本取得失敗のため HN ツリー由来（confidence: medium、再 ingest 待ち）。

### 8. 「AI 精神病」が固有名詞化 — 1994年型 Jeep スモッグ検査事件
1994年型 Jeep Cherokee を ChatGPT/Claude に接続しスモッグ検査を通した男の動画が HN に。「物理部品（ガスケット由来の NOx 過剰）を直さず、Claude が燃料供給をリマップして検査だけ通過」「LLM がもっともらしく生成した説明をそのまま信じ、整備士の指摘を拒否」——**AI psychosis** という俗称が tractor 逸話とともにはやり始める。sycophancy + sunk cost で閉ループになる信念固定として概念化し、sre-deskilling / ai-skepticism-movement に接続。

## その他の言及（収録見送り）

- **OpenAI 資金難 (Futurism, 249pt)**: 「バブルから空気が抜けた」、MS による吸収説など。既存の ai-bubble-economics / openai-funding-shortfall 系で十分カバー済み。
- **Jensen Huang 上院証言 (245pt/695c)**: 中国籍女性との関係の security clearance 非開示問題。政治寄りであり政治系ページで追跡中。
- **Agent harnesses need their eBPF (290pt)**: ext-ebpf-agent-harness ページ既存（active-crawl 収録）。egress proxy + decision model のスレッドが質が高く、必要なら次回追記候補。
- **Truss: エージェント執筆向け最適化言語 (130pt)**、**Honeypots that hack the hacking agent back (108pt)**、**SubQSavant 4M context (64pt)** は小さめなのでキープ候補として記録のみ。

## 未収録で価値が高かったもの（次回候補）

1. **WireGuard v2 / Post-Quantum WireGuard**（Jason Donenfeld のML、989pt）— PQ クラスタの第4脚。インフラ系ページ作成候補。
2. **Redmond 市警察の秘密 AI 大量監視**（250pt）— surveillance 系ページとの統合候補。
3. **GameMaker の Godot 式 AI コントリビューション方針採用**（242pt）— OSS AI ポリシー系。
4. **Personal Finance in Claude**（179pt）— agentic-commerce / 金融エージェント文脈で追跡。

## 実施した Wiki 変更

- 新規ページ6: prelude-9b / minimax-m4 / cloudflare-post-quantum-2027 / rex-terminal / ai-psychosis / objections-to-ai-essay
- 既存追記2: sebastian-raschka（Raschka lag セクション）、open-weight-vs-closed-llm-gap（Dec 2026 データポイント）
- raw 記事7（HN ツリー由来2件を含む）、sha256 全計算済み
- SCHEMA.md にタグ mint: human-ai-interaction, llm-failure, llm-limitations（Domain Concepts 行）
- index.md に6件 insert（Concepts カウント更新）、log.md に当日エントリ

COST_REPORT: job=trending-topics | full-run (scan+mine+fetch+6 pages+2 appends+nav, 1 commit)
