#!/usr/bin/env bash
# Repeat only the rows 14--16 of the two-spare computation with
# deficits 1,2,4,5. Use 16 as argument for all physical insertion checks.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp short_independent.cpp "$tmp/"
python3 - "$tmp" <<'PY'
from hashlib import sha256
from pathlib import Path
import sys

def adapt(name, digest, replacements):
    data = Path(name).read_bytes()
    if sha256(data).hexdigest() != digest:
        raise RuntimeError(f"check replay source {name}")
    source = data.decode()
    for before, after in replacements:
        if source.count(before) != 1:
            raise RuntimeError(before)
        source = source.replace(before, after)
    (Path(sys.argv[1]) / name).write_text(source)

adapt("repeat_gap.cpp", "5eca7048bcf670055953c5751b68b3896cfe2ada1e205603af6de3500611d413",
      [("for(int b=2;b<=16", "for(int b=14;b<=16")])
adapt("repeat_gap_replay.sh", "f333d8b739f1465a244142e727f247d1a92ca3635d3936958afe716a4afeb391",
      [("{1,2,3,5,6}", "{1,2,4,5}"),
       ("delta == 3 || delta == 5 || delta == 6", "delta == 4 || delta == 5")])
PY
bash "$tmp/repeat_gap_replay.sh" "${1:-0}"
