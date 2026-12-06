---
name: github-repo-conventions
description: Design, write, review, or audit the documentation and metadata layout of a GitHub repository — README.md, AGENTS.md / CLAUDE.md (instructions for coding agents), CONTRIBUTING.md, CODE_OF_CONDUCT.md, SECURITY.md, SUPPORT.md, CODEOWNERS, issue templates / issue forms, pull request templates, and the .github/ folder. Use this skill whenever the user wants to start a new repo, "make this repo look professional / open-source ready", write or improve a README, create or slim down an AGENTS.md or CLAUDE.md, add contribution guidelines or PR/issue templates, or asks "what files should my repo have" — even if they only name one of these files. Also trigger for Chinese requests such as 仓库规范、README 怎么写、贡献指南、AGENTS.md 编写、issue/PR 模板、开源仓库初始化、仓库体检。
---

# GitHub Repo Conventions

Help the user give a repository a clear "front door" for three audiences at once: **people who want to use it** (README), **people who want to contribute** (CONTRIBUTING + templates + community files), and **coding agents that work inside it** (AGENTS.md).

## Core principles

1. **One audience per file.** README = humans who evaluate and use the project. CONTRIBUTING = humans who change it. AGENTS.md = agents (and humans who want precise build/test detail) that change it. Never duplicate content across them — link instead.
2. **Write only what cannot be inferred.** This matters most for AGENTS.md: leave out directory trees, codebase overviews, and generic advice. Test each line: "Would removing this cause a concrete mistake?" If not, cut it.
3. **Executable beats descriptive.** Exact commands with flags (`pytest -x -q tests/unit`), one real code snippet instead of three paragraphs of style description, concrete file paths.
4. **Progressive disclosure.** Keep entry files short; push detail into `docs/` and link to it with a one-line description of when to read it.
5. **Reflect reality.** Don't document rules nobody enforces, badges that aren't true, or commands you haven't run. Verify commands before writing them down whenever the repo is available.
6. **Match the user's language and context.** Write files in the language the user works in. For Chinese/English audiences, use `README.md` (primary) plus `README.zh-CN.md` with a language switcher line at the top, rather than mixing languages in one file.

## Workflow

### Step 1 — Establish context (don't interrogate)
Inspect the repo if it is available (list files including hidden ones, package manifests, CI config, existing docs). Infer: language/stack, public vs. private, library vs. app vs. research code, solo vs. team, whether outside contributions are expected. Ask at most one or two questions, only for things you truly cannot infer (e.g. license choice, security contact).

### Step 2 — Decide which files this repo needs
Use the matrix below. Smaller is better; add files when they will be used.

| Repo type | Must have | Should have | Skip unless asked |
|---|---|---|---|
| Personal / solo project | README, LICENSE, .gitignore | AGENTS.md (short) | CoC, issue/PR templates, CODEOWNERS |
| Public, no outside contributions | README, LICENSE | AGENTS.md, SECURITY (if it is used by others) | CONTRIBUTING, templates (say "not accepting PRs" in README) |
| Research / paper code | README (with reproduce + citation), LICENSE | AGENTS.md, `CITATION.cff`, .gitignore | templates, CoC |
| Public OSS library/tool | README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY | Issue forms, PR template, AGENTS.md, CHANGELOG, .gitignore | CODEOWNERS (until multiple maintainers) |
| Team / org internal repo | README, CODEOWNERS, PR template | AGENTS.md, CONTRIBUTING (short) | CoC, funding |
| Org-wide defaults | A public `.github` repo holding community health files | `profile/README.md` | — |

Org-wide defaults: a public repository named `.github` can hold default community health files (CODE_OF_CONDUCT, CONTRIBUTING, SECURITY, SUPPORT, FUNDING, ACCESSIBILITY, discussion category forms, issue templates, PR templates) that apply to every repo in the account that lacks its own. They are not included in clones or packages of individual repos. LICENSE, CODEOWNERS and AGENTS.md are not inherited, so each repo needs its own.

Files without a template here: LICENSE (help the user choose via choosealicense.com), CODE_OF_CONDUCT (use the Contributor Covenant text verbatim), CHANGELOG, `CITATION.cff`, SUPPORT, FUNDING. Their guidance is in `references/community-files.md`.

