# asm-llm-qwen3: Qwen3-0.6B in pure x86-64 assembly as an HF Container Image

- Source: https://huggingface.co/containers/davanstrien/asm-llm-qwen3
- Bucket (build script + README): https://huggingface.co/buckets/davanstrien/gists/tree/asm-llm-jobs-image-2026-11-26
- Shared by: Daniel van Strien (@vanstriendaniel) on X, 2026-11-26
- Tweet: "The image (binary + weights, public): ... The script that builds it in a Job and pushes it to the Hub: ..."
- Fetched: 2026-11-29

---

## Container image

```
Containers: davanstrien / asm-llm-qwen3
Tags: 2  xet
Digest: 79a8c253c5d3 (last pushed 4 days ago at fetch time)
Architecture: linux/amd64
Total size: 638-639 MB (xet deduplication)

docker pull cr.hf.co/davanstrien/asm-llm-qwen3:latest
```

## Bucket README (`davanstrien/gists/asm-llm-jobs-image-2026-11-26`)

Files: `README.md` (1.27 kB), `build-asm-llm-image.sh` (3.66 kB), 77 files, 282 kB total.

> `alesha-pro/llm.asm` is Qwen3-0.6B inference in pure x86-64 assembly. Its Linux build is a
> 14.7 KB static binary. `build-asm-llm-image.sh` builds that binary inside a Hugging Face Job,
> exports the weights (614 MiB), and pushes a container image to the Hub registry (`cr.hf.co`)
> with `crane`. No Docker daemon is needed. The image is busybox plus one layer with the binary
> and the weights.
>
> Run the image as a Job:
>
> ```
> hf jobs run --flavor cpu-upgrade -- timeout 5m cr.hf.co/davanstrien/asm-llm-qwen3:latest \
>   sh -c 'asm-llm -m /models/qwen3-0.6b-q8_0.asmbin -p "your prompt" -n 128 -t $CPU_CORES'
> ```
>
> Notes (2026-11-26): Jobs have no KVM, so this is the Linux build, not the repo's bare-metal OS.
> Decode speed at 8 threads on `cpu-upgrade` was 40 to 68 tok/s in most runs and 5 tok/s in one.
> It depends on the host. The binary defaults to 32 threads. Pass `-t $CPU_CORES`, or the Job's CPU
> quota throttles it. Jobs can only pull public `cr.hf.co` images. Container Images are in private
> beta. Built from commit `48feccbf`. Code is MIT, weights are Apache-2.0 (Qwen/Qwen3-0.6B).

## Context / significance

- Upstream project `alesha-pro/llm.asm` — LLM inference written from scratch in x86-64 assembly,
  shipping a ~15 KB static binary (Qwen3-0.6B, Q8_0 weights bundled as `.asmbin`).
- Demonstrates the full HF "Container Images" registry (`cr.hf.co`, private beta at the time) as a
  build-and-serve loop that runs entirely on Jobs: build inside a Job → `crane` push → `hf jobs run`
  the same image. No Docker daemon, no CI runner, no local toolchain.
- The image is deliberately minimal: busybox base + a single layer containing the static binary and
  the quantized weights.
- Daniel's notes capture three real operational constraints of Jobs-as-a-build-environment:
  no KVM (so bare-metal builds are out), noisy-host decode variance, and thread-count vs CPU quota
  throttling.

## See also

- [[entities/daniel-van-strien]]
- [[entities/hugging-face]]
- [[concepts/model-quantization]] — the bundled `q8_0` weights
- raw/articles/2026-10-02_huggingface.co_jobs-training.md — HF Jobs docs (uv scripts / Docker images)
