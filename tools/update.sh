#!/usr/bin/env bash
# Update the copy of the studio inside your game. Shows the changes, asks, then copies.
#   git pull && bash tools/update.sh /path/to/my-game
# Files you edited are never overwritten: they are only listed.
# ponytail: files removed here are not removed from your game.
set -euo pipefail

repo=$(cd "$(dirname "$0")/.." && pwd)
game=${1:?usage: bash tools/update.sh /path/to/my-game}
[ -d "$game/.claude" ] || { echo "No .claude folder in $game. Install first: see README.md" >&2; exit 1; }

pairs=("claude-code|$game/.claude")
if compgen -G "$HOME/.codex/skills/gamestudio-*" >/dev/null; then
  pairs+=("skills-codex|$HOME/.codex/skills")
fi

from=() to=() kept=()
report=$(mktemp)
trap 'rm -f "$report"' EXIT

for pair in "${pairs[@]}"; do
  prefix=${pair%%|*} dest=${pair#*|}
  while IFS= read -r -d '' file; do
    src="$repo/$file" dst="$dest/${file#"$prefix"/}"
    if [ -e "$dst" ]; then
      cmp -s "$src" "$dst" && continue
      # Safe to replace only if your copy is a version that this repository once had.
      mine=$(git -C "$repo" hash-object --path "$file" "$dst")
      if ! git -C "$repo" log --format= --raw --no-abbrev -- "$file" | awk '{print $4}' | grep -x "$mine" >/dev/null; then
        kept+=("$dst")
        continue
      fi
      diff -u "$dst" "$src" >>"$report" || true
    else
      diff -u /dev/null "$src" >>"$report" || true
    fi
    from+=("$src") to+=("$dst")
  done < <(git -C "$repo" ls-files -z "$prefix")
done

if [ ${#kept[@]} -gt 0 ]; then
  echo "You changed these, so they stay as they are (compare them yourself):"
  printf '  %s\n' "${kept[@]}"
fi
[ ${#from[@]} -gt 0 ] || { echo "Nothing to update."; exit 0; }

if [ -t 1 ]; then ${PAGER:-less} "$report"; else cat "$report"; fi
echo "${#from[@]} file(s) to copy:"
printf '  %s\n' "${to[@]}"
read -r -p "Copy them? [y/N] " answer || answer=n
[ "$answer" = y ] || { echo "Nothing copied."; exit 0; }
for i in "${!from[@]}"; do
  mkdir -p "$(dirname "${to[$i]}")"
  cp "${from[$i]}" "${to[$i]}"
done
echo "Done."
