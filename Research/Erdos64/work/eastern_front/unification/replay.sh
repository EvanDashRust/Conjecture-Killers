#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
python3 -B check_density.py | diff -u Density.log -
g++ -std=c++20 -O3 -Wall -Wextra -pedantic check_random_masks.cpp -o "$tmpdir/masks"
"$tmpdir/masks" | python3 -B check_random_loss.py | diff -u RandomLoss.log -
python3 -B check_full_duals.py | diff -u FullDuals.log -
echo 'Density receipts match'
(cd ../descent
python3 -B check_tree_repair.py | diff -u check_tree_repair.log -
python3 -B check_cut_flips.py | diff -u check_cut_flips.log -)
(cd ../incidence
python3 -B check_joint_cuts.py | diff -u check_joint_cuts.txt -
python3 -B check_star_splitting.py | diff -u check_star_splitting.txt -)
echo 'Descent and incidence receipts match'
