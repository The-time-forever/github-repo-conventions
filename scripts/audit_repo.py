#!/usr/bin/env python3
"""Audit a repository's docs/metadata layout against github-repo-conventions.

Usage:
    python audit_repo.py <repo-path> [--profile solo|research|oss|team] [--json]

Profiles decide which files are *expected* (default: oss). Findings have a level:
    ERROR  - likely broken (e.g. issue form that GitHub will not show)
    WARN   - convention violated or file missing for this profile
    INFO   - suggestion worth considering
Exit code is 1 if any ERROR was found, else 0. Only the standard library is required;
PyYAML is used for issue-form validation if installed.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

PLACEHOLDER_PATTERNS = [
    r"\bTODO:", r"OWNER/REPO", r"@OWNER/", r"\[INSERT[^\]]*\]", r"<your[- ][^>]*>",
    r"<security contact>", r"<install command>", r"<test command>", r"<lint command>",
    r"<cmd>", r"<N>", r"<timeframe>", r"<runtime[^>]*>", r"<latest major>",
]
DOMAIN_RE = re.compile(r"^[\w\-]+(\.[\w\-]+)*\.(com|org|io|dev|net|cn|ai|app)/", re.I)
PATH_RE = re.compile(r"`([A-Za-z0-9_.\-/]+/[A-Za-z0-9_.\-/]*|[A-Za-z0-9_\-]+\.[A-Za-z0-9]{1,5})`")
TREE_CHARS = ("├──", "└──", "│   ")

# Missing "must have" files are WARN (README is ERROR); missing "should have" files are INFO.
PROFILE_EXPECTED = {
    "solo": {"readme", "license", "gitignore"},
    "research": {"readme", "license"},
    "team": {"readme", "codeowners", "pr_template"},
    "oss": {"readme", "license", "contributing", "coc", "security"},
}
PROFILE_RECOMMENDED = {
    "solo": {"agents"},
    "research": {"agents", "citation", "gitignore"},
    "team": {"agents", "gitignore"},
    "oss": {"agents", "gitignore", "issue_templates", "pr_template"},
}


class Report:
    def __init__(self) -> None:
        self.items: list[dict] = []

    def add(self, level: str, where: str, msg: str) -> None:
        self.items.append({"level": level, "where": where, "message": msg})


def find_first(root: Path, names: list[str], dirs: list[str]) -> Path | None:
    for d in dirs:
        base = root / d if d else root
        if not base.is_dir():
            continue
        for entry in base.iterdir():
            if entry.is_file() and entry.name.lower() in {n.lower() for n in names}:
                return entry
    return None


def read(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def check_presence(root: Path, profile: str, rep: Report) -> dict[str, Path | None]:
    expected = PROFILE_EXPECTED[profile]
    recommended = PROFILE_RECOMMENDED[profile]
    found: dict[str, Path | None] = {
        "citation": (root / "CITATION.cff") if (root / "CITATION.cff").is_file() else None,
        "readme": find_first(root, ["README.md", "README.rst", "README.txt", "README"], [".github", "", "docs"]),
        "license": find_first(root, ["LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"], [""]),
        "gitignore": (root / ".gitignore") if (root / ".gitignore").is_file() else None,
        "agents": (root / "AGENTS.md") if (root / "AGENTS.md").is_file() else None,
        "contributing": find_first(root, ["CONTRIBUTING.md", "CONTRIBUTING.rst"], [".github", "", "docs"]),
        "coc": find_first(root, ["CODE_OF_CONDUCT.md"], ["", ".github", "docs"]),
        "security": find_first(root, ["SECURITY.md"], ["", ".github", "docs"]),
        "codeowners": find_first(root, ["CODEOWNERS"], [".github", "", "docs"]),
        "pr_template": find_first(root, ["PULL_REQUEST_TEMPLATE.md", "pull_request_template.md"], [".github", "", "docs"])
        or ((root / ".github" / "PULL_REQUEST_TEMPLATE") if (root / ".github" / "PULL_REQUEST_TEMPLATE").is_dir() else None),
        "issue_templates": (root / ".github" / "ISSUE_TEMPLATE") if (root / ".github" / "ISSUE_TEMPLATE").is_dir() else None,
    }
    labels = {
        "readme": "README", "license": "LICENSE", "gitignore": ".gitignore", "agents": "AGENTS.md",
        "contributing": "CONTRIBUTING.md", "coc": "CODE_OF_CONDUCT.md", "security": "SECURITY.md",
        "codeowners": "CODEOWNERS", "pr_template": "PR template", "issue_templates": ".github/ISSUE_TEMPLATE/",
        "citation": "CITATION.cff",
    }
    for key, label in labels.items():
        if found[key] is not None:
            continue
        if key in expected:
            lvl = "ERROR" if key == "readme" else "WARN"
            rep.add(lvl, label, f"missing (required for profile '{profile}')")
        elif key in recommended:
            rep.add("INFO", label, f"missing (recommended for profile '{profile}')")
    return found


def check_readme(p: Path, rep: Report) -> None:
    text = read(p)
    # Count each CJK character as one word-equivalent so Chinese READMEs are measured fairly.
    cjk = len(re.findall(r"[一-鿿぀-ヿ가-힯]", text))
    words = len(re.findall(r"[A-Za-z0-9_]+", text)) + cjk // 2
    if words < 60:
        rep.add("WARN", p.name, f"very short ({words} words): should state what it is, how to install and use it")
    if words > 2500:
        rep.add("INFO", p.name, f"long ({words} words): consider moving detail to docs/ and linking")
    headings = [h.strip().lower() for h in re.findall(r"^#{1,3}\s+(.+)$", text, flags=re.M)]
    if not any(re.search(r"quick\s*start|getting started|install|usage|快速开始|安装|使用", h) for h in headings):
        rep.add("WARN", p.name, "no Quick Start / Installation / Usage section found")
    if any(re.fullmatch(r"(introduction|overview|the problem)", h) for h in headings):
        rep.add("INFO", p.name, "generic heading (Introduction/Overview/The Problem): say what the section contains")
    badges = len(re.findall(r"!\[[^\]]*\]\(https?://[^)]*(shields\.io|badge)[^)]*\)", text))
    if badges > 6:
        rep.add("INFO", p.name, f"{badges} badges: keep only true and useful ones")
    if not re.search(r"license|许可", text, flags=re.I):
        rep.add("INFO", p.name, "does not mention the license")
    first_para = next((ln for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith(("#", "<", "!", "[", "`", "|", "-", ">"))), "")
    if not first_para:
        rep.add("INFO", p.name, "no plain-language description paragraph near the top")


def check_agents(root: Path, p: Path, rep: Report) -> None:
    text = read(p)
    lines = text.splitlines()
    n = len(lines)
    name = str(p.relative_to(root))
    if n > 300:
        rep.add("WARN", name, f"{n} lines: well over the ~200-300 line guidance; every line is loaded into every session")
    elif n > 200:
        rep.add("INFO", name, f"{n} lines: consider pruning or moving task-specific detail to docs/")
    if sum(1 for ln in lines if any(c in ln for c in TREE_CHARS)) >= 5:
        rep.add("WARN", name, "contains a directory tree: agents can discover structure; keep only non-obvious areas")
    low = text.lower()
    if not re.search(r"```|`[a-z][^`]*\s[^`]*`", text):
        rep.add("WARN", name, "no commands or code found: add exact build/test/lint commands")
    if not re.search(r"\btest", low):
        rep.add("WARN", name, "no mention of how to run tests")
    if not re.search(r"never|do not|don't|must not|ask first|禁止|不要", low):
        rep.add("INFO", name, "no explicit boundaries (Always / Ask first / Never)")
    if re.search(r"write clean code|best practices|meaningful (variable )?names|handle errors properly", low):
        rep.add("INFO", name, "generic advice found: cut anything the agent would do anyway")
    # references to paths that do not exist
    missing = []
    for m in PATH_RE.finditer(text):
        raw = m.group(1)
        token = raw.strip("/")
        if token.startswith(("http", "~", "-")) or "*" in token or "<" in token or token.count(".") > 3:
            continue
        if DOMAIN_RE.match(raw):  # github.com/foo/bar and similar are URLs, not local paths
            continue
        cand = (p.parent / token)
        if not cand.exists() and not (root / token).exists():
            # bare filenames like 'foo.js' are noisy; flag only path-like tokens
            # (contain '/', or a directory reference such as 'gen/')
            if "/" in raw:
                missing.append(raw)
    if missing:
        sample = ", ".join(sorted(set(missing))[:6])
        rep.add("WARN", name, f"references paths that do not exist: {sample}")
    # CLAUDE.md bridge
    claude = root / "CLAUDE.md"
    if claude.exists() and not claude.is_symlink():
        ctext = read(claude)
        if "@AGENTS.md" not in ctext and "AGENTS.md" not in ctext:
            rep.add("WARN", "CLAUDE.md", "exists alongside AGENTS.md without importing it (@AGENTS.md) or symlinking: instructions will diverge")


def check_nested_agents(root: Path, rep: Report) -> None:
    skip = {".git", "node_modules", ".venv", "venv", "vendor", "dist", "build"}
    nested = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in skip]  # prune before descending
        if "AGENTS.md" in filenames:
            rel = (Path(dirpath) / "AGENTS.md").relative_to(root)
            if rel != Path("AGENTS.md"):
                nested.append(rel)
    deep = [r for r in nested if len(r.parts) > 3]
    if deep:
        rep.add("INFO", "AGENTS.md", f"deeply nested AGENTS.md files ({deep[0]} ...): two levels (root + package) usually suffice")


def check_issue_templates(d: Path, rep: Report) -> None:
    try:
        import yaml  # type: ignore
    except Exception:  # pragma: no cover
        yaml = None
    files = sorted(x for x in d.iterdir() if x.is_file())
    forms = [f for f in files if f.suffix in (".yml", ".yaml") and f.stem != "config"]
    mds = [f for f in files if f.suffix == ".md"]
    cfg = next((f for f in files if f.stem == "config" and f.suffix in (".yml", ".yaml")), None)
    if not forms and not mds:
        rep.add("WARN", ".github/ISSUE_TEMPLATE/", "folder has no templates")
    for f in forms:
        rel = f".github/ISSUE_TEMPLATE/{f.name}"
        text = read(f)
        if yaml:
            try:
                data = yaml.safe_load(text)
            except Exception as e:  # noqa: BLE001
                rep.add("ERROR", rel, f"invalid YAML: {str(e).splitlines()[0]}")
                continue
            if not isinstance(data, dict):
                rep.add("ERROR", rel, "top level must be a mapping")
                continue
            nm = str(data.get("name", ""))
            if len(nm) <= 3:
                rep.add("ERROR", rel, "'name' must be longer than 3 characters or GitHub will not show the template")
            if not data.get("description"):
                rep.add("ERROR", rel, "missing required 'description'")
            body = data.get("body")
            if not isinstance(body, list) or not body:
                rep.add("ERROR", rel, "missing or empty 'body'")
            else:
                if all(isinstance(b, dict) and b.get("type") == "markdown" for b in body):
                    rep.add("WARN", rel, "form has only markdown elements; add input/textarea fields")
                req = sum(1 for b in body if isinstance(b, dict) and (b.get("validations") or {}).get("required"))
                if req > 5:
                    rep.add("INFO", rel, f"{req} required fields: long forms reduce the number of reports")
        else:
            m_name = re.search(r"^name:\s*(.+?)\s*$", text, flags=re.M)
            if not m_name or len(m_name.group(1).strip("'\"")) <= 3:
                rep.add("ERROR", rel, "'name' missing or 3 characters or shorter")
    if cfg:
        text = read(cfg)
        if re.search(r"blank_issues_enabled:\s*false", text) and "contact_links" not in text:
            rep.add("INFO", ".github/ISSUE_TEMPLATE/config.yml", "blank issues disabled without contact_links: route questions and security reports somewhere")
    elif forms or mds:
        rep.add("INFO", ".github/ISSUE_TEMPLATE/", "no config.yml: add one to disable blank issues and link Discussions/SECURITY")


def check_placeholders(root: Path, files: list[Path], rep: Report) -> None:
    pat = re.compile("|".join(PLACEHOLDER_PATTERNS))
    for p in files:
        if p is None or not p.is_file():
            continue
        text = read(p)
        hits = pat.findall(text)
        if hits:
            rep.add("WARN", str(p.relative_to(root)), f"leftover placeholders ({len(hits)}), e.g. {pat.search(text).group(0)!r}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo", type=Path)
    ap.add_argument("--profile", choices=sorted(PROFILE_EXPECTED), default="oss")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of text")
    args = ap.parse_args()

    root: Path = args.repo.resolve()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2

    rep = Report()
    found = check_presence(root, args.profile, rep)
    if found["readme"]:
        check_readme(found["readme"], rep)
    if found["agents"]:
        check_agents(root, found["agents"], rep)
    check_nested_agents(root, rep)
    if found["issue_templates"]:
        check_issue_templates(found["issue_templates"], rep)
    if (root / "CLAUDE.md").exists() and not found["agents"]:
        rep.add("INFO", "CLAUDE.md", "present without AGENTS.md: consider AGENTS.md as the shared source and import/symlink it")
    to_scan = [found[k] for k in ("readme", "agents", "contributing", "security", "coc", "pr_template", "codeowners")
               if isinstance(found.get(k), Path) and found[k].is_file()]
    check_placeholders(root, to_scan, rep)

    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    rep.items.sort(key=lambda i: (order[i["level"]], i["where"]))

    if args.json:
        print(json.dumps(rep.items, ensure_ascii=False, indent=2))
    else:
        print(f"Repo: {root}  (profile: {args.profile})")
        if not rep.items:
            print("No findings. Looks consistent with github-repo-conventions.")
        for it in rep.items:
            print(f"[{it['level']:5}] {it['where']}: {it['message']}")
        counts = {k: sum(1 for i in rep.items if i["level"] == k) for k in order}
        print(f"\nSummary: {counts['ERROR']} error(s), {counts['WARN']} warning(s), {counts['INFO']} info")
    return 1 if any(i["level"] == "ERROR" for i in rep.items) else 0


if __name__ == "__main__":
    sys.exit(main())
