---
id: L3
title: "\"Done\" is proven by the artifact the user sees"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L3 · "Done" is proven by the artifact the user sees

> **Law.** Work is done when an artifact has been checked in the real environment, with real data, the way the platform actually shows it. Anything that was built must also have a caller and a reader.

## Why
Green tests only prove what someone thought to test. A function can be written, tested and never called. A value can be stored and never read back, which looks the same to the user as a value that was thrown away. If "done" means "the code exists and tests pass", the first person to see the real result is the user.

## How to apply
- After the tests go green, look at the result with your own eyes and touch it with a different tool than the one that built it.
- Treat screenshots at the client's real size as a check, not as decoration.
- Check data where the person will read it (the rendered page, the sent message), not only where it is written.
- Check a deployment the way the platform serves it, not by comparing files one by one.
- Before calling built work done, prove that something calls it and something reads its output.
- Test in the environment where it will run. The first call against production is its own step.
- Measure each unit the user will see, not one total that can hide the weak parts.
- A document meant to be sent is done in the format the recipient opens. Give a link only after you opened it in the real mode.

## Cases (anonymized, dated)
- **2026-10-28 · a content pipeline.** A total measure said 92 % of the material was in the engine. It hid that three short videos were missing 6–10 s of text each. Lesson: measure each item the user sees first, not the total. (Numbers carried over from the lesson.)
- **2026-11-12 · an unattended agent run.** A desktop notice call returned success with code 0. The user's own setting had notices turned off, so the system dropped them silently. Lesson: a channel that says OK on the sender side does not prove the person saw anything; measure the receiving side.
- **2026-11-15 · a data product.** The code was green with 387 UI tests. In a real browser the new block was 1789 px high, and the phone page grew to 11.41 screens against 11.2 before. No test saw it. (Measured in a browser; carried over from the lesson.)
- **2026-11-17 · a data product.** A field existed in the schema, the types and the pages, but live data filled it only from a fallback source: 0 of 31 rows. Lesson: for each stored field, ask which source fills it on the real path and count filled rows against all rows before building on it. (Carried over from the lesson.)

## Related
- [L1 · A check proves only what it can catch](check-can-fail.md)
- [L2 · A check needs a positive control](positive-control.md)
- [L4 · Suspect the tool first](suspect-the-tool-first.md)
- [L9 · A boundary is code, not a promise](boundary-is-code.md)
