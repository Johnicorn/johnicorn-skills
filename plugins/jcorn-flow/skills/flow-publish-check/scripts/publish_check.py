#!/usr/bin/env python3
"""publish_check.py — scan what you are about to publish (jcorn-flow, method section 7).

Usage:
  python publish_check.py <path> [<path> ...] [--list <words file>] [--exclude <glob>]... [-- <command ...>]

What it checks:
  * private files by name: .env*, *.pem, *.key, id_rsa*, credentials*.json, *.p12, .git/ folders;
  * key patterns in file content (Anthropic, OpenAI-style, AWS, GitHub, Slack, Google API, private keys);
  * your own list of words that must never be published (--list): client and person names, private
    projects, local paths, e-mails. Format: see templates/forbidden-words.txt.

Positive control (law L2): every `sample:` line must be matched by its section's `rx:` patterns, and
every `rx:` pattern must match at least one sample of its section (the built-in key patterns have
built-in samples). A sample nothing matches, a pattern no sample reaches, or a words file with no
patterns = a broken list: the scan stops with exit code 2 — a broken list can never report "clean".

Exit codes: 0 clean · 1 findings · 2 broken list, bad usage or unreadable input.
With `-- <command ...>`: the command runs only when the scan is clean, and its exit code is returned.
The words file itself is never scanned. Binary files are skipped (and counted).
"""
import fnmatch
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

PRIVATE_FILE_GLOBS = [".env", ".env.*", "*.env", "*.pem", "*.key", "*.p12", "*.pfx",
                      "id_rsa*", "id_ed25519*", "credentials*.json", "*.secret", "*.secrets"]

KEY_SECTION = {
    "name": "built-in: key patterns",
    "rx": [
        r"sk-ant-[\w-]{10,}",
        r"\bsk-[a-z0-9_-]{20,}",
        r"\bakia[0-9a-z]{16}\b",
        r"\bghp_[a-z0-9]{30,}",
        r"github_pa[t]_[a-z0-9_]{20,}",
        r"\bxox[baprs]-[a-z0-9-]{10,}",
        r"\baiza[0-9a-z_-]{35}",
        r"-----begin [a-z ]*private key",
    ],
    # One sample per pattern; built by concatenation so this file does not match itself.
    "samples": [
        "sk-ant-api03-" + "x" * 16,
        "sk-" + "a" * 24,
        "AKIA" + "ABCDEFGHIJKLMNOP",
        "ghp_" + "a1" * 18,
        "github_" + "pat_" + "a" * 24,
        "xox" + "b-" + "1234567890-abc",
        "AIza" + "b" * 35,
        "-----BEGIN RSA " + "PRIVATE KEY-----",
    ],
}

MAX_BYTES = 5 * 1024 * 1024


def fail(msg, code=2):
    print("publish_check: " + msg, file=sys.stderr)
    sys.exit(code)


def parse_words_file(path):
    """Return sections: [{'name', 'rx': [...], 'samples': [...]}]."""
    sections, current = [], None
    try:
        with open(path, encoding="utf-8") as f:
            lines = f.read().splitlines()
    except OSError as e:
        fail(f"cannot read words file {path}: {e}")
    for n, raw in enumerate(lines, 1):
        line = raw.strip()
        if line.startswith("## "):
            current = {"name": line[3:].strip(), "rx": [], "samples": []}
            sections.append(current)
        elif line.startswith("rx:") or line.startswith("sample:"):
            if current is None:
                fail(f"{path}:{n}: 'rx:' or 'sample:' before the first '## section' heading")
            key, value = line.split(":", 1)
            value = value.strip()
            if key == "rx":
                try:
                    re.compile(value, re.IGNORECASE)
                except re.error as e:
                    fail(f"{path}:{n}: bad regular expression {value!r}: {e}")
                current["rx"].append(value)
            else:
                current["samples"].append(value)
    return sections


def compile_sections(sections):
    out = []
    for s in sections:
        out.append({"name": s["name"], "samples": s["samples"],
                    "rx": [re.compile(r, re.IGNORECASE) for r in s["rx"]]})
    return out


