# Stafete — an agent relay

*Stafete* is Latvian for a relay race. Here, the runners are AI coding agents.

**What it is.** A working order plus five skills that let **Claude Code** and **Google Antigravity**
take turns on the same project. Each one continues from where the other stopped, and nothing gets
lost between sessions or tools.

**Who it is for.** Anyone who works with two coding agents on the same projects. It also helps if you
use only one tool but the agent keeps forgetting where it left off between sessions.

## The problems it solves

| Problem | What stafete does |
|---|---|
| A new session does not know where the last one stopped | Every session ends with `HANDOFF.md`: one block with the current state and the next step |
| Each tool has its own memory, and the other cannot see it | Everything shared lives in project files: rules, state, facts, plans |
| The agent says "done" without checking | "Done" only with a check, and the other agent can re-check it |
| The same mistakes come back | Lessons go to an Obsidian vault, the human approves them, and they become rules |

## Skills

| Skill | When | What you say |
|---|---|---|
| `relay-setup` | Once per computer, then once per project | *"Set up the relay globally"* / *"…for this project"* |
| `relay-start` | At the start of every session | *"Read HANDOFF.md and continue"* |
| `relay-handoff` | At the end of every session and before switching tools | *"Hand off"* |
| `relay-review` | When one agent should check the other's work | *"Review the previous agent's work"* |
| `relay-lessons` | When something went wrong or surprised you; ratifying in the vault | *"Record a lesson"* / *"Ratify lessons"* |

The skills use the open Agent Skills format (`SKILL.md` with `name` and `description`), which both
Claude Code and Antigravity read. Talk to the agent in any language; it answers in yours.

## Install

### A. Both tools with one script (simplest)

Windows (PowerShell):

```powershell
git clone https://github.com/Johnicorn/johnicorn-skills "$HOME\johnicorn-skills"
```
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\johnicorn-skills\plugins\stafete\install.ps1"
```

macOS / Linux:

```bash
git clone https://github.com/Johnicorn/johnicorn-skills ~/johnicorn-skills && bash ~/johnicorn-skills/plugins/stafete/install.sh
```

The script copies the skills to `~/.claude/skills/` (Claude Code) and `~/.agents/skills/` (Antigravity).
If Antigravity does not list them, run the script again with the target `~/.gemini/config/skills`.
To update: `git pull` in the repo folder and run the script again.

### B. Claude Code as a plugin (updates itself)

In a terminal (if the `claude` command is missing, install it first: Windows
`irm https://claude.ai/install.ps1 | iex`):

```powershell
claude plugin marketplace add Johnicorn/johnicorn-skills
```
```powershell
claude plugin install stafete@johnicorn-skills
```

The plugin also shows up in the Claude desktop app. Its skills carry a prefix there, e.g.
`/stafete:relay-start`. Then install the Antigravity side with script A, naming only the Antigravity
folder: `install.ps1 -Targets "$HOME\.agents\skills"`. Do not use A and B for Claude Code at the same
time, or every skill will be listed twice.

## After installing

1. In a new session: *"Set up the relay globally."* (shared rules for both agents and a lessons vault)
2. In each project: *"Set up the relay for this project."*
3. From then on, every session: *"Read HANDOFF.md and continue"* → work → *"Hand off"*.

The full method, with the reasons behind every rule: [BLUEPRINT.md](BLUEPRINT.md).

## Status

Version 0.2. All five skills were tried end to end by fresh Claude Code agents in throwaway projects.
They have not yet been run on a real Antigravity install; the Antigravity paths come from its
documentation (December 2026). Reports and fixes are welcome.

## License

MIT (see the repository `LICENSE`).
