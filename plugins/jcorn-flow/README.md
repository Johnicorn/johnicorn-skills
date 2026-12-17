# jcorn-flow — a working method for AI coding agents

**What it is.** The complete daily method of one developer who builds client websites, data products
and research tools with AI coding agents — written down so anyone can adopt it. It works in
**Claude Code** and **Google Antigravity**, alone or taking turns on the same project.

It has three parts:
- **[METHOD.md](METHOD.md)** — the handbook: 21 numbered sections (0–20), from "plan before work" to
  unattended runs, with the measured reasons behind the rules.
- **[laws/](laws/_index.md)** — 15 ratified core laws (each with why, how to apply, and dated,
  anonymized cases) and [field notes](laws/field-notes.md) for domains such as reviews, publishing,
  client work and browser tools.
- **Eight skills and templates** that put it into practice: a global rules map, path rules, helper
  definitions, HANDOFF and roadmap templates, a plan template, an autopilot charter, and a publish
  scanner with a positive control.

## The problems it solves

| Problem | What jcorn-flow does |
|---|---|
| The agent starts coding before anyone agreed what "done" means | The first reply is a plan; risky steps wait for your OK (`flow-plan`, `flow-grill`) |
| "Done" without a check; a green test that could never fail | Done only with a check that could have failed; laws L1–L6 |
| A new session does not know where the last one stopped | Every session ends with a one-block `HANDOFF.md` and a commit (`flow-handoff`) |
| Two tools, two private memories | Everything shared lives in project files (`AGENTS.md`, `HANDOFF.md`, `memory/`) |
| Surprise bills from paid APIs | A spend OK per batch, one approved route, a $0 trial first |
| Keys or client names leaking into a public site | Publish only a build folder, through a scanner (`flow-publish-check`) |
| Long sessions eat the usage limit | One task = one session, a context budget in the plan, cheap helpers |
| The same mistakes come back | Lessons → the human ratifies → laws the agents read (`flow-lessons`) |

## Skills

| Skill | When | What you say |
|---|---|---|
| `flow-setup` | Once per computer, then once per project | *"Set up jcorn-flow globally"* / *"…for this project"* |
| `flow-start` | At the start of every session | *"Read HANDOFF.md and continue"* |
| `flow-plan` | The first reply to every task | *"Plan this"* (the agent does it anyway) |
| `flow-grill` | Before a big, paid, irreversible or client OK | *"Grill me"* |
| `flow-handoff` | At the end of every session and before switching tools | *"Hand off"* |
| `flow-review` | When one agent should check another's work | *"Review the previous agent's work"* |
| `flow-lessons` | After an error, a correction or a surprise; ratifying | *"Record a lesson"* / *"Ratify lessons"* |
| `flow-publish-check` | Before any deploy, public push or release | *"Check before publishing"* |

The skills use the open Agent Skills format (`SKILL.md` with `name` and `description`), which both
Claude Code and Antigravity read. Talk to the agent in any language; it answers in yours.

## Install

### A. Both tools with one script (simplest)

Windows (PowerShell):

```powershell
git clone https://github.com/Johnicorn/johnicorn-skills "$HOME\johnicorn-skills"
```
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\johnicorn-skills\plugins\jcorn-flow\install.ps1"
```

macOS / Linux:

```bash
git clone https://github.com/Johnicorn/johnicorn-skills ~/johnicorn-skills && bash ~/johnicorn-skills/plugins/jcorn-flow/install.sh
```

The script copies the skills to `~/.claude/skills/` (Claude Code) and `~/.agents/skills/`
(Antigravity), and the handbook, laws and path rules to `~/.jcorn-flow/`. If Antigravity does not
list the skills, run the script again with the target `~/.gemini/config/skills`. To update: `git pull`
in the repo folder and run the script again (your `~/.jcorn-flow/dated-choices.md` is kept).

### B. Claude Code as a plugin (updates itself)

```powershell
claude plugin marketplace add Johnicorn/johnicorn-skills
```
```powershell
claude plugin install jcorn-flow@johnicorn-skills
```

Plugin skills carry a prefix in Claude, e.g. `/jcorn-flow:flow-start`. Install the Antigravity side
with script A, naming only the Antigravity folder: `install.ps1 -Targets "$HOME\.agents\skills"`. Do
not use A and B for Claude Code at the same time, or every skill is listed twice.

## After installing

1. In a new session: *"Set up jcorn-flow globally."* — the global rules map, the method folder, path
   rules and helpers (Claude Code), and an optional lessons vault (any folder of markdown files;
   Obsidian is a good viewer, not a requirement; `Lessons vault: none` turns lessons off).
2. In each project: *"Set up jcorn-flow for this project."*
3. Every session: *"Read HANDOFF.md and continue"* → plan → work → *"Hand off"*.

Read [METHOD.md](METHOD.md) section 0 first: six ideas, two minutes.

## Status

Version 1.0 (2026-12-17). Replaces the earlier `stafete` plugin (the session relay), which is now
section 9 of the method and the skills `flow-start`, `flow-handoff`, `flow-review`, `flow-lessons`.
On 2026-12-17 a fresh Claude Code session in safe mode (no CLAUDE.md, skills, plugins or hooks other
than this package — checked in its transcript) installed it with the script into a temporary home, set up a project, planned, built a small page, ran the publish
check and handed off (guard OK, two commits). Writes into `~/.claude/` (path rules, helpers, the import
line) need your approval in Claude Code — a headless run cannot give it, so that step was checked by
hand. Nothing has yet been run on a real Antigravity install; the Antigravity paths come from its
documentation (December 2026). Reports and fixes are welcome.

## License

MIT (see the repository `LICENSE`).
