---
name: react-three-fiber-product-configurator
description: Build a browser-based 3D product configurator with React Three Fiber — gltfjsx-decomposed product meshes, PBR material/texture switching, color swatches, variant visibility, constrained showroom presentation and DOM controls driven by shared React state. Extracted from Wawa Sensei's 3D Product Configurator tutorial, with exact failure modes and modernization guidance.
version: 1.0.0
source_video: https://www.youtube.com/watch?v=LNvn66zJyKs
source_repository: https://github.com/wass08/chair-configurator-three-js-r3F-tutorial
video_time_commit: f23350600f0b84bef3ba342c62da59e3da6517c4
software_version_tag: video uses React 18.2 / three 0.146 / @react-three/fiber 8.9 / @react-three/drei 9.40 / Vite 3.2; modern implementation should use the matched current React+R3F major line
keywords: [react-three-fiber, threejs, drei, gltfjsx, product-configurator, pbr-textures, ecommerce, react-context, vite, webgl]
---

# React Three Fiber Product Configurator

Standalone operating procedure for building the configurator architecture demonstrated in Wawa Sensei's tutorial: a WebGL product scene controlled by ordinary DOM UI through shared React state. Follow it mechanically. The tutorial is excellent for architecture and beginner failure modes; it does **not** cover production e-commerce, accessibility, mobile UX, performance optimization, testing or deployment.

## When to use

Use this skill when you need:

- a 3D product viewer where users change finishes, colors, materials or mutually exclusive geometry variants;
- a React/three.js prototype for windows, doors, tiles, furniture, fixtures, hardware or other configurable products;
- a lightweight presentation shell for an existing glTF/GLB model;
- a reference implementation of the `state provider above Canvas + DOM controls` pattern.

Do **not** use it as the complete pattern for cart/checkout, SKU/pricing logic, BIM extraction, floor-plan generation or photorealistic rendering. Those are separate layers.

## Prerequisites

- Working knowledge of React components, hooks and `useState`/`useContext`.
- Node.js installed. For modern Vite, use Node 20.19+ or 22.12+; verify against the current Vite docs.
- A glTF/GLB product model with meaningful node names. The tutorial model has nodes `Chair`, `Cushion`, `Legs1`, `Legs2`.
- Texture sets organized by material, with normal/roughness/AO maps at minimum. The tutorial uses Leather 008 and Fabric Knitted 006 from 3dtextures.me. Free 3dtextures.me downloads are stated by the site as CC0; verify the license of any other texture source.
- `gltfjsx` available through `npx` (no permanent install required).
- A decision up front:
  - **Historical reproduction:** copy the video-time `package.json` and `yarn.lock`, install exactly, expect old-browser-era tooling.
  - **Modern implementation:** scaffold a current Vite React app and use the matched current React/R3F/drei major line. At capture, fiber 9/drei 10 pair with React 19; fiber 8 pairs with React 18. Do not mix them accidentally.

## Core architecture

```text
App
└─ ProductConfigProvider              ordinary React state owner
   └─ div.App                         full viewport shell
      ├─ Canvas                       WebGL root; no DOM children
      │  ├─ color/fog background
      │  └─ Experience
      │     └─ PresentationControls
      │        ├─ Stage
      │        │  └─ Product          gltfjsx-generated editable meshes
      │        └─ reflective floor
      └─ Configurator                 ordinary DOM overlay, sibling of Canvas
```

The decisive rule: **DOM UI cannot live inside `<Canvas>`**. Put the provider above both the Canvas and the configurator panel so both read the same state.

## Procedure A — exact historical reproduction

Use this only to reproduce the tutorial faithfully or compare behavior. Do not treat these versions as current recommendations.

1. Copy the video-time `package.json` and `yarn.lock` from `source/upstream-video-src/` into an empty folder.
2. Use a Yarn 1-compatible install because the lockfile is a v1 lockfile. One reproducible route is:

   ```bash
   corepack enable
   corepack prepare yarn@1.22.22 --activate
   yarn install --frozen-lockfile
   ```

   If Corepack/Yarn 1 activation fails on your machine, inspect the lockfile and install the exact versions with another package manager; do not casually upgrade if your goal is historical fidelity.

