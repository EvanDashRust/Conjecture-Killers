# Pass 149 — Two-sided pathwidth-six defect bound, with exact star acceleration

**Theorem (restricted, finite-state).** Let G be a finite simple triangle-free graph with no C4, C8 or C16, admitting a path decomposition of width at most six in which one bag contains every vertex of degree less than three. Then |V(G)| ≤ 36. This has no maximum-degree restriction. In particular it applies to a triangle-free width-six graph with a single degree-two defect, or with two adjacent low-degree defects and no others. This is a finite-order reduction, not a proof of Erdős #64 in general.

## 1. Two-sided separator decomposition

Choose the specified bag B, |B|≤7. In the path decomposition, every vertex not in B occurs entirely before or entirely after that bag, by the consecutive-bag property. Denote these sets L and R. There are no edges from L to R. Take the subgraph on L∪B, deleting all edges internal to B, and the corresponding subgraph on R∪B. Every vertex outside B still has its full degree, which is at least three. Both are triangle-free and forbid the three dyadic lengths. Both have width-six rooted path decompositions ending at B (reverse the right-side portion). Pad the boundary with unused isolated slots if needed.

Pass 148's independently audited ordinary closure therefore describes both rooted partials exactly: every internal vertex is forgotten with degree≥3, the boundary is never charged that condition, and edges inside the boundary are delayed. From its acyclic 1,851-state transition graph, let d(S) denote the longest number of forget operations from the empty state to the exact profile S. All 6,170 transition edges are included in computing d. Each side has at most d(S) internal vertices; max d=18. Hence a preliminary bound is 18+18+7=43.

## 2. Stronger two-sided compatibility census

For each ordinary profile S and each pair of boundary labels u,v, extract the mask P_S(u,v) of actual simple u-v path lengths ≤15 that avoid every other boundary label. These are exactly the single-pair records with empty interior boundary occupancy. They express existence of a physical path, not a formal walk. If two sides are glued at a common bag with some bijection of the seven labels, then any such path on one side and such path on the other with the same endpoints intersect only at those two endpoints. They form a simple cycle of length equal to the sum. This is true regardless of other edges within the boundary. Thus a necessary compatibility condition is that no pair of these masks sums to 4, 8 or 16. Checking only these two-path cycles is a relaxation; no assumption that they are the only possible cycles is made.

For each unordered pair of ordinary profiles with d(S)+d(T)≥30, use all 7! = 5,040 bijections, including slot permutations that could be excluded by degree vectors or boundary padding. A single physical two-path cycle suffices to reject each. Counts:

| Sum of maximal forget depths | Unordered profile pairs | Bijections tested | Survivors |
|---:|---:|---:|---:|
| 36 | 1 | 5,040 | 0 |
| 35 | 6 | 30,240 | 0 |
| 34 | 53 | 267,120 | 0 |
| 33 | 304 | 1,532,160 | 0 |
| 32 | 1,449 | 7,302,960 | 0 |
| 31 | 5,392 | 27,175,680 | 0 |
| 30 | 16,466 | 82,988,640 | 0 |
| Total | 23,671 | 119,301,840 | 0 |

The census was executed in exact integer masks using the full 1,851-state closure and its exact longest-depth vector. It allows all root degree patterns. In particular no unordered pairing or labeling in the tested depth range survives. Therefore any physically compatible rooted pair has d(S)+d(T)≤29, proving |V(G)|≤29+7=36. This is an upper bound, not a claim that order 36 is attainable. There is no claim on joins of depth sum ≤29 or on defect sets that cannot occur in a common bag. The one-defect case uses any bag containing the defective vertex; an adjacent pair uses a bag containing their edge. All other needed assumptions are explicit.

Replay: `node PathwidthSixTwoSided.js 30` (no third-party dependencies). The source recomputes the entire ordinary state closure and longest-depth vector, and then performs the exact pair census above. Pass 148 provides the independent literal physical audit of the ordinary closure; this pass's two-sided logic uses only single physical path records. No Lean certification asserted.

## 3. Exact star screening and width-seven exploratory work

The expensive edge-by-edge star option loop can be screened with the old single-path records before generating new path families. A new forbidden simple cycle uses one or two edges of the star centered x (a simple cycle cannot use three). One spoke x-u is forbidden exactly when an old x-u path has length D−1. Two spokes x-u,x-v are forbidden exactly when an old u-v path avoiding x has length D−2. The old single-path interior mask explicitly records whether x is used. Precompute bad single neighbors and incompatible pairs; discard a star if it contains either. This is exact for D in {3,4,8,16} (or the selected dyadic targets), and the unchanged edge-by-edge construction checks every surviving star. The optimized replay is [PathwidthStarScreen.js](PathwidthStarScreen.js).

Width six reproduced the complete 1,851 states, 731,630 candidates, 7,249 accepted stars, 6,170 unique transition edges, acyclic graph and longest depth 18. The width-seven (eight-slot) target-16 triangle-free all-degree baseline stopped after 180,158 ms with 5,400 expanded, 10,230 discovered, 5,015,584 candidates, 47,236 accepted and no complete counterexample. With the exact screen, an exploratory run reached at least 29,001 expanded, 45,778 discovered, 27,521,179 candidate stars and 187,632 accepted (depth 12) before the execution session was interrupted. No completed graph had appeared in the logged prefix. These width-seven numbers are **partial progress only**, not closure or a theorem; the interrupted run's final state was not recovered.

The practical next question is whether the two-sided boundary exclusion can be lowered further, or whether the accelerated width-seven search can actually close. The unrestricted problem remains open.
