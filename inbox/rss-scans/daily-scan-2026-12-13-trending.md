# Trending Topics Report — 2026-12-13 (12:00 UTC)

> 収集元: HN Algolia（front_page 2日分 + AI系キーワード検索 + points>100 総ざらい 24件）、blogwatcher RSS（17記事 / 18記事 raw 保存、朝の blog-ingest が完了済み）、ニュースレター（uid=996 beehiiv、全20リンク Cloudflare 403 で未取得）
> 本日の方針: 朝の sibling ジョブ（active-crawl 11:00 / blog-ingest / newsletter-triage）が既に主要テーマを収録済み。本レポートは **新規2ページ作成 + 既存5ページ追記** に絞り、既収録項目はリンクのみで重複作成しない。

---

## 📌 本日追加したウィキ内容

### 新規ページ（2件）

**1. UVB-76「AI がロシアの末日ラジオを解読」— AI見出しスロープの教科書ケース** (NJ 5/5)

100toolkit.com の Erik Markus Kannike による投稿が HN front page に登場（item 50869673）。見出しは「AI has cracked Russia's doomsday radio」。実際の手法は公開資料の組合せにすぎない。

- 1986年のソ連軍無線教範（signal 送信書式）+ ロシア各自治体の民事防衛訓練合図表（法令データベースで公開検索可能）+ 無線愛好家が記録した 3,759通のログ
- Vyshny Volochek 2018年の訓練計画書の合図配置が UVB-76 の送信と同一書式。同じ開始合図と同じ数字が Yamal 2013 / Chuvashia 2015 / 閉鎖都市 Aleksandrovsk 2015 の命令書にも出現
- 訓練日は年に4回ほど水曜に集中し、通常 1〜4 通のところ **10〜34通** を配信。5通は末尾4桁が日付になり、1か月前→2週間前→3日前→前日→当日と固定モスクワ時刻でカウントダウン
- **反証可能な予測に成功**: 12月7日に次回訓練の予測を公示し、12月9日に 8通中 7通が 13分以内に到着

しかし記事本文自身が、各行の「意味」は recovery 不能だと明記している — 意味は封緘された紙のパケット側にあり、ログから復元できるのは「オペレーターが読む本の」書式と時刻表だけだ。HN スレはほぼ全会一致で枠組みを否定。`p1anecrazy`「記事を書いたのはAIだが、何を解読したというのか」、`ChuckMcM`「'Cracked' は強すぎる形容詞。'Collected known data into one post' だと売れない」、`yodon`、`Smoosh`（AIがやったのでなく誰かが計算資源を割り当てただけ）。

→ `concepts/uvb-76-ai-analysis-dec-2026.md`

**2. AI 所得格差論争 — Eduardo Porter（The Guardian）** (NJ 4/5)

Porter の論点は「AIが格差を生む」ではない（それは枯れた主張）。本質は **説明枠組みの転換**にある。1980〜2007年の格差拡大を説明した skill-biased technical change（Katz & Murphy、1990年代初頭）は、高学歴は得をし低学歴の定型業務が消える、という学歴軸の理論だった。Porter はこれを「米国の弱肉強食型資本主義への moral salve（良心的緩和剤）」だったと切る — 所得差を学歴＝努力の proxy に読み替えられたので、競争政策・金融規制・労働法を作り直す必要がなくなった。

AI はこの軸を外す。最も露出の高い職種は既に **高スキル・高賃金**（コンピュータサイエンス、放射線診断）であり、ロボティクスが工場床を埋める。だから帰結は学歴間の格差ではなく **労働対マシンの分配闘争**、つまり資本対労働の要素分配問題になる。引用数値: Gini 係数 0.347→0.417（1980〜2007）、CBO によれば上位1%の税引前所得シェア 9%→19%、下位80%は縮小。

HN 69pts の反応は経済学的論点にほぼ触れず、`nullc` のアクセス統制論（Anthropic に閉じさせなければ扁平化は防げる）、`freddealmeida` の doomer 常套句列（風車、電卓、コンピュータ、インターネット、AI の順に「格差を生む」と言われてきた）、暗号通貨分科会（`colonelspace` らが採用面で反論）に分裂。confidence: medium — 単一のオピニオン記事で、実測は引用数値のみ、AI固有の新計測はゼロ。

→ `concepts/ai-income-inequality-debate-dec-2026.md`

### 既存ページ追記（5件）

**3. Evolution Strategies（ES）LLM post-training — 保留していた反論が appendix で解消** (NJ 4/5)

既存ページが「compute parity を論文が議論していないのが懐疑派の主攻撃面」と書いていた件、HN スレ（item 50855968、223pts）で `yorwba` と `programd` が appendix を指摘して解消した。

- Appendix A.1: ES と RL 両 baseline で **sample evaluation 総数は同一**。ES の 1 sample は forward pass 1回
- Appendix A.8: ES は **2 FLOPs/sample、GRPO は 8 FLOPs** — 著者 accounting 上 ES の方がサンプルあたり安い

