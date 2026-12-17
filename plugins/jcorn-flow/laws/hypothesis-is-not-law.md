---
id: L6
title: "A hypothesis is not a law"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L6 · A hypothesis is not a law

> **Law.** Until there has been an observation that could have refuted a claim, it is a guess, and it must be written as a guess. The cheapest live probe settles more than reasoning does.

## Why
A claim that "fits the data" feels like a fact. If another explanation fits equally well, nothing has been shown. A sample that records only successes cannot contain a counter-example. A guess written in the grammar of facts travels from note to note, and later work is built on it.

## How to apply
- Ask what observation would disprove the claim. If there is none, call it a guess.
- State the prediction or number that must match before you measure, not after.
- Run a variant with the suspected cause removed, and use a check that can fail.
- Before a long job, a plan or a promise of "cheap", run one small probe on real data.
- Probe an outside system instead of reading its docs: one unit, with a control.
- A feature shared by all failures is only a candidate until you count it among the successes.
- A name (of a code, a column, an error class) is not a definition. Measure what it means in the data.
- Quote only from the source line. A summary is a pointer to the source, not the source.

## Cases (anonymized, dated)
- **2026-11-13 · a data product.** A code comment claimed a live stream keeps the work alive after the client leaves. On the platform the client connection dropped 9,2 s after start, the outcome was "canceled", the database row stayed "running" and the model was never called. Three free reads settled it; guesses about balance and CPU limits had not. (Measured.)
- **2026-11-18 · a content pipeline.** Candidates were chosen by a word in the name. Of 50 left for review, 24 dropped after the pages were actually read, and 9 of those were a different industry. The filters came from reading the kept rows, not from tests. (Carried over from the lesson.)
- **2026-11-18 · a bulk file-copy job.** A mark shared by every failed file looked like the cause. Counting showed 11 852 other files with the same mark had copied without problems. (Counted in the lesson.)
- **2026-11-22 · a modelling job from photos.** Reading positions from photos gave ±11–29 mm, but the parallax error was about ±100 mm. The result fits the model and fits the other hypothesis equally, so it was recorded as "consistent within about ±100 mm", not "confirmed". (Carried over from the lesson.)

## Related
- [L1 · A check proves only what it can catch](check-can-fail.md)
- [L2 · A check needs a positive control](positive-control.md)
- [L5 · Numbers carry their provenance](numbers-carry-provenance.md)
- [L8 · Say contradictions out loud](say-contradictions-out-loud.md)
