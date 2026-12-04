# 「post-quantum」は「post-AI」に張り替えられた — 理論結果が運用指令になるまで9日間

**▶ 一言要約**: CIRGが「galactic（現実的な攻撃能力なし）」と評価した理論結果が、12/2 NSA即時移行指令→12/3 8社連名共同声明まで9日間で政策を動かし、Cloudflare CEO Princeは用語を「post-quantum (maybe more appropriately called post-AI)」に張り替えた。

## 事件の時系列（数値はすべてwikiページからverbatim）

| 日付 | イベント | HN pts |
|---|---|---|
| 11月下旬 | Anthropicの格子暗号結果が論文タイトルのハッシュ投稿経由で漏れる（Aaronson "Now It Can Be Told"） | ~558 |
| 11月下旬 | CIRG（Crypto Impact & Rapid Response Group）が独立評価を公表 | ~804 |
| 12/2 | NSAがML-KEM/ML-DSAへの**即時**移行を指令 | ~2,360（週間#1） |
| 12/2-3 | 8社連名共同声明（Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle）、Princeが引用拡散 | — |
| 同週 | WireGuard v2 PQハンドシェイク、OpenSSH PQCページ | ~851 / ~253 |

出典: [[concepts/anthropic-lattice-cryptography-result]]、[[concepts/nsa-post-quantum-migration-advisory]]、raw: `wiki/raw/articles/simonwillison.net--2026-dec-3-matthew-prince--1fbdff90.md`

## 核心: 「galactic」評価と政策反応の非対称

CIRG評価の技術的実体は小さい。漏れた論文タイトルは *Quasi-polynomial quantum algorithms for integral lattices and module lattices of small rank over power-of-two cyclotomic rings* — 多項式時間のブレイクですらなく、展開中のML-KEMパラメータへの実用攻撃でもない。HNの暗号専門家（`mswphd`, `EGreg`）は2025年の**HAWK実用攻撃**と対比し「galactic algorithm（定数が事実上攻撃を不可能にする理論結果）」と分類した。`snowl` の要約は辛辣だ: 「終着点は、誰も壊せないものの理論的ブレークスルー」。

それでも政策は動いた。理由は攻撃の強度ではなく**単一障害点の構造**にある:
- TLS のPQ鍵合意は事実上 X25519MLKEM768 のみ。古典暗号が X25519/P-256/P-384/P-521 の多様性を持つのに対し、ML-KEMが弱けば drop-in fallback が無い（CIRGの「多様な設計の標準化を追加せよ」提言の根拠）。
- harvest-and-decrypt-later が移行を急がせる動機。仮に格子が further results で弱けば、Google/Cloudflare/Amazon の X25519MLKEM768 移行判断自体の再検討が必要になる（`collinmanderson`。代替は NTRU/HQC。SSH には既に `sntrup761x25519-sha512` (RFC 9941, NTRU Prime) という格子多様化済みの系が存在する、と `adrian_b`)。
- 8社声明は CIRG 提言を業界レベルで operationalize した。署名者の顔ぶれ — frontier lab と TLS termination を支配する hyperscaler 3社が同一文書に初署名 — が研究声明より強い信号。

## 「post-AI」リレーベルが仕掛けるもの

Prince の発言: *"Yes, we were briefed on something. Yes, it's a big deal. No, we can't give you all the details yet. But it is urgent to move encrypted systems to post-quantum (maybe more appropriately called post-AI) standards."*

この張り替えには3つの含意がある:
1. **脅威モデルの融合**: 量子計算とAI能力が初めて大手CSP CEO公認で同値化された。CIRGが「理論的」と評価した直後に、実運用の会話がAI能力の語彙で進行する。
2. **ブリーフィング先行型の開示**: 「briefed したが詳細は言えない」は [[concepts/cryptographic-capability-concealment]] が記録するパターンそのもの — 公開成果物より先に能力知識がブリーフィングで流通する。Prince のブリーフィング対象が Anthropic 結果そのものかはどのソースも確立していない（wiki の confidence 表記: unresolved）。
3. **暗号の役割反転**: 通常 crypto は AI の安全な外部境界（秘密の保持）側だが、[[concepts/ai-cryptographic-vulnerability-discovery]] の zkao/CVE-2026-46669（9.5時間のAIスキャンが OpenVM の pairing サブフィールド検査漏れを発見）と本件で、crypto が AI に**検証される対象**になった。証明可能なコードでさえ AI 監査の下請けに転落しつつある。

一方、NSA/NIST のハイブリッド対立（NSAは classical+PQC 混合を推奨せず、NIST/ANSSI/BSIは推奨、NCSC/ASDはNSA寄り）という本質的な技術論争は、AI叙事詩の影でほぼ消費されていない。CNSA 2.0 の2033年古典要素禁止が事実上の調達政策になれば、PQCエコシステムはNSA/NIST線で分裂する。

## 一言でいうと

AI能力 Claims の社会実験としての教材価値が、技術的実体をはるかに上回った事例。タイトル・漏えい・拡散・政策反応まで全局面が wiki に残っている。
