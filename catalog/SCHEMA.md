# Catalogue schema and search conventions

The authoritative catalogue is `entries.csv`. Keep the header unchanged so the search utility and future index tools can read it.

| Column | Required? | Meaning |
|---|---|---|
| id | Yes | Unique stable ID, e.g. `PY-FILES-001` |
| name | Yes | Short human-readable task name |
| language | Yes | Python, JavaScript, TypeScript, C++, SQL, etc. |
| category | Yes | files, web, data, database, automation, algorithms, UI, etc. |
| tags | Recommended | Semicolon-separated synonyms and concepts |
| purpose | Yes | What the code does |
| when_to_use | Recommended | Situations where it fits |
| when_not_to_use | Recommended | Situations where it is a poor fit |
| path | Yes | Repository-relative path to the implementation or entry documentation |
| status | Yes | One of the statuses below |
| dependencies | Recommended | Runtime/package dependencies; use `None` if none |
| source_url | When external | Original source URL |
| last_reviewed | Recommended | ISO date `YYYY-MM-DD`; do not invent a date |

## Status values
- `untested` — recorded, not yet executed in a stated environment.
- `tested-local` — tests passed locally; document environment and command.
- `tested-ci` — automated CI checks passed.
- `deprecated` — avoid for new work; document replacement.
- `research-needed` — suitability, source, or license needs review.

## Naming and tags
Use stable IDs with language and task hints: `PY-FILES-001`, `JS-HTTP-001`, `SQL-QUERY-001`. Never recycle an ID after retiring an entry. Add common synonyms as tags (e.g. `folder; directory; recursive; walk`) to improve search recall.

CSV fields containing commas or quotes must be quoted according to standard CSV rules. Separate multiple tags/dependencies with semicolons.
