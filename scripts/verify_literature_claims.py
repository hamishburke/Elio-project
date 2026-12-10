#!/usr/bin/env python3
"""Mechanical and blind-semantic verification gates for Elio literature notes.

Implements three complementary checks before a literature note's claims are
accepted into vault syntheses or conclusions:

1. Structured `## Claim verification` table check (also called by `vault_check.py`):
   - Columns: `Claim ID | Claim | Locator | Verbatim passage | Support`
     (plus optional `Direction`).
   - Allowed `Support` values: `supports`, `contradicts`, `prior-work-only`,
     `unresolved`.
   - `contradicts` fails immediately (a claim contradicted by its own passage
     must be rewritten before commit).
   - `unresolved` blocks `status: validated` or `status: accepted`, and requires
     the claim ID or `unverified` marker if referenced in `## Main findings`.
   - Every empirical figure in a `supports` or `prior-work-only` `Claim` cell
     must appear in that row's `Verbatim passage` (catching fabricated metrics
     even in CI where copyrighted PDFs are not stored).

2. Primary-source text check (`--source <pdf|txt|html>`):
   - Uses `pdftotext` for `.pdf` files, `html.parser` for `.html`, or UTF-8 read
     for `.txt`/`.md`.
   - Verifies that every `Verbatim passage` span occurs in the source text and
     every empirical figure in `## Main findings` and `## Claim verification`
     appears in the source text.

3. Blind second-agent semantic & direction check (`--emit-blind-prompts` and
   `--check-blind-verdicts`):
   - Emits isolated `(claim_id, claim, verbatim_passage)` items stripped of the
     writer agent's summary, framing and expected label.
   - Compares an independent second agent's verdicts (`support` and optional
     `direction`) against the note and exits 1 on any disagreement, `contradicts`,
     `unresolved` or `prior-work-only` misattribution.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

ALLOWED_SUPPORT = frozenset({"supports", "contradicts", "prior-work-only", "unresolved"})
ALLOWED_DIRECTION = frozenset({
    "positive", "negative", "null_effect", "mixed", "not_directional",
})
PLACEHOLDER_VALUES = frozenset({"", "-", "—", "n/a", "na", "none", "tbd", "todo", "?"})

# Strip non-empirical numbers (dates, years, section/table/figure/page locators, arXiv IDs, model sizes/versions)
_STRIP_PATTERNS = [
    re.compile(r"\barXiv:\s*\d{4}\.\d{4,5}(?:v\d+)?\b", re.IGNORECASE),
    re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+\b"),  # DOI
    re.compile(r"\b(?:19|20)\d{2}-\d{2}-\d{2}\b"),  # ISO date
    re.compile(r"\b(?:et al\.?,?\s*|in\s+|\(\s*)(?:19|20)\d{2}[a-z]?(?:\s*\))?"),  # citation years
    re.compile(r"(?:§+|sec(?:tion)?\.?)\s*\d+(?:\.\d+)*(?:\s*[–\-]\s*§?\s*\d+(?:\.\d+)*)?", re.IGNORECASE),
    re.compile(r"\b(?:table|tab\.|fig(?:ure|\.)?|appendix|app\.|eq(?:uation|\.)?|alg(?:orithm|\.)?)\s*\d+[a-z]?(?:\.\d+)*", re.IGNORECASE),
    re.compile(r"\bpp?\.?\s*\d+(?:\s*[–\-]\s*\d+)?\b", re.IGNORECASE),
    re.compile(r"\bv\d+(?:\.\d+)*\b", re.IGNORECASE),  # version tags v1, v2, v0.3
    re.compile(r"\b[A-Za-z][A-Za-z0-9_]*-(?:\d+(?:\.\d+)?[A-Za-z0-9_.-]*)\b"),  # model/task IDs: Llama-3.1-8B, S-NIAH-1
    re.compile(r"\b[A-Za-z]+\d+(?:\.\d+)?(?:-[A-Za-z0-9.]+)*\b"),  # Qwen2.5, GPT4, MC1, C1
    re.compile(r"\b\d+(?:\.\d+)?[BMKTbmkt]\b"),  # scale shorthands 7B, 128K, 164B (checked separately if needed, often written differently)
    re.compile(r"\bO\(\s*\d+\s*\)"),  # O(1)
    re.compile(r"\b\d+(?:st|nd|rd|th)\b", re.IGNORECASE),  # 1st, 2nd, 3rd
]

_NUM_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9_])"
    r"((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|\.\d+)"
    r"(\s*%)?"
    r"(?![A-Za-z0-9_])"
)


class _HTMLTextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._chunks: List[str] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        if tag.lower() in ("script", "style"):
            self._skip_depth += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in ("script", "style") and self._skip_depth > 0:
            self._skip_depth -= 1
        elif tag.lower() in ("p", "div", "li", "tr", "td", "th", "h1", "h2", "h3", "h4", "br"):
            self._chunks.append(" ")

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self._chunks.append(data)

    def text(self) -> str:
        return "".join(self._chunks)


def load_source_text(source_path: Path) -> str:
    """Extract plain text from a primary source (.pdf via pdftotext, .html, or .txt/.md)."""
    suffix = source_path.suffix.lower()
    if suffix == ".pdf":
        pdftotext = shutil.which("pdftotext")
        if not pdftotext:
            raise RuntimeError(
                "pdftotext not found on PATH; install poppler or pass a .txt/.html source file."
            )
        proc = subprocess.run(
            [pdftotext, str(source_path), "-"],
            capture_output=True,
            text=True,
            check=True,
        )
        return proc.stdout
    raw = source_path.read_text(encoding="utf-8", errors="replace")
    if suffix in (".html", ".htm"):
        parser = _HTMLTextExtractor()
        parser.feed(raw)
        return parser.text()
    return raw


def normalize_for_quote_match(text: str) -> str:
    """Fold ligatures, quotes, dashes, line-break hyphens and whitespace for verbatim checks."""
    replacements = {
        "\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl",
        "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
        "\u2013": "-", "\u2014": "-", "\u2212": "-", "\u00a0": " ",
    }
    s = text
    for k, v in replacements.items():
        s = s.replace(k, v)
    # Rejoin words hyphenated across PDF line breaks: "capitula-\ntion" -> "capitulation"
    s = re.sub(r"([A-Za-z])-\s*\n\s*([a-z])", r"\1\2", s)
    s = s.lower()
    s = s.replace("**", "").replace("*", "").replace("`", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def verbatim_passage_in_source(passage: str, norm_source: str) -> bool:
    """Check whether a verbatim passage (optionally containing `...` / `…` ellipses)
    appears in normalized primary-source text."""
    raw = passage.strip().strip('"').strip("'").strip("“”")
    parts = [p.strip() for p in re.split(r"\.{3,}|…", raw) if p.strip()]
    if not parts:
        return False
    pos = 0
    for part in parts:
        np = normalize_for_quote_match(part)
        if not np:
            continue
        idx = norm_source.find(np, pos)
        if idx == -1:
            # Also try without soft hyphens if PDF kept hyphenation without spaces
            np_dehyph = np.replace("-", "")
            src_dehyph = norm_source.replace("-", "")
            if src_dehyph.find(np_dehyph) == -1:
                return False
        else:
            pos = idx + len(np)
    return True


def extract_empirical_numbers(text: str) -> List[str]:
    """Extract empirical numeric tokens (excluding locators, years, dates and model IDs)."""
    cleaned = text
    # Remove wiki-links display targets `[[Note Path|Alias]]` -> keep Alias
    cleaned = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", cleaned)
    cleaned = re.sub(r"\[\[([^\]]+)\]\]", r" ", cleaned)
    # Remove Markdown URLs
    cleaned = re.sub(r"https?://\S+", " ", cleaned)
    cleaned = cleaned.replace("$", " ").replace("\\times", " ")
    for pat in _STRIP_PATTERNS:
        cleaned = pat.sub(" ", cleaned)

    results: List[str] = []
    for m in _NUM_TOKEN_RE.finditer(cleaned):
        raw_num = m.group(1).replace(",", "")
        pct = "%" if m.group(2) else ""
        # Skip bare 4-digit publication years 1900..2035 that survived outside parens
        if not pct and re.fullmatch(r"(?:19\d{2}|20[0-3]\d)", raw_num):
            continue
        results.append(f"{raw_num}{pct}")
    return results


def _number_variants(token: str) -> List[str]:
    """Generate equivalent surface representations for an extracted number token."""
    is_pct = token.endswith("%")
    core = token[:-1] if is_pct else token
    if core.startswith("."):
        core_norm = "0" + core
    else:
        core_norm = core

    variants = {core_norm, core}
    if core_norm.startswith("0."):
        variants.add(core_norm[1:])  # .54

    # Add thousands-comma variant for integers >= 1000
    if re.fullmatch(r"\d{4,}", core_norm):
        variants.add(f"{int(core_norm):,}")

    try:
        val = float(core_norm)
    except ValueError:
        val = None

    if is_pct and val is not None:
        # e.g. 61% -> 61%, 61 percent, 0.61, .61
        prop = val / 100.0
        prop_s = f"{prop:.6f}".rstrip("0").rstrip(".")
        if "." in prop_s:
            variants.add(prop_s)
            if prop_s.startswith("0."):
                variants.add(prop_s[1:])
    elif not is_pct and val is not None and 0.0 < val < 1.0 and "." in core_norm:
        # e.g. 0.54 -> 54%
        pct_val = val * 100.0
        pct_s = f"{pct_val:.4f}".rstrip("0").rstrip(".")
        variants.add(f"{pct_s}%")
        variants.add(f"{pct_s} %")
        variants.add(f"{pct_s} percent")

    return sorted(variants, key=len, reverse=True)


def number_appears_in_text(num_token: str, haystack: str) -> bool:
    norm_hay = haystack.replace("\u2212", "-").replace("\u00a0", " ")
    # Also prepare comma-stripped copy so "4120" matches "4,120"
    decomma_hay = re.sub(r"(?<=\d),(?=\d{3}\b)", "", norm_hay)
    for var in _number_variants(num_token):
        if var.endswith(" percent"):
            pat = rf"(?<![\d.]){re.escape(var)}\b"
        elif var.endswith("%"):
            num_part = re.escape(var[:-1].strip())
            pat = rf"(?<![\d.]){num_part}\s*%"
        elif var.startswith("."):
            pat = rf"(?<!\d){re.escape(var)}(?!\d)"
        else:
            pat = rf"(?<![\d.]){re.escape(var)}(?![\d.])"
        if re.search(pat, norm_hay, flags=re.IGNORECASE) or re.search(
            pat, decomma_hay, flags=re.IGNORECASE
        ):
            return True
    return False


def _extract_section(markdown: str, heading_name: str) -> Optional[str]:
    pat = re.compile(
        rf"^##\s+{re.escape(heading_name)}\s*$(.*?)(?=^##\s+|\Z)",
        flags=re.MULTILINE | re.DOTALL | re.IGNORECASE,
    )
    m = pat.search(markdown)
    return m.group(1) if m else None


def _split_md_row(line: str) -> List[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    # Split on unescaped `|`
    cells = re.split(r"(?<!\\)\|", s)
    return [c.replace("\\|", "|").strip() for c in cells]


def parse_claim_verification_table(
    section_text: str,
) -> Tuple[Optional[List[Dict[str, str]]], List[str]]:
    """Parse a Markdown table under `## Claim verification`."""
    lines = [
        ln.strip()
        for ln in section_text.splitlines()
        if ln.strip().startswith("|")
    ]
    if len(lines) < 2:
        return None, ["`## Claim verification` section contains no Markdown table"]

    headers_raw = _split_md_row(lines[0])
    headers = [h.lower().strip() for h in headers_raw]
    # Check separator row
    sep_cells = _split_md_row(lines[1])
    if not sep_cells or not all(re.fullmatch(r":?-{2,}:?", c) for c in sep_cells):
        return None, ["`## Claim verification` table is missing a valid separator row"]

    col_aliases = {
        "claim id": "claim_id",
        "id": "claim_id",
        "claim": "claim",
        "locator": "locator",
        "source locator": "locator",
        "verbatim passage": "verbatim_passage",
        "supporting passage": "verbatim_passage",
        "passage": "verbatim_passage",
        "support": "support",
        "direction": "direction",
    }
    mapped_cols: List[Optional[str]] = [col_aliases.get(h) for h in headers]
    required = {"claim_id", "claim", "locator", "verbatim_passage", "support"}
    present = {c for c in mapped_cols if c is not None}
    missing_cols = sorted(required - present)
    if missing_cols:
        return None, [
            f"`## Claim verification` table missing required column(s): {', '.join(missing_cols)}"
        ]

    rows: List[Dict[str, str]] = []
    errors: List[str] = []
    for row_idx, raw_line in enumerate(lines[2:], start=1):
        cells = _split_md_row(raw_line)
        if len(cells) != len(headers):
            errors.append(
                f"`## Claim verification` row {row_idx} has {len(cells)} cells, expected {len(headers)}"
            )
            continue
        row: Dict[str, str] = {}
        for col_name, cell_val in zip(mapped_cols, cells):
            if col_name is not None:
                row[col_name] = cell_val
        rows.append(row)

    if not rows and not errors:
        errors.append("`## Claim verification` table has zero claim rows")
    return rows, errors


def check_literature_note_claims(
    markdown: str,
    *,
    note_status: Optional[str] = None,
    require_section: bool = False,
) -> Tuple[List[str], List[str], List[Dict[str, str]]]:
    """Validate `## Claim verification` in a literature note.

    Returns `(errors, warnings, parsed_rows)`.
    """
    errors: List[str] = []
    warnings: List[str] = []

    sec = _extract_section(markdown, "Claim verification")
    if sec is None:
        if require_section:
            errors.append("missing `## Claim verification` section")
        return errors, warnings, []

    rows, parse_errs = parse_claim_verification_table(sec)
    errors.extend(parse_errs)
    if not rows:
        return errors, warnings, []

    main_findings = _extract_section(markdown, "Main findings") or ""
    seen_ids: set[str] = set()

    for idx, row in enumerate(rows, start=1):
        cid = row.get("claim_id", "").strip()
        claim = row.get("claim", "").strip()
        loc = row.get("locator", "").strip()
        passage = row.get("verbatim_passage", "").strip()
        support = row.get("support", "").lower().strip()
        direction = row.get("direction", "").lower().strip()
        label = cid or f"row#{idx}"

        if not cid or cid.lower() in PLACEHOLDER_VALUES:
            errors.append(f"Claim verification {label}: missing `Claim ID`")
        elif cid in seen_ids:
            errors.append(f"Claim verification {label}: duplicate Claim ID `{cid}`")
        else:
            seen_ids.add(cid)

        if not claim or claim.lower() in PLACEHOLDER_VALUES:
            errors.append(f"Claim verification {label}: empty `Claim`")

        if support not in ALLOWED_SUPPORT:
            errors.append(
                f"Claim verification {label}: invalid `Support` value `{row.get('support', '')}` "
                f"(expected one of {sorted(ALLOWED_SUPPORT)})"
            )
            continue

        if direction and direction not in ALLOWED_DIRECTION:
            errors.append(
                f"Claim verification {label}: invalid `Direction` value `{direction}` "
                f"(expected one of {sorted(ALLOWED_DIRECTION)})"
            )

        if support == "contradicts":
            errors.append(
                f"Claim verification {label}: `Support` is `contradicts` — passage contradicts "
                "the stated claim; rewrite or remove the claim before committing"
            )

        if support in ("supports", "contradicts", "prior-work-only"):
            if loc.lower() in PLACEHOLDER_VALUES:
                errors.append(f"Claim verification {label}: missing `Locator`")
            if passage.lower() in PLACEHOLDER_VALUES:
                errors.append(f"Claim verification {label}: missing `Verbatim passage`")

        if support in ("supports", "prior-work-only") and passage.lower() not in PLACEHOLDER_VALUES:
            nums = extract_empirical_numbers(claim)
            missing_nums = [n for n in nums if not number_appears_in_text(n, passage)]
            if missing_nums:
                errors.append(
                    f"Claim verification {label}: empirical figure(s) {missing_nums} in `Claim` "
                    "do not appear in `Verbatim passage`"
                )

        if support == "unresolved":
            if note_status in ("validated", "accepted"):
                errors.append(
                    f"Claim verification {label}: note status is `{note_status}` while claim "
                    f"`{cid}` is `unresolved`"
                )
            if main_findings and "unverified" not in main_findings.lower() and "unresolved" not in main_findings.lower():
                warnings.append(
                    f"Claim verification {label}: `{cid}` is `unresolved`; ensure `## Main findings` "
                    "marks any mention of it `unverified` or omits it from conclusions"
                )

    return errors, warnings, rows


def verify_note_against_source(markdown: str, source_text: str) -> List[str]:
    """Verify verbatim passages and empirical figures against primary-source text."""
    errors: List[str] = []
    norm_source = normalize_for_quote_match(source_text)

    table_errs, _, rows = check_literature_note_claims(markdown, require_section=True)
    errors.extend(table_errs)

    for row in rows:
        cid = row.get("claim_id", "?")
        support = row.get("support", "").lower().strip()
        passage = row.get("verbatim_passage", "").strip()
        if support in ("supports", "prior-work-only") and passage.lower() not in PLACEHOLDER_VALUES:
            if not verbatim_passage_in_source(passage, norm_source):
                errors.append(
                    f"Primary-source check ({cid}): `Verbatim passage` not found in source text: "
                    f"{passage!r}"
                )

    main_findings = _extract_section(markdown, "Main findings") or ""
    findings_nums = extract_empirical_numbers(main_findings)
    missing_in_source = [
        num for num in findings_nums if not number_appears_in_text(num, source_text)
    ]
    if missing_in_source:
        errors.append(
            f"Primary-source check (`## Main findings`): figure(s) {missing_in_source} "
            "do not appear anywhere in the cited source text"
        )

    return errors


def build_blind_prompts(rows: Sequence[Dict[str, str]]) -> List[Dict[str, str]]:
    """Build summary-free verification items for a second independent agent."""
    items: List[Dict[str, str]] = []
    for row in rows:
        cid = row.get("claim_id", "").strip()
        claim = row.get("claim", "").strip()
        passage = row.get("verbatim_passage", "").strip()
        prompt = (
            "You are an independent verification judge. Read ONLY the verbatim passage "
            "from the source paper below (do not assume any outside context) and classify "
            "its relationship to the candidate claim.\n\n"
            f"Claim ID: {cid}\n"
            f"Candidate claim: {claim}\n"
            f"Verbatim passage from paper: {passage}\n\n"
            "Return JSON only with these fields:\n"
            "{\n"
            f'  "claim_id": "{cid}",\n'
            '  "support": "<supports|contradicts|prior-work-only|unresolved>",\n'
            '  "direction": "<positive|negative|null_effect|mixed|not_directional>",\n'
            '  "rationale": "<one concise sentence>"\n'
            "}"
        )
        items.append({
            "claim_id": cid,
            "claim": claim,
            "verbatim_passage": passage,
            "blind_prompt": prompt,
        })
    return items


def check_blind_verdicts(
    rows: Sequence[Dict[str, str]],
    verdicts: Sequence[Dict[str, Any]],
) -> List[str]:
    """Compare second-agent blind verdicts against the note's `## Claim verification` rows."""
    by_id: Dict[str, Dict[str, Any]] = {
        str(v.get("claim_id", "")).strip(): v for v in verdicts
    }
    errors: List[str] = []
    for row in rows:
        cid = row.get("claim_id", "").strip()
        note_sup = row.get("support", "").lower().strip()
        note_dir = row.get("direction", "").lower().strip()
        if cid not in by_id:
            errors.append(f"Blind-judge check ({cid}): missing verdict from second agent")
            continue
        v = by_id[cid]
        judge_sup = str(v.get("support", "")).lower().strip()
        judge_dir = str(v.get("direction", "")).lower().strip()

        if judge_sup not in ALLOWED_SUPPORT:
            errors.append(
                f"Blind-judge check ({cid}): invalid judge support `{judge_sup}`"
            )
            continue

        if judge_sup != note_sup:
            errors.append(
                f"Blind-judge check ({cid}): note states `{note_sup}` but blind second agent "
                f"judged `{judge_sup}` ({v.get('rationale', 'no rationale')})"
            )
        elif judge_sup == "contradicts":
            errors.append(
                f"Blind-judge check ({cid}): blind second agent confirmed `contradicts` — "
                "claim must not be published"
            )

        if note_dir and judge_dir and note_dir != judge_dir:
            errors.append(
                f"Blind-judge check ({cid}): direction mismatch — note states `{note_dir}` "
                f"but blind second agent judged `{judge_dir}` ({v.get('rationale', '')})"
            )
    return errors