トップコメント `jerf` の「進化手法は計算資源を無駄に食う」という反射的反論は、報告された数値上は誤り。`oofbey` が正しく調停（実装が遅いだけで FLOPs は少ない、調整済み RL スタックに対する初期 POC としてフェア）。追加の論点: `djha-skin` は高次元では RL が局所解に嵌まらないので ES の古典的利得が単にコストになると指摘、`janalsncm` は本質軸は FLOPs ではなく **VRAM**（optimizer state を持たないため f16 推論が可能なら fine-tune 可能、最低 parallel perturbation 数は未探索）。`esafak`/`inshard`/`delaurentis` は ES+RL hybrid を提案、論文は未検証。→ confidence 修正: compute parity は medium-high、RL 優位は依然 low（第三者再現なし）。

→ `concepts/evolution-strategies-for-llm-post-training.md`

**4. OpenAI 数学 preprint race — 12月11日バッチ** (NJ 4/5)

`openai/math` リポジトリに 12/11 付で 2本追加、12/12 に HN へ同時到達。

- **abc 予想** — HN 50867875、**571pts / 527c**
- **Schanuel 予想** — HN 50869920、**120pts / 77c**

いずれも日付付き preprint ディレクトリ配下の PDF で、既存ページが記録した **verification gap がそのまま妥当**（査読なし、HN スレに Lean artifact の言及なし、独立形式化の発表なし）。対照として同じ時間帯に Drew Person の extended Riemann hypothesis 解説が front page に 385pts で乗っており、OpenAI ブランド数学タイトルが通常の数学解説より travel する度合い自体がデータ点。Alpoge の abc 予想 claim（12/8 follow-up）は未検証のまま、OpenAI 自身の abc preprint と突き合わせられていない。

→ `concepts/openai-math-preprint-race.md`

**5. RSI 外部批判 — 「mass delusion of RSI: hill climbing to local optima」** (NJ 3/5)

Kjavedr による投稿（item 50870210）は RSI 批判を safety でなく **最適化の枠組み**から行う — 再帰的改善は hill-climb であり、文献全体が「丘に頂上がない」と黙認している、という論点。HN スレは珍しく均衡が取れており、2026年12月時点の専門家の分岐位置の記録として価値がある。`kooi`（自動 ML research が「達成される」「指数暴走を起こす」の2段ベットの2段目が wishful thinking）、`SubiculumCode`（ハードウェア製造・設置能力が指数を常に律速する。特異点級でなくとも人類に危険な RSI は存在する）、`mrandish`（RSI が広すぎる、arXiv:2607.07663 が taxonomy）。反側 steelman: `thisisnotauser`（局所最大でも、その極大が我々より賢いかどうかが問題）、`benlivengood`（賢い原人が現れない論法はアナロジーとして不正）。→ この批判は観察済み結果（DeepMind が一部 compute をエージェントに委任、Horizon Labs、GPT-5.6 Sol 自己最適化）を何一つ反証しておらず、**extrapolation** を対象にしている。既存ページの discipline（観測済み harness 改善と指数外挿を別台帳に置く）を強化する材料として追記。

→ `concepts/recursive-self-improvement.md`

**6. AI slop ページ** — 「AI が X を解読した」見出し genre のケーススタディとして UVB-76 を追記。注目すべきは聴衆側の **較正の改善**: 2023年型と違い、誰も hype から引き剥がす必要がなく、トップレベルコメントが自発的に解体し、同じ局に関する10年分の過去 HN スレまで引用された。

→ `concepts/ai-slop.md` / `concepts/ai-labor-displacement.md`（Porter 追記）

---

## 📊 ウィクション推奨アクション（カバレッジ表）

