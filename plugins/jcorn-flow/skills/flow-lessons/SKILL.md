---
name: flow-lessons
description: Lessons loop of the jcorn-flow method through a lessons vault (a folder of markdown files; Obsidian optional) — records a lesson from the session as a draft in the vault inbox (or as an evidence row for an existing rule), and in a separate vault session ratifies drafts into rules together with the human, so they flow back into the rules every agent reads. Three modes - "set up vault", "record", "ratify". Use at the end of a session when there was an error, a correction or a surprise, and when the human says "record a lesson", "lesson learned", "ratify lessons", "set up the lessons vault".
---

# Lessons loop

A mistake that is not written down repeats in the next session, in either tool. The loop is:
session → draft → human ratification → rule → the rules every agent reads. Agents **record**
lessons; **only the human** approves rules.

The vault path is in the global rules map (the line "Lessons vault"). If it says `none`, the loop is
off: do nothing and say so. If the line is missing, ask the human once and suggest adding it to the
map. The vault is a plain folder of markdown files; agents write the files directly. Obsidian is a
convenient viewer (search, `[[links]]`), not a requirement.

The method also ships the author's 15 ratified core laws (`~/.jcorn-flow/laws/_index.md`). They count
as existing rules: a lesson that is a case of one of them becomes an evidence row, not a draft.

## Mode "set up vault"

Create (if missing) and `git init` in the vault folder:

```
<vault>/
  inbox/              drafts (status: draft) and _evidence.md
  lessons/            processed lessons (status: ratified | rejected)
  rules/              ratified rules, one page per topic
  _rules.md           index: one line per rule, at most 20
```

Templates are in this skill's `templates/` folder: `_rules.md` → vault root, `_evidence.md` → `inbox/`.
Put an empty `.gitkeep` in the empty `lessons/` and `rules/` folders, or git will not keep them.
Commit: `vault: setup`. If the human uses Obsidian, tell them: Obsidian → "Open folder as vault" →
this folder. Otherwise any editor works.

## Mode "record" (at the end of a session or right after it happened)

1. **Is it a lesson?** Yes if: an error cost time; the human corrected you; a tool behaved differently
   than you expected; something worked and should be repeated. If none of these happened, write nothing.
2. **Is it already a rule?** Read `<vault>/_rules.md`, `~/.jcorn-flow/laws/_index.md`, and search
   `<vault>/rules/`. If it is a case of an existing rule's point, **do not create a new file**: add one row to `<vault>/inbox/_evidence.md`:
   `| YYYY-MM-DD | [[rule-page]] · <point heading> | <project> | <fact in one sentence> | <source> |`
3. **Otherwise, a draft** `<vault>/inbox/YYYY-MM-DD-<short-name>.md` from `templates/draft.md`. If an
   existing rule page fits but the point is missing, set `rule_candidate: <page>` in the frontmatter.
4. **Method, not secrets.** No keys, passwords or clients' personal data.
5. Vault commit: `lessons: <short name>`.

## Mode "ratify" (a separate session in the vault folder, when the human asks)

1. Read every `inbox/*.md` with `status: draft` and `inbox/_evidence.md`.
2. Group them by topic. For each group, propose one of three, with a reason:
   - **new rule** (one sentence + why it is needed and what its absence cost);
   - **extend an existing rule** (which page, which point);
   - **reject** (one-off case, already covered, not checkable).
3. The human decides each group. Nothing is ratified without their word.
4. Approved:
   - a rule page `rules/<topic>.md` from `templates/rule.md` (or a new point on an existing page);
   - one line in `_rules.md` (if that would exceed 20 lines, propose merging);
   - drafts → `lessons/` with `status: ratified` and a link to the rule;
   - evidence rows → under the matching point on the rule page; remove them from `_evidence.md`.
5. Rejected → `lessons/` with `status: rejected` and `reason:`.
6. **Back into the rules.** If a rule must be known in every session, propose one line for the shared
   global rules file or the project's `AGENTS.md`. Change the global file only with the human's OK.
7. Vault commit: `ratify: <date>`. Tell the human how many were ratified, extended and rejected.

**Done when:** the inbox has no drafts without a decision, `_rules.md` has ≤ 20 lines, everything is committed.
