# CuteElide AGENTS.md

You are contributing to **CuteElide**, a tiny, production‑grade facade for PySide6 text elision. The primary goal is **stability, clarity, and zero‑friction integration**.

## Core Principles
- **Facade First:** Public API lives behind `from cuteelide import cuteelide`. No side exports.
- **Stability > Velocity:** Prefer robust, predictable behavior over clever shortcuts.
- **No Shims:** This is a new project—don’t add compatibility layers. Update all call sites when refactoring.
- **Self‑Documenting Code:** Names should explain intent; comments only for non‑obvious logic.
- **Tests with Changes:** Update or add tests alongside behavior changes.

## API & UX Standards
- **Expressive Naming:** Public functions must read like natural language (`cuteelide.paint`, `cuteelide.text`, `cuteelide.label`).
- **Paint‑Time Elision:** Elide at draw time to avoid geometry timing issues.
- **Widget‑Agnostic:** Utilities must work with any PySide6 widget and any styling/theme.
- **Single Import:** Host developers should only need `from cuteelide import cuteelide`.

## Formatting & Linting (Required)
Run these before reporting success:
```powershell
.venv\Scripts\python -m ruff check --fix .
.venv\Scripts\python -m black .
```

## Testing (Required)
```powershell
.venv\Scripts\python -m pytest -q
```

## Commit Guidance
Use Conventional Commits if asked to draft messages: `type(scope): subject`.

## Windows Notes
- Use PowerShell syntax and Windows paths.
- Avoid Linux/WSL assumptions.
