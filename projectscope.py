#!/usr/bin/env python3
"""ProjectScope: a safe, read-only project folder inventory."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

DEFAULT_IGNORES = {
    ".git", ".hg", ".svn", "node_modules", ".venv", "venv",
    "__pycache__", ".mypy_cache", ".pytest_cache", ".ruff_cache",
    "dist", "build", ".next", ".nuxt", "coverage",
}


def human_size(size: int) -> str:
    value = float(size)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{value:.1f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024
    return f"{value:.1f} TB"


def file_kind(path: Path) -> str:
    return path.suffix.lower() or "[no extension]"


def git_info(root: Path) -> dict[str, Any] | None:
    """Return basic Git status, or None if this is not a Git worktree."""
    try:
        branch = subprocess.run(
            ["git", "-C", str(root), "branch", "--show-current"],
            capture_output=True, text=True, timeout=3, check=True,
        ).stdout.strip()
        status = subprocess.run(
            ["git", "-C", str(root), "status", "--porcelain"],
            capture_output=True, text=True, timeout=3, check=True,
        ).stdout
        return {"branch": branch or "(detached HEAD)", "clean": not bool(status.strip())}
    except (OSError, subprocess.SubprocessError):
        return None


def scan_project(
    folder: str | Path,
    *,
    top: int = 10,
    include_hidden: bool = False,
    follow_symlinks: bool = False,
) -> dict[str, Any]:
    """Inventory a folder without modifying it."""
    root = Path(folder).expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Folder does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Not a folder: {root}")
    if top < 0:
        raise ValueError("top must be zero or greater")

    total_bytes = 0
    file_count = 0
    directory_count = 0
    by_type: dict[str, dict[str, int]] = defaultdict(lambda: {"count": 0, "bytes": 0})
    largest: list[tuple[int, str]] = []
    errors: list[str] = []

    for current, dirs, files in os.walk(root, topdown=True, followlinks=follow_symlinks):
        current_path = Path(current)
        kept_dirs = []
        for name in dirs:
            candidate = current_path / name
            if name in DEFAULT_IGNORES or (not include_hidden and name.startswith(".")):
                continue
            if candidate.is_symlink() and not follow_symlinks:
                continue
            kept_dirs.append(name)
        dirs[:] = kept_dirs
        directory_count += len(dirs)

        for name in files:
            path = current_path / name
            if not include_hidden and name.startswith("."):
                continue
            try:
                if path.is_symlink() and not follow_symlinks:
                    continue
                if not path.is_file():
                    continue
                size = path.stat().st_size
            except OSError as exc:
                errors.append(f"{path.relative_to(root)}: {exc}")
                continue

            relative = path.relative_to(root).as_posix()
            total_bytes += size
            file_count += 1
            kind = file_kind(path)
            by_type[kind]["count"] += 1
            by_type[kind]["bytes"] += size
            largest.append((size, relative))

    largest.sort(key=lambda item: (-item[0], item[1].casefold()))
    types = [
        {"extension": ext, **stats}
        for ext, stats in sorted(
            by_type.items(), key=lambda item: (-item[1]["bytes"], item[0])
        )
    ]
    return {
        "root": str(root),
        "summary": {
            "files": file_count,
            "directories": directory_count,
            "bytes": total_bytes,
            "size": human_size(total_bytes),
        },
        "largest_files": [
            {"path": path, "bytes": size, "size": human_size(size)}
            for size, path in largest[:top]
        ],
        "file_types": types,
        "git": git_info(root),
        "scan_errors": errors,
        "ignored_directories": sorted(DEFAULT_IGNORES),
        "read_only": True,
    }


def render_report(report: dict[str, Any]) -> str:
    summary = report["summary"]
    lines = [
        f"ProjectScope — {report['root']}",
        f"Files: {summary['files']}    Directories: {summary['directories']}    "
        f"Total: {summary['size']}",
        "",
        "Largest files",
    ]
    if report["largest_files"]:
        for index, item in enumerate(report["largest_files"], 1):
            lines.append(f"  {index:>2}. {item['path']}  {item['size']}")
    else:
        lines.append("  (no files found)")

    lines.extend(["", "File types"])
    for item in report["file_types"]:
        lines.append(
            f"  {item['extension']:<18} {item['count']:>5} files  "
            f"{human_size(item['bytes']):>10}"
        )
    if not report["file_types"]:
        lines.append("  (none)")

    lines.extend(["", "Git"])
    git = report["git"]
    if git:
        lines.append(f"  Branch: {git['branch']}")
        lines.append(f"  Working tree: {'clean' if git['clean'] else 'has changes'}")
    else:
        lines.append("  Not a Git repository (or Git is unavailable)")
    if report["scan_errors"]:
        lines.extend(["", f"Warnings: {len(report['scan_errors'])} unreadable item(s)"])
    lines.extend(["", "Read-only scan: no files were changed."])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Inventory a project folder without changing any files."
    )
    parser.add_argument("path", nargs="?", default=".", help="folder to inspect")
    parser.add_argument("--top", type=int, default=10, help="largest files to show")
    parser.add_argument("--json", action="store_true", dest="as_json",
                        help="print machine-readable JSON")
    parser.add_argument("--include-hidden", action="store_true",
                        help="include hidden files and directories")
    parser.add_argument("--follow-symlinks", action="store_true",
                        help="follow directory symlinks (use with care)")
    args = parser.parse_args(argv)

    try:
        report = scan_project(
            args.path, top=args.top, include_hidden=args.include_hidden,
            follow_symlinks=args.follow_symlinks,
        )
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2) if args.as_json else render_report(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
