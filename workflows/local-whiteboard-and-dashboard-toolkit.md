# Local whiteboard, infinite canvas and drag-and-drop dashboard toolkit

Use this guide when the task is to build a local-first whiteboard, an infinite canvas, a node editor, a draggable dashboard, or a chat-controlled visual workspace. It favors MIT/Apache-licensed building blocks that can be embedded or studied without accepting a production license key.

These are catalog links, not installed tools. Do not download, install, execute or copy a repository wholesale without the owner's approval. Prefer official upstream documentation and package registries, pin versions, review licenses, and treat examples as reference material.

## Recommended default stack

For a local React + TypeScript app with chat, use this combination unless the brief says otherwise:

1. **Excalidraw** (`excalidraw-excalidraw`) when you want a complete, free, MIT-licensed whiteboard editor immediately. Embed `@excalidraw/excalidraw`, persist `elements`, `appState` and `files` from `onChange`, and use element `customData` for ids or links into the chat/agent model. Self-host its font assets for a truly local app.
2. **React Flow / xyflow** (`xyflow-xyflow`) when the whiteboard is mostly structured objects: cards, agents, files, sticky notes, workflow steps, linked ideas, diagrams, or nodes with ports. It is the best default for an agent-operated canvas because every object has an id, type, position, dimensions and serializable edge data.
3. **dnd-kit** (`clauderic-dnd-kit`) for dragging from a sidebar or palette, sortable lists, kanban columns and accessible keyboard drag-and-drop. Do not use it as the infinite canvas pan/zoom engine.
4. **Yjs** (`yjs-yjs`) when the document must be local-first or collaborative. Model the board document as shared data, persist locally (for example IndexedDB or a local sync process), and keep ephemeral view state such as camera position, selection and dragging out of the shared document until commit.
5. **react-grid-layout** (`react-grid-layout-react-grid-layout`) for a React dashboard mode with draggable/resizable tiles and responsive breakpoints. Use **gridstack.js** (`gridstack-gridstack-js`) instead when you need framework-agnostic embedding or stronger mobile/touch behavior.
6. **perfect-freehand** (`steveruizok-perfect-freehand`) when you need high-quality freehand strokes in a custom React Flow or Konva canvas. It generates stroke outlines, not a full editor.
7. **Moveable** (`daybrush-moveable`) when you need freeform object manipulation: drag, resize, rotate, scale, warp, group and snap. Use it for absolutely positioned whiteboard objects, not ordinary sortable lists.

A pragmatic first build is: React Flow for structured objects + dnd-kit for palette/list dragging + perfect-freehand for pen strokes + Yjs for document state + react-grid-layout for a separate dashboard mode. Excalidraw can replace most of the drawing layer if its editor model fits the product.

## Choose by product shape

| Product shape | Start with | Why |
|---|---|---|
| Complete free whiteboard now | Excalidraw | MIT, polished editor, embeddable React component, export/open JSON format. |
| Structured cards, nodes, arrows, workflow canvas | React Flow / xyflow | Best balance of power, maintenance, TypeScript support and serializable state. |
| Custom 2D editor with unusual rendering | Konva | Scene graph, events, transforms, dragging and export over HTML canvas. |
| Object-based image/design editor | Fabric.js | Mature interactive object model and SVG/canvas conversion. |
| Visual programming editor with sockets | Rete.js or React Flow | Rete is explicit visual-programming infrastructure; React Flow is often easier for modern React products. |
| Diagram editor reference or draw.io compatibility | draw.io + next-ai-draw-io | Mature diagram surface and existing AI-chat editing reference. |
| Full product reference for whiteboard + documents | AFFiNE | Useful architecture reference, but license boundaries need care. |
| Dashboard with rearranging widgets | react-grid-layout or gridstack.js | Serialization, collision handling, resizing and responsive layouts already solved. |
| Kanban/sortable panels/palette drag | dnd-kit | Modern sensors, accessibility, keyboard support and framework adapters. |
| Freeform drag/resize/rotate handles | Moveable or interact.js | Direct manipulation primitives without buying a whole editor. |
| Pan/zoom/pinch viewport | react-zoom-pan-pinch | Focused viewport control for DOM content. |
| Hand-drawn visual style | rough.js or Excalidraw | rough.js renders sketchy primitives; Excalidraw is the complete editor. |
| High-quality pen input | perfect-freehand | Pressure-sensitive stroke polygons suitable for SVG/canvas rendering. |
| Local-first/offline collaboration | Yjs or Automerge | CRDT data model, local persistence and sync architecture. |

## The license decision: tldraw

`tldraw` is technically one of the strongest infinite-canvas SDKs, but it is **not a normal permissively licensed open-source dependency** for production use. The SDK is source-available and production use may require a license key, trial terms, a commercial agreement or a watermark depending on the current terms. Its starter kits may have different licenses.

For this local-first project, do not make tldraw the default unless the owner explicitly accepts its licensing path. Prefer Excalidraw when a complete whiteboard is needed, React Flow when a structured canvas is needed, or a custom Konva/Fabric.js composition when full control matters.

AFFiNE also needs care: most editor/client code is MIT, while backend/enterprise parts have separate terms. Treat it as an architecture reference, not as a repository to copy indiscriminately.

## Recommended architecture for a chat-controlled whiteboard

### 1. Keep three kinds of state separate

