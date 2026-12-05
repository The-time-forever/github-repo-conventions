# Community & governance files

## Contents
- CONTRIBUTING.md
- CODE_OF_CONDUCT.md
- SECURITY.md
- SUPPORT.md
- CODEOWNERS
- LICENSE, CHANGELOG, CITATION, other root files
- Org-wide defaults (`.github` repo)
- Which files to skip

## CONTRIBUTING.md
Tells people how to propose changes. GitHub links it from the new-issue/new-PR pages, a "Contributing" tab and the repo sidebar. Location precedence for the link: `.github/` → root → `docs/`.

Write it so a first-time contributor can go from fork to PR without asking anything:
1. **Ways to contribute** — bugs, docs, features, triage; where to start (`good first issue`, `help wanted` labels). Offer low-barrier tasks first.
2. **Before you start** — search existing issues; for large changes, open an issue/discussion first so effort isn't wasted.
3. **Dev setup** — fork/clone, install, run the app, run the tests. Exact commands. Link to AGENTS.md instead of repeating build/test detail, or make this the single home and have AGENTS.md link here — pick one.
4. **Making a change** — branch naming, commit message format (Conventional Commits is a common choice), code style (point to the formatter/linter config), tests and docs expectations.
5. **Opening a PR** — template walkthrough, what CI must pass, size guidance (small, focused PRs), how to link issues.
6. **Review process** — who reviews, expected response time, how disagreements are resolved, what "merged" requires.
7. **Reporting security issues** — link to SECURITY.md; never "open a public issue".
8. **Conduct & licensing** — link CODE_OF_CONDUCT.md; state that contributions are under the project license (or require DCO sign-off / CLA if you use one).
Keep it concrete ("run `make check`") rather than aspirational ("write good code"). Length: one to two screens plus links.

Starter: `assets/templates/CONTRIBUTING.template.md`.

## CODE_OF_CONDUCT.md
Use the Contributor Covenant verbatim; don't paraphrase it. Fill in a private enforcement contact. Add it to any public repo that accepts issues or discussions, even without code contributions. Skip for private/internal or solo repos. Fetch the current text from contributor-covenant.org rather than writing it from memory.

## SECURITY.md
Place at `.github/SECURITY.md` (grouped with other metadata) or the root. Relative links break when a file moves between root, `.github/` and `docs/`, so the templates use absolute `https://github.com/OWNER/REPO/...` URLs for cross-file links. Contents:
- Supported versions and how long security fixes are provided
- How to report privately: GitHub's private vulnerability reporting/"Report a vulnerability" button and/or a security email; explicitly say *not* to file public issues
- What to include in a report (version, repro steps, impact)
- What reporters can expect (acknowledgement and triage time frames), disclosure policy, scope/out-of-scope
Only commit time frames you can honor. Starter: `assets/templates/SECURITY.template.md`. Also suggest enabling Dependabot alerts/updates and secret scanning in repo settings (`.github/dependabot.yml` for version updates).

## SUPPORT.md
Routes non-bug questions: docs link, GitHub Discussions, community chat, commercial support. Pairs with issue-template `contact_links` so questions don't become issues.

## CODEOWNERS
Auto-requests reviews by path. One rule per line: `pattern  @owner-or-team`; **the last matching pattern wins**, so put general rules first and specific ones after. Location: `.github/CODEOWNERS`, root, or `docs/`. Useful once there is more than one maintainer or sensitive paths (`/.github/`, `/infra/`, payments, auth). Combine with branch protection ("require review from Code Owners") for enforcement. Don't list individuals who've left; prefer teams.

```
# default owner
*                @org/maintainers
# docs
/docs/           @org/docs-team
# CI and release config need infra review
/.github/        @org/infra
```

## LICENSE, CHANGELOG, CITATION, other root files
- **LICENSE** — every public repo needs one. Help the user choose via choosealicense.com (MIT/Apache-2.0 permissive; GPL/AGPL copyleft). Don't pick for them silently; check data/model licenses separately for research repos.
- **CHANGELOG.md** — human-written, newest first, grouped (Added/Changed/Fixed/Removed), following Keep a Changelog; pair with Semantic Versioning. Alternatively use GitHub Releases with generated notes — but pick one source of truth.
- **CITATION.cff** — for research/academic code; GitHub renders a "Cite this repository" button.
- **.gitignore / .gitattributes / .editorconfig** — language-appropriate; never commit secrets, `.env`, build output.
- **docs/** — long-form documentation, architecture notes, ADRs (`docs/adr/`), referenced from README and AGENTS.md.
- **.github/workflows/** — CI. The CI commands should match the commands documented in AGENTS.md/CONTRIBUTING.
- **FUNDING.yml** — only if sponsorship is wanted.
- Repository settings (not files, but mention to the user): description + topics, default branch protection, require PR reviews/status checks, Discussions on/off, Dependabot/secret scanning.

## Org-wide defaults
Create a **public** repo named `.github` in the org/user account. Files there act as defaults for repos without their own: CODE_OF_CONDUCT, CONTRIBUTING, FUNDING, SECURITY, SUPPORT, issue templates and `config.yml`, PR templates, and `profile/README.md` for the org page. A repo's own file wins; if a repo defines any file in its own `.github/ISSUE_TEMPLATE`, the defaults for issue templates aren't used. Defaults don't ship with clones/packages, so don't rely on them for things contributors need offline (put setup steps in the repo itself).

## Which files to skip
- Solo/private repo: skip CoC, SECURITY, templates, CODEOWNERS. README + LICENSE + AGENTS.md is plenty.
- Repo that doesn't accept contributions: skip CONTRIBUTING and templates (say "not accepting PRs" in README), but keep a CoC if public interaction is possible.
- Don't add files "for completeness" that the user won't maintain.
