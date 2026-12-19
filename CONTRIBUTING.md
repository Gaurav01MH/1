# Contributing to mcraft

## Before adding code
Read [the search guide](docs/SEARCH_GUIDE.md), [reuse/build decision guide](docs/REUSE_OR_BUILD.md), and [entry rules](docs/ENTRY_RULES.md).

## Add a reusable entry
1. Search for duplicates.
2. Create a focused folder/file under the relevant `library/<language>/<topic>/`.
3. Copy [templates/CODE_ENTRY.md](templates/CODE_ENTRY.md) into a matching `README.md` or companion documentation file.
4. Add tests under `tests/` when practical.
5. Add a row to `catalog/entries.csv`.
6. Update the language/topic README.
7. Record sources and license information.

## Before merging
- Confirm the code does what the entry says.
- Run relevant tests and report exact results.
- Check links, naming, dependencies, and secret-free diffs.
- Do not upgrade status to tested without evidence.

## Branches
Follow [docs/BRANCH_WORKFLOW.md](docs/BRANCH_WORKFLOW.md). Use focused feature/docs/fix branches from `dev`, then merge reviewed work into `dev` and eventually `main`.
