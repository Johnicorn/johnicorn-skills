---
id: L4
title: "A tool's result is first a claim about the tool"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L4 · A tool's result is first a claim about the tool

> **Law.** Re-measure a surprising number, a "defect" or a red test with an independent instrument, on an unchanged copy, in the environment where it will really run. Check which process sees what. Only then fix the object.

## Why
Instruments have their own bugs: animation, hidden windows, stale caches, memory limits, different encodings. If you trust the first reading, you fix an object that is not broken and the real defect, in the tool, stays. A message that says "failed" or "OK" is also a claim; the proof is its content.

## How to apply
- Repeat a red test on an unchanged copy (for example an archive of HEAD) and in the consumer's environment. Same result means the environment, not your change.
- Run a new measuring tool first on known-good and known-bad samples. If its first run fails, suspect the tool.
- Run the tool twice on unchanged code and compare. A difference smaller than the noise is not a difference. Use the same scale and unit on both sides of a comparison.
- Treat uniform results (every row fails the same way, one number for four views, a value exactly on the limit) as a sign of the instrument's assumptions.
- When two instruments disagree, look for the variable that explains the offset, or use a third instrument, before you touch the object.
- A helper's or external model's "not in the source", "could not read" or "critical" is a claim about what it saw. Give it the full files, or try a second reader. Agreement of two models is not proof either.
- Measure a reported or unrepeatable defect somewhere independent first (a public page, an API), with the same client and context.
- Check the load of the machine (free memory, process count, timeouts) before you blame the code or the user.

## Cases (anonymized, dated)
- **2026-08-22 · a client web app.** A browser-automation audit tool (71 checks, measured) gave 9 FAILs on its first run. Checking each against the code showed that several of them were noise in the tool itself, not problems in the app (a time-zone conversion, a measurement taken before a 180 ms transition ended, a pattern that could not tell a local variable from an action). A green and a red table are equally untrustworthy until checked both ways.
- **2026-09-16 · a personal website.** A headless measurement said a tab bar jumped 500 to 1200 px after a click (measured). The page used smooth scrolling and the "before" value was read in the middle of the animation. With instant scrolling the jump was 0 px; the real shifts were elsewhere, 5 to 140 px (measured).
- **2026-11-17 · an unattended agent run.** A full test run reported 109 errors (measured). The cause was that a process could not start with about 1 to 3 GB of free memory. A re-run showed 0 errors. It was environment noise, not code.

## Related
- [L1 · A check proves only what it can catch](check-can-fail.md)
- [L2 · "Nothing found" needs a positive control](positive-control.md)
- [L6 · A hypothesis is not a law](hypothesis-is-not-law.md)
- [L7 · Fix the class, not the instance](fix-the-class.md)
