# Social feed algorithms and Jens Heitmann's skills: handoff

Added 2026-12-23 from four links and the profile https://github.com/JensHeitmann (17 public repositories). Every tool below is in `catalog/tools.json`. Upstream READMEs were read; nothing was installed or run.

## Read this first
- `JensHeitmann/the-algorithm` is **not** a social media algorithm. It is a skill for the five-step method (question, delete, simplify, speed up, automate).
- `twitter/the-algorithm` and `twitter/the-algorithm-ml` are the **2023** code. The current X feed code is `xai-org/x-algorithm`.
- All three algorithm repositories describe **X only**. None says how YouTube, Shorts or TikTok rank. For YouTube use your own Studio analytics and `youtube-clipping-and-video-automation.md`.

## How an agent finds these
`routing/ROUTER.md` → topic `social-algorithms-and-growth` → this page. In the dashboard, search `jens-heitmann` or `recommendation-algorithm`.

## The X algorithm
| Repo (catalog id) | What it is | Use it for |
|---|---|---|
| `xai-org/x-algorithm` (`xai-org-x-algorithm`) | Current For You feed code, Apache-2.0, updated often | Planning X posts. Read the README "Notable Updates", then `home-mixer/params/param.rs` |
| `twitter/the-algorithm` (`twitter-the-algorithm`) | 2023 services, AGPL-3.0 | Learning how a feed system is built |
| `twitter/the-algorithm-ml` (`twitter-the-algorithm-ml`) | 2023 heavy ranker | Seeing the old weights and the model |

2023 weights (April 5, 2023, from the `the-algorithm-ml` README): like 0.5, repost 1.0, reply 13.5, profile visit that engages 12.0, reply that the author engages with 75.0, "show less"/block/mute -74.0, report -369.0. **Historical: do not plan from these numbers.** The current repository also notes that weights multiply a predicted probability, not raw counts.

Lessons that hold up: start conversations and answer replies; avoid anything that makes people mute or report; people who stay to read count.

## Jens Heitmann: what, where, how
| Repo | What it does | Where it helps us | How to use | Limits |
|---|---|---|---|---|
| `youtube-to-agent` | Videos, playlists or channels become a cited skill or agent | Training a channel, sales or design agent | Claude Code: "Turn these videos into an agent: <url>" | macOS or Linux (Windows: WSL) |
| `ai-second-brain-skills` | Markdown LLM wiki with a self-heal pass | Agent memory that compounds | Copy `llm-wiki-setup` and `wiki-self-heal` into `~/.claude/skills` | none noted |
| `humanizer-stack` | Wording pass, then structure pass | Titles, descriptions, outreach, site copy | Copy `skills/humanizer` and `skills/structural-humanizer` | Pairs with `blader-humanizer` |
| `jstack` | 16 skills: design extract, brand kit, voice, naming, UI workflow, Remotion, video watching | Brand, web and video chores | Copy only the skill folder you need | Some skills want keys |
| `skills` | UI baseline, anti-patterns, design review | Any website or dashboard | `npx skills@latest add nulight-design/skills` | none noted |
| `the-algorithm` | Five-step audit, then an agent blueprint | Trimming a workflow before automating | `/the-algorithm audit my business` | none noted |
| `rocket-fuel-skill` | Claude plans, Codex challenges and builds | Big builds that need a second opinion | `/rocket-fuel review PLAN.md` | Needs Codex CLI, ChatGPT login, git |
| `yap-editor` | Talking takes to a captioned 9:16 reel | Face-to-camera reels | `make quickstart` | Windows needs WSL2; not for gameplay highlights |
| `bernard-studio` | Guided reels and carousels in preset styles | Social posts from own footage | Claude Code plugin, `/studio` | Mac; licence unknown |
| `stack-picker` | Clickable stack chooser | A lead magnet or planning aid | `npm install && npm run dev` | Cloudflare for email capture |
| `ArcheAge-PlayerBots-*` | Companion bots for an ArcheAge emulator server | Reference for NPC and route behavior in games | Start at the Master repo | Source preview; needs own client and server |

**Not added:** `Website-Cloner` (a copy of `jcodesmore-ai-website-cloner-template`, already cataloged); the other five ArcheAge/AAEmu repositories (covered by the Master entry).

## For the GameplayBrozz YouTube channel
1. `youtube-to-agent` on two or three trusted gaming-channel teachers, so the channel agent's rules cite their source.
2. `humanizer-stack` on titles and descriptions.
3. Gameplay Shorts still come from the clippers in `youtube-clipping-and-video-automation.md`.

## Safety
Upstream offers `curl ... | bash` installers. Read the script first, or copy the skill folder by hand. Install or run nothing without the owner's yes.

## Log
- 2026-12-23: added 14 catalog entries, topic `social-algorithms-and-growth` and this page. Nothing existing was removed or reworded.