3. Copy the complete non-texture video-time source tree from `source/upstream-video-src/` (omit only the archive metadata files `COMMIT.txt` and `TEXTURE-MANIFEST.txt`). It includes every non-texture blob verified against the upstream commit, including the easy-to-miss boilerplate imports:

   ```text
   .gitignore
   index.html
   vite.config.js
   package.json
   yarn.lock
   public/vite.svg
   public/models/chair.gltf
   src/assets/react.svg
   src/main.jsx
   src/index.css
   src/App.jsx
   src/App.css
   src/components/Experience.jsx
   src/components/Chair.jsx
   src/components/Shoe.jsx
   src/components/Configurator.jsx
   src/contexts/Customization.jsx
   ```

   `Shoe.jsx` and `react.svg` are unused residue, but they are still imported by the committed files; omitting them can break a historical compile even though they contribute nothing to the configurator.

4. Download/copy the public texture files listed in `source/upstream-video-src/TEXTURE-MANIFEST.txt` into exactly these paths:

   ```text
   public/textures/leather/Leather_008_Normal.jpg
   public/textures/leather/Leather_008_Roughness.jpg
   public/textures/leather/Leather_008_Ambient Occlusion.jpg
   public/textures/fabric/Fabric_Knitted_006_normal.jpg
   public/textures/fabric/Fabric_Knitted_006_roughness.jpg
   public/textures/fabric/Fabric_Knitted_006_ambientOcclusion.jpg
   ```

   The base-color, height and opacity files exist upstream but are not active in the final tutorial code. Case, spaces and underscores matter.

5. Run:

   ```bash
   yarn dev
   ```

6. Verify material, chair color, cushion color and leg switching in the browser.

## Procedure B — modern implementation pattern

### 1. Scaffold the app

```bash
npm create vite@latest product-configurator -- --template react
cd product-configurator
npm install three @react-three/fiber @react-three/drei
npm run dev
```

If installation reports peer conflicts, stop and align majors deliberately: current fiber 9/drei 10 expect React 19; fiber 8 belongs with React 18. Do not use `--force` as a first response.

Clean the Vite demo markup and make the shell full viewport:

```css
.App {
  width: 100vw;
  height: 100vh;
  overflow: hidden;
  user-select: none;
}
```

### 2. Put the model in the runtime asset path

Create `public/models/` and copy the model there. Prefer `.glb` for new production work because it is binary, compact and self-contained. The tutorial uses a self-contained `.gltf`; either can work.

Before conversion, inspect/rename nodes in Blender or another glTF tool. Names become your programming interface. Bad names (`Plane.001`) make configuration logic brittle; good names (`Frame`, `Glazing`, `Handle`, `Legs1`, `Legs2`) make it obvious.

### 3. Convert the model with gltfjsx

```bash
npx gltfjsx public/models/product.glb --transform
```

For the tutorial chair, the equivalent input is:

```bash
npx gltfjsx public/models/chair.gltf
```

Move the generated component into `src/components/Product.jsx` (or `Chair.jsx` for reproduction). Treat generated code as a starting point, not immutable output. Remove irrelevant boilerplate, rename the export, and edit mesh materials/visibility deliberately.

Why this matters: raw whole-scene glTF loading renders all variant geometry at once. In the tutorial, both leg designs overlap until gltfjsx exposes `Legs1` and `Legs2` as separate meshes.

### 4. Build the presentation scene

Create `src/components/Experience.jsx`. The tutorial's video-time recipe is:

```jsx
import { MeshReflectorMaterial, PresentationControls, Stage } from "@react-three/drei";
import { Chair } from "./Chair";

export const Experience = () => {
  return (
    <PresentationControls
      speed={1.5}
      global
      polar={[-0.1, Math.PI / 4]}
      rotation={[Math.PI / 8, Math.PI / 4, 0]}
    >
      <Stage environment="city" intensity={0.6} castShadow={false}>
        <Chair />
      </Stage>

      <mesh rotation={[-Math.PI / 2, 0, 0]}>
        <planeGeometry args={[170, 170]} />
        <MeshReflectorMaterial
          blur={[300, 100]}
          resolution={2048}
          mixBlur={1}
          mixStrength={40}
          roughness={1}
          depthScale={1.2}
          minDepthThreshold={0.4}
          maxDepthThreshold={1.4}
          color="#101010"
          metalness={0.5}
        />
      </mesh>
    </PresentationControls>
  );
};
```

Meaning of the key settings:

