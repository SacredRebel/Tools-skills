# methods: ways to make video without paying for a video model

Claude does not generate video. It writes code, and the code is rendered into frames on your machine. That makes a look exact and repeatable, which helps a series. It does not produce photorealistic people.

| Method | How it works | Good for | Without a graphics card |
|---|---|---|---|
| Web code to video | HTML, React or canvas rendered frame by frame (Remotion, HyperFrames, Motion Canvas, Revideo) | titles, motion graphics, explainers, captions, templated episodes | yes, renders slowly |
| Maths and diagrams | Manim scripts | concepts, maps of ideas, data | yes |
| Blender by script | the agent writes Python that builds the scene, moves the camera and renders (Blender MCP or headless `blender -b -P scene.py`); Grease Pencil for 2D; its video editor for assembly | 3D worlds, consistent characters and sets, camera moves | EEVEE stills and short simple shots; long renders are slow |
| Game engine as film set | build characters and sets once in Godot, animate, render with its movie writer | long series with the same world | light scenes only |
| Rigged 2D | cut a character into layers and animate the rig (Anime2.5DRig, Synfig, OpenToonz) | dialogue scenes with fixed characters | yes |
| Moving stills | pan, zoom and parallax over approved artwork | narration-led long episodes, the cheapest minutes | yes |
| Hand drawn | Krita, Pencil2D, OpenToonz | a unique look, key moments | yes |
| Captured footage | record a 3D world, web scene or terminal (OBS, VHS) | tours, demos | yes |
| Live-coded visuals | Hydra, shaders, p5.js | transitions, dream sequences, music | yes, keep it light |

For consistency over long episodes, prefer methods that reuse the same asset file or rig: Blender, game engine, rigged 2D and web code. Save paid video models for the few shots these cannot do.

## Try before choosing
Make the same 10-second scene with two or three methods, compare look, hours and render time, then pick one main method per series.

## Third-party skills
A skill is instructions your agent follows. Read its SKILL.md and scripts before installing; install nothing without the owner's yes.

## Tools for these methods

