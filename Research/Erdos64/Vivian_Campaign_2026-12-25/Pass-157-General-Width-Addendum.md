# Pass 157 addendum — general treewidth-four rooted order and small-deficit classification (triangles allowed)

The general (not necessarily triangle-free) treewidth-four Erdős–Gyárfás computational result already exists in the repository. The upgraded 32-bit exact profile engine independently reproduces its 6,742-state closure, using forbidden cycle lengths 4, 8, 16, 32. We then examine the complete rooted production recurrence and final bag deficits. These additional rooted conclusions do not assume triangle-freeness.

**Theorem.** Let H be a finite simple graph with no C4/C8/C16/C32 admitting a tree decomposition of width at most four in which all vertices of degree below three occur in a common bag. Then |V(H)|≤35. If H is nonempty with minimum degree at least one and total degree deficit δ=Σ max(0,3−degree) at most four, then:
- δ≤2 is impossible;
- δ=3 entails |V(H)|≤15;
- δ=4 entails |V(H)|≤30.

All three positive order bounds are sharp in the rooted class, with the δ=3 and δ=4 bounds attained by connected examples. Arbitrary maximum degree is allowed.

## 1. Exact 32-bit closure

The same delayed-edge rooted tree decomposition formalism uses five bag slots (110 path-system shapes) and all total lengths through 31. The path-mask operations use unsigned 32-bit integers and positive-length Minkowski sums truncated at 31. For forbidden length D, reversal of a 32-bit mask and appropriate shift gives exactly the complementary lengths D−l. The count screen, strong one-side-no-other-boundary path filter, automorphism quotient and exact join/forget rules are unchanged except the target set and cutoff. The 32nd cycle length is tested by an old length-31 path on adding a new edge. Triangles are not forbidden.

The complete fresh run reproduced 6,742 canonical states, all expanded; 433,713 candidate stars and 8,893 accepted, 22,723,911 nonempty unordered join pairs, 21,830,569 count-screen rejects, 4,103,031 label recursion calls, 5,583 screened and 4,763 accepted reduced join labelings. No completed graph. Repeated fresh runs produced the same counts.

Record 7,841 distinct star state transitions and all 4,763 accepted join productions. The interior-count recurrence settles after 13 rounds, with maxima 1,2,4,7,10,13,18,26,28,30,30,30,30. Thus the actual rooted partial has at most 30 forgotten interior sites, plus five root sites. State 6340 has a physical 35-vertex representative with five deficient boundary labels, so order 35 is sharp. This bound includes graphs obtained by subsequently adding bag-internal edges (which do not increase order). We do not claim that all rooted ordinary states are triangle-free.

## 2. Exhaustive final bag completion

Root at the common deficient bag, delay its internal edges, and take the ordinary state of the resulting partial. Enumerate each possible actual root set (every optional count of isolated slots), and every legal subset of at most ten root-internal edges in increasing edge order. Before adding a root edge, the exact profile test rejects old simple endpoint paths of length 3,7,15,31. At each allowed partial set with positive degree at every actual site, compute total deficit from the clipped boundary degrees, and upper order from the maximal interior derivation count plus the actual root size.

The complete census visited 9,110 actual root-set choices, 22,483 legal partial root-edge configurations and 13,373 legal edge additions. In all 1,114 eligible δ≤4 configurations: none had δ=0,1,2; 109 had δ=3 (maximal order 15), 1,005 had δ=4 (maximal order 30). The same entire census was independently repeated on literal physical representatives, checking every new edge by direct old-path DFS with two-word vertex occupancy masks and reproducing all counts and maxima. Because the exact ordinary path-family profiles determine all later root-edge additions and degree changes, the root-edge test applies to every derivation of that state; the independently computed maximal interior recurrence supplies a valid order bound.

State 212 has an actual connected 15-vertex representative with δ=3; state 4820 has an actual connected 30-vertex representative with δ=4; neither needs additional root edges. Direct DFS checked both, and the 35-vertex state-6340 witness, for absence of all four target lengths. Thus the maxima are physically attained. [Concrete witnesses](GeneralTreewidthFourRootWitnesses.json).

## 3. Consequences

- Any marked edge of a minimum-degree-three graph of treewidth≤4 can be avoided by a simple cycle of length 4,8,16 or32, without triangle-freeness: delete it, acquire total deficit≤2 and its endpoint bag still exists.
- For a connected induced shore in a minimum-degree-three graph with no power-of-two cycle, its internal deficit is at most the cut size. If its supplied treewidth-four decomposition lets every deficient vertex occur together in a bag, then a 3-edge shore of order≥16 or 4-edge shore of order≥31 is impossible (for cubic graphs, deficit equals cut size). In noncubic graphs a lower deficit only strengthens the exclusion. Apply the add-only bag-repair test from this pass at maximum bag size five.
- These are bounded-width conclusions. General arbitrary-width, higher-width triangular cases and supply of a global decomposition remain open.

Replay:
```
node GeneralTreewidthProfiles.js 5 32 > tw4-general.json
node GeneralTreewidthFourRooted.js tw4-general.json
```
[Counts](GeneralTreewidthFourRootResults.json). Full independent literal root completion was executed; the ordinary general bank reproduces the prior independently developed state-count result, but an additional complete independent literal audit of all its join rejections is not asserted here.
