# mcraft — Reusable Code & Engineering Playbook

A searchable, language-independent library for finding existing code, deciding when to reuse it, adapting it safely, and creating new solutions when needed.

## Start here
1. Read [How to find code](docs/SEARCH_GUIDE.md).
2. Use the [master code index](INDEX.md) before writing something from scratch.
3. Use the [terminal search tool](docs/SEARCH_CLI.md) to search catalogue entries locally.
4. Follow the [code-entry template](templates/CODE_ENTRY.md) whenever adding a reusable item.
5. Read the [branch and contribution workflow](CONTRIBUTING.md) before making structural changes.

## Repository map

| Area | Purpose |
|---|---|
| `docs/` | Navigation, search, reuse, and contribution instructions |
| `catalog/` | Search index and metadata for every reusable item |
| `library/` | Actual reusable implementations, grouped by language/domain |
| `patterns/` | Recipes that combine multiple pieces of code |
| `sources/` | Trusted places to search for existing solutions |
| `templates/` | Standard formats for new entries and project notes |
| `examples/` | Small end-to-end demonstrations |
| `tests/` | Checks for code maintained in this repository |
| `archive/` | Retired entries retained for historical reference |
| `tools/` | Small utilities for searching and maintaining the library |

## Core rule
**Search first → evaluate → reuse/adapt OR research/build → test → document → index.**

Do not mark code as verified unless it has actually been tested. Every entry should state its language, purpose, when to use it, limitations, dependencies, usage example, and verification status.

## Finding something quickly
- Browse [INDEX.md](INDEX.md) by task, language, or tags.
- Run `python tools/mcraft.py search "your task"` from the repository root.
- Filter with `--language`, `--category`, `--tag`, or `--status`.
- Use GitHub repository search with terms such as `path:library/python file search`.
- Search for the action, not only a guessed function name: e.g. "walk directory recursively", "retry HTTP request", "parse JSON".
- See [docs/SEARCH_GUIDE.md](docs/SEARCH_GUIDE.md) and [docs/SEARCH_CLI.md](docs/SEARCH_CLI.md).

## Status labels
- `untested`: recorded but not executed here.
- `tested-local`: tested in a stated environment.
- `tested-ci`: automated checks passed in CI.
- `deprecated`: do not use for new work; see replacement.
- `research-needed`: source or suitability needs review.

## Scope
This repository is a reference library, not a dumping ground. Prefer small, focused entries with clear names over giant files containing unrelated snippets.
