#!/usr/bin/env bash
# Run from this directory. Generate a temporary header without modifying
# the earlier search. Audit checks use independent physical ear insertion.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 - "$tmp" "${1:-10}" <<'PY'
from pathlib import Path
from hashlib import sha256
import sys
data=Path("short_independent.cpp").read_bytes()
if sha256(data).hexdigest()!="d1cb847d56f970750751442019fbcf6d61ccff01f386799e304081f9ba24340c":
    raise RuntimeError("check ear routine version before replaying")
s=data.decode().split("struct Search {",1)[0]
# The terminal path test must reject the specified deficits, as well as
# a length outside the row. Store additional forbidden ear-length bits.
for a,b in [
    ("int least = capacity, most = -1;", "int least = capacity, most = -1; Mask forbidden = 0;"),
    ("most = std::max(most, outside);", """most = std::max(most, outside);
                for (int r : {1,2,3,5,6}) {
                    if (b <= 13 && r > 2) break;
                    if (outside < b-r) forbidden |= bit(b-r-outside);
                }"""),
    ("Mask ok = bit(high + 1) - bit(low);", "Mask ok = (bit(high + 1) - bit(low)) & ~forbidden;"),
    ("return length < lo || length > b;", """int delta = b-length;
        return length < lo || length > b || delta == 1 || delta == 2 ||
            (b >= 14 && (delta == 3 || delta == 5 || delta == 6));"""),
]:
    if s.count(a)!=1:
        raise RuntimeError(a)
    s=s.replace(a,b)
# In the direct check for b=16, a trial graph may have 54+15 vertices.
if int(sys.argv[2])>14:
    s=s.replace("using Mask = std::uint64_t;", "using Mask = __uint128_t;")
(Path(sys.argv[1])/"gap_ear.hpp").write_text(s)
PY
g++ -O3 -std=gnu++20 -Wall -Wextra -pedantic -I"$tmp" repeat_gap.cpp -o "$tmp/replay"
"$tmp/replay" "${1:-10}"
