# Trending Topics Report — 2026-12-08 (trending-topics run)

> 実行時刻: 2026-12-08 12:00 UTC (12-07 00:00 UTC からの 36 時間窓)
> 一次ソース fetch: 8 本中 7 本成功 (reuters のみ 401 → HN ツリーで代替)
> HN 収集: front page + keyword + points sweep の 3 系統、12 スレッドからコメント採集
>  sibling job カバレッジ確認済み: HyMath/HyProver・local-models-good-enough・llm-ui-smells・llm-honeypot・mid-conversation instructions・sovereign agents・ARR=fraud・Horizon Labs・Higgs-Multilingual は本日午前中のパイプラインが収録済み

## トップ 8 トピック

### 1. Tencent HyMath/HyProver: オープンウェイトモデルが未解決問題 5 件を「解決」 (HN 976 pts) ✅ 済み
- `concepts/ai-mathematics-theorem-proving.md` の Tencent HyMath / HyProver 節 (active-crawl が 12-07 に作成)
- Hy4・Kimi K3.1 Pro・DeepSeek V4.1 Flash・Qwen4-Max・GLM-5.4 を Claude Code ハーネスで走らせ、競合の GPT-6 Astra を judge に使う正直な評価設計。コメント欄は「主要 LLM ラボにしては珍しい誠実さ」と評価する一方、model-as-judge の妥当性と Lean による形式的検証を要求
- 追加収集した論点: Artificial Analysis 知能指数でわずか ~35 のモデルが数学で成果を出ている事実は「数学証明能力は汎用推論のバロメーターにならない」証拠だという指摘 ([lsb])

### 2. NSA、AI を使った暗号研究に制限を検討 (Reuters 401 → HN 475 pts ツリー) ⚠️ 未収録 → 本日追記
- `concepts/ai-cryptographic-vulnerability-discovery.md` に新節を追記
- 12 月前半の AI 暗号解読クラスタ (ECC 再発見・NSA PQC 即時移行勧告・Cloudflare PQC 2027 前倒し) の「政策編」。米国勢にだけ研究制限を課すのは 1990 年代暗号戦争の再来という批判がスレッド多数派
- 擁護側の最有力は「防御側に 6 ヶ月の先行時間をやる」という移行猶予論 ([Gigachad])。技術的限界の指摘も重要: 「AI は数学に強いから暗号の仮定は全部崩れる」という非対称な悲観は根拠がない ([svara])

### 3. Cohere Transcribe 2: Apache-2.0 オープンウェイト ASR が Open ASR Leaderboard 首位に (HN 379 pts) ⚠️ 未収録 → 本日新規ページ
- `concepts/cohere-transcribe-2.md` を新規作成 (tag `speech-recognition` を SCHEMA Models 行に mint)
- 英語 WER 4.39% (Whisper large-v3 比 −3.45pp)、FLEURS 14 言語 2.99%、450M の Nano が商用 API (Scribe v3・Voxtral Mini) を英語で超える。vLLM サービング 8,120 倍リアルタイム
- HN はシリアルの多い受け取り: 比較対象が旧版 MAI-Transcribe であること、ベンチマークの benchmaxxing 可能性、「ASR は実運用では 4 年前の Whisper v3 に勝てない」という体感報告
- ローカル推論の経済性への含意 (24GB 以下で商用 ASR 代替) は `concepts/local-llm/local-ai.md` の 「good enough」節と同じ潮流

### 4. 「ローカルモデルはもう十分」論が前面に出た (HN 636 pts) ✅ 済み
- `concepts/local-llm/local-ai.md` に active-crawl が収録済み (Qwen3.8-27B・Inkling 2 Mini・24GB 前提の社会学的根拠)
- 補強しておきたい点: ハーネス論争で OpenCode v2・Pi/Hermes・oh-my-pi のローカルモデル向け "advisor"/compaction が言及されていること、NVIDIA Nemo Switchyard (LiteLLM プラグイン) によるローカル→クラウドのハイブリッドルーティングが移行策として共有されていること

### 5. 「すべてのソフトウェアは金銭的に無料になった」— Claude によるツール代替の連鎖 (HN 604 pts) ⚠️ 未収録 → 本日 matduggan 頁へ追記
- `entities/matduggan-com.md` に節を追記 (一次記事は Mat Duggan, HN 50792816)
- 実証例が具体的に効いている: 「パスワードマネージャは Claude プロンプト 1 本で代替した (KeePass 互換 DB にした)」。反論も均衡: Lightroom→LightCraft は結局乗り換えられていない、HFT などの非公開アルゴリズムは対象外
- 目新しい論点は「エージェントが安くてアクセスしやすい API へユーザーを誘導する時代になり、システム・オブ・レコード + API/MCP が唯一の堀になる」という主張 (vibecoding 記事の主題とも直結)

