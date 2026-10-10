# Frontend catalog

Loaded by lazy-skills Frontend mode. Skill names must exist on the machine; if one does not, use the nearest in its category and note the mismatch.

## Pipelines (default order)
- **New page or app:** stack skill -> `ui-ux-pro-max` or `design-taste-frontend` (direction) -> `anti-ai-glowup` (lock an anchor) -> component skills -> `accessibility` -> `performance`.
- **Polish a built site:** `site-glow-up` (runs design, de-ai, art, motion, copy; `anchor=` adds `anti-ai-glowup`).
- **Audit only:** `web-quality-audit`, `accessibility`, `core-web-vitals`, `web-design-reviewer`, `react-doctor`, `visual-critique:critique-screen`.
- **Animation:** `ui-animation` (principles, CSS-first) -> `gsap-*` or `framer-motion-animator` -> `motion-pass`; mobile: `expo-animation`.
- **Ship:** `best-practices`, `seo`, `core-web-vitals`, then the stack's deploy skill.

## Catalog

### Design direction and anti-slop
`ui-ux-pro-max` (styles, palettes, fonts, 160+ palettes), `design-taste-frontend`, `stitch-design-taste`, `impeccable`, `frontend-design`, `anti-ai-glowup` (P0/P1 audit, 8 anchors, theme cycling), `de-ai-design`, `de-ai-copy`, `hand-redraw`, `design-theory-pass`, `site-glow-up`, `high-end-visual-design`, `minimalist-ui`, `industrial-brutalist-ui`, `gpt-taste`, `brand`, `brand-guidelines`, `theme-factory`, `canvas-design`, `imagegen-frontend-web`, `imagegen-frontend-mobile`, `web-design-reviewer`, `visual-critique:*` (color, typography, hierarchy, composition, density, brand consistency, affordance).

### Design systems, tokens, components
`design-system`, `design-systems:*` (token, component-spec, theming, pattern library, motion, icons), `ui-design-system`, `tailwind-design-system`, `building-components`, `ui-styling`, `ui-design:*` (color, type scale, spacing, layout grid, responsive, dark mode), `shadcn`, `shadcn-ui`, `shadcn-ui-nextjs`, `shadcn-component-discovery`, `shadcn-component-review`, `shadcnblocks-ui`, `reka-ui`, `nuxt-ui`, `frontend-ui-engineering`, `senior-frontend`, `web-artifacts-builder`.

### Animation and motion
`ui-animation`, `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`, `gsap-react`, `gsap-frameworks`, `gsap-performance`, `framer-motion-animator`, `threejs-animation`, `motion-pass`, `interaction-design:*` (micro-interactions, loading states, state machines, feedback), `expo-animation`.

### Frameworks and libraries
- **React:** `react-dev`, `vercel-react-best-practices`, `react-doctor`, `react-state-management`, `react-router-framework-mode`, `tanstack-query-best-practices`, `tanstack-start-best-practices`.
- **Next.js:** `nextjs-app-router-patterns`, `clerk-nextjs-patterns`.
- **Vue / Nuxt:** `vue`, `vue-best-practices`, `vue-debug-guides`, `vue-pinia-best-practices`, `create-adaptable-composable`, `nuxt`, `nuxt-ui`.
- **Svelte:** `svelte-code-writer`, `sveltekit-svelte5-tailwind-skill`.
- **Angular (deprecated upstream, prefer github.com/angular/skills):** `angular-component`, `angular-signals`, `angular-forms`, `angular-routing`, `angular-http`, `angular-di`.
- **TypeScript and build:** `mastering-typescript`, `typescript-clean-code`, `vite`, `vitepress`, `turborepo`, `monorepo-management`, `link-workspace-packages`, `nx-*`.

### Performance, quality, SEO
`performance`, `core-web-vitals`, `web-quality-audit`, `best-practices`, `seo`, `code-review-expert`, `vibe-security-audit`.

### Accessibility and inclusive design
`accessibility`, `a11y-audit`, `accessibility-decisions:*`, `accessible-content:*`, `adaptive-interfaces:*`, `cognitive-accessibility:*`, `inclusive-interaction:*`, `inclusive-personas:*`.

### Testing and browser automation
`playwright-best-practices`, `playwright-cli`, `playwright-skill`, `playwright-explore-website`, `playwright-generate-test`, `e2e-testing-patterns`, `typescript-e2e-testing`, `typescript-unit-testing`, `webapp-testing`, `agent-browser`, `chrome-devtools`.

### Mobile (Expo / React Native)
Start with `expo-overview`. Then `expo-router`, `expo-native-ui`, `expo-ui`, `expo-design-system`, `expo-animation`, `expo-data-fetching`, `expo-dom`, `expo-web-to-native`, `expo-project-structure`, `expo-upgrade`, `expo-dev-client`, `eas-*`, `react-native-best-practices`, `swiftui-pro`.

### Video and 3D
`remotion` and `remotion-*` (best-practices, create, render, captions, maps, studio, saas...), `threejs-animation`.

### Data, auth, backend touchpoints
`supabase`, `supabase-postgres-best-practices`, `prisma-*`, `better-auth-best-practices`, `clerk`, `clerk-setup`.

### Process and UX strategy (when the task is planning, not code)
`ux-strategy:*`, `design-research:*`, `design-ops:*`, `design-critique`, `interaction-design:*`, `prototyping-testing:*`, `designer-toolkit:*`.

## Rules of thumb
- Pick direction before decoration: a locked anchor/token set beats ten polish passes.
- One animation library per project; match what `package.json` already uses.
- Prefer stack-native skills over generic ones; prefer audit-then-fix over blind rewrite.
- Keep the loaded set small: three skills, not thirty.
