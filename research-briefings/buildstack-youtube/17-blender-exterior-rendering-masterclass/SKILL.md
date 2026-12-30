---
name: blender-exterior-archviz
description: Produce a hero exterior architectural render in Blender from architect floor plans — plan tracing, shell modeling without UV unwrapping, GPS-accurate sun, instanced vegetation, volumetric clouds, Cycles passes, and non-destructive Photoshop finishing. Use when visualizing concept houses, lot studies, or investor-grade exteriors from DWG/DXF/PDF plan sets. Distilled from the iMeshh Blender 4.0 Exterior Archviz Masterclass (youtube e-Ql-bMa9So) with vendor-library dependencies removed.
version: 1.0
source-video: https://www.youtube.com/watch?v=e-Ql-bMa9So
source-briefing: research-briefings/buildstack-youtube/17-blender-exterior-rendering-masterclass/index.html
---

# Blender Exterior Archviz — plans to hero render

End-to-end production of **one finished exterior architectural image**: the deliverable is a single hero render, not an animation, a model package, or BIM data. Every efficiency decision below assumes that scope.

## Prerequisites

- Blender 4.x installed (workflow recorded on 4.0; verify version-specific behavior per the failure modes below before assuming 5.x parity)
- Architect's plan set: DWG or DXF linework **plus the PDF sheets** — the PDF carries heights and line-meaning that linework does not
- Basic Blender fluency: extrude, snap, edit mode, shader editor, modifiers. This is not a beginner procedure.
- A small asset kit assembled **before starting** (see step 0) — do not improvise asset sourcing mid-project
- Optional: Photoshop, Photopea (free), or Affinity (free) for post-production; any image editor with curves/levels/masks covers most of it
- Hardware reality check: the reference production ran on an RTX 3070 8GB and hit its VRAM wall — expect to triage, not to brute-force

## Step 0 — Asset kit (one-time, reusable forever)

Assemble before the first project so no step below depends on a paid library:

1. **Windows/doors**: 3–5 parametric or pre-made units (Poly Haven, ambientCG, or self-modeled once and instanced)
2. **Trees**: 3–5 broadleaf species with a shared leaf material slot design; 2–3 bushes (hydrangea/oleander-like)
3. **Grass**: any geometry-nodes lawn scatter — free or self-built per step 9
4. **Textures**: plaster/stucco 4K, oxidized metal, wood planks, dirt/grunge overlays (ambientCG / CC0 Textures)
5. **Interior silhouettes**: one sofa, one dining set, one bed, curtain panels, one pendant lamp
6. Optional props: umbrella, deck chairs, one playful accent object (the "flamingo rule" — step 12)

## Procedure

### Stage 1 — Plan intake (15–30 min)

1. Convert DWG→DXF online if needed; enable Blender's bundled **Import DXF** add-on; import.
2. Separate/join pieces into logical drawings; align floors/elevations with snapping set to **Active element**; rotate elevations upright onto their planes.
3. Open the PDF alongside. Read the line conventions: dashed/checkered = walls above, solid = floor-level. Record heights in a scratch note: floor-to-ceiling, door heights, band heights, balcony drops. **Never invent a height.**
4. Decide the four shell parts: bottom floor / middle / upper / top. You will model them as separate overlapping volumes — overlaps hide inside wall thickness.

### Stage 2 — Shell modeling (the long quiet hour)

5. Collapse a mesh to one vertex. Extrude (E) it along the plan's wall lines in top view, **snapping a vertex at every window and door edge** — openings must exist as vertices now; cutting them later is far slower.
6. Extrude wall loops upward to elevation heights (reference project: 2.8 m floors, 2.2 m upper band, 0.8 m parapet bands, 2 m doors, balcony −0.15 m).
7. Fill faces with F; floors/ceilings filled from wall perimeters after walls stand. N-gons are acceptable — nothing deforms.
8. Join the shell (Ctrl+J); small Bevel modifier (~few mm, 3 segments); Clamp Overlap **off** if artifacts appear; shade auto-smooth / harden normals.
9. **Normals audit with the face-orientation overlay** — blue out / red in; flip red interior faces (Alt+N) or recalculate (Shift+N). Do this before lighting, or lighting will find it for you.
10. Box-projection UV substitute: on every shell texture set projection **Box**, feed vector from Texture Coordinate **Generated** — textures flow continuously across disconnected pieces with zero unwrapping. Audit one object per material; switch stretchers to **Object** coordinates.

### Stage 3 — Openings and ground (30–60 min)

11. Append window/door units; scale non-uniformly into the traced openings; rotate/snap. Camera-visible accuracy only. On client jobs, request manufacturer models — library stand-ins are visualization, not documentation.
12. Ground: trace plot outline, fill, duplicate as cutter. **Trace only the ground-floor wall line** for the cutter (upper floors overhang). Flatten (S,Z,0), extrude down, boolean once → deck strip, grass field, exact building footprint.
13. Retopologize ground to quads (Quad Remesher ~500, or manual edge loops) **before any displacement** — n-gons and long triangles warp under displacement.

