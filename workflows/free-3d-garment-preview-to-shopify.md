# Free 3D garment previews for a Shopify store (CLO3D alternatives)

For the owner and agents. Goal: turn Printful or Printify products into 3D previews on a Shopify store without paying for CLO3D. Start from `routing/topics/3d-garment-design-and-shopify-preview.md`; the older guides are `workflows/garment-design-and-print-placement.md` and `workflows/concept-to-print.md`. Every tool named is in `catalog/tools.json`. Nothing here was run end to end; test each stage on one product first.

## Short answer
No free tool matches CLO3D for production work. For **preview designs and store visuals** you can get far for free, but you assemble it from parts: a pattern source, a drape or cloth step, an avatar, textures, a GLB export and Shopify upload. Do not use cracked licences. CLO and Marvelous Designer have free trials and student prices if you only need a short burst of work.

## Tool options, ranked for this job
| Option | Type | Licence and cost | Best for | Watch out |
|---|---|---|---|---|
| Vitryne (`H4kken/vitryne`) | Browser app, WebGPU cloth sim, self-hostable | AGPL-3.0; your exports are yours | Closest free CLO-style flow: draw patterns, sew, drape on an avatar | New (Oct 2026); needs a WebGPU browser and decent GPU; test export quality |
| FashionCraft (`opopina/fashioncraft`) | Desktop app (Rust) | MIT | Import DXF patterns, sew, GPU drape, buttons and zips | Young project; few users |
| Blender + sewing springs | General 3D | GPL, commercial use allowed | Most control and best renders; GLB export | Not pattern-based; steep learning curve |
| `MarcelloMorettoni/opensew-2` or Garment Tool add-ons | Blender add-ons | Free | Draft pieces from body measurements, sew, drape inside Blender | Check add-on maturity |
| Drapewright | Browser tool | Free, no account | Fit and drape check of existing patterns | For home sewing, not catalogue renders |
| Style3D Studio free tier | Desktop | Free tier is non-commercial per comparison guides | Learning only | Do not use for store assets unless its licence allows |
| Klo3D (`jyee4187/klo3d`) | Browser project | Open source | Follow only | Pre-MVP, no usable product yet |

Patterns and bodies: Seamly2D, FreeSewing (MIT patterns such as the Teagan tee and Hugo hoodie), Valentina, GarmentCode, `adriendelmas/pattern-making-skill` (blocks from measurements to DXF, SVG) for agents. Avatars: MakeHuman and MPFB2 (CC0 body data); avoid SMPL for a commercial store because its licence is non-commercial. Fabric textures and lighting: ambientCG and Poly Haven (CC0), `schalkt/tgen` for seamless textures.

## Pipeline from Printful or Printify product to 3D preview on Shopify
1. **Pick the blank.** Note the garment type, print areas and sizes from Printful or Printify (their APIs and catalog list print area dimensions). Keep their official mockups as the main product photos; the 3D model is an extra preview.
2. **Pattern.** Start from a free base pattern for the blank type (tee, hoodie, trousers) in FreeSewing or Seamly2D, or draft with the pattern-making skill. Match proportions to the real blank, not to a fashion sample.
3. **Drape.** Sew and simulate in Vitryne, FashionCraft or Blender on a MakeHuman body. Check the garment hangs naturally in a still pose; soft products need believable folds.
4. **Artwork placement.** The pattern panels are the texture layout. Place the print file (vector or high-res PNG from `workflows/concept-to-print.md`) on the front, back or sleeve panel at the same size and position as the real print area. Wrap around seams only if the real print wraps.
5. **Materials.** Use a fabric texture with a PBR set (base color, normal, one occlusion-roughness-metalness map). Set the garment color to the real variant color.
6. **Export GLB.** Blender's glTF exporter (Khronos) or the editor's export; one object, one material where possible, frozen transforms.
7. **Optimize and validate.** Aim for about 4 MB per Shopify's checklist: glTF-Transform, gltfpack (meshoptimizer), smolglb, glTF-Validator. Shopify auto-optimizes above 15 MB but control is better done yourself.
8. **Upload to Shopify.** Product media accepts GLB or USDZ up to 500 MB; Shopify creates both versions and shows an AR "view in your space" button on supported phones. The theme must support 3D media. Per a third-party guide, 3D models cannot be used as variant media, so one model per product with a colour note, or separate products per colour. Adjust lighting, background and starting camera in the admin viewer settings.
9. **Label it honestly.** Call it a 3D preview; screen colour and drape differ from the printed product. Keep sizes and print area accurate.

## If full 3D is too much
- Use Printful or Printify mockups plus AI product images (`workflows/brand-image-and-video-studio.md`).
- Use a base GLB tee in Blender and apply the print as a decal texture, with no cloth simulation.
- For live artwork placement on the storefront, study `iosorin/cup-demo` (Three.js plus Fabric.js configurator) and `google/model-viewer`.

## Automation and QA add-on (for agent-run pipelines)
See `workflows/agent-team-for-devin-3d-pipeline.md` for the researched shortlist. Short version by step:
- Step 6 to 7 (export, optimize, validate): headless checks and budgets with `kajisho5/blender-skill` (convert with verify, optimize, bake AO, budget check, USDZ structure check), `glbforge` for versioned budgets, then gltf-transform, gltfpack and the Khronos validator.
- Visual QA: Playwright `toHaveScreenshot` or pixelmatch for model-viewer screenshots; OpenCV landmark offsets, scikit-image SSIM and colour-science ΔE 2000 against Printful mockups; turntables with blender-skill and ffmpeg.
- Long runs: a Taskfile (`go-task/task`) that skips unchanged stages (the drape) by source and output checksums, plus a doctor check before every run. Drape once and bake colourways as texture swaps in parallel.
- Assumptions: add a test that panel pixels divided by dpi times 2.54 equals the Printful template size in cm, so a 150 versus 180 dpi mistake fails loudly.

## Rules and cautions
- Check each tool's licence for commercial use of exports. AGPL covers the software, not your outputs, but self-hosting changes and sharing the app does trigger AGPL duties.
- Use only assets you may use: MakeHuman CC0 bodies, CC0 textures, your own artwork. Do not import other brands' garments or CLO sample files into a public store.
- Never put API tokens in the repo or in chat.
- Do not publish products or change the store without the owner's approval.

## Agent hand-off prompt
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/3d-garment-design-and-shopify-preview.md and workflows/free-3d-garment-preview-to-shopify.md in https://github.com/SacredRebel/Tools-skills. Goal: free 3D previews of our Printful products on our Shopify store (CLO3D needs a paid licence). Evaluate Vitryne, FashionCraft and Blender (with the sewing add-ons) on ONE product (a basic tee): draft or import a pattern, drape it on a MakeHuman avatar, place our print file on the right panel, export a GLB, optimize it to about 4 MB, validate it, and tell me how it would be uploaded to Shopify. Report what worked and what failed, with a TOOL PLAN and a "Considered and rejected" line. Do not publish to Shopify, change the store, or install paid software without my approval.
```
