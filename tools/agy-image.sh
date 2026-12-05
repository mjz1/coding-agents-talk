#!/bin/bash
# Generate one image with the Antigravity CLI and copy it into the project.
#   tools/agy-image.sh "<what to draw>" assets/nominees/<name>.jpg
# agy writes a JPEG under ~/.gemini/antigravity-cli/brain/<id>/ and cannot copy it out itself, so this script does.
set -euo pipefail
prompt="$1"; out="$2"
work=$(mktemp -d)
reply=$(cd "$work" && "$HOME/.local/bin/agy" --mode accept-edits --print-timeout 280s -p="Use your image generation tool to create ONE image and do nothing else. $prompt Reply with only the absolute path of the saved image file." 2>&1)
src=$(printf '%s' "$reply" | grep -o '/Users/[^])"` ]*\.\(jpg\|jpeg\|png\|webp\)' | head -1 || true)
if [ -z "$src" ] || [ ! -f "$src" ]; then echo "no image came back. agy said:" >&2; printf '%s\n' "$reply" | tail -5 >&2; exit 1; fi
mkdir -p "$(dirname "$out")"; cp "$src" "$out"; echo "$out"
