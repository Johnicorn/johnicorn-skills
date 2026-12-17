---
id: L10
title: "Someone else's uncommitted work is not abandoned"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L10 · Someone else's uncommitted work is not abandoned

> **Law.** If the repo holds changes the handoff does not describe, or another session works in it, ask before you continue. Commit only your own paths and leave other sessions' handoff alone.

## Why
Several sessions often work in one repo at the same time. Changes you did not make look like leftovers, but they may be live work. If you take them, overwrite them or ship them, you destroy or publish work that was not yours. A green test on your copy says nothing about what ended up in the shared state.

## How to apply
- At the start, read the handoff and the git log. If there are uncommitted changes the handoff does not explain, or a recent session in the same folder, stop and ask what was found and where to continue.
- Commit only your own paths. Build your change for a shared file from HEAD plus your edit, not from the working copy.
- Keep nothing in the staging area between commits. Right before the commit, check what is staged.
- A handoff belongs to a project, not to a repo. In a shared handoff, replace only your own block.
- Before you edit a module you think is yours, check its history and search for its name in other scripts. If a caller is a production path, only add to it and run the caller's tests.
- Before you run another project's tool, check what it writes and who watches it. Before you write into another project's folder, read its tests and handoff.
- Ship from a clean copy of the committed state. Before you ship, check which version is live, and check again afterwards.
- Before you ask about a foreign change, find which way it points: search the history for both the old and the new text.
- Automation never commits "everything unknown".

## Cases (anonymized, dated)
- **2026-11-12 · a shared repo.** A file was moved with a command that also staged the move. Another session then ran a commit with no paths and took everything staged, including this work. Staging now happens only at commit time, with explicit paths.
- **2026-11-24 · an unattended agent run.** After an interrupted session, a supervisor script committed all "unknown" files. That included the author's old audio files and stop-point files. A clean run would have moved them to quarantine.
- **2026-12-05 · a data product.** A deployment was overwritten two minutes later by another session that built from an older base. Tests and a live check were green, but they checked the first version, not the one that stayed live. The fix is to ship from a clean copy of HEAD, list deployments first, and check five minutes later which version is live.
- **2026-12-05 · a client website.** Two sessions asked the operator about a "foreign" change in the working tree. A history search for the old and new text took 10 seconds. It showed the text was from an older state that a later commit had replaced on purpose.

## Related
- [L3 · Done means an artifact](done-means-artifact.md)
- [L8 · Say contradictions out loud](say-contradictions-out-loud.md)
- [L9 · The boundary is code](boundary-is-code.md)
- [L12 · Hands off fragile accounts](hands-off-fragile-accounts.md)
