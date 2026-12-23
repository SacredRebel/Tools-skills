# Photorealistic worlds and environments: vocabulary, pipelines and evidence

For the owner and agents building **super realistic worlds, environments, interiors and architectural scenes** — stills, walkthroughs, cinematic video or interactive 3D. This is the realism layer on top of `workflows/world-building-3d-assets-and-characters.md` (which covers engines, characters and maps) and `workflows/architecture-ai-pipeline.md` (which covers the professional architecture rail system). Start routing at `routing/topics/web-3d-and-creative-coding.md` and `routing/topics/architecture-ai-pipeline.md`. Every tool named here is in `catalog/tools.json`; every technique claim is backed by owner-captured evidence briefings, linked below — read them for the frames and graded claims.

## Short answer

Photorealism is not a quality dial, it is **vocabulary plus physics**. Across all captured evidence the same formula repeats:

1. **Replace vague quality words with precise terms** — never "make it more realistic"; name styles, material pairs, light sources and render-physics terms (the full vocabulary is in section 2).
2. **Light is the realism lever** — named light sources, contact shadows, ambient occlusion, volumetrics. Geometry is usually the easy part.
3. **Material microdetail is the second lever** — displacement, texture layering, sheen/microfacet shading, one per surface.
4. **Atmosphere finishes it** — particles, haze, flow, bloom; the last 10% that reads as "cinematic".
5. **Verify visually at every step** — every working pipeline in the evidence renders checkpoints and compares, never generates blind.

Pick one of three production paths per project: **prompted image/video models** (fastest, least control), **code-driven 3D** (Blender/three.js — full control, reproducible), or **no-code platforms** (Vibe3D etc. — fast for the floor-plan-to-interior niche).

## 1 · The evidence base (read these first)

All in `research-briefings/`, self-contained HTML with embedded frames, transcripts and graded claims:

| Briefing | What it proves |
|---|---|
| [img_8225 — 21 interior prompt keywords](../research-briefings/social-reels-dec-2026/promptingatlas-photoreal-ai-interior-prompt-keywords-img_8225.html) | the interior realism vocabulary, keyword by keyword, with before/after frames |
| [img_8295 — 11 render-technique keywords](../research-briefings/social-reels-dec-2026/twentyaixyz-ai-jungle-cabin-11-keywords-img_8295.html) | displacement mapping, PCSS, GTAO, flow maps, volumetrics, bloom — what each does visually in a three.js scene |
| [img_8288 — floor plan → Blender → Seedance](../research-briefings/social-reels-dec-2026/nicksaraev-floorplan-to-3d-walkthrough-claude-blender-seedance-img_8288.html) | the full code pipeline: Claude writes headless Blender Python, per-room photoreal stills via a materials table, video via Higgsfield MCP; prompts visible verbatim |
| [asset-8025 — Claude+Seedance walkthrough](../research-briefings/captures-dec-2026/asset-8025-claude-seedance-floor-plan-walkthrough.html) | an earlier capture of the same pipeline pattern — consensus evidence |
| [img_8294 — Vibe3D no-code path](../research-briefings/social-reels-dec-2026/ebruozkan57-vibe3d-ai-designer-floor-plan-walkthrough-img_8294.html) | the commercial no-code equivalent: plan → 3D → walkthrough → cinematic video, with honest caveats about the fidelity jump |
| [photorealistic-architecture-prompts](../research-briefings/architecture/photorealistic-architecture-prompts-intellect-architects.html) | exterior/architecture prompt library |
| [nano-banana JSON prompting](../research-briefings/architecture/nano-banana-json-prompting-architecture-salmaan-mohamed.html) | structured JSON prompting for controlled, repeatable concept renders |
| [archviz-ai-prompt-02](../research-briefings/architecture/archviz-ai-prompt-02-desiredspace.html) and [ai-prompt-library-architects](../research-briefings/architecture/ai-prompt-library-architects-landspace-architecture.html) | further archviz prompt libraries — consensus on the same vocabulary principles |
| [img_8290 — SIA interactive sales app](../research-briefings/social-reels-dec-2026/siavashahmadi-sia-interactive-real-estate-sales-app-img_8290.html) | the target quality bar for interactive architectural visualization (Unreal Engine) |
| [architecture-ai full course](../research-briefings/architecture/ai-architecture-full-course-formas.html) | the consensus architect workflow: massing → AI concept renders → upscale → animate |

