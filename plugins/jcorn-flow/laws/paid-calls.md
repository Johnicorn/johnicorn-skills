---
id: L11
title: "Paid calls: a free trial first, then measure what was actually charged"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L11 · Paid calls: a free trial first, then measure what was actually charged

> **Law.** Before a paid API call: read the docs, check the input schema and run a free ($0) trial. After the call: compare what was actually charged with what was expected. Measure your own spend from the call's own response and your own ledger. On a shared account the balance difference is only a cross-check.

## Why
A paid call that fails still costs money. A vendor can accept a parameter and silently ignore it, a thinking model can spend its whole output limit before it answers, and a price page can show the cheapest sub-service. Without a free trial and a measured result, the first real bill is the first test.

## How to apply
- Read the docs for time and size numbers, hidden timeouts and per-operation limits, not only field names.
- Run a $0 or one-unit trial with the exact fields you will send, and a control where the suspect factor is removed.
- Prove the guard and the dry-run in code: a fake network call that throws on any other request must show nothing is sent.
- Compute the worst case from the model's output maximum and the whole fallback chain, not from the request size.
- Write the paid response to a file before any processing, and write the script output to a file on the first run.
- After the call, read the balance before and after, including in the failure branch. Tell a service error from money taken.
- Take your own spend from the per-task response and the ledger. Keep the balance difference next to it and say any mismatch out loud.
- Keep prices in one dated table, and use the price of the exact operation, not "from X".

## Cases (anonymized, dated)
- **2026-11-17 · a shared paid account.** Balance before minus balance after showed about 77 credits (about $0.39) that the author's own tasks did not report. Another consumer shared the account. Lesson: measure your own spend per task; use the balance difference as a check only. (Carried over from the lesson.)
- **2026-11-20 · a content pipeline.** A check on one page with already-known numbers cost at most $0.006 and held back a batch of about $2.50, because the run status said "succeeded" while the data fields held an error. (Carried over; the batch price is the lesson's own estimate.)
- **2026-12-02 · a web product.** Lowering an output limit from 900 to 600 to fit the approved amount cut 5 of 9 answers and still cost $0.0824. Lesson: lower a limit only to the measured maximum plus a margin, never below it. (Measured.)
- **2026-12-02 · a paid model API in a content pipeline.** The vendor's batch price for input doubled from 1 to 2 USD per million tokens from 1 December. The scripts kept the old constant, so the ledger was 2x too low. The fix is one dated price table that the guard checks. (Carried over from the lesson.)

## Related
- [L1 · A check proves only what it can catch](check-can-fail.md)
- [L6 · A hypothesis is not a law](hypothesis-is-not-law.md)
- [L5 · Numbers carry their provenance](numbers-carry-provenance.md)
- [L9 · A boundary is code, not a promise](boundary-is-code.md)
