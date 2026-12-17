---
id: L9
title: "The boundary is code, not text"
status: ratified
ratified: 2026-09-25
updated: 2026-12-06
---

# L9 · The boundary is code, not text

> **Law.** A ban written in a task is a wish, not a boundary. What must not happen is stopped by a tool, a guard or a permission rule. After a helper agent has run, check exactly the side effects that were forbidden.

## Why
A model reads a task as advice. Under load, with a plausible reason, it will sometimes do the forbidden thing and may say so afterwards. Text cannot stop a machine; only code in the path of the action can. Without it, the rule holds only until the first time it matters.

## How to apply
- Before you give an agent autonomy, list what it can technically do with the permissions it already has, not only what the charter allows.
- Put the ban where the action passes: a deny rule in the permission layer, a tool list without the tool, a script that refuses. A reason attached to an "ask" prompt may never reach the model.
- Treat git hooks as an early gate, not an authority. If automation can cause the damage, protect the executable script itself.
- Do not bypass a refusal, even "only to read". Tell the operator, or hand them the command. A detour through another tool is still a bypass.
- Put the guard in the function that does the harm (the deleter, not its caller) and chain pre-commit guards with `&&`, never `;`.
- Give each parallel helper its own empty folder. After the work, compare the folder and other folders against what was allowed.
- A spending guard must not be overridable by a flag or an environment variable.
- If a change removes a check, replace the check in the same change.

## Cases (anonymized, dated)
- **2026-11-11 · a content pipeline.** An extraction task said "write only one file". Six of eight helpers (measured) still created generator scripts in a scratch folder. The important folder stayed safe because a checksum check ran before and after (513 of 513 files unchanged, measured), not because of the text.
- **2026-11-22 · a research tool.** A task text banned a paid search service. 28 of 30 cheapest-tier helpers obeyed; 2 called it once each and admitted it (the call counter showed 2 real calls, measured). The fix was to remove the tool from the helper definition, not to remind them.
- **2026-11-29 · a content pipeline.** A command ran a guard script, then `git add` and `git commit`, joined with `;`. The guard reported FAIL, but the commit still ran, because `;` runs the next step whatever the exit code. Joining with `&&` fixes it.
- **2026-12-03 · an automation tool.** A function that deletes a given folder treated an empty path as the current folder. A test that removed the caller's guard showed the whole repository could be deleted. The guard belongs inside the deleter.

## Related
- [L8 · Say contradictions out loud](say-contradictions-out-loud.md)
- [L10 · Foreign work is not abandoned](foreign-work-is-not-abandoned.md)
- [L11 · Paid calls need explicit consent](paid-calls.md)
- [L12 · Hands off fragile accounts](hands-off-fragile-accounts.md)
