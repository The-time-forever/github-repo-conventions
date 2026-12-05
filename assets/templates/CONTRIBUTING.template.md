# Contributing to PROJECT

<!-- Links to other repo files and to github.com pages use absolute URLs, so they still work if this file lives in .github/ or docs/. Replace OWNER/REPO. -->
Thanks for helping! This guide gets you from fork to merged PR.
By participating you agree to our [Code of Conduct](https://github.com/OWNER/REPO/blob/HEAD/CODE_OF_CONDUCT.md). To report a security issue, see [SECURITY.md](https://github.com/OWNER/REPO/security/policy) — please do not open a public issue.

## Ways to contribute

- Report bugs or request features via [issues](https://github.com/OWNER/REPO/issues/new/choose)
- Improve docs (small fixes are very welcome)
- Pick up an issue labelled [`good first issue`](https://github.com/OWNER/REPO/labels/good%20first%20issue) or [`help wanted`](https://github.com/OWNER/REPO/labels/help%20wanted)
- Ask or answer questions in [Discussions](https://github.com/OWNER/REPO/discussions) (if enabled)

For anything larger than a small fix, please open an issue first so we can agree on the approach before you invest time.

## Development setup

```bash
git clone https://github.com/<you>/<repo>.git
cd <repo>
<install command>
<test command>      # should pass before you change anything
```

Requirements: <runtime versions>.

## Making a change

1. Create a branch: `git checkout -b <type>/<short-description>`
2. Make focused changes; add or update tests and docs.
3. Run `<lint command>` and `<test command>`.
4. Commit using [Conventional Commits](https://www.conventionalcommits.org/) (`feat: …`, `fix: …`, `docs: …`).
5. Push and open a pull request; fill in the template.

Code style is enforced by `<formatter/linter>` (config: `<file>`); CI will tell you if something is off.

## Pull request review

- CI must pass; at least <N> maintainer approval(s) required.
- We aim to respond within <timeframe>. Ping a maintainer if it has been longer.
- Keep PRs small and focused — large PRs take longer to review.

## Licensing

By contributing you agree your contributions are licensed under the project's [LICENSE](https://github.com/OWNER/REPO/blob/HEAD/LICENSE).
