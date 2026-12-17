---
name: flow-start
description: Session-start ritual of the jcorn-flow method, for a project where one or several agents take turns (Claude Code, Antigravity). Reads HANDOFF.md and the shared memory, checks git, finds uncommitted or undescribed work left by another agent, and tells the human in a few lines where things stand and what is next. Use at the very start of a session, when the human says "continue", "read HANDOFF", "where did we stop", "start the session", "continue where we left off", or when the project was last worked on in another tool.
---

# Session start

The previous session may have been run by a different agent in a different tool. Your job is to
understand the state from files and git, not from assumptions, and to tell the human if something
does not add up.

**Session start point** is the last commit that changed `HANDOFF.md`:
`git log -1 --format=%h -- HANDOFF.md`. You do not need to remember it; it can be computed again at the end.

## Steps

1. **Read.** `AGENTS.md` (if not loaded already), `HANDOFF.md`, `memory/00-index.md` and the memory
   files that matter for this session's task. If HANDOFF names a plan file, read it.
2. **Git.** Run `git status --short`, `git log --oneline -10` and `git log -1 --format=%h -- HANDOFF.md`.
3. **Compare.**
   - Uncommitted changes that HANDOFF does not describe: **stop and ask**. They may be another agent's
     unfinished work or a forgotten commit. Do not commit, revert or overwrite them without the human.
   - Commits after the start point (`git log --oneline <start>..HEAD`): someone worked without a
     handoff. Say so and show those commits.
   - **NEXT TOOL** in HANDOFF names another tool: mention it (the human may switch on purpose).
   - **REVIEW: not done** and the previous session changed code (files other than `HANDOFF.md`,
     `docs/` and `memory/`): suggest a cross-review (skill
     `flow-review`) before new work.
   - No `HANDOFF.md`: suggest the `flow-setup` skill.
4. **Report to the human** in at most 5 lines:
   - where we are (one sentence from HANDOFF, with the date and the tool that wrote it);
   - the next step (from **NEXT**);
   - what does not add up (or "everything matches");
   - your recommendation for where to start.
   If `ROADMAP.md` exists, add the current stage (# and name) to the first line.
5. **Then a plan.** Once the human names the task (or accepts NEXT), your first reply is a plan — skill
   `flow-plan`. Save an approved plan in `docs/plans/`, because chat is not storage.

## Do not
- Treat HANDOFF and memory as the primary source. If they contradict the code or git, trust the code and say so.
- Start work while someone else's uncommitted changes are unresolved.
- Edit HANDOFF at the start of a session. It is replaced at the end (skill `flow-handoff`).
