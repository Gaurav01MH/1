# Sample Code Ingestion

Use this process whenever a batch of mixed sample code is supplied.

## 1. Preserve

- Keep the originals under `incoming/raw/`.
- Record original filename and source.
- Never silently rewrite or discard the source material.

## 2. Inventory

For each file, determine:
- Language and likely runtime/version.
- What it actually does (not merely what its filename claims).
- Whether it contains multiple unrelated snippets.
- Required packages, tools, services, and environment variables.
- Input/output expectations and side effects.
- Source and license status, if known.

## 3. Split and name

- Split unrelated functions, scripts, classes, and examples into separate entries when they solve distinct tasks.
- Give each entry a short, descriptive, task-based name.
- Keep tightly coupled files together only when they form one working solution.
- Preserve important relationships and dependencies in the entry documentation.

## 4. Review before reuse

- Read the full code before recommending or adapting it.
- Do not execute unknown code blindly.
- Check for destructive file operations, network calls, credential access, hidden downloads, and unexpected system changes.
- Do not include secrets, tokens, passwords, or personal data in the repository.
- Check licensing and attribution. If reuse rights are unclear, keep the item quarantined from the reusable library.

## 5. Test and catalogue

Each approved entry should have:
- A single clear purpose.
- A documented language/runtime and dependencies.
- Example usage and expected result.
- When to use it and when not to use it.
- Tests or a reproducible verification method where practical.
- A unique catalogue ID and accurate status.

Use `templates/CODE_ENTRY.md` and the catalogue schema. Do not label code as tested until the stated checks have actually passed.

## 6. Place it correctly

- Raw input: `incoming/raw/`
- Approved reusable code: `library/<language>/<category>/<descriptive-name>/`
- Shared approaches and design patterns: `patterns/`
- External references and provenance: `sources/`
- Search metadata: `catalog/entries.csv`

The intake folder is not the permanent home for approved code. Keep each reusable solution separate and searchable.
