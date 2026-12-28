# JSON Huang: an algorithm for parsing JSON on GPUs — chunkofcoal.com (Part 1)

Source: https://chunkofcoal.com/posts/gpu-json/
Author: chunkofcoal.com (author name unknown)
Published: December 27, 2026
HN: 579 points, Dec 27 2026
Fetched: 2026-12-28 (active-crawl)
Type: article (technical blog, series Part 1)
NOTE: raw scrape via active-crawl; content captured from page render. Full code samples not included here.

## Summary

Part 1 of a series ("maps, monoids, and prefix scans") showing how to parse JSON **entirely on the GPU** by
reducing the problem to a handful of parallel primitives, implemented in **pleasant**, a Rust library the
author built that "brings the ergonomics of Rust iterators to GPU programming."

## Core problem

Comma-counting in JSON is a *seemingly sequential* problem: two GPU threads looking at identical comma
bytes need different answers depending on whether the comma is inside a string — context that lives "before"
each position. The author quotes Raph Levien's framing of such problems ("humblingly parallel"; the author's
term: "blushingly parallel"). The series shows how to express the parse in terms of parallel primitives —
maps, monoids, prefix scans — where a prefix scan propagates in-string state across tokens so each thread can
decide locally.

## Series plan / editorial notes

- One post per stage of the algorithm, followed by posts on optimizations, profiling, and benchmarks vs
  **simdjson** (many reader requests for simdjson comparisons; author claims local results are "very
  promising" in both throughput and energy efficiency, not yet published).
- Uses `graph.profile()` to attribute GPU time per computation-graph stage.
- This entry is Part 1: algorithm outline + GPU programming background + first parallelizations.

## Analysis / wiki relevance

- Belongs to the GPU-systems renaissance around LLM infrastructure: applying SIMD/parallel-algorithm
  discipline (scan-based parsing, cf. simdjson's stage-1 SIMD state machine) to GPU throughput for data
  pipelines (LLM output is JSON-heavy: tool calls, structured outputs).
- HN interest (579 pts) driven by the educational exposition of prefix-scan reductions + skepticism about
  missing benchmarks vs simdjson (author: benchmarks deferred to later posts).
- Author's real identity not disclosed in the page — do not guess.

## Wiki gap assessment

FULL gap (no page on GPU JSON parsing / pleasant / this algorithmic pattern).
