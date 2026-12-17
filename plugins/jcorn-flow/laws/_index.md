# Core laws — index

> The author's ratified laws (2026-09-25, extended 2026-11-12 and 2026-12-06). One line per law; the
> page holds why, how to apply, and dated anonymized cases. The cap is 20 laws: sharp rules work, long
> lists are ignored. Domain rules: [field-notes.md](field-notes.md). Path rules:
> `skills/flow-setup/templates/rules/`.

1. **[A check proves only what it can catch.](check-can-fail.md)** Before you trust green, show that the bad input (a planted defect, the old version) really is bad and that the check fails because of it — and say what it does not cover.
2. **[“Nothing found” needs a positive control.](positive-control.md)** An empty result, a zero, a non-200 or “does not exist” becomes a fact only after a control that had to hit, in the same tool and session, on the same kind of object and in the searched form.
3. **[“Done” is proven by the artifact the user sees.](done-means-artifact.md)** In the real environment, with real data, as the platform shows it — and what was built must have a caller and a reader.
4. **[A tool’s result is first a claim about the tool.](suspect-the-tool-first.md)** Re-measure a surprising result, a “defect” or a red test with an independent instrument, on an unchanged copy, in the environment where it will really run; check which process sees what — only then fix the object.
5. **[Every number carries its provenance.](numbers-carry-provenance.md)** Measured, calculated, carried over or estimated — when, where, in which configuration, and what exactly it counts. A number a decision depends on is measured in the same session and written from the script’s output, not from memory.
6. **[A hypothesis is not a law.](hypothesis-is-not-law.md)** Until an observation could have refuted it, it is a guess and is written as one; the cheapest live probe settles more than reasoning.
7. **[Fix the class, not the instance.](fix-the-class.md)** After a fix, search for its form everywhere (claim, number, lever, principle) and trace every consumer; a lesson without that search is a promise, not a defence.
8. **[Say contradictions and compromises out loud.](say-contradictions-out-loud.md)** If two rules disagree or the work departs from what was said, say so in the same message and name the source to fix; when a rule changes, search every layer that repeats it the same day.
9. **[The boundary is code, not text.](boundary-is-code.md)** A prohibition in a task is a wish; what must not happen is stopped by a tool. After a helper, check directly for the side effects you prohibited.
10. **[Someone else’s uncommitted work is not abandoned.](foreign-work-is-not-abandoned.md)** Changes HANDOFF does not describe, or another session in the repo → ask before you continue; commit only your own paths.
11. **[Paid calls: a free trial first, then measure what was charged.](paid-calls.md)** Docs, input schema and a $0 trial before; after, the actual charge against the expected one — from the call’s own response and your ledger.
12. **[Do not touch accounts you cannot afford to lose.](hands-off-fragile-accounts.md)** No cookies, sessions or logins of such accounts — only through an intermediary service that does the interaction itself.
13. **[A design system is a springboard, not the result.](design-system-is-a-springboard.md)** The basics stay fixed; each page gets 2–3 distinct directions with the system’s expressive elements, chosen with the human.
14. **[A heavy project gets a roadmap of planned sessions.](roadmap-for-heavy-projects.md)** One session = one logical task with its own “done when”, so it could run unattended; small work gets none.
15. **[Tool and model choices are dated, not laws.](choices-are-dated.md)** Take the current choice from the dated list and review it periodically; the principles stay, the model changes.
