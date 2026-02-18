# 882-f25-class-project

## Codex Quickstart (First-Time User Guide)

Welcome! If this is your first time using Codex, here is a practical way to think about it:

### What you can do with Codex

Codex is best at helping you **do real software work quickly**:

- Understand a codebase (summaries, architecture walkthroughs, where things are defined).
- Make changes (features, bug fixes, refactors).
- Run checks (tests, linters, formatters, build commands).
- Debug failures (tracebacks, failing tests, unexpected behavior).
- Improve developer workflow (scripts, docs, CI tweaks, automation).

### How to use Codex effectively

Use short, concrete prompts with context. A good request usually includes:

1. **Goal**: what you want done.
2. **Scope**: which files, folder, or feature area.
3. **Constraints**: style rules, libraries to avoid, performance/security constraints.
4. **Definition of done**: tests to run, output expected, edge cases to cover.

Example:

> "Add input validation to `functions/lab3/main.py` so score values must be 0-100, return 400 on invalid input, and add/update tests. Run tests and summarize changes."

### Prompt patterns that work well

- "Explain this repo structure and key entry points."
- "Implement X in file Y and keep behavior backward compatible."
- "Debug this failing command: `<paste error>`."
- "Refactor this function for readability, no behavior change."
- "Create a step-by-step plan first, then implement."

### Recommended workflow

1. Start with a **small task**.
2. Ask Codex for a **plan** before coding (optional but helpful).
3. Let Codex implement and run checks.
4. Review the diff and ask follow-up tweaks.
5. Repeat in small iterations.

### Tips for better results

- Paste exact error messages.
- Mention runtime/tooling versions when relevant.
- Ask for tradeoffs when decisions matter (speed vs readability, etc.).
- Prefer incremental requests over "rewrite everything".

### Good first tasks to try in this repo

- Ask for a high-level tour of the `functions/` folders.
- Add/clarify docstrings in one `main.py`.
- Add a small validation rule and test it.
- Add a README section for local run instructions.

---

If you want, ask: **"Give me a guided first task in this repo."** and Codex can walk you through one step-by-step.
