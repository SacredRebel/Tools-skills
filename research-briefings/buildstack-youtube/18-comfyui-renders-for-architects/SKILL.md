---
name: massing-to-ai-render-comfyui-kontext
description: Turn crude architectural massing or clay viewport exports (SketchUp, Blender, Bonsai BIM) into photorealistic styled renders using the FLUX.1 Kontext image-editing workflow in ComfyUI / Comfy Cloud — structure-preserving restyle for client pitches, style boards and product-scene staging. Extracted from architutors' "ComfyUI for Architects" (youtu.be/RAMs89SS6cM) with the settings the video never narrates, recovered and cross-verified.
---

# Massing → AI render with ComfyUI + FLUX.1 Kontext

## When to use this

- You have a **crude 3D massing, clay render or untextured viewport export** of a building/interior and need **photoreal, client-presentable imagery in minutes**, not a full material/lighting/render pipeline.
- You need **multiple style directions of the same design** (warm / dark luxe / minimal / Scandinavian) with the layout held constant — "pick your direction" boards.
- You are iterating early: the geometry is still fluid and investing hours in Blender texturing/lighting is premature.
- Not for: final hero imagery at print resolution without an upscale stage; product-truth imagery where exact product details must survive (Kontext restyles, it does not preserve fine product identity); anything requiring negative prompts or inpainting masks (different workflow).

## Prerequisites

- **Comfy Cloud** account (cloud.comfy.org — free tier at extraction time: 400 credits/month, Google sign-in, 10-min max workflow runtime) **or** local ComfyUI updated past 2025-06-26 (Kontext nodes are core).
- If local, the Kontext file set (verified canonical):
  - `models/diffusion_models/flux1-dev-kontext_fp8_scaled.safetensors`
  - `models/clip/clip_l.safetensors` + `t5xxl_fp8_e4m3fn_scaled.safetensors` (or `t5xxl_fp16.safetensors`)
  - `models/vae/ae.safetensors`
- Input image: a **viewport/clay export composed exactly as you want the render composed** — Kontext preserves layout, so the camera composition of the input IS the composition of every output.
- License awareness: dev weights are non-commercial; client-invoiced work needs a Black Forest Labs commercial license or the Kontext pro/max API. Fine for internal experimentation, material before you bill.

## Procedure

1. **Export the clay input.** In SketchUp/Blender/Bonsai: frame the camera, hide entourage, export a plain untextured grayscale screenshot/render of the massing or interior. Resolution anything ≥1024px on the long edge.
2. **Load the workflow.** Fastest correct path: in ComfyUI/Comfy Cloud use **Workflow → Browse Templates → Flux → Flux.1 Kontext Dev** — the official template is exactly the right graph. (The video hand-builds the identical graph node by node; hand-building teaches more but adds 15 minutes and several silent misclick risks.)
   If hand-building, the chain is: `Load Image → Image Resize (longer side) → Flux Kontext Image Scale → VAE Encode → Reference Latent`; `Load Diffusion Model (flux1-dev-kontext) → KSampler.model`; `DualCLIPLoader (clip_l + t5xxl) → CLIP Text Encode → Reference Latent → Flux Guidance → KSampler.positive`; `Conditioning Zero Out → KSampler.negative`; `Load VAE (ae.safetensors) → VAE Encode/Decode`; `KSampler → VAE Decode → Save Image`.
3. **Set the sampler** (recovered from the video's one legible frame + canonical Kontext guidance — they agree):
   - `steps: 20`
   - `cfg: 1.0` (Kontext is guidance-distilled — there is NO negative prompt branch; cfg 1.0 + ConditioningZeroOut is correct, not a mistake)
   - `sampler_name: euler`
   - `scheduler: simple`
   - `denoise: 1.00` (the image enters through the reference latent, not through noise blending — do not lower it the way you would in classic img2img)
   - `control_after_generate: randomize` while exploring; **pin a fixed seed** once a client picks a direction so revisions are incremental.
4. **Set Flux Guidance ≈ 2.5** (the Kontext consensus value; node default 3.5 is for plain Flux — the video never discloses its value).
5. **Write the prompt as an instruction, not keyword soup.** Verified Kontext prompting practice:
   - State the transformation + name what must stay: e.g. *"Transform this interior into a warm modern executive office with caramel leather chairs, walnut shelving, brass lighting and marble wall panels. Keep the exact same camera angle, furniture positions and room layout."*
   - One strong style per pass; iterate by editing the prompt, not the graph.
   - Style dials that worked in the demo's spirit: materials (leather/walnut/marble/brass), lighting mood (warm evening/bright daylight/twilight), design idiom (Scandinavian minimal, industrial chic, tropical resort — the instructor's spoken examples).