### Step 3 — Read the matching reference, then draft
Resolve bundled references, templates, and scripts relative to this `SKILL.md`. Read only what the task needs:
- README → `references/readme.md`, start from `assets/templates/README.template.md`
- AGENTS.md / CLAUDE.md → `references/agents-md.md`, start from `assets/templates/AGENTS.template.md`
- CONTRIBUTING, CoC, SECURITY, SUPPORT, CODEOWNERS → `references/community-files.md`, templates in `assets/templates/`
- Issue forms and PR templates → `references/templates-and-forms.md`, templates in `assets/templates/ISSUE_TEMPLATE/` and `assets/templates/PULL_REQUEST_TEMPLATE.md`

Fill templates with real facts from the repo. Delete every section that would only contain placeholders — an empty or generic section is worse than none. Never leave `TODO` markers silently; if a fact is unknown (security contact, license holder), say so in your reply and mark it clearly in the file.

### Step 4 — Audit (for existing repos, or as a final check)
Run `python "<skill-dir>/scripts/audit_repo.py" "<repo-path>" --profile <profile>`, where `<skill-dir>` is the directory containing this `SKILL.md` and `<repo-path>` is the target repository. Use `py` or `python3` if `python` is unavailable. Pick the profile from Step 2 (`solo`, `research`, `oss`, or `team`; default `oss`). The audit reports missing files, README/AGENTS.md size problems, missing paths referenced in AGENTS.md, issue-form pitfalls, and leftover placeholders. Treat output as hints, not verdicts; explain which findings matter for this repo.

### Step 5 — Report
Reply with four short lists, omitting any that are empty:
- **Created / changed:** file paths.
- **Needs your confirmation:** license, security contact, branch protection, repo settings the files depend on (Discussions, private vulnerability reporting, labels).
- **Not verified:** commands you did not run, facts you could not check.
- **Next steps:** at most three.

## Quick reference: where files live

| File | Location | Notes |
|---|---|---|
| README.md | root (also `.github/` or `docs/`; GitHub prefers `.github/` → root → `docs/`) | First thing visitors see |
| AGENTS.md | root; nested ones in subpackages | By convention the nearest file to the edited file wins and the user prompt overrides all; tool support varies |
| CLAUDE.md | root | Claude Code (v2.1.277+) reads AGENTS.md directly only when no CLAUDE.md exists in the working directory or above; if a CLAUDE.md exists, only CLAUDE.md files are read. Older versions, and some sessions, do not read AGENTS.md. For mixed tooling, add a thin CLAUDE.md that imports `@AGENTS.md`; a symlink also works but is awkward on Windows |
| CONTRIBUTING.md | `.github/`, root, or `docs/` (shown from `.github/` first, then root, then `docs/`) | GitHub links it from new issues/PRs and the repo sidebar |
| CODE_OF_CONDUCT.md, SECURITY.md, SUPPORT.md | root, `.github/`, or `docs/` | SECURITY.md enables the Security tab policy |
| Issue forms | `.github/ISSUE_TEMPLATE/*.yml` + `config.yml` | Must be on the default branch |
| PR template | `.github/PULL_REQUEST_TEMPLATE.md` or `.github/PULL_REQUEST_TEMPLATE/` | Multiple templates selected via `?template=` query |
| CODEOWNERS | `.github/CODEOWNERS`, root, or `docs/` | Auto-requests reviewers |

## Common mistakes to prevent

- AGENTS.md that is a pasted README, a directory tree, a linter-enforced style guide, or unreviewed `/init` output.
- README that opens with installation steps but never says what the project is, or buries Quick Start below the fold.
- Vanity badges (download counts, coverage with no CI) and untruthful badges.
- Issue form `name` of 3 characters or fewer (GitHub does not show the template), or `blank_issues_enabled: false` with no `contact_links` for questions/security.
- CONTRIBUTING.md that says "follow best practices" instead of giving the exact commands, branch naming, commit format and review expectations.
- SECURITY.md that tells people to open a public issue for vulnerabilities.
- Copying shared rules into every nested AGENTS.md instead of stating them once at the root.