- **Document state:** durable board objects, text, connectors, assets, dashboard tiles, operation history. Serialize this; optionally store it in Yjs or Automerge.
- **Session state:** current tool, selection, camera, zoom, drag preview, pointer position, panel sizes. Usually local-only and ephemeral.
- **Agent/chat state:** messages, proposed operations, approvals, generated asset references. Keep links to document object ids rather than embedding large object copies in chat.

### 2. Make agent actions semantic operations

The chat agent should not paint pixels directly. Have it propose operations such as:

- `createStickyNote`, `createCard`, `createShape`, `createText`, `createImage`
- `updateObject`, `moveObject`, `resizeObject`, `rotateObject`
- `connectObjects`, `disconnectObjects`, `groupObjects`, `ungroupObjects`
- `createDashboardTile`, `moveTile`, `resizeTile`
- `arrangeAsGrid`, `arrangeAsFlow`, `summarizeSelection`, `exportBoard`

Validate and apply these operations through one command layer so undo/redo, persistence and collaboration all see the same changes.

### 3. Start serializable before collaborative

Build single-user persistence first: JSON document export, autosave, local IndexedDB/SQLite/file-backed storage and undo/redo. Then add CRDT sync only if multi-device or multi-user editing is required. Collaboration is a distributed-systems feature, not just a websocket.

### 4. Use the right coordinate system

Infinite canvases need world coordinates for document objects and screen coordinates for UI. Never store object positions in pixels relative to the current viewport. React Flow already gives nodes a serializable flow coordinate model; a custom Konva/Fabric canvas must implement this separation deliberately.

### 5. Treat performance as a design constraint

For hundreds or thousands of objects, avoid rendering every item as a complex React component. Use viewport culling, canvas rendering, shape caching, coarse drag previews and commit-on-drop state updates. React Flow is suitable for moderate structured canvases; Konva/Fabric are better when rendering itself is the bottleneck.

## Build plan

1. **Prototype the object model.** Define `BoardObject`, `Edge`, `Asset`, `Viewport`, `Operation` and `BoardDocument` TypeScript types before choosing every UI detail.
2. **Build the structured canvas.** Use React Flow for nodes and edges; add custom node types for notes, cards, files, images, agent outputs and dashboard embeds.
3. **Add palette and sorting interactions.** Use dnd-kit for dragging object templates from a sidebar and for kanban/list arrangements.
4. **Add direct manipulation.** Use React Flow's built-in node dragging/resizing where sufficient; add Moveable only for freeform non-node objects or advanced rotation/warping.
5. **Choose the drawing path.** Either embed Excalidraw as the drawing surface, or implement a custom pen layer with perfect-freehand over the canvas. Do not build pressure-sensitive stroke smoothing by hand.
6. **Add dashboard mode.** Render saved board/dashboard data into react-grid-layout or gridstack tiles. Keep dashboard layout as part of the document, separate from freeform canvas positions.
7. **Persist locally.** Autosave the document, expose export/import JSON, and make file assets content-addressed or id-addressed rather than embedding duplicates.
8. **Wire the chat agent to operations.** Let the agent inspect a compact scene graph and propose validated operations. Show diffs or previews for destructive or large rearrangements.
9. **Add collaboration only when needed.** Introduce Yjs or Automerge behind the document store interface. Sync committed object operations and presence separately.
10. **Test worst cases.** Long text, tiny/large boards, images, undo/redo during drag, zoomed-out edits, offline reload, corrupted documents and partial sync.

## Reference implementations to study

- **Excalidraw**: scene serialization, tool design, export/import, custom data, local assets and editor UX.
- **React Flow examples/docs**: controlled flows, custom nodes, edge models, minimap/controls and Yjs multiplayer patterns.
- **next-ai-draw-io**: an existing chat-driven diagram editor and MCP/server integration pattern.
- **AFFiNE**: product-level integration of docs, whiteboard, local-first storage and blocks; respect mixed licensing.
- **draw.io**: mature diagramming behavior, format compatibility and editor depth.
- **flowboard**: product-specific infinite canvas where nodes represent generation steps.
- **Whiteboard AI Tutor**: simple example of an AI using a whiteboard as its explanatory surface.

## Rejected or secondary options

- **Drawflow**: simple and MIT, but less active and less capable than React Flow or Rete for a new serious canvas.
- **react-rnd**: useful for small draggable/resizable windows, but react-grid-layout, Moveable or interact.js cover the stronger use cases.
- **interact.js**: excellent low-level gestures, but usually more manual than dnd-kit or Moveable in a React product.
- **Automerge**: strong local-first CRDT; choose it when document history/repo-style branching matters. Yjs is usually the more direct fit for collaborative canvas editing.
- **Building everything from scratch**: reject unless rendering/control requirements are unusual. The hard parts are gestures, hit testing, serialization, accessibility, undo, persistence and collaboration.

## Minimum quality gates before calling the app usable

- Import/export a board as JSON and reload it exactly.
- Undo/redo object creation, movement, resize, connection and deletion.
- Drag from palette to canvas and rearrange dashboard tiles.
- Pan/zoom without corrupting stored object coordinates.
- Persist and restore camera, selection-independent document state, assets and chat-linked object ids.
- Validate every agent operation against the schema before applying it.
- Display license/status notes for embedded third-party components.
