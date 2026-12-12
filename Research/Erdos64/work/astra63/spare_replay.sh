#!/usr/bin/env bash
# From the directory of this script. No truncation is used on any row.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sed '/^int main(/,$d' short_independent.cpp > "$tmp/ear64.hpp"
cat > "$tmp/ordinary.cpp" <<'CPP'
#include "ear64.hpp"
int main() {
    for (int b=2; b<=13; ++b) Search{2,b,true}.run();
}
CPP
flags=(-std=c++20 -O3 -Wall -Wextra -pedantic)
g++ "${flags[@]}" "$tmp/ordinary.cpp" -o "$tmp/ordinary"
g++ "${flags[@]}" -I"$tmp" spare.cpp -o "$tmp/spare"
echo 'ordinary lo b nodes leaves chords tripods max_depth max_order result'
"$tmp/ordinary"
echo 'spare b adjacent nodes complete dead mark ears chords tripods max_order'
"$tmp/spare" 13 "${1:-10}" > "$tmp/graphs" 2> "$tmp/stats"
cat "$tmp/stats"
sha256sum < "$tmp/graphs"
python3 -B check_spare.py < "$tmp/graphs"
