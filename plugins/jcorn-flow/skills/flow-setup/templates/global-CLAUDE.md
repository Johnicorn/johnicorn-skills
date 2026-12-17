@~/.gemini/AGENTS.md

# Claude Code only

- Helpers (subagents) for wide reading and checking: `reader`, `verifier`, `writer` in `~/.claude/agents/`
  (method section 11). Never run a helper on the head model; a helper's answer is a hypothesis until checked.
- Path rules in `~/.claude/rules/` load by themselves when you touch matching files (method section 14).
- Claude's memory (`~/.claude/projects/.../memory/`) is private: Antigravity cannot see it. A fact both
  agents need goes in the project's `memory/` folder.
