# ProjectScope

A small, dependency-free Python CLI for understanding a project folder before you change it.

ProjectScope produces a read-only report covering:
- project size and file counts
- largest files
- file types by count and total size
- common generated/dependency directories
- Git branch and working-tree state (when Git is available)

It never deletes, moves, edits, or uploads files.

## Requirements

- Python 3.10+
- Git is optional (used only to display repository status)

## Quick start

```bash
python projectscope.py .
python projectscope.py "C:/path/to/project" --top 15 --json
```

On macOS/Linux:

```bash
python3 projectscope.py ~/code/my-project
```

## Options

| Option | Purpose |
| --- | --- |
| `path` | Folder to inspect (defaults to current directory) |
| `--top N` | Number of largest files to show (default: 10) |
| `--json` | Print machine-readable JSON |
| `--include-hidden` | Include hidden files and folders |
| `--follow-symlinks` | Follow directory symlinks (off by default) |

ProjectScope skips common generated folders such as `.git`, `node_modules`, `.venv`, `venv`, `__pycache__`, `dist`, and `build` by default. Hidden paths are also skipped unless requested.

## Example

```text
ProjectScope — ./my-project
Files: 142    Directories: 19    Total: 8.4 MB

Largest files
  1. assets/demo.mp4                         4.2 MB
  2. data/sample.json                      820.0 KB

File types
  .py       38 files      310.2 KB
  .json     12 files      190.0 KB
  [no ext]   5 files       12.0 KB

Git
  Branch: main
  Working tree: clean
```

## Safety and scope

This is an inventory tool, not a cleanup utility. It does not infer that a file is safe to remove. Review its report and make any cleanup decisions yourself.

## Development

```bash
python -m unittest discover -s tests -v
```

## License

MIT
