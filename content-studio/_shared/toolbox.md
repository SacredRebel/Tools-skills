# toolbox: what to use for what

All tools are in the catalog (`catalog/tools.json`, tag `content-studio` for this set). Nothing here has been run by the catalog's maintainers. Pick one per job, keep the fallback.

| Job | First choice | Fallbacks | Needs a graphics card? |
|---|---|---|---|
| Consistency method and gates | Film Studio Skills | Consistency Frame | no |
| Script editing | Fountain files in any text editor (Fountain Writer Tool) | | no |
| Full story-to-video studio to learn from | ArcReel | Jellyfish, Wind Comic, ARIS Movie Director | no, but calls hosted models |
| 2D animation by hand or rig | OpenToonz, Tahoma2D | Anime2.5DRig | no |
| Animation from code, titles, motion graphics | Remotion | Motion Canvas, Manim, Remotion Superpowers | no |
| 3D scenes | Blender | | helps a lot |
| Stills and character sheets | ComfyUI where hardware allows | Magnific, hosted generators | yes for local |
| Video generation | hosted or rented GPU | LTX-2, Wan 2.2, Phantom (consistency) | yes |
| Lip sync | MuseTalk | | yes |
| Narration | Kokoro (CPU) | VoiceStudio, edge-tts | no |
| Music and effects | ACE-Step, MMAudio | Openverse (check each licence) | mostly yes |
| Editing by agent | Orkas VideoStudio | agent-video-editor, OpenChatCut, pireel, cartcut, FFmpeg | no |
| Captions | faster-whisper | whisper | no, slower on CPU |
| Reframe to vertical | `_tools/export.py` for framed shots | auto-vertical-reframe for moving subjects | no |
| Schedule and publish | Postiz | BrightBean Studio, PostSider | no |

## Blender
No free tool found beats it for 3D overall. Specialists beat it at single jobs: OpenToonz and Tahoma2D for drawn 2D, Remotion for templated motion graphics.

## Machine without a graphics card
Local video, image and lip-sync models are impractical. Write, board, edit, voice and export locally; generate the moving shots on a hosted service or rented GPU. Spend paid credits only on shots whose assets are locked and whose animatic is approved.