6. **Run, then iterate.** Expect seconds-to-minutes per render on cloud GPUs. Generate 2–4 style variants per input for a style board.
7. **Upscale if the output is for print/boards.** Kontext outputs land at Flux-native resolutions (~1.3 megapixels — the demo's output captioned ≈1300×750 despite a 2000px input resize). Add an upscale pass (clarity-upscaler or equivalent) for presentation boards; skip it for screen-share pitches.
8. **Optional — house style LoRA.** The demo loads an unnamed LoRA as "seasoning"; the canonical workflow needs none. The deliberate version: train a LoRA on your own past renders (fluxgym in the catalog) so every massing comes out in your office's signature aesthetic.

## Failure modes + fixes

- **Output ignores the input geometry / hallucinates a new room** → the reference chain is broken: check VAE Encode actually feeds Reference Latent, and Reference Latent sits between CLIP Text Encode and Flux Guidance. Also check denoise is 1.00 (counterintuitively, lowering it does NOT help — Kontext is not classic img2img).
- **Output is muddy, dark or low-detail** → steps too low or guidance too low: raise guidance toward 3–3.5 in small increments; check the input isn't tiny — Kontext Image Scale normalizes resolution but garbage-in still applies.
- **Wrong model loaded** → plain `flux1-dev` cannot do this. The diffusion model file must be a Kontext variant (`flux1-dev-kontext*`); symptom of the wrong model: the input image is ignored entirely.
- **Negative prompt box missing** → correct by design. Kontext at cfg 1.0 has no negative branch; ConditioningZeroOut is the placeholder. Don't rewire it.
- **"The render changed the layout when I only wanted new materials"** → prompt failed to name what stays. Add explicit preservation language ("keep the exact same positions, scale and layout"). Split compound edits into separate passes.
- **Every rerun looks different even with the same prompt** → `control_after_generate` is on randomize. Pin the seed.
- **Out of free-tier credits** → 400/month evaporates fast at iteration speed; either budget renders (batch variants deliberately), self-host on any 12GB+ GPU (GGUF quantizations exist for smaller cards), or move to the $20/mo tier.
- **Blurry at presentation size** → output is ~1.3MP; run the upscale stage, don't just resize.

## Mistakes to avoid (including the instructor's)

1. **Do not believe Flux Kontext Image Scale is an adherence dial.** The instructor teaches "higher values = strict architect, lower values = wild artist" — wrong; it only normalizes input resolution to a Flux-native size. Adherence lives in guidance + prompt preservation language.
2. **Do not treat this as text-to-image.** No empty-latent prompt-only generation here — the reference image is the point. If you don't have a massing/model yet, this is the wrong tool.
3. **Do not copy the demo's 2000px pre-resize expecting 2000px output.** The Kontext scale node re-normalizes downstream; output resolution is Flux-native regardless.
4. **Do not silently bill clients.** Non-commercial dev weights are a real boundary at invoicing time — license or API first.
5. **Do not hand-build when the template exists** unless teaching the graph is itself the goal: Workflow → Browse Templates → Flux → Flux.1 Kontext Dev is the same graph in one click, verified.
6. **Do not iterate infinitely without versioning.** Save each variant with its prompt + seed in the filename; client conversations will reference "the second one" weeks later.

## Evidence base

- Source video: architutors, "ComfyUI for Architects: Generate Renders in Minutes (Not Hours)", 2026-03-26, youtu.be/RAMs89SS6cM — forensic extraction in `index.html` beside this file.
- Cross-verified against: ComfyUI docs FLUX.1 Kontext Dev tutorial (docs.comfy.org), Black Forest Labs HF model card, comfy.org free-tier announcement (2026-03-02), independent Kontext guides converging on cfg 1 / ~20 steps / guidance ~2.5.
- Not verified from the video (honest gaps): the verbatim demo prompt, exact LoRA identity, Flux Guidance value used, exact output dimensions.
