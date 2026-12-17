---
name: flow-publish-check
description: Pre-publish scan of the jcorn-flow method — checks a build folder, a repository about to be pushed, or a document about to go public for keys, private files and the human's own list of words that must never be published, with a positive control so a broken list cannot report "clean"; optionally runs the deploy command only when the scan is clean. Use before any deploy, publish, public push, upload or release, and when the human says "check before publishing", "scan for secrets", "is this safe to publish", "privacy check".
---

# Publish check

Publishing is irreversible: a key or a client's name on a public host stays in caches and archives.
Full text: `~/.jcorn-flow/METHOD.md`, section 7.

## Steps

1. **What goes out.** Name the exact payload: a build folder (`dist/`, `build/`, `.deploy/`), the files
   a push adds, or one document. Never a whole repo or source root as a deploy payload — if there is no
   build folder, build one from an allow-list first.
2. **The words list.** The human keeps a private list **outside** the payload and outside every repo —
   it names what is private. Default place: `~/.jcorn-flow/publish-words.txt`. If there is none, offer to
   create it from `templates/forbidden-words.txt` and ask once for the names (clients, people, private
   projects, domains). Replace the example entries; write each name as `\bname\b` (plus its inflected
   forms); give every pattern a `sample:` it must match; delete sections you do not need. Never write
   that list into the repo you are publishing.
3. **Scan.**
   `python <skill folder>/scripts/publish_check.py <payload> --list <words file>`, where `<skill folder>`
   is the folder this `SKILL.md` is in (e.g. `~/.claude/skills/flow-publish-check/` after the install script,
   or the plugin's `skills/flow-publish-check/`)
   (Windows: `py` if `python` does not answer). Add `--exclude <glob>` only for files that legitimately
   contain patterns (e.g. this scanner's own templates) and scan those by hand.
   - exit **2** = the list failed its positive control (a `sample:` its patterns do not match) — fix the
     list; nothing was scanned;
   - exit **1** = findings, each as `file:line: [section] match` — fix them in the source, rebuild, rescan;
   - exit **0** = clean — read the summary line: files scanned, binaries skipped, samples matched.
     Binary files (images, PDFs) were not scanned: check them by eye if they may hold names or screenshots.
4. **Deploy through the scan** when publishing a folder:
   `python publish_check.py <dist> --list <words file> -- <deploy command …>` — the command runs only on
   a clean scan.
5. **Human eyes.** LLM-written text goes public only after the human has read it. Say which files are
   new or changed text.
6. **After publishing,** check what the platform really shows (the live URL, the pushed files on the
   host), not the files on disk — and if a key ever reached a public host: it is compromised; tell the
   human at once to rotate it and purge the host's cache.

**Done when:** the scan exits 0 with the human's list, binaries and excluded files were checked by
hand, the human has read the new text, and the deploy (if any) ran through the scanner.

## Do not
- Publish, push or deploy without the human's explicit OK for that publication.
- Treat `.gitignore` or other ignore files as the safety boundary — a deploy reads the disk, not git.
