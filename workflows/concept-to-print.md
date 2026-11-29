# Workflow: concept image → vector print files → Printify / Printful

For agents. Goal: take a concept image, mockup or clothing-line screenshot and produce clean, layered vector artwork plus product mockups, then push it to Printify or Printful, spending as few tokens as possible.

Every tool below is in `catalog/tools.json` (search by name or repo). This page is a recommended composition built from each tool's published description. It has not been run end to end, so test each stage on one design before batching, and check each tool's license before commercial use.

## Principles that save time and tokens

1. Let tools do pixel work and keep the model for decisions. Do not redraw designs by hand in SVG code.
2. Trace, do not regenerate, when the design already exists. Generate (StarVector, OmniSVG, SVGDreamer) only when the concept is a rough idea.
3. Upscale before tracing. Tracers on small blurry images produce lumpy paths.
4. Reduce colors before tracing. Few flat colors give clean paths and cheaper print jobs.
5. Work on one design at a time and save each stage's output to disk so a failure never restarts the pipeline.
6. Check the result by rendering it back to PNG and comparing with the concept (resvg or svgexport), not by reading SVG code.

## Stages

### 1. Find and separate the designs in the concept image
Goal: one cutout per graphic, logo or text block.
- Segmentation: SAM 2 / SAM 3 (`facebookresearch/sam2`, `facebookresearch/sam3`), Grounded-SAM (`IDEA-Research/Grounded-Segment-Anything`), `luca-medeiros/lang-segment-anything` (name a part in words and get its mask), FastSAM (`CASIA-LMC-Lab/FastSAM`), `SysCV/sam-hq`.
- Background removal / matting: `ZhengPeng7/BiRefNet`, `imgly/background-removal-js`, `Bria-AI/RMBG-3.0`, `withoutbg/withoutbg-python`, `hustvl/Matte-Anything`, `naver-ai/ZIM`.
- Fonts in the concept: `JeffersonQin/YuzuMarker.FontDetection`.

### 2. Upscale to print resolution
Print files should be large (a common target is 4500 × 5400 px for apparel). Use Upscayl (`upscayl/upscayl`), Real-ESRGAN (`xinntao/Real-ESRGAN`, `xinntao/Real-ESRGAN-ncnn-vulkan`), waifu2x for flat art (`nagadomi/waifu2x`, `nihui/waifu2x-ncnn-vulkan`), Clarity (`philz1337x/clarity-upscaler`), or SwinIR (`JingyunLiang/SwinIR`).

### 3. Reduce colors (for flat art and screen-print style)
`leeoniya/RgbQuant.js`, `Achno/gowall` (palette extraction). One-ink halftone look: `yanliudesign/mono-color-skill`.

### 4. Vectorize
- Best first choice for color artwork: `visioncortex/vtracer`.
- Potrace family for single-color shapes and line art: `btk/vectorizer`, `kilobtye/potrace`, `iwsfg/node-potrace`, `flupke/pypotrace`, `autotrace/autotrace`.
- Browser tools and extras: `tomayac/SVGcode`, `goku-open/goku-image-to-svg-tool`, `danielmevit/vecto`, `matze/inkdrop`.
- Line drawings / plotter style: `LingDong-/linedraw`, `abey79/vpype`.
- When there is no source art, generate vectors: `joanrod/star-vector`, `OmniSVG/OmniSVG`, `ximinng/SVGDreamer`, `ximinng/VectorFusion-pytorch`, `ximinng/LLM4SVG`.

### 5. Clean and verify the SVG
- Optimize: `svg/svgo`, `scour-project/scour`.
- Edit paths in code: `mathandy/svgpathtools`; by hand: `Yqnn/svg-path-editor`, `MewPurPur/GodSVG`.
- Text to outlines: `shrhdk/text-to-svg`, `danmarshall/google-font-to-svg-path`.
- Flatten transforms before cutting or printing: `Klowner/inkscape-applytransforms`.
- Render back to PNG to compare with the concept: `linebender/resvg`, `piqnt/svgexport`.

### 6. Make mockups
`CTDave001/automated_mockups`, `JohnAnon9771/mockup-generator`, `zyadhajaji/threadforge`, Photopea scripting (`yikuansun/PhotopeaAPI`). To preview on models: `yisol/IDM-VTON`, `HumanAIGC/OutfitAnyone`, `Zheng-Chong/CatVTON-Page`.

### 7. Publish to Printify or Printful
- MCP servers (Claude acts directly): `Purple-Horizons/printful-mcp`, `TSavo/printify-mcp`.
- API clients when scripting: `printful/php-api-sdk`, `grenovales/printful-client`, `siegerts/printful`, `nasa8x/printify-api`, `lawrencemq/printipy`, `spencerlepine/printify-sdk-js`.
- Worked automation examples to copy patterns from: `IncomeStreamSurfer/print_on_demand_printify_automation`, `kristynamarie99/pod-automation-system`.

### Related
- Embroidery from a design: `inkstitch/inkstitch`.
- Rework a design while keeping composition: ControlNet (`lllyasviel/ControlNet`).
- Figma access for Claude: `grab/cursor-talk-to-figma-mcp`.

## Checklist before upload
- Artwork is at least print size, background transparent, colors reduced.
- SVG renders back close to the concept; paths are optimized and text is outlined.
- A mockup was generated and checked against the concept.
- Provider limits (file type, size, DPI, print area) were checked in the Printify or Printful docs.
