# How to Find the Right Code

## 1. Describe the action
Write down what the program must do in plain language. Example: "Find every image file below a folder and return its path."

## 2. Search in this order
1. Search [INDEX.md](../INDEX.md).
2. Search repository files using GitHub search or the repository search box.
3. Browse the relevant language folder in `library/`.
4. Check `patterns/` for a complete recipe.
5. Search official documentation and reputable repositories listed in [sources](../sources/README.md).

## 3. Search with useful terms
Combine an action with its object and constraints:
- `recursive directory listing Python`
- `HTTP request timeout retry JavaScript`
- `SQL pagination PostgreSQL`
- `parse CSV streaming C++`

Try synonyms and common library names. Search for behavior, not just a function name you may not know.

## 4. Evaluate before copying
Check:
- Does it solve the same problem?
- Is the language/runtime compatible?
- Are dependencies maintained and appropriate?
- What assumptions does it make about paths, permissions, network, input, or data?
- Are there security implications?
- Is it tested? In which environment?
- Is its license compatible with your project?

## 5. Choose reuse, adapt, or build
- **Reuse as-is** when purpose, environment, inputs, and constraints match.
- **Adapt** when the core approach fits but configuration or edge cases differ. Preserve attribution and add tests.
- **Build new** when existing options are unsuitable, unsafe, unmaintained, incompatible, or too complex.

## 6. Record what you chose
Add a code entry, update `catalog/entries.csv`, include source/license details, and state the actual verification status.

## GitHub search examples
Use queries such as:
- `repo:Gaurav01MH/1 path:library/python`
- `repo:Gaurav01MH/1 "retry" `
- `repo:Gaurav01MH/1 extension:py`

The index is the human-friendly entry point; GitHub search is the full-text fallback.
