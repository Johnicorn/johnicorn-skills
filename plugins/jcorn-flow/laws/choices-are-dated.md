---
id: L15
title: "Tool and model choices are dated, not laws"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L15 · Tool and model choices are dated, not laws

> **Law.** The choice of tool or model (images, video, cross-check, LLM API) is a dated state, not a law. Take the current choice from a dated list and review the list on a schedule. The principles stay; the model changes.

## Why
Generative models change fast. If a rule names one model as the canon, it goes stale and then contradicts the practice that replaced it. Costs and limits also move: a setting that saved money last month can burn it this month. Naming a method as canon is the mistake.

## How to apply
- Keep one short list of current choices, each with a date and an owner decision. Rules point to the list, not to a product name.
- Write the next review date on the list. Review it on that date.
- When reviewing, compare each row with the project's own current document (charter, script), not only with the date. If projects differ, list both with sources and let the owner decide.
- Measure a new "saving" on the first real task before you call it one. Price per token is not price per task.
- Keep the stable parts as principles: the route, the spend gate, the cross-check habit.
- Mark old choices as history. Do not delete them.
- Record the setting that works, with its numbers, so the next run does not repeat the trial.
- Check each helper tier on its real job: a cheap helper may suit checking against a given URL but not open-ended search.
- Give each cost or time figure on the list its date and whether it was measured or estimated.
- When a list row and a rule disagree, say so and fix the rule to point at the list.

## Cases (anonymized, dated)
- **2026-11-17 · a research tool.** An image-to-image run with a newer image model at 2K, 4:5 aspect, high quality, measured 2048 x 2560 pixels, about 20 credits (about $0.10) per image, and 104 to 147 seconds. The vendor shows no per-image price, only per token, so the cost had to be measured (measured).
- **2026-11-19 · a research tool.** For a long input (about 87 thousand tokens of code), a cross-check model on high thinking used 59,531 thinking tokens and left about 6,000 for the answer. It stopped at the output limit, cost $0.332 and took 572 s. On low it took 28 to 68 s and $0.08 to $0.09 (measured). The list now says: low for long inputs, high only for short tasks.
- **2026-11-25 · a research tool.** A batch run of 16 of 16 calls finished in 4 minutes for $3.12. The streaming estimate had been $6.2 to $6.6 (measured against estimated).
- **2026-12-06 · the author's global rules.** One rule named a single image model as the only one, and another relied on an external review assistant that was no longer available. The fix was to point the rules at the dated list. Review the same day kept the current image model and treated the newer one only as a dated comparison.

## Related
- [L5 · Numbers carry provenance](numbers-carry-provenance.md)
- [L6 · A hypothesis is not a law](hypothesis-is-not-law.md)
- [L11 · Paid calls need a named, approved amount](paid-calls.md)
- [L8 · Say contradictions and compromises out loud](say-contradictions-out-loud.md)
