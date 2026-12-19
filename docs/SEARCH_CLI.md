# Search mcraft from your terminal

The repository includes `tools/mcraft.py`, a small catalogue search utility using only the Python standard library. Run commands from the repository root.

## Commands

```bash
python tools/mcraft.py search "find files recursively"
python tools/mcraft.py search "HTTP retry" --language JavaScript
python tools/mcraft.py search "database query" --category database
python tools/mcraft.py search "" --tag recursive
python tools/mcraft.py list --language Python
python tools/mcraft.py check
```

Windows PowerShell uses the same `python` commands. If your system uses the Python launcher, use `py` instead.

## Search behavior
- Case-insensitive keyword matching across names, IDs, descriptions, tags, paths, and dependency names.
- Results are ranked by the number of query terms matched.
- Optional exact filters: `--language`, `--category`, `--status`, and `--tag`.
- `--limit` controls the maximum number of search results.

This searches the catalogue, not arbitrary source code. Every reusable item must be registered in `catalog/entries.csv`. GitHub's built-in code search remains useful for full-text searches.

## Validate the catalogue
`python tools/mcraft.py check` reports duplicate IDs, missing required metadata, invalid statuses, and paths that do not exist. It does not modify files.

## Add an entry
Follow [the code-entry template](../templates/CODE_ENTRY.md), add the implementation and tests, then add a CSV row. See [catalogue schema](../catalog/SCHEMA.md).
