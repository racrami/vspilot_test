# Copilot Instructions

## Project Snapshot
- Single-module demo: `hello.py` prints a greeting with no dependencies.
- Treat the repo as a minimal Python 3.12 script; keep additions lightweight and runnable from the command line.

## Core Workflow
- Execute with `python hello.py` from the repo root; avoid introducing package structures unless explicitly requested.
- If you add arguments or user interaction, document the usage in `README.md` (create it if missing) and keep defaults backward compatible.

## Coding Conventions
- Prefer plain functions over classes; the current footprint is procedural and simple.
- Use standard library only unless the user approves new dependencies; note any new requirement in comments and instructions.
- Keep output deterministic—existing behavior prints a static string, so follow that style unless requirements change.

## Extension Patterns
- When extending, group related helper functions inside `hello.py`; only split files if the user confirms a larger scope.
- Add inline comments sparingly; explain only non-obvious logic since the file is short.
- Mirror the straightforward testing approach: quick manual execution via `python hello.py`; no test framework is configured yet.

## Collaboration Notes
- Ask the user before refactoring the project structure or introducing tooling (linters, virtualenvs, etc.).
- Surface any assumptions about input/output early because there is no prior contract besides printing "Hello World".
- Keep changes reversible and easy to review; describe behavior differences succinctly in responses.
