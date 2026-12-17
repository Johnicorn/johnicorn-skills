---
id: L7
title: "Fix the class, not the instance"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L7 · Fix the class, not the instance

> **Law.** After a fix, search for its shape everywhere (a claim, a number, a switch, a principle) and trace every consumer. A lesson learned without that search is a promise, not a protection.

## Why
A fix in one file leaves the same defect in its neighbours. A number corrected in one place contradicts a copy in another. A retracted verdict lives on in everything derived from it. Audits and reviewers return samples, not rules, so fixing only the sample leaves the class open.

## How to apply
- Search by the claim, not by the wording. Grep the same statement in other words, not only the phrase you changed.
- Before you change a field, a key, a number or the meaning of "same", find every reader: writers, checkers, live pages, caches, derived indexes, test seeds, old artefacts.
- When a spec states a number or claim, name all the places it lives. Add an acceptance search that the executor runs.
- When a function gains an argument or a default changes, grep the tests that stub it, quote its text or were written from its old output.
- When you remove, move or rename something, grep its name across automation, texts (all languages), CSS and images. "The page works without it" is not "nobody needs it".
- Turn an audit finding into a test that asserts the rule, not only the case. That closes the class, including what the audit missed.
- Treat a human's note about one picture or one question as a note about the cause for all of them. Say so as an assumption.
- When you retract a verdict or an index, trace its derived consumers too.

## Cases (anonymized, dated)
- **2026-11-12 · an outreach pipeline.** A warning "removed from research but still scheduled" was added to one "do not send" list. The same shape was not carried to the other such lists. A scheduled message to such a recipient stayed without warning. An independent checker found it; 37 tests did not.
- **2026-11-13 · a content pipeline.** One script ran over all of a user's analyses and showed that the problem touched every lesson, not just the one reported. A class check is cheap.
- **2026-11-13 · a client website.** A test held a deliberate copy of generator logic. It broke a second time for the same reason (first on 2026-09-08, again on 2026-11-13). Searching for tests that recompute the generator output, before the full run, saves a 40-minute cycle (carried over from the source note).
- **2026-11-19 · a client website.** An external model read the site language by language. A missing sentence turned out to be absent in all 8 languages; the model had noticed it in five. A free mechanical check across every language file found more than the model did.

## Related
- [L1 · A check proves only what it can catch](check-can-fail.md)
- [L2 · Run a positive control](positive-control.md)
- [L5 · Every number carries its provenance](numbers-carry-provenance.md)
- [L6 · A hypothesis is not a law](hypothesis-is-not-law.md)
