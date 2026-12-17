---
paths:
  - "**/*.py"
  - "**/*.sh"
  - "**/*.ps1"
  - "**/*.bat"
  - "**/*.cmd"
---
# Scripts and automation — path rule (jcorn-flow)

- **Windows Python:** put `sys.stdout.reconfigure(encoding="utf-8")` in the first lines and use `subprocess.run(..., encoding="utf-8")` instead of `text=True`. Do not rely on `PYTHONUTF8` in the environment; hooks and scheduled tasks do not inherit it.
- **In a pipeline the exit code is the last command's** (`cmd | tail`). Check the real command's code AND the result artifact; "exit 0" proves nothing. Chain a guard before a commit with `&&`, not `;` (otherwise the guard reports FAIL and the commit runs anyway).
- **Give every failure class a channel:** stderr warnings visible even at exit 0; a counter for data loss; a different trace for paths with the same outcome; the failure reason where a human will look later.
- **A filter that drops items counts what it dropped.** Two senders without shared state are a race.
- **Patch scripts:** give each replacement its own check; keep the ones that worked and collect the ones not found in a list; after replacing, run `compile` / `ast.parse`, not a hit count.
- **Validate while the data still has a type** — before SUM / COALESCE / JSON.parse.
- **Detect the repo** with `git rev-parse --git-common-dir`, not by the presence of `.git`; compute build fingerprints from normalized content (autocrlf).
- **The Claude desktop app (MSIX package)** sees its own AppData copy. Before you conclude anything about a file's state, check which process sees what.
- **Backslashes and `\uXXXX`:** write long code or code with backslashes to a file (Write), not through a heredoc or `python -c`. After ANY write, check the bytes (backslash count, control characters, `repr`). For a literal `\u…` or NBSP, replace bytes (`chr(92)`); use `/` in paths.
- **Line endings:** CR is invisible to `grep`, `cat -A` and `git diff`; `sed -i` and Python text mode rewrite them. Measure in bytes.
- **Git Bash turns arguments that start with `/` into paths** → set `MSYS_NO_PATHCONV=1`. curl.exe loses length marks in arguments → use `--data-binary @file`. **PowerShell 5.1:** a `.ps1` without BOM is read as ANSI; write a commit message with quotes to a file and use `git commit -F <file>`.
- **`python -I` also hides site-packages** — do not use it for your own scripts; if you do, add `-X utf8`.
- **Stop a process by its own PID**, not by a name fragment. An external tool's process ending is not the end of the work — wait for a fresh file of stable size (headless Edge).

Background: the laws in the jcorn-flow plugin (`laws/`).