- `speed={1.5}` — faster drag response.
- `global` — drag anywhere, not only on the model.
- `polar={[-0.1, Math.PI / 4]}` — vertical rotation clamp; prevents awkward under/overhead angles.
- `rotation={[Math.PI / 8, Math.PI / 4, 0]}` — initial three-quarter product angle.
- `environment="city"` — drei HDRI preset. In production, understand where the asset is hosted and consider self-hosting/pinning.
- `resolution={2048}` — high-quality but expensive reflection target. Audit on mobile; lower it if necessary.

### 5. Connect Canvas and background/fog in `App.jsx`

```jsx
import { Canvas } from "@react-three/fiber";
import { Experience } from "./components/Experience";
import { Configurator } from "./components/Configurator";
import { CustomizationProvider } from "./contexts/Customization";
import "./App.css";

function App() {
  return (
    <CustomizationProvider>
      <div className="App">
        <Canvas dpr={[1, 2]}>
          <color attach="background" args={["#213547"]} />
          <fog attach="fog" args={["#213547", 10, 20]} />
          <Experience />
        </Canvas>
        <Configurator />
      </div>
    </CustomizationProvider>
  );
}

export default App;
```

The fog color matches the background so the edge of the huge reflective plane disappears into the scene.

### 6. Create the shared state provider

Create `src/contexts/Customization.jsx`:

```jsx
import { createContext, useContext, useState } from "react";

const CustomizationContext = createContext({});

const chairColors = [
  { color: "#683434", name: "brown" },
  { color: "#1a5e1a", name: "green" },
  { color: "#659994", name: "blue" },
  { color: "#896599", name: "mauve" },
  { color: "#ffa500", name: "orange" },
  { color: "#59555b", name: "grey" },
  { color: "#222222", name: "black" },
  { color: "#ececec", name: "white" },
];

// The tutorial uses the same palette for cushion but keeps a separate array
// so the product owner can customize it independently later. This clone keeps
// the example concise while preserving independent objects.
const cushionColors = chairColors.map((item) => ({ ...item }));

export const CustomizationProvider = ({ children }) => {
  const [material, setMaterial] = useState("leather");
  const [legs, setLegs] = useState(1);
  const [chairColor, setChairColor] = useState(chairColors[0]);
  const [cushionColor, setCushionColor] = useState(cushionColors[0]);

  return (
    <CustomizationContext.Provider
      value={{
        material,
        setMaterial,
        legs,
        setLegs,
        chairColors,
        chairColor,
        setChairColor,
        cushionColors,
        cushionColor,
        setCushionColor,
      }}
    >
      {children}
    </CustomizationContext.Provider>
  );
};

export const useCustomization = () => useContext(CustomizationContext);
```

For a real product, evolve this shape into option objects containing stable IDs and SKU-relevant codes, not only labels and hex colors.

### 7. Load PBR texture sets with object-keyed `useTexture`

Inside the generated product component:

```jsx
import * as THREE from "three";
import { useGLTF, useTexture } from "@react-three/drei";
import { useCustomization } from "../contexts/Customization";
```

Use the object form of `useTexture`; keys correspond to material slot names:

```jsx
const leatherTextureProps = useTexture({
  normalMap: "./textures/leather/Leather_008_Normal.jpg",
  roughnessMap: "./textures/leather/Leather_008_Roughness.jpg",
  aoMap: "./textures/leather/Leather_008_Ambient Occlusion.jpg",
});

const fabricTextureProps = useTexture({
  normalMap: "./textures/fabric/Fabric_Knitted_006_normal.jpg",
  roughnessMap: "./textures/fabric/Fabric_Knitted_006_roughness.jpg",
  aoMap: "./textures/fabric/Fabric_Knitted_006_ambientOcclusion.jpg",
});
```

Set repeat and wrapping on every active map. The tutorial's final committed chair file uses this exact pattern:

```jsx
leatherTextureProps.normalMap.repeat.set(3, 3);
leatherTextureProps.roughnessMap.repeat.set(3, 3);
leatherTextureProps.aoMap.repeat.set(3, 3);

leatherTextureProps.normalMap.wrapS =
  leatherTextureProps.normalMap.wrapT = THREE.MirroredRepeatWrapping;
leatherTextureProps.roughnessMap.wrapS =
  leatherTextureProps.roughnessMap.wrapT = THREE.MirroredRepeatWrapping;
leatherTextureProps.aoMap.wrapS =
  leatherTextureProps.aoMap.wrapT = THREE.RepeatWrapping;

fabricTextureProps.normalMap.repeat.set(3, 3);
fabricTextureProps.roughnessMap.repeat.set(3, 3);
fabricTextureProps.aoMap.repeat.set(3, 3);

fabricTextureProps.normalMap.wrapS =
  fabricTextureProps.normalMap.wrapT = THREE.RepeatWrapping;
fabricTextureProps.roughnessMap.wrapS =
  fabricTextureProps.roughnessMap.wrapT = THREE.RepeatWrapping;
fabricTextureProps.aoMap.wrapS =
  fabricTextureProps.aoMap.wrapT = THREE.RepeatWrapping;
```

The spoken narration says `THREE.RepeatWrapping`; the final commit uses `MirroredRepeatWrapping` for leather normal/roughness. Treat the committed source as authoritative for reproduction, but choose wrapping based on the texture seams in your own asset.

Important color rule: the final tutorial comments out or removes the diffuse/base-color `map` entries. If a base-color map is active, three.js multiplies the texture color by material `color`, and swatch tints will not behave as expected. Keep normal/roughness/AO maps for surface detail while letting swatches control hue.

### 8. Make generated meshes configurable

The tutorial chair pattern, reduced to the decisive parts:

```jsx
export const Chair = (props) => {
  const { nodes, materials } = useGLTF("./models/chair.gltf");
  const { material, legs, chairColor, cushionColor } = useCustomization();

  // texture setup from step 7 here…

  return (
    <group {...props} dispose={null}>
      <mesh geometry={nodes.Chair.geometry}>
        <meshStandardMaterial
          {...(material === "leather" ? leatherTextureProps : fabricTextureProps)}
          color={chairColor.color}
        />
      </mesh>

      <mesh geometry={nodes.Cushion.geometry}>
        <meshStandardMaterial {...fabricTextureProps} color={cushionColor.color} />
      </mesh>

      <mesh
        geometry={nodes.Legs1.geometry}
        material={materials.Legs}
        visible={legs === 1}
      />
      <mesh
        geometry={nodes.Legs2.geometry}
        material={materials.Legs}
        visible={legs === 2}
      />
    </group>
  );
};

useGLTF.preload("./models/chair.gltf");
```

Generalize rather than copy blindly:

- use real node names from your generated file;
- preserve original materials only when they are already correct (`materials.Legs` in the tutorial);
- use `visible` for mutually exclusive geometry variants;
- use conditional material props for alternative finishes;
- convert UI state objects to primitive color strings at the material boundary (`chairColor.color`, not `chairColor`).

### 9. Build the DOM configurator outside Canvas

Create `src/components/Configurator.jsx`. The tutorial's final structure is:

```jsx
import { useCustomization } from "../contexts/Customization";

export const Configurator = () => {
  const {
    material,
    setMaterial,
    legs,
    setLegs,
    chairColors,
    chairColor,
    setChairColor,
    cushionColors,
    cushionColor,
    setCushionColor,
  } = useCustomization();

  return (
    <div className="configurator">
      <div className="configurator__section">
        <div className="configurator__section__title">Chair material</div>
        <div className="configurator__section__values">
          <div
            className={`item ${material === "leather" ? "item--active" : ""}`}
            onClick={() => setMaterial("leather")}
          >
            <div className="item__label">Leather</div>
          </div>
          <div
            className={`item ${material === "fabric" ? "item--active" : ""}`}
            onClick={() => setMaterial("fabric")}
          >
            <div className="item__label">Fabric</div>
          </div>
        </div>
      </div>

      <div className="configurator__section">
        <div className="configurator__section__title">Chair color</div>
        <div className="configurator__section__values">
          {chairColors.map((item, index) => (
            <div
              key={index}
              className={`item ${item.color === chairColor.color ? "item--active" : ""}`}
              onClick={() => setChairColor(item)}
            >
              <div className="item__dot" style={{ backgroundColor: item.color }} />
              <div className="item__label">{item.name}</div>
            </div>
          ))}
        </div>
      </div>

      <div className="configurator__section">
        <div className="configurator__section__title">Cushion color</div>
        <div className="configurator__section__values">
          {cushionColors.map((item, index) => (
            <div
              key={index}
              className={`item ${item.color === cushionColor.color ? "item--active" : ""}`}
              onClick={() => setCushionColor(item)}
            >
              <div className="item__dot" style={{ backgroundColor: item.color }} />
              <div className="item__label">{item.name}</div>
            </div>
          ))}
        </div>
      </div>

      <div className="configurator__section">
        <div className="configurator__section__title">Legs</div>
        <div className="configurator__section__values">
          <div
            className={`item ${legs === 1 ? "item--active" : ""}`}
            onClick={() => setLegs(1)}
          >
            <div className="item__label">Design</div>
          </div>
          <div
            className={`item ${legs === 2 ? "item--active" : ""}`}
            onClick={() => setLegs(2)}
          >
            <div className="item__label">Classic</div>
          </div>
        </div>
      </div>
    </div>
  );
};
```

