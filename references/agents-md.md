# AGENTS.md / CLAUDE.md guide

## Contents
- What it is and how agents find it
- What to include
- What to leave out
- Structure and size
- Boundaries (three tiers)
- Monorepos and nesting
- Cross-tool setup (CLAUDE.md, GEMINI.md, Copilot agents)
- Maintenance
- Review checklist

## What it is
AGENTS.md is an open, plain-Markdown format ("a README for agents") placed at the repo root so coding agents get predictable build/test/convention context. There is no required schema. Many tools read it (Codex, Cursor, Copilot, Gemini CLI, Aider, Devin, Jules and others). The closest file to the file being edited takes precedence; an explicit user prompt overrides everything. Claude Code (v2.1.277+) reads AGENTS.md directly only when no CLAUDE.md exists; if both exist it reads CLAUDE.md alone. Bridge the two when you want both (see below).

## Selection rule
Cover these six areas: **commands, testing, project structure, code style, git workflow, boundaries**. Include an item **only where the agent cannot discover the answer from the repo itself**. Commands, non-obvious tooling, gotchas, and hard boundaries pass. Directory listings, restated language conventions, and style rules enforced by a linter fail.

## What to include
- **The HOW (highest value):** exact build, test, lint, and run commands with flags; the single-test command; non-obvious tooling (`uv` not `pip`, `pnpm` not `npm`); required env vars and services.
- **The WHAT/WHY (briefly):** one or two sentences of purpose and the stack with versions; a *map of non-obvious areas* (e.g. "generated code in `gen/` — never edit by hand"), not a full tree.
- **Gotchas:** things that bite newcomers — flaky test suites, slow commands to avoid, ordering requirements, "run codegen after editing the schema".
- **Git/PR workflow:** branch naming, commit format, required checks, what "done" means (tests pass, changelog entry).
- **Boundaries:** see next section.
- **One real code example** for any convention a linter can't express (error handling pattern, test structure), marked ✅ good / ❌ bad if useful.
- **Pointers to deeper docs** with a one-line "read when…" for each (`docs/architecture.md` — read before changing the data layer).
- **Decision tables** where the agent must choose between libraries/components ("Need X → use Y").

## What to leave out
- Anything discoverable by reading the code or manifests; file-by-file or directory-by-directory descriptions.
- Style rules a formatter/linter enforces (point to the config instead). Agents copy surrounding code well.
- Generic advice ("write clean code", "handle errors", "use meaningful names").
- Task-specific instructions that apply only sometimes — put these in separate docs or in skills/commands the agent loads on demand.
- Frequently changing facts, long API docs (link them), secrets, tokens, internal URLs.
- Aspirational rules nobody enforces.
- Unreviewed output of `/init` or any auto-generator. Generating a first draft is fine; then cut it down by hand to what fails the "would removing this cause a mistake?" test.
- Prohibitions without a direction: pair "don't X" with "do Y instead".

## Structure and size
- Keep it under ~200 lines (hard stop ~300); shorter is better.
- Imperative bullets beat prose paragraphs. Put commands first.
- Prefer pointers (`path/to/file.py`, or `file:line` sparingly) over pasted code that will go stale.
- Treat it like code: review changes in PRs, prune regularly, and grow it from real agent mistakes ("Add detail when the agent makes mistakes") rather than up-front speculation.

Suggested skeleton (full template: `assets/templates/AGENTS.template.md`):
```
# AGENTS.md
<1–2 sentences: what this is, stack + versions>
## Commands            (build / test / single test / lint / run)
## Conventions & gotchas   (only non-obvious ones; one code example if needed)
## Git & PR workflow
## Boundaries          (Always / Ask first / Never)
## Deeper docs         (links with "read when…")
```

## Boundaries (three tiers)
Use ✅ Always / ⚠️ Ask first / 🚫 Never. Always include "never commit secrets". Other examples: never edit `vendor/` or generated files; never delete or skip failing tests to make CI pass; ask before adding dependencies, changing DB schemas, or modifying CI/CD; never push to protected branches or run destructive commands (`rm -rf`, `git push --force`, DROP) without confirmation.

## Monorepos and nesting
- One root AGENTS.md for workspace-wide tooling and shared conventions; one small AGENTS.md per package that has genuinely different commands or rules.
- State shared rules once at the root and let packages inherit; override only what differs. Don't copy rules into every package.
- Two levels (root + package) covers nearly every monorepo; a fourth level usually means the rules should be consolidated upward.

## Cross-tool setup
- **Claude Code:** reads AGENTS.md directly only if no CLAUDE.md or CLAUDE.local.md exists in the working directory or above (v2.1.277+). If a CLAUDE.md exists, AGENTS.md is ignored unless imported. When the repo has a CLAUDE.md: (a, preferred) make it a thin file containing `@AGENTS.md` plus any Claude-specific lines, or (b) `ln -s AGENTS.md CLAUDE.md` (macOS/Linux only; avoid on Windows).
- **Gemini CLI:** point its context file name at AGENTS.md (`.gemini/settings.json`: `{"context": {"fileName": "AGENTS.md"}}`), or symlink `GEMINI.md`.
- **Aider:** `read: AGENTS.md` in `.aider.conf.yml`.
- **Migrating an old `AGENT.md`:** `mv AGENT.md AGENTS.md && ln -s AGENTS.md AGENT.md`.
- **GitHub Copilot custom agents** (`.github/agents/<name>.md`) are different from the repo-wide AGENTS.md: each file is a *specialist persona* with YAML frontmatter (`name`, `description`) and a body with role, project knowledge, commands, standards, boundaries. Good first personas: docs, test, lint agents (narrow, low-risk). Don't build a generic "helpful assistant" persona.

## Review checklist
- [ ] Every command was run and works from a clean checkout
- [ ] Each line passes "removing this would cause a concrete mistake"
- [ ] No directory tree, no linter-enforced style rules, no generic advice
- [ ] Non-obvious tools named explicitly
- [ ] Boundaries present, with the three tiers
- [ ] ≤ ~200 lines (hard stop ~300); deeper material linked, not inlined
- [ ] No secrets or internal URLs
- [ ] No duplication with README/CONTRIBUTING (link instead)
- [ ] CLAUDE.md / GEMINI.md bridge in place if those tools are used
