---
title: "Ash Vardanyan"
type: entity
created: 2026-05-27
updated: 2026-11-30
tags:
  - person
  - simd-optimization
  - search
  - open-source
  - infrastructure
aliases:
  - ashvardanian
  - Ash Vardanyan
  - Unum
sources:
  - https://ashvardanian.com/
  - https://github.com/ashvardanian
  - https://ashvardanian.com/posts/numkong/
  - https://ashvardanian.com/posts/stringwars-on-gpus/
  - https://ashvardanian.com/posts/search-utf8/
  - https://ashvardanian.com/posts/javascript-ai-vector-search/
  - https://ashvardanian.com/posts/apple-m1/
  - https://ashvardanian.com/posts/simd-set-intersections-sve2-avx512/
  - https://ashvardanian.com/posts/parsing-json-with-allocators-cpp/
  - raw/articles/ashvardanian.com--posts-simd-set-intersections-sve2-avx512--529f4680.md
  - raw/articles/ashvardanian.com--posts-parsing-json-with-allocators-cpp--80b0c3c1.md
  - raw/articles/ashvardanian.com--posts-worlds-smallest-big-tech--a890070f.md
---

# Ash Vardanyan

**Ash Vardanyan** (handle: `ashvardanian`) is an open-source developer and performance engineering specialist focused on SIMD-optimized kernels, vector search, and mixed-precision numerics. Creator of the **NumKong** (formerly SimSIMD), **StringZilla**, and **USearch** libraries, he works on making high-performance computing accessible across 7+ programming languages and multiple hardware architectures.

## Overview

Ash Vardanyan leads the **Unum** organization's open-source performance libraries. His work spans CPU-level SIMD optimization, GPU acceleration, and cross-language bindings for compute-intensive operations. Key technical contributions include:

- **NumKong** (formerly SimSIMD) — ~2,000 SIMD kernels for mixed-precision numerics across 7 languages (C99, C++23, Rust, Swift, JavaScript, Go, Python), supporting RISC-V Vector, Intel AMX, Arm SME, WebAssembly SIMD
- **StringZilla** — SIMD-optimized string processing, now extended to GPU (CUDA) with 500+ GigaCUPS of edit-distance calculations
- **USearch** — vector search engine leveraging NumKong for distance calculations and OpenMP for job scheduling
- **Fused MaxSim for ColBERT** — GPU-free late interaction scoring implementation for neural IR

His work is notable for targeting both server hardware (Xeon4 Sapphire Rapids with AMX) and consumer devices (Apple M4 with SME), with an emphasis on numerical precision as well as raw throughput.

## Key Projects

### NumKong (2026)
Rebranded from SimSIMD, NumKong is one of the largest collections of SIMD-optimized numeric kernels online (~200,000 lines of code, 2,000 kernels). It provides:

- **Mixed Precision Support**: From Float118 (double-double, ~106-bit mantissa) down to Float4 (E2M1), including native Int4/UInt4 dot products via nibble algebra
- **Multi-Architecture Coverage**: RISC-V Vector Extensions (RVV 1.0), Intel AMX (8×1KB tile registers), Arm SME (Scalable Matrix Extensions on M4+), WebAssembly Relaxed SIMD
- **ColBERT MaxSim Acceleration**: GPU-free late interaction scoring via SIMD — `maxsim_packed_f32` and `maxsim_packed_bf16` kernels. Achieves 3.3× speedup over NumPy on Xeon4 (428 vs 129 gso/s) with 4× less memory via fused epilogue (no intermediate score matrix materialization)
- **Geospatial Kernels**: Haversine & Vincenty implementations 5,300× faster than GeoPy
- **Mesh Alignment**: Kabsch & Umeyama algorithms 200× faster than BioPython
- **Ozaki Scheme for Float64 GEMMs**: Achieved via Float32 tile hardware (Intel AMX)
- **Neumaier & Dot2**: Higher-than-BLAS precision accumulation
- **Block-Scaling Rejection**: NumKong explicitly rejects MXFP4/NVFP4 block-scaled formats for dot product primitives — "dequantize first, then process" to preserve element independence

**Fused Epilogue Design**: Traditional ColBERT MaxSim materializes the full `N_query × N_doc` score matrix before reduction. NumKong's fused approach tiles data through registers, progressively reducing to a scalar — eliminating megabytes of intermediate memory. The same pattern applies to bilinear forms (`aᵀ × C × b`) without materializing the intermediate vector.

