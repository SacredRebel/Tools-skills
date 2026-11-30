# Workflow: designing garments and placing artwork on real cuts (CLO3D and alternatives)

For agents. Goal: go from a concept image to real garment pattern pieces, check how artwork wraps over seams, shoulders and sleeves in 3D, and export the flat print files and mockups a print-on-demand provider needs. Use together with `workflows/concept-to-print.md` (vector artwork) in this repo.

Every tool named here is in `catalog/tools.json`. This is a recommended composition built from published descriptions; it has not been run end to end. Provider print areas, seam allowances and file rules change by product, so always download the current template from Printful or Printify for the exact product before finalizing.

## Which path to use

| Need | Path |
|---|---|
| Standard POD product (tee, hoodie, mug) with a front or back print | Skip 3D. Use the vector workflow and the provider's template; place artwork inside the print area. |
| All-over print or art that wraps across seams, shoulders, sleeves, hems | Use pattern pieces plus a 3D drape check (below). |
| Your own cut and sew products | Pattern making, grading, tech pack, then 3D check (below). |

## Path A: Drive CLO3D (you already have it installed)

CLO3D is commercial software, so the agent controls your installed copy through a plugin and an MCP server.

1. Official API docs: CLO API and SDK documentation (`developer.clo3d.com`, catalog id `clo3d-api-docs`). Marvelous Designer has a similar Python API (`developer.marvelousdesigner.com`).
2. MCP servers that let Claude drive CLO: `benproj/clo-atelier` (draft pieces, sew, simulate, screenshots, exports with undo), `adriendelmas/clo3d-mcp-extended` (about 170 tools incl. grading and nesting), `Ubani-Studio/clo3d-mcp` (46 tools incl. fabric, colorway, tech pack export), `Lilbonner/clo3d-mcp`. Each needs a script or plugin loaded inside CLO once per session; follow its README and test on a throwaway project first. Maintainers ask for "tested on" reports; these projects are young.
3. Pattern skill: `adriendelmas/pattern-making-skill` computes blocks from measurements (darts, flare, grading) and outputs SVG, DXF and CLO-ready JSON, built to pair with clo3d-mcp-extended.
4. Typical agent run: draft or import pattern pieces, sew seams, assign a fabric and a graphic, simulate, export turntable and view screenshots, export flat pieces as DXF/SVG, export GLB for mockups.

## Path B: Free or open alternatives to CLO3D

- Full app: `opopina/fashioncraft` (draw 2D patterns, sew, GPU cloth drape, DXF-AAMA/ASTM, SVG, glTF export).
- Pattern making: `FashionFreedom/Seamly2D` (parametric, size-chart grading), FreeSewing (`freesewing/freesewing`, developer docs `freesewing.dev`; code-driven patterns an agent can generate).
- Blender route: Blender MCP (`ahujasid/blender-mcp`, official `blender.org/lab/mcp-server`), the Garment Tool add-on docs (`joseconseco.github.io/GarmentToolDocs`) and `artyredd/blender-seams-to-sewing-pattern` (UV seams to printable pattern pieces).
- Commercial alternatives with APIs or agent MCP: Style3D Studio (MCP built in, non-commercial free tier), Browzwear VStitcher API (exports artwork placement in tech packs).

## Concept image to pattern pieces (AI)

- `Style3D/design2garmentcode-impl`: concept text, photo or sketch to GarmentCode sewing pattern programs, with optional simulation.
- `maria-korosteleva/GarmentCode`, `Style3D/garmagenet-impl`, `Shenfu-Research/GarmentDiffusion`, `maria-korosteleva/NvidiaWarp-GarmentCode` (GPU drape).
- `cameronking4/Clothware.io`: 2D clothing image to a 3D garment via API.
- Texture and print from photos: `humansensinglab/fabric-diffusion`, `SII-Hui/NI-Tex`, `caretdashcaret/Patternfy`.

## Where artwork lands: placement rules of thumb

1. Do all print artwork on the flat pattern pieces, not on the 3D view; the 3D view is for checking.
2. Keep key motifs away from seams, armholes, side seams and hems unless the design is meant to wrap. Check by simulating and viewing front, back, side and sleeve.
3. For all-over prints, match the pattern across side seams and sleeves, and add bleed past the cut line so slight shifts do not show a white edge. The size of bleed and the print area come from the provider's template.
4. Grade artwork placement by size: check XS, a middle size and the largest size, since graphic position moves relative to the body when pieces grade.
5. Export flat pieces with grain lines and notches (DXF-AAMA/ASTM) when sending to a cut-and-sew maker; export PNG or vector print files per piece for sublimation.
6. Verify the final vector files from `workflows/concept-to-print.md` render back to PNG and fit inside the print area before upload.

## All-in-one AI platforms (idea to tech pack to factory)

Commercial services that take a prompt, sketch or photo through design, mockups and a tech pack, and some through manufacturing. Several expose MCP or an API so Claude can drive them. These are vendor-described capabilities; test with one product, check pricing and credits, and confirm factory terms yourself. For print on demand, Beforewear (print files per garment piece) and The New Black AI (Shopify publishing) are the closest fits. They do not replace your Printify or Printful connection.

- Beforewear (`beforewear.com`, MCP and Python SDK at `beforewear.com/developers`): garment physics, artwork on flat pieces, mockups, print files per piece.
- The New Black AI (`thenewblack.ai`, MCP connector page in the catalog): design, try-on, tech packs, Shopify publishing.
- fashionINSTA (`fashioninsta.ai`, MCP at `app.fashioninsta.ai/mcp`): DXF patterns, grading, BOM, costing, tech packs.
- Sparkit (`spaarkd.com`): 17 agents from design to partner factories, with a marketplace MCP.
- clothink, Atelia, Skema3D, Refabric, Style3D: design, mockup and tech pack workspaces.
- Open-source building blocks for the same job: `tryonlabs/opentryon` (try-on, fashion image models, MCP server).

## Helper tools

- Flatten or tile patterns: `cfcurtis/pdfstitcher` (tiled pattern PDFs), `osresearch/papercraft` (unfold 3D to flat cuts), `pricklygorse/Inkscape-Unroll-to-Straight-Extension` (measure and unroll seam lengths), `Klowner/inkscape-applytransforms`.
- Nest pieces on fabric width: `freesewing/bin-pack-with-constraints`.
- Bodies and avatars: `vchoutas/smplx`.
- Retopology of CLO meshes in Blender: `openfashion-labs/ac9_cloth_retopo`.
- Background reading: `Shanthika/Awesome-3D-Garments`, `coreqode/awesome-cloth-simulation`.

## Checklist
- Pattern pieces match the intended size and grade correctly.
- Artwork is placed on pieces, outside seam allowances where required, with bleed.
- A simulated view from all sides was reviewed.
- Provider template for the exact product was downloaded and honored.
- File formats and DPI meet provider limits.
