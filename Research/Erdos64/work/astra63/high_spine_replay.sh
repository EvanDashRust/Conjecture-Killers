#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -B high_spine.py
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sed '/^int main(/,$d' short_independent.cpp > "$tmp/ear64.hpp"
g++ -std=c++20 -O3 -Wall -Wextra -pedantic -I"$tmp" high_spine.cpp -o "$tmp/high"
echo 'b nodes complete rejected_by_apex max_order'
"$tmp/high" 6 10 "${1:-8}" 2>&1
