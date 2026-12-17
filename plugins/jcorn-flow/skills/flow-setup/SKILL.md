---
name: flow-setup
description: Sets up the jcorn-flow working method — global rules map, handbook and laws, path rules, helper definitions, optional lessons vault — and prepares a project so Claude Code and Google Antigravity can take turns on it (AGENTS.md, CLAUDE.md, HANDOFF.md, memory/, session log, handoff guard, optional roadmap). Two modes - "global" (once per computer) and "project" (once per project). Use when the human says "set up jcorn-flow", "set up the method", "prepare this project for agents", "bring my Antigravity project into Claude Code", "set up handoff", or when a project has no HANDOFF.md.
---

# jcorn-flow setup

Goal: the method's rules load in every session, and any agent (Claude Code or Antigravity) can open a
project, see where the previous session stopped, and continue. Everything agents share lives in files.
Tool-private memory (Claude auto memory, Antigravity Knowledge) is never the shared memory.

**Where the files are.** "This skill's folder" is the folder this `SKILL.md` is in — the installed copy
(e.g. `~/.claude/skills/flow-setup/`) or the plugin's `skills/flow-setup/`; both hold the same
`templates/` and `scripts/handoff_guard.py`.
Handbook and laws: already in `~/.jcorn-flow/` if the human ran the install script (README, install A);
with the plugin install (README, install B) they are `METHOD.md` and `laws/` in the plugin root, two
folders above this `SKILL.md`. If neither exists, ask the human to run the install script.

In templates, `{{…}}` marks a value: replace it, braces included; if you cannot fill it, write "none"
or "unknown". **Never overwrite an existing file:** show what you would add and add it only after OK.
Talk to the human in their language; write shared files in the project's language.

**Permission prompts are expected:** Claude Code asks before writing into `~/.claude/` (rules, agents,
CLAUDE.md). The human approves them. If one is refused, do not write it another way. In your reply,
print the file's full content in a fenced block under the line `Place this at <full target path>:`, so
the human can place it, and list it under "not done".

## Mode "global" (once per computer)

1. **Tools.** Check `git --version` and `python --version` (Windows: also `py --version`). If one is
   missing, tell the human how to install it (Windows: `winget install Git.Git`,
   `winget install Python.Python.3.12`; macOS: `brew install git python`). Do not install without OK.
2. **Settings — one question:** their language; a keys folder (next to their projects, not inside any
   of them); the lessons vault path or "none"; which tools they use (Claude Code, Antigravity, both).
   In the settings and the `{{…}}` placeholders write full paths (no `~`), with forward slashes. The
   one exception is the import line in step 5, which Claude Code resolves itself: `@~/.gemini/AGENTS.md`.
3. **Method folder** `~/.jcorn-flow/` (full path in files). If the install script already filled it
   (`METHOD.md`, `laws/_index.md` and `rules/` exist there), go on. Otherwise copy: `METHOD.md` and `laws/` from the plugin root (the folder two
   levels above this `SKILL.md`), this skill's `templates/rules/` → `~/.jcorn-flow/rules/` (Antigravity
   reads the rules from there), and `templates/dated-choices.md` → `~/.jcorn-flow/dated-choices.md`.
   If files exist, compare and show what differs; update only after OK.
4. **The map.** Antigravity used → the shared file is `~/.gemini/AGENTS.md`. Claude Code only → the map
   goes straight into `~/.claude/CLAUDE.md` (skip the import in step 5).
   - Missing: create it from `templates/global-AGENTS.md` and fill in the settings.
   - Exists: show which numbered sections are missing and append them after OK.
5. **Claude Code** — `~/.claude/CLAUDE.md`. Its first line is `@~/.gemini/AGENTS.md` (forward slashes,
   also on Windows). Missing: create from `templates/global-CLAUDE.md`. Exists: insert the import line
   as the first line after OK, keep the rest.
