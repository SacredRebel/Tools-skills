# 3D garment design and Shopify previews (free CLO3D alternatives): Frameworks, libraries and SDKs

Full detail for 10 entries. Back to the index: [../3d-garment-design-and-shopify-preview.md](../3d-garment-design-and-shopify-preview.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **glTF-Transform** (library, MIT) glTF 2.0 SDK for JavaScript and TypeScript, on Web and Node.js. _Use when:_ shrinking and cleaning a garment GLB (textures, meshes, compression) before uploading to Shopify. <https://github.com/donmccurdy/glTF-Transform> `id:donmccurdy-gltf-transform`
- **hydrogen** (framework, MIT) Shopify's React framework and commerce components for building custom headless storefronts. _Use when:_ building a custom headless Shopify storefront in React. <https://github.com/Shopify/hydrogen> `id:shopify-hydrogen`
- **model-viewer** (library, Apache-2.0) Google's web component for displaying interactive 3D models on the web and in AR; Shopify's 3D product viewer is built on it. _Use when:_ a web page or Shopify theme must show an interactive 3D model with AR; Shopify's 3D viewer is built on it. <https://github.com/google/model-viewer> `id:google-model-viewer`
- **bin-pack-with-constraints** (library) 2D bin packing algorithm used by FreeSewing to lay out pattern pieces on fabric. _Use when:_ you need to nest pattern pieces on a fabric width to save material. <https://github.com/freesewing/bin-pack-with-constraints> `id:freesewing-bin-pack-with-constraints`
- **DiffCloth** (library, MIT) Differentiable cloth simulation with dry frictional contact for optimizing garment parameters. _Use when:_ fitting cloth parameters by gradient descent. <https://github.com/omegaiota/DiffCloth> `id:omegaiota-diffcloth`
- **GarmentCode** (framework, MIT) Modular programming framework for designing parametric sewing patterns, with a GUI and 3D draping of the generated garments. _Use when:_ you want sewing patterns defined as Python programs that can be varied and simulated. <https://github.com/maria-korosteleva/GarmentCode> `id:maria-korosteleva-garmentcode`
- **meshoptimizer** (library, MIT) Mesh optimization library for faster rendering and smaller files, with gltfpack for optimizing glTF assets. C and C++ interface. _Use when:_ 3D models load or render too slowly and you want to compress and reorder meshes, for example with gltfpack. <https://github.com/zeux/meshoptimizer> `id:zeux-meshoptimizer`
- **NvidiaWarp-GarmentCode** (library) Extension of NVIDIA Warp with cloth-simulation improvements used to drape GarmentCode garments on GPU. _Use when:_ you need local GPU cloth simulation for generated garments. <https://github.com/maria-korosteleva/NvidiaWarp-GarmentCode> `id:maria-korosteleva-nvidiawarp-garmentcode`
- **OpenUSD** (library) Universal Scene Description, Pixar's open-source 3D scene format and library; the usd-core Python package can inspect USD and USDZ files. _Use when:_ you want the reference USD library (usd-core Python wheel) to inspect or validate USDZ files. <https://github.com/PixarAnimationStudios/OpenUSD> `id:pixaranimationstudios-openusd`
- **trimesh** (library, MIT) Python library for loading and using triangular meshes. _Use when:_ scripting mesh cleanup and conversion in Python. <https://github.com/mikedh/trimesh> `id:mikedh-trimesh`

