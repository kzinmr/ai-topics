---
title: "VLSI 2026 Foundry Roadmap (TSMC A16, Intel 18A-P, Samsung SF2P)"
type: concept
created: 2026-12-10
updated: 2026-12-10
tags: [hardware, ai-hardware, chip-design, semianalysis, infrastructure]
sources:
  - raw/articles/2026-12-10_semianalysis_vlsi2026-tsmc-a16-intel-18a-p-samsung-sf2p.md
  - https://newsletter.semianalysis.com/p/vlsi2026
related:
  - "[[entities/semianalysis]]"
  - "[[concepts/nvidia-blackwell-architecture]]"
  - "[[concepts/compute-scaling-bottlenecks]]"
---

# VLSI 2026 Foundry Roadmap (TSMC A16, Intel 18A-P, Samsung SF2P)

SemiAnalysis's report from VLSI 2026 (the most prescient semiconductor conference, per the authors), covering the updates all three leading-edge logic foundries presented for their Gate-All-Around (GAA) nanosheet platforms, plus memory, interconnect, and lithography roadmap papers. The defining theme: now that TSMC, Intel, and Samsung have all moved production nodes onto GAA nanosheets, **VLSI 2026 was about half-node derivatives rather than new transistor architectures** — with backside power delivery (BSPD) as the main differentiator.

## The three foundry GAA half-nodes

| Foundry | Node | Backside power approach | Key claims |
|---|---|---|---|
| TSMC | **A16** (first "angstrom-class" node, volume production Q4 2026) | Super Power Rail (SPR) — direct backside contacts (DBC) across logic and SRAM; skipped indirect PowerVia-style scheme | vs N2P: 8–10% higher freq iso-voltage, 20% lower power iso-speed, 8–10% lower area iso-speed (Arm Cortex-A715 sub-block simulation); Vmin −70 mV (~10% speed at iso-voltage), −10% chip area |
| Intel | **18A-P** | Keeps indirect PowerVia as baseline; adds an additional backside source contact on highest-performance transistors | Shared learnings from shipping backside power on Panther Lake |
| Samsung | **SF2P** | Entirely frontside power — relies on channel mobility, strain, MOL/BEOL R/C optimization, Hyper Cells | Shared DTCO (design-technology co-optimization) plans for future nodes |

### TSMC A16 / Super Power Rail details

- Fabrication: oxide-bond a carrier wafer onto an N2P wafer, flip, thin bulk silicon to **<0.1 µm**, intentionally keeping a thin silicon mesa layer for lateral heat spreading; bonding-layer thickness tuned so heat dissipates through both frontside and backside.
- Backside direct contacts (VB) patterned directly to transistor sources; backside metal stack BM0–BM4 with 3D metal-insulator-metal (MIM) capacitors between BM4 and the Cu RDL.
- VB resistance cut **>70%** via contact interface engineering, higher dopant activation, material tuning (critical for low-Vdd gains).
- All transistor IV curves and the six Vt flavors remain matched to N2P (simplifies design/IP porting); no cell-area penalty for VB; no flip-chip packaging degradation from dual-sided networks.
- 3D backside MIM capacitors: **1010 nF/mm²** total vs 505 nF/mm² planar on N2P (decoupling, Vdroop control).
- Consequence of <0.1 µm body: vertical BJTs and standard diodes ineffective → PIN diodes for high-speed ESD, BEOL resistors for thermal sensing, CMOS bandgap references.

## Transistor & device roadmap papers

- **Intel 45 nm gate-pitch Si (110) CFET** (T5.2) — complementary FET progress on silicon channel.
- **TSMC 2×2 multi-Vt monolithic CFET** (TFS2.1).
- **imec double-flip sequential CFET** (T15.4).
- **Stanford/TSMC self-aligned nanosheet CNFET** (T15.2) — carbon nanotube FET.
- **imec/TSMC/ASML 300 mm 2D TMD integration** (T1.3) — beyond-silicon channel materials.
- **Samsung SF2Z dynamic area borrowing** (T2.2).

## Interconnects & lithography

- **Intel ≤22 nm subtractive Ru airgap interconnects** (T6.4) — post-copper direction.
- **Samsung & IBM topological conductors** (T6.1, T6.2).
- **imec High-NA EUV stitching at 24 nm pitch** (T10.1).
- **IBM full-stack High-NA EUV GAA CMOS** (T10.2).
- **ASML/imec/Lam sub-20 nm pitch High-NA & dry MOR** (T10.3).

## Memory

- **IBM staggered NanoStack 3D SRAM** (TFS2.5).
- **Kioxia 1000L-class multi-stacked NAND (MSA-CBA)** (T1.4, TFS1.5).
- **Samsung >1000L cell multi-bonding (CMB)** (TFS1.3).
- **SK Hynix 4F² vertical-channel DRAM** (T8.5) — 3D DRAM prototype direction.
- **SK Hynix HBM4 packaging & warpage** (TFS1.2).

## Photonics & I/O

- **Intel 16×50G microring DWDM optical transceiver** (C20.1).
- **Marvell & Ciena 224G PAM-4 SerDes** (C25.1, JFS5.2, C25.4).

## Why this matters for AI infrastructure

A16's backside-power gains (power/area/speed at matched design IP) land just as AI accelerator demand strains power budgets at the leading edge; TSMC explicitly markets SPR "for AI and HPC applications." The memory papers (1000-layer NAND, 4F²/3D DRAM, 3D SRAM, HBM4 warpage) address the memory wall that dominates inference economics, while High-NA EUV stitching and post-copper interconnects determine whether trailing-edge node economics and wafer-level integration can keep pace.

## Related

- [[entities/semianalysis]] — publisher; prior VLSI coverage: Intel 18A details, DRAM 4F2 vs 3D, China's FlipFET (VLSI 2025 report, Jul 2025)
- [[concepts/nvidia-blackwell-architecture]]
- [[concepts/compute-scaling-bottlenecks]]
- [[concepts/kv-cache-memory-wall]] — the inference-side memory wall (KV cache bandwidth) that the 3D DRAM / 1000L NAND / 3D SRAM papers respond to
- [[concepts/openai-jalapeno-inference-chip]] — custom inference silicon as a node-selection consumer
