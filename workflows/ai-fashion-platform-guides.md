# Guide: using AI fashion platforms (Caimera, Raspberry AI, Genpire, Beforewear, The New Black AI, fashionINSTA)

For agents and for the owner. These are commercial services described from their own pages and help docs. Capabilities, prices and credits change, none were tested here, and exports must be checked against the print-on-demand provider's template before upload. All are entries in `catalog/tools.json`.

## Which one for which job

| Job | Best fit | Why |
|---|---|---|
| Turn a concept image into an editable vector sketch or repeat print | Caimera | Image to Sketch gives SVG with editable strokes; Print Designer makes seamless repeats; exports SVG, TIFF, layered PSD |
| Vectorize, make print files, patterns, embroidery files from one chat, then a factory quote | Genpire | Its chat lists vectorize, print file, pattern, embroidery file, Pantone match, tech pack and Request Quote; has an MCP server |
| Placement prints and graphics seen on garments, colorways, team workflow | Raspberry AI | Graphics and Placement Prints, Prints and Patterns, tech pack draft; integrates with Pantone, Browzwear, Shopify; no MCP found |
| Artwork on flat pieces of a built garment, print files per piece | Beforewear | MCP and Python SDK, PNG per piece at 150 dpi |
| Designs and visuals published to Shopify from chat | The New Black AI | MCP connector, API, CLI |
| DXF patterns and size runs from chat | fashionINSTA | MCP, DXF export, grading |

## Caimera
1. Create a free account at `caimera.ai` (no card). Tools: Sketch to Image, Image to Sketch, Print Designer, Recolor, Tech Pack, Workflows.
2. Concept to vector: upload the concept in Image to Sketch, edit the line drawing, download SVG. Use it as a starting point and clean it with the vector workflow (`workflows/concept-to-print.md`).
3. Prints: use Print Designer to extract a print from a garment photo, make it a seamless repeat and apply it to a garment. Download SVG, TIFF or layered PSD; image downloads offer 72, 150 or 300 DPI.
4. Tech pack: set up the materials library and your measurement (POM) sheet under Tech Packs, upload one product image, choose your template, edit, export PDF or AI. Guide: `help.caimera.ai/en/article/how-to-create-a-complete-tech-pack-from-a-single-product-image-1q1hy2o`.
5. Workflows can be chained for batches, including from Claude or ChatGPT (MCP is mentioned by Caimera; confirm access and plan with them).

## Genpire
1. Free to start at `genpire.com` (no card). Describe the product or upload sketches, logos, prints or fabric photos; add Brand DNA so palette and finishes stay consistent.
2. The assistant chat can start from a SKU, make a print file, vectorize an image, make a pattern, make an embroidery file, match Pantone colours, build a moodboard and make a tech pack.
3. Review the generated tech pack (it is an editable draft), refine, export PDF, Excel or SVG.
4. Request Quote sends the pack to selected manufacturers for sample or bulk.
5. For Claude: connect Genpire's MCP server (OAuth). Tools include `create_product`, `apply_brand`, `make_tech_documents`, `write_description`, `explore_ideas`. Design tools use part of plan usage. Reference: `genpire.com/integrations/ai-assistants/developers`. Guide: `genpire.com/guide`.

## Raspberry AI
1. Start at `raspberry.ai` (book a demo or get started; plans are credit based and sized to teams).
2. Describe a result and an Agent plans and runs it on a Board: lifestyle shot, on-body render, colorways in parallel. Docs: `raspberry.ai/help-docs/user-guide/boards/agents-overview`.
3. Graphics and Placement Prints: draft a placement graphic and see it on the garment. Prints and Patterns: build seamless repeats and recolor.
4. Tech Packs: from product imagery, generate multi-view flats, colorways, callouts, artwork page, POM and BOM; edit page by page; export PDF, PNG or JPEG. Raspberry states a team still finishes editable vectors and final measurements in Illustrator or a PLM.
5. Colors: native Pantone and Coloro pickers keep the code through export.

## Beforewear, The New Black AI, fashionINSTA
See the "All-in-one AI platforms" section of `workflows/garment-design-and-print-placement.md`.

## Using them with print on demand
- Use these to design, vectorize and check; then upload files that match the Printify or Printful template for the exact product. Provider limits (print area, DPI, file type) always override the platform's defaults.
- Keep one folder per design: concept, vector, print file at provider size, mockup, tech pack.
- Check usage rights and AI-disclosure rules for generated imagery (Caimera notes EU labelling rules from August 2026).
