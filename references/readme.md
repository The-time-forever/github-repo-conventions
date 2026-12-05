# README guide

## Contents
- What a README must answer
- Recommended structure
- Rules of thumb
- Variants (library, app, research code, monorepo)
- Checklist

## What a README must answer (within ~60 seconds of reading)
1. What is this? (one or two sentences, no jargon the audience lacks)
2. Why should I care / how is it different?
3. How do I install and run it?
4. How do I use it? (a minimal working example)
5. Where do I go next — docs, help, how to contribute, license?

Put the value proposition in the first two lines, a visual (screenshot/GIF/diagram) next, and a copy-paste Quick Start after that.

## Recommended structure
Use only the sections that carry real content. Order matters: visitors decide quickly.

1. **Title + one-line value proposition** (logo optional)
2. **Badges** — a few that are true and useful: CI/build status, latest version/release, license, maybe last commit. Skip vanity badges (download counts, coverage with no CI).
3. **Demo** — screenshot, GIF, or architecture diagram (Mermaid renders natively on GitHub; use dark/light-aware images if the image has a transparent or white background).
4. **Features** — a table or short list; prefer concrete capabilities over adjectives.
5. **Quick Start** — copy-paste, ideally ≤5 commands, followed by the expected output. This is the most important section; it should appear within the first three sections.
6. **Installation / Requirements** — only if the quick start doesn't cover it (versions, OS, system deps).
7. **Usage** — a small working example first, then link out to full docs. Never link to docs without at least one inline example.
8. **Documentation** — links to `docs/`, site, API reference.
9. **Why this project / comparison** (optional) — the story or the problem it solves; useful for promotion, unnecessary for internal repos.
10. **Contributing** — two or three lines pointing to CONTRIBUTING.md; mention `good first issue` labels if used.
11. **License** — name + link to LICENSE. Add **Citation** (BibTeX or `CITATION.cff`) for research code.

## Rules of thumb
- Length: about 500–1,500 words is a healthy range for a public project; push detail to `docs/`.
- Define terms on first use; don't assume the reader knows your jargon.
- Use tables for comparisons/feature lists; use code fences with language tags.
- Don't title sections "Introduction", "Overview" or "The Problem" — say what's inside.
- Use relative links to files in the repo; absolute URLs for images only if the README is also rendered off-GitHub (PyPI, npm).
- GitHub features worth using: alerts (`> [!NOTE]`), collapsible `<details>`, Mermaid diagrams, task lists, anchor links to headings.
- Keep a table of contents only when the README exceeds ~4 screens; GitHub shows an auto outline.
- Don't reference files that don't exist. Verify every command you list actually works.
- Don't put agent-only build/test minutiae in the README — that belongs in AGENTS.md (README may link to it).
- Bilingual repos: `README.md` + `README.zh-CN.md` (or similar), with a one-line switcher at the top of each, e.g. `English | [简体中文](README.zh-CN.md)`.

## Variants
- **Library/CLI:** install command, minimal API example, supported versions/platforms, link to API docs, changelog link.
- **Application/service:** screenshot, run-with-Docker one-liner, configuration table (env vars: name, default, description), deployment pointer.
- **Research code:** paper link/abstract, results summary, environment setup (exact versions or lockfile), commands to reproduce each main table/figure, dataset/checkpoint download instructions, citation block, license caveats for data/models.
- **Monorepo:** top-level README is a map: one line per package with link, plus shared setup; each package gets its own short README.
- **Org profile (`profile/README.md` in the `.github` repo):** who you are, flagship repos, where to get help.

## Checklist
- [ ] First two lines say what and why
- [ ] Visual proof within the first screen or two
- [ ] Quick Start is copy-paste and was actually run
- [ ] Badges are true and few
- [ ] Links to CONTRIBUTING, LICENSE, docs resolve
- [ ] No placeholder text, no dead references
- [ ] Nothing duplicated from AGENTS.md/CONTRIBUTING (link instead)
