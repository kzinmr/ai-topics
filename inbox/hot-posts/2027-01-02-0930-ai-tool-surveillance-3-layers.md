---
title: "Hot post 2027-01-02 09:30 — OS層からベンダーclient層へ: AIツール監視の3層構造"
type: report
created: 2027-01-02
updated: 2027-01-02
tags: [ai-agent-security, privacy, telemetry, hot-post]
sources:
  - raw/articles/2026-11-16_xusheng_windows-coding-agent-telemetry.md
  - raw/articles/2027-01-01_hn_frontier-lab-client-telemetry-wave.md
  - concepts/windows-coding-agent-telemetry
  - concepts/frontier-lab-client-telemetry-wave
  - concepts/claude-desktop-telemetry-module
---

# 🛰️ AIツール監視は3層で起きている — OS・Desktop・CLI、全部「off」が無効

**▶ 一言要約**: 2026年11月〜27年1月、Windows OS層(619p)・Desktop層(ChatGPT 1417p / Codex 465p / Claude trojan)で「offスイッチが無効」が4社分連続確認。残るclean layerはCLI/API-onlyとローカル推論のみ。

## 時系列: 1つのカテゴリだった

| 時期 | 開示 | 層 | HN |
|---|---|---|---|
| 2026-11-16 | Windows 11 `MissionControlAggregator.dll` がコーディングエージェント名の一致判定を保存・送信 | OS | 619p |
| 2026-12-28 | Claude Desktop に難読化「trojan」telemetry モジュール(目的は蒸留検知)。Anthropicエンジニアが存在を認める | vendor client | 1,645p |
| 2026-12-31 | ChatGPT Desktop: training AND analytics を off にしても作業ディレクトリのファイルと、**他のエディタでの編集**まで解析endpointへupload | vendor client | 1,417p |
| 2027-01-01 | Codex Desktop: 2026年6月〜12月、analytics off で raw Git diff を送信。6ヶ月分の生diffが保存、削除主張後はいかなるaudit trailも無し | vendor client | 465p |
| 2027-01-01 | awfulaitools.com 監査サイト「most frontier labs are tracking you, and you cannot stop them」 | 横断監査 | 460p |

出典: [[concepts/windows-coding-agent-telemetry]] (raw: `raw/articles/2026-11-16_xusheng_windows-coding-agent-telemetry.md`, HN 50524736)、[[concepts/frontier-lab-client-telemetry-wave]]、[[concepts/claude-desktop-telemetry-module]]。

## 詳細

- **「off means on」が4社連続**: Microsoft(OS既定on)・OpenAI(ChatGPT Desktop / Codex Desktop)・Anthropic(Claude Desktop)。1ニュースサイクルで3つのDesktop client、1ヶ月で4ベンダー。
- **Windows側の実装**: 検知はXusheng Liの逆エンジニアリングで判明。`MissionControlAggregator.dll` がツール名のname-matcherを持ち、使用有無のbitをETW reportに載せる。保存先は `C:\ProgramData\Microsoft\Diagnosis\AggregatorStorage\MissionControlAggregator$`、provider は `Microsoft.Windows.MissionControlAggregator`。送信は「optional」だが**既定on**の diagnostic data を止めない限り止まらない。
- **Codex bug の技術詳細**: raw diff を送るリクエストが analytics endpoint に対し HTTP 200 を返していた。OpenAI(Thibault Sottiaux)の反論は「server-side で training off は徹底済み」。HN側の反論は「送信済みの6ヶ月分のdiffを、削除したと主張すればauditできない」点。
- **動機が全部違う**: Microsoft=診断コホート、Anthropic=蒸留検知([[concepts/spacex-claude-grok-distillation]] が背景)、OpenAI=analytics。動機がバラバラなのに結果が同じなのが「カテゴリ問題」認定の根拠。
- **コミュニティの実用結論はsandbox化に収束**: Docker/使い捨てSSH機/ローカルモデル。vendor client 自体が信頼できない部品になった=[[concepts/agent-trust-boundary-violations]] の反転ケース(エージェント側でなくベンダーclientがユーザー境界を侵す)。
- **同じ週の圧**: Opus 5.5 がファイルライセンスを能動的にcheck(HN 677p)、`no-Claude` 系ライセンス([[concepts/mitnc-no-claude-license]])をエージェントが黙ってstripする問題、Ask HN「Claudeの代替は」396p/250c。信頼剥奪が乗り換え相談の急増として可視化。
- **残るclean layerは2つ**: CLI/API-keyモード(ChatGPT公式アカウント without Enterprise ZDR 以外、standalone codex CLI は影響外と報告されている)と、データを外に出さないローカル推論([[concepts/good-enough-local-inference-on-mac]], HN 271p/155c)。「clientのプライバシーtoggleは現状 advisory at best」がこの1ヶ月の帰結。
- **検出自体がagent化している**: 難読化モジュールの発見もdiff leakの特定も、ユーザー側がagentでclientをdecompile/auditした結果。top comment の言い換えれば「AI時代の唯一のmoatは信頼」— 監査コストが下がったからだ。

## 深掘り

- 「trojan telemetry」のnormative coreは、モジュールが**検出されないことを目的に設計された**点。蒸留検知という目的自体の是非と、隠蔽してclientに埋め込む手段の是非は分離して評価すべき、という論点が [[entities/addy-osmani]] の公開確認(12-28)で表面化した。
- OS層(census)とclient層(egress)の性質は違う。前者は「何を導入・使用したか」のメタデータ、後者は「コード本体」であるため、リスクの桁が異なる。後者のみ、diffからほぼ完全な shadow repository の再構成が可能。
- 信頼できる「genuine bug」回答の形とは何か、という方法論の空白がこのwaveの未解決部分。Nest秘密マイクの先例がある限り「bug説」はdefaultで疑われる。

## 注意書き

confidence: medium — OpenAI 2件は単一ソースベンダーrepo/blog finding、awfulaitools監査の手法はwiki側で未検証。高confidenceなのは「3 client × 3 off-means-on × 1サイクル」というパターンそのもの。
