---
id: L2
title: "\"Nothing found\" needs a positive control"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L2 · "Nothing found" needs a positive control

> **Law.** An empty result, a zero, a "not 200" or a "does not exist" becomes a fact only after a control that must hit. The control runs in the same tool and the same session, on the same kind of object, in the same form as the real search.

## Why
"Not found" is a claim about the search, not about the world. A tool can be blind, truncated, pointed at the wrong place or silent about its own errors, and it will still return nothing. Without a control that is known to exist, a broken search is written down as a fact, and the cost shows up later (for example, a "missing" item that was never missing, found just before publishing).

## How to apply
- Put control words or control items in every probe: one common, one known to work from another context. Zero results without them is not data.
- Make the control hit the same class of object, through the same connection, with the same key and the same form as the real search. Take the key and form from the live artifact, do not guess them.
- Give each set, field, row and visible zone its own control. One shared hit hides blind spots.
- Before you believe a zero, check that the tool could have reported an error, that its list is complete, and that the step you test actually ran. Empty, cut-off or parser-made output means "unknown".
- Define a negative claim together with the forms the thing can take (escaped, nested, rendered late, in an ignored file), and count where the hits fall before you conclude.
- Judge system state by a positive list of statuses. "Anything that is not 200" is not a state.
- A status code or a documented filter is not proof of content. Compare the final address, title or file mark with a control whose answer is known.
- After a couple of places, say only "where I looked and what I did not find". The bar for "does not exist" is higher than for "exists".

## Cases (anonymized, dated)
- **2026-09-29 · a content pipeline.** Before the first upload of a project, a scan of the full history for secrets found nothing. Its positive control had hit 36 times (measured), but in a different format from the one that mattered. An independent scanner then found an unquoted key assignment in an old planning document (the key was old). The control must match the searched form, and "zero findings" for secrets needs two independent scanners.
- **2026-11-12 · a backup restore test.** A directory walk returned 0 files without any error, because errors were swallowed by default. With error reporting on, the real problem showed at once; with a correct path it listed 1871 files (measured). In the same session a copy log showed 0 matches, but it listed only the first 50 of 5662 skipped files (measured). Both zeros were "unknown".
- **2026-10-18 · a research tool.** A plain page fetcher returned empty pages for sites that build their content in the browser, and helper agents wrote "not found". A real browser opened the same pages in full. One "empty" page was a parked domain, which only the browser showed. An empty fetch is a claim about the fetcher.
- **2026-11-01 · a research tool.** The author told the operator that a certain estate had no answer page, without looking in the neighbouring folder. It held about 96 sources and 227 facts (carried over, approximate). The claim was corrected in the next message.

## Related
- [L1 · A check proves only what it can catch](check-can-fail.md)
- [L4 · A tool's result is first a claim about the tool](suspect-the-tool-first.md)
- [L6 · A hypothesis is not a law](hypothesis-is-not-law.md)
