# 📊 Hermes トレンドレポート — 2026-12-29 (12:00 UTC)

## スキャン概要

| 項目 | 値 |
|---|---|
| blog-ingest 新規記事 | 25 件検出 / 13 件保存（OpenAI Cookbook 系が中心、AI 関連の実質 take は 2 件で blog-triage 済み） |
| newsletter | 2 件（Lenny's How I AI: Microsoft AI coworkers + Loom — 07:40 の newsletter-wiki-ingest で収録済み） |
| HN 前面＋キーワード＋ポイントスイープ | front_page 24 件 / keyword 36 件 / points>100 スイープ 33 件 |
| 本日新規 wiki ページ | 5 |
| 既存ページ加筆 | 4 |

週末から一転して月曜は **Anthropic の信頼性クラスタ**が全面を占拠。加えて **Ansible Galaxy レジストリ侵害**という、AI 以外の重要供給チェーン事件が同日に重なった。

---

## リードストーリー（Newsjacking スコア順）

### 1. Ansible Galaxy 公式レジストリが zero-day で侵害される — 12/7 以降のダウンロードは検証必須（NJ 5/5）

セキュリティ企業 Lava が 12/26、**Ansible Galaxy（Red Hat 公式の collections/roles レジストリ）が zero-day により本番基盤ごと侵害された**と公開。Galaxy は現在もオフラインで、**12/7 以降にレジストリから（ミラー/キャッシュ経由も含め）取得したものはすべて整合性検証が必要**。Lava は「攻撃者の活動速度から AI ツール使用の可能性が疑われる」と記述。

- HN 593p/162c: https://news.ycombinator.com/item?id=51090466
- 一次: https://lava.security/blog/ansible-galaxy-compromise
- 影響面: bare-metal プロビジョニング、firmware/BMC、スイッチ/ルータ/ファイアウォール、ストレージ、GPU クラスタ — データセンター自動化の既定レイヤーそのもの。
- スレッド反論（重要）: [Palomides]「AI は新しい攻撃カテゴリを生んだのではなく、機関銃の発明のように攻撃/防御の均衡を Volume でシフトしただけ」。[Betelbuddy]「フォレンジック報告を見る限り、これは agents により mass 化された旧来脆弱性に過ぎない。企業の沈黙は投資不足の隠蔽に AI を口実として使っている」。
- **AI 帰属は未確定**。事実（日付・オフライン状態・12/7 起点）は Red Hat と Ansible Community の公的確認で medium-high、AI 帰属は低信頼として分離収録。

→ 新規: `concepts/ansible-galaxy-registry-compromise`

### 2. Anthropic、Claude Desktop の「詐欺対策テスト」を公式に認め除去（NJ 5/5）

前日の trojan telemetry 暴露を受けた **Anthropic 公式 Help Center** が 12/29 公開。テストは Free/Pro/Max/Ultra の **10% 未満**で実施、Team/Enterprise は対象外、「チャット、ドキュメント、入力内容は一切読んでいない」、収集データは削除済みみ、無効化コードも最新版で除去。動機は**_bulk_ 偽アカウント作成と BAN ユーザー・非提供地域への再販**。

- 公式: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude — HN 766p/563c: https://news.ycombinator.com/item?id=51097445
- **Umber-Finch-check**（自分のマシンで device check が走ったかを検査する第三者ツール）が HN 998p: https://news.ycombinator.com/item?id=51093851
- スレッド核心: [skeaker]「keylogger、暗号化バイナリ、silent・no-opt-out の自動更新配布だ。Google ですらここまで悪質なのは出していない」。[GaryBluto]「会話を覗かない、他のマシン情報を取るだけ、という trojan の防衛は大胆すぎる」。
- 論点のすれ違いが要点: ベンダーは**プライバシー**質問に答え、HN は**クライアント完全性**（自己ユーザーに対して難読化＋opt-out 無し＋自動更新配布）を問題にしている。
- 実務影響: ** remediation = 更新**。更新を固定/遅延している組織は module 入り版を動かし続ける。しかもテスト対象外だったのは管理された Team/Enterprise で、そこはそもそも同意が問われていない。

→ 新規: `concepts/claude-desktop-fraud-prevention-device-test` ／ 加筆: `concepts/claude-desktop-telemetry-module`

### 3. DeClaude — 抗議運動が「運用インフラ」に成熟（NJ 4/5）

de-claude.net（"Time to DeClaude"）が HN **1,794p/428c**。dumpclaude.com が取り消し台帳だったのに対し、DeClaude は **provenance ラベル付き changelog フィード＋クライアント検査ツール（Developer checks）＋代替一覧＋check-in** を持つ常設型。