**Performance on Intel Xeon4 (single-threaded):**
| Input | NumPy+OpenBLAS | PyTorch+MKL | NumKong |
|-------|---------------|-------------|---------|
| Float64 | 65.5 gso/s, 1e-15 err | 68.2 gso/s, 1e-15 err | 8.6 gso/s, 1e-16 err |
| Float32 | 140 gso/s, 9e-7 err | 145 gso/s, 1e-6 err | 37.7 gso/s, 4e-7 err |
| BFloat16 | — | 851 gso/s, 1.8% err | 458 gso/s, 3.6% err |
| Int8 | 0.4 gso/s, overflow | 50 gso/s, overflow | 1,279 gso/s, 0% err |

Notably, NumKong prioritizes numerical precision over raw throughput — NumKong's Int8 achieves 0% error vs overflow in OpenBLAS/PyTorch, and Float64 achieves lower error (1e-16) despite lower throughput.

### SimSIMD v5.3 — SVE2 Set Intersections (May 2026)

"5x Faster Set Intersections: SVE2, AVX-512, & NEON" documents SimSIMD v5.3's set-intersection kernels for sorted arrays of unique `u16`/`u32` values — a core operation in databases and search engines (document/token ID intersections, sparse-vector similarity). SimSIMD was one of the first libraries to support Arm SVE and now leads on **SVE2**, using the `MATCH` instruction (lane-granularity for 16-bit lanes, applied repeatedly across the vector via `svext_u16`) and `HISTCNT`, benchmarked against Intel's `VP2INTERSECT` (AVX-512) and the binary-search-based Galloping baseline.

- **Headline result**: up to 5× faster set intersections vs serial baselines; the `u16` SVE2 variant is always at least as fast as NEON, while `u32` is mixed — faster on dense overlaps, up to ~50% slower on skewed 128×8192 cases
- **Benchmarks (u16 SVE2)**: small 128×128 arrays ≈ 5.6M intersections/s (~3.4× over serial 1.63M/s); large 1024×1024 ≈ 706K/s (~3.2× over serial 218K/s)
- **Hardware runway**: SVE2 already live on AWS Graviton 4 (Neoverse V2); upcoming on NVIDIA Grace Hopper, Microsoft Cobalt, and Google Axios — SVE's runtime-defined vector length means performance scales as registers widen
- **Use case**: set intersections added as a similarity metric for sparse vector representations (relevant to hybrid sparse-dense retrieval in USearch-style engines)

### StringZilla (2024–2026)
SIMD-optimized string processing library. v4 added CUDA GPU acceleration, delivering 500+ GigaCUPS of edit-distance calculations. Originally started as conference talk material in the late 2010s showcasing AVX-512 vectorization of non-data-parallel workloads.

**Unicode search stack (v4.3–v4.5, May 2026)** — "Full Unicode Search at 50× ICU Speed with AVX-512" documents StringZilla's case-insensitive search primitives, described by Ash as "the ugliest, but potentially most useful piece of open-source software" he wrote that year (UTF-8 is messy):

- **Tokenizing** (v4.3): splits text into lines or whitespace-separated tokens, handling 25 different whitespace characters and 9 newline variants — 10× faster than alternatives.
- **Case-folding** (v4.4): lowercases text handling all 1,400+ rules and edge cases of Unicode 17 locale-agnostic expansions — 10× faster than alternatives.
- **Case-insensitive substring search** (v4.5): bypasses full case-folding for both European and Asian languages — 20–150× faster than alternatives, or up to 20,000× faster vs PCRE2 with the case-insensitive flag.
- **Headline result**: fold & scan pipeline throughput 5–15 GB/s vs ICU's ~100–300 MB/s on already-folded text — a ~50× improvement. Tokenizing/case-folding target >10 GB/s (30+ GB/s for cached data); the 5 GB/s target matches a single NVMe SSD read or per-core RAM throughput of modern many-core CPUs.
- **Correctness approach**: tested against a synthetic suite generated on the fly from the latest Unicode specs (so updating for Unicode 18.0 is trivial) AND against ICU on real-world data. Contrasts with experimental vectorized text projects that limit to ASCII or ignore Unicode edge cases.
- **Benchmark baselines**: compares against ICU (including ICU4X, the Rust reimplementation by Mozilla/Google developers) and MemChr for tokenization/case-folding, and against PCRE2 regex for case-insensitive search.

