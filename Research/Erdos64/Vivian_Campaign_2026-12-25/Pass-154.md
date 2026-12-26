# Pass 154 — complete triangle-free treewidth-six theorem and sharp rooted order bound

**Theorem A.** Every nonempty finite simple triangle-free graph of treewidth at most six and minimum degree at least three contains a simple cycle of length 4, 8 or 16. There is no upper degree restriction.

**Theorem B.** Every triangle-free finite simple graph with no C4/C8/C16 admitting a width-six tree decomposition in which all vertices of degree less than three lie in one bag has order at most 25. Equivalently a rooted ordinary partial of width six with all nonboundary degrees at least three has at most 18 interior sites. For the delayed-edge ordinary partial itself, the number of nonisolated vertices is at most 24; final internal bag edges may activate a previously isolated slot.

These are finite-state computational theorems beyond the previous triangle-free treewidth-five and pathwidth-six results. They do not imply the unrestricted conjecture, which remains open.

## 1. Complete exact join/forget closure

The rooted tree-decomposition formalism is as in Pass 151: seven bag slots, no internal bag edges until the endpoint forgotten earlier toward the root is processed; every forgotten vertex has full degree≥3; join children along common bag with disjoint interiors. Every state stores degree clipped at three and exact mutually vertex-disjoint path-system total length masks through 15, with matching and interior occupancy. The exact star/forget and join transitions were proved earlier. A completed nonempty graph corresponds to a state with every nonzero boundary degree three and no remaining degree deficiency; no such state is permitted in a successful closure.

Pass 152's label-double-orbit quotient and Pass 153's single-turn propagation were used. In the final stage the following exact pair-count prefilter makes the search many times faster. There are 21 unordered boundary pairs. For each length l, count how many pairs have a length-l path avoiding all other boundary sites in state A, and how many have a length D−l path with any boundary occupancy in B, D∈{3,4,8,16}. If these counts sum to more than 21, then every bijection maps some pair from the first set into the second. The physically disjoint interiors and one empty boundary interior mask make a simple cycle of length D. Repeat with A and B exchanged. This is a necessary incompatibility condition invariant under label relabeling; every pair not excluded is still processed by the exact orbit/propagation and alternating-cycle join tests.

The resumed run closed at 6,174 canonical states. A **fresh complete run from the empty state** using the final count screen reproduced all 6,174 canonical-state parent hashes in identical order, with the following exact counts:

- 6,174 states, all expanded; 2,214 first discovered by star/forget, 3,959 by join, plus empty.
- 2,548,613 candidate stars, 11,510 accepted.
- 19,056,051 unordered nonempty state pairs, all processed.
- 18,609,217 pairs rejected by the exact pair-count prefilter.
- 2,282,067 label recursion calls on pairs not rejected, 6,845 joins surviving the strong single-turn screen, 4,934 full allowed join orbit representatives.
- Zero completed graphs, no time cap, exact closure in 88.341 seconds on the execution used here.

The empty state is join identity and does not yield an extra state; every other unordered pair, including self-pairs, is processed at election of its later-discovered state. Thus any nice rooted tree decomposition of an arbitrary finite graph is covered. The complete closure excludes every hypothetical counterexample in this graph class, proving Theorem A.

## 2. Rooted order bound from all productions

Record 9,924 distinct accepted star state transitions and all 4,934 accepted join orbit productions. A star/forget increases interior count by one; a join sums the interior counts since only the boundary is shared. Relative join orbits share the same canonical successor, so one representative of each exact orbit is sufficient for this recurrence.

Start d(empty)=0, other states −∞, relax d(B)≥d(A)+1 for every star and d(C)≥d(A)+d(B) for every join. The exact vector converged after 16 rounds with maxima 1,2,4,7,10,12,14,15,16,17,18,18,18,18,18,18. This fixed vector inductively bounds every finite decomposition derivation, even those using repeated joins. Hence every rooted ordinary partial has at most 18 interior sites plus seven boundary sites, proving ≤25. Maximizing d(state) plus the number of positive-degree boundary slots gives 24, so the nonisolated portion of the delayed-edge partial is ≤24. Physical representative state 6076 has 18 interior sites and six degree-one boundary sites (order 24), attaining that auxiliary bound. Add one unused root slot and connect it by a single leaf edge to an existing root; the extra edge creates no cycle, the root bag still has only seven sites, and all deficient sites remain there. Thus order 25 is attainable even with all vertices nonisolated when final bag edges are allowed.

## 3. Reproducibility

[TriangleFreeTreewidthSixComplete.js](TriangleFreeTreewidthSixComplete.js) runs the fresh complete closure and all-production order calculation, with no third-party dependencies. [Exact results](TriangleFreeTreewidthSixCompleteResults.json). The earlier independent literal audit covers the complete triangle-free treewidth-five instance of the same transition logic, plus the full width-six pathwidth bank. A separate full literal physical audit of the new width-six tree-decomposition bank is still in progress; it is not claimed at this point.

All 6,174 canonical parent derivations and state checksums are archived in the 11 parts indexed by [TreewidthSixClosureParents-Manifest.json](TreewidthSixClosureParents-Manifest.json). Concatenate these JSONL parts into an array of [parent,checksum] records; the resumable [count-profile engine](TriangleFreeTreewidthCountProfiles.js) accepts the JSON object {expanded:6174,parents:[...]} as its optional checkpoint argument and reconstructs every state from its recorded accepted operations. The fresh closure itself is the exhaustive theorem verification, not the small checksum alone.

The scope is triangle-free treewidth≤6, not arbitrary width or graphs with triangles. No Lean certification asserted.