- https://news.ycombinator.com/item?id=51093837
- 各記事を `Official / Community` で分類し、要約が AI 補佐であることを明示 — 活動サイトとしては例外的な透明性。
- スレッド支配テーマは皮肉: [tufphan]「カラーパレットとデザインから Claude で作られた evidently」。[cliche]「Claude house style の匂いがきつい」。[sph]「著者自身も読んでいない vibe-coded パフォーマンスサイト」。
- 実質的な少数派は倫理でなく**データアクセス経済**: [mctaylor]「frontier model への数百万ドル契約＋ユーザーデータ学習は、個人と SME の革新を大企業が一歩先取りする構造」。
- 教訓: 反対運動が「投稿」から「保守を要するインフラ」に変わったことが新しい。同時に、**AI で作られた反 AI サイトは自己破壊的**という判定も明瞭に出た。

→ 新規: `concepts/declaude-community-tracker` ／ 加筆: `concepts/dumpclaude-cancel-claude-campaign`

### 4. 「Anthropic は研究者の仕事を使い、アカウントをBANした」— 1,994p（NJ 4/5、ただし主張レベル）

X の_long-form_投稿が研究者の未公開成果物の流用と、異議を唱えた研究者のアカウント BAN を主張。**1,994p/574c** で 12/28-29 の最大 AI ストーリー。X 一次はログイン必須で未取得のため、HN ツリー再構成として収録（confidence: low）。

- https://news.ycombinator.com/item?id=51086611
- スレッドは 12 月の信頼性崩壊全体の flashpoint として機能: 「法は他者を守るためにある」反復、C.S. Lewis 引用による「omnipotent moral busybodies」批判、[pier25]「法廷で何度でも嘘つきだと証明されてきた、これは露見した分だけだ」。
- wiki 的価値: 12 月の Anthropic 論争 3 件（ startup 停止／pretraining 遮断／研究者 BAN 疑い）はいずれも**フロンティアラボのアクセスとアカウントに対する一方的権力**という同一能力の現れ。
- 再調査ポイント: BAN が詐欺検知の誤検知か（12/29 の device test の名目と同一）意図的報復か — スレッドはこの 2 つを混同している。

→ 新規: `concepts/anthropic-researcher-account-ban-controversy`

### 5. SomebodyGPT — 「偽物 AI（nisemono AI）」という反転実験（NJ 4/5）

somebodygpt.com は**シフトに就いた見知らぬ人間が 60 秒で答える ChatGPT 風アプリ**。自前の表現は「最も人間らしい AI: より遅く、気分屋で、より頻繁に間違える」、そして「偽物、日本語で言えば nisemono AI」。392p/177c。

- https://news.ycombinator.com/item?id=51086663
- 問いが鋭い: 60 秒の他人の回答は、確信に満ちたハルシネーションと**インターフェース上区別できない**。AI への信頼がスタイルの問題だとすれば成立する実験。
- human-in-the-loop の反転: モデルが起草し人間が承認するのではなく、人間がモデルそのもので、"upgrade" はユーザーの交代制で供給される。
- 前例として 39C3 の GPTDash（Reverse-Turing-Test）、経済的前例として（今年閉鎖された）Amazon Mechanical Turk が挙がった。

→ 新規: `concepts/somebodygpt-nisemono-human-ai`

### 6. OpenUncensored — 検閲なしモデル専門の「OpenRouter」が前面に（NJ 3/5）

openuncensored.com が 408p/144c。「83 の uncensored モデルを 1 つの OpenAI 互換 API」で、サインアップ不要、`agents.md` でエージェント接続。**refusal 自体をルーティング次元としてベンチマーク**する（Non-refusal / agentic / drift を公開計測）。

- https://news.ycombinator.com/item?id=51097527
- 重要なのは自己申告の裏側: 首位 DeepSeek-RSI variant は overall 62.4、**Low drift 43**、ベンダー側で**agentic loop rate 20%**（Venice Uncensored 実測）と公表。長時間タスクの信頼性を犠牲にして「refusal なし」を売る構造が数字で可視化。
- 市場規模として「2026 年 9 月時点で Hugging Face 上の abliterated モデル 7,970 個」を引用。

→ 加筆: `concepts/uncensored-abliterated-model-hosting-economy`

### 7. FastAPI が MCP をネイティブサポート（FastMCP 搭載）（NJ 3/5）

既存の FastAPI アプリがそのまま MCP サーバーになる。path operation と Pydantic モデルがエージェント可視ツールになり、DI・認証・検証・OpenAPI を共用。

