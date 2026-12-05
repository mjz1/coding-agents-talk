#!/bin/bash
# Copy the built deck to the public GitHub Pages repo (mjz1/coding-agents-talk) and push.
#   tools/publish.sh "commit message"
# Publishes only deck.html (as index.html), deck.pdf and the assets the deck references; nothing else from this repo.
set -euo pipefail
cd "$(dirname "$0")/.."
site=../coding-agents-talk-site
msg=${1:-"Update slides"}
[ -d "$site/.git" ] || { echo "no site checkout at $site" >&2; exit 1; }
find "$site" -mindepth 1 -not -path "$site/.git*" -delete
cp deck.html "$site/index.html"
[ -f deck.pdf ] && cp deck.pdf "$site/coding-agents-talk.pdf"
grep -o 'assets/[^"'"'"' )]*\.png' deck.html | sort -u | while read -r f; do
  if [ -f "$f" ]; then mkdir -p "$site/$(dirname "$f")"; cp "$f" "$site/$f"; fi
done
touch "$site/.nojekyll"
cd "$site" && git add -A && { git diff --cached --quiet && echo "nothing changed"; } || { git commit -qm "$msg" && git push -q && echo "pushed"; }
