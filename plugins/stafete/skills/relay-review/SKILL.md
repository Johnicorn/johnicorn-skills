---
name: relay-review
description: Cross-review — one agent checks another agent's work (e.g. Claude Code checks what Antigravity/Gemini did, or the other way round) against the claims in HANDOFF.md and the plan's "done when" checks. Re-runs the checks, gives a verdict per claim, fixes nothing, and writes a report to docs/reviews/. Use when the human says "review the previous agent's work", "cross-review", "check that this really works", "review", or when HANDOFF says REVIEW - not done.
---

# Cross-review

The reviewer looks for a reason to reject the work, not to approve it. A different model sees
different mistakes, so the review is worth most when it is done in a different tool from the one
that wrote the code. Meeting the spec does not mean free of bugs.

## Steps

1. **Scope.** The work under review runs from the HANDOFF field "Session started at" to the last
   commit that changed HANDOFF, which is normally `HEAD`. If there are uncommitted changes, stop and ask:
   only committed work is reviewed. Changes in `memory/` stay in scope on purpose.
   - commits: `git log --oneline <start>..HEAD`
   - code without the handoff files: `git diff --stat <start>..HEAD -- . ":(exclude)HANDOFF.md" ":(exclude)docs"`
2. **Claims.** List every item under "Done and verified" and, if HANDOFF names a plan, every "done
   when" check of that plan. With no plan, the claims come from HANDOFF only; say so in the report.
3. **Check each one.** Re-run the stated check yourself (command, test, opening the page). Verdict:
   - **confirmed** — you saw the result yourself; give the command and its output;
   - **refuted** — the result differs; say how;
   - **unverifiable** — it cannot be repeated (say why). That is a valid verdict; do not guess.
4. **Also look for what nobody claimed:**
   - files changed outside the plan or the scope HANDOFF describes;
   - deleted or weakened tests, disabled checks, `TODO`s, hand-written "expected" values;
   - keys, `.env` files, personal data in the diff;
   - a check that passes even when the feature is broken (a negative test needs a positive twin).
5. **Fix nothing.** Record what you found; fixing is the next session's work with its own plan.
   Exception: the human explicitly asks you to fix it now.
6. **Report** in `docs/reviews/<YYYY-MM-DD>-<tool>.md`:

   ```
   # Cross-review · <date> · <your tool and model>
   Reviewed: <hash>..<hash> (<N> commits) · Plan: <path or "none — claims from HANDOFF only">
   | # | Claim | Verdict | Evidence |
   |---|---|---|---|
   ## Found outside the claims
   ## What this review does not cover
   ## Recommendation: accept / accept with fixes / reject
   ```
7. **Hand off** with the `relay-handoff` skill and commit the report **in the same** commit as HANDOFF:
   - "Session started at": as in any handoff, `git log -1 --format=%h -- HANDOFF.md` before this commit;
   - "Done and verified": the cross-review, with the count of verdicts and the report path;
   - carry over the open items of the previous block;
   - **REVIEW:** the verdict and the report path; **NEXT:** the fixes needed (or the next plan step
     if everything was confirmed).

**Done when:** every claim has a verdict with evidence, the report is committed, and the HANDOFF
REVIEW line points to it.