### Stage 4 — Sun, sky, camera (20 min)

14. Enable **Sun Position**; paste the project's city GPS coordinates; add sun lamp as sun object; rotate north to the plan's north arrow. **For client/investor work this is non-negotiable** — sun through a north facade destroys credibility. (Hand-aiming is acceptable only for fictional/invented sites.)
15. World: fresh world, **Sky Texture (Nishita)** into background. Verify seasonal behavior (time/date scrubbing).
16. Camera: **50 mm**, 1920×1080 to start. Frame by flying; use **lens shift**, never tilt — verticals must be perfectly straight. Tilted verticals read as instantly unprofessional.
17. Time of day: late afternoon — main facade lit, secondary in shade. Reject both flat all-lit and full-backlight. Sun size ~1.5 for slightly soft shadows; balance sun vs background intensity independently.

### Stage 5 — Vegetation (30–60 min)

18. Fence/boundary **before** trees — the fence line determines what trees must hide. Curve-driven fence or simple repeated panels along the plot.
19. Trees as **collection instances**: one tree per collection, pivot offset to trunk base; duplicate instances with rotation/scale variation. Half-buried trees read as hedges — free variety.
20. Matte-black planes behind the treeline create perceived forest depth.
21. **Reflection trees**: place trees outside frame, high enough to appear in the glazing — glass with nothing to reflect reads dead. Group background/reflection-only vegetation into a collection you can hide in viewport but keep in render.
22. Leaf variation: one shared leaf material across all trees; **Object Info Random → Noise Texture 4D → Multiply/Add → Hue/Saturation hue input** before base color; plug into the translucency color too. Multiply controls spread, add centers (0.5 = unchanged), W scrubs the seed. Pull the greens back from the extreme.

### Stage 6 — Grass and displacement (20 min)

23. Attach grass scatter to the ground patch. Defensive order: modifier off → density low (~250) → viewport display Box → join (Ctrl+J) → enable.
24. **Camera culling retrofit** (works on any GN scatter): copy the triad **Camera Culling → Delete Geometry → Switch** into the graph; original geometry through Delete Geometry; final node into Switch; Switch to output; assign the render camera in the culling node. Keep the Switch for disabling when camera moves need offscreen geometry.
25. Density up for final (~500), viewport off again. Reduce ground subdivision once faces suffice.
26. Displacement in small doses: 0.1 too much, 0.05 close, **0.075** sweet spot in the reference scene. If increasing displacement drives the object *downward* (Blender 4.0-era regression), disable the first node at the start of the lawn's GN chain to re-baseline to zero — verify this behavior on your Blender version before trusting it.

### Stage 7 — Interior through glass (30–60 min, but only what glass reveals)

27. Floors: plank generator or array; join to slab, delete source; rotate 90° if direction wrong; plank width ~0.25 m.
28. One kitchen run, one sofa silhouette, one pre-dressed dining set, beds upstairs, framed art on big empty walls. Delete anything the camera cannot see.
29. **Curtains at every visible window** — the single highest-impact interior realism cue; a "blowing" variant at any open window.
30. Lamps: Use Nodes → **Blackbody 3800 K**, strength ~20 where a lamp must visibly contribute.
31. Balcony glass railing and wood-slat paneling: curve-driven assets or simple extrusions along the edge curves.

### Stage 8 — Water, clouds, planting (30–45 min)

32. Pool: water plane + Volume Absorption density ~5 tinted blue — deeper reads darker/bluer. Add steps to make the gradient legible.
33. Caustics if wanted: cast on water, receive on pool, shadow caustics in world settings; sun size controls sharpness. **Absorption and caustics conflict — water goes black; choose per shot.** Caustics off if invisible in framing.
34. Clouds: cube scaled ~50,000 × 50,000 × 2,000 m at ~3,000 m altitude; display Bounds; **clip end 100,000 m on viewport AND camera** (camera-only omission = black sky). Material: no surface, **Volume Scatter density 0.006**; 4D noise (W 100, detail 25, roughness 0.66) → Color Ramp **Constant**, black close to white; Ctrl+T mapping → **Object** coordinates, scale ~25,000, object scale applied. Scrub W to audition skies; pipe noise into surface temporarily while tuning.
35. Planting: scatter planes keyed to vertices; Mesh to Points → Instance on Points; Collection Info (Separate Children, **Pick Instance**) from a species collection; random scale **0.75–1.0**; random rotation **Z-only 0–6.283 rad** (X/Y zero — no leaning); duplicate the plane to reuse the graph along fences.

### Stage 9 — Detail materials (20–30 min)

