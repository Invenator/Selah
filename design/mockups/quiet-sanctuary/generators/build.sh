#!/bin/sh
# Rebuilds every file in ../project (or in the folder given as the first argument).
set -e
cd "$(dirname "$0")"
OUT=${1:-../project}
mkdir -p "$OUT"
python3 -I proto.py "$OUT/Prototype.dc.html"
python3 -I boards.py "$OUT"          # iPhone boards; writes canvas.json
python3 -I aproto.py "$OUT/AndroidPrototype.dc.html"
python3 -I aboards.py "$OUT"         # Android boards; adds them to canvas.json
