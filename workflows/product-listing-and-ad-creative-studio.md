# Product listing and ad creative studio: from one product image to listing, photos and videos

For the owner and agents who sell print-on-demand merch and other products on Shopify (or Etsy, Amazon, TikTok Shop). Start from `routing/topics/product-listing-and-ad-creative.md`. Every tool named here is in `catalog/tools.json`. Hosted-tool facts come from vendor pages and comparison articles checked in October and November 2026; vendors write many of those comparisons, so cross-check. Nothing here was run end to end; test each stage on one product first.

## Short answer
The "upload a product image, get the whole listing" flow exists, but it is split across three kinds of tool, and no single one does everything well:
1. **Listing from photos:** hosted apps such as Synctually (photos to SEO title, description, tags, variants, then publish to Shopify) and Shopify's own Sidekick and Magic (free first-party text and image tools).
2. **Photos:** hosted generators (Photoroom, Pixelcut, Claid, Flair, Botika for on-model, GreenOnion, Zemith) and open-source skill packs and apps (`motiful/product-shots`, `EcomGen`, `MxPage`, `xianyu110/ecommerce-image-skills`).
3. **Videos:** URL-to-video ad tools (Creatify, Topview, Pippit, MakeUGC, Arcads) and open-source studios (`clipforge`, `flowboard`, `omnimux-client`, `atlas-marketing-studio`, `vargHQ/skills`).

For **print on demand** the safest base is still the supplier's own mockups (Printful or Printify) because they match the real print area. AI is best used on top: lifestyle scenes, on-model shots, copy and video. Do not let an AI redraw the print itself.

## What hosted tools can and cannot do
| Need | Good fit | Watch out |
|---|---|---|
| Clean white or studio backgrounds, batch edits | Photoroom, Pixelcut, Claid, Shopify file editor (free) | Cutouts can clip fine edges; check |
| Lifestyle scenes from one photo | Photoroom staging, Flair canvas, GreenOnion, Zemith, AI-Flow (POD), Printify AI Mockups | Small text and detailed artwork can warp; regenerate until the print is exact |
| On-model apparel photos | Claid, Botika, Photoroom, Flair | Make sure the garment colour, print and size stay right; disclose AI models if the marketplace requires it |
| Listing title, description, tags | Synctually, Shopify Sidekick and Magic, agent skills | Review for false claims; do not promise materials or sizes the supplier does not list |
| Video ad from a product link or photo | Creatify, Topview, Pippit, MakeUGC, Arcads; Photoroom video ad maker | AI actors need disclosure; no tool guarantees "viral"; budget credits and expect to try many variants |
| Many SKUs at once | Photoroom API and batch, Claid API, Dynamic Mockups bulk, Printify MCP bulk, skill packs | Test one SKU end to end before a bulk run |

Typical pricing (to check before buying): free tiers exist but are often watermarked or capped; entry paid plans for photo and video tools land roughly between $10 and $40 a month and meter usage in credits; Printify AI Mockups come with Printify Premium; Shopify's media generation was free on all plans for a limited time. Credits often do not roll over.

