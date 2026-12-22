#!/usr/bin/env python3
"""Check the bilingual rule documents for document and citation invariants."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

PAIRS = (
    ("AGENT_RULES.core.md", "AGENT_RULES.core.en.md", "core"),
    ("AGENT_RULES.md", "AGENT_RULES.en.md", "full"),
)
RULE_FILES = tuple(name for french, english, _tier in PAIRS for name in (french, english))
CORE_MAX_WORDS = 600

SECTION_RE = re.compile(r"^## ", re.MULTILINE)
BULLET_RE = re.compile(r"^- (?!\[ \])", re.MULTILINE)
NUMBERED_RE = re.compile(r"^\d+\. ", re.MULTILINE)
CHECKLIST_RE = re.compile(r"^- \[ \] ", re.MULTILINE)
CITATION_RE = re.compile(r"\[(\d{1,2})\]")
SOURCE_DEFINITION_RE = re.compile(r"^\[(\d{1,2})\]\s", re.MULTILINE)
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def structure_counts(text: str) -> dict[str, int]:
    return {
        "sections": len(SECTION_RE.findall(text)),
        "bullets": len(BULLET_RE.findall(text)),
        "numbered": len(NUMBERED_RE.findall(text)),
        "checklist": len(CHECKLIST_RE.findall(text)),
    }


def check_pair(root: Path, french: str, english: str, tier: str, errors: list[str]) -> dict[str, object] | None:
    texts: dict[str, str] = {}
    for name in (french, english):
        path = root / name
        if not path.is_file():
            errors.append(f"missing {tier} rule file: {name}")
            continue
        texts[name] = path.read_text(encoding="utf-8")
    if len(texts) != 2:
        return None

    french_counts = structure_counts(texts[french])
    english_counts = structure_counts(texts[english])
    if french_counts != english_counts:
        errors.append(
            f"structure differs for the {tier} pair: {french}={french_counts}, {english}={english_counts}"
        )

    words = {name: len(text.split()) for name, text in texts.items()}
    if tier == "core":
        for name, count in words.items():
            if count > CORE_MAX_WORDS:
                errors.append(f"{name} has {count} words; core limit is {CORE_MAX_WORDS}")

    return {
        "tier": tier,
        "counts": french_counts,
        "words": words,
        "files": (french, english),
    }


def check_citations(root: Path, errors: list[str]) -> int:
    readme = root / "README.md"
    if not readme.is_file():
        errors.append("missing README.md")
        return 0

    text = readme.read_text(encoding="utf-8")
    marker = "## Sources"
    if marker not in text:
        errors.append("README.md has no '## Sources' section")
        return 0

    prose, sources = text.split(marker, 1)
    used = {int(number) for number in CITATION_RE.findall(prose)}
    definition_list = [int(number) for number in SOURCE_DEFINITION_RE.findall(sources)]
    definitions = set(definition_list)

    duplicates = sorted({number for number in definition_list if definition_list.count(number) > 1})
    if duplicates:
        errors.append(f"duplicate source definitions in README.md: {duplicates}")
    undefined = sorted(used - definitions)
    if undefined:
        errors.append(f"citations used but not defined in README.md: {undefined}")
    unused = sorted(definitions - used)
    if unused:
        errors.append(f"sources defined but not cited in README.md: {unused}")

    return len(definitions)


def check_rule_citations(root: Path, errors: list[str]) -> None:
    for name in RULE_FILES:
        path = root / name
        if not path.is_file():
            continue
        markers = sorted(set(CITATION_RE.findall(path.read_text(encoding="utf-8"))))
        if markers:
            errors.append(f"citation markers remain in {name}: {markers}")


def check_local_links(root: Path, errors: list[str]) -> int:
    checked = 0
    for markdown in sorted(root.rglob("*.md")):
        parts = markdown.relative_to(root).parts
        if any(part.startswith(".") for part in parts):
            continue
        if "evaluation" in parts and "runs" in parts:
            continue
        text = markdown.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            candidate = target.strip("<>")
            if not candidate or candidate.startswith("#") or SCHEME_RE.match(candidate):
                continue
            path_part = unquote(candidate.split("#", 1)[0].split("?", 1)[0])
            if not path_part:
                continue
            resolved = (markdown.parent / path_part).resolve()
            checked += 1
            if not resolved.exists():
                try:
                    display = markdown.relative_to(root)
                except ValueError:
                    display = markdown
                errors.append(f"{display}: unresolved local link: {target}")
    return checked


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="repository root containing the rule files and README",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()

    errors: list[str] = []
    summaries = []
    for french, english, tier in PAIRS:
        summary = check_pair(root, french, english, tier, errors)
        if summary:
            summaries.append(summary)

    citation_count = check_citations(root, errors)
    check_rule_citations(root, errors)
    local_link_count = check_local_links(root, errors)

    if errors:
        print(f"FAIL: {len(errors)} problem(s)")
        for error in errors:
            print(f"- {error}")
        return 1

    print("OK: bilingual structure, citations, local links, and core word budgets passed.")
    for summary in summaries:
        counts = summary["counts"]
        words = summary["words"]
        files = summary["files"]
        word_report = ", ".join(f"{name}: {count}" for name, count in words.items())
        if summary["tier"] == "core":
            word_report += f" (limit {CORE_MAX_WORDS}/file)"
        print(f"  {summary['tier']} {files}: {counts}; {word_report}")
    print(f"  citations: {citation_count} defined and cited")
    print(f"  local Markdown links: {local_link_count} resolved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