| # | トピック | HN | 状態 | 対象ページ |
|---|---|---|---|---|
| 1 | GPT-6.3 Astra（AA 64 で Fable 5.2 に 1点差、タスク単価 $6.13 vs $26.54） | 1729p | ✅ 済み（active-crawl 11:00） | `concepts/openai/gpt-6-3-astra` |
| 2 | OpenAI 収益減速 / WSJ・Bloomberg 目標42%未達 | 180p / 27p | ✅ 済み（active-crawl） | `concepts/openai-revenue-stall-dec-2026` |
| 3 | Anthropic Model 7 12月リスク報告（misalignment「低いが上昇」、自動AI R&D「不確実」に） | 126p | ✅ 済み（active-crawl） | `concepts/anthropic-december-2026-risk-report-updates` |
| 4 | PostHog AI鍵329本漏洩（MCP バグ→SQLi→権限昇格、14日分の AI trace） | 184p | ✅ 済み（active-crawl） | `concepts/posthog-ai-key-theft-2026-12` |
| 5 | UVB-76「AI が解読」 | 53p | 🆢 本日作成 | `concepts/uvb-76-ai-analysis-dec-2026` |
| 6 | AI 所得格差（Porter / Guardian） | 69p | 🆢 本日作成 | `concepts/ai-income-inequality-debate-dec-2026` |
| 7 | Evolution Strategies at scale（arXiv 2509.24372） | 223p | ✅ 既存 + 本日 appendix 追記で解消 | `concepts/evolution-strategies-for-llm-post-training` |
| 8 | OpenAI abc 予想 / Schanuel 予想 preprint | 571p / 120p | ✅ 既存 race ページに本日追記 | `concepts/openai-math-preprint-race` |
| 9 | RSI mass delusion 批判 | 30p | ✅ 既存 RSI ページに本日追記 | `concepts/recursive-self-improvement` |
| 10 | Search smuggling（AIが自説を証明するよう検索をrigる） | 733p | ✅ 済み（12-12収録） | `concepts/search-smuggling` |
| 11 | TRACE Act / Dario Amodei 論争 | 2086p | ✅ 済み（12-12収録） | 12-12 log 参照 |
| 12 | Claude Kindle DRM 誤検知 self-shutdown | 519p | ✅ 済み（12-12収録） | `concepts/claude-ml-task-refusal-reports` |
| 13 | Seagate 翌年分 HDD 完売・値上げ継続（AI需要起因） | 217p | ⚠️ 未収録（AI固有機構が薄い、 commodity 記事） | — |
| 14 | S-Transistors グラフェン・トランジスタ試作歩留まり 99.86% | 99p | ⚠️ 未収録（trade press 単一ソース） | — |
| 15 | Memory safe C/C++（safe-c project、コンパイル時検査） | 196p | ⚠️ 未収録（AI隣接、次サイクル候補） | — |
| 16 | Nanocodec — エージェント15日稼働でビデオコーデック | 20p | ⚠️ 未収録（authorコメントのみ取得、点数過小） | — |

---

## 🗑 スキップ判定（理由付き）

- **Seagate HDD 完売**（217p）— AI データセンター需要の二次効果だが、記事に AI 固有の機構・数値がなく commodity 市況記事。`storage-economics` 側の案件として保留。
- **S-Transistors 歩留まり 99.86%**（99p）— quantumcomputingreport 単一ソース、査読・第三者確認なし。hardware 側なので現行スコープ外。
- **Home Assistant 2026.12.2 critical security update**（242p）、**MediaTek AP ドライバ WPA2/WPA3 認証バイパス**（357p）— 重要なセキュリティ案件だが非AI。
- **Safe-C（メモリ安全 C/C++、コンパイル時検査）**（196p）、**No Slop UI**（177p）、**QEMU is wasting your time**（175p）— AI隣接だが primary な LLM/エージェント要素が薄い。Safe-C は次サイクル候補。
- **Ask HN: favorite niche books / what are you optimistic about**（414p / 190p）— ノイズ。
- **re-used images in Alzheimer's papers**（559p）— 研究不正案件で AI でない。
- **AI が UVB-76 以外の numbers station**、**1.1T frontier model on $499 laptop**（Amazon Ergo、active-crawl 収録済み）、**TensorFlow 2.22**（同）、**Swiss Re / Waymo**（同）。
- **ニュースレター uid=996**（beehiiv、20リンク）— triage 10:10 UTC 時点で全リンク Cloudflare 403、本文未取得のためテーマ化不能。

---

## 📈 所見

1. **朝の sibling 収録率が非常に高い**。11:00 の active-crawl が HN search_by_date を回しており、本日 points>100 sweep で見えた AI系上位7テーマのうち5件を先に消化していた。12:00 実行の本ジョブの新規作成余地は実質2件で、残りは既存ページの **解像度を上げる追記**（ES の appendix、math race の日付バッチ、RSI の外部批判）に回すのが最も価値の高い使い方だった。
2. **「AIがXを成し遂げた」見出しに対する HN の免疫が付いた**。UVB-76 スレは2023年型と違い hype がそのまま乗らず、top-level で解体され、同テーマの10年分の過去スレまで引き出された。反復ケースとして `concepts/ai-slop` に記録。
3. **技術的主張の verification gap が依然として最大の空白**。OpenAI の abc/Schanuel は 571pts / 120pts を集めたが、HN スレに Lean artifact も独立形式化も出現していない。Alpoge 側の abc claim と突き合わせられていない点も含め、`concepts/openai-math-preprint-race` の「priority claim pending verification」台帳が唯一の durable な記録。
4. **ES 論文の反論が実は appendix に既にあった**という本日最も実務的な発見。abstract-only で confidence: medium に止めていた既存ページの caveat が、HN comment tree のマイニングだけで解消できた。abstract だけ拾う収録は compute parity 系 disputes を系統的に取りこぼす、という運用教訓。

---

*収集: HN Algolia（front_page 2日 / AIキーワード / points>100 sweep 24件）、blogwatcher RSS 17記事（朝の blog-ingest 済み）、ニュースレター1通（未取得）。*
*SCHEMA: `signal-processing` を1件 mint（Domain Concepts）。ghost wikilink 5件を commit 前に実ページへ張り替え。全 non-raw 編集ファイルの非ASCII検出ゼロ。*