### 6. 現場で vibe coding: サンゴ保全研究者が Claude で自前ツールを作る (HN 586 pts) ⚠️ 未収録 → 本日 vibe-coding 頁へ追記
- `concepts/harness-engineering/agentic-workflows/vibe-coding.md` にケーススタディ節を追記
- 電力も開発支援もない現地研究者が、GoPro 映像に大学の公開分類モデルを Claude 経由で適用する運用まで到達している現場報告
- vibe-coding 論争の「非難」ではなく「創造」側の実例として重要。ベンダーへの教訓は 2 つ: (a) ユーザーのもとに行って正しいものを作る重要性が上がった、(b) システム・オブ・レコード + 安価で開かれた API/MCP が存続条件

### 7. OpenAI CFO の「広告 $3B run rate」は Cyber Monday 1 日分の年算 (HN 362 pts) ✅ 済み
- 12-07 trending で `concepts/arr-run-rate-fraud.md` として収録済み (「ARR=fraud」スレッドと連続するトピック)
- 本日の追記情報: OpenAI は WSJ にも同じ数値を but 注記なしで提供していたという指摘 ([SpicyLemonZest])。方法論の公開有無より、メディアが文脈を削って数値だけ流す「flood the zone」構造が本質的

### 8. Vitalik Buterin、AI 時代の漸近的高速化アルゴリズム発見を論じる (HN 252 pts) ⚠️ 未収録 (エンティティ頁は追記候補)
- sub-n-log-n 乗算 (Harvey-van Hoeven 系) を AI が見つけた結果を題材に、将来の AI によるアルゴリズム発見は (a) 漸近的改善の収穫逓減、(b) 定数爆発による "galactic algorithm" 化、(c) 複雑化、の 3 制約のもとで既存暗号はパラメータ増強で耐えうる、という予測リストを提示
- スレッドは「AI 生成文の判定」論争に横滑りしており (Pangram 引き合い、ASCII の * と \cdot の取り違えは人間の手癖という指摘)、数学内容への反論は薄い
- 収録先候補: `entities/vitalik-buterin.md` (現ページは 2026-08 止まり) もしくは `concepts/ai-mathematics-theorem-proving.md` の予測節。**次 run への引き継ぎ候補**

## その他ノイズ・スキップ理由

- Ask HN: Is learning a waste of time? (772p) / Is AI "Skill" Irrelevant? (388p) — 前者は非 AI、後者は AI スキル論の一般論で一次情報性が低い。スキル論の良コメント (「複雑なワークフローと成果物は無相関〜負相関」「スキルは文脈キュレーションと嘘回避の運転に帰着」) は本レポートに留保しページ化しない
- Anthropic にバグレポート用のトークンを焼かれる問題 (HN 592p) — 新リリース由来というより Claude Code の feedback ツールの既存挙動 ([CharlesW])。オプトアウト可能だがデフォルトオン・名称が変わって再登場するという信頼問題。ページ化閾値には未達、続報待ち
- Harry Potter 出版社 Bloomsbury が Anthropic から £7.2M 支払い (22p) — 低ポイントだが copyright クラスタの続報として監視対象
- LLM honeypot・sovereign agents・CNAS 報告 — 本日朝の hot-pipeline が収録済み

## ウィクション推奨アクション

| トピック | 状態 | 対象ページ |
|---|---|---|
| HyMath/HyProver | ✅ 済み (active-crawl 12-07) | `concepts/ai-mathematics-theorem-proving.md` |
| NSA AI 暗号研究制限 | ✅ 本日収録 | `concepts/ai-cryptographic-vulnerability-discovery.md` (新節) |
| Cohere Transcribe 2 | ✅ 本日収録 (新規) | `concepts/cohere-transcribe-2.md` |
| ローカルモデル十分論 | ✅ 済み (active-crawl) | `concepts/local-llm/local-ai.md` |
| ソフトウェア無料化 | ✅ 本日収録 | `entities/matduggan-com.md` (新節) |
| 現場 vibecoding | ✅ 本日収録 | `concepts/harness-engineering/agentic-workflows/vibe-coding.md` (新節) |
| OpenAI 広告 run rate | ✅ 済み (12-07 trending) | `concepts/arr-run-rate-fraud.md` |
| Vitalik AI math | ⚠️ 未収録 (次 run 候補) | `entities/vitalik-buterin.md` 追記 or 数学頁 |
| 円環融資マップ | ✅ 本日収録 | `concepts/ai-infrastructure-circular-financing.md` (新節) |

## 本日の変更ファイル

- 新規: `wiki/concepts/cohere-transcribe-2.md`, raw 4 本 (`2026-12-08_cohere_transcribe-2-open-weight-asr.md` / `2026-12-08_fig-blue-vibecoding-in-the-field.md` / `2026-12-08_hn-discussion_nsa-ai-crypto-restrictions.md` / `2026-12-08_willfrancis-ai-circular-economy-map.md`)
- 追記: vibe-coding / ai-cryptographic-vulnerability-discovery / ai-infrastructure-circular-financing / matduggan-com
- 規約: `wiki/SCHEMA.md` Models 行に `speech-recognition` mint、`wiki/index.md` に 1 項目 + Concepts 数 +1、`wiki/log.md` エントリ追加
