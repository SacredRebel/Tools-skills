# Topic: Print on demand, garments and fashion

Printful and Printify APIs and MCPs, CLO3D and pattern tools, garment research, AI fashion platforms and print placement.

- Entries: 110 across 10 categories
- Categories to also check: [`Business Operations`](../categories/business-operations.md), [`Marketing & Launch`](../categories/marketing-and-launch.md), [`3D & Immersive`](../categories/3d-and-immersive.md), [`Research & Data`](../categories/research-and-data.md), [`AI Image & Video`](../categories/ai-image-and-video.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **printful-mcp** (agent-tool, MIT) Model Context Protocol (MCP) server for Printful's print-on-demand API. Automate product browsing, order management, mockup generation & shipping with AI assistants like Claude & Cursor. 17 tools covering catalog, orders, fulfillment & store analytics. Includes Cursor AI skill for seamless integration. Python-based, production-ready. _Use when:_ Claude should create, publish and manage print-on-demand products and orders through MCP instead of the dashboard. <https://github.com/Purple-Horizons/printful-mcp> `id:purple-horizons-printful-mcp`
- **printify-mcp** (agent-tool, ISC) A Model Context Protocol (MCP) server for integrating AI assistants with Printify's print-on-demand platform _Use when:_ Claude should create, publish and manage print-on-demand products and orders through MCP instead of the dashboard. <https://github.com/TSavo/printify-mcp> `id:tsavo-printify-mcp`
- **clo3d-mcp** (agent-tool, MIT) MCP server for CLO3D with 46 tools: list patterns, set fabrics and colors, run cloth simulation, export OBJ, FBX, GLB, turntables and tech packs from Claude. Needs your own CLO3D licence and a plugin loaded in CLO. _Use when:_ Claude should drive CLO3D, which you already install on your computer, to swap fabrics, simulate and export. <https://github.com/Ubani-Studio/clo3d-mcp> `id:ubani-studio-clo3d-mcp`
- **Caimera** (platform) AI visual production platform for fashion teams: sketch to image, image to editable vector sketch (SVG), print designer with seamless repeats, recolor, AI models, catalog and editorial images, video, and tech packs from one product image. Exports PNG, SVG, TIFF, layered PSD, PDF and AI. _Use when:_ you need concept images turned into vector sketches, repeat prints and a tech pack in one tool. <https://www.caimera.ai/> `id:caimera-ai`
- **Raspberry AI** (platform) Agentic product creation platform for retail and fashion: sketch to render, prints and seamless patterns, graphics and placement prints, colorways, design editor, on-model photography, video, trends and tech packs. SOC 2 Type II; integrates with Browzwear, Pantone, Adobe, Shopify and DAM tools. _Use when:_ you need placement graphics and prints seen on garments plus a tech pack draft, for a team workflow. <https://www.raspberry.ai/> `id:raspberry-ai`

Step-by-step guide: [`workflows/garment-design-and-print-placement.md`](../../workflows/garment-design-and-print-placement.md)

**Cautions:** AI platform claims are vendor claims; test before relying.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (110 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (3) - full detail: [print-on-demand-and-fashion/agent-skills-and-collections.md](print-on-demand-and-fashion/agent-skills-and-collections.md)

- **Awesome 3D Garments** (collection): you want a map of the 3D garment research landscape. `id:shanthika-awesome-3d-garments`
- **Awesome Cloth Simulation** (collection): you want a reading list for cloth simulation methods. `id:coreqode-awesome-cloth-simulation`
- **PrintKK Agent Skill** (agent-skill): Research agent-assisted management of PrintKK products and print-on-demand workflows; check API credentials. `id:pizzzzzza-printkk-agent-skill`

### MCP servers and agent tools (10) - full detail: [print-on-demand-and-fashion/mcp-servers-and-agent-tools.md](print-on-demand-and-fashion/mcp-servers-and-agent-tools.md)

- **CLO Atelier** (agent-tool): you want Claude to build a garment in CLO from scratch: pieces, seams, fabric, simulation and export. `id:benproj-clo-atelier`
- **clo3d-mcp** (agent-tool): Claude should drive CLO3D, which you already install on your computer, to swap fabrics, simulate and export. `id:ubani-studio-clo3d-mcp`
- **clo3d-mcp-extended** (agent-tool): you need the widest control of CLO3D from an agent, including grading and fabric layout. `id:adriendelmas-clo3d-mcp-extended`
- **opensew-2 (Blender clothing add-on)** (agent-tool): you want a Blender add-on that drafts flat pattern pieces from a character's measurements, sews them and drapes them on the body. `id:marcellomorettoni-opensew-2`
- **printful-mcp** (agent-tool): Claude should create, publish and manage print-on-demand products and orders through MCP instead of the dashboard. `id:purple-horizons-printful-mcp`
- **printify-mcp** (agent-tool): Claude should create, publish and manage print-on-demand products and orders through MCP instead of the dashboard. `id:tsavo-printify-mcp`
- **clo3d-mcp (Lilbonner)** (agent-tool): you want a CLO MCP whose listener keeps the CLO interface usable while Claude works. `id:lilbonner-clo3d-mcp`
- **fashionINSTA Parametric Patterns MCP** (agent-tool): Claude should generate real DXF sewing patterns and size runs from chat. `id:fashioninsta-pattern-mcp`
- **printify-mcp** (agent-tool): an agent should create Printify products, price them from cost, publish them to Shopify sales channels and render ad creative; a fork of TSavo/printif `id:plaaasma-printify-mcp`
- **The New Black AI MCP connector** (agent-tool): Claude should generate fashion designs and visuals and publish them to a Shopify store from chat. `id:the-new-black-ai-mcp`

### Frameworks, libraries and SDKs (9) - full detail: [print-on-demand-and-fashion/frameworks-libraries-and-sdks.md](print-on-demand-and-fashion/frameworks-libraries-and-sdks.md)

- **DiffCloth** (library): fitting cloth parameters by gradient descent. `id:omegaiota-diffcloth`
- **GarmentCode** (framework): you want sewing patterns defined as Python programs that can be varied and simulated. `id:maria-korosteleva-garmentcode`
- **NvidiaWarp-GarmentCode** (library): you need local GPU cloth simulation for generated garments. `id:maria-korosteleva-nvidiawarp-garmentcode`
- **printful** (sdk): you need a typed client for the Printful or Printify API to script product creation and uploads. `id:siegerts-printful`
- **Printful PHP API SDK** (sdk): you need a typed client for the Printful or Printify API to script product creation and uploads. `id:printful-php-api-sdk`
- **printful-client** (sdk): you need a typed client for the Printful or Printify API to script product creation and uploads. `id:grenovales-printful-client`
- **printify-api** (sdk): you need a typed client for the Printful or Printify API to script product creation and uploads. `id:nasa8x-printify-api`
- **printify-sdk-js** (sdk): you need a typed client for the Printful or Printify API to script product creation and uploads. `id:spencerlepine-printify-sdk-js`
- **printipy** (sdk): you need a typed client for the Printful or Printify API to script product creation and uploads. `id:lawrencemq-printipy`

### Apps, platforms, APIs and websites (58) - full detail: [print-on-demand-and-fashion/apps-platforms-apis-and-websites.md](print-on-demand-and-fashion/apps-platforms-apis-and-websites.md)

- **Caimera** (platform): you need concept images turned into vector sketches, repeat prints and a tech pack in one tool. `id:caimera-ai`
- **Drapewright** (website): you need a free way to see how a pattern drapes in 3D before cutting. `id:drapewright`
- **FashionCraft** (app): you want a free CLO-style app to try 2D pattern, sew and drape workflows without a licence. `id:opopina-fashioncraft`
- **Raspberry AI** (platform): you need placement graphics and prints seen on garments plus a tech pack draft, for a team workflow. `id:raspberry-ai`
- **vitryne** (app): you want a free open-source browser app to draw patterns, sew them and drape them on an avatar as a CLO3D stand-in; needs WebGPU and can be self-hoste `id:h4kken-vitryne`
- **ac9_cloth_retopo** (utility): CLO garments exported as meshes need clean topology for rendering or games. `id:openfashion-labs-ac9-cloth-retopo`
- **Atelia** (platform): you want a prompt-to-sample route through partner factories for a first product. `id:atelia-app`
- **automated_mockups** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:ctdave001-automated-mockups`
- **Beforewear** (platform): you want AI-generated garments whose prints stay locked to the cloth across seams and folds. `id:beforewear-platform`
- **Beforewear MCP server and Python SDK** (api): Claude should put your artwork on a built garment and export per-piece print files through MCP or code. `id:beforewear-mcp-sdk`
- **Botika** (platform): apparel or merch needs model photos without booking models; check that prints and text stay accurate. `id:botika`
- **Browzwear VStitcher API** (api): automating a Browzwear workflow or learning how artwork placement data is exported. `id:browzwear-vstitcher-api`
- **Caimera guide: tech pack from one product image** (website): you want step-by-step instructions for generating a tech pack from an image with Caimera. `id:caimera-tech-pack-guide`
- **Caimera help center: what is Caimera** (website): you want a map of what each Caimera tool does before choosing one. `id:caimera-what-is`
- **Claid.ai** (platform): you sell clothing and want on-model shots from flat or hanger photos, or an API to automate catalog images. `id:claid-ai`
- **CLO 3D** (website): you want the official source for CLO downloads, plans and learning material. `id:clo3d-site`
- **CLO API and SDK documentation** (api): an agent or developer needs the official way to automate or extend CLO3D. `id:clo3d-api-docs`
- **clothink** (platform): you need sketches, mockups and a supplier-ready tech pack for a single product without 3D skills. `id:clothink`
- **Clothink: CLO 3D alternatives** (website): comparing free and paid CLO 3D replacements and their licence limits. `id:clothink-clo-3d-alternatives`
- **Clothware** (app): you want to convert a flat clothing image into a 3D garment through an API. `id:cameronking4-clothware-io`
- **Costumy** (app): you want a lightweight reference for going from 2D pattern pieces to a 3D preview. `id:cdrinmatane-costumy`
- **Custom-Mockup-Generator** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:raj-srikar-custom-mockup-generator`
- **fashionINSTA** (platform): you want pattern, BOM, cost and tech pack automation behind one MCP. `id:fashioninsta`
- **Garment Tool for Blender documentation** (website): you want a Blender-based way to build and simulate garments from pattern curves. `id:garment-tool-blender-docs`
- **Genpire** (platform): you want idea to tech pack to factory quote with built-in vectorize, print file and pattern steps. `id:genpire`
- **Genpire getting started guide** (website): you want Genpire's own walkthrough from idea to downloadable tech pack. `id:genpire-getting-started-guide`
- **Genpire help: what does Genpire do** (website): you need the plain explanation of how Genpire gets from idea to a factory quote. `id:genpire-help-what-it-does`
- **Genpire MCP server reference** (api): Claude should create products and tech packs in Genpire through MCP. `id:genpire-mcp-reference`
- **klo3d** (app): following a very early browser CLO3D alternative project; pre-MVP, so not for production yet. `id:jyee4187-klo3d`
- **Marvelous Designer Python API docs** (api): you need to script Marvelous Designer or learn the API shared in spirit with CLO. `id:marvelous-designer-api-docs`
- **Marvelous Designer: best 3D clothing design software** (website): you want a neutral-ish map of the 3D garment software landscape. `id:marvelous-designer-best-3d-clothing-design-software`
- **Merch Mockup Generator** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:sanjarbek404-merch-mockup-generator`
- **mockup-generator** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:johnanon9771-mockup-generator`
- **PhotopeaAPI** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:yikuansun-photopeaapi`
- **Printful API** (platform): an agent or script should create Printful products and mockups programmatically. `id:printful-api`
- **Printful mockup generator** (platform): you want free, accurate mockups of Printful products. `id:printful-mockup-generator`
- **Printful: what are mockup images** (website): you need Printful's own product mockups to sit beside your 3D garment renders. `id:printful-what-are-mockup-images`
- **Printify AI Mockups** (platform): you sell on Printify and want lifestyle mockups without another tool. `id:printify-ai-mockups`
- **Printify developer API** (api): automating Printify product creation and reading mockups from an agent. `id:printify-developer-api`
- **Printify MCP (official help article)** (website): you want Claude to create Printify products without any API key or code. `id:printify-mcp-official-help-article`
- **Raspberry AI help: Agents overview** (website): you want to learn how to drive Raspberry's agents from a written brief. `id:raspberry-ai-agents-docs`
- **Raspberry AI: Graphics & Placement Prints** (website): you want to see how a graphic or logo placement looks on a garment before production. `id:raspberry-ai-graphics-placement`
- **Raspberry AI: Tech Packs announcement** (website): you want to know exactly what Raspberry's tech pack output contains and how to iterate on it. `id:raspberry-ai-tech-packs`
- **Refabric** (platform): a brand or manufacturer needs design, tech packs and product imagery in one tool. `id:refabric`
- **Seamly** (website): you want downloads and community help for Seamly2D. `id:seamly-site`
- **Seamly2D** (app): you need to draft parametric patterns that regrade automatically for every size. `id:fashionfreedom-seamly2d`
- **Shopify Help: generating content with Sidekick** (website): you want to know what Shopify's built-in AI can already do before buying another app. `id:shopify-help-generating-content-with-sidekick`
- **Skema3D** (platform): you want to compare a chat-driven design to tech pack to factory flow. `id:skema3d`
- **Sparkit** (platform): you want to see a full idea-to-factory fashion agent platform and its MCP, to compare with your own Printify or Printful flow. `id:sparkit-fashion-agents`
- **Style3D Studio** (website): you want a CLO alternative whose agent MCP is built in. `id:style3d-studio`
- **The New Black AI** (platform): you want one account that covers AI design, mockups, tech packs and store publishing. `id:the-new-black-ai`
- **The New Black AI: CLO3D alternatives** (website): picking tools by whether you need simulation, patterns or just product images. `id:the-new-black-ai-clo3d-alternatives`
- **threadforge** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:zyadhajaji-threadforge`
- **TShirt-Design-Tool** (app): you want an open-source t-shirt design editor to start from or to learn how customizers are built. `id:soumya624-tshirt-design-tool`
- **tshirt.designer** (app): you want an open-source t-shirt design editor to start from or to learn how customizers are built. `id:vnxx-tshirt-designer`
- **TShirtDesigner** (app): you want an open-source t-shirt design editor to start from or to learn how customizers are built. `id:luciferreeves-tshirtdesigner`
- **TURNA: 3D clothing in Blender** (website): making drape previews for free in Blender. `id:turna-3d-clothing-in-blender`
- **VirtualThreads** (platform): you need garment mockups or short product videos with your exact print file wrapped on moving 3D clothing - especially proofing all-over prints and co `id:virtualthreads`

### Models, research and datasets (18) - full detail: [print-on-demand-and-fashion/models-research-and-datasets.md](print-on-demand-and-fashion/models-research-and-datasets.md)

- **awesome-virtual-try-on** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:minar09-awesome-virtual-try-on`
- **CatVTON-Page** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:zheng-chong-catvton-page`
- **Deep Fashion3D** (dataset): you need 3D garment examples for training or evaluation. `id:gap-lab-cuhk-sz-deepfashion3d`
- **FabricDiffusion** (model): you want to extract a print or fabric from a photo and apply it to a 3D garment. `id:humansensinglab-fabric-diffusion`
- **FitDiT** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:boyuanjiang-fitdit`
- **GarmageNet** (model): studying generative models that output complete sewing pattern sets. `id:style3d-garmagenet-impl`
- **Garment-Pattern-Generator** (dataset): you need garment sewing-pattern data and code for apparel research. `id:maria-korosteleva-garment-pattern-generator`
- **GarmentDiffusion** (model): you want a diffusion approach to producing sewing patterns. `id:shenfu-research-garmentdiffusion`
- **IDM-VTON** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:yisol-idm-vton`
- **IMAGDressing** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:muzishen-imagdressing`
- **IMAGGarment** (research): researching controllable garment image generation. `id:muzishen-imaggarment`
- **ISP (Implicit Sewing Patterns)** (model): studying how to drape layered garments from learned sewing patterns. `id:liren2515-isp`
- **NeuralClothSim** (model): exploring learned cloth models faster than physics solvers. `id:hbertiche-neuralclothsim`
- **NI-Tex** (model): generating physically based fabric textures for garment meshes from images. `id:sii-hui-ni-tex`
- **OOTDiffusion** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:levihsu-ootdiffusion`
- **opentryon** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:tryonlabs-opentryon`
- **OutfitAnyone** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:humanaigc-outfitanyone`
- **vto-garment-collisions** (model): you want garments to fit bodies without mesh intersections. `id:isantesteban-vto-garment-collisions`

### Learning, examples and other (12) - full detail: [print-on-demand-and-fashion/learning-examples-and-other.md](print-on-demand-and-fashion/learning-examples-and-other.md)

- **AI-Tshirts** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:th3ssalus-ai-tshirts`
- **dropshipjs** (repository): you want a starter storefront or order router for a print-on-demand clothing line. `id:braginteractive-dropshipjs`
- **etsy-engine** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:oguzhankayan-etsy-engine`
- **etsy-store-full-auto** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:28axe-etsy-store-full-auto`
- **headless-dropshipping-starter** (repository): you want a starter storefront or order router for a print-on-demand clothing line. `id:notrab-headless-dropshipping-starter`
- **medusa-plugin-printful** (repository): you want a starter storefront or order router for a print-on-demand clothing line. `id:fsyntax-medusa-plugin-printful`
- **openship** (repository): you want a starter storefront or order router for a print-on-demand clothing line. `id:openshiporg-openship`
- **pod-automation-system** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:kristynamarie99-pod-automation-system`
- **print_on_demand_printify_automation** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:incomestreamsurfer-print-on-demand-printify-automation`
- **printify-studio** (repository): you want a starter storefront or order router for a print-on-demand clothing line. `id:maha-magdy-printify-studio`
- **simple-clothing-store** (repository): you want a starter storefront or order router for a print-on-demand clothing line. `id:kerkkoh-simple-clothing-store`
- **skyprint** (example): you want a worked example of automating print-on-demand listings from generated designs. `id:peppajoke-skyprint`

