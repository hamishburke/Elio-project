#!/usr/bin/env python3
"""Vault integrity and privacy checks for the Elio knowledge base.

Tool-agnostic: standard library only, so it runs the same for a human, any
agent (Claude Code, Codex, OpenCode, Hermes, ...), the pre-commit hook and CI.

Usage:
    python3 scripts/vault_check.py            # full check of the working tree
    python3 scripts/vault_check.py --staged   # pre-commit mode: also scan staged content
    python3 scripts/vault_check.py --strict   # treat warnings as errors

Errors (exit 1) are things that must never land on main:
  - any tracked or staged file under `Private Notes/`
  - likely secrets (API keys, tokens, private keys)
  - malformed YAML frontmatter delimiters
  - wiki-links that resolve to no file (links into `Private Notes/` are
    exempt because that folder is deliberately absent from the repository)
  - malformed, contradicted or ungrounded `## Claim verification` tables in
    literature notes (see `scripts/verify_literature_claims.py`)

Warnings are convention drift worth fixing but not worth blocking on:
  - missing recommended frontmatter fields, unknown `type`/`status`
  - dates not in YYYY-MM-DD, tags not lowercase kebab-case
  - `updated` earlier than `created`
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from verify_literature_claims import check_literature_note_claims  # noqa: E402

PRIVATE_DIR = "Private Notes/"
TEMPLATE_DIR = "00 - Start Here/Templates/"

# Paths whose Markdown is tooling, not vault notes: no frontmatter rules.
NON_NOTE_PREFIXES = (".agents/", ".claude/", ".github/", ".githooks/", "scripts/")
NON_NOTE_FILES = {"README.md", "AGENTS.md", "CLAUDE.md", "SECURITY.md"}

KNOWN_TYPES = {
    "overview", "vision", "principles", "research", "literature", "experiment",
    "architecture", "specification", "decision", "idea", "question", "log",
    "resource", "status", "handbook", "navigation", "concept",
    "implementation", "history", "planning",
}
KNOWN_STATUSES = {
    "seed", "proposed", "investigating", "validated", "accepted",
    "implemented", "superseded", "abandoned", "active",
}
RECOMMENDED_FIELDS = ("title", "type", "status")

SECRET_PATTERNS = [
    ("private key block", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")),
    ("AWS access key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{40,}\b")),
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{20,}")),
    ("OpenAI-style API key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    ("Slack token", re.compile(r"\bxox[abposr]-[A-Za-z0-9\-]{10,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("OpenRouter API key", re.compile(r"\bsk-or-v1-[a-f0-9]{40,}\b")),
]

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TAG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*(?:/[a-z0-9]+(?:-[a-z0-9]+)*)*$")
WIKILINK_RE = re.compile(r"!?\[\[([^\]\n]+?)\]\]")
FENCE_RE = re.compile(r"^(```|~~~).*?^\1", re.S | re.M)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, path: str, msg: str) -> None:
        self.errors.append(f"{path}: {msg}")

    def warn(self, path: str, msg: str) -> None:
        self.warnings.append(f"{path}: {msg}")


def git(*args: str) -> list[str]:
    out = subprocess.run(
        ["git", "-c", "core.quotepath=off", *args],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    return [line for line in out.splitlines() if line]


def repo_files() -> list[str]:
    """Tracked files plus untracked, non-ignored ones (new notes not yet staged)."""
    files = set(git("ls-files")) | set(git("ls-files", "--others", "--exclude-standard"))
    return sorted(f for f in files if (ROOT / f).exists())


def staged_files() -> list[str]:
    return git("diff", "--cached", "--name-only", "--diff-filter=ACMR")


def read_staged(path: str) -> str:
    return subprocess.run(
        ["git", "show", f":{path}"], cwd=ROOT, capture_output=True, text=True,
        errors="replace",
    ).stdout


def is_text(path: Path) -> bool:
    try:
        return b"\0" not in path.read_bytes()[:4096]
    except OSError:
        return False


# --- privacy and secrets -----------------------------------------------------

def check_private_paths(paths: list[str], report: Report, label: str) -> None:
    for p in paths:
        if p.startswith(PRIVATE_DIR):
            report.error(p, f"{label} file is inside `Private Notes/`, which must never be committed")


def scan_secrets(path: str, text: str, report: Report) -> None:
    for lineno, line in enumerate(text.splitlines(), 1):
        if "vault-check: allow-secret" in line:
            continue
        for name, pattern in SECRET_PATTERNS:
            if pattern.search(line):
                report.error(f"{path}:{lineno}", f"possible {name}; remove it and rotate the credential")


# --- frontmatter ---------------------------------------------------------------

def parse_frontmatter(text: str) -> tuple[dict[str, object] | None, str | None]:
    """Minimal parser for the flat YAML this vault uses. Returns (fields, error)."""
    if not text.startswith("---"):
        return None, None
    lines = text.splitlines()
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None, "frontmatter opened with `---` but never closed"
    fields: dict[str, object] = {}
    key = None
    for raw in lines[1:end]:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", raw)
        if m:
            key, value = m.group(1), m.group(2).strip()
            if value.startswith("[") and value.endswith("]"):
                items = [v.strip().strip("'\"") for v in value[1:-1].split(",")]
                fields[key] = [v for v in items if v]
            elif value == "":
                fields[key] = []
            else:
                fields[key] = value.strip("'\"")
        elif raw.lstrip().startswith("- ") and key is not None:
            current = fields.get(key)
            if not isinstance(current, list):
                current = [] if current in (None, "") else [current]
            current.append(raw.lstrip()[2:].strip().strip("'\""))
            fields[key] = current
    return fields, None


def is_note(path: str) -> bool:
    return (
        path.endswith(".md")
        and not path.startswith(NON_NOTE_PREFIXES)
        and path not in NON_NOTE_FILES
        and not path.startswith(TEMPLATE_DIR)
        and not path.startswith(PRIVATE_DIR)
        and not path.lower().endswith("/readme.md")
    )


def check_frontmatter(path: str, text: str, report: Report) -> None:
    fields, err = parse_frontmatter(text)
    if err:
        report.error(path, err)
        return
    if fields is None:
        report.warn(path, "no YAML frontmatter")
        return
    for f in RECOMMENDED_FIELDS:
        if f not in fields:
            report.warn(path, f"frontmatter missing `{f}`")
    t, s = fields.get("type"), fields.get("status")
    if isinstance(t, str) and t not in KNOWN_TYPES:
        report.warn(path, f"type `{t}` is not listed in Vault Conventions")
    if isinstance(s, str) and s not in KNOWN_STATUSES:
        report.warn(path, f"status `{s}` is not listed in Vault Conventions")
    for f in ("created", "updated"):
        v = fields.get(f)
        if isinstance(v, str) and not DATE_RE.match(v):
            report.warn(path, f"`{f}` is `{v}`, expected YYYY-MM-DD")
    c, u = fields.get("created"), fields.get("updated")
    if isinstance(c, str) and isinstance(u, str) and DATE_RE.match(c) and DATE_RE.match(u) and u < c:
        report.warn(path, "`updated` is earlier than `created`")
    tags = fields.get("tags")
    if isinstance(tags, str):
        tags = [tags]
    for tag in tags or []:
        if not TAG_RE.match(str(tag).lstrip("#")):
            report.warn(path, f"tag `{tag}` is not lowercase kebab-case")
    if t == "literature":
        claim_errs, claim_warns, _ = check_literature_note_claims(
            text,
            note_status=s if isinstance(s, str) else None,
            require_section=False,
        )
        for ce in claim_errs:
            report.error(path, ce)
        for cw in claim_warns:
            report.warn(path, cw)


# --- wiki-links ----------------------------------------------------------------

def build_index(files: list[str]) -> tuple[set[str], dict[str, list[str]]]:
    """Return (paths without .md, basename -> paths) for Obsidian-style resolution."""
    full: set[str] = set()
    by_name: dict[str, list[str]] = {}
    for f in files:
        stem = f[:-3] if f.endswith(".md") else f
        full.add(stem.lower())
        full.add(f.lower())
        name = Path(stem).name.lower()
        by_name.setdefault(name, []).append(f)
        by_name.setdefault(Path(f).name.lower(), []).append(f)
    return full, by_name


def resolve(target: str, source: str, full: set[str], by_name: dict[str, list[str]]) -> bool:
    t = target.strip().strip("/")
    if not t:
        return True  # [[#heading]] links within the same note
    low = t.lower()
    if low in full or f"{low}.md" in full:
        return True
    rel = (Path(source).parent / t).as_posix().lower()
    if rel in full or f"{rel}.md" in full:
        return True
    if "/" not in t:
        return low in by_name or f"{low}.md" in by_name
    return False


def check_links(path: str, text: str, full: set[str], by_name: dict[str, list[str]], report: Report) -> None:
    body = FENCE_RE.sub("", text)
    body = INLINE_CODE_RE.sub("", body)
    for m in WIKILINK_RE.finditer(body):
        inner = m.group(1)
        target = re.split(r"[#|^]", inner, maxsplit=1)[0].replace("\\", "")
        if target.strip().startswith(PRIVATE_DIR.rstrip("/")):
            continue
        if not resolve(target, path, full, by_name):
            report.error(path, f"broken wiki-link [[{inner}]]")


# --- main ----------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--staged", action="store_true", help="also check staged content (pre-commit)")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    ap.add_argument("--quiet", action="store_true", help="hide warnings")
    args = ap.parse_args()

    report = Report()
    files = repo_files()
    tracked = git("ls-files")
    check_private_paths(tracked, report, "tracked")

    if args.staged:
        staged = staged_files()
        check_private_paths(staged, report, "staged")
        for p in staged:
            if not p.startswith(PRIVATE_DIR):
                scan_secrets(p, read_staged(p), report)

    full, by_name = build_index(files)
    for p in files:
        if p.startswith(PRIVATE_DIR):
            continue
        fp = ROOT / p
        if not is_text(fp):
            continue
        text = fp.read_text(encoding="utf-8", errors="replace")
        if not args.staged:
            scan_secrets(p, text, report)
        if p.endswith(".md"):
            if p.startswith(TEMPLATE_DIR) or p.startswith(NON_NOTE_PREFIXES):
                continue  # templates and skill docs contain example links
            check_links(p, text, full, by_name, report)
            if is_note(p):
                check_frontmatter(p, text, report)

    if args.strict:
        report.errors.extend(report.warnings)
        report.warnings = []

    if report.warnings and not args.quiet:
        print(f"Warnings ({len(report.warnings)}):")
        for w in report.warnings:
            print(f"  - {w}")
    if report.errors:
        print(f"Errors ({len(report.errors)}):")
        for e in report.errors:
            print(f"  - {e}")
        print("\nvault-check failed. See scripts/vault_check.py for what each check means.")
        return 1
    print(f"vault-check passed ({len(files)} files, {len(report.warnings)} warnings).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