## Pipeline for one print-on-demand product
1. **Design and print file.** Follow `workflows/concept-to-print.md` and `workflows/garment-design-and-print-placement.md`. Use only art you own or generated with licences that allow commercial use; no brand or character copies.
2. **Supplier mockups first.** Generate mockups in Printful or Printify (their generators and APIs know the true print areas). Batch alternatives: `CTDave001/automated_mockups`, Dynamic Mockups (Shopify app, 1,000+ templates), Photoshop smart-object templates.
3. **Lifestyle and on-model images.** Feed the supplier mockup or a flat lay into a photo tool, or run an agent skill (`product-shots`, `ecommerce-image-skills`, `gpt-image2-ecommerce`, `ecommerce-skills`). Keep a style anchor and reference images (see `workflows/brand-image-and-video-studio.md`). Accept only images where the print matches the file exactly.
4. **Image QA.** Check print position, colour, spelling, logo shape, hands and edges; make main images plain-background where a marketplace requires it; add alt text; set width and height. Keep the supplier mockup as the first or second image so shoppers see the real product.
5. **Listing copy.** Ask Sidekick or an agent for title, description, bullets, tags and alt text from the product facts the supplier gives (material, sizes, care, print method). Use skills for marketplace rules (`nexscope-ai/eCommerce-Skills`, `sealeap-ecommerce-skills`, `amazon-skills` for Amazon). Keep claims factual; include sizing and shipping notes.
6. **Create the product as a draft.** Options: Printify MCP (official connector for Claude, or the community servers `TSavo/printify-mcp` and `Plaaasma/printify-mcp`), Printful API or its MCP entries in the catalog, Shopify's Admin API and AI Toolkit skills (`Shopify/Shopify-AI-Toolkit`, `GeLi2001/shopify-mcp`). Create drafts only; the owner reviews price, images and text before publishing.
7. **Video.** Paste the product link or upload photos into Creatify, Topview, Pippit or MakeUGC for fast drafts, or run a self-hosted studio (`clipforge` for one image to sales video, `flowboard` for node-based product video, `omnimux-client`, `atlas-marketing-studio`, `OpenMontage`). For branded templated clips use Remotion or HyperFrames (`workflows/motion-design-toolkit.md`). Cut vertical versions with the clipping tools (`workflows/youtube-clipping-and-video-automation.md`).
8. **Distribute and measure.** Post natively, schedule with the tools in `workflows/clipping-campaigns-and-ugc-income.md`, track with Shopify analytics and your ad accounts, and keep the best hooks.
9. **Refresh.** Re-run seasonal backgrounds (Printify AI Mockups and Photoroom support seasonal scenes) instead of reshooting.

## Three starter stacks
- **Cheapest, mostly free:** Printful or Printify mockups, Shopify file editor for backgrounds, Sidekick for descriptions, one hosted video tool on its free or entry plan.
- **Agent-driven (Claude Code or Devin):** Printify MCP plus Shopify Admin or MCP in draft mode, `product-shots` or `ecommerce-image-skills` for visuals, `vargHQ/skills` for video, a human approval gate before publish.
- **Self-hosted:** `clipforge`, `EcomGen` or `MxPage`, ComfyUI background replacement, `flowboard`; you bring model API keys and pay per call. Note AGPL-3.0 on several of these.

## Virtual try-on
Open research models exist (`IDM-VTON`, `CatVTON`, `StableVITON`, `Magic-TryOn`, `Any2AnyTryon`, `OpenTryOn` and a curated list). Many research licences are non-commercial, so check each one before using output on a store. Hosted routes (Claid, Botika, Photoroom, Pippit try-on videos) are easier for commercial use; read their terms.

## Honest limits
- "Viral" is not something a tool can promise. Plan many short variants and learn from results.
- AI image models still change text, logos and fabric detail. For POD, the real print must match the picture or you create refund and review problems.
- Marketplaces have image and AI-disclosure rules (Amazon main image, Etsy, TikTok). Read them first.
- Credits are consumed on every regeneration; set a monthly cap.

## Cautions
- Treat product and customer data as private; do not upload unreleased designs to tools whose terms allow training on uploads.
- Disclose AI-generated people and voices where platforms or law require it; never imitate a real person or brand.
- Use only footage, music and fonts you may use commercially.
- Do not publish products, change prices or run ads without the owner's approval. Keep API tokens out of the repo and chat.
- Tools in this catalog are links, not installs; check licence, security and cost upstream.

## Agent hand-off prompt
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/product-listing-and-ad-creative.md, workflows/product-listing-and-ad-creative-studio.md, workflows/concept-to-print.md and workflows/brand-image-and-video-studio.md in https://github.com/SacredRebel/Tools-skills. I sell print-on-demand merch (Printful or Printify) and other products on Shopify. For ONE product (a basic tee with our design) give me a TOOL PLAN covering: supplier mockups, lifestyle and on-model images, image QA, listing title and description and tags, creating the product as a DRAFT through Printify MCP and Shopify, and a short vertical video. For every need name the chosen tool, why, cost model, a fallback and a "Considered and rejected" line. Do not publish, pay, install or spend credits beyond a free trial without my approval, and disclose any AI-generated people.
```
