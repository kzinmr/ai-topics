---
title: "AI Image Generation"
type: concept
aliases:
  - ai-image-generation
  - text-to-image
  - image-synthesis
created: 2026-04-25
updated: 2026-11-29
tags:
  - concept
  - image-generation
  - model
  - multimodal
  - code-driven-imagery
status: complete
sources:
  - raw/articles/minimaxir.com--2025-11-nano-banana-prompts--a1691cff.md
  - raw/articles/simonwillison.net--2026-nov-28-code-driven-ai-illustrations--a1b87781.md
  - url: "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana"
    title: "The Ultimate Nano Banana Prompting Guide (Google Cloud)"
  - url: "https://arxiv.org/abs/2204.06125"
    title: "Imagen: Photorealistic Text-to-Image Diffusion Models (Google, 2022)"
  - url: "https://stability.ai/"
    title: "Stable Diffusion — Stability AI"
---

# AI Image Generation

**AI Image Generation** is an AI technology that generates images from natural language text descriptions. Based on diffusion models, GANs (Generative Adversarial Networks), autoregressive models, and others, it has developed rapidly since 2022.

## Major Architectures

### Diffusion Models
Current mainstream approach. Learns to progressively restore images from noise:
- **Stable Diffusion**: Open-source de facto standard (Stability AI)
- **DALL-E 3**: OpenAI's latest image generation model
- **Imagen**: Google's high-quality text-to-image model
- **Midjourney**: Most popular in the creative industry
- **Nano Banana 2**: Google/Gemini 3's latest model (inference + web search integration)

### GAN (Generative Adversarial Networks)
Training through competition between generator and discriminator:
- StyleGAN series (NVIDIA)
- Mainly used for face generation and style transfer

### Autoregressive Models
- Parti (Google): Transformer-based
- DALL-E 1/2: VQ-VAE + Transformer
- **Nano Banana** (Gemini 2.5 Flash Image, 2025): Google's autoregressive image model (1,290 tokens/image); Gemini 2.5 Flash-derived text encoder gives exceptional prompt adherence (Markdown rule lists, JSON character descriptions, buzzword composition control — see [[entities/minimaxir-com]] for Max Woolf's Nov 2025 prompt-engineering analysis)

## Feature Comparison (2026)

| Feature | Stable Diffusion | DALL-E 3 | Midjourney | Nano Banana 2 |
|------|----------------|----------|-----------|--------------|
| Open Source | ✅ | ❌ | ❌ | ❌ |
| Local Execution | ✅ (GPU required) | ❌ | ❌ | ❌ |
| Character Consistency | ⚠️ Partial | ✅ | ✅ | ✅ |
| Text Rendering | ⚠️ Weak | ✅ | ✅ | ✅ (Pro) |
| Web Search Integration | ❌ | ❌ | ❌ | ✅ |
| Real-time Editing | ❌ | ⚠️ | ❌ | ✅ |
| Upscaling | Separate tool needed | Built-in | Built-in | 2K/4K support |

## Prompting Best Practices

### Structured Prompt Patterns
1. **Subject**: What to generate ("a woman in a red dress")
2. **Style**: Artistic direction ("oil painting style, Impressionist")
3. **Environment**: Background and lighting ("sunset, beach, warm light")
4. **Technical Specs**: Aspect ratio, quality keywords

### Negative Prompts
Specify elements you do NOT want generated:
```
Negative prompt: distorted hands, 6 fingers, deformed face, low quality, blurry
```

## Technical Challenges

| Challenge | Description | Countermeasure |
|------|------|------|
| **Hand/Finger Distortion** | Poor understanding of complex joint structures | Improved models, ControlNet |
| **Character Consistency** | Difficulty maintaining same character across images | IP-Adapter, LoRA |
| **Text Rendering** | Text in images becomes garbled | Specialized models, character recognition loss |
| **Copyright/Ethics** | Training data rights issues | SynthID watermarking, regulation |

## Code-Driven Images vs Dedicated Image Models (Simon Willison, Nov 2026)

Willison's **strongest argument for code-driven images over dedicated image models** — a frontier-model
capability claim rather than a tooling claim. Frontier text-output LLMs released in H2 2026 became good
enough at *visual reasoning* that you can get a useful (often aesthetically impressive) image by having
the model **write the image as code** instead of sampling pixels.

**Demonstration.** In AI Studio, `Gemini 4 Neon` produced a 1970s-style SVG poster promoting the Kakapo
recovery project from a single prompt, iterating through visible mistakes ("Make the kakapo a bit more
realistic, especially the face", "The text here doesn't fit the pill") and running Google searches to
fill in research facts, which Willison checked and found correct.

**Why code beats pixels for non-photoreal work:**

| Property | Dedicated image model (bitmap output) | Code-driven image |
|---|---|---|
| Editability | Re-prompt / annotate; whole image regenerates | Edit the SVG/HTML/script directly, or open in Inkscape/Illustrator/Boxy SVG |
| Layer control | Inherently **flat** — no per-element access | Every element addressable |
| Typography | Text drawn as shapes → no font consistency | Real font-based typography |
| Failure mode | Zoom-in glitches/artifacts | Deterministic output, reviewable source |

The mechanism generalizes past SVG: a model in a **coding-agent environment** can target *any* image
mechanism expressible as a file or script — generated image files, HTML/CSS, 2D canvas, Blender scripts,
WebGPU shaders, PDF. Willison ties this to the **vibe game development** explosion: Claude Opus 5.5,
GPT-6 Astra and Gemini 4 Neon produce good-enough game assets (3D models, textures, sprites) entirely by
writing code, which makes reuse/remixing "a case of the model writing even more code."

**Where bitmap models still win**: photorealism. Also notes a counter-innovation he'd missed —
**Ideogram 4.0** claims bounding-box layout control via structured JSON prompting, partially closing the
element-control gap.

**The Anthropic product-gap reversal (bitter-lesson framing).** Willison had predicted Anthropic was at a
"serious product gap" for lacking an image model while OpenAI and Google shipped ChatGPT Images / Nano
Banana (plus Veo/Omni and the now-sunset Sora) — material because "the business world still runs on
PowerPoint." His reversal: Claude now produces compelling presentations and website designs, and
**Claude Design** is a full design-system platform, all built around code-driven images. He reads it as
"another variant of the [[concepts/rich-suttons-bitter-lesson|bitter lesson]]": a specialist image model
looked necessary for design work, but general text-output LLMs kept getting capable enough to do visual
design by writing code.

Sources: [simonwillison.net](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) ·
`raw/articles/simonwillison.net--2026-nov-28-code-driven-ai-illustrations--a1b87781.md`

## Related Concepts

- [[concepts/nano-banana-2]] — Google's latest image generation model (successor to Nano Banana)
- [[entities/minimaxir-com]] — Max Woolf's Nano Banana prompt-engineering methodology (Nov 2025)
- [[concepts/reverse-engineering]] — Image generation model analysis
- [[concepts/inference/sglang]] — Inference optimization (also applied to image generation)
- [[concepts/rich-suttons-bitter-lesson]] — Willison's explicit frame for the code-driven-image reversal
- [[concepts/vibe-coding]] — vibe game development as the same code-driven-asset mechanism
- [[entities/simon-willison]] — author of the code-driven-images argument

## Sources

- [Google Cloud: Ultimate Nano Banana Prompting Guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)
- [Imagen: Photorealistic Text-to-Image Diffusion Models (arXiv)](https://arxiv.org/abs/2204.06125)
- [Stable Diffusion](https://stability.ai/)