### 10. Apply the essential CSS

The final committed positioning/styling values:

```css
.configurator {
  position: fixed;
  right: 24px;
  bottom: 25vh;
  width: 360px;
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.configurator__section__title {
  text-transform: uppercase;
  font-weight: bold;
  font-family: "Poppins", sans-serif;
  color: white;
}

.configurator__section__values {
  display: flex;
  flex-direction: row;
  gap: 32px;
  align-items: center;
  flex-wrap: wrap;
  padding: 16px 0;
}

.item {
  display: flex;
  flex-direction: column;
  align-items: center;
  transition: all 0.4s;
}

.item:hover {
  cursor: pointer;
  opacity: 0.9;
}

.item__dot {
  width: 32px;
  height: 32px;
  border-radius: 100%;
  border: solid 2px #999999;
}

.item.item--active .item__dot {
  border: solid 2px white;
}

.item__label {
  text-align: center;
  font-weight: bold;
  font-size: 12px;
  color: #aaa;
  text-transform: capitalize;
}

.item.item--active .item__label {
  color: white;
}
```

The video-time CSS also contains this exact Google Fonts import:

```css
@import url("https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,700;1,400&display=swap");
```

That import is likely a mistake: it requests normal 700 and italic 400, which explains why the instructor asks why everything is bold. For a new implementation use a deliberate axis list such as `Poppins:wght@400;500;700` instead.

Production caution: this is a desktop mouse-first overlay. A real shop needs keyboard-accessible buttons, focus states, ARIA labels, mobile layout and reduced-motion handling.

### 11. Verify all interactions

Manual verification matrix:

| Interaction | Expected state | Expected visual result |
|---|---|---|
| click Leather | `material === "leather"` | chair body uses leather normal/roughness/AO props; label active |
| click Fabric | `material === "fabric"` | chair body uses fabric props; label active |
| click Design | `legs === 1` | only first leg mesh visible |
| click Classic | `legs === 2` | only second leg mesh visible |
| click chair swatch | `chairColor` object changes | chair body hue changes independently |
| click cushion swatch | `cushionColor` object changes | cushion hue changes independently |
| drag scene | no React state update required | controlled rotation within polar clamp |

## Failure modes + fixes

