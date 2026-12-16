#!/usr/bin/env bash
# One-shot, no-sudo setup of the studio's extra tools on macOS. Safe to re-run.
# Installs: Arabic + Latin display fonts (OFL, from github.com/google/fonts) into ~/Library/Fonts,
#           auto-editor and manim as uv tools. Prints what worked and what didn't.
# (no set -u: macOS ships bash 3.2, where empty arrays trip it)
[ "$(uname)" = Darwin ] || { echo "macOS only"; exit 2; }
command -v uv >/dev/null || { echo "uv missing: curl -LsSf https://astral.sh/uv/install.sh | sh"; exit 2; }
ok=(); bad=()
G=https://raw.githubusercontent.com/google/fonts/main/ofl
FONTS=(
  "cairo/Cairo[slnt,wght].ttf"
  "tajawal/Tajawal-Regular.ttf" "tajawal/Tajawal-Bold.ttf" "tajawal/Tajawal-Black.ttf"
  "ibmplexsansarabic/IBMPlexSansArabic-Regular.ttf" "ibmplexsansarabic/IBMPlexSansArabic-Bold.ttf"
  "almarai/Almarai-Regular.ttf" "almarai/Almarai-Bold.ttf" "almarai/Almarai-ExtraBold.ttf"
  "notokufiarabic/NotoKufiArabic[wght].ttf" "notonaskharabic/NotoNaskhArabic[wght].ttf"
  "rubik/Rubik[wght].ttf"
)
mkdir -p "$HOME/Library/Fonts"
for f in "${FONTS[@]}"; do
  name=$(basename "$f"); dest="$HOME/Library/Fonts/$name"
  if [ -s "$dest" ]; then ok+=("font $name (already)"); continue; fi
  url="$G/$(printf '%s' "$f" | sed 's/\[/%5B/g; s/\]/%5D/g')"
  if curl -fsSL "$url" -o "$dest.part" && mv "$dest.part" "$dest"; then ok+=("font $name"); else rm -f "$dest.part"; bad+=("font $name"); fi
done

for tool in auto-editor manim; do
  if command -v "$tool" >/dev/null; then ok+=("$tool (already)"); continue; fi
  if uv tool install "$tool" >/tmp/studio-setup-$tool.log 2>&1; then ok+=("$tool"); else bad+=("$tool (see /tmp/studio-setup-$tool.log)"); fi
done

echo "== installed"; printf '  %s\n' "${ok[@]}"
[ ${#bad[@]} -gt 0 ] && { echo "== failed"; printf '  %s\n' "${bad[@]}"; }
echo "== manual (optional)"
echo "  Blender (free, 3D intros): https://www.blender.org/download/  -> pick macOS Intel or Apple Silicon"
echo "  After Effects: Settings > Scripting & Expressions > Allow Scripts to Write Files and Access Network"
echo "  After Effects Arabic: Settings > Type > Text Engine: South Asian and Middle Eastern (restart AE)"
echo "  Restart Adobe apps so they see the new fonts."
