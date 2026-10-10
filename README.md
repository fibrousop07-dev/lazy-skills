# lazy-skills

A Claude Code skill that routes multi-step or multi-tool tasks to the right combination of connected skills — without loading every skill's full instructions upfront. Includes an optional prompt-keyword hint hook and a one-command installer for a known-good skill set.

## Why

A large skill library only stays cheap if the model doesn't pay a token tax just for it existing. Every skill's frontmatter is already in context all the time (cheap, unavoidable). The expensive part is a skill's *body*, which only loads once it triggers. The risk with a big library isn't the skill count — it's tasks that quietly need two or three skills working together, where only loading the first one leaves you improvising the rest.

`lazy-skills` handles that narrow job: when a task looks like it needs more than one connected skill, it figures out which ones *before* starting, loads only those, and gets out of the way entirely for single-skill tasks.

## The actual selling point: you don't need to type `/lazy-skills`

This is a skill, not a command you have to remember. Claude Code auto-triggers it from its description whenever a task's shape matches — multiple chained actions, or uncertainty about whether companion skills exist. Just describe what you want normally:

> "Query my orders table, format the SQL, and validate it against my schema before running it in prod."

That's it. No slash command required. The `/lazy-skills` wrapper (see below) exists purely as a convenience for when you want to invoke it explicitly — not because you need it to work.

## How it works

1. **Decide if the task needs the graph at all.** Most tasks don't — single-skill work skips everything below with zero overhead.
2. **Consult the dependency graph** (`references/skill_map.json`) — either by reading it directly or resolving it programmatically with `scripts/check_deps.py <skill-name>`.
3. **Load connected skills just-in-time**, not upfront. Only read a connected skill's `SKILL.md` right before you're about to use it.
4. **Grow the graph from real usage.** It ships with one small worked example rather than a speculative map of every skill — a guessed dependency is often wrong, and a wrong edge is worse than a missing one.

## Features

