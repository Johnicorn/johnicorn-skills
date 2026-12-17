---
name: flow-grill
description: The "grill" of the jcorn-flow method — a structured interview of the human before a big, irreversible, paid or client-facing OK. Prepares a thesis and a decision register, asks only about what is still open, one recommendation per question, up to four independent questions per window, records the substance of each decision, and writes the register to a file. Use when the human says "grill me", "interview me", "ask me everything before you start", or when flow-plan recommends a grill.
---

# Grill

A wrong decision caught in an interview costs one question; caught after the build, it costs the
build. The grill turns the human's intent into a written decision register before the OK. Background:
`~/.jcorn-flow/laws/field-notes.md`, section "Interviewing the human".

## 1. Prepare (before the first question)

- **Read first.** Check every claim about the product in the code, files or docs. A question that the
  code can answer is not asked; the fact from the code opens the question instead.
- **Thesis.** Write a short thesis: what you understood the goal to be, the options you see, with
  measured numbers where they exist. Your reading of the purpose is a hypothesis — the first question
  may test it. Rebuilding an existing tool: the first question challenges the method itself.
- **Decision register** — `docs/plans/<YYYY-MM-DD>-<topic>-decisions.md`: one row per open decision
  (`# · question · options · recommendation · decision · human's words · date`). Already decided items
  are marked decided, with their source; you ask only about the open ones.

## 2. Ask

- **Each question carries your recommendation** and the consequence that justifies it — not a
  paraphrase of what the human said. Keep apart, in the question: the live state, another agent's
  recommendation (as a quotation), and yours.
- **Up to four independent questions in one window;** questions that depend on an earlier answer go
  one at a time, after it.
- **Plain words** (method section 2): what is at stake, what you need, your recommendation. Explain a
  new concept before asking for a decision about it.
- **"Not known" is a full option.** Leave room for a free answer next to the buttons and read it
  carefully. For "turn on / show X", say first whether it is a switch or a build.
- **Spatial questions as a picture** with numbered marks; ask for a screenshot of anything you cannot
  reproduce.
- **Lists:** ask the principle first, then the rows. In a long list, each recommendation is the default
  and the human marks only the exceptions.

## 3. Record

- Record the **substance** of the chosen option, not the button label. The human's own words go in
  their own column, literally; your reading goes next to them, marked as yours.
- **Silence is not agreement.** If an answer covers part of a question, collect your interpretations of
  the rest into one confirmation question.
- A choice against your recommendation is a decision: record it, and add a checkpoint with a way back.
- After combining several decisions, run one more round on the seams between them.

## 4. Close

- The register has no open rows (or the open ones are named as "waiting for …").
- The plan (`flow-plan`) is updated to the decisions; then ask for the OK on that plan.
- Commit the register with the plan.

**Done when:** every open decision has a recorded answer with the human's words, the plan reflects the
register, and both are committed.