### USearch
Vector search engine that uses NumKong for distance calculations and OpenMP for job scheduling. Supports bindings for NodeJS and other runtimes. Enables SIMD-accelerated ANN search on ARM Neoverse N2 (AWS Graviton3) with 10× performance boost over pure AVX2 baselines.

### Parsing JSON in C & C++: Singleton Tax (Jan 2025)

Essay on memory-allocator patterns in JSON parsing libraries, framed around the thesis that **"singletons are a significant code smell"** — the default global memory allocator being the most common singleton of all. Survey of popular C/C++ parsers: nlohmann/json (most popular, "Modern C++"), yyjson (most portable, pure C), simdjson (fastest on large inputs, SIMD — but no custom allocator support), RapidJSON (Tencent), and Glaze (Stephen Berry). For short JSON (config files, network packets), the bottleneck shifts from SIMD string parsing to state-machine logic and allocation overhead — motivating a **fixed-size on-stack 4 KB arena** (one page, sized to MTU-range packets) for DOM-style parsing with XSS scanning of payloads. The arena keeps just two monotonic counters (`total_allocated`/`total_reclaimed`) instead of free-list bookkeeping, resetting the buffer when reclaimed catches allocated. Consistent with the "No hidden allocations. No hidden threads." philosophy of his ForkUnion thread pool.

### The World's Smallest Big Tech Company (Nov 2026) — the U- engines as a coherent stack

