# Reuse, Adapt, or Build?

Use this decision process before writing a new implementation.

1. **Search locally.** Check the index, language folders, and patterns.
2. **Search upstream.** Prefer official documentation and maintained libraries.
3. **Compare fit.** Match requirements, language/runtime, dependencies, license, security, maintenance, and complexity.
4. **Decide.**
   - Reuse when the solution fits without risky changes.
   - Adapt when a small, understandable change makes it fit.
   - Build when no suitable option exists or adapting would be more fragile.
5. **Verify.** Add tests for normal inputs, edge cases, and failure paths.
6. **Document.** Explain why this option was selected and what would make it unsuitable.

Never copy code blindly. Check licensing and security, especially for code that handles files, credentials, networks, user input, or system commands.
