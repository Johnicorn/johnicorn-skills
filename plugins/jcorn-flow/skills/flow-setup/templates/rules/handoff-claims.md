---
paths:
  - "**/HANDOFF*.md"
---
# HANDOFF claims — path rule (jcorn-flow)

- **Write unverified behavior as intent or a guess with a source,** not in the indicative. For the next reader (including the human) it becomes a fact. The worst case: a false claim was told to the operator and broke trust.
- **Write what was done only after the action and its check,** not plans in the past tense.
- **Write an approved plan into a file at once** — chat history is not storage.
- **"All tests green" is dated by the run:** run the tests AFTER the last commit and say so.
- **Record "blocked" with the exact command and the layer that refused it,** not a generalized "X is blocked".
- **HANDOFF and backlog are secondary sources;** the primary source is the data. Numbers from an earlier session get a date and a source. Take an inventory ("everything that is locked") from the code that locks, not from documents.
- **Write times and durations from `date -u` or git log in the same step;** without that, write them as a guess.
- **"X is not here / does not work" is a claim** — record it with the date and the command that showed it; the next session re-measures it rather than rewriting it.
- **Open parked work needs a place the planning session reads** (a stage register or roadmap), not only a HANDOFF block — a parking note disappears.
- HANDOFF is one current block that replaces the previous one.

Background: the laws in the jcorn-flow plugin (`laws/`).
