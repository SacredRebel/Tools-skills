# Topic: Social feed algorithms, growth and creator agent skills

What the X feed ranks, how to train agents from YouTube teachers, humanize copy and run Jens Heitmann's creator and founder skills.

- Entries: 14 across 9 categories
- Categories to also check: [`Marketing & Launch`](../categories/marketing-and-launch.md), [`AI Agents & Skills`](../categories/ai-agents-and-skills.md), [`Video & Motion`](../categories/video-and-motion.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **X For You feed algorithm (xai-org)** (repository, Apache-2.0) X's current source for the For You feed: candidate retrieval, filtering and a transformer model that ranks posts by predicted actions. _Use when:_ you need to know what the X For You feed rewards or penalizes today before planning posts; it says nothing about YouTube or TikTok. <https://github.com/xai-org/x-algorithm> `id:xai-org-x-algorithm`
- **youtube-to-agent** (agent-skill, MIT) Claude Code skill that turns videos, playlists or channels into a skill or agent whose rules cite the video and minute. _Use when:_ you want to train an agent for a role from YouTube teachers you trust; upstream targets macOS or Linux. <https://github.com/JensHeitmann/youtube-to-agent> `id:jensheitmann-youtube-to-agent`
- **humanizer-stack** (agent-skill, MIT) Two-pass Claude Code pipeline that removes signs of AI writing, first in wording and then in structure, with scanner scripts. _Use when:_ titles, descriptions, emails or site copy still read as machine written after a wording-only pass. <https://github.com/JensHeitmann/humanizer-stack> `id:jensheitmann-humanizer-stack`
- **jstack (JensAI skills collection)** (collection, MIT) Claude Code skills for design extraction, brand kits, brand voice, naming scores, UI workflow, Remotion video, video watching and course writing. _Use when:_ you need one ready skill for a brand, UI or video chore; install only the folder you need. <https://github.com/JensHeitmann/jstack> `id:jensheitmann-jstack`

Step-by-step guide: [`workflows/social-algorithms-and-jens-heitmann-skills.md`](../../workflows/social-algorithms-and-jens-heitmann-skills.md)

**Cautions:** The algorithm repositories describe X only, not YouTube or TikTok. Several skills run install scripts: read them first and install only with the owner's yes.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (7)

- **ai-second-brain-skills (LLM wiki)** (agent-skill, MIT) Two Claude Code skills that set up and self-heal a Markdown LLM wiki from raw sources, without a database or embeddings. _Use when:_ an agent keeps losing context and you want a compounding Markdown knowledge folder. <https://github.com/JensHeitmann/ai-second-brain-skills> `id:jensheitmann-ai-second-brain-skills`
- **Design Skills for Solo Founders** (agent-skill, MIT) Agent skills with UI baseline values, anti-pattern gates and design review checklists for AI-built interfaces. _Use when:_ an AI-built page looks generic or before shipping a screen. <https://github.com/JensHeitmann/skills> `id:jensheitmann-design-skills`
- **humanizer-stack** (agent-skill, MIT) Two-pass Claude Code pipeline that removes signs of AI writing, first in wording and then in structure, with scanner scripts. _Use when:_ titles, descriptions, emails or site copy still read as machine written after a wording-only pass. <https://github.com/JensHeitmann/humanizer-stack> `id:jensheitmann-humanizer-stack`
- **jstack (JensAI skills collection)** (collection, MIT) Claude Code skills for design extraction, brand kits, brand voice, naming scores, UI workflow, Remotion video, video watching and course writing. _Use when:_ you need one ready skill for a brand, UI or video chore; install only the folder you need. <https://github.com/JensHeitmann/jstack> `id:jensheitmann-jstack`
- **Rocket Fuel skill** (agent-skill, MIT) Claude Code skill where Claude plans and reviews while OpenAI Codex challenges the plan and writes the code. _Use when:_ you want a second model to attack a plan before code is written; needs the Codex CLI and a ChatGPT login. <https://github.com/JensHeitmann/rocket-fuel-skill> `id:jensheitmann-rocket-fuel-skill`
- **the-algorithm skill (five-step method)** (agent-skill, MIT) Claude Code skill that runs the question, delete, simplify, accelerate, automate method on a business; unrelated to social media ranking. _Use when:_ you want to cut and simplify a workflow before deciding which parts deserve an agent. <https://github.com/JensHeitmann/the-algorithm> `id:jensheitmann-the-algorithm`
- **youtube-to-agent** (agent-skill, MIT) Claude Code skill that turns videos, playlists or channels into a skill or agent whose rules cite the video and minute. _Use when:_ you want to train an agent for a role from YouTube teachers you trust; upstream targets macOS or Linux. <https://github.com/JensHeitmann/youtube-to-agent> `id:jensheitmann-youtube-to-agent`

### MCP servers and agent tools (1)

- **Bernard Studio** (agent-tool, unknown) Claude Code plugin that walks through making reels, carousels and animated pieces in preset styles from your own footage. _Use when:_ you are on a Mac and want guided social posts from your own footage. <https://github.com/JensHeitmann/bernard-studio> `id:jensheitmann-bernard-studio`

### Apps, platforms, APIs and websites (2)

- **Stack Picker** (app, MIT) React app for picking one tool per layer, then copying an architecture prompt or exporting a diagram. _Use when:_ you want a clickable stack chooser for your own site or a lead magnet. <https://github.com/JensHeitmann/stack-picker> `id:jensheitmann-stack-picker`
- **yap-editor** (app, MIT) Pipeline that transcribes talking-head takes, plans cuts, renders a 9:16 reel with Remotion and verifies the words at each join. _Use when:_ you record yourself talking and need a captioned vertical reel; on Windows it needs WSL2, and it is not a gameplay highlight finder. <https://github.com/JensHeitmann/yap-editor> `id:jensheitmann-yap-editor`

### Models, research and datasets (1)

- **Twitter the-algorithm-ml (heavy ranker)** (model, AGPL-3.0) Twitter's 2023 For You heavy ranker and TwHIN embeddings, with the April 2023 engagement weights written in its README. _Use when:_ you want the concrete 2023 engagement weighting or a multi-task ranking model to learn from; training expects Linux and an Nvidia GPU. <https://github.com/twitter/the-algorithm-ml> `id:twitter-the-algorithm-ml`

### Learning, examples and other (3)

- **ArcheAge PlayerBots (master)** (repository, unknown) Entry repository for playerbot companions on an AAEmu ArcheAge server, with navigation, route recording and client autopilot variants; some variants are private. _Use when:_ studying companion bot behavior, route graphs or server-side NPC control; needs your own matching game client and server. <https://github.com/JensHeitmann/ArcheAge-PlayerBots-Master> `id:jensheitmann-archeage-playerbots`
- **Twitter recommendation algorithm (2023 source)** (repository, AGPL-3.0) Twitter's 2023 open-sourced services for the For You timeline and recommended notifications. _Use when:_ you want to study how a large feed system is assembled; for current X behavior use xai-org/x-algorithm. <https://github.com/twitter/the-algorithm> `id:twitter-the-algorithm`
- **X For You feed algorithm (xai-org)** (repository, Apache-2.0) X's current source for the For You feed: candidate retrieval, filtering and a transformer model that ranks posts by predicted actions. _Use when:_ you need to know what the X For You feed rewards or penalizes today before planning posts; it says nothing about YouTube or TikTok. <https://github.com/xai-org/x-algorithm> `id:xai-org-x-algorithm`