## 2 · The realism vocabulary (consolidated, verified)

The rule behind every briefing: drop quality adjectives, name precise things. Apply in build order — each layer adds a different kind of realism.

### 2a · Interior/architecture image prompts — the 21-keyword build order

| Layer | Keywords | Why it works |
|---|---|---|
| Style | Japandi, mid-century modern, biophilic design | style names carry material and lighting conventions |
| Paired materials | plaster with oak, travertine | specific pairs beat "wooden walls" |
| Architectural elements | fluted paneling, built-in shelving | depth and shadow structure on flat walls |
| Furnishing/dressing | sheer curtain, layered rugs, sectional sofa, texture layering (linen + velvet), olive tree | dressed rooms read as inhabited |
| Named lighting | filtered daylight, pendant light cluster, cove lighting | named sources create plausible shadows |
| Render physics | reflection probe, contact shadows, penumbra, area light, global illumination | unambiguous physically-based-light vocabulary — the strongest single lever |
| Material shading | displacement mapping, bouclé texture, sheen shader, microfacet shading | surface microdetail — "CGI flat" vs photographic |

Reference dictionary: `prompting-atlas` (catalog) — each term illustrated with example output.

### 2b · The 11 render-technique keywords (scene/environment upgrades)

1. **Displacement mapping** — flat surfaces become geometrically cracked/relieved
2. **Fractal trees** — recursive branching instead of lollipop trees
3. **Alpha masking** — foliage cut out of flat cards (leaves, ferns, vines)
4. **Procedural textures** — wood grain, bark, moss from code, not flat color
5. **Soft shadows (PCSS)** — contact-hardening shadows; objects ground themselves
6. **Ambient occlusion (GTAO)** — darkening where surfaces meet
7. **Planar reflection** — water/glossy surfaces mirror the scene
8. **Flow map** — ripples and foam follow a current direction
9. **Particle system** — mist, spray, dust motes
10. **Volumetric lighting** — light visible in the air (god rays, haze)
11. **Emissive + bloom** — light sources actually glow and bleed

### 2c · Prompt skeleton

```
[subject/space], [style], [material pair], [architectural element],
[furnishing + textile layering], [named light source + light quality],
[render-physics terms], [material-shading terms]
```

Working rules: style + material pair first (they constrain everything downstream); name the light, not the mood; one microdetail term per surface, never more; for structured repeatability use JSON prompting (see the nano-banana evidence).

## 3 · The production pipeline, stage by stage

