# Verification record

## 27 December 2026 UTC

* Recomputed the $19/10$ charging inequalities and the $17/9$ proof including the exact slack identity. See [the proof](review/AliceAudit.md). The argument for the general graph is written mathematics.
* The finite replay checks every protected position on all eligible paths and cycles of orders through 180. Counts are 10,800 path cases, 10,797 cycle cases, 240 choices of reserved endpoint, all 15 local load vectors, and all 89 allowed 11-cycle masks including the empty mask. Run from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -B review/check_packing.py | diff -u review/check_packing.txt -
python3 -B ../reviewer/least_density_cycle_witness.py 5 11
```

The independent predecessor script prints `5 1 0 []` and `11 3 1 [0, 1, 4]`. Both outputs were reproduced. The counterexamples at 5 and 6 in the new script concern proposed stronger packing rules only.

* Lean 4.38.0-rc1, compiler 4b0b4e960f459d46bcc702df65fcda065cba602f, mathlib 59eeb892afd065d2c2235b764388c2ea2f47e00b. The standalone [accounting module](Lean/Eastern/Accounting.lean) verifies the final identity, bounds and local arithmetic **from the listed hypotheses**. The six roots in the initial check report only propext, Classical.choice and Quot.sound. This checkpoint does not yet derive the counting hypotheses in Lean.

```sh
cd Lean
lake build Eastern
lake env lean Check.lean
```

## Concatenation check

[Marked triples](projection/MarkedTriples.md) was checked for pairwise privacy, exact lifted lengths and the interval hitting inequality. The maximal family on a path is bounded by the packing number, while the hitting argument specifically needs the earliest-finishing greedy rule. At one owner use at most **one** eight-edge route. In the cycle case the deletion of a triple can leave an empty path and the inequality still holds. Lean root `Eastern.markedBound` checks the counts from these inputs with the same three standard axioms.
