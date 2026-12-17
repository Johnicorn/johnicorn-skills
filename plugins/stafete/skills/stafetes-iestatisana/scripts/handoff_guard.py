#!/usr/bin/env python3
"""Fail-closed guard for a lean, current-block-only handoff file.

Keeps an always-loaded session handoff from bloating: caps size, requires exactly one current
block, and requires an archive sentinel as the last line. Part of the operational-memory-hygiene
skill. Zero dependencies. Run before committing a handoff update:

    python handoff_guard.py HANDOFF.md      # exit 0 = clean, exit 1 = prints each violation

Caps / sentinel / heading are overridable; the next-task field check is opt-in (--field-regex).
The guard is deliberately fail-closed, not adversarial-proof: the handoff is self-authored per a
documented convention, so a wrong shape should error loudly and get fixed, not be defended against.

Stafete copy: the project runs it as
    python tools/handoff_guard.py HANDOFF.md --field-regex "NĀKAMAIS"
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Windows consoles default to a legacy code page; Latvian letters in messages would crash print().
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

DEFAULT_LINE_CAP = 150
DEFAULT_BYTE_CAP = 16384  # UTF-8 content bytes
DEFAULT_SENTINEL = "ARCHIVE SENTINEL"
DEFAULT_HEADING = "## "


def check_handoff(
    text: str,
    *,
    line_cap: int = DEFAULT_LINE_CAP,
    byte_cap: int = DEFAULT_BYTE_CAP,
    sentinel: str = DEFAULT_SENTINEL,
    heading: str = DEFAULT_HEADING,
    field_regex: str | None = None,
) -> list[str]:
    """Return every hygiene violation (empty list = clean). Reports all; does not short-circuit."""
    problems: list[str] = []
    # content bytes of the (newline-normalized) text = the context-weight measure we cap on;
    # the line cap trips first on any real bloat, so CRLF-vs-LF overhead is immaterial here.
    byte_count = len(text.encode("utf-8"))
    lines = text.splitlines()

    if byte_count > byte_cap:
        problems.append(f"over byte cap: {byte_count} > {byte_cap}")
    if len(lines) > line_cap:
        problems.append(f"over line cap: {len(lines)} > {line_cap}")

    block_count = sum(line.startswith(heading) for line in lines)
    if block_count != 1:
        problems.append(
            f"must have exactly one current block ('{heading.strip()}'); found {block_count}"
        )

    sentinel_idxs = [i for i, line in enumerate(lines) if sentinel in line]
    if len(sentinel_idxs) != 1:
        problems.append(
            f"archive sentinel '{sentinel}' missing or duplicated (found {len(sentinel_idxs)})"
        )
    else:
        last_nonblank = max((i for i, line in enumerate(lines) if line.strip()), default=-1)
        if sentinel_idxs[0] != last_nonblank:
            problems.append("archive sentinel must be the last non-blank line")

    if field_regex:
        ends = text.splitlines(keepends=True)  # index-aligned with splitlines()
        region = "".join(ends[: sentinel_idxs[0]]) if sentinel_idxs else text
        if not re.search(field_regex, region, re.S):
            problems.append(f"required field /{field_regex}/ missing above the archive sentinel")

    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Fail-closed guard for a current-block-only handoff file."
    )
    parser.add_argument("path", nargs="?", default="HANDOFF.md", help="handoff file (default: HANDOFF.md)")
    parser.add_argument("--line-cap", type=int, default=DEFAULT_LINE_CAP)
    parser.add_argument("--byte-cap", type=int, default=DEFAULT_BYTE_CAP, help="UTF-8 content bytes")
    parser.add_argument("--sentinel", default=DEFAULT_SENTINEL, help="archive-sentinel marker text")
    parser.add_argument("--heading", default=DEFAULT_HEADING, help="current-block heading prefix")
    parser.add_argument(
        "--field-regex",
        default=None,
        help="optional regex that MUST match above the sentinel (e.g. a next-task field)",
    )
    args = parser.parse_args(argv)

    path = Path(args.path)
    if not path.is_file():
        print(f"handoff_guard: file not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    problems = check_handoff(
        text,
        line_cap=args.line_cap,
        byte_cap=args.byte_cap,
        sentinel=args.sentinel,
        heading=args.heading,
        field_regex=args.field_regex,
    )
    if problems:
        print(f"handoff_guard: {path} FAIL")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print(f"handoff_guard: {path} OK ({len(text.splitlines())} lines / {len(text.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
