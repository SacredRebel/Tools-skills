---
name: property-showcase-tour
description: Build a one-page website where visitors hover over houses, see type, bedrooms and price, step inside, move between rooms with a mini map, and switch floor finishes.
---
# Showcase tour

Method seen in a reel by @mattxwebb (see `../../../research-briefings/property-reels-dec-2026/`). The creator's own build was not shown; this is a rebuild of the visible behaviour.

## Inputs
- One wide overview image of the development (drone photo or render).
- Per house: name, type, bedrooms, price.
- Per room: one image, and one image per floor finish if finishes can change.
- A floor plan image or room positions for the mini map.
- Permission to show all of it (see `../../_shared/honesty.md`).

## Process
1. Fill `tour.example.json` with the real houses, rooms and positions (percent of the image).
2. Run `python tour.py tour.json tour.html`.
3. Open `tour.html`. Check every hotspot, door and finish.
4. Test on a phone. Keep images under about 500 KB each.

## Making the images
Real photos are best. From plans: model in Blender or a home design tool and render each room once per finish. AI-edited photos must be labelled as illustrations and checked against the real room.

## Going further
Pannellum or Photo Sphere Viewer for 360 rooms; three.js for a walkable 3D model; Gaussian splats from a phone video for a real captured interior.

## Outputs
`tour.html` beside the images in `properties/<name>/tour/`.

## Check
Owner clicks every house and room. Prices and bedroom counts match the source. No broken image.
