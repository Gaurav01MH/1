# Incoming Code Samples

This area is a temporary intake workspace for mixed code samples supplied for mcraft.

## Workflow

1. Put the supplied files in `raw/` without changing their contents.
2. Inspect every file before treating it as reusable code.
3. Identify each snippet's actual purpose, language, dependencies, source, and license where possible.
4. Separate unrelated snippets. Do not keep a mixed bundle as one library entry just because it arrived as one file.
5. Give each extracted item a clear, descriptive name based on what it does.
6. Move reviewed, useful implementations into the appropriate `library/<language>/` category.
7. Add an entry to `catalog/entries.csv`, tests where practical, and links in the relevant indexes.
8. Keep uncertain, duplicate, incomplete, unsafe, or unlicensed material out of the reusable library until resolved.

## Separation rule

Raw originals stay in `raw/` for traceability. Cleaned and approved code belongs in the language-specific library, not in this intake folder. One distinct task or reusable solution per library entry.

## Naming

Use descriptive names such as `recursive-file-search`, `json-config-loader`, or `csv-column-filter`. Avoid names like `code1`, `sample-final`, or `misc`.

See [Sample Ingestion Guide](../docs/SAMPLE_INGESTION.md).
