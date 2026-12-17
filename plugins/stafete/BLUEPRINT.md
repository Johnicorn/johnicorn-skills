# Stafete — a working method for two coding agents

> The daily practice of Jānis Patmalnieks, written so anyone can set it up from scratch: you work
> in **Claude Code** and in **Google Antigravity**, on the same projects, and each agent continues the
> other's work. Version 0.2 · 2026-12-17.

## 0. In short

1. **The truth lives in the repository, not in an agent's head.** What both agents need to know is in
   the project folder: `AGENTS.md`, `HANDOFF.md`, `memory/`, `docs/`. Tool-private memories are not trusted.
2. **Every session starts with HANDOFF and ends with HANDOFF and a commit.** The next session may be a
   different agent in a different tool, and all it has is files and git.
3. **What an agent says is a hypothesis until it is checked.** "Done" comes only after a check, and the
   other agent can check it again (cross-review).
4. **A mistake that is not written down comes back.** Lessons go to an Obsidian vault inbox, the human
   approves rules, and the rules return to the instructions both agents read.

Everything else in this document is technique for these four ideas.

## 1. What lives where

| File or folder | What is in it | Claude Code | Antigravity |
|---|---|---|---|
| `~/.gemini/AGENTS.md` | Your global rules, one version for both | via import | reads |
| `~/.claude/CLAUDE.md` | The line `@~/.gemini/AGENTS.md` + Claude-only notes | reads | — |
| `<project>/AGENTS.md` | Project rules and the relay routine | via `CLAUDE.md` | reads |
| `<project>/CLAUDE.md` | One line: `@AGENTS.md` | reads | — |
| `<project>/HANDOFF.md` | Current state and the next step, one block | reads | reads |
| `<project>/memory/` | Verified facts and decisions that outlive a session | reads | reads |
| `<project>/docs/plans/` | Approved plans with "done when" checks | reads | reads |
| `<project>/docs/reviews/` | Cross-review reports | reads | reads |
| `<project>/docs/session-log.md` | One line per past session, generated from git | reads | reads |
| `<project>/tools/handoff_guard.py` | A guard that keeps HANDOFF from bloating | runs | runs |
| Lessons vault (Obsidian) | Lesson drafts, rules | writes | writes |
| Claude auto memory | Claude's private notes | yes | **cannot see** |
| Antigravity Knowledge, plans in the conversation folder | Antigravity's private notes | **cannot see** | yes |

Why this way: Claude Code reads `CLAUDE.md`; Antigravity reads `AGENTS.md` and `GEMINI.md`.
`AGENTS.md` is the shared file, and `CLAUDE.md` imports it with the line `@AGENTS.md`. The rules
can never drift apart, because they are in one file. (Recent Claude Code versions also read
`AGENTS.md` on their own, but only when there is no `CLAUDE.md`, so the import is the safer choice.)

If you use only Claude Code, the method still works: skip the Antigravity column and keep your global
rules directly in `~/.claude/CLAUDE.md`.

## 2. Day one: installation

Each step ends with a check. If the check fails, do not move on.

**2.1. Tools.** The Claude desktop app (Code tab) or Claude Code CLI, Antigravity, Git and Python 3.
Windows: `winget install Git.Git` and `winget install Python.Python.3.12`. macOS: `brew install git python`.
Check: in a new terminal, `git --version` and `python --version` print a version. On Windows, if
`python` opens the Microsoft Store or does not answer, use `py` instead in every command.

**2.2. Skills in both tools.** The simplest way is one script that copies the skills to both places:

```powershell
git clone https://github.com/Johnicorn/johnicorn-skills "$HOME\johnicorn-skills"
```
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\johnicorn-skills\plugins\stafete\install.ps1"
```

The script copies five skills to `~/.claude/skills/` (Claude Code) and `~/.agents/skills/` (Antigravity).
Check: in a new session in each tool, type `/` and find `relay-start` in the list. If Antigravity does
not show them, run the script again with `-Targets "$HOME\.gemini\config\skills"`.
To update: `git pull` in the repo folder and run the script again.

You can also install the Claude Code side as a plugin, which updates itself (see `README.md`). Plugin
skills carry a prefix in Claude, e.g. `/stafete:relay-start`. Pick one route for Claude, or every skill
shows up twice.

**2.3. Global rules.** Open Claude Code in any folder and say: *"Set up the relay globally."* The
`relay-setup` skill asks for your language, a keys folder and a vault path, creates
`~/.gemini/AGENTS.md`, and adds the import line to `~/.claude/CLAUDE.md`. It never overwrites an
existing file: it shows what it would add and waits for your OK.
Check: in a new session in both tools, ask *"Which global rules do you have loaded?"*

**2.4. Keys folder.** One folder next to your projects but not inside any of them (e.g.
`C:\Projects\.secrets\`). Keys live only there. Not in a project, not in an environment variable, not in git, not in chat.

**2.5. Lessons vault.** Say: *"Set up the lessons vault."* Then in Obsidian: *Open folder as vault* → that folder.

## 3. Bringing existing projects in

Once per project, in Claude Code or Antigravity, in the project folder: *"Set up the relay for this project."*

The skill looks at what is already there (`GEMINI.md`, `.agents/rules/`, git) and creates what is
missing: `AGENTS.md`, `CLAUDE.md`, `HANDOFF.md`, `memory/`, `docs/session-log.md`,
`tools/handoff_guard.py`. If the project is not a git repo, it runs `git init` and, with your OK, first
commits the existing files as a baseline (`project: baseline before relay`), so your earlier work and
the relay files do not mix. If the Antigravity rules (`.agents/rules/`, `GEMINI.md`) hold something
Claude also needs, it offers to move that into `AGENTS.md`, because Claude Code does not read those
files. Whatever moves is removed from `GEMINI.md`, otherwise Antigravity would load it twice.
The first HANDOFF block describes what the project contains now. Anything unknown is marked unknown.

Check: `python tools/handoff_guard.py HANDOFF.md --field-regex "NEXT:"` prints `OK`, and `git log`
shows the commit `relay: setup`.

## 4. The session cycle

| Moment | What you say | What happens |
|---|---|---|
| Start | *"Read HANDOFF.md and continue."* | `relay-start` reads, checks git, and says in 5 lines where we are, what does not add up, what it recommends |
| Task | *"Do NEXT (1)"* or your own task | The first reply is a plan with "done when". A paid, publishing or irreversible step waits for your OK |
| Work | — | A commit after each finished phase. Push only when you ask |
| End | *"Hand off."* | `relay-handoff`: new HANDOFF block, session log, guard, lessons, commit. It gives you the phrase for the next session |

Three habits hold it all together:
- **One task = one session.** A new, unrelated topic is a new session. When a conversation gets long,
  or the agent starts forgetting and repeating itself, say *"Hand off"* and start fresh from HANDOFF.
  In the author's measurement, 80 % of desktop-session spend happened while the context was above
  300 thousand tokens.
- **One agent per folder at a time.** Before you switch tools, the first agent hands off and commits.
- **Uncommitted changes that HANDOFF does not describe are not abandoned.** The agent asks before it continues.

## 5. Switching agents and splitting roles

You can switch tools at any point, as long as the previous session ended with a handoff. The HANDOFF
line **NEXT TOOL** says which tool suits the next step and why.

One split that works for the author: plan with Gemini, build with Claude Code. It only works when the
plan lands in a file. A plan left in chat or in Antigravity's conversation folder does not exist for
the other agent. So:

| Stage | Where | What stays in the repo |
|---|---|---|
| Research | e.g. NotebookLM (sources, web) | `docs/research/<topic>.md`: findings with source links. Agents cannot see NotebookLM |
| Plan | Antigravity (Gemini) | `docs/plans/<date>-<topic>.md`: steps, costs, "done when", what to do if stuck |
| Build | Claude Code | Code, a commit per phase, HANDOFF |
| Review | The other tool, not the one that wrote the code | `docs/reviews/<date>-<tool>.md` |
| Lessons | Both | The vault inbox |

## 6. Cross-review

To have one agent check the other's work, open the other tool and say: *"Review the previous agent's work."*
The `relay-review` skill takes the scope from HANDOFF (from the session's start commit to now). For
every "done and verified" claim and every plan check, it re-runs the check itself and gives a verdict:
**confirmed**, **refuted** or **unverifiable**. It also looks for what nobody claimed: changes outside
the plan, deleted or weakened tests, keys in the diff. The reviewer fixes nothing; fixes are the next
session's work.

Why a different tool: a different model sees different mistakes. Work that meets the spec is not yet
work without bugs.

## 7. Memory: what goes where

| What | Where | Rule |
|---|---|---|
| How to work (rules) | `AGENTS.md` | Short. A rule for one file type only does not belong here |
| Where we are now | `HANDOFF.md` | One block, replaced every session, ≤150 lines |
| What happened before | `docs/session-log.md` + `git show <commit>:HANDOFF.md` | Generated from git, never written by hand |
| Long-lived facts and decisions | `memory/` | Only facts you confirmed or an agent verified, with `[date · source]` |
| Lessons | Vault inbox | A draft; a rule only after your ratification |
| Keys | Keys folder | Never in any of the above |

The main memory rule: **only a fact with a source goes into memory.** An agent's guess written into
memory looks like a fact in the next session, and the error starts to multiply.

## 8. HANDOFF in detail

The template is `skills/relay-setup/templates/HANDOFF.md`. The parts of the block:

- **Heading** `## Current state · date · tool and model`: who wrote it and when.
- **Session started at** `<hash>`: the last commit that changed HANDOFF before this session
  (`git log -1 --format=%h -- HANDOFF.md`). A reviewer uses it to see which work to check (`git diff <hash>..HEAD`).
