#!/bin/bash
# Blender'ı yalıtılmış profille çalıştır: bash bl.sh betik.py [argümanlar]
D="$(cd "$(dirname "$0")" && pwd)"; export BLENDER_USER_RESOURCES="$(cygpath -m "$D/blkul")"
B="$1"; shift; exec "$D/../../modeller/blender/uyg/blender.exe" -b --python-exit-code 1 -P "$D/$B" -- "$@"
