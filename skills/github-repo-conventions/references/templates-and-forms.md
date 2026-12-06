# Issue forms & pull request templates

## Contents
- Issue forms vs Markdown templates
- Issue form schema essentials
- config.yml (template chooser)
- Naming, ordering, pitfalls
- PR templates
- Labels

## Issue forms vs Markdown templates
Put templates in `.github/ISSUE_TEMPLATE/` on the **default branch**. Two kinds:
- **Issue forms** (`*.yml`) — YAML web forms with typed fields and required-field validation. Preferred: they produce structured, complete reports. GitHub's form schema documentation lists the field types.
- **Markdown templates** (`*.md`) with optional YAML front matter (`name`, `about`, `title`, `labels`, `assignees`) — simpler, free-form; fine for small projects or for a catch-all.
In the chooser, YAML forms sort before Markdown files, alphanumerically. Prefix filenames with numbers (`01-bug.yml`, `02-feature.yml`, `03-docs.yml`) to control order; use zero-padded numbers once you have 10+ templates so `11-` doesn't sort between `1-` and `2-`.

## Issue form essentials
Top-level keys: `name` (required, **more than 3 characters or the template isn't shown**, unique across all templates including Markdown ones), `description` (required), `title` (prefill, e.g. `"[Bug]: "`), `labels`, `assignees`, `body` (required list of fields).
Body element types: `markdown` (display-only text), `input` (single line), `textarea` (multi-line; `render: shell` etc. makes it a code block), `dropdown`, `checkboxes`, `upload`. Give inputs an `id` and `attributes.label`; add `validations: required: true` for fields you truly need.

Good bug form fields: summary/what happened + expected behavior; steps to reproduce; version/commit; environment (OS, runtime) as dropdown or input; logs (`textarea` with `render`); a pre-flight checkbox "I searched existing issues" and one for the Code of Conduct. Good feature form: problem/motivation, proposed solution, alternatives, willingness to contribute.
Keep forms short — every required field lowers the number of reports. Required: only what you cannot triage without.

Templates: `assets/templates/ISSUE_TEMPLATE/bug_report.yml`, `feature_request.yml`.

## config.yml (template chooser)
`.github/ISSUE_TEMPLATE/config.yml`:
- `blank_issues_enabled: false` nudges everyone toward templates. Users with write access or higher still see a "Blank issue" option labelled "Maintainers only". If you disable blank issues you must have at least one template, or nobody can file.
- `contact_links:` list of `{name, url, about}` routing people elsewhere: Discussions for questions, security advisories/SECURITY.md for vulnerabilities, docs site, community chat.
A legacy `issue_template.md` is only used for the blank-issue path when blank issues are enabled.

## Pitfalls
- Form `name` ≤ 3 chars → template silently hidden.
- YAML indentation errors → template silently fails; validate by opening the "New issue" page on a branch/fork after merging to the default branch.
- Templates only take effect once merged into the default branch.
- Over-long forms; vague labels ("Describe the bug" without asking for expected behavior).
- Putting vulnerability reports into a public bug template — route to SECURITY.md via `contact_links`.

## Pull request templates
`.github/PULL_REQUEST_TEMPLATE.md` (also allowed at root or `docs/`) pre-fills the PR body. For several templates, use a `PULL_REQUEST_TEMPLATE/` directory (e.g. `default.md`, `docs.md`, `release.md`) and select with `?template=docs.md` in the URL; GitHub doesn't show a chooser UI for PR templates, so most projects keep one template.
Contents that earn their place:
1. **Summary** — what and why (link the issue: `Closes #123`)
2. **Type of change** — fix / feature / docs / refactor / breaking
3. **How it was tested** — commands run, screenshots for UI
4. **Breaking changes / migration notes** (if any)
5. **Checklist** — tests added/updated, docs updated, changelog entry, CI green, no secrets committed. The checklist should mirror CONTRIBUTING.md; don't restate rules, link them.
Keep it under ~25 lines; comments (`<!-- -->`) can hold instructions that don't appear in the rendered PR.

## Labels
Define a small consistent label set (e.g. `bug`, `enhancement`, `documentation`, `question`, `good first issue`, `help wanted`, `needs-triage`) and reference the same names in issue forms' `labels`; labels that don't exist in the repo won't be applied. GitHub creates `bug`, `enhancement`, `documentation`, `question`, `good first issue` and `help wanted` by default, but not `needs-triage`. The bundled forms use `needs-triage`, so create it (`gh label create needs-triage`) or remove it from the forms. Many orgs keep a `labels.yml` in the shared `.github` repo.
