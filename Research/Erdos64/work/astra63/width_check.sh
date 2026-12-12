#!/bin/bash
set -eu
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
for source in width_dp width_join width_test; do
    g++ -std=c++20 -O3 "$source.cpp" -o "$scratch/$source"
done
"$scratch/width_dp" 3 8 2
"$scratch/width_dp" 4 16 1
"$scratch/width_dp" 5 16 0
"$scratch/width_join"
"$scratch/width_test"
python3 width_reference.py 3 8
python3 width_reference.py 3 4 --replay
python3 width_reference.py 4 8 --replay
