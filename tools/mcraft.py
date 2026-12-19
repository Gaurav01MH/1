#!/usr/bin/env python3
"""Search and validate the mcraft reusable-code catalogue (Python stdlib only)."""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "catalog" / "entries.csv"
REQUIRED = (
    "id", "name", "language", "category", "tags", "purpose",
    "when_to_use", "when_not_to_use", "path", "status",
    "dependencies", "source_url", "last_reviewed",
)
VALID_STATUSES = {"untested", "tested-local", "tested-ci", "deprecated", "research-needed"}


def load_entries(catalog: Path = DEFAULT_CATALOG) -> list[dict[str, str]]:
    """Load catalogue rows and reject malformed headers with a useful error."""
    with catalog.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in REQUIRED if column not in (reader.fieldnames or [])]
        if missing:
            raise ValueError("Catalogue is missing columns: " + ", ".join(missing))
        return [{key: (value or "").strip() for key, value in row.items() if key} for row in reader]


def tokens(value: str) -> set[str]:
    return {part.casefold() for part in re.findall(r"[\w+#.-]+", value) if len(part) > 1}


def search_entries(
    entries: list[dict[str, str]], query: str = "", language: str = "",
    category: str = "", status: str = "", tag: str = "",
) -> list[tuple[int, dict[str, str]]]:
    """Return matching entries ranked by how many query terms they contain."""
    wanted = tokens(query)
    found: list[tuple[int, dict[str, str]]] = []
    for entry in entries:
        if language and entry["language"].casefold() != language.casefold():
            continue
        if category and entry["category"].casefold() != category.casefold():
            continue
        if status and entry["status"].casefold() != status.casefold():
            continue
        entry_tags = {item.strip().casefold() for item in entry["tags"].split(";") if item.strip()}
        if tag and tag.casefold() not in entry_tags:
            continue
        searchable = " ".join(entry.get(key, "") for key in
            ("id", "name", "language", "category", "tags", "purpose", "when_to_use",
             "when_not_to_use", "path", "dependencies"))
        haystack = tokens(searchable)
        score = len(wanted & haystack)
        if wanted and score == 0:
            continue
        found.append((score, entry))
    found.sort(key=lambda pair: (-pair[0], pair[1]["name"].casefold()))
    return found


def validate_entries(entries: list[dict[str, str]], root: Path = ROOT) -> list[str]:
    """Return catalogue integrity problems; never modifies repository files."""
    problems: list[str] = []
    seen: set[str] = set()
    for line, entry in enumerate(entries, start=2):
        label = f"CSV line {line}"
        entry_id = entry.get("id", "")
        if not entry_id:
            problems.append(f"{label}: missing id")
        elif entry_id.casefold() in seen:
            problems.append(f"{label}: duplicate id {entry_id}")
        seen.add(entry_id.casefold())
        for field in ("name", "language", "category", "purpose", "path", "status"):
            if not entry.get(field):
                problems.append(f"{label}: missing {field}")
        if entry.get("status") and entry["status"] not in VALID_STATUSES:
            problems.append(f"{label}: invalid status {entry['status']}")
        target = entry.get("path", "")
        if target and not (root / target).exists():
            problems.append(f"{label}: path does not exist: {target}")
    return problems


def print_results(matches: list[tuple[int, dict[str, str]]]) -> None:
    if not matches:
        print("No matching catalogue entries. Try synonyms, another language, or the sources guide.")
        return
    for score, item in matches:
        tags = ", ".join(t.strip() for t in item["tags"].split(";") if t.strip()) or "none"
        print(f'{item["id"]}  {item["name"]}  [{item["language"]} / {item["category"]}]')
        print(f'  Purpose: {item["purpose"]}')
        print(f'  Use when: {item["when_to_use"] or "Not documented"}')
        print(f'  Avoid when: {item["when_not_to_use"] or "Not documented"}')
        print(f'  Tags: {tags} | Status: {item["status"]} | Score: {score}')
        print(f'  Path: {item["path"]}')
        if item["dependencies"]:
            print(f'  Dependencies: {item["dependencies"]}')
        if item["source_url"]:
            print(f'  Source: {item["source_url"]}')
        print()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find reusable code in mcraft. Uses only the Python standard library."
    )
    sub = parser.add_subparsers(dest="command", required=True)
    search = sub.add_parser("search", help="Search by task, name, tags, or description")
    search.add_argument("query", nargs="?", default="", help="Plain-language task or keywords")
    search.add_argument("--language", help="Exact language/runtime filter")
    search.add_argument("--category", help="Exact category filter")
    search.add_argument("--status", choices=sorted(VALID_STATUSES))
    search.add_argument("--tag", help="Exact tag filter")
    search.add_argument("--limit", type=int, default=20)
    listing = sub.add_parser("list", help="List catalogue entries")
    listing.add_argument("--language")
    listing.add_argument("--status", choices=sorted(VALID_STATUSES))
    check = sub.add_parser("check", help="Check catalogue metadata and referenced paths")
    check.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        entries = load_entries()
        if args.command == "check":
            problems = validate_entries(entries, args.root)
            if problems:
                print("\n".join(problems), file=sys.stderr)
                print(f"Found {len(problems)} problem(s).", file=sys.stderr)
                return 1
            print(f"Catalogue OK: {len(entries)} entr{'y' if len(entries) == 1 else 'ies'}.")
            return 0
        if args.command == "list":
            matches = search_entries(entries, language=args.language or "", status=args.status or "")
        else:
            matches = search_entries(entries, args.query, args.language or "",
                                     args.category or "", args.status or "", args.tag or "")
            matches = matches[:max(0, args.limit)]
        print_results(matches)
        return 0
    except (OSError, csv.Error, ValueError) as exc:
        print(f"mcraft: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
