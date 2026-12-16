#!/bin/bash
# Renders the whole kit into out/. Overlays come out as ProRes 4444 with alpha
# (drop them straight on top of footage in Final Cut / Premiere); full-frame
# pieces as H.264 mp4.
# Usage: ./render_kit.sh            (all)
#        ./render_kit.sh Intro      (one composition, by id)
cd "$(dirname "$0")" || exit 1
[ -d node_modules ] || npm install --no-audit --no-fund || exit 1
mkdir -p out
EXTRA=()
[ -n "$REMOTION_BROWSER" ] && EXTRA+=(--browser-executable="$REMOTION_BROWSER")
alpha() { npx remotion render "$1" "out/$1.mov" --codec=prores --prores-profile=4444 --pixel-format=yuva444p10le --image-format=png "${EXTRA[@]}" || exit 1; }
full() { npx remotion render "$1" "out/$1.mp4" --crf=16 "${EXTRA[@]}" || exit 1; }
ALPHA="LowerThird LowerThird-Vertical LocationCard LocationCard-Vertical RouteWipe RouteWipe-Vertical"
FULL="Intro Intro-Vertical ChapterCard ChapterCard-Vertical EndScreen Showcase"
for c in ${1:-$ALPHA $FULL}; do
  case " $ALPHA " in *" $c "*) alpha "$c" ;; *) full "$c" ;; esac
done
echo "Done. Files are in $(pwd)/out"
