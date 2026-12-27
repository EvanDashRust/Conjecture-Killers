#!/usr/bin/env bash
# The near-equality finite certificate with deficit six in place of three.
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sed 's/constexpr int lim = 3, cap = 23;/constexpr int lim = 6, cap = 21;/' ../incidence/check_equality.cpp |
    g++ -x c++ -I../incidence -DEASTERN_NEAR -O3 -std=c++20 -Wall -Wextra -pedantic - -o "$work/run"
"$work/run" | tee "$work/report"
grep -Fq 'A=0,1,...,20,>=21: absent absent absent -5 absent absent absent absent absent absent absent -13 absent absent absent absent absent absent absent -21 absent -29' "$work/report"
grep -Fq 'A=0,1,...,20,>=21: absent absent absent absent -4 absent absent absent absent absent absent absent -12 absent absent absent absent absent -22 absent -20 -28' "$work/report"