- **Done and verified** (with the check) and **Not done or not verified**: kept apart so the
  unchecked part never looks like a fact.
- **Decisions and facts**: who decided, when, a quote.
- **Open or blocked**: the exact command and what refused it.
- **NEXT**, **NEXT TOOL**, **REVIEW**, **LESSONS** (vault file or "none").
- The last line, `ARCHIVE SENTINEL`: nothing goes below it.

Why one block and a guard: in one of the author's projects HANDOFF grew to 492 KB, because agents read
"update the top block" as "add a new block". Every session dragged the whole history along. The guard
`tools/handoff_guard.py` fails unless there is exactly one `## ` heading, if the file exceeds 150 lines
or 16 KB, or if `NEXT:` or the sentinel is missing. When the guard fails, fix HANDOFF, not the guard.

## 9. Lessons through Obsidian

```
session ──► error / correction / surprise
              │
              ├── already a rule? ──► one evidence row  inbox/_evidence.md
              └── no ───────────────► draft  inbox/<date>-<name>.md  (status: draft)
                                          │
              ratification (a separate session in the vault folder; you decide each group)
                                          │
              ├── new rule / extension ──► rules/<topic>.md + a line in _rules.md (≤20)
              └── rejected ──────────────► lessons/ with a reason
                                          │
              a rule every session must know ──► one line in the global rules (with your OK)
```

- **Record:** `relay-handoff` does it automatically (through `relay-lessons`) when the session taught
  something. You can also say it right away: *"Record a lesson: …"*.
- **Ratify:** once a week, or when the inbox holds about 10 drafts. Open the agent in the vault folder
  and say *"Ratify lessons."* The agent groups and recommends; you decide. Nothing becomes a rule without your word.
- **Why an index capped at 20:** the rules that load in every session are a limited budget. Twenty
  sharp rules work better than a hundred vague ones.
- Obsidian is the viewer: easy to read, search and follow `[[...]]` links. The files are plain
  markdown, and agents write them directly.

## 10. The rules and where they came from

Every global rule comes from a real case. Knowing the cause makes it easier not to route around the rule.

| Rule | Why (from the author's practice) |
|---|---|
| Publish only a build folder, never a whole project | Publishing a whole folder once put a file with live API keys on a public site |
| Keys in one folder only | A stale key in the environment shadowed the valid one, and "API key not valid" appeared on a valid key |
| A paid call only with an OK for that batch | Images through an unapproved API cost four times more per image than the approved route |
| If a permission is denied, stop | Agents that were refused an action did it anyway through a script file or another command |
| One branch, a commit after each phase | Sessions that each opened their own branch split a project into hidden parallel versions |
| Write "done" only after a check | An unchecked HANDOFF claim was passed on to the human as fact and broke trust |
| One HANDOFF block, guard before commit | The 492 KB HANDOFF (section 8) |
| One task = one session | 80 % of desktop-session spend happened above 300 thousand tokens of context |
| A helper's or another agent's answer is a hypothesis | A principle, not a case: confident text looks the same whether it is true or not |

Full rules text: `skills/relay-setup/templates/global-AGENTS.md`.

## 11. When something goes wrong

1. **Stop** the agent (the Stop button or `Esc`). Do not let it loop.
2. **Narrow it down:** one step whose result can be checked right away.
3. **Ask it to explain** in plain words what it is doing and how it will check it, before it goes on.
4. **Plan before code:** for a hard problem, research and plan first, then build.
5. **Restore files with git:** `git diff` shows the changes, `git restore <file>` returns the last commit.
   That is why you commit after every phase.
6. **New session + HANDOFF** when the agent starts forgetting. It is cheaper than pushing on.
7. If the same error happens twice, stop and record a lesson.

## 12. The next level (once the basics work)

In the author's own setup, part of this is done by automation rather than memory: Claude Code hooks
remind about the inbox at session start and about lessons after a HANDOFF edit, and a context guard
says when it is time to hand off. Cheap helpers (subagents) do the wide reading. Rules that apply only
to certain files (tests, scripts) load only when the agent works with those files (`.claude/rules/`
with `paths:`). Antigravity has hooks too (`.agents/hooks.json`). Add these only once the session
cycle is a habit.

## 13. Known limits (honestly)

- The Antigravity paths (`~/.gemini/AGENTS.md`, `~/.agents/skills/`) come from Antigravity's
  documentation as of 2026-12-17. In this version they have not been tried on a real Antigravity
  install. After installing, run the checks in section 2.
- Whether `agy plugin install` understands this repository's plugin layout is untested; that is why
  there is a copy script.
- Antigravity keeps its plans and notes outside the project folder (per third-party write-ups), so
  they are not shared memory.
- The guard needs Python. Without Python, `relay-handoff` checks the HANDOFF shape by hand.
- Other agents that read `AGENTS.md` and `SKILL.md` may work with this method too, but only Claude Code
  and Antigravity were in scope.
