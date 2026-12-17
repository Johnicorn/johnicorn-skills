#!/usr/bin/env bash
# Copies the stafete skills to Claude Code (~/.claude/skills) and Antigravity (~/.agents/skills).
# Usage:  bash install.sh                              (both default targets)
#         bash install.sh ~/.gemini/config/skills       (only the folders you name)
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)/skills"
if [ "$#" -gt 0 ]; then targets=("$@"); else targets=("$HOME/.claude/skills" "$HOME/.agents/skills"); fi
for dst in "${targets[@]}"; do
  mkdir -p "$dst"
  for d in "$src"/*/; do
    name="$(basename "$d")"
    rm -rf "${dst:?}/$name"
    cp -R "$d" "$dst/$name"
    echo "OK  $name  ->  $dst/$name"
  done
done
echo "Done. Start a new session in each tool; the skills show up when you type /"