| Symptom | Cause | Fix |
|---|---|---|
| Error saying a div/DOM element cannot be inside Canvas | DOM markup placed as a child of `<Canvas>` | Move UI outside Canvas; use a provider sibling architecture. Use drei `Html` only if you intentionally need in-scene DOM portals. |
| Cube appears as a flat square | default camera is face-on | Not a bug; rotate camera/mesh or continue building the presentation rig. |
| Both product variants overlap | whole glTF scene loaded as one opaque object or all variant nodes visible | Run gltfjsx, expose variant nodes, control `visible` with state. |
| `useTexture is not defined` | missing drei import | `import { useTexture } from "@react-three/drei"` (combine with `useGLTF` import). |
| Texture 404 / black or missing material | wrong folder segment, wrong case, spaces/underscores mismatch | Copy exact public paths; verify network tab; remember `Leather_008_Base Color.jpg` contains spaces while fabric filenames use lowercase suffixes. |
| Texture repeats but edges smear/stretch | `repeat.set()` without wrapping | Set `wrapS` and `wrapT` on every repeated texture map. |
| Only one map tiles correctly | wrapping/repeat applied to normal but not roughness/AO | Apply repeat/wrap consistently to every active map or intentionally document exceptions. |
| Black screen after adding textures | unresolved in the tutorial; loader/Suspense/path interaction suspected | Do not blindly copy the tutorial's Suspense deletion. Check console/network for failing texture URLs, keep a controlled `<Suspense fallback={…}>`, isolate the loader error, and add an error boundary. |
| `setMaterial is not a function` | Configurator consumes default empty context because provider is missing | Wrap the whole app in `CustomizationProvider`. |
| `legs is not defined` in Configurator | destructuring omitted `legs`/`setLegs` | Add both to `useCustomization()` destructuring. |
| Swatch click logs nothing / no state change | wrong setter name (`setColor` in the video) | Use the exact setter (`setChairColor` / `setCushionColor`). |
| Active swatch class never appears | comparing object identities instead of values | Compare `item.color === chairColor.color`, or use stable IDs in a production schema. |
| Color swatches do not change model hue | diffuse/base-color texture map still active | Remove/comment the `map` entry or design around texture×color multiplication. |
| Console/type error or no color despite correct setter | passing state object instead of primitive color | Pass `chairColor.color` / `cushionColor.color` to the material. |
| Everything is unexpectedly bold | tutorial's Google Fonts import selects normal 700 and italic 400 | Correct the font axis URL, e.g. `Poppins:wght@400;500;700`, and font-weight rules. |
| npm peer dependency errors | mixed React/R3F/drei major lines | Align deliberately: React 18 with fiber 8, React 19 with fiber 9/current drei; never solve by reflexive `--force`. |
| Environment lighting fails offline or in production | drei preset environment assets are externally hosted in many versions | Self-host/pin HDRI assets or choose a local environment strategy. |
| Low-end/mobile GPU slow | 2048 reflector resolution, high DPR, large textures | Lower reflector resolution, clamp DPR, compress textures/models, measure on target devices. |

## Mistakes to avoid

1. Treating the tutorial as a complete e-commerce implementation. It is a front-end configurator seed only.
2. Mixing current Vite/React scaffold output with the video's fiber 8/drei 9 package examples without checking peer requirements.
3. Copying the presentation recipe without auditing reflection resolution, DPR, environment hosting and texture sizes.
4. Loading a monolithic glTF scene when product parts must be independently controlled.
5. Renaming nothing in Blender; meaningless node names become meaningless application logic.
6. Applying texture repeat to one map but forgetting the other active PBR maps.
7. Expecting color swatches to behave while a colored diffuse/base texture is still bound.
8. Storing rich objects in state but passing the object itself to three.js material props.
9. Using `<div>` controls inside Canvas rather than a normal DOM overlay.
10. Copying the video's fixed 360px desktop panel as-is for mobile users.
11. Deleting Suspense as a permanent fix without diagnosing loader errors.
12. Copying upstream repository code into a commercial product without checking license/permission; no license file was verified for the tutorial repo.

## Verification checklist

Before considering the configurator working:

- `npm run dev` or `yarn dev` starts without dependency or compile errors.
- Browser console is clean after initial load and after every click.
- Model path preloads correctly; no 404s for model or texture files.
- Exactly one mutually exclusive variant mesh is visible at a time.
- Material buttons switch texture-props objects and active styling.
- Chair/product color and cushion/accent color change independently.
- Swatch active state follows the selected object by value/ID, not object identity.
- Drag rotation is constrained and never exposes a broken underside/horizon unless intended.
- Loader fallback appears during slow asset loading; no unexplained black screen.
- On modern implementation: React, fiber and drei major versions are mutually compatible.
- For production: keyboard operation, focus visibility, mobile layout, texture/model compression, cart/SKU mapping, analytics and performance budget have all been separately implemented.

## Blueprint distillation — how we apply it

Primary application: **3D product shop with dropshipped European building materials**. Use this architecture for windows, doors, façade materials, tiles, fixtures and hardware: supplier GLB → gltfjsx component → material/variant schema → DOM swatch panel → constrained showroom scene. Add the missing commercial layer elsewhere: product schema, supplier SKUs, pricing, cart/checkout, stock/lead times, Shopify 3D model standards, accessibility and performance hardening.

Secondary application: **3D concept-house presentation**. Reuse the presentation shell for client-facing massing/model viewing after the real BIM/Blender model exists. Do not treat it as BIM authoring, plan generation, quantity extraction or investor underwriting.