36. Roof edge metal: duplicate edge strips → delete faces → edges to curve; cube-model a small profile, convert to curve; Bevel Object sweep. Backwards sweep → rotate profile 180°; bad segment → Ctrl+T tilt 180°; Alt+S scales sweep.
37. Plaster: 4K, Box/Generated at scale ~0.75. Edge wear: **Ambient Occlusion + grunge mask** multiplied into base color. **Restrain dirt** — new buildings are mostly clean; enough to break uniformity, no more. Interior gets a separate clean material on real jobs.
38. Near-black, never pure black for frames/plastics (#000000 does not exist in nature).
39. Reflection trees casting interior shade: disable their shadow casting in ray visibility, keep them in reflections.

### Stage 10 — Render configuration (15 min)

40. ~**250 samples at 200%** render size (adjust to hardware); bounces high (32) unless render time explodes; clamping 0.
41. VRAM triage when at the wall: Simplify on, max subdivision **0** viewport+render, max texture size **2K** — accept the compromise or restructure the scene; decide consciously.
42. Color management: **AgX** (4.0+); evaluate looks (Punchy vs Base Contrast); exposure up as needed (~+0.5 in reference).
43. Output **TIFF 16-bit**. Passes: Mist, Glossy Direct/Indirect, Transmission Direct/Indirect, **Cryptomatte Object** — skip legacy object/material index passes if using Cryptomatte.
44. Mist calibrated to the scene: measure span (Measure tool), set depth beyond it (114 m measured → 150 m depth), start ~1 m.
45. **Use a File Output node** so every pass saves automatically at render end — manual export is the documented regret.

### Stage 11 — Post-production (30–60 min + overnight)

46. TIFF into Photoshop; layer → **Convert to Smart Object** → Filter → **Camera Raw Filter** (non-destructive throughout).
47. Curves: lift shadows slightly, upper mids follow, black point up a smidge — misty filmic blacks; second point-curve for contrast control.
48. Basic: temperature ~−2 if too warm; brightness up then highlights down; Vibrance slightly down, saturation careful.
49. Detail: modest sharpening; Effects: small grain + vignette; Calibration: shadows toward blue, highlights toward orange (orange/teal), then **Color Mixer** repairs individual hues pushed too far.
50. Mist pass layer ~**87% opacity**; Alt-click eye to solo-evaluate; Levels on top controls mist depth direction.
51. Masks: Ctrl+click copy, Alt+click into adjustment-layer mask, Ctrl+V paste, **Ctrl+I invert** if backwards, brush cleanup. Sky by subtraction if no alpha pass exists. Pool: blue Solid Color in **Color** blend mode at low strength + darker Levels — darker and less saturated won in the reference. Reversals are normal — try, compare, abandon.
52. **Export masks under Standard view transform** — under AgX/Filmic the whites export gray and the matte is ruined. (If re-exporting masks is needed, do it in Blender before post.)
53. **Walk away.** Review next morning with fresh eyes — color fatigue hides exactly the problems you most need to see. Non-destructive chain = cheap revisions.

## Failure modes and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Render sky black despite visible clouds in viewport | Camera clip end left at default | Camera AND viewport clip end ≥ 100,000 m |
| Pool water solid black | Caustics enabled while absorption active | Choose one per shot — they conflict |
| Ground sinks when displacement increases | 4.0-era GN displacement regression | Disable first node in lawn GN chain (verify per version) |
| Textures stretched on one shell piece | Generated coords are bounding-box-relative | Switch that object to Object coordinates; apply scale |
| Dirt everywhere, "very old building" | Edge-wear/grunge blend too strong | Pull blend back — grime is garnish |
| Windows read as dead white mirrors | Nothing behind camera to reflect | Reflection trees/objects outside frame |
| Instances lean sideways | X/Y rotation not zeroed in random vector | Z-only rotation, 0–2π |
| Exported masks have gray whites | Exported under AgX/Filmic | Switch view transform to Standard before saving |
| Grass vanishes when camera moves | Camera culling left on for animation/multi-angle | Use the Switch — culling is per-shot |
| VRAM exhausted before render | 8GB wall with dense scatter + 4K textures | Simplify: subdiv 0, textures 2K, culling on, instances everywhere |
| Joined floor generator stopped updating | GN dependency stale after Ctrl+J | Toggle the modifier off/on |
| Cloud noise tiling tiny/huge | Object scale not applied | Apply scale on the cloud slab, then trust mapping |

## Common mistakes (observed in the source, kept here as warnings)

- **Cutting window openings after the shell exists** instead of vertex-tracing them — an order-of-magnitude slower path.
- Tracing upper-floor footprints into the ground boolean — the building floats; ground floor only.
- Tilting the camera and fixing verticals "later" — shift exists; use it in-camera.
- One material on the whole shell including interior — fine for distant glass, wrong for real client work.
- Hand-aiming the sun on a real site because it looks nicer — the course does this only because its house is fictional, and says so.
- Shipping the same evening — the instructor himself flags his own color fatigue and re-reviews next day.
- Letting the asset library substitute for understanding: copy-pasting the culling cluster without knowing what Delete Geometry does is the exact dependency this skill's step 24 exists to remove.

## Verification

The reference production of this procedure is fully documented with frame evidence in the companion briefing (`index.html`, section s5–s6), including the mistakes (black pool water, gray mask whites, displacement regression) caught and fixed on camera. When in doubt about a value, the briefing's per-chapter extraction outranks this summary.
