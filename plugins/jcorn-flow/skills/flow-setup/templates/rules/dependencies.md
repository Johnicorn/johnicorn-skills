---
paths:
  - "**/requirements*.txt"
  - "**/package.json"
  - "**/pyproject.toml"
  - "**/*.py"
  - "**/*.js"
  - "**/*.mjs"
  - "**/*.ts"
---
# Dependencies — path rule (jcorn-flow)

- **A new external package → a manifest with a pinned version in the same commit.** Python: a `requirements.txt` line `package==X.Y.Z`. Node: an exact version in `package.json` (no `^` / `~`) and a lockfile.
- Take the version from the environment where the code actually runs (`python -m pip show <package>`), not "the latest".

Background: the laws in the jcorn-flow plugin (`laws/`).
