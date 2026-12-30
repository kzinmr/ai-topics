# Blog Ingest Scan Report — 2026-12-30

- run_id: `20261230T100016Z`
- scanned: 25 new / listed: 20 / saved by script: 19 / recovered by agent: 0 / left unsaved: 1
- Note: `scan.blogs_scanned=0` is the known blogwatcher reporting quirk, not a failed scan.

## Saved (script, 19) — grouped by AI relevance

### High (triage priority)
| Blog | Title | Why |
|---|---|---|
| daringfireball.net | ★ Anthropic Removes Spyware Keylogger From Claude Desktop App (Mac+Windows) | Major Claude Desktop trust/safety incident; cross-refs the "Trust in Claude Is Eroding" LinkedIn beat in same batch |
| blog.redwoodresearch.org | My personal takes on METR's alignment assessment of Anthropic models | METR alignment/control report on Anthropic — safety eval coverage |
| Merge Blog | AI agent infrastructure: the 6 layers every agent needs | Agent infra taxonomy (runtime, model access, credentials, tools, policy, audit) |
| rakhim.exotext.com | Simple VM isolation for agents on macOS | Agent sandboxing/isolation practical writeup |
| daringfireball.net | Trust in Claude Is Eroding (LinkedIn) | Model-vendor trust sentiment beat; pairs with spyware story |
| simonwillison.net | Jarvis (OpenAI Skydive voice-control → Bambu Studio 3D print) | Voice-agent + computer-use demo beat |
| simonwillison.net | Quoting Amos Wenger | Agency/coding-by-hand quote; possible update to amos-wenger / agent-autonomy pages |

### Medium
| Blog | Title | Why |
|---|---|---|
| simonwillison.net | Datasette video advent calendar retrospective | Datasette/SW ecosystem retrospective |
| blog.jim-nielsen.com | LLM vs. MP3 Player | Conceptual framing of LLM interaction |
| garymarcus.substack.com | Is Scott Aaronson a "raging doofus"? | AI-debate coverage (Marcus vs Aaronson) |
| daringfireball.net | Follow-Up on Last Month's 1Password Breach (mjtsai) | Security supply-chain follow-up |
| matklad.github.io | A Brief History of Human Condition | Long essay; check for AI/automation angle before promoting |

### Low (raw-only, likely drop at triage)
- shkspr.mobi — Game Review: Split Fiction (game review)
- johndcook.com — Site updates (533-byte meta stub)
- krebsonsecurity.com — Happy 17th Birthday to KrebsOnSecurity.com (site anniversary)
- entropicthoughts.com — One-liner for percentile annotations (stats one-liner)
- dfarq.homeip.net — What happened to Abit motherboards (retro hardware)
- daringfireball.net — You Can't Reorder StandBy Faces (Apple support doc link)
- daringfireball.net — There's no way to rearrange lock screens (iOS radar gripe)

## Left unsaved (1, by design)

- **NYT — "I Agree With This Part: 'Humans Are So Stupid'"** (Alexandr Wang / Meta leaked audio, via daringfireball) — direct curl returns HTTP 404 even with unlocked_article_code + browser UA. Paywalled NYT AND off-domain → leave unsaved; blog-triage archives it. Matches the unsaved-recovery decision tree (paywalled off-domain → don't force).

## Downstream handoff (blog-triage / blog-wiki-ingest)

Promotion candidates, in priority order:
1. `daringfireball.net--2026-12-anthropic-claude-spyware--311d1398.md` — update/create Claude Desktop trust-safety coverage; check `concepts/` for an existing Claude-desktop or Anthropic-trust page first (AGENTS.md: prefer existing pages).
2. `blog.redwoodresearch.org--p-my-personal-takes-on-metrs-alignment--4eb42c37.md` — likely belongs on the existing METR/Anthropic alignment page (see `concepts/anthropic-agent-team-scaling-evidence.md` neighbors); do NOT create a duplicate METR page.
3. `merge.dev--blog-ai-agent-infrastructure--ba034cc5.md` — 6-layer agent infra taxonomy; consider a concept page update (agent-infrastructure) rather than a vendor page.
4. `rakhim.exotext.com--simple-vm-isolation-for-agents-on-macos--2195da18.md` — sandboxing; check agent-sandboxing / vm-isolation concepts before new page.
5. Simon Willison beats (Jarvis / Amos Wenger quote / advent retrospective) — fold into `entities/simon-willison.md` / `entities/datasette.md`, no new pages for short beats.

Checkpoint `latest.json` and archive unchanged (no agent recovery this run; saved=19, unsaved=1).
