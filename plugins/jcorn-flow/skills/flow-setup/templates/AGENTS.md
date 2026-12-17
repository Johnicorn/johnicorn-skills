# {{Project}} — entry point for agents

{{1–3 sentences: what this is, who it is for, what "done" looks like.}}

Antigravity reads this file directly; Claude Code reads it through `CLAUDE.md`, which contains the
line `@AGENTS.md`. Everything both agents need lives in this repository. Claude's memory and
Antigravity's Knowledge are private to each tool, and the other agent cannot see them.

<!-- jcorn-flow:start -->
## Relay — start and end of every session

**At the start:** read `HANDOFF.md` and `memory/00-index.md`, run `git status` and
`git log --oneline -10`. If there are uncommitted changes that HANDOFF does not describe, ask the
human before you continue: they may be another agent's unfinished work. Say in one line where we
are and what is next.

**While working:** your first reply to a task is a plan (light or full path) with a "done when" check. Commit after each
finished phase; push only when asked. Only one agent works in this folder at a time.

**At the end (always, because the next session may be a different agent):**
1. If you learned a lesson, record it in the lessons vault inbox (unless the vault is `none`).
2. Replace the `HANDOFF.md` block with a new one (never append). Carry over items that are still open.
3. Write something as done only after you did it and checked it; mark everything else as not verified.
4. Refresh `docs/session-log.md` from git (the command is in that file).
5. Run `python tools/handoff_guard.py HANDOFF.md --field-regex "NEXT:"`. If it fails, fix HANDOFF, not the guard.
6. Commit with the message `handoff: <topic>`.

Skills, if installed: `flow-start`, `flow-plan`, `flow-grill`, `flow-handoff`, `flow-review`,
`flow-lessons`, `flow-publish-check`. The method's handbook: `~/.jcorn-flow/METHOD.md`.
<!-- jcorn-flow:end -->

## Project rules

- {{a rule that applies only to this project}}

## Where things are

| Path | What is there |
|---|---|
| `HANDOFF.md` | Current state and the next step |
| `memory/` | Verified facts and decisions that outlive one session |
| `docs/plans/` | Approved plans with "done when" checks |
| `docs/reviews/` | Cross-review reports |
| `docs/session-log.md` | One line per past session, generated from git |
