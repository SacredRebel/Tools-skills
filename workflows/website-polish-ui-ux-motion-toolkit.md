# Website polish toolkit: UI, UX, motion, React Bits and quality checks

For the owner and agents polishing a live website. Start from `routing/topics/website-polish-ui-ux-and-motion.md`. Every tool named is in `catalog/tools.json`. Nothing here was run end to end; try changes on a branch or preview deployment and review with your own eyes.

## How to polish in the right order
Polish gets worse when motion and effects come before structure. Work top down:
1. **Direction:** write a DESIGN.md (colours, type, spacing, tone) so every agent edit stays on style.
2. **Anti-slop pass:** remove generic AI-looking layouts, default gradients and filler copy.
3. **Layout, type, colour, spacing:** fix hierarchy first.
4. **Components and icons:** replace rough parts with polished, consistent ones.
5. **Motion:** add a few purposeful animations, then smooth scroll and page transitions.
6. **Quality gates:** accessibility, performance, responsive and visual-regression checks.
7. **Review:** screenshots at phone, tablet and desktop width, light and dark.

## 1. Direction and design-system files
- Spec and collections: `google-labs-code/design.md` (the format), `VoltAgent/awesome-design-md`, `VoltAgent/awesome-claude-design`, `bergside/awesome-design-skills`, `rohitg00/awesome-claude-design`, `kwakseongjae/oh-my-design`.
- Extract from a reference site you may study: `bergside/design-md-chrome`. Take inspiration; do not clone someone's brand.
- Tokens: `lukasoppermann/design-tokens` (Figma export), `SimeonGriggs/tints.dev` (Tailwind colour scales), Storybook token docs, the design-tokens community format in the catalog.

## 2. Taste and anti-slop skills (for the agent doing the edits)
`pbakaus/impeccable`, `leonxlnx/taste-skill`, `nextlevelbuilder/ui-ux-pro-max-skill`, `jakubkrehel/skills`, `edisonmbli/refactoring-ui-skill`, the unslop skills (`heydamir/unslop`, `felipebasurto/unslop-ui`, `erkamyaman/unslop-anything`), `marvkr/better-design`, `AnxForever/stylekit`, `21st-dev` skill and Magic MCP. Load one taste skill, not all; check which fits and read it first.

## 3. Component and effect libraries (copy-paste)
| Need | Options |
|---|---|
| Animated effects and backgrounds | **React Bits** (`DavidHDev/react-bits`, site and CLI tools, MCP server `ceorkm/reactbits-mcp-server`, skill `philotheephilix/reactbits-dev-skill`), Magic UI, Cult UI, Skiper UI, SmoothUI, Animata, `uselayouts`, `uitripled`, `SyntaxUI`, `starc007/ui-components`, `spectrum-ui` style kits |
| Base components | shadcn/ui, DaisyUI, Radix, Tremor for dashboards, `shadcnspace` blocks |
| Distinct looks | `looseleaf` (hand-drawn), `React95`-style retro only if on brand |
| Icons | Lucide, Iconoir, animated `PulsoIcon-Package` |
| Details | `goey-toast` (toasts), `onborda` (product tours), Storybook for review |
| Reference | `chanhdai.com` portfolio and registry, `cruip/open-react-template`, Mobbin for patterns |
Pick one base system and one effects library. Mixing three libraries creates inconsistent radii, shadows and motion.

## 4. Motion and interaction
- **Principles first:** `LottieFiles/motion-design-skill` and the motion skills in `workflows/motion-design-toolkit.md`.
- **Animation engines:** Motion (framer-motion), GSAP with its skills and ScrollTrigger, anime.js, Theatre.js, Lottie and dotLottie, Rive, Spline for 3D embeds, three.js and react-three-fiber (`14islands/r3f-scroll-rig` syncs 3D with scroll).
- **Smooth scroll:** `darkroomengineering/lenis` (pairs with GSAP), `locomotive-scroll`; check reduced-motion and keyboard scrolling afterwards.
- **Page transitions:** `shuding/next-view-transitions`, `swup`, `ssgoi` (works in Safari), `rudrodip/theme-toggle-effect` for a theme switch.
- **Reveal and micro-interactions:** `awesome-reveal`, `MotionVariants`, `formkit/auto-animate`, `animate.css`.
- **Use sparingly:** `tholman/cursor-effects` and heavy shader or WebGL backgrounds cost performance and can hurt accessibility.
- Motion rules: 150-300 ms for UI feedback, longer only for hero moments; animate transform and opacity; one easing family; honour `prefers-reduced-motion`; never block content behind an animation.

## 5. Quality gates
- **Accessibility:** `axe-core`, `jest-axe`, `pa11y`, `pa11y-ci`, `pa11y-dashboard`, Lighthouse. Automated tools find only part of the problems; also test keyboard navigation, focus rings, contrast and a screen reader.
- **Performance:** Lighthouse, `lighthouse-ci` and `treosh/lighthouse-ci-action` in CI, `GoogleChrome/web-vitals` for real users, `addyosmani/web-quality-skills` for an agent-led fix list, `jampack` for static sites, gltf and image tools in the catalog for heavy media.
- **Visual regression:** Playwright screenshots (`microsoft/playwright-mcp`), `jest-image-snapshot`, `loki` for Storybook, `Visual-Regression-Tracker`, `awesome-regression-testing` as a list.
- **Cross-device:** test 360, 768, 1280 and 1920 px widths, light and dark, slow network.

## 6. Quick polish checklist
- One type scale, 2 fonts at most; check line length (45-75 characters) and contrast (4.5:1 body text).
- Consistent spacing scale; align to a grid; generous whitespace around the hero and calls to action.
- Real photography or on-brand illustration, not default stock; compressed images with width and height set.
- Focus states, hover states, empty and error states, loading skeletons.
- Hero loads fast (aim to keep Largest Contentful Paint good), no layout shift, no autoplay sound.
- Meaningful link text, alt text, form labels; test with keyboard only.
- Remove any animation that does not help the user understand something.

## Agent hand-off prompt
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/website-polish-ui-ux-and-motion.md, workflows/website-polish-ui-ux-motion-toolkit.md and workflows/motion-design-toolkit.md in https://github.com/SacredRebel/Tools-skills. I am polishing [site URL / repo]. Give me a TOOL PLAN in this order: (1) DESIGN.md direction, (2) one taste or anti-slop skill, (3) base component system plus one effects library (React Bits or Magic UI), (4) motion (engine, smooth scroll, page transitions) with reduced-motion handling, (5) quality gates: axe or pa11y, Lighthouse CI, visual regression screenshots at 360, 768, 1280 and 1920 px. For every need name the chosen tool, why, how to apply it to my stack, a fallback and a "Considered and rejected" line. Work on a branch or preview, show me before and after screenshots, and do not install packages or deploy without my approval.
```
