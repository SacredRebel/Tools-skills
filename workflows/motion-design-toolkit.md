# Motion design toolkit: tools and skills by job

Everything here is in `catalog/tools.json` (mostly "Video & Motion", "AI Agents & Skills", "Creative Coding", "3D & Immersive"). None were run end to end; try one small animation first. Check each licence before commercial use.

## 1. Teach the agent good motion
- `LottieFiles/motion-design-skill`: timing, easing, choreography, Disney principles. Load this first for any animation task.
- `iart-ai/motion-skills` (56 skills), `iart-ai/web-animation-skills`, `mattypark/Motion-graphics-skill`, `bangtutorial/bang-motion`, `Barty-Bart/motion-graphics`, `howseen-ai/claude-motion-design`, `Vincentwei1021/mg-styles-15` (15 style prompts), `alchaincyf/huashu-art-motion` (35 art styles), `tejashmakwana/motionmaxxing`, `Leonxlnx/cinetic` (launch films), `alexgreensh/anidoodle` (illustration and loops).
- Library skills: `greensock/gsap-skills` (official GSAP), `remotion-dev/skills`, `haidrrrry/claude-remotion-skill`, `Impertio-Studio/Three.js-Claude-Skill-Package`, `cloudai-x/threejs-skills`, `EL4CTEO/blender-skills`, `arjun988/blender-skills`.

## 2. Render video from code
- `remotion-dev/remotion` (React), `heygen-com/hyperframes` (HTML), `midrender/revideo` and `motion-canvas` (TypeScript), `mifi/editly`, `ManimCommunity/manim` (math and diagrams), `kajisho5/ffmpeg-skill` and `ychoi-kr/claude-ffmpeg-skill` (encoding).
- Templates: `reactvideoeditor/remotion-templates`, `sirioberati/YouTube-AI-Motion-Graphics`, `kasfulk/effectcraft-motion-skills`.
- Full agent-directed edits: `notivn/AIEV`, `nexu-io/openmotion`, `kurbaitaev/ghost-editor`, `Vincentwei1021/anything2explainer`.

## 3. Web and app animation libraries
GSAP, Motion (`motion.dev`, `motion-vue`), anime.js, Popmotion, AutoAnimate, Theatre.js, Lottie (`lottie-web`, `dotlottie-web`, iOS, React Native), Rive (`rive-runtime`, `rive-react`), Animate.css, AnimXYZ, VFX-JS. Use `Tweakpane` for live parameter sliders.

## 4. 3D, particles and effects
three.js, react-three-fiber, drei, `three.quarks` (particles), `pmndrs/postprocessing` and `react-postprocessing` (bloom, depth of field), Babylon.js, Blender via `blender-mcp` and the Blender skills, `achimala/dream-loop`.

## 5. Lottie and logo animation
`diffusionstudio/lottie` (generate Lottie), `nolangz/pixel2motion` (animate a logo into SVG), LottieFiles and Rive sites for libraries and editors.

## 6. Audio sync and sound
`librosa` (beat tracking), `WhisperX` (word timing for kinetic captions), Openverse (free sound effects with licence info).

## 7. Motion copying and AI video
`LPengYang/MotionClone` and `Bujiazi/MotionClone` (research code for transferring motion), `reanimate` (copy animation frame by frame), AI video tools in the catalog.

## 8. Pro editors an agent can drive
After Effects MCP, Premiere Pro MCPs, DaVinci Resolve MCP, plus free Kdenlive, Shotcut, OpenShot and OpenTimelineIO for hand finishing. Adobe and Blackmagic apps need their own licences.

## Suggested stack to start
Skill: motion-design-skill + one library skill (Remotion or GSAP). Render: Remotion or HyperFrames. Sync: librosa or WhisperX. Finish: ffmpeg. Add Lottie or Rive for UI motion and three.js for 3D.
