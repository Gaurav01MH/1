# Branch Workflow

## Branch roles
- `main`: clean, reviewed, usable reference library. Do not experiment directly here.
- `dev`: integration branch for work that is being assembled and checked.
- Short-lived branches: one focused change at a time, created from `dev`.

## Naming
- `feature/python-file-search`
- `feature/js-http-retry`
- `docs/improve-search-guide`
- `fix/catalog-metadata`

## Workflow
1. Create a focused branch from `dev`.
2. Add code, documentation, tests, and catalogue updates together.
3. Check links, run relevant tests, inspect the diff.
4. Open a pull request into `dev`; explain purpose, usage, sources, and test evidence.
5. After integration checks pass, merge `dev` into `main` when the library is ready.

Do not create permanent branches for every language or folder. Folders organize content; branches isolate changes. This keeps one searchable source of truth and avoids the same library becoming fragmented across branches.
