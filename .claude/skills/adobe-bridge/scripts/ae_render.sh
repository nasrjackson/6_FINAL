#!/usr/bin/env bash
# Render a comp from an After Effects project with Adobe's own command-line renderer.
# Usage: ae_render.sh <project.aep> <comp name> <output.mov|.mp4> [output module template]
set -euo pipefail
proj="${1:?project.aep}"; comp="${2:?comp name}"; outp="${3:?output file}"; om="${4:-}"
ae=$(ls -d "/Applications/Adobe After Effects"*/aerender 2>/dev/null | sort | tail -1 || true)
[ -n "$ae" ] || { echo "aerender not found (After Effects not installed?)" >&2; exit 3; }
mkdir -p "$(dirname "$outp")"
set -- -project "$proj" -comp "$comp" -output "$outp"
[ -n "$om" ] && set -- "$@" -OMtemplate "$om"
"$ae" "$@"
