---
title: "lambda/nemotron-decision-a10-kernels — Nemotron Decision inference kernels for NVIDIA A10"
source: "Hugging Face Hub (Lambda, code by Zach Mueller)"
url: "https://huggingface.co/lambda/nemotron-decision-a10-kernels"
scraped: "2026-12-15T22:40:00+00:00"
lastmod: "2026-12-15T00:00:00Z"
type: "model-card"
---

# lambda/nemotron-decision-a10-kernels

**Source**: [https://huggingface.co/lambda/nemotron-decision-a10-kernels](https://huggingface.co/lambda/nemotron-decision-a10-kernels)
**Tweet**: [@TheZachMueller](https://x.com/TheZachMueller), 2026-12-15 16:07 UTC — "First OSS in a bit. I was challenged to try and get the model down to as close to 100ms on an A10 as possible. Still some room to grow, but honestly some really good latency here off such an old hardware! The @huggingface kernels"

Tags on the Hub repo: `cuda`, `triton`, `vllm`, `int8`. Published under the **Lambda** org; the underlying source repo is `muellerzr/nemotron-decision-a10-kernels` (Mueller's GitHub handle). The Hub stores the package as a **private model-type repository** with an SM86 (A10) build.

## What it is

"Nemotron Decision inference kernels for NVIDIA A10. Three tensor operators are available through Hugging Face Kernels. For Nemotron Decision serving, the Docker adapter applies the study's load-time weight conversion and routes eligible layers and requests through the optimized paths. The standalone operators use synthetic or caller-provided tensors and need no checkpoint."

## The three operators

1. **`attend_last(q, k, v)`** — One BF16 query with 32 heads, eight KV heads, head dimension 128, and 1–14,037 keys. Apply RoPE to Q and K first; the query attends every supplied key. Output `[1, 32, 128]`.
2. **`scaled_mm(a, w, row_scales, column_scales, tile=0)`** — Row-major INT8 `A[M,K]`, column-major INT8 `W[K,N]`, contiguous FP32 scales per row and per output column; result is BF16. `K` multiple of 16, `N` multiple of 8. Tile IDs 0–3 select CUTLASS configurations.
3. **`rmsnorm_quantize(x, gamma, equalizer, residual=None, eps=1e-5)`** — Contiguous BF16 `X[M,4096]`, BF16 gamma and FP32 channel equalizer. Returns INT8 rows, FP32 row scales and the BF16 residual sum. With no residual, the third output aliases X.

## Usage

```python
python3 -m pip install 'kernels==0.19.1'
hf auth login
from kernels import get_local_kernel   # snapshot_download(repo, revision="v1", allow_patterns=["build/**"])
ops = get_local_kernel(Path(snapshot))
out = ops.attend_last(q, k, v)
```

Note from the card: the snapshot loader is required — direct resolution by repo ID with `get_kernel` requires the separate native Hub *kernel* repository type. For reproducible deployments, replace `v1` with a full Hub commit SHA. Tested runtime: PyTorch 2.14 + CUDA 13.0 (C++11 ABI), Triton 3.8, `libstdc++` with `GLIBCXX_3.4.32`; the pinned Dockerfile image provides this environment. `python3 smoke.py` runs synthetic checks (also supports `--local` for offline A10s).

## Serving path (Docker adapter)

- Dedicated **single A10**, Docker + NVIDIA Container Toolkit; the vendor image must be supplied from the user's own authorized installation (NVIDIA early-access model/container).
- Adapter pinned to NVIDIA's **Dec 4 vLLM build `27fe0d9d`** and the **`nemotron-3.5-decision-8b-nvfp4-ea3_v3.0`** checkpoint. The image build patches the installed vLLM sources locally; the checkpoint stays on the host. `MOMENTS` points at BF16 calibration statistics.
- `docker build --target serve -t a10-decision-serve:local .` → `serve.sh` → `GET /health` → `POST /v1/systemone` returns the native decision plus full label probabilities.

## The interesting technical move

> "The first 33 layers convert the checkpoint's mixed NVFP4/FP8 weights into calibrated **INT8** projections **at load time**. The adapter fuses residual addition, RMS normalization and activation quantization for selected projections. The last layer uses the vendor projections and a single-row attention readout when the runner can prove that only the trailing decision row is consumed. Other requests use the full final-layer path. The launcher retains the native bidirectional attention layout and piecewise CUDA Graph settings."

So the win is not a new model — it is a load-time dtype conversion (NVFP4/FP8 → calibrated INT8) plus operator fusion plus a speculative "only the last row matters" attention readout, on a 2021-vintage Ampere card that has no FP4 tensor cores.

## Notes / gaps

- The card links to the NVIDIA early-access checkpoint and container, which are not publicly downloadable — reproduce requires an authorized NVIDIA installation.
- "Close to 100ms" is Mueller's own framing in the tweet; the Hub card publishes no latency table in the scraped text, so the number is author-claimed.
