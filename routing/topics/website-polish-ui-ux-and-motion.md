# Topic: Website polish: UI, UX, motion, React Bits and quality checks

Design-direction files (DESIGN.md), taste and anti-slop skills, React Bits, Magic UI and other component and effect libraries, icons and fonts, animation engines, smooth scroll and page transitions, and accessibility, performance and visual-regression checks.

- Entries: 204 across 13 categories
- Categories to also check: [`Design & UI`](../categories/design-and-ui.md), [`Creative Coding`](../categories/creative-coding.md), [`SEO & Analytics`](../categories/seo-and-analytics.md), [`Security & Compliance`](../categories/security-and-compliance.md), [`Developer Tools`](../categories/developer-tools.md), [`Video & Motion`](../categories/video-and-motion.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **react bits** (library) The largest open-source library of animated, interactive, and customizable React & Next.js components for building standout web products and experiences. Built for humans and AI agents. _Use when:_ you want copy-in animated, interactive React and Next.js components for a standout landing page. <https://github.com/DavidHDev/react-bits> `id:davidhdev-react-bits`
- **Magic UI** (component-library) Open-source UI library for design engineers: 150+ animated components and effects built with React, TypeScript, Tailwind CSS and Motion, as a shadcn/ui companion. _Use when:_ you need ready animated React components for a landing page. <https://github.com/magicuidesign/magicui> `id:magicuidesign-magicui`
- **ui** (component-library, MIT) Composable, accessible components with thoughtful defaults. Build your own component library with code you can customize, extend, and make your own. _Use when:_ you want copy-paste accessible React components agents know well. <https://github.com/shadcn-ui/ui> `id:shadcn-ui-ui`
- **Impeccable** (agent-skill, Apache-2.0) Design vocabulary for coding agents: steer with commands like polish and bolder, review with critique and audit, and catch AI slop with a design hook. Works across Claude Code, Cursor, Codex, Copilot and others. _Use when:_ your agent's UI output looks generic and you want design commands and automatic design checks. <https://github.com/pbakaus/impeccable> `id:pbakaus-impeccable`
- **taste skill** (agent-skill, MIT) Agent skills that give coding agents taste: art direction, reference images and a browser check instead of generic AI pages _Use when:_ Provide visual design direction and browser verification to coding agents. <https://github.com/Leonxlnx/taste-skill> `id:github-leonxlnx-taste-skill`
- **design.md** (framework, Apache-2.0) A format specification for describing a visual identity to coding agents. DESIGN.md gives agents a persistent, structured understanding of a design system. _Use when:_ you want the format specification for DESIGN.md, a persistent description of colours, type and rules that coding agents read. <https://github.com/google-labs-code/design.md> `id:google-labs-code-design-md`
- **lenis** (library, MIT) Smooth scroll as it should be _Use when:_ a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. <https://github.com/darkroomengineering/lenis> `id:darkroomengineering-lenis`
- **GSAP** (repository, unknown) GSAP (GreenSock Animation Platform), a JavaScript animation library for the modern web _Use when:_ you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. <https://github.com/greensock/GSAP> `id:greensock-gsap`
- **lucide** (library) Beautiful & consistent icon toolkit made by the community. Lucide is an open-source icon library that provides 2000+ vector (svg) files for displaying icons and symbols in digital and non-digital projects. _Use when:_ you need a consistent open-source icon set (2,000+ icons) for a polished UI. <https://github.com/lucide-icons/lucide> `id:lucide-icons-lucide`
- **axe-core** (library, MPL-2.0) Accessibility engine for automated WCAG testing of web UIs, used by many audit tools. _Use when:_ automating accessibility checks. <https://github.com/dequelabs/axe-core> `id:dequelabs-axe-core`
- **lighthouse** (utility, Apache-2.0) Automated auditing, performance metrics, and best practices for the web. _Use when:_ auditing page speed, SEO and accessibility. <https://github.com/GoogleChrome/lighthouse> `id:googlechrome-lighthouse`
- **web-quality-skills** (agent-skill, MIT) Agent Skills for optimizing web quality based on Lighthouse and Core Web Vitals. _Use when:_ an agent should optimise a site's quality using Lighthouse and Core Web Vitals guidance. <https://github.com/addyosmani/web-quality-skills> `id:addyosmani-web-quality-skills`

Step-by-step guide: [`workflows/website-polish-ui-ux-motion-toolkit.md`](../../workflows/website-polish-ui-ux-motion-toolkit.md)

**Cautions:** One taste skill, one base system and one effects library; honour prefers-reduced-motion; test on a preview before deploying; automated accessibility tools find only part of the issues.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (204 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (49) - full detail: [website-polish-ui-ux-and-motion/agent-skills-and-collections.md](website-polish-ui-ux-and-motion/agent-skills-and-collections.md)

- **awesome-design-md** (collection): you want ready-made DESIGN.md files describing popular brands' design systems to drop into a project so a coding agent builds on-style UI. `id:voltagent-awesome-design-md`
- **web-quality-skills** (agent-skill): an agent should optimise a site's quality using Lighthouse and Core Web Vitals guidance. `id:addyosmani-web-quality-skills`
- **anidoodle** (agent-skill): an agent should draw illustrations and looping animations in code. `id:alexgreensh-anidoodle`
- **Awesome Code Animation** (collection): Use to find a project that already produces a look you want. `id:syydaniel-awesome-code-animation`
- **awesome-claude-design** (collection): you want 68 ready design-system inspirations in DESIGN.md format to scaffold a polished UI with an agent. `id:voltagent-awesome-claude-design`
- **awesome-claude-design** (collection): you want DESIGN.md prompts grouped by aesthetic family with remix recipes and skills. `id:rohitg00-awesome-claude-design`
- **awesome-design-skills** (collection): you want 67 DESIGN.md and SKILL.md design skill files for Claude, Codex and similar agents. `id:bergside-awesome-design-skills`
- **Awesome-Design-Tokens** (collection): learning or choosing tools for design tokens. `id:sturobson-awesome-design-tokens`
- **awesome-regression-testing** (collection): you want a curated list of visual regression testing tools. `id:mojoaxel-awesome-regression-testing`
- **C++ 3D Styles** (agent-skill): you want a 3D film rendered from code without a 3D program. `id:petergpt-cpp-3d-styles`
- **Cinecode** (agent-skill): Use for short explainers or story films built in code; the guide is in Turkish. `id:sarpstar-cinecode`
- **cinematic-scroll** (agent-skill): one product or building story should unfold on scroll. `id:motionsites-ai-cinematic-scroll`
- **Claude Animated Shorts** (agent-skill): you want an agent to produce a stylised animated short end to end on your own PC. `id:mromidev-claude-animated-shorts`
- **Claude animation skills** (collection): Use for quick code-made reels; do not imitate brands or their characters. `id:artemnovitckii-claude-animation-skills`
- **claude-skill** (agent-skill): you want ready cinematic page designs to adapt. `id:motionsites-ai-claude-skill`
- **claude-skill-awwwards** (agent-skill): an agent is building a portfolio or marketing site and needs art direction and motion patterns before it writes UI. `id:tponscr-debug-claude-skill-awwwards`
- **Conceptual Smooth Rigging** (agent-skill): a Blender character pinches, loses volume or slides its feet, or an agent must build an editable 3D performance from a brief or reference. `id:gokayfem-conceptual-smooth-rigging`
- **dembrandt-skills** (agent-skill): working on typography and design systems with an agent skill. `id:dembrandt-dembrandt-skills`
- **Design Skills for Solo Founders** (agent-skill): an AI-built page looks generic or before shipping a screen. `id:jensheitmann-design-skills`
- **Fluent UI Emoji** (collection): a design needs a consistent emoji or icon asset set in several styles. `id:microsoft-fluentui-emoji`
- **Interface skills (jakubkrehel)** (agent-skill): an agent should review or polish an interface with concrete numeric rules. `id:jakubkrehel-skills`
- **jstack (JensAI skills collection)** (collection): you need one ready skill for a brand, UI or video chore; install only the folder you need. `id:jensheitmann-jstack`
- **juice-it** (agent-skill): polishing feel without changing rules. `id:theclancyjack-juice-it`
- **Letadev parkour skill and kit** (agent-skill): a three.js character needs vaulting, climbing, sliding and rolling with obstacle detection. `id:leta-gamedev`
- **material-3-skill** (agent-skill): an agent should build UI that follows Material Design 3 rules. `id:hamen-material-3-skill`
- **Motion Video Kit** (agent-skill): an agent should make a polished product commercial and have its own cut critiqued before delivery. `id:echris6-motion-video-kit`
- **MotionVariants** (collection): you want ready-made Framer Motion variants to paste into a project. `id:chrisabdo-motionvariants`
- **Nothing Design Skill** (agent-skill): you want a monochrome dot-matrix style for an interface. `id:dominikmartn-nothing-design-skill`
- **oh-my-design** (agent-skill): you want one command to install hundreds of graded company DESIGN.md references and skills into an agent project. `id:kwakseongjae-oh-my-design`
- **open-3d-skills** (agent-skill): a page needs a 3D scene or an exploded view of a product or wall build-up. `id:moh4696-open-3d-skills`
- **papercraft** (agent-skill): an agent should build pop-up paper-style games, scenes, pages or animations. `id:xikhar-papercraft`
- **reanimate** (agent-skill): you want to rebuild an animation you like in your own code and prove it moves the same. `id:niazmorshed2007-reanimate`
- **refactoring-ui-skill** (agent-skill): an agent should apply practical UI design rules to polish layouts. `id:edisonmbli-refactoring-ui-skill`
- **rossark motion skill** (agent-skill): Use to bring a brand illustration or mascot of your own to life on a page. `id:rossark0-motion-skill`
- **scroll-craft** (agent-skill): building a landing page that plays as the visitor scrolls. `id:nateherkai-scroll-craft`
- **scroll-video** (agent-skill): a rendered house or product video should be scrubbed by scrolling. `id:matheusmongarde-scroll-video`
- **scroll-video-website-skill** (agent-skill): a video must scroll smoothly on a web page. `id:musoyangrigor-scroll-video-website-skill`
- **scroll-world** (agent-skill): you want an immersive scroll-driven landing page generated by an agent. `id:oso95-scroll-world`
- **Scrolltide AI Studio skill** (agent-skill): a website or landing page should play like a film as the visitor scrolls. `id:scrolltide-ai-studio-skill`
- **stick-scene** (agent-skill): a landing page or portfolio needs a light, hand-drawn animation that explains one feature. `id:stick-scene`
- **Stikman Cerita** (agent-skill): you want Indonesian-language stickman stories with ready characters and camera recipes. `id:ridwantamami-stickman-animation-skill`
- **Stitch Design Skills** (agent-skill): an agent should design or build interfaces through Google Stitch. `id:google-labs-code-stitch-skills`
- **stylekit** (collection): you need a named visual style and a copy-ready AI prompt for web and UI design. `id:anxforever-stylekit`
- **tabler-icons** (collection): you need several thousand SVG icons. `id:tabler-tabler-icons`
- **unslop** (agent-skill): AI-generated UI looks generic and needs to be turned into a designed interface. `id:heydamir-unslop`
- **unslop-anything** (agent-skill): you want an agent to find and fix AI-looking patterns across an app. `id:erkamyaman-unslop-anything`
- **unslop-ui** (agent-skill): dashboards and UI copy read like AI boilerplate. `id:felipebasurto-unslop-ui`
- **ux-ui-agent-skills** (agent-skill): working on design work with an agent skill. `id:plugin87-ux-ui-agent-skills`
- **Wondel.ai Skills** (agent-skill): you want an agent to apply a named business or design framework. `id:wondelai-skills`

### MCP servers and agent tools (2) - full detail: [website-polish-ui-ux-and-motion/mcp-servers-and-agent-tools.md](website-polish-ui-ux-and-motion/mcp-servers-and-agent-tools.md)

- **better-design** (agent-tool): an agent should apply a consistent design system through an MCP server and shadcn registry. `id:marvkr-better-design`
- **mcp** (agent-tool): you want an agent to search and install Magic UI components from the editor through MCP. `id:magicuidesign-mcp`

### Frameworks, libraries and SDKs (85) - full detail: [website-polish-ui-ux-and-motion/frameworks-libraries-and-sdks.md](website-polish-ui-ux-and-motion/frameworks-libraries-and-sdks.md)

- **design.md** (framework): you want the format specification for DESIGN.md, a persistent description of colours, type and rules that coding agents read. `id:google-labs-code-design-md`
- **dnd-kit** (library): you need palette-to-canvas dragging, kanban columns, sortable sidebars, reorderable panels or accessible drag-and-drop outside the freeform canvas eng `id:clauderic-dnd-kit`
- **lenis** (library): a site needs buttery smooth scrolling; pairs well with GSAP ScrollTrigger; respect reduced-motion preferences. `id:darkroomengineering-lenis`
- **Lottie Web** (library): you need lightweight vector animations from After Effects playing in a web page instead of video files. `id:airbnb-lottie-web`
- **lucide** (library): you need a consistent open-source icon set (2,000+ icons) for a polished UI. `id:lucide-icons-lucide`
- **Magic UI** (component-library): you need ready animated React components for a landing page. `id:magicuidesign-magicui`
- **motion-primitives** (component-library): you want copy-paste animated React and Tailwind components built on Motion. `id:ibelick-motion-primitives`
- **SmoothUI** (component-library): building a React/Tailwind interface that needs ready-made animated components driven by Motion or GSAP. `id:smoothui`
- **tailwindcss** (framework): styling with utility classes. `id:tailwindlabs-tailwindcss`
- **ui** (component-library): you want copy-paste accessible React components agents know well. `id:shadcn-ui-ui`
- **web-vitals** (library): you want to measure Core Web Vitals from real visitors in your site code. `id:googlechrome-web-vitals`
- **AIEV** (framework): you want Claude to direct a full motion-graphics edit. `id:notivn-aiev`
- **animaJS** (library): Use to study or add animals with richer motion than simple code-drawn shapes. `id:maxliebscher-animajs`
- **Animate.css** (library): you need quick CSS animation classes. `id:animate-css-animate-css`
- **Anime.js** (library): you want a small animation library for choreographed web animation with timelines and staggers. `id:juliangarnier-anime`
- **AnimXYZ** (library): you want composable CSS animations. `id:ingram-projects-animxyz`
- **ant design** (library): you need an enterprise-grade React UI library and design language. `id:ant-design-ant-design`
- **Astryx** (library): starting a React 19 project that needs a large accessible component library designed to be legible to coding agents. `id:astryx`
- **AutoAnimate** (library): you want instant smooth transitions on list changes. `id:formkit-auto-animate`
- **axe-core** (library): automating accessibility checks. `id:dequelabs-axe-core`
- **BackstopJS** (framework): regression-testing web page layouts by screenshots; aimed at CSS, so likely more than a 3D pipeline needs. `id:garris-backstopjs`
- **Bklit UI** (library): a React or React Native app needs composable chart components beyond the basics, in a shadcn-compatible style. `id:bklit-ui`
- **Compose-Cropper** (library): an Android app needs a customizable image cropper. `id:smarttoolfactory-compose-cropper`
- **cropperjs** (library): a web app needs a standard image cropping widget. `id:fengyuanchen-cropperjs`
- **Croppie** (library): you want a lightweight avatar-style cropper. `id:foliotek-croppie`
- **Cult UI** (component-library): you want distinctive animated components you can drop into a shadcn project. `id:nolly-studio-cult-ui`
- **daisyui** (component-library): you want the most popular free Tailwind CSS component library with themes and plain class names. `id:saadeghi-daisyui`
- **dotLottie web** (library): playing compact Lottie files in the browser. `id:lottiefiles-dotlottie-web`
- **flutter** (framework): building one app for iOS, Android and web in Dart. `id:flutter-flutter`
- **Fusion** (library): Use to build Roblox menus, shops and HUDs from state. `id:dphfox-fusion`
- **godot-motion-matching** (library): Use only in Godot when blend trees feel stiff. `id:guilhermegsousa-godot-motion-matching`
- **goey-toast** (component-library): you want a gooey morphing toast component built on Sonner. `id:anl331-goey-toast`
- **iconoir** (library): you want a free MIT icon set with solid variants as an alternative to Lucide. `id:iconoir-icons-iconoir`
- **itshover** (component-library): buttons and menus need icons that animate on hover. `id:itshover-itshover`
- **jest-axe** (library): you want axe accessibility assertions inside Jest tests. `id:nickcolley-jest-axe`
- **jest-image-snapshot** (library): you want image snapshot assertions in Jest for visual regression. `id:americanexpress-jest-image-snapshot`
- **Kokonut UI** (library): building a React chat or agent interface and you want ready-made conversation, prompt-input and action components in the shadcn style. `id:kokonut-ui`
- **line-art-animation** (library): Use to show a service at work as a living line drawing on a web page. `id:jdhruv14-line-art-animation`
- **locomotive-scroll** (library): you want viewport detection and parallax with smooth scrolling. `id:locomotivemtl-locomotive-scroll`
- **looseleaf** (component-library): you want a hand-drawn paper look for shadcn/ui components, with an accessible registry. `id:kevintngo-looseleaf`
- **lottie-ios** (library): shipping Lottie animations in an iOS app. `id:airbnb-lottie-ios`
- **lottie-react-native** (library): shipping Lottie animations in a React Native app. `id:lottie-react-native-lottie-react-native`
- **Magic UI Pro** (component-library): you want paid, polished animated landing-page sections and templates for a React/Tailwind site. `id:magic-ui-pro`
- **ManimGL** (library): Use for maths-style explanations; the community edition is a separate project already listed. `id:3b1b-manim`
- **Material Line Icons (line-md)** (library): you need ready animated icons. `id:cyberalien-line-md`
- **mona-sans** (library): you want a free variable font with width and weight axes for headings and UI. `id:github-mona-sans`
- **motion anything** (library): you want an open-source, chat-driven motion engine where you describe the feel and the AI ships the animation. `id:nexu-io-motion-anything`
- **Motion for Vue** (library): animating a Vue app. `id:motiondivision-motion-vue`
- **MotionMatching for Unity** (library): Use only if the game is built in Unity. `id:jlpm22-motionmatching`
- **next-view-transitions** (library): you want the CSS View Transitions API in the Next.js App Router. `id:shuding-next-view-transitions`
- **onborda** (component-library): you want an animated product tour or onboarding flow for Next.js. `id:uixmat-onborda`
- **pixelfx** (library): a game, video or web project needs retro pixel-art effects as code rather than hand-drawn assets. `id:pixelfx`
- **pixelmatch** (library): comparing two screenshots pixel by pixel in Node or the browser, as Playwright does internally. `id:mapbox-pixelmatch`
- **Popmotion** (library): you need low-level spring and inertia animation. `id:popmotion-popmotion`
- **pqoqubbw icons** (component-library): a React UI needs animated icons without adding an icon font. `id:pqoqubbw-icons`
- **PulsoIcon-Package** (component-library): you want animated React icons covering every Lucide icon plus brand logos. `id:citypulso-pulsoicon-package`
- **r3f-scroll-rig** (library): you want 3D meshes synced with DOM elements while scrolling. `id:14islands-r3f-scroll-rig`
- **React** (library): you need the React source and docs behind most modern web UIs. `id:facebook-react`
- **react bits** (library): you want copy-in animated, interactive React and Next.js components for a standout landing page. `id:davidhdev-react-bits`
- **recursive** (library): you want a free variable font family that works for both code and UI. `id:arrowtype-recursive`
- **reg-suit** (framework): you want CI visual regression reports with a hosted snapshot store. `id:reg-viz-reg-suit`
- **retargeting-threejs** (library): one walk or riding animation must play on a different character. `id:upf-gti-retargeting-threejs`
- **Rive runtime** (library): embedding interactive Rive animations. `id:rive-app-rive-runtime`
- **rive-react** (library): using Rive animations in a React app. `id:rive-app-rive-react`
- **Sakuga VFX** (component-library): a playful site needs buttons, toggles or menus that react with expressive animation. `id:sakuga-vfx`
- **shadcnspace** (component-library): you want shadcn/ui blocks, components and full templates. `id:shadcnspace-shadcnspace`
- **Skiper UI** (component-library): you want standout interaction effects such as image reveals or a dynamic island in a shadcn project. `id:skiper-ui`
- **snapcn** (component-library): you want a shadcn registry of Remotion components (text reveal, device frame, terminal) for product demo videos. `id:shadcn-labs-snapcn`
- **ssgoi** (library): you need animated page transitions that also work in Safari across SSR frameworks. `id:meursyphus-ssgoi`
- **storybook** (framework): developing and documenting UI components in isolation. `id:storybookjs-storybook`
- **svelte** (framework): building UIs with a compiler-based framework. `id:sveltejs-svelte`
- **svelte-tweakpane-ui** (library): you want Tweakpane controls in a Svelte app. `id:kitschpatrol-svelte-tweakpane-ui`
- **swup** (library): a server-rendered site needs animated page transitions. `id:swup-swup`
- **syntaxui** (component-library): you want Tailwind components and effects with Framer Motion to copy into a project. `id:syntaxui-syntaxui`
- **Tailwind CSS** (framework): Style standalone HTML reports and briefing docs via the CDN build — polished folio layouts with no build tooling, everything inline in one file. `id:tailwindcss`
- **Theatre.js** (library): you need detailed, editable keyframe animation for the web or Three.js scenes with a visual timeline. `id:theatre-js-theatre`
- **theme-toggle-effect** (library): you want a smooth animated dark and light mode toggle using view transitions. `id:rudrodip-theme-toggle-effect`
- **three-ws-retarget** (library): one animation set must drive many characters. `id:nirholas-three-ws-retarget`
- **tremor** (library): you want copy-and-paste React, Tailwind and Radix components for dashboards and web apps. `id:tremorlabs-tremor`
- **ui** (component-library): you are building a React music or podcast interface and want shadcn-style audio players and controls you own and can restyle. `id:audiocn-ui`
- **ui-components** (component-library): you need a set of ready animated components across React, Next.js and React Native. `id:starc007-ui-components`
- **uitripled** (component-library): you want animated UI blocks and full pages for shadcn/ui and Base UI built with Framer Motion. `id:moumen-soliman-uitripled`
- **Unlumen UI** (component-library): you need shadcn-compatible React components with canvas or WebGL effects. `id:unlumen-ui`
- **uselayouts** (component-library): you want animated React components and micro-interactions with Framer Motion and Tailwind. `id:iurvish-uselayouts`
- **Vanta** (library): a landing page or site needs an animated interactive background quickly; test mobile performance and note the maintenance status before committing. `id:vanta`

### Apps, platforms, APIs and websites (43) - full detail: [website-polish-ui-ux-and-motion/apps-platforms-apis-and-websites.md](website-polish-ui-ux-and-motion/apps-platforms-apis-and-websites.md)

- **hyperframes** (app): Generate and refine code-editable videos and motion designs using the HyperFrames editor. `id:github-heygen-com-hyperframes`
- **lighthouse** (utility): auditing page speed, SEO and accessibility. `id:googlechrome-lighthouse`
- **Mixamo** (platform): characters need rigging and quality animations fast and free — pairs with any engine. `id:mixamo`
- **Motion** (website): animating web UI with a modern library. `id:motion-dev`
- **Twinmotion** (app): Use for fast client walkthrough videos and real-time presentations of BIM models with minimal setup time. `id:twinmotion`
- **10 Claude Animation Styles (prompts)** (website): you need named animation style vocabularies to steer Claude-generated motion pieces. `id:hammad-claude-animation-styles`
- **Animouse** (app): walk, run and strafe clips must blend by speed and direction in plain three.js. `id:jango-git-animouse`
- **Aseprite** (app): Use for serious pixel-art and sprite animation work. `id:aseprite`
- **Blender** (app): a project needs full-featured free 3D authoring, rendering or animation, or as the host application for the many Blender MCP and plugin entries. `id:blender`
- **Cinevva Auto Rigger** (website): a static character or four-legged model needs a quick rig and preset clips in the browser, without installing Blender. `id:cinevva-auto-rigger`
- **Cult UI MCP server docs** (website): an agent should pick and add Cult UI components itself. `id:cult-ui-mcp-server`
- **design-md-chrome** (utility): you want to extract the styles of any website into a DESIGN.md and design skill; extract from sites you may reference, not to clone them. `id:bergside-design-md-chrome`
- **design-tokens** (utility): you want to export Figma styles as design tokens JSON for Style Dictionary. `id:lukasoppermann-design-tokens`
- **Framer** (platform): you want polished animated marketing sites without code. `id:framer`
- **Gait Motion** (utility): you need a small, offline, editable walk or jog cycle to study or retarget, without motion-capture data or accounts. `id:na-bey-gait-motion`
- **Google Stitch** (platform): you want AI-generated UI mockups with code export. `id:google-stitch`
- **Graphite** (app): you need free vector and raster graphics editor. `id:graphiteeditor-graphite`
- **lighthouse-ci** (utility): you want Lighthouse to run on every commit and fail on regressions. `id:googlechrome-lighthouse-ci`
- **lighthouse-ci-action** (utility): you want a GitHub Action that audits URLs with Lighthouse. `id:treosh-lighthouse-ci-action`
- **loki** (utility): you want visual regression tests for Storybook components. `id:oblador-loki`
- **Magic Patterns** (platform): you want a fast UI prototype from a prompt. `id:magic-patterns`
- **ManimGX documentation** (website): an agent needs ManimGX's install steps and API before writing a scene. `id:manimgx-docs`
- **Mesh2Motion** (app): you want a free, open-source Mixamo alternative, especially for animals or creatures, with assets cleared for commercial use. `id:mesh2motion`
- **odiff** (utility): you need very fast image comparison from the command line or Node. `id:dmtrkovalenko-odiff`
- **pa11y** (utility): you want an automated accessibility test from the command line; automated tools catch only part of WCAG issues. `id:pa11y-pa11y`
- **pa11y-ci** (utility): you want accessibility checks to run in CI over a list of URLs. `id:pa11y-pa11y-ci`
- **pa11y-dashboard** (app): you want a dashboard that monitors the accessibility of your pages over time. `id:pa11y-pa11y-dashboard`
- **PageSpeed Insights** (utility): checking whether a page passes Core Web Vitals and what specifically to fix first. `id:pagespeed-insights`
- **Patatap** (website): Explore immediate sound-reactive visual patterns and keyboard-driven motion interaction. `id:patatap-sound-animation`
- **Quaternius asset packs** (website): the game needs an animated horse, animals or people without modelling them. `id:quaternius-asset-packs`
- **React Bits — Animated Components** (website): Find ready-to-adapt animated React components and interactive frontend effects. `id:reactbits-website`
- **rigcheck** (app): many clips or characters were retargeted and broken ones must be caught before players see them. `id:gourav2609-rigcheck`
- **Rigmatik** (app): Use to turn a few key poses into a game animation, or to try its free attack clips. `id:rigmatik`
- **Rive** (platform): you need interactive animated UI or characters. `id:rive-app-site`
- **storybook-design-token** (utility): you want design tokens from your stylesheets documented inside Storybook. `id:ux-and-i-storybook-design-token`
- **SuperDesign** (app): you want an agent to produce and iterate UI design options before coding the front end. `id:superdesigndev-superdesign`
- **T3 Code** (app): you want one fast front end for several coding agents instead of separate terminals. `id:pingdotgg-t3code`
- **three-blendtree** (app): only speed-based blending is needed and a full state machine is too much. `id:jmschrack-three-blendtree`
- **three.js animation examples** (app): you need the reference way to blend, layer or retarget clips before adding a library. `id:threejs-official-animation-examples`
- **tints.dev** (utility): you need an 11-step colour scale for Tailwind from one brand colour. `id:simeongriggs-tints-dev`
- **Uizard** (platform): non-designers need quick app mockups. `id:uizard`
- **Visily** (platform): turning sketches into wireframes. `id:visily`
- **Visual-Regression-Tracker** (app): you want a self-hosted tool to review screenshot differences across builds. `id:visual-regression-tracker-visual-regression-tracker`

### Models, research and datasets (3) - full detail: [website-polish-ui-ux-and-motion/models-research-and-datasets.md](website-polish-ui-ux-and-motion/models-research-and-datasets.md)

- **AnimateDiff** (model): you want to animate an existing Stable Diffusion style or character checkpoint. `id:guoyww-animatediff`
- **GDC: Inertialization in Gears of War** (research): blends cause mush or foot sliding. `id:gdcvault-inertialization-gears`
- **The Orange Duck: Dead Blending** (research): implementing smooth animation switches in code. `id:theorangeduck-dead-blending`

### Learning, examples and other (22) - full detail: [website-polish-ui-ux-and-motion/learning-examples-and-other.md](website-polish-ui-ux-and-motion/learning-examples-and-other.md)

- **community-group** (repository): you want brand colors, type and spacing stored as a portable design-token file that tools and agents can read. `id:design-tokens-community-group`
- **GSAP** (repository): you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. `id:greensock-gsap`
- **AI animation pipeline (lyrics to video)** (example): Use as a worked example of making animation without paid tools. `id:xliuliu66x-maker-ai-animation-pipeline`
- **animata** (repository): you want copy-paste animation and interaction snippets for a React site. `id:codse-animata`
- **chanhdai.com** (repository): you want a pixel-perfect developer portfolio that is also a shadcn registry, as a reference for polish. `id:ncdai-chanhdai-com`
- **ClaudeAnimationBase** (example): you want a starter for Claude-made animations. `id:johnheibel-claudeanimationbase`
- **motion** (repository): you want a modern animation library for React or plain JavaScript (formerly Framer Motion). `id:motiondivision-motion`
- **Motion** (repository): you want animations and transitions for an iOS app. `id:cosmicmind-motion`
- **motion canvas** (repository): you want to build animated explainer visuals as code and preview them in an editor. `id:motion-canvas-motion-canvas`
- **Motion-Matching (reference)** (example): Use to understand very fluid movement before building or picking a plugin. `id:orangeduck-motion-matching`
- **Nextjs-tailwindcss-blog-template** (example): you want an SEO-ready Next.js blog template. `id:codebucks27-nextjs-tailwindcss-blog-template`
- **oil motion** (repository): you want Claude Code or Codex to build scroll- and mouse-driven web animation. `id:oil-oil-oil-motion`
- **open-react-template** (repository): you want a free React and Next.js landing page template for SaaS or open-source projects. `id:cruip-open-react-template`
- **Patch Motion Lab** (example): you want ready motion clips as GLB files for a Three.js scene, or to see how video-derived motion transfers onto a rig before building your own. `id:patch-blendi-motion-lab`
- **react native motion** (repository): you want an animation helper library for React Native. `id:xotahal-react-native-motion`
- **Residence scroll tour** (example): Use to study a scroll camera path from building to interior. `id:spectertechnologies9-scroll-residence`
- **Sheer kit** (repository): you need a quick branded logo-reveal loop and want a single-prompt agent-driven Blender recipe to adapt. `id:sheer-kit`
- **Spring-It-On** (example): animation changes pop or feel stiff and you want the underlying formulas. `id:orangeduck-spring-it-on`
- **The Wanted Engine** (digital-product): you want a ready-made production kit for 3D explainer reels and accept creator-reported results as marketing claims. `id:wanted-engine`
- **threejs-vr-avatar** (example): feet or hands must reach targets. `id:qmisslin-threejs-vr-avatar`
- **toyxyz RGB MoCap** (repository): walkthroughs or presentations need human motion/avatars captured without mocap hardware. `id:toyxyz-rgbmocap`
- **webgpu_animation_retargeting** (example): you need working source for animation retargeting. `id:threejs-example-webgpu-animation-retargeting`

