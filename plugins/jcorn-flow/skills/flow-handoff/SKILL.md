---
name: flow-handoff
description: End-of-session handoff of the jcorn-flow method, for a project that another agent in another tool may continue (Claude Code ↔ Antigravity). Records lessons, replaces HANDOFF.md with one new block, carries over open items, refreshes the session log from git, runs the handoff guard and commits. Use at the end of every session and before switching tools, when the human says "hand off", "wrap up", "we're done", "write the HANDOFF", "switching to Antigravity/Claude", or when the conversation has grown long.
---

# Session handoff

The next reader may be a different model in a different tool that cannot see this conversation. All
it has is the repository files and git. Write so that it can continue without guessing.

## Steps

1. **Stop.** Finish or pause the current step; do not start a new one. Commit finished work as a phase.
2. **Collect facts** (not from memory):
   - start point: `git log -1 --format=%h -- HANDOFF.md` (the last commit that changed HANDOFF; in a
     project's first session, the setup commit);
   - `git status --short`, `git log --oneline <start>..HEAD`, `git diff --stat <start>`;
   - if HANDOFF will say tests or checks pass, run them **now**, after the last change.
3. **Lessons.** If the session taught something and the map's "Lessons vault" is not `none`, record it
   with the `flow-lessons` skill (mode "record") and keep the file name for the **LESSONS** line.
   Otherwise that line says "none".
4. **Lasting facts.** A fact or a human decision that will matter several sessions from now →
   `memory/` with its source `[date · source]`. Only confirmed or verified facts; guesses stay out.
5. **Plan.** If the human approved a plan in this session, it must be in a file in `docs/plans/`.
6. **Read the old block** and list the items that are still open. Carry them over, or they are lost.
7. **Replace the block.** Rewrite `HANDOFF.md` from the template. The file keeps exactly one `## `
   heading. Never append history.
   - **Session started at:** the hash from step 2.
   - **Done and verified:** only what was done and checked, with the check (command → result).
   - **Not done or not verified:** everything else. Write unchecked behaviour as an intention or a
     guess, never as a fact.
   - **Decisions and facts:** who decided, when, short quote. If you decided it yourself, write
     "agent decision" and the reason; never invent a quote.
   - **Open or blocked:** the exact command and what refused it (not "X does not work").
   - **NEXT:** numbered, checkable steps. **NEXT TOOL:** which tool and why.
     **REVIEW:** "not done" if this session changed code and nobody else has checked it yet.
     **LESSONS:** vault file name or "none".
   - Take dates from `git log` or `date`, not from your head. No keys, passwords or tokens.
8. **Session log.** Run `git log --format="| %ad | %h | %s |" --date=short -- HANDOFF.md` and replace
   the table rows in `docs/session-log.md` with its output (under the header, newest first). The log
   lists **replaced** blocks; this session's block appears in it when the next session replaces it.
9. **Guard.** `python tools/handoff_guard.py HANDOFF.md --field-regex "NEXT:"` (Windows: `py` if
   `python` does not answer). If it fails, fix HANDOFF, not the guard. Without Python, check by hand:
   exactly one `## ` heading, ≤150 lines, a `**NEXT:**` line, `ARCHIVE SENTINEL` as the last line.
10. **Commit.** Check `git status` and add only your own files (`git add <files>`, not `git add -A`
    if you see someone else's). Make sure no key files are staged. Message: `handoff: <topic>`.
    Push only when asked.
11. **Roadmap.** If `ROADMAP.md` exists: update the finished stage's row (`✓ DD.MM. · <hash>`, plus a
    short qualifier when true, e.g. "not deployed") in the same commit, and show the whole table
    `# · Date · Stage · Status` to the human.
12. **Tell the human** in 3 lines: what was done, what is next and in which tool, and the phrase for
    the next session: "Read HANDOFF.md and do NEXT (1)." With a roadmap, always offer a **fresh**
    session for the next stage ("read HANDOFF.md, do roadmap stage N") — never a copy of this one.

**Done when:** the guard prints OK, the commit is made, and `git status` is clean (or the human has
been told what stayed uncommitted and why).
