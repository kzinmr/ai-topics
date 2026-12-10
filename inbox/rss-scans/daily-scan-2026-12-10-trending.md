# Trending Topics — 2026-12-10 (12:00 UTC)

> HN Algolia front-page + keyword scan (last 2 days) + active-crawl 11:00 引き合い.
> 今回 12:00 時点で既に朝のパイプライン(blog-triage / newsletter-wiki-ingest / daily-scan)が RSS 分を収録済み。本レポートは直近24時間の HN / Web トレンドに絞る。

## トップストーリー(New Jersey フィルタ適用)

| # | トピック | NJ | 点数 | Wiki |
|---|----------|----|------|------|
| 1 | **GPT-6.2 Astra & Sol** — OpenAI の 11/17 リリースがfront pageに再浮上(同一記事の再燃) | 4/5 | 1339p | ✅ 済み — entities/openai-astra.md |
| 2 | **Theta** — ニューラルネットの重みだけを学習データにした初の「ネットワーク基盤モデル」 | 5/5 | 561p | 🆗 新規収録 — concepts/theta-foundation-model-of-neural-networks.md |
| 3 | **Anthropic/Amodei LibGen torrent 承認** — 音楽 publishers 修正申立、CEO本人がtorrent承認を自白 | 4/5 | 1025p | ✅ 追記済み — entities/anthropic.md |
| 4 | **Safe AI Act**(Sara Jacobs 下院法案)— frontier AI への連邦監督を規定する108頁法案 | 4/5 | 356p | ✅ 追記済み — concepts/ai-regulation-2026.md |
| 5 | **Kimi K3.1 Pro ≒ Claude Mythos 5**(英AISI cyber range)— 初の当該水準に達した open-weight モデル | 4/5 | 425p | ✅ 済み — concepts/kimi-k3.md / open-weight-vs-closed-llm-gap.md |
| 6 | **Meta Universal Brain Model** — EEG/MEG/iEEG/fMRI/fNIRS 5機器を単一encoderで、113k時間事前学習 | 4/5 | 253p | 🆗 新規収録 — concepts/meta-universal-brain-model.md |
| 7 | **Anthropic の暗号解読研究禁止**(Usage Policy 改定 + Paul Grubbs 反論 essay) | 4/5 | 499p | ✅ 済み — concepts/cryptanalysis-research-restrictions.md |
| 8 | **FrontierHarness Eval v1.1** — モデルごとに「最適ハーネス」は何かを測る評価 | 3/5 | 418p | ✅ 済み — concepts/frontierharness-eval.md |

## 詳細

### 1. GPT-6.2 Astra & Sol (OpenAI, 1339p) — front page 再浮上
active-crawl(11:00)が拾った本日の1位だが、実体は11/17リリースの再燃(同一 openai.com/index URL)。価格 Astra $8/$40・Sol $2/$10、cached input $0.40/M。既に `entities/openai-astra.md` に収録済み(11/17時点)。新規ページは不要、report のみ言及。

### 2. Theta — 「ネットワークの基盤モデル」(Weight Space Labs, 561p) 🆗
Stable Diffusion が画素でなくVAE潜在空間で編集するように、**ニューラルネットの重みを直接 encode/decode する 3B の変分オートエンコーダ**。3.2M+ の HF モデルから5万件を選別し170B weight-token で事前学習。
- 埋め込み: nearest neighbor が同一ドメインに寄る確率 **94%**
- 再構成: 未見の ResNet-50 を2倍圧縮してImageNet top-1 **60.4% → 10 latent refine で67.4%**(元76.3%)
- latent 最適化: CIFAR-10 CNN を Adam 比 **2.8倍速い step数**で66%到達(未学習の能力)
HN は RSI楽観派(「parameter空間で動くNNこそ再帰的自己改善の本命」)と懐疑派(「CIFARの3.5%改善は地味、重み空間更新は監査不能」)に分断。[[concepts/weight-space-programming]](LLMが重みをテキストとして読む)の連続空間版という位置づけ。confidence: medium。