### Stage 1 — Concept and reference frames
Generate styled concept frames with the vocabulary above. Tools: `magnific` (upscaling to presentation detail — the architects' consensus upscaler), `krea`, `higgsfield-ai` (hosted multi-model image/video suite, has an MCP for Claude), `zhongweili-nanobanana-mcp-server` and `youmind-openlab-awesome-nano-banana-pro-prompts` (Nano Banana-class concept rendering). Evidence: the formas course chain — massing screenshot → styled AI concepts → upscale → animate.

### Stage 2 — Environment geometry
- **Code path:** `blender` driven headless by an agent (the img_8288 pattern: Claude writes and runs bpy scripts — camera paths, materials tables, clay renders first) — MCP options `ahujasid-blender-mcp`, `blender-lab-mcp-server`, `nirholas-blender-mcp`. For web-native scenes: `mrdoob-three-js` with `pmndrs-react-three-fiber`, plus `impertio-studio-threejs-claude-skill-package` and `cloudai-x-threejs-skills` for agent skills.
- **Generated assets:** `tencent-hunyuan-hunyuan3d-2` (text/image to 3D with PBR — check licence), `alicevision-meshroom` or `nerfstudio-project-nerfstudio` for capturing real places, `playcanvas-supersplat` + `sparkjsdev-spark` to clean up and publish splats on the web.
- **Real terrain:** `usgs-3dep` free US lidar for actual sites; `maplibre-maplibre-gl-js`/`deck.gl` ecosystems for geospatial context.
- Cross-reference `workflows/world-building-3d-assets-and-characters.md` for terrain generators, dungeon/level tools and the full engine list — do not duplicate that layer here.

### Stage 3 — Materials and light
Apply the render-physics vocabulary inside the scene: displacement/procedural textures, PCSS-class soft shadows, ambient occlusion, planar reflections. In three.js these map to documented features (the img_8295 briefing links the exact three.js doc pages per technique). In Blender: material tables per room/surface (the img_8288 pattern) — define materials as data, not one-off clicks.

### Stage 4 — Atmosphere and motion
Volumetrics, particles, flow-mapped water, emissive+bloom, then motion: camera-path clay renders first, photoreal pass second. Video generation: `higgsfield-ai` (Seedance-class models via its MCP), `robonuggets-seedance-skill`, `liangdabiao-seedance2-storyboard-generator`, `youmind-openlab-awesome-seedance-2-prompts` for prompt patterns. Transitions/post: `github-gl-transitions-gl-transitions`. Audio finish: `github-xdarkzx-audacity-mcp` for agent-driven sound cleanup.

### Stage 5 — Interactive delivery
- **Web:** three.js/`pmndrs-react-three-fiber` scenes, `playcanvas-engine`/`playcanvas-editor`, splats via `sparkjsdev-spark`.
- **High-end archviz:** Unreal Engine with `scene-inlay` (interactive sales-app template — the img_8290 evidence shows the target quality), agent control via `chongdashu-unreal-mcp` or `natfii-unrealclaude`.
- **No-code interior niche:** `vibe3d` (floor plan → walkthrough → cinematic video; verified, freemium with paid floor-plan gating).
- **Architecture-production context:** `workflows/architecture-ai-pipeline.md` for the professional stages (BIM, estimation with `handoff-ai`/`bolster`/`buildxact`, drawing production with the `ai-atelier-playbook` decomposition).

### Stage 6 — Verification loop
Every working pipeline in the evidence shares this: render clay/draft first, compare visually against the target, then commit compute to the photoreal pass. Never generate blind. For generated video, check the fidelity jump honestly — the Vibe3D evidence shows interactive-3D and cinematic output can come from different render paths.

## 4 · Suggested stacks

- **Photoreal interior stills (fast):** prompt with the 21-keyword build order → `magnific` upscale → done. Evidence: img_8225 + formas chain.
- **Floor plan to cinematic walkthrough (control):** Claude + headless `blender` (materials table, camera path) → per-room photoreal stills → `higgsfield-ai` MCP video pass. Evidence: img_8288, asset-8025.
- **Floor plan to walkthrough (no code):** `vibe3d` end to end — verify the output fidelity before promising clients the cinematic look.
- **Real outdoor environments:** `usgs-3dep` terrain → Blender/three.js scene → the 11 render-technique keywords in build order → atmosphere pass last.
- **Interactive property experience:** `scene-inlay` on Unreal, or three.js + `playcanvas-supersplat` captures of the real space.

## Cautions

- The vocabulary is evidence-consensus, not magic: image models differ in how much they honor render-physics terms — test per model and keep what measurably helps.
- Many generation models and research repos are non-commercial or licence-mixed; read upstream before client work (Hunyuan3D, gaussian-splatting derivatives especially).
- Income/quality claims in source reels are graded inside each briefing — several are funnels; trust the technique, not the margins.
- Engine MCP servers can edit and run project code; work on copies under version control.
- If output is for real-estate clients, never present AI-rendered interiors as photographs of the physical property without disclosure.

## Agent hand-off prompt

```
Read https://tools-skills.vercel.app/ROUTER.md, then workflows/photorealistic-worlds-and-environments.md
in https://github.com/SacredRebel/Tools-skills (also read the linked evidence briefings img_8225, img_8295
and img_8288 in research-briefings/social-reels-dec-2026/ — they contain the full vocabularies and prompts).
I want to create [photoreal interior / environment / world / walkthrough] for [purpose]. Give me:
(1) a TOOL PLAN — one tool per stage (concept, geometry, materials/light, atmosphere/motion, delivery,
verification) with catalog id, licence, cost, fallback and a "Considered and rejected" line each;
(2) the exact prompt or scene vocabulary you will use, written in the build order from the workflow
(style, material pairs, elements, furnishing, named lighting, render physics, material shading);
(3) a verification plan — what draft/clay checkpoint you render before committing to the photoreal pass.
Make one small vertical slice first (one room or one terrain patch) and show it before expanding.
```
