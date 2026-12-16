#!/usr/bin/env bash
# Usage: new_video.sh <slug> [style A-H]    -> videos/<YYYY-MM-DD>-<slug>/
#        new_video.sh --channel             -> channel/ (brand, voice, lessons; made once)
set -eu
here="$(cd "$(dirname "$0")/.." && pwd)"
root="$(git -C "$here" rev-parse --show-toplevel 2>/dev/null || pwd)"
tpl="$here/templates"

if [ "${1:-}" = "--channel" ]; then
  d="$root/channel"; mkdir -p "$d/assets/fonts" "$d/assets/sfx" "$d/assets/logo"
  for f in brand.md voice.md lessons.md; do [ -e "$d/$f" ] || cp "$tpl/$f" "$d/$f"; done
  echo "$d"; exit 0
fi

slug="${1:?usage: new_video.sh <slug> [style]}"
style="${2:-}"
case "$slug" in *[!a-z0-9-]*) echo "slug: use a-z 0-9 and -" >&2; exit 2;; esac
d="$root/videos/$(date +%F)-$slug"
[ -e "$d" ] && { echo "exists: $d" >&2; exit 1; }
mkdir -p "$d"/assets/{broll,music,sfx,voice,images} "$d/renders"
for f in brief.md script.md packaging.md publish.md shots.json; do
  sed -e "s/{{SLUG}}/$slug/g" -e "s/{{STYLE}}/${style:-TBD}/g" -e "s/{{DATE}}/$(date +%F)/g" "$tpl/$f" > "$d/$f"
done
echo "$d"
