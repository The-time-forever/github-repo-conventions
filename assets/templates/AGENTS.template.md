# AGENTS.md

<One or two sentences: what this repo is. Stack with versions, e.g. "Python 3.12, FastAPI 0.115, PostgreSQL 16".>

## Commands

<!-- Only commands that work from a clean checkout. Include flags. -->
- Install: `<cmd>`
- Build: `<cmd>`
- Test (all): `<cmd>`
- Test (single): `<cmd> path/to/test.py::test_name`
- Lint / format: `<cmd>`
- Run locally: `<cmd>`

## Conventions and gotchas

<!-- Only what an agent cannot infer from the code. Delete this comment and any line that fails
     the test "would removing it cause a concrete mistake?" -->
- Use `<tool>` not `<other tool>` for <reason>.
- Generated files in `<path>/` — never edit by hand; regenerate with `<cmd>`.
- <Non-obvious ordering / flaky test / slow command to avoid.>

```python
# ✅ Good: <the one pattern a linter can't enforce>
# ❌ Bad:  <the common mistake>
```

## Git and PR workflow

- Branch: `<type>/<short-description>`; commits follow Conventional Commits (`feat:`, `fix:` …).
- Before opening a PR: `<lint cmd>` and `<test cmd>` must pass.
- PR checklist and review rules: see [CONTRIBUTING.md](CONTRIBUTING.md). <!-- Delete this line if the repo has no CONTRIBUTING.md. -->


## Boundaries

<!-- Keep only boundaries specific to this repo; drop any the agent would respect anyway. -->
- ✅ **Always:** <repo-specific step, e.g. "run `make codegen` after editing `schema.graphql`">.
- ⚠️ **Ask first:** adding dependencies, changing DB schema or public APIs, editing CI/CD config.
- 🚫 **Never:** commit secrets or `.env` files; edit `vendor/` or generated code; delete or skip failing tests to get green.

## Deeper docs

<!-- One line each, saying when to read it. -->
- `docs/architecture.md` — read before changing module boundaries.
- `docs/testing.md` — read when adding integration tests.