Published November 2026 (announced on Unum's 11th anniversary). The post's spine is a slide Ash first showed investors during "miserable fundraising attempts" in 2022–2023, when he was already 7–8 years into building Unum — pairing Google's and Meta's engines against his own:

| Big Tech engine | Unum counterpart | Role |
|---|---|---|
| LevelDB / RocksDB (Google/Meta) | **UStore** | key-value storage engine |
| ScaNN / FAISS (Google/Meta) | **USearch** | vector / ANN search |
| gRPC / Thrift (Google/Meta) | **UCall** | RPC |
| — | **UForm** | (fourth engine, shipped alongside) |

**"The World's Smallest Big Tech Company"** started "as a joke, became an aspiration for me, and seemed completely delusional to everyone else." What makes the revisit substantive rather than aspirational, per Ash, is not only that his engines now **outperform theirs in many relevant workloads**, but that he gets to "architecturally reimagine them for a different era of computing" — his central critique of the ecosystem being that **"few people appreciate how much of the YC and broader Silicon Valley startup ecosystem is built on infrastructure open-sourced by Google and Meta, much of it designed around the hardware and workloads of the 2000s and 2010s."** This is the closest the page comes to a stated *market* thesis for his work: Big Tech's OSS infra was built to support their own products ("I get to build mine for people whose products I may not even be able to imagine yet").

**Release milestone (November 2026)**: he published release candidates on the main branches of all four engines — **UStore, USearch, UCall, UForm** — underpinned by four lower-level libraries: **NumKong, StringZilla, ForkUnion, SmashTable**. The stated architectural goal is to draw explicit boundaries: "where computational primitives end, where engines begin, and where higher-level solutions belong," delivered through **"bindings, one stable C ABI, four engines, and the four libraries beneath them."** The one-C-ABI-across-many-languages boundary is the same design bet documented on [[entities/forkunion]] and the NumKong page ("No hidden allocations. No hidden threads. You own the buffer, you own the threads.").

**Adoption metrics he cites**: his repositories have reached "modest ~17K GitHub stars" but "underpin a more substantial ~0.5M stars' worth of downstream open-source and run on hundreds of millions of devices worldwide."

**Independence as a design constraint.** For two years he reports being asked weekly whether he is ready to (re)incorporate, commercialize, or join one of the **NeoLabs**; he "turned down some extraordinary opportunities" after returning to basic financial stability. He frames the failure of his earlier **"Palantir-like company with a walled-garden approach"** as a lucky escape — "What a shame it would have been to keep all this beauty behind a paywall!" — making the open-source decision a deliberate rejection of the commercialization path his engine parity would have justified. His remaining horizon is explicit: "Unum turns 11 today! With at least 29 years of my original 40-year vision still ahead, I'm arguably just getting started." Intended downstream users he names: drug design, robot automation, personalized education, and "one day — change the way we approach policymaking."

Source: [[raw/articles/ashvardanian.com--posts-worlds-smallest-big-tech--a890070f.md]]

## Hardware Architecture Philosophy

Ash's work demonstrates a key convergence trend in hardware: **every major vendor is arriving at tiled mixed-precision multiply-accumulate** — just with different register files, predicate models, and memory hierarchies.

His comparison of Intel AMX vs Arm SME vs RISC-V RVV vs NVIDIA Tensor Cores shows that CPUs and GPUs are becoming increasingly similar in their approach to matrix operations. The key insight is that the CPU's role in modern data centers is shifting from pure compute to "connecting sub-systems and guaranteeing correctness" — making numerical precision a first-class concern alongside throughput.

**Arm SME on Apple M4** is particularly notable as the most efficient hardware for mixed-precision numerics among consumer chips — achieving 4,027 gso/s (4+ TOPS) on a single core for 4096³ dense matrix operations, nearly 10× the tiled GEMM-like NEON kernel for the same task. SME's composability makes it the "most convenient platform for advanced AI architectures, opening the door to fusing entire Transformer attention blocks — GEMM + SoftMax + GEMM — on Apple M4 and M5 without leaving streaming mode."

## ForkUnion: NUMA-Aware Thread Pooling

A recurring pain point in high-performance numeric computing is thread management — particularly on heterogeneous and NUMA architectures:

- **Apple M4**: 4 performance cores + 6 efficiency cores at different frequencies — equal thread splits leave fast cores idle
- **Intel 2-socket Xeon4**: NUMA nodes with vastly different memory latencies — cross-socket reads pay 2-3× latency
- **OpenBLAS**: Allocates per-thread buffers via `mmap` behind every GEMM — leading to 14 lock/unlock pairs per small multiply, deadlocks after `fork()`, and silently wrong results

Ash is building **ForkUnion** — a NUMA-aware fork-join thread pool with core pinning and heterogeneous QoS awareness. The design philosophy: "No hidden allocations. No hidden threads. You own the buffer, you own the threads."

Key design patterns:
- Each NUMA node gets a local copy of packed B, works on local A slices, writes to local C rows
- `nk_configure_thread()` flushes denormals to zero, requests AMX tile permission via `ARCH_REQ_XCOMP_PERM`, sets rounding mode
- No mutexes, no dynamic allocation on the hot path, no CAS primitives

## Writing Style

Ash's blog posts are deeply technical, combining:
- Detailed benchmark tables with specific hardware configurations
- Code-level instruction explanations (e.g., `_tile_dpbf16ps`, `svfmopa_za32_f16_m`)
- Cross-architecture comparisons with performance/accuracy tradeoffs
- Practical guidance for developers using the libraries in production
- Geopolitical context for hardware trends (RISC-V adoption driven by US-China tensions)

## Cross-References

- [[concepts/model-quantization]] — NumKong's mixed precision kernels complement LLM quantization at the CPU level
- [[concepts/colbert]] — Fused MaxSim implementation enables GPU-free late interaction scoring
- [[concepts/vector-search]] — USearch provides ANN search with SIMD acceleration
- [[concepts/simd-optimization]] — NumKong is the canonical implementation
- [[concepts/fused-kernels]] — NumKong's fused epilogue pattern for eliminating intermediate memory
- [[entities/unum]] — Organization behind the libraries
- [[entities/forkunion]] — NUMA-aware thread pool project

## Sources

- [ashvardanian.com — NumKong](https://ashvardanian.com/posts/numkong/) — SimSIMD rebrand, 2,000 SIMD kernels, multi-architecture coverage (Scraped 2026-05-05)
- [ashvardanian.com — StringZilla on GPUs](https://ashvardanian.com/posts/stringwars-on-gpus/) — CUDA extension, 500+ GigaCUPS
- [ashvardanian.com — JavaScript AI Vector Search](https://ashvardanian.com/posts/javascript-ai-vector-search/) — USearch NodeJS bindings, SimSIMD usage
- [ashvardanian.com — Apple M1](https://ashvardanian.com/posts/apple-m1/) — ARM optimization insights
- [GitHub: ashvardanian](https://github.com/ashvardanian)