- **Automatic multi-skill routing** — chains connected skills together for tasks that span more than one domain, without you naming them.
- **Zero overhead on single-skill tasks** — the dependency graph is only consulted when the task's shape actually warrants it.
- **Graceful degradation** — if a graph edge points at a skill you don't have installed, it says so and keeps going instead of failing.
- **Grows from real usage, not guesswork** — ships with one worked example; you add real edges as you notice yourself chaining skills together.
- **Frontend mode** — a built-in catalog (`references/frontend_catalog.md`) of ~150 frontend skills (design, anti-AI polish, components, animation, frameworks, performance, accessibility, testing, Expo, Remotion) with default pipelines; routes UI tasks to at most three skills just-in-time.
- **Optional prompt-keyword hint hook** — a companion `UserPromptSubmit` hook (see `optional-hooks/`) that scans your prompt for design/frontend keywords and surfaces relevant installed skills as context, deterministically (no LLM classifier, so it can't misfire and block your prompt).
- **One-command bootstrap installer** — `bootstrap/install.sh` / `bootstrap/install.ps1` reinstall a known-good skill set from each skill's original author's repo, for parity across machines.

## Install

Drop this directory into your Claude Code skills path:

```
~/.claude/skills/.agents/skills/lazy-skills/
```

### Optional: explicit `/lazy-skills` command

Add a project-local or global `.claude/commands/lazy-skills.md` wrapper if you want an explicit entry point:

```markdown
---
description: Route a multi-step or multi-skill task through the lazy-skills orchestrator
---

Use the `lazy-skills` skill to handle the following task.

Task: $ARGUMENTS
```

Again — this is optional convenience, not a requirement. The skill triggers on its own.

### Optional: prompt-keyword hint hook

Merge `optional-hooks/prompt-suggestion-hook.json` into your `~/.claude/settings.json` (under the top-level `hooks` key) if you want Claude to surface relevant skill names whenever your prompt mentions design/UI/frontend keywords. It's a plain `command`-type hook that does deterministic keyword matching and only ever emits `additionalContext` — it cannot block or interrupt a prompt, by construction (no `decision`/`continue` fields anywhere in it).

### Optional: bootstrap the full skill set

```bash
bash bootstrap/install.sh        # macOS/Linux/Git Bash
powershell -File bootstrap/install.ps1   # Windows PowerShell
```

This reinstalls a known-good set of skills — including this one — by pulling each one directly from its original author's repo via `npx skills add`. It does **not** bundle anyone else's skill code in this repository; see [Where the bootstrap installer's skills come from](#where-the-bootstrap-installers-skills-come-from) below.

## Usage

Just describe a multi-step task naturally — see the selling-point section above. With the optional slash command installed:

```
/lazy-skills query orders table, format the SQL, and validate it against my schema before prod
```

## Files

```
lazy-skills/
├── SKILL.md                          # Core orchestrator instructions
├── references/
│   └── skill_map.json                # Dependency graph (starts with one worked example)
├── scripts/
│   └── check_deps.py                 # Resolve connected skills programmatically
├── evals/
│   └── evals.json                    # Test case definitions
├── optional-hooks/
│   └── prompt-suggestion-hook.json   # Deterministic keyword-based skill-hint hook
└── bootstrap/
    ├── install.sh                    # Reinstall a known-good skill set (bash)
    └── install.ps1                   # Reinstall a known-good skill set (PowerShell)
```

## Extending the graph

Add real entries to `references/skill_map.json` as you notice yourself chaining two skills together on an actual task:

```json
"my-skill": {
  "intent": "What this skill does",
  "connects_to": ["other-skill"],
  "connection_reason": "Why they're usually needed together"
}
```

## ⚠️ Portability — the graph is environment-specific

The `skill_map.json` in this repo currently references skills installed in *one particular environment* (a chain across `ui-ux-pro-max`, `impeccable`, `a11y-audit`, and `gsap-react`). These are just names on disk under someone's `~/.claude/skills/.agents/skills/` — they are **not guaranteed to exist wherever you install `lazy-skills`**.

This is expected and handled gracefully: per Step 3 of `SKILL.md`, if a graph node doesn't resolve to an actually-installed skill, `lazy-skills` doesn't error — it proceeds without that skill and tells you about the mismatch. But it does mean the graph as shipped won't provide real routing value until you either:

1. Install the same skills the graph references (the bootstrap installer above gets you most of the way there), or
2. Rewrite `references/skill_map.json` to reflect whatever's actually installed in your own environment.

Check what you actually have before trusting any edge in this file:
```bash
ls ~/.claude/skills/.agents/skills/
```

## Where the bootstrap installer's skills come from

`bootstrap/install.sh` / `install.ps1` re-run `npx skills add <repo>` against each skill's original author's GitHub repository — this repo does not contain copies of their code. You get each author's current version and whatever license they actually published under, rather than a stale mirror maintained here.

| Skill source | What it adds |
|---|---|
| anthropics/skills | Anthropic's official skill collection (frontend-design, docx/pdf/pptx/xlsx, canvas-design, etc.) |
| nextlevelbuilder/ui-ux-pro-max-skill | UI/UX design intelligence (styles, palettes, font pairings) |
| leonxlnx/taste-skill | Design taste variants — minimalist, brutalist, premium |
| greensock/gsap-skills | Official GSAP animation skills (core, react, scrolltrigger, etc.) |
| shadcn-ui/ui | shadcn component management |
| hamen/material-3-skill | Material Design 3 (Jetpack Compose, Flutter, web) |
| alirezarezvani/claude-skills | Large general-purpose skill collection (300+) |
| twostraws/swiftui-agent-skill | SwiftUI best-practices review |
| felipechaux/kmp-compose-multiplatform-skill | Kotlin Multiplatform + Compose |
| rebelytics/one-skill-to-rule-them-all | Task-pattern observation |
| vercel-labs/skills | Skill discovery helper |
| obra/superpowers | TDD, git worktrees, code review workflows |
| pbakaus/impeccable | Frontend design critique/polish |
| Graphify-Labs/graphify | Codebase-to-knowledge-graph |
| DietrichGebert/ponytail | Code audit, technical debt, review |

## License

MIT for the code and text in this repository. Skills installed via the bootstrap installer are fetched directly from their own authors' repositories and remain under whatever license each author published under — check each source individually if that matters for your use case.