def positive_control(sections):
    """Every sample must hit its section, and every pattern must hit at least one sample of its section
    (a pattern no sample can reach is untested — a dead pattern would otherwise pass unnoticed)."""
    broken = []
    for s in sections:
        for sample in s["samples"]:
            if not any(r.search(sample) for r in s["rx"]):
                broken.append(f"[{s['name']}] sample not matched: {sample!r}")
        for r in s["rx"]:
            if not any(r.search(sample) for sample in s["samples"]):
                broken.append(f"[{s['name']}] pattern matches no sample: {r.pattern!r} — add a 'sample:' it must match")
    return broken


def excluded(rel, patterns):
    rel = rel.replace(os.sep, "/")
    return any(fnmatch.fnmatch(rel, p) or fnmatch.fnmatch(os.path.basename(rel), p) for p in patterns)


def iter_files(paths, excludes, skip_abs):
    for top in paths:
        if os.path.isfile(top):
            if os.path.abspath(top) not in skip_abs and not excluded(top, excludes):
                yield top, top
            continue
        if not os.path.isdir(top):
            fail(f"path not found: {top}")
        for dirpath, dirnames, filenames in os.walk(top):
            for d in list(dirnames):
                if d == ".git":
                    yield os.path.join(dirpath, d), "DIR"
                    dirnames.remove(d)
            for name in filenames:
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, top)
                if os.path.abspath(full) in skip_abs or excluded(rel, excludes):
                    continue
                yield full, rel


def main(argv):
    command = None
    if "--" in argv:
        i = argv.index("--")
        argv, command = argv[:i], argv[i + 1:]
        if not command:
            fail("nothing after '--'")
    paths, words_file, excludes = [], None, []
    it = iter(argv)
    for a in it:
        if a == "--list":
            words_file = next(it, None) or fail("--list needs a file")
        elif a == "--exclude":
            excludes.append(next(it, None) or fail("--exclude needs a glob"))
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            paths.append(a)
    if not paths:
        fail("give at least one path to scan (see --help)")

    own = parse_words_file(words_file) if words_file else []
    if words_file and not any(s["rx"] for s in own):
        fail(f"words file {words_file} has no 'rx:' patterns — an empty list cannot report clean")
    sections = compile_sections([KEY_SECTION] + own)
    broken = positive_control(sections)
    if broken:
        for b in broken:
            print("BROKEN LIST  " + b, file=sys.stderr)
        fail("the words list failed its positive control — nothing was scanned")

    skip_abs = {os.path.abspath(words_file)} if words_file else set()
    findings, scanned, binary = [], 0, 0
    for full, rel in iter_files(paths, excludes, skip_abs):
        if rel == "DIR":
            findings.append(f"{full}: private folder (.git) in the payload")
            continue
        base = os.path.basename(full)
        if any(fnmatch.fnmatch(base.lower(), g) for g in PRIVATE_FILE_GLOBS):
            findings.append(f"{full}: private file by name")
        try:
            if os.path.getsize(full) > MAX_BYTES:
                findings.append(f"{full}: larger than {MAX_BYTES} bytes, not scanned — check it by hand")
                continue
            with open(full, "rb") as f:
                data = f.read()
        except OSError as e:
            fail(f"cannot read {full}: {e}")
        if b"\x00" in data:
            binary += 1
            continue
        scanned += 1
        text = data.decode("utf-8", errors="replace")
        for n, line in enumerate(text.splitlines(), 1):
            for s in sections:
                for r in s["rx"]:
                    m = r.search(line)
                    if m:
                        findings.append(f"{full}:{n}: [{s['name']}] {m.group(0)!r}")
    for f_ in findings:
        print(f_)
    print(f"publish_check: {scanned} text files scanned, {binary} binary skipped, "
          f"{len(findings)} finding(s), {sum(len(s['rx']) for s in sections)} patterns, "
          f"{sum(len(s['samples']) for s in sections)} samples matched")
    if findings:
        return 1
    if command:
        return subprocess.run(command).returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
