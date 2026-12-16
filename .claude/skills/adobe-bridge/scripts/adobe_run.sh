#!/usr/bin/env bash
# Run an ExtendScript (.jsx) inside After Effects or Photoshop on macOS and print what it returns.
# Usage: adobe_run.sh ae|ps <script.jsx> ['{"json":"args"}']
# The script sees a global ARGS object (the JSON) and its last expression is printed.
# Uses only Adobe's own scripting through AppleScript. No plugins, no network.
set -euo pipefail
[ "$(uname)" = Darwin ] || { echo "macOS only" >&2; exit 2; }
target="${1:?ae or ps}"; script="${2:?script.jsx}"; args="${3:-{\}}"
[ -f "$script" ] || { echo "no such file: $script" >&2; exit 2; }
case "$target" in
  ae) pat="Adobe After Effects" ;;
  ps) pat="Adobe Photoshop" ;;
  *) echo "first argument must be ae or ps" >&2; exit 2 ;;
esac
appdir=$(ls -d /Applications/"$pat"*/"$pat"*.app /Applications/"$pat"*.app 2>/dev/null | sort | tail -1 || true)
[ -n "$appdir" ] || { echo "$pat not found in /Applications" >&2; exit 3; }
app=$(basename "$appdir" .app)

work=$(mktemp -d "${TMPDIR:-/tmp}/adobe-bridge.XXXXXX")
out="$work/result.txt"
abs="$(cd "$(dirname "$script")" && pwd)/$(basename "$script")"
python3 - "$args" >/dev/null <<'PY' || { echo "ARGS is not valid JSON" >&2; exit 2; }
import json,sys; json.loads(sys.argv[1])
PY
# Wrapper: reads the script as UTF-8 (Arabic text survives), defines ARGS, captures result or error.
cat > "$work/wrapper.jsx" <<JSX
var ARGS = $args;
var __out = File("$out"); __out.encoding = "UTF-8";
var __res;
try {
  var __f = File("$abs"); __f.encoding = "UTF-8"; __f.open("r"); var __src = __f.read(); __f.close();
  __res = String(eval(__src));
} catch (e) {
  __res = "ERROR: " + e.toString() + (e.line ? " (line " + e.line + ")" : "");
}
__out.open("w"); __out.write(__res); __out.close();
JSX

# A one-line JavaScript that loads the wrapper by POSIX path (avoids HFS path formats).
loader="\$.evalFile(File('$work/wrapper.jsx'))"
if [ "$target" = ae ]; then
  osascript -e "tell application \"$app\" to DoScript \"$loader\"" >/dev/null
else
  osascript -e "tell application \"$app\" to do javascript \"$loader\"" >/dev/null
fi

for _ in $(seq 1 600); do [ -s "$out" ] && break; sleep 0.5; done
[ -s "$out" ] || { echo "no result from $app (is a modal dialog open? is scripting allowed?)" >&2; exit 4; }
cat "$out"; echo
grep -q '^ERROR:' "$out" && exit 1 || exit 0
