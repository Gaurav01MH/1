# Master Code Index

Search this page first, or use the terminal search utility for ranked catalogue matches.

## Fast search
```bash
python tools/mcraft.py search "describe the action you need"
python tools/mcraft.py search "HTTP retry" --language JavaScript
python tools/mcraft.py list --language Python
python tools/mcraft.py check
```
See [terminal search guide](docs/SEARCH_CLI.md) for filters and examples.

## Browse by task
| Task | Where to look |
|---|---|
| Files, folders, paths, archives | [Python](library/python/README.md), [JavaScript](library/javascript/README.md) |
| Web pages, browser, HTTP, APIs | [JavaScript](library/javascript/README.md), [Python](library/python/README.md), [Sources](sources/README.md) |
| Data, JSON, CSV, text | Language folders under `library/` |
| Databases and queries | [SQL](library/sql/README.md) |
| Algorithms and performance | [C/C++](library/cpp/README.md), [Patterns](patterns/README.md) |
| Combining reusable components | [Patterns and recipes](patterns/README.md) |

## Entry catalogue

No reusable implementation entries have been added yet. The search tool is ready; populate `catalog/entries.csv` as implementations are added. Follow [the catalogue schema](catalog/SCHEMA.md).

## Search tips
- Search by **action + object**: "validate email", "read config file", "retry request".
- Search synonyms: "directory/folder", "HTTP/API request", "serialize/encode".
- Check status and last-reviewed date before reusing code.
- Use GitHub code search for full-text source searches; the local tool searches catalogue metadata.
