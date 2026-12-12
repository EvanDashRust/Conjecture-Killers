#!/usr/bin/env bash
# Check whether a projected contact can carry a pocket within an eight-unit budget.
set -euo pipefail
cd "$(dirname "$0")"
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
sha256sum short_independent.cpp
sed '/^int main(/,$d' short_independent.cpp > "$scratch/spread.cpp"
cat >> "$scratch/spread.cpp" <<'CPP'
int main() {
    std::cout << "min_length b nodes leaves chords tripods max_depth max_order result\n";
    for (int b = 11; b <= 15; ++b)
        Search{b-8,b,true}.run();
}
CPP
g++ -std=c++20 -Wall -Wextra -pedantic -O3 -fsanitize=undefined -fno-sanitize-recover=all "$scratch/spread.cpp" -o "$scratch/spread"
"$scratch/spread"