def _parse_note_status(markdown: str) -> Optional[str]:
    if not markdown.startswith("---"):
        return None
    lines = markdown.splitlines()
    for ln in lines[1:30]:
        if ln.strip() == "---":
            break
        m = re.match(r"^status:\s*(.+)$", ln.strip())
        if m:
            return m.group(1).strip().strip("'\"")
    return None


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("note", type=Path, help="Path to the literature note Markdown file")
    ap.add_argument(
        "--source",
        type=Path,
        default=None,
        help="Optional primary source (.pdf, .html, or .txt) for mechanical quote & figure verification",
    )
    ap.add_argument(
        "--emit-blind-prompts",
        action="store_true",
        help="Emit JSON array of summary-free prompts for a second independent agent and exit",
    )
    ap.add_argument(
        "--check-blind-verdicts",
        type=Path,
        default=None,
        help="JSON file of blind second-agent verdicts to compare against the note",
    )
    args = ap.parse_args(argv)

    md = args.note.read_text(encoding="utf-8")
    status = _parse_note_status(md)
    errors, warnings, rows = check_literature_note_claims(
        md, note_status=status, require_section=True
    )

    if args.emit_blind_prompts:
        if errors:
            for e in errors:
                print(f"ERROR: {e}", file=sys.stderr)
            return 1
        print(json.dumps(build_blind_prompts(rows), indent=2, ensure_ascii=False))
        return 0

    if args.source is not None:
        src_text = load_source_text(args.source)
        src_errs = verify_note_against_source(md, src_text)
        for e in src_errs:
            if e not in errors:
                errors.append(e)

    if args.check_blind_verdicts is not None:
        verdicts = json.loads(args.check_blind_verdicts.read_text(encoding="utf-8"))
        errors.extend(check_blind_verdicts(rows, verdicts))

    for w in warnings:
        print(f"WARNING: {args.note}: {w}", file=sys.stderr)
    if errors:
        for e in errors:
            print(f"ERROR: {args.note}: {e}", file=sys.stderr)
        return 1

    print(
        f"literature-claim-check passed: {args.note} "
        f"({len(rows)} claim(s){', source verified' if args.source else ''}"
        f"{', blind verdicts matched' if args.check_blind_verdicts else ''})."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