### Render engines
| Tool (catalog id) | Use it when |
|---|---|
| [vawe](https://github.com/vawe-hq/vawe) (`vawe-hq-vawe`) | for short clips when Remotion or HyperFrames feel heavy. |
| [html-video](https://github.com/nexu-io/html-video) (`nexu-io-html-video`) | for data-driven or templated episodes rendered locally. |
| [helios](https://github.com/BintzGavin/helios) (`bintzgavin-helios`) | when web animation should become video without rewriting it. |
| [givemotion](https://github.com/givemotion/givemotion) (`givemotion-givemotion`) | as another HTML-to-video engine to compare. |
| [kinetograph](https://github.com/0xS4N4TG/kinetograph) (`0xs4n4tg-kinetograph`) | when render speed matters and you can test a young project. |
| [vork](https://github.com/voyager-so/vork) (`voyager-so-vork`) | for 3D motion shots on a machine with a capable graphics card. |

### Brief to video studios
| Tool (catalog id) | Use it when |
|---|---|
| [agent-video-toolkit](https://github.com/digitalsamba/agent-video-toolkit) (`digitalsamba-agent-video-toolkit`) | when one set of skills should carry a video from script to file. |
| [Toonflow-app](https://github.com/HBAI-Ltd/Toonflow-app) (`hbai-ltd-toonflow-app`) | to try a full animated-drama workflow; generation needs models. |
| [framesmith](https://github.com/Ar9av/framesmith) (`ar9av-framesmith`) | as an alternative brief-to-video skill set. |

### Motion styles
| Tool (catalog id) | Use it when |
|---|---|
| [explainer-video](https://github.com/doorlessai/explainer-video) (`doorlessai-explainer-video`) | for explainer episodes; borrow a style, never another channel's content or branding. |
| [huashu-design](https://github.com/alchaincyf/huashu-design) (`alchaincyf-huashu-design`) | for brand graphics and animated cards around episodes. |
| [onetake](https://github.com/feitangyuan/onetake) (`feitangyuan-onetake`) | for continuous cinematic title or promo sequences. |
| [motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) (`charlie947-motion-graphics-skills`) | for titles, lower thirds, intros and launch clips. |
| [claude-video-2](https://github.com/ItsssssJack/claude-video-2) (`itsssssjack-claude-video-2`) | for motion graphics with a look picked from examples. |
| [every-frame-is-code](https://github.com/kiselas/every-frame-is-code) (`kiselas-every-frame-is-code`) | as a light skill for animated sequences. |
| [brief2mp4](https://github.com/qualixar/brief2mp4) (`qualixar-brief2mp4`) | when a short brief should come back as a verified file. |
| [xilo-opus-video](https://github.com/Kianzzz/xilo-opus-video) (`kianzzz-xilo-opus-video`) | when you want to choose a direction before rendering. |
| [motion-video-skill](https://github.com/unclejobs-ai/motion-video-skill) (`unclejobs-ai-motion-video-skill`) | for short character or promo pieces. |
| [motion2code](https://github.com/lovisdotio/motion2code) (`lovisdotio-motion2code`) | to learn how a motion you are allowed to copy is built. |

### Trailers and launches
| Tool (catalog id) | Use it when |
|---|---|
| [product-launch-motion](https://github.com/AbubakrChan/product-launch-motion) (`abubakrchan-product-launch-motion`) | for trailers and launch films of a product or season. |

### Animated text
| Tool (catalog id) | Use it when |
|---|---|
| [kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) (`iart-ai-kinetic-typography-skills`) | for lyric, quote and title sequences. |

### Explainers and documentaries
| Tool (catalog id) | Use it when |
|---|---|
| [manim-skill](https://github.com/Yusuke710/manim-skill) (`yusuke710-manim-skill`) | for diagrams, maths and concept explanations. |
| [motion-educator](https://github.com/zeative/motion-educator) (`zeative-motion-educator`) | to explain how something is built. |
| [history-video-studio](https://github.com/muffoai/history-video-studio) (`muffoai-history-video-studio`) | for documentary episodes; check every fact. |

### Characters
| Tool (catalog id) | Use it when |
|---|---|
| [CharAI](https://github.com/riponcm/CharAI) (`riponcm-charai`) | for simple animated characters in code. |

### Finishing
| Tool (catalog id) | Use it when |
|---|---|
| [vn-design](https://github.com/cawcut/vn-design) (`cawcut-vn-design`) | when the last edits happen by hand on a phone. |
| [video-editor-skills](https://github.com/appariciojunior/video-editor-skills) (`appariciojunior-video-editor-skills`) | for long talking or documentary cuts if you use Resolve. |

### Beyond code
| Tool (catalog id) | Use it when |
|---|---|
| [Godot Engine](https://github.com/godotengine/godot) (`godotengine-godot`) | to film episodes inside a game world with reusable characters and sets. |
| [Synfig Studio](https://github.com/synfig/synfig) (`synfig-synfig`) | for tweened vector animation without redrawing frames. |
| [Glaxnimate](https://github.com/KDE/glaxnimate) (`kde-glaxnimate`) | to draw and animate vector pieces for code videos. |
| [Krita](https://github.com/KDE/krita) (`kde-krita`) | for hand-painted frames, backgrounds and storyboards. |
| [Pencil2D](https://github.com/pencil2d/pencil) (`pencil2d-pencil`) | for rough hand-drawn animation and animatics. |
| [OBS Studio](https://github.com/obsproject/obs-studio) (`obsproject-obs-studio`) | to capture a 3D world, game or web scene as footage. |
| [VHS](https://github.com/charmbracelet/vhs) (`charmbracelet-vhs`) | for code and terminal demo clips. |
| [Hydra](https://github.com/hydra-synth/hydra) (`hydra-synth-hydra`) | for dreamlike transitions and music-reactive backgrounds. |

### Where to find more
| Tool (catalog id) | Use it when |
|---|---|
| [awesome-motion-design-agent-skills](https://github.com/frankxai/awesome-motion-design-agent-skills) (`frankxai-awesome-motion-design-agent-skills`) | to find further motion skills. |
| [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) (`zhuyansen-awesome-claude-video-skills`) | to find video skills and see the risk grade first. |
