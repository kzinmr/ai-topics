---
title: "TRELLIS.3: A Unified 3D Generation Model for the Agent Era"
url: "https://microsoft.github.io/TRELLIS.3/"
fetched_at: "2027-01-02T12:05:00+00:00"
source: "Microsoft Research (github.io project page)"
type: article
date: 2027-01-02
sha256: 5cafce835f6e827257d9f7eceabfa7b0b4babec997b637ba0a10c68898b65baf
tags: [raw, article]
---

# TRELLIS.3: A Unified 3D Generation Model for the Agent Era

Source: https://microsoft.github.io/TRELLIS.3/ (HN 51148915, 818 pts / 253 comments, 2027-01-01)

## Project page (raw cache)

Composing 3D Workflows with Agents: An agent inspects the current geometry, decides what to change, and invokes TRELLIS.3 to generate or modify the selected region. Each result becomes the starting point for the next operation.

Flexible Conditioning Interface: Start with the same image. Add clay renders, close-ups, or other views to see how each changes the shape and surface details.

Composable 3D Operations: Change the target region and its conditions to edit local geometry, create standalone parts, or generate a whole object with the same model.

Method: TRELLIS.3 decouples model training from workflow design. The model learns to generate geometry within a specified region. At inference time, creators or agents can inspect each result before choosing where to work next, which references to use, and what to keep.

Unified Target-Domain Generation: Generating a whole shape, editing a region, refining details, and creating a separate part all reduce to one problem: generate geometry within a specified 3D region given a set of conditions.

We divide a 3D grid into blocks of 16^3 voxels each. The blocks selected for generation form the target domain Omega. Given this domain and the input conditions, the full sampling process G_theta produces the geometry field G_Omega within Omega:

    G_Omega = G_theta(Omega, C_sem, C_spat, C_geom)

Omega determines where the model can write. Three optional conditions describe what to generate (semantic references), how to align it in space (spatial cues), and which existing surfaces to continue (geometric context).

- Omega Target domain: full volume / surface shell / edit-or-part region / outpainting region. A 3D mask that can cover the full volume, follow a surface, isolate an edit or a part, or extend beyond the scene boundary.
- C_sem Semantic references: 3D-anchored patches, full or partial point clouds. Combine text with views and part crops. For "Generate the handle as a separate part," use several views of the cup, a 2D mask selecting the handle, and a close-up.
- C_spat Spatial cues: image features anchored in 3D and surface point clouds can guide alignment separately or together. The generated surface need not pass through every reference point.
- C_geom Geometric context: the model reads the neighbouring blocks and leaves the rest untouched. Context surrounds the target patch on the cup or follows a shared boundary across roof and walls.

Changing the domain and conditions lets the same model weights serve different tasks and scales. The model can draft a whole shape on a coarse grid, then refine only the blocks near its surface on a finer grid.

VAE-Free Explicit Geometry Modeling: Composing operations requires each step to read the previous result directly. TRELLIS.3 uses the same explicit surface displacement field for generated geometry and existing context. Each voxel stores the displacement from its center to the nearest surface. No inside-outside labels are needed, so the field can represent open surfaces and non-manifold geometry. TRELLIS.3 encodes each displacement as a four-dimensional vector on the unit sphere S^3 and applies flow matching directly to this field. On a fixed grid, only target blocks are updated; all other field values stay unchanged and can be reused without a VAE round trip.

Model Architecture: A 3.88B-parameter sparse Transformer processes noisy target blocks alongside clean geometric context. Separate branches supply semantic and spatial cues. Hierarchical packing reduces the number of tokens in the backbone, while local skip connections preserve fine detail for the decoder.

## HN discussion highlights (item 51148915, 818 pts / 253 comments)

[rustyhancock] So they've released the network topology but no pre-trained weight. Is this common? I'm not sure what use this is? Or is it mostly marketing for some endpoint that's coming out?

[lasajar] Microsoft usually releases TRELLIS weights, as they did with TRELLIS.2, but it is typically after a few weeks. They never really say why they have a delay, but apparently it is some kind of rule in their "Responsible AI" policy.

[bahmboo] I can also see the research team not wanting to wait forever for approval. They have better things to do. Publish it and that will at least add extra pressure. Microsoft Research is quite independent from main MS corporate, or it was when I was there.

[echelon] 2030 prediction: Everyone will be able to do Game Dev. Roblox and sandboxes and walled garden ecosystems won't be a thing anymore because anyone can do it with easy to use tools. Games will frequently exceed the scope and depth of GTA 6. Good games to trash/slop distribution will be the same power law curve we see with books, music, YouTube content.

[dagmx] In general you miss what draws people to content. 1. Everyone can already do gamedev — there's literally no barrier other than imagination; we've had software to do easy gamedev for years. 2. You're vastly underestimating the social and network value of Roblox. It's dominant because it's a social experience, not its tooling.

[OtomotO] But there is a barrier! People just prompt "Make me Minecraft with GTA 6 and the combat of Elden Ring" and out comes slop. And there is so incredibly much slop that the pearls are simply not worth digging for anymore.

[dagmx] This is a nice step up over the previous trellis models. Though I will note that their marketing now shows more multi-step iteration models as their final results rather than the one shot content. To be fair, localized refinement is a major feature now, but I wish they were more genuine up front about showing progressive results. It also doesn't make great mention of the resolution of the voxel grid for many of the results, nor the refinement time per resolution.

[amelius] Looks very repetitive. You'd say that with AI they'd be able to make every part of the image/model look fresh and interesting and different from the other parts. Or maybe not.