- https://fastapi.tiangolo.com/tutorial/mcp/ — HN 124p: https://news.ycombinator.com/item?id=51094636
- 効用: (a) 同一スキーマが Web リクエスト検証とツール入力スキーマを兼ね、structured output 契約とツールスキーマの乖離が消える。(b) エージェントは既に存在する層で MCP を使う、という普及の定石。(c) レート制限・API key・テナント分離が ASGI 層で解決済みみ = エージェント tool-call ガバナンスの正しい位置。
- Python エージェント tool サーバーの production default はこれで確定と判断。

→ 加筆: `concepts/fastapi`

---

## 📊 ウィクション推奨アクション

| トピック | NJ | ステータス | 対象ページ |
|---|---|---|---|
| Ansible Galaxy レジストリ侵害 | 5/5 | ✅ 済み（新規） | `concepts/ansible-galaxy-registry-compromise` |
| Claude Desktop 詐欺対策テスト公式除去 | 5/5 | ✅ 済み（新規） | `concepts/claude-desktop-fraud-prevention-device-test` |
| Claude Desktop trojan telemetry（続報） | 5/5 | ✅ 済み（加筆） | `concepts/claude-desktop-telemetry-module` |
| DeClaude アカウンタビリティ追跡 | 4/5 | ✅ 済み（新規） | `concepts/declaude-community-tracker` |
| Anthropic 研究者 BAN 疑惑 | 4/5 | ✅ 済み（新規・要追跡） | `concepts/anthropic-researcher-account-ban-controversy` |
| SomebodyGPT / nisemono AI | 4/5 | ✅ 済み（新規） | `concepts/somebodygpt-nisemono-human-ai` |
| OpenUncensored（uncensored ルーティング） | 3/5 | ✅ 済み（加筆） | `concepts/uncensored-abliterated-model-hosting-economy` |
| FastAPI + MCP | 3/5 | ✅ 済み（加筆） | `concepts/fastapi` |
| OpenSSH 10.7 リリース | 3/5 | ✅ 済み（他 job） | `concepts/nsa-pqc-*` 系に blog-ingest が収録済み |
| Linux man-pages 資金不足でメンテナンス停止 | 3/5 | ⚠️ 未収録 | 857p。OSS 維持財源の象徴事例。`concepts/open-source-sustainability` 系の追記候補 |
| Nvidia、世界 EUV 能力の 6-9% を消費（Epoch AI） | 3/5 | ⚠️ 未収録 | 435p。`concepts/compute-scaling-bottlenecks` の EUV 節が 12/28 に更新済みだが、本データポイントの反映は未確認 |
| FastAPI 以外の小物（Stem Fission / DeFormer 等の Meta 製音声分離） | 2/5 | ⚠️ 低優先 | 124p/53p。music source separation 収録ページがあれば追記候補 |
| 2027 年に public domain 入りする作品 | 2/5 | ⚠️ 低優先 | 493p。著作権/学習データの文脈で `concepts/copyright` 系の参考資料 |

## 注目すべき論点（今回 wiki 化しなかったが高シグナル）

- **「AI 攻撃」言説のインフレ**: Ansible Galaxy スレッドで [Betelbuddy] が指摘した通り、ベンダーが攻撃者の速度根拠で AI 帰属を打ち上げ、防御側投資不足の言い訳に使われるパターンが定型化しつつある。今後のセキュリティ報告では**事実と帰属の分離評価**を既定動作にしたい。
- **詐欺対策とプライバシーの構造衝突**: Anthropic の device test は「bulk 偽アカウント + 再販」という実際に存在する濫用への対処として筋が通る。反発した技術者が異議を唱えたのは attestation 技術そのものではなく、**未開示・検分不能・自己削除・ベンダー自身の自動更新で強制される**attestation だった。開示＋opt-out があれば騒動にはなっていない。
- **反対運動のインフラ化**: dumpclaude → DeClaude の 9 日間で、抗議は台帳から changelog 集約＋検証ツール＋代替一覧を備えた常設機構へ進化した。この種の圧力はニュースサイクル間の減衰を受けず、離脱を個別の私的行為から数えられる公的行為に変える。

## 注意事項

- 本日 12:00 時点で、blog-wiki-ingest（07:50 / 10:00 run）・newsletter-wiki-ingest（07:40）・active-crawl（11:00）・hot-post が同日分を収録済み。上記「✅ 済み（他 job）」はそれらとの重複作成を避けた結果。
- `anthropic-researcher-account-ban-controversy` と `somebodygpt-nisemono-human-ai` は confidence: low（一次未取得／自己申告のみ）。引用時は必ず HN ツリー由来である旨を明示すること。
- HN item ID はいずれも `hn_algolia_supplement.py` の `hn :` 行から転記。
