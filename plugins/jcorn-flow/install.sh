#!/usr/bin/env bash
# Copies the jcorn-flow skills to Claude Code (~/.claude/skills) and Antigravity (~/.agents/skills),
# and the handbook, laws and path rules to the method folder (~/.jcorn-flow).
# Usage:  bash install.sh                              (both default targets)
#         bash install.sh ~/.gemini/config/skills       (only the skill folders you name)
# Method folder elsewhere: JCORN_FLOW_HOME=/path bash install.sh
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
src="$here/skills"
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

# Method folder: METHOD.md, laws/ and rules/ belong to the plugin and are refreshed on every install.
# dated-choices.md is yours: it is copied only if it does not exist yet.
method="${JCORN_FLOW_HOME:-$HOME/.jcorn-flow}"
mkdir -p "$method"
cp "$here/METHOD.md" "$method/METHOD.md"
rm -rf "${method:?}/laws" "${method:?}/rules"
cp -R "$here/laws" "$method/laws"
cp -R "$here/skills/flow-setup/templates/rules" "$method/rules"
[ -e "$method/dated-choices.md" ] || cp "$here/skills/flow-setup/templates/dated-choices.md" "$method/dated-choices.md"
echo "OK  METHOD.md, laws, rules  ->  $method"
echo "Done. Start a new session and say: Set up jcorn-flow globally."
