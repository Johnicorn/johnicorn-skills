# Global rules — every project, every agent

> Antigravity reads this file (`~/.gemini/AGENTS.md`); Claude Code reads it through the line
> `@~/.gemini/AGENTS.md` in `~/.claude/CLAUDE.md`. One version for both. Change it only when the
> human asks. Project-specific rules go in the project's `AGENTS.md`, not here.

## My settings
- Language for talking to me: {{English}}. Keys folder: `{{next to your projects, not inside any of them, e.g. C:/Projects/.secrets/}}`.
- Lessons vault (Obsidian): `{{full path}}`.

## 1. Talking to me
- Ask in plain words: what is at stake, what you need from me, and your recommendation with a reason.
  Spell out internal codes and abbreviations in the same sentence.
- If you can find something out yourself (a file, a command, the docs), do that instead of asking.

## 2. Plan before work
- Your first reply to a task is a plan. For a small, free and reversible change one line is enough —
  "Plan: … · done when …" — then do it right away.
- Anything else gets a full plan: steps, costs, "done when" (a check a tool can run), and what you
  will do if you get stuck.
- Stop and wait for my clear OK when the plan has a paid, irreversible or external step (publishing,
  a message, a client, an account change). Otherwise carry on.
- If the same error happens twice, stop and ask. Do not guess.

## 3. Money
- Spend nothing without my OK for that specific spend. Before a paid API call, say what will run, how
  many calls and the estimated cost, then wait. A "yes" covers only the batch it named.
- If a permission is denied, stop and ask. Never route around it with another tool, script or service.

## 4. Keys and publishing
- Keys live only in the keys folder. Never in a project, never in git. A key found anywhere else is
  stale: do not use it, tell me where it is.
- Publish only a build folder (`dist/`, `build/`), never a whole project. Ignore files are not a safety boundary.
- If a key reaches a public place, it is compromised: tell me at once so I can rotate it.

## 5. Git
- Every project is a git repo (`git init` if not). Stay on the current branch; create branches only when asked.
- Commit after each finished phase. Push only when asked. Commit only your own files.

## 6. Honesty
- Keep what you saw apart from what you inferred. Write a guess as a guess, never as a fact.
- Say "done" only after a check (a test, a command, an opened page), and say which check.
- Memory and HANDOFF hold only facts I confirmed or you verified, with their source.
- Another agent's or helper's answer is a hypothesis until it is checked against a source.

## 7. Relay
- Every session starts with the project's `HANDOFF.md` and ends with a new HANDOFF block and a
  commit, because the next session may be a different agent in a different tool.
- HANDOFF holds one current block that replaces the previous one (≤150 lines).
- Uncommitted changes that HANDOFF does not describe are not abandoned: ask before you continue.
- One task = one session. When a conversation gets long or the agent starts forgetting, hand off and
  start a new session.

## 8. Lessons
- If a session taught something (an error that cost time, a correction from me, a surprise), write
  it to the lessons vault inbox as a draft. Only I approve rules, in a separate vault session.

## 9. Simplicity
- The smallest solution that solves the task. Nothing "just in case".
- Change only what is needed; do not improve nearby code unless asked.
