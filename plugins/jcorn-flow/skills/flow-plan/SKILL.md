---
name: flow-plan
description: Plan-before-work step of the jcorn-flow method. Picks the light path (one line, no stop) or the full path (work plan, costs, spending routes, done when, if stuck, context budget), decides whether to stop for the human's OK, offers a grill for big work and a roadmap for heavy projects, and saves the approved plan to a file. Use as the first reply to any task, and when the human says "plan this", "what's the plan", "make a plan", "full plan", or when a light task turns paid, irreversible or external mid-work.
---

# Plan before work

The first reply to every task is a plan. A wrong plan caught at step 0 costs nothing. Full text:
`~/.jcorn-flow/METHOD.md`, section 3.

Free, read-only exploration needed to write the plan (reading HANDOFF, probing files) is fine before
the plan. Anything that writes, spends or publishes comes after it.

## 1. Pick the path

**Light path** only if all four hold — otherwise full path; in doubt, full path:
- **trivial** — one clear reading, a few files, nothing for the human to decide;
- **free** — no paid call;
- **reversible** — undoable with git or one command; nothing deleted or overwritten without a copy;
- **internal** — nothing leaves the machine (no deploy, publish, message, account change, nothing a client sees).

Light path reply: `Plan: <what> · $0 · done when <check>` — then do it in the same turn and run the check.
No plan file; HANDOFF's "Plan" field says "light path".

## 2. Full path

Fill `templates/plan.md` (in this skill's folder):
1. **Work plan** — numbered steps with named deliverables.
2. **Costs** — each paid step: route, calls, unit price, total. Free steps say $0.
3. **Spending routes** — which approved script or API each paid step uses (the dated choices file).
4. **Done when** — per deliverable, a check a tool or the `verifier` helper can run. Not "looks good".
5. **If I get stuck** — when you stop (e.g. the same error twice) and what then: write what was tried, ask.
6. **Context budget** — what will be read (files, images, helper reports), an estimate in tokens,
   whether it fits one session (~400k). If not, the split goes into the plan now.

## 3. Stop or go on

- **Stop and wait for an explicit OK** if the plan has a paid, irreversible or external step, or a
  decision that belongs to the human. Ask in plain words: what is at stake, what you need, your
  recommendation with a reason.
- **Otherwise go on** with the plan in the same turn.
- **Big, irreversible, paid or client-facing work:** before the OK, offer a grill (skill `flow-grill`).
  Small work: no grill.
- **Heavy project** (several sessions): ask whether it is one; if yes, propose `ROADMAP.md` stages
  (template in `flow-setup/templates/ROADMAP.md`), each a session with its own "done when".

## 4. After the OK

- Save the approved plan in `docs/plans/<YYYY-MM-DD>-<topic>.md` at once — chat is not storage — and
  name it in HANDOFF's "Plan" field.
- A paid step: the OK covers only the batch it named. A new spend = a new OK.
- Scope changes mid-work, or a light task turns paid, irreversible or external → stop, updated plan,
  a new OK for the difference.

**Done when:** the reply starts with a plan of the right path; a full plan has all six parts with a
checkable "done when" per deliverable; an approved plan exists as a file.
