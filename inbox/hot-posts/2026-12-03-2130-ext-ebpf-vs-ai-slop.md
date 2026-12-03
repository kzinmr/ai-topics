# 検証可能なエージェントハーネスが、AI slop 論争の答えになるかもしれない (2026-12-03 night)

**▶ 一言要約**: ext はエージェント自身が書く実行ポリシーを Z3 でロード前に証明させる。9coding タスクで Opus 14/27→22/27 を同一コスト、Qwen3.5-9B の有効ポリシー生成率 12.5%→97.8%。

## 前提: slop 論争の袋小路

[[concepts/ai-slop|AI slop]] 論争は3ヶ月間同じ場所を回っている。geohot の「agents は統計的模倣にすぎない、world model が要る」、Ronacher の「Pi の GitHub に 90日で3,145 issues、2,504 auto-closed、PR マージ率 <10%」、Goedecke の「workslop は生産コスト≒0・読解コスト全文の DoS 攻撃」。三者とも診断は鋭いが、処方箋は「eval loop を generation ループに埋め込め」([[concepts/evaluation/eval-loops]]) の一点張りで、実装の難しさには誰も触れない。

理由は単純で、**生成側の改善は generation-side なので bad output を捕まえない**から。プロンプトを良くしても、コンテキストを足しても、壊れた出力は出てくる。

## 3ヶ月目の新データ: UT Austin ext

12/1 に HN 前面に出た UT Austin InfraAI/LDOS (Ron Yifeng Wang, Aditya Akella) の [[concepts/ext-ebpf-agent-harness|ext]] は、この袋小路を OS 歴史から解いた。論文の動機づけデータが明確だ:

- Haiku 5.5 を bash-only ハーネスで11タスク実行時、**単一の推論 effort レベルが「安くかつ信頼できる」ことがなかった**。最効率の effort に対し素朴に最大 effort は同タスクで最大 **5.9倍** のコスト。
- エージェントに自分のコンテキスト予算を見せると **「context anxiety」** が発火し、長時間タスク成功率が **92%→52%** に落ちる (harness-as-tools 方式の失敗)。
- Exo のようにエージェントにハーネスコードを書かせる exokernel 型は、bad policy が operator の財布を燃やすので成立しない。

ext の答え: mechanism/policy 分離を維持しつつ、エージェントが書くポリシーを **Z3 SMT solver がロード前に全入力に対して証明**する。550+ run でルール違反ゼロ。$0.30 予算を 6/6 run で厳守。Exo は同条件で 2/6 run 超過、 spending guard 7個全部が正しさテストに落ちた。

## 数字で見る効能

| 指標 | vanilla | ext | コスト比 |
|---|---|---|---|
| 200K窓 incident audit (Sonnet 4.6) | 0/204 | 199/204, 204/204 | — |
| マルチホップ research QA 完全成功率 | 33% | 53% | 0.92× |
| 9 coding tasks Opus | 14/27 | 22/27 | 同一 |
| 9 coding tasks Sonnet | 15/27 | 18/27 | 1.19× |
| Qwen3.5-9B 有効ポリシー生成率 | 12.5% | 97.8% (verifier を RL reward に) | — |

出典は全て一次 (著者評価、コード未公開)。`confidence: medium` として扱うべきだが、Exo ベースラインとの対比が数字として揃っているのが効く。

## 逆説的な含意: 検証こそが slop を殺す

ext の本質は「formal methods」ではなく、**検証の burden を operator から機械に移転**したことだと読む。

Ronacher が Pi で経験した「ユーザーが LLM で生成した issue を投げる → Pi が間違った root cause を信じて復調 → slop begets slop」は、エージェント側にも検証義務が無いから起きる。ext ではエージェントが書く compact / effort / budget ポリシーが operator の invariant を満たすことを Z3 がロード前に保証するので、**bad policy が operator に届かない構造**になる。[[concepts/agent-sandbox-patterns|Agent Sandbox Patterns]] (seccomp/gVisor) や [[concepts/shirudo-ebpf-shield-runtime|shirudo eBPF Shield Runtime]] (カーネルレベル containment) との違いはここで、sandbox は実行時隔離だが ext は**実行前証明**。

もう一点、[[concepts/wish-factory|Wish Factory]] や [[concepts/ai-control|AI Control]] で議論されてきた「self-modifying system を operator が信頼できるか」に、ext は一つの答えを出している: **verifier が accept/reject 判定する限り、自己改善を許してよい**。Qwen3.5-9B を verifier 判定で RL したとき有効ポリシー生成 12.5%→97.8%、実行結果で RL すると held-out QA 精度 80.9%→86.4% (コスト同水準)。**「自己改善」と「安全性」は相反しないと実証**した点が、night slot らしい逆張りとして一番効く。

## 冷徹な留保

- 一次情報だけでコード未公開。再現は 2026年末〜2027年初頭まで不可。
- 550 run "zero violations" は著者側の invariant 内での話。operator が書かなかった invariant の穴は残る。
- exokernel 型 Exo との比較は Exo の guard 7個全滅という強烈な数字だが、Exo 側が追試するまで片側証言。
- 「検証可能なハーネス」が slop 全般的な解決にはならない。ext はハーネス実行ポリシーの問題であって、[[entities/george-hotz|geohot]] の指摘する「コードが正しくない」問題には直接答えない。

## See also

- [[concepts/harness-engineering|Harness Engineering]]
- [[concepts/ai-slop|AI Slop]] — geohot / Ronacher / Goedecke / Nielsen の4批
- [[concepts/evaluation/eval-loops|Eval Loops]] — 検証 burden を移転するもう一つの形
- [[concepts/ai-control|AI Control]] — 自己改善 + 制約の信頼問題
- [[concepts/shirudo-ebpf-shield-runtime|shirudo eBPF Shield Runtime]] — eBPF を containment に使う対照例
- [[entities/pi|Pi]] — slop が集積している実在ハーネス

Source: raw `wiki/raw/articles/2026-12-03_ext-ebpf-agent-harness.md` / UT Austin InfraAI blog https://ut-infraai.github.io/2026-12-01/agent-harnesses-need-their-ebpf/