### 3. Amodei が LibGen torrent を承認していた (TorrentFreak, 1025p) — anthropic.md に追記
Umpg/Concord/ABKCO(音楽 publishers)の修正申立が、requests for admission で **Amodei本人が「Mann と LibGen を torrent で取得する話をし、取得を承認した」と認めた**と引用。11月に direct infringement 却下後の再構成で、$150,000/work × 714作品を請求。既に書籍作者側とは **$15億和解**済み。

### 4. Safe AI Act — 連邦 frontier AI 監督法案 (356p) — ai-regulation-2026.md に追記
Sara Jacobs(D-CA)の108頁法案。定義が NIST 系文言で異常に広く「ゲームのマッチメイキングまで捕まる」と HN で指摘。open-weight 開発者に計算量/資金閾値以上の責任を負わせる方向と読まれ、proprietary lab(Anthropic名指し)のロビー活動を疑う声。open-weight禁止は Bernstein v. US / Junger v. Daley(code as speech)で抵触との反論。

### 5. Kimi K3.1 Pro ≒ Claude Mythos 5 (英 AISI, 425p)
英 AI Security Institute の新 cyber range(Doing Life / DL Advanced / Zero Energy)で、open-weight の Kimi K3.1 Pro が閉源 frontier(Mythos 5)に**全 range で同等**。Doing Life を Kimi 3/10・Mythos 2/10 で完全攻略、いずれも最難 ZE は未達。**タスク拒否ゼロ・jailbreak不要**で3解決+1解決は計$42程度。open/closed の能力ギャップ(7月推定4〜7か月)が保たれたまま、open-weight側の絶対能力が上がったことを示す。既存ページ収録済み。

### 6. Meta Universal Brain Model (facebookresearch, 253p) 🆗
EEG/MEG/iEEG/fMRI/fNIRS の**5機器を単一 foundation model**で。機器ごとに input layer を持ち、113k時間の脳記録を「マスク信号再構成 + 刺激(text/speech/image/video)予測」で事前学習。NeuralBench(74タスク/60モデル)の**全機器で1位**、size/compute にスケール。MIT公開。confidence: medium(Meta own bench)。

### 7. Anthropic の暗号解読研究禁止 (499p / 229p) — 収録済み
12/8 の Claude Usage Policy 改定で「広く使われる暗号を破る新規手法の開発」利用を禁止。密着する Paul Grubbs(Univ. Michigan)反論 essay "Un cri de Cœur chiffré" が本日のHN上位。朝の `concepts/cryptanalysis-research-restrictions.md` に収録済み。

### 8. FrontierHarness Eval v1.1 (418p) — 収録済み
「どのモデルにはどのハーネスが最適か」を測る評価。`concepts/frontierharness-eval.md` に収録済み。

## その他(HN上位 / 参考)
- **Windows 11 が coding agent / 開発ツールの利用を実際に収集**(728p)— concepts/windows-coding-agent-telemetry.md に収録済み。
- **"Why are we taking AI executives seriously?"**(810p, Ask HN)と **Carmack の anti-AI 動機問い**(506p)— AI懐疑世論の2大スレッド。
- **OpenRouter "State of AI 2026"**(622p)— 年次レポート。
- **"intelligence explosion will happen in 2027"**(LW timelines 更新, 225p)。
- Reuters/Ipsos: 米国、Nvidia Huang CEO と AI に冷ややか(117p)。

## 収録サマリ
- 新規ページ: 2(theta-foundation-model-of-neural-networks, meta-universal-brain-model)
- 追記: 2(entities/anthropic の LibGen 節 / concepts/ai-regulation-2026 の Safe AI Act 節)
- 新規 raw: 4(weightspacelabs-theta, facebookresearch-universal-brain, torrentfreak-amodei-libgen-admission, hn-safe-ai-act)
- index Concepts 2479→2481、log 追記
