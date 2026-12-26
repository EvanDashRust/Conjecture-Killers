# Pass 149 addendum — common-bag defect bound improved to 26

The theorem of Pass 149 strengthens from 36 to **26 vertices**. The same hypotheses hold: finite simple triangle-free G, no C4/C8/C16, pathwidth at most six, a bag containing every degree-less-than-three vertex. No upper degree bound. In particular one defect, or two adjacent low-degree defects with no others, suffice.

Instead of enumerating all 5,040 bijections blindly, assign boundary labels successively, taking the labels with the greatest number of nonzero single-turn masks first. At each assignment test all pairs with previously assigned labels, rejecting only if opposite no-other-boundary path masks contain lengths summing to 4, 8 or 16. Such a conflict is independent of unassigned labels and proves that *every* extension of that partial permutation fails. Thus the backtracking exhausts every possible bijection, and never prunes a compatible one. No degree constraints, interval hulls, or additional approximations.

Using the same 1,851 profiles and exact longest forget depths, the following additional depth sums were entirely excluded (counts of unordered profile pairs / backtracking calls):

| Depth sum | Pairs | Calls | Survivors |
|---:|---:|---:|---:|
| 29 | 39854 | 823887 | 0 |
| 28 | 76813 | 1606858 | 0 |
| 27 | 117744 | 2497003 | 0 |
| 26 | 149156 | 3226494 | 0 |
| 25 | 162397 | 3625286 | 0 |
| 24 | 161784 | 3798572 | 0 |
| 23 | 154720 | 3904999 | 0 |
| 22 | 147224 | 4112796 | 0 |
| 21 | 138379 | 4308330 | 0 |
| 20 | 125590 | 4550700 | 0 |

Total 1273661 additional profile pairs, 32454925 recursive calls, no compatible bijection. Together with Pass 149's all-permutation census for sums 30–36, every sum ≥20 is excluded. Therefore the actual two side interiors total at most 19, and the bag holds at most seven vertices, giving |V(G)|≤26.

At sum 19, the backtracking found a pair (state IDs 116 and 1392, longest depths 6 and 13) and label bijection [5,2,1,0,3,6,4] passing this *necessary* two-path-only check. The two degree vectors are [1,1,1,2,2,3,0] and [1,1,1,2,2,2,0]. This is not a physical compatible join theorem: it ignores paths using other boundary sites, cycles crossing four or more times, internal bag edges and final degree requirements. It shows only that this particular relaxed mask test does not by itself yield a lower bound. Sum 19 was not exhaustively counted.

Replay: `node PathwidthSixTwoSidedBacktrack.js 19 29` (the additional computation); use maxSum=36 for the extended backtracking check. Pass 148's independently audited ordinary profiles are the foundation. No unrestricted proof or Lean certification asserted.
