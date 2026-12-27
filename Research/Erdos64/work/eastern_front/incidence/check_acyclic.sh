#!/usr/bin/env bash
# Stronger seven-vertex path tests at acyclic mixed singles.
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for cost in 3 4 5; do
    echo "cost $cost"
    g++ -std=c++20 -Wall -Wextra -pedantic -O3 "-DEASTERN_ACYCLIC=$cost" check_equality.cpp -o "$work/run"
    "$work/run"
done
