---
id: L1
title: "A check proves only what it can catch"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L1 · A check proves only what it can catch

> **Law.** Before you trust a green result, prove that the bad input (a planted defect, the old version) really is bad and that the check fails because of it. Then say what the check does not cover.

## Why
A green result fits two stories: the work is clean, or the check is blind. Without a run on known-bad input you cannot tell them apart. Checks that never failed, that report 100% "confirmed", or that print "pass" with no count of items looked at, give comfort and no evidence.

## How to apply
- Run every new gate against a known-bad input first (the old file, a planted defect) and watch it fail. A gate you have never seen fail is not a gate.
- Plant the defect by content, not by position, and show the plant landed (count above zero, checksum before and after differ).
- Make sure the check fails for the expected reason: the assertion you meant, not an import error, a crash or an exit code.
- Pair every negative test with a positive control: a known-clean input that must pass.
- Take the expected value from the original source, not from the same code or measurement that is being checked.
- Make the check print how many things it looked at. Zero looked at is "not checked", not green.
- After any fix, new guard or changed constant, re-run your planted defects and re-read the old tests. A fix can blind an old negative test.
- State what the check cannot see (other widths, other modes, full-size detail) and list the unchecked part first.
- For checks done by a model, include a known false claim in every batch and measure the error per kind of error.
- Test each guard with its own case, and plant defects one at a time. One defect can hide another.
- Check the extremes, not one setting: the narrowest width, the longest value, both sides of a threshold.

## Cases (anonymized, dated)
- **2026-08-22 · a client demo app.** A new data check on the demo content came back clean. Run against the old data file, it failed with exactly eight problems, each named. Only then did the green result mean something (carried over from the source note).
- **2026-08-22 · a client demo app.** An audit script ran 71 checks in 9 groups and reported 9 failures. Review against the code showed that several of the failures were noise from the script itself, such as a date shifted by a time-zone conversion and a measurement taken before a 180 ms transition ended (carried over from the source note).
- **2026-09-02 · a data product.** A model-based verifier returned "supported" on 26/26, 37/37 and 27/27 items in three runs. That is also what a verifier that approves everything would return. The author planted three false statements in a report already measured. All three were caught, with no false alarms on the other 23 units (carried over). The test also exposed a mismatch between the prompt and the code that unit tests could not see.
- **2026-11-27 · a content pipeline.** After a fix, the image was checked only as a reduced preview. The check reported no seams, but it could not see a faded hand that the human saw at full size. In the same run, a wrong strength figure on a product label got past a "good image" approval, until a full-size crop was compared with the source.

## Related
- [L2 · "Nothing found" needs a positive control](positive-control.md)
- [L3 · "Done" means an artifact exists](done-means-artifact.md)
- [L4 · Suspect the tool first](suspect-the-tool-first.md)
- [L7 · Fix the class, not the instance](fix-the-class.md)
