---
title: "Diffusion Model Encoded in a Font File (Glyphs)"
type: concept
created: 2027-01-01
updated: 2027-01-01
tags: [diffusion, model-exfiltration, ai-supply-chain-security, model-supply-chain, steganography]
sources:
  - raw/articles/2027-01-01_glyphs-diffusion-model-inside-font.md
---

# Diffusion Model Encoded in a Font File (Glyphs)

**Glyphs** (by Max Bridgland, HN 58 pts, January 2027) is a proof-of-concept that embeds a functional image diffusion model inside a font file. The project demonstrates that ML model weights can be smuggled inside seemingly innocuous file formats — a font glyph outline is repurposed to carry neural network parameters.

## Mechanism

The core trick: TrueType/OpenType font files contain **glyf** (glyph) tables that define vector outlines per character. Glyphs overloads this structure:

1. **Weight encoding** — model parameters are quantized and written as glyph coordinate pairs (x, y) in the font's control points. A standard font's per-glyph coordinate array becomes the parameter storage.
2. **Font runtime** — a custom renderer reads the glyph tables, reconstructs the weight tensor, and runs the diffusion denoising loop.
3. **Stealth layer** — to any font viewer or OS font manager, the file renders as a normal (albeit unusual) typeface. No external ML runtime needed on disk.

## Why This Matters

- **Censorship circumvention**: A model inside a font file bypasses content filters that scan for model file formats (safetensors, .pt, GGUF). The file is indistinguishable from a decorative font to automated scanners.
- **Distribution**: Fonts are universally whitelisted — email attachments, OS font directories, web font CDNs — making them a stealthy delivery vector for small models.
- **Format abuse precedent**: Follows the tradition of polyglot files (files valid as two formats simultaneously) and steganographic formats (JPEGs containing executable code, PDFs with embedded scripts).
- **Educational**: Demonstrates how little a container format constrains its payload — a font parser only cares that coordinates parse as int16; it doesn't verify the values are visually meaningful.

## Limitations

- Model capacity is bounded by font file size practical limits (~a few MB for a reasonable character set), so only very small diffusion models fit.
- The custom renderer required is not a standard font engine — it's a purpose-built tool that "renders" images by running inference, not a universal font viewer.
- Does not evade a determined human reviewer who opens the file in a font editor and sees anomalous coordinate patterns.

## Related

- [[concepts/ai-supply-chain-security]] — Font-format packaging complicates model provenance verification.
- [[concepts/local-mixing-code-obfuscation]] — Related technique of hiding content in benign-looking containers.
- [[concepts/ai-image-generation]] — The image-generation landscape the smuggled model would serve.

## Sources

- [Glyphs — An image diffusion model inside a font](https://glyphs.maxbridgland.com/) — Max Bridgland, January 2027.
