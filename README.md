# lazy-skills

A Claude Code skill that routes multi-step or multi-tool tasks to the right combination of connected skills — without loading every skill's full instructions upfront.

## Why

A large skill library only stays cheap if the model doesn't pay a token tax just for it existing. Every skill's frontmatter is already in context all the time (cheap, unavoidable). The expensive part is a skill's *body*, which only loads once it triggers. The risk with a big library isn't the skill count — it's tasks that quietly need two or three skills working together, where only loading the first one leaves you improvising the rest.

`lazy-skills` handles that narrow job: when a task looks like it needs more than one connected skill, it figures out which ones *before* starting, loads only those, and gets out of the way entirely for single-skill tasks.

## How it works

1. **Decide if the task needs the graph at all.** Most tasks don't — single-skill work skips everything below with zero overhead.
2. **Consult the dependency graph** (`references/skill_map.json`) — either by reading it directly or resolving it programmatically with `scripts/check_deps.py <skill-name>`.
3. **Load connected skills just-in-time**, not upfront. Only read a connected skill's `SKILL.md` right before you're about to use it.
4. **Grow the graph from real usage.** It ships with one small worked example rather than a speculative map of every skill — a guessed dependency is often wrong, and a wrong edge is worse than a missing one.

## Install

Drop this directory into your Claude Code skills path:

```
~/.claude/skills/.agents/skills/lazy-skills/
```

Or add a project-local `.claude/commands/lazy-skills.md` wrapper if you want an explicit `/lazy-skills` entry point rather than relying on description-based auto-triggering.

## Usage

Just describe a multi-step task naturally:

> "Query my orders table, format the SQL, and validate it against my schema before running it in prod."

Or, with the slash-command wrapper installed:

```
/lazy-skills query orders table, format the SQL, and validate it against my schema before prod
```

## Files

```
lazy-skills/
├── SKILL.md                  # Core orchestrator instructions
├── references/
│   └── skill_map.json        # Dependency graph (starts with one worked example)
├── scripts/
│   └── check_deps.py         # Resolve connected skills programmatically
└── evals/
    └── evals.json            # Test case definitions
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

1. Install the same skills the graph references, or
2. Rewrite `references/skill_map.json` to reflect whatever's actually installed in your own environment.

Check what you actually have before trusting any edge in this file:
```bash
ls ~/.claude/skills/.agents/skills/
```

## License

MIT
