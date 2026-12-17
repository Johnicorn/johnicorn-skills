---
paths:
  - "**/*.test.*"
  - "**/*.spec.*"
  - "**/test_*.py"
  - "**/tests/**"
  - "**/__tests__/**"
---
# Testing — path rule (jcorn-flow)

- **A stub on a shared or live database is closed by default.** It answers only for rows the test itself created and fails for everything else. A lever that picks rows itself does not control the test input.
- **A mock that WIDENS the real value** hides removals; a temporary mock is a debt with a deadline.
- **Test SQL against a real SQLite** with the same migrations. A setupFiles import runs before `vi.mock` and can switch off replacements in other tests.
- **For a new file,** check that it falls within the tsconfig `include` scope.
- **"Known flaky test" goes stale** — read which check fails and with what. On a money path it is an incident.
- **A comment that says "always / never / guaranteed"** needs a test with the same claim.
- **A negative test ("X must not happen") needs a positive pair,** otherwise it also passes when the condition is never reached. Check a negative async assertion after the moment the event could have happened. A fake repeats the real behavior (rejects what the real one rejects).
- Atomic cleanup fails entirely if one table is missing; for a determinism test, take a code fingerprint at the start and at the end; read the state before you change it.
- **Every new test gets one targeted mutation:** if the test stays green with it, drop or rework the test; repeat after the fix (also after a new guard or a constant change).
- **Check the mutation script itself:** "killed" counts only with a FAIL of the target test, ERROR = survived; compare the whole list in the test. The tool restores the file and proves it (`cmp` against a clean copy outside the repo, `finally`, retry on a Windows lock) and fails if the anchor is not found; do a dry print before a series.
- **In the TDD red step, read the error:** it must fail with "no behavior", not "no test or import" — it must fail on exactly the branch under test.
- **After adding tests, compare the run count with the expected one** in both run modes (from `vitest list` / json, not truncated output; "0 affected" is not green). Keep the `__main__` block at the end of the file (tests after it silently drop out).
- **Run the full suite before handoff,** even when the affected tests are green; run guards that live outside the suite before a commit (also a text-only commit). If someone is writing to the same working tree in the background, test a copy, first with unchanged code (a baseline).

Background: the laws in the jcorn-flow plugin (`laws/`).
