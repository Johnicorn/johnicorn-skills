---
id: L5
title: "Every number carries its provenance"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L5 · Every number carries its provenance

> **Law.** Every number is labelled measured, calculated, carried over or estimated. It also says when, where and in what configuration it came from, and what exactly it counts (definition, unit, window). A number that a decision depends on is measured in the same session, and when you write it in text, you copy it from script output, not from memory.

## Why
A calculated number looks the same as a measured one. An estimate that nobody labelled turns into a "measurement" in the next handoff. A number carried over from an earlier session or from another agent's summary is then trusted as if it were current. Decisions about money, limits and time are then made on guesses.

## How to apply
- Mark each number as measured, calculated, carried over or estimated. An estimate gets a word like "about" and a label; it never looks like a measurement.
- Write down what the number counts: the definition, the unit and the window. Check that a field shows what its name says (who answered, not which step started).
- Write down the configuration and the moment of reading. A reading taken before a system finished is not final.
- Measure a decision number in the same session as the decision, from the source the guard or limit actually uses.
- Take times and durations from a clock command run in the same step, not from a feeling or from file timestamps.
- For before/after comparisons, measure "before" in the same session with the same tool on the old version. Compare totals part by part.
- A number carried over from a handoff, an earlier session or a helper is an assumption until you trace it to the first source.
- Write numbers into reports from script output. Before the script runs, use a placeholder that cannot be mistaken for a value.
- A recalculation with zero mismatches proves the arithmetic, not the meaning. Check the meaning against the raw data too.
- When you catch an overstatement, withdraw only the unsupported part, not everything.

## Cases (anonymized, dated)
- **2026-11-13 · a research tool.** A context-size estimate made from tool output said about 150K. The measured size was 403K, so the estimate was about 2.5 times too low. Long reasoning and repeated browser context counted too. An estimate with no measurement is a guess.
- **2026-11-15 · a client design project.** A post size read from a photo came out at 92 cm. The operator's own measurement was 79 cm. The pixel coordinates had come from an image remembered earlier; with the grid image in view the reading was 78.8 cm. A remembered number is a guess.
- **2026-11-15 · a data product.** A parallelism saving was calculated from per-stage medians and came out at about 6 s. The measurement gave 1 to 3.7 s. The max of medians is not the median of maxes, so until measured, such a figure is only an upper bound.
- **2026-11-17 · an unattended agent run.** A log entry gave a work window of 22:10 to 23:40. The real duration was about 25 minutes. The time had been written from feel, not from a clock command run in that step.

## Related
- [L1 · A check proves only what it can catch](check-can-fail.md)
- [L4 · Suspect the tool first](suspect-the-tool-first.md)
- [L6 · A hypothesis is not a law](hypothesis-is-not-law.md)
- [L11 · Paid calls](paid-calls.md)