6. **Claude Code extras** (skip for Antigravity only):
   - path rules: copy `templates/rules/*.md` to `~/.claude/rules/` — files with the same name: show the
     difference, never overwrite;
   - helpers: copy `templates/agents/*.md` to `~/.claude/agents/` the same way. Tell the human the
     model tiers in them are a dated choice (`dated-choices.md`).
7. **Vault.** Unless the setting is `none`: if the vault folder does not exist, set it up with the
   `flow-lessons` skill (mode "set up vault").
8. **Check.** List the files written and any that were refused (steps 4–6). Show the first lines of the
   map and of `~/.claude/CLAUDE.md`. Tell the human to ask in a
   new session in each tool: "which global rules do you have loaded?" — the answer must name sections
   of the map. In Claude Code, `/agents` lists `reader`, `verifier`, `writer`.

## Mode "project" (once per project)

1. **Look at what is there.** `git rev-parse --is-inside-work-tree`, `git status --short`, and whether
   `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/rules/`, `.agent/rules/`, `HANDOFF.md`, `ROADMAP.md`
   exist. Read them. Claude Code does not read `GEMINI.md` or `.agents/rules/`.
2. **Git and a baseline commit.** Method files are committed separately from existing work.
   - No repo: `git init`, then `.gitignore` from `templates/gitignore` (if one exists, append the
     missing key lines). Check that no key files are among the files. If the folder already had files,
     commit them with OK as `project: baseline`; an empty folder has no baseline — skip it.
     On Windows, also offer `.gitattributes` from `templates/gitattributes` (stable line endings, no
     LF/CRLF warning on every commit).
   - Repo with uncommitted changes: ask whether to commit them as the baseline or leave them. Never
     commit them without OK. Stay on the current branch.
3. **AGENTS.md.** Missing: create from `templates/AGENTS.md`, taking the description from existing
   files (unclear → one question). Present: add only the block between `<!-- jcorn-flow:start -->` and
   `<!-- jcorn-flow:end -->`.
4. **Antigravity rules.** If `GEMINI.md` or `.agents/rules/` hold rules Claude also needs, offer to move
   them into "Project rules" in `AGENTS.md`, tagged `[from GEMINI.md]`. After OK, move them and leave
   the line "Shared rules are in AGENTS.md" — a rule left in both files loads twice in Antigravity.
5. **CLAUDE.md.** Missing: one line `@AGENTS.md`. Present without it: insert it as the first line
   (when `CLAUDE.md` exists, Claude Code does not read `AGENTS.md` on its own).
6. **Memory.** No `memory/`: create `memory/00-index.md` from `templates/memory-00-index.md`, plus
   `memory/10-facts.md` and `memory/20-decisions.md` with a heading only.
7. **HANDOFF.** Create `HANDOFF.md` from `templates/HANDOFF.md`. "Session started at" = "none (first
   session)" — the setup commit does not exist yet; the first handoff fills it with
   `git log -1 --format=%h -- HANDOFF.md`, which is then the setup commit. "Plan" = "none", "Step" = "setup". First block: verified facts only (git log, files, what the human calls the next step);
   REVIEW "none (no code changed)", NEXT TOOL "any", LESSONS "none". Create `docs/session-log.md` from
   `templates/session-log.md`.
8. **Roadmap.** Ask: "Will this project take several sessions?" Yes → `ROADMAP.md` from
   `templates/ROADMAP.md`, stages from the human's goal, each with its own "done when"; the first plan
   fills it in. No → skip.
9. **Guard.** Copy `scripts/handoff_guard.py` to `tools/handoff_guard.py` and run
   `python tools/handoff_guard.py HANDOFF.md --field-regex "NEXT:"` (Windows: `py` if `python` does not
   answer). It must print `OK`.
10. **Commit** the method files: `flow: setup`.

**Done when:** the guard prints OK, `git status` is clean (or the human chose to leave named changes
uncommitted), and the human can see which files were created and which changed.

## Do not
- Overwrite or delete existing rules, agents or memory files; move Antigravity rules or commit someone
  else's work without OK.
- Write keys into any file. Push.
