---
name: relay-setup
description: Sets up the "relay" — the working order that lets Claude Code and Google Antigravity take turns on one project and continue each other's work. Two modes — "global" (once per computer - shared rules for both agents and a lessons vault) and "project" (AGENTS.md, CLAUDE.md, HANDOFF.md, memory/, session log, handoff guard, git). Use when the human says "set up the relay", "prepare this project for both agents", "bring my Antigravity project into Claude Code", "set up handoff", "init project for agents", or when a project has no HANDOFF.md.
---

# Relay setup

Goal: any agent (Claude Code or Antigravity) can open the project, see where the previous one
stopped, and continue. Everything both agents need lives in repository files. Tool-private memory
(Claude auto memory, Antigravity Knowledge) is never used as the shared memory.

Templates are in this skill's `templates/` folder; the guard is `scripts/handoff_guard.py`. In the
templates, `{{…}}` marks a value: replace it, braces included; if you cannot fill it, write "none" or
"unknown". Never overwrite an existing file: show the human what you would add, and add it only after OK.
Talk to the human in their language; write shared files in the project's language.

## Mode "global" (once per computer)

1. **Tools.** Check `git --version` and `python --version` (on Windows also `py --version`). If one is
   missing, tell the human how to install it (Windows: `winget install Git.Git`,
   `winget install Python.Python.3.12`; macOS: `brew install git python`). Do not install without OK.
2. **Settings.** Ask the human three things in one question: their language, a keys folder (next to
   their projects, not inside any of them), and a path for the lessons vault. Write full paths, no `~`.
3. **Shared rules.** If the human uses Antigravity, the shared file is `~/.gemini/AGENTS.md` (Antigravity
   reads it). If they use only Claude Code, skip to step 4 and put the rules straight into `~/.claude/CLAUDE.md`.
   - If the file does not exist: create it from `templates/global-AGENTS.md` and fill in the settings.
   - If it exists: show which sections are missing and append them after OK.
4. **Claude Code** — `~/.claude/CLAUDE.md`. Its first line must be `@~/.gemini/AGENTS.md` (Claude Code
   imports the file; use forward slashes, also on Windows).
   - If the file does not exist: create it from `templates/global-CLAUDE.md`.
   - If it exists: insert the import line as the first line and keep the rest, after OK.
5. **Vault.** If the vault folder does not exist, set it up with the `relay-lessons` skill (mode "set up vault").
6. **Check.** Show the first lines of both files. Tell the human to ask in a new session in each tool:
   "which global rules do you have loaded?" — the answer must mention sections of the shared file.

## Mode "project" (once per project)

1. **Look at what is there.** `git rev-parse --is-inside-work-tree`, `git status --short`, and whether
   `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/rules/`, `.agent/rules/`, `HANDOFF.md` exist. Read
   them. Claude Code does not read `GEMINI.md` or the Antigravity rules folder `.agents/rules/`.
2. **Git and a baseline commit.** Relay files are committed separately from the project's existing work.
   - No repo: `git init`, then `.gitignore` from `templates/gitignore` (if a `.gitignore` exists, append
     the missing key lines). Check that no key files are among the files. Then, with the human's OK,
     commit the existing project files: `project: baseline before relay`.
   - Repo with uncommitted changes: ask the human whether to commit them as the baseline or leave them.
     Do not commit them without OK. Stay on the current branch.
3. **AGENTS.md.** If missing: create it from `templates/AGENTS.md`, taking the description from the
   existing files; if unclear, ask the human one question. If present: add only the block between
   `<!-- stafete:start -->` and `<!-- stafete:end -->`.
4. **Antigravity rules.** If `GEMINI.md` or `.agents/rules/` hold rules that Claude also needs, offer to
   move them into the "Project rules" section of `AGENTS.md`, tagged `[from GEMINI.md]`. After OK, move
   them and remove them from the source file, leaving the line "Shared rules are in AGENTS.md".
   Antigravity reads both files, so a rule left in both would load twice. Keep `GEMINI.md` with its
   heading and the pointer line; a file in `.agents/rules/` left with no rules can be deleted after OK.
5. **CLAUDE.md.** If missing: create it with the single line `@AGENTS.md`. If present without that
   line: insert it as the first line (when `CLAUDE.md` exists, Claude Code does not read `AGENTS.md` on its own).
6. **Memory.** If there is no `memory/` folder: create `memory/00-index.md` from
   `templates/memory-00-index.md`, plus `memory/10-facts.md` and `memory/20-decisions.md` with a heading only.
7. **HANDOFF.** Create `HANDOFF.md` from `templates/HANDOFF.md`. "Session started at" = "none (first
   session)"; from the next handoff on it is always `git log -1 --format=%h -- HANDOFF.md`. Fill the
   first block with verified facts only: what is in the repo (git log, files) and what the human calls
   the next step. First block: REVIEW "none (no code changed)", NEXT TOOL "any", LESSONS "none".
   Create `docs/session-log.md` from `templates/session-log.md`.
8. **Guard.** Copy `scripts/handoff_guard.py` to the project's `tools/handoff_guard.py` and run
   `python tools/handoff_guard.py HANDOFF.md --field-regex "NEXT:"` (Windows: `py` if `python` does not
   answer). It must print `OK`.
9. **Commit** the relay files: `relay: setup`.

**Done when:** the guard prints OK, `git status` is clean (or the human chose to leave specific changes
uncommitted), and the human can see which files were created and which were changed.

## Do not
- Delete existing rules files, move Antigravity rules, or commit someone else's work without OK.
- Write keys into any file. Push.
