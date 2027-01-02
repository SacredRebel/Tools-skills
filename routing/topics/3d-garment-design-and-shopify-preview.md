# Topic: 3D garment design and Shopify previews (free CLO3D alternatives)

Free and open-source ways to draft, sew and drape garments in 3D (Vitryne, FashionCraft, Blender add-ons, Drapewright), patterns and avatars, texture and GLB tools, and Shopify and Printify or Printful docs for putting 3D previews on a store.

- Entries: 210 across 12 categories
- Categories to also check: [`3D & Immersive`](../categories/3d-and-immersive.md), [`E-commerce & Dropshipping`](../categories/e-commerce-and-dropshipping.md), [`Research & Data`](../categories/research-and-data.md), [`Business Operations`](../categories/business-operations.md), [`Marketing & Launch`](../categories/marketing-and-launch.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **vitryne** (app, AGPL-3.0) Open-source browser-based alternative to CLO3D, Browzwear and Style3D: draw precise patterns, sew pieces together, drape on an avatar with GPU cloth simulation, and customize fabrics. Rust and React, AGPL-3.0, self-hostable; what you make with it is yours. _Use when:_ you want a free open-source browser app to draw patterns, sew them and drape them on an avatar as a CLO3D stand-in; needs WebGPU and can be self-hosted. <https://github.com/H4kken/vitryne> `id:h4kken-vitryne`
- **FashionCraft** (app, MIT) Open-source 3D garment design app in Rust: draw 2D patterns, sew them and drape with GPU cloth simulation. Opens and saves DXF-AAMA and DXF-ASTM, SVG and exports glTF, FBX, OBJ and more; Windows, macOS and Linux. _Use when:_ you want a free CLO-style app to try 2D pattern, sew and drape workflows without a licence. <https://github.com/opopina/fashioncraft> `id:opopina-fashioncraft`
- **opensew-2 (Blender clothing add-on)** (agent-tool, GPL-3.0) Free open-source Blender add-on for clothing design: draft flat pattern pieces from a character's measurements, sew them, drape them with Blender's cloth solver and bind the finished garment to the rig. _Use when:_ you want a Blender add-on that drafts flat pattern pieces from a character's measurements, sews them and drapes them on the body. <https://github.com/MarcelloMorettoni/opensew-2> `id:marcellomorettoni-opensew-2`
- **Drapewright** (website) Free browser and iPad tool that opens sewing patterns (PDF, SVG, DXF), sews them on a 3D figure from your measurements and drapes them to check fit, with an open JSON project format. Built for home sewing, not catalogue rendering; source code was announced as coming. _Use when:_ you need a free way to see how a pattern drapes in 3D before cutting. <https://drapewright.com/> `id:drapewright`
- **Shopify: product media types (3D models)** (website) Shopify's official rules for product media: 3D models as GLB or USDZ up to 500 MB, files over 15 MB auto-optimized, both formats generated, theme must support 3D. _Use when:_ preparing a 3D garment for a Shopify product page and you need the exact limits. <https://help.shopify.com/en/manual/products/product-media/product-media-types> `id:shopify-product-media-types-3d-models`
- **Shopify: 3D modeling standards checklist** (website) Shopify's checklist for merchant-ready 3D models: PBR textures, about 4 MB total, one material, quad meshes, and soft products shown with realistic folds. _Use when:_ checking a draped garment model before upload. <https://help.shopify.com/en/partners/resources/creating-media/3d-models/creating-3d-models/3d-modeling-checklist> `id:shopify-3d-modeling-standards-checklist`
- **model-viewer** (library, Apache-2.0) Google's web component for displaying interactive 3D models on the web and in AR; Shopify's 3D product viewer is built on it. _Use when:_ a web page or Shopify theme must show an interactive 3D model with AR; Shopify's 3D viewer is built on it. <https://github.com/google/model-viewer> `id:google-model-viewer`
- **glTF-Transform** (library, MIT) glTF 2.0 SDK for JavaScript and TypeScript, on Web and Node.js. _Use when:_ shrinking and cleaning a garment GLB (textures, meshes, compression) before uploading to Shopify. <https://github.com/donmccurdy/glTF-Transform> `id:donmccurdy-gltf-transform`
- **Blender glTF exporter (Khronos)** (agent-tool, Apache-2.0) Official Khronos glTF 2.0 importer and exporter for Blender, the standard way to export a garment as GLB. _Use when:_ exporting a Blender garment to GLB for Shopify and the web. <https://github.com/KhronosGroup/glTF-Blender-IO> `id:khronosgroup-gltf-blender-io`
- **pattern-making-skill** (agent-skill, MIT) Agent skill for garment pattern making: blocks from measurements, darts, flare, grading, 1:1 printable SVG, DXF and CLO3D-ready JSON with exact curves and named edges. Works with clo3d-mcp-extended. _Use when:_ an agent must draft real sewing pattern pieces from measurements and export them as SVG or DXF. <https://github.com/adriendelmas/pattern-making-skill> `id:adriendelmas-pattern-making-skill`
- **FreeSewing** (library, MIT) JavaScript library and monorepo for parametric sewing patterns: designs are code, driven by measurements and options, with sampling, SVG output and a developer API. Development moved to Codeberg; GitHub holds the original repo. _Use when:_ an agent should generate custom-fit garment patterns programmatically. <https://github.com/freesewing/freesewing> `id:freesewing-freesewing`

Step-by-step guide: [`workflows/free-3d-garment-preview-to-shopify.md`](../../workflows/free-3d-garment-preview-to-shopify.md)

**Cautions:** Check each tool's licence for commercial use of exports; do not use cracked software; Style3D free tier is non-commercial; label 3D as a preview; owner approves store changes.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (210 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (16) - full detail: [3d-garment-design-and-shopify-preview/agent-skills-and-collections.md](3d-garment-design-and-shopify-preview/agent-skills-and-collections.md)

- **blender-skill** (agent-skill): an agent must check, optimize and render GLB assets with headless Blender, with a cache for batch runs. `id:kajisho5-blender-skill`
- **Kenney Assets** (collection): Use for prototypes, jams and even shipped games needing legally clean placeholder or final art fast. `id:kenney-assets`
- **100 Avatars** (collection): you need stylised crowd avatars fast. `id:madjin-100avatars`
- **ArtIfexia3D** (agent-skill): Use to turn a photo of a real surface into game materials. `id:donaldtuttle-artifexia3d`
- **Awesome 3D Garments** (collection): you want a map of the 3D garment research landscape. `id:shanthika-awesome-3d-garments`
- **Awesome Cloth Simulation** (collection): you want a reading list for cloth simulation methods. `id:coreqode-awesome-cloth-simulation`
- **creative-architect** (agent-skill): you want a Claude Code skill that acts as an art director for product photos, avatars, UGC and ad video; written in Spanish. `id:hainrixz-creative-architect`
- **game-art-2d-3d** (agent-skill): setting asset rules before many assets are made. `id:hectorjm0894-game-art-2d-3d`
- **glTF-Sample-Assets** (collection): checking that materials render correctly. `id:khronosgroup-gltf-sample-assets`
- **OpenCloth** (collection): learning how cloth simulation works. `id:mmmovania-opencloth`
- **Procedural Texture Generation skill** (agent-skill): Use for original seamless materials with no downloads or photographs. `id:cbevss-procedural-texture-generation`
- **Quixel Megascans** (collection): archviz renders need photoreal scanned materials, rocks and plants, especially inside Unreal Engine or Blender. `id:quixel-megascans`
- **sealeap-ecommerce-skills** (agent-skill): you want 195 MIT-licensed agent skills for selling on Shopify, Etsy, eBay, TikTok Shop, Walmart and other marketplaces. `id:xjli360-sealeap-ecommerce-skills`
- **shop-tryon-skill** (agent-skill): an agent should create try-on images from a garment photo and a model photo or a text description; docs Chinese. `id:wzj177-shop-tryon-skill`
- **Shopify-agent-skills** (agent-skill): an agent needs community Shopify skills. `id:dragnoir-shopify-agent-skills`
- **Shopify-AI-Toolkit** (agent-skill): you want Shopify's official agent plugins and skills (Admin and Storefront GraphQL, Liquid, Functions, Hydrogen) for Claude Code, Codex, Cursor and ot `id:shopify-shopify-ai-toolkit`

### MCP servers and agent tools (16) - full detail: [3d-garment-design-and-shopify-preview/mcp-servers-and-agent-tools.md](3d-garment-design-and-shopify-preview/mcp-servers-and-agent-tools.md)

- **Blender glTF exporter (Khronos)** (agent-tool): exporting a Blender garment to GLB for Shopify and the web. `id:khronosgroup-gltf-blender-io`
- **CLO Atelier** (agent-tool): you want Claude to build a garment in CLO from scratch: pieces, seams, fabric, simulation and export. `id:benproj-clo-atelier`
- **clo3d-mcp** (agent-tool): Claude should drive CLO3D, which you already install on your computer, to swap fabrics, simulate and export. `id:ubani-studio-clo3d-mcp`
- **clo3d-mcp-extended** (agent-tool): you need the widest control of CLO3D from an agent, including grading and fabric layout. `id:adriendelmas-clo3d-mcp-extended`
- **opensew-2 (Blender clothing add-on)** (agent-tool): you want a Blender add-on that drafts flat pattern pieces from a character's measurements, sews them and drapes them on the body. `id:marcellomorettoni-opensew-2`
- **blender-mcp** (agent-tool): you want a headless Blender MCP (inspect, convert, optimize, render, run bpy) with no add-on; very new, so review before trusting. `id:nirholas-blender-mcp`
- **cc0-mcp** (agent-tool): you need CC0-only asset search from an agent or script. `id:3dcghub-cc0-mcp`
- **clo3d-mcp (Lilbonner)** (agent-tool): you want a CLO MCP whose listener keeps the CLO interface usable while Claude works. `id:lilbonner-clo3d-mcp`
- **fashionINSTA Parametric Patterns MCP** (agent-tool): Claude should generate real DXF sewing patterns and size runs from chat. `id:fashioninsta-pattern-mcp`
- **game-assets MCP** (agent-tool): an agent needs free models, textures, sky or sound from many libraries. `id:rare-works-game-assets`
- **glbforge** (agent-tool): you want versioned performance budgets, GLB inspect and diff, SSIM-checked optimization, LOD chains and a pure-TypeScript USDZ writer as a CLI and MCP `id:glbforge-glbforge`
- **MPFB2 (MakeHuman for Blender)** (agent-tool): you want to create human bodies for clothing fit inside Blender. `id:makehumancommunity-mpfb2`
- **printify-mcp** (agent-tool): an agent should create Printify products, price them from cost, publish them to Shopify sales channels and render ad creative; a fork of TSavo/printif `id:plaaasma-printify-mcp`
- **shopify-mcp** (agent-tool): an agent should read and manage Shopify products and orders through the Admin API via MCP. `id:geli2001-shopify-mcp`
- **The New Black AI MCP connector** (agent-tool): Claude should generate fashion designs and visuals and publish them to a Shopify store from chat. `id:the-new-black-ai-mcp`
- **VibeTextureDesigner** (agent-tool): a model needs believable wear and materials and Blender is available. `id:vinicortez-vibetexturedesigner`

### Frameworks, libraries and SDKs (32) - full detail: [3d-garment-design-and-shopify-preview/frameworks-libraries-and-sdks.md](3d-garment-design-and-shopify-preview/frameworks-libraries-and-sdks.md)

- **glTF-Transform** (library): shrinking and cleaning a garment GLB (textures, meshes, compression) before uploading to Shopify. `id:donmccurdy-gltf-transform`
- **hydrogen** (framework): building a custom headless Shopify storefront in React. `id:shopify-hydrogen`
- **model-viewer** (library): a web page or Shopify theme must show an interactive 3D model with AR; Shopify's 3D viewer is built on it. `id:google-model-viewer`
- **three-vrm** (library): you want to load and animate VRM avatars on a three.js website. `id:pixiv-three-vrm`
- **bin-pack-with-constraints** (library): you need to nest pattern pieces on a fabric width to save material. `id:freesewing-bin-pack-with-constraints`
- **CHORD** (library): you have a tileable colour image and need roughness, normal and metalness. `id:ubisoft-ubisoft-laforge-chord`
- **Comfy Tatami** (library): you want an Apache-licensed image-to-material step on a GPU or cloud. `id:comfy-tatami`
- **ComfyUI-Chord** (library): you run material generation in ComfyUI, local or cloud. `id:ubisoft-comfyui-chord`
- **dicebear** (library): you want generated avatar styles and an avatar API for user profiles and characters. `id:dicebear-dicebear`
- **DiffCloth** (library): fitting cloth parameters by gradient descent. `id:omegaiota-diffcloth`
- **filament** (library): you need correct PBR formulas and material values. `id:google-filament`
- **GarmentCode** (framework): you want sewing patterns defined as Python programs that can be varied and simulated. `id:maria-korosteleva-garmentcode`
- **glTF Asset Auditor** (library): you want assets to fail automatically when over budget. `id:khronosgroup-gltf-asset-auditor`
- **maplibre-three-plugin** (library): you want a bridge that renders three.js models inside a MapLibre GL JS map. `id:dvt3d-maplibre-three-plugin`
- **meshoptimizer** (library): 3D models load or render too slowly and you want to compress and reorder meshes, for example with gltfpack. `id:zeux-meshoptimizer`
- **Modular Avatar** (library): Use for swappable clothing in Unity, or to learn how covered skin is masked. `id:bdunderscore-modular-avatar`
- **NvidiaWarp-GarmentCode** (library): you need local GPU cloth simulation for generated garments. `id:maria-korosteleva-nvidiawarp-garmentcode`
- **Open Cloth Sim** (library): Use first for moving capes and robes in a browser game. `id:ig-shadow-walker-openclothsim`
- **OpenUSD** (library): you want the reference USD library (usd-core Python wheel) to inspect or validate USDZ files. `id:pixaranimationstudios-openusd`
- **Pixal3D** (library): the generated mesh must match the reference image. `id:tencentarc-pixal3d`
- **Poly Pizza API** (library): you need quick placeholder or background props. `id:poly-pizza-api`
- **Sketchfab Download API** (library): an app or agent must pull licensed models on demand. `id:sketchfab-download-api`
- **StableMaterials** (library): no library has the material and you have a GPU. `id:stablematerials`
- **TextureAlchemy** (library): you automate map processing in ComfyUI. `id:amtarr-comfyui-texturealchemy`
- **three-drape** (library): dressing an animated character in draped clothing. `id:serdarozturk-three-drape`
- **three-simplecloth** (library): capes, skirts or flags should move with a character. `id:bandinopla-three-simplecloth`
- **threejs-pom** (library): you want a drop-in PBR material with relief. `id:promontis-threejs-pom`
- **threepipe** (library): building a product viewer or configurator that must look photographic. `id:repalash-threepipe`
- **ToneMapping** (library): colours shift or blow out and you need to pick a tone mapper. `id:khronosgroup-tonemapping`
- **TRELLIS.2** (library): you have a concept image and a 24GB-class cloud GPU. `id:microsoft-trellis-2`
- **trimesh** (library): scripting mesh cleanup and conversion in Python. `id:mikedh-trimesh`
- **UniVRM** (library): you want VRM avatar import and export in Unity. `id:vrm-c-univrm`

### Apps, platforms, APIs and websites (98) - full detail: [3d-garment-design-and-shopify-preview/apps-platforms-apis-and-websites.md](3d-garment-design-and-shopify-preview/apps-platforms-apis-and-websites.md)

- **Caimera** (platform): you need concept images turned into vector sketches, repeat prints and a tech pack in one tool. `id:caimera-ai`
- **Drapewright** (website): you need a free way to see how a pattern drapes in 3D before cutting. `id:drapewright`
- **FashionCraft** (app): you want a free CLO-style app to try 2D pattern, sew and drape workflows without a licence. `id:opopina-fashioncraft`
- **glTF-Validator** (utility): checking that a GLB is valid before uploading to a store. `id:khronosgroup-gltf-validator`
- **Raspberry AI** (platform): you need placement graphics and prints seen on garments plus a tech pack draft, for a team workflow. `id:raspberry-ai`
- **Shopify: 3D modeling standards checklist** (website): checking a draped garment model before upload. `id:shopify-3d-modeling-standards-checklist`
- **Shopify: product media types (3D models)** (website): preparing a 3D garment for a Shopify product page and you need the exact limits. `id:shopify-product-media-types-3d-models`
- **vitryne** (app): you want a free open-source browser app to draw patterns, sew them and drape them on an avatar as a CLO3D stand-in; needs WebGPU and can be self-hoste `id:h4kken-vitryne`
- **3D Textures** (website): you want extra CC0 material variety at 1K. `id:3dtextures-me`
- **ac9_cloth_retopo** (utility): CLO garments exported as meshes need clean topology for rendering or games. `id:openfashion-labs-ac9-cloth-retopo`
- **ambientCG** (website): you need free fabric and material textures for garment previews. `id:ambientcg`
- **AnimViewer** (app): a clip must be retargeted, checked and shrunk without opening Blender. `id:eyrid-animviewer`
- **ArmorPaint** (app): Use to hand-paint wear, decals and materials on a model. `id:armory3d-armorpaint`
- **Atelia** (platform): you want a prompt-to-sample route through partner factories for a first product. `id:atelia-app`
- **automated_mockups** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:ctdave001-automated-mockups`
- **Avaturn** (app): players should make their own avatar now that Ready Player Me is closed; check current terms. `id:avaturn`
- **Beforewear** (platform): you want AI-generated garments whose prints stay locked to the cloth across seams and folds. `id:beforewear-platform`
- **Beforewear MCP server and Python SDK** (api): Claude should put your artwork on a built garment and export per-piece print files through MCP or code. `id:beforewear-mcp-sdk`
- **Blender Seams to Sewing Pattern** (utility): you want to flatten a 3D garment model into printable pattern pieces in Blender. `id:artyredd-blender-seams-to-sewing-pattern`
- **BlenderUSDZ** (utility): you need a USDZ export from Blender for iOS AR Quick Look. `id:robmcrosby-blenderusdz`
- **Botika** (platform): apparel or merch needs model photos without booking models; check that prints and text stay accurate. `id:botika`
- **Browzwear VStitcher API** (api): automating a Browzwear workflow or learning how artwork placement data is exported. `id:browzwear-vstitcher-api`
- **Caimera guide: tech pack from one product image** (website): you want step-by-step instructions for generating a tech pack from an image with Caimera. `id:caimera-tech-pack-guide`
- **Caimera help center: what is Caimera** (website): you want a map of what each Caimera tool does before choosing one. `id:caimera-what-is`
- **cgbookcase** (website): ambientCG and Poly Haven lack the surface you need. `id:cgbookcase`
- **Cinevva Auto Rigger** (website): a static character or four-legged model needs a quick rig and preset clips in the browser, without installing Blender. `id:cinevva-auto-rigger`
- **Claid.ai** (platform): you sell clothing and want on-model shots from flat or hanger photos, or an API to automate catalog images. `id:claid-ai`
- **CLO 3D** (website): you want the official source for CLO downloads, plans and learning material. `id:clo3d-site`
- **CLO API and SDK documentation** (api): an agent or developer needs the official way to automate or extend CLO3D. `id:clo3d-api-docs`
- **clothink** (platform): you need sketches, mockups and a supplier-ready tech pack for a single product without 3D skills. `id:clothink`
- **Clothink: CLO 3D alternatives** (website): comparing free and paid CLO 3D replacements and their licence limits. `id:clothink-clo-3d-alternatives`
- **Clothware** (app): you want to convert a flat clothing image into a 3D garment through an API. `id:cameronking4-clothware-io`
- **compress-glb: add 3D models to Shopify and keep them fast** (website): your exported garment GLB is too heavy for a product page. `id:compress-glb-add-3d-models-to-shopify-and-keep-them-fast`
- **Costumy** (app): you want a lightweight reference for going from 2D pattern pieces to a 3D preview. `id:cdrinmatane-costumy`
- **Creatify** (platform): you want many avatar ad drafts per SKU from product pages. `id:creatify`
- **Custom-Mockup-Generator** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:raj-srikar-custom-mockup-generator`
- **Dynamic Mockups (Shopify app)** (platform): you want automatic mockup galleries for apparel, mugs and wall art in Shopify. `id:dynamic-mockups-shopify-app`
- **fashionINSTA** (platform): you want pattern, BOM, cost and tech pack automation behind one MCP. `id:fashioninsta`
- **Garment Tool for Blender documentation** (website): you want a Blender-based way to build and simulate garments from pattern curves. `id:garment-tool-blender-docs`
- **Genpire** (platform): you want idea to tech pack to factory quote with built-in vectorize, print file and pattern steps. `id:genpire`
- **Genpire getting started guide** (website): you want Genpire's own walkthrough from idea to downloadable tech pack. `id:genpire-getting-started-guide`
- **Genpire help: what does Genpire do** (website): you need the plain explanation of how Genpire gets from idea to a factory quote. `id:genpire-help-what-it-does`
- **Genpire MCP server reference** (api): Claude should create products and tech packs in Genpire through MCP. `id:genpire-mcp-reference`
- **Glint glTF optimiser** (app): you want a one-off optimise with a report and no install. `id:glint-optimizer`
- **glTF Compressor** (app): you want to pick compression by eye without installing anything. `id:khronosgroup-gltf-compressor`
- **gltf-pipeline** (utility): converting glTF to GLB and applying Draco compression from the command line. `id:cesiumgs-gltf-pipeline`
- **glTF-Sample-Viewer** (app): you want Khronos's reference PBR renderer to cross-check how a GLB should look. `id:khronosgroup-gltf-sample-viewer`
- **gltfjsx** (utility): turning a GLB into a React Three Fiber component for a custom storefront viewer. `id:pmndrs-gltfjsx`
- **GreenOnion AI** (platform): you want a no-prompt image set per marketplace from one photo. `id:greenonion-ai`
- **Humanoit** (app): Use to make character variants; read LICENSES.md for each asset you export. `id:azakhary-humanoit`
- **Inkscape Unroll to Straight** (utility): you need seam or trim lengths measured and flattened in Inkscape. `id:pricklygorse-inkscape-unroll-to-straight-extension`
- **klo3d** (app): following a very early browser CLO3D alternative project; pre-MVP, so not for production yet. `id:jyee4187-klo3d`
- **MakeHuman community** (website): you need a free avatar base for garments with no licence trouble. `id:makehuman-community`
- **makehuman2** (app): you need a free adjustable human body base for draping garments; alpha status. `id:makehumancommunity-makehuman2`
- **Marvelous Designer Python API docs** (api): you need to script Marvelous Designer or learn the API shared in spirit with CLO. `id:marvelous-designer-api-docs`
- **Marvelous Designer: best 3D clothing design software** (website): you want a neutral-ish map of the 3D garment software landscape. `id:marvelous-designer-best-3d-clothing-design-software`
- **MatSynth dataset** (website): you want thousands of materials at once or train a model. `id:matsynth`
- **Merch Mockup Generator** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:sanjarbek404-merch-mockup-generator`
- **Mesh2Motion** (app): you want a free, open-source Mixamo alternative, especially for animals or creatures, with assets cleared for commercial use. `id:mesh2motion`
- **Microsoft Rocketbox** (app): humanoid characters need real captured starts, stops, turns and idles that already share one skeleton. `id:microsoft-rocketbox`
- **Moast: best Shopify AI product photography apps** (website): choosing a Shopify app for AI product photos. `id:moast-best-shopify-ai-product-photography-apps`
- **mockup-generator** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:johnanon9771-mockup-generator`
- **Online3DViewer** (app): you need to preview and convert 3D files in the browser. `id:kovacsv-online3dviewer`
- **OSM2World** (utility): generating 3D city geometry from OpenStreetMap in a headless or non-Blender pipeline. `id:osm2world`
- **papercraft** (utility): a 3D shape must be flattened into cut pieces. `id:osresearch-papercraft`
- **Patina** (utility): Use to make editable, tileable materials that no free library has. `id:kim2091-patina-toolset`
- **Patternfy** (utility): you need to map a texture or design onto flat pattern pieces. `id:caretdashcaret-patternfy`
- **PhotopeaAPI** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:yikuansun-photopeaapi`
- **Photoroom** (platform): you want the most established hosted tool to turn a product photo into clean, on-brand listing images in bulk. `id:photoroom`
- **Pippit** (platform): your main channel is TikTok Shop and you want cheap link-to-video drafts. `id:pippit`
- **Polyfork** (website): you need ready 3D models a coding agent can import and tweak. `id:polyfork-dev`
- **Raspberry AI help: Agents overview** (website): you want to learn how to drive Raspberry's agents from a written brief. `id:raspberry-ai-agents-docs`
- **Raspberry AI: Graphics & Placement Prints** (website): you want to see how a graphic or logo placement looks on a garment before production. `id:raspberry-ai-graphics-placement`
- **Raspberry AI: Tech Packs announcement** (website): you want to know exactly what Raspberry's tech pack output contains and how to iterate on it. `id:raspberry-ai-tech-packs`
- **Refabric** (platform): a brand or manufacturer needs design, tech packs and product imagery in one tool. `id:refabric`
- **Seamly** (website): you want downloads and community help for Seamly2D. `id:seamly-site`
- **Seamly2D** (app): you need to draft parametric patterns that regrade automatically for every size. `id:fashionfreedom-seamly2d`
- **ShareTextures** (website): you need grime, imperfection or architecture textures. `id:sharetextures`
- **Shopify AI Toolkit docs** (website): giving an agent accurate Shopify API and theme knowledge. `id:shopify-ai-toolkit-docs`
- **Shopify Help: generating content with Sidekick** (website): you want to know what Shopify's built-in AI can already do before buying another app. `id:shopify-help-generating-content-with-sidekick`
- **Shopify Help: media generation in the file editor** (website): cleaning up product images without leaving Shopify admin. `id:shopify-help-media-generation-in-the-file-editor`
- **Shopify Magic** (website): you want free first-party AI for product copy. `id:shopify-magic`
- **Shopify: 3D ecommerce guide** (website): deciding whether and how to add 3D and AR to a store. `id:shopify-3d-ecommerce-guide`
- **Shopify: creating 3D models for merchants** (website): exporting a Blender garment to a Shopify-ready GLB. `id:shopify-creating-3d-models-for-merchants`
- **Shopify: no-code 3D viewer settings** (website): polishing how a 3D product looks on the product page. `id:shopify-no-code-3d-viewer-settings`
- **Skema3D** (platform): you want to compare a chat-driven design to tech pack to factory flow. `id:skema3d`
- **Sketchfab** (platform): sourcing CC0 or CC-BY assets legally, or embedding interactive 3D models in client presentations and web pages. `id:sketchfab`
- **smolglb** (utility): you want a quick browser-based GLB optimizer for a product model. `id:sweriko-smolglb`
- **Sparkit** (platform): you want to see a full idea-to-factory fashion agent platform and its MCP, to compare with your own Printify or Printful flow. `id:sparkit-fashion-agents`
- **Style3D Studio** (website): you want a CLO alternative whose agent MCP is built in. `id:style3d-studio`
- **Synctually** (platform): you want the upload-photos-get-a-listing flow for a Shopify store. `id:synctually`
- **TextureLab** (app): Material Maker does not suit you. `id:njbrown-texturelab`
- **The New Black AI** (platform): you want one account that covers AI design, mockups, tech packs and store publishing. `id:the-new-black-ai`
- **The New Black AI: CLO3D alternatives** (website): picking tools by whether you need simulation, patterns or just product images. `id:the-new-black-ai-clo3d-alternatives`
- **threadforge** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:zyadhajaji-threadforge`
- **Topview AI product video** (platform): you only need product videos, not films. `id:topview-ai-product-video`
- **TURNA: 3D clothing in Blender** (website): making drape previews for free in Blender. `id:turna-3d-clothing-in-blender`
- **VirtualThreads** (platform): you need garment mockups or short product videos with your exact print file wrapped on moving 3D clothing - especially proofing all-over prints and co `id:virtualthreads`

### Models, research and datasets (32) - full detail: [3d-garment-design-and-shopify-preview/models-research-and-datasets.md](3d-garment-design-and-shopify-preview/models-research-and-datasets.md)

- **Microsoft TRELLIS** (model): generating textured 3D props, furniture or product models from reference images at higher quality than fast baselines, locally and free. `id:trellis`
- **Adobe: The PBR Guide part 2** (research): textures react wrongly to light. `id:adobe-pbr-guide-part-2`
- **Any2anyTryon** (model): you need research code for versatile virtual clothing tasks; check its licence before any commercial use. `id:logn-2024-any2anytryon`
- **awesome-virtual-try-on** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:minar09-awesome-virtual-try-on`
- **Calibrating Lighting and Materials in Far Cry 3** (research): making textures from your own photos. `id:farcry3-calibration-notes`
- **CatVTON-Page** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:zheng-chong-catvton-page`
- **ContourCraft** (research): exploring learned multi-garment simulation research. `id:dolorousrtur-contourcraft`
- **Deep Fashion3D** (dataset): you need 3D garment examples for training or evaluation. `id:gap-lab-cuhk-sz-deepfashion3d`
- **FabricDiffusion** (model): you want to extract a print or fabric from a photo and apply it to a 3D garment. `id:humansensinglab-fabric-diffusion`
- **FitDiT** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:boyuanjiang-fitdit`
- **GarmageNet** (model): studying generative models that output complete sewing pattern sets. `id:style3d-garmagenet-impl`
- **Garment-Pattern-Generator** (dataset): you need garment sewing-pattern data and code for apparel research. `id:maria-korosteleva-garment-pattern-generator`
- **GarmentDiffusion** (model): you want a diffusion approach to producing sewing patterns. `id:shenfu-research-garmentdiffusion`
- **Hunyuan3D-2.1** (model): you want 3D assets from images with production-ready PBR materials; check the licence. `id:tencent-hunyuan-hunyuan3d-2-1`
- **IDM-VTON** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:yisol-idm-vton`
- **IMAGDressing** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:muzishen-imagdressing`
- **IMAGGarment** (research): researching controllable garment image generation. `id:muzishen-imaggarment`
- **ISP (Implicit Sewing Patterns)** (model): studying how to drape layered garments from learned sewing patterns. `id:liren2515-isp`
- **Magic-TryOn** (model): you need research code for video virtual try-on; check its licence before any commercial use. `id:vivocameraresearch-magic-tryon`
- **NeDO (Neural Deformable Optimizer)** (research): Use to study learned cloth simulation; the reference code targets NVIDIA cards. `id:zhojyu-nedo`
- **NeuralClothSim** (model): exploring learned cloth models faster than physics solvers. `id:hbertiche-neuralclothsim`
- **NI-Tex** (model): generating physically based fabric textures for garment meshes from images. `id:sii-hui-ni-tex`
- **OOTDiffusion** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:levihsu-ootdiffusion`
- **opentryon** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:tryonlabs-opentryon`
- **OutfitAnyone** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:humanaigc-outfitanyone`
- **PBRify Remix** (model): Use to give an old flat colour texture depth and roughness. `id:kim2091-pbrify-remix`
- **Polyfork catalog** (dataset): an agent needs free 3D assets and a machine-readable list of what exists. `id:lucas-martinic-polyfork-catalog`
- **StableVITON** (model): you need research code for diffusion-based virtual try-on; check its licence before any commercial use. `id:rlawjdghek-stableviton`
- **three.js forum: why does three.js look so bad** (research): a model looks right in Blender but wrong in Three.js. `id:discourse-threejs-render-comparison`
- **three.js looks different from Blender** (research): an exported scene looks wrong in the browser. `id:paprika3d-blender-match`
- **Unreal: Physically based materials** (research): picking believable base colours. `id:epic-pbr-materials-docs`
- **vto-garment-collisions** (model): you want garments to fit bodies without mesh intersections. `id:isantesteban-vto-garment-collisions`

### Learning, examples and other (16) - full detail: [3d-garment-design-and-shopify-preview/learning-examples-and-other.md](3d-garment-design-and-shopify-preview/learning-examples-and-other.md)

- **AI-Tshirts** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:th3ssalus-ai-tshirts`
- **APEX GT** (example): studying a realistic-leaning WebGL racer. `id:sharoofkhan8917-apex-gt`
- **Cloth-Simulation-WebGPU** (example): learning how browser cloth solvers work on the GPU. `id:nakjun-cloth-simulation-webgpu`
- **cup-demo** (example): studying a 3D product configurator where users place artwork on a product in real time. `id:iosorin-cup-demo`
- **dawn** (repository): you need Shopify's reference theme as a base for theme work. `id:shopify-dawn`
- **etsy-engine** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:oguzhankayan-etsy-engine`
- **etsy-store-full-auto** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:28axe-etsy-store-full-auto`
- **glTF** (repository): you need the glTF 3D asset format specification and extensions. `id:khronosgroup-gltf`
- **Hyper-realistic 3D game engine** (repository): studying a from-scratch realistic WebGPU renderer. `id:palych65-hyper-realistic-3d-game-engine`
- **Patch Motion Lab** (example): you want ready motion clips as GLB files for a Three.js scene, or to see how video-derived motion transfers onto a rig before building your own. `id:patch-blendi-motion-lab`
- **pod-automation-system** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:kristynamarie99-pod-automation-system`
- **print_on_demand_printify_automation** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:incomestreamsurfer-print-on-demand-printify-automation`
- **skyprint** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:peppajoke-skyprint`
- **webgpu_compute_cloth** (example): you need working source for GPU cloth. `id:threejs-example-webgpu-compute-cloth`
- **webgpu-spring-mesh** (example): learning position-based dynamics in TSL. `id:erik2810-webgpu-spring-mesh`
- **XPBD-Cloth** (example): studying a GPU XPBD cloth solver implementation. `id:steampower33-xpbd-cloth`

