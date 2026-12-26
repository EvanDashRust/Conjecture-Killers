# Pass 150 — Exact triangle-free pathwidth-six one-defect theorem

**Theorem (finite-state, arbitrary maximum degree).** Every finite simple triangle-free graph of pathwidth at most six with exactly one vertex of degree two and all remaining vertices of degree at least three contains a simple cycle of length 4, 8 or 16. Consequently the triangle-free one-defect reduction of Erdős #64 cannot remain within pathwidth six. This is a strict extension of Pass 148's ordinary minimum-degree theorem and Pass 149's finite-order defect bound. It is not an unrestricted solution or a Lean certification.

## 1. Rooted split and exact alternating-cycle test

Take any width-six path-decomposition bag containing the defective vertex q. Split at this bag B (size≤7), keep the left and right pieces including B, and delete the edges contained entirely in B until final assembly. Each side has an ordinary rooted width-six partial graph: the nonboundary vertices retain their full degree ≥3. Reverse the right decomposition. The two side interiors are disjoint and the ordinary state closure of Pass 148 applies. Pad B with isolated slots.

The independently audited ordinary bank has 1,851 states, a DAG of 6,170 transitions, maximal forget depth 18, and exact profile records for all physically mutually vertex-disjoint path systems of total length ≤15. The longest-depth vector bounds each side's actual interior order; no assumption on shortest representative order is needed.

For the two-side union before internal bag edges are added, every simple cycle not wholly in a side uses at least two switches of side at distinct boundary labels. The restriction to each side is a nonempty system of paths, with matching on the same switch set, with interior boundary occupancy disjoint from the other system. Conversely, take any pair of such physical path systems having:
- exactly the same endpoint label set;
- disjoint interior boundary occupancy;
- connected union of the two endpoint matchings.

The union is a physical simple cycle: every switch has exactly one path from each side, the other boundary sites are not shared, and side interiors are disjoint. The union of two matchings may have parallel abstract edges in the one-pair case; the underlying paths are physically distinct and have length≥2 because internal bag edges are delayed. Exact total lengths add. Thus C4, C8 and C16 are forbidden precisely when these matching/occupancy conditions and a dyadic sum coexist. A triangle cannot use both sides without a bag edge, because every boundary-to-boundary path on each side has length at least two. There are 1,722 shapes and 13,293 ordered compatible shape pairs under the matching/occupancy and connectedness test.

The high-depth exclusions of Pass 149 and its addendum already reject every pair with longest-depth sum ≥20 by even the weaker no-other-boundary single-path test. At sum 19, the exact full alternating-cycle test now exhausts all 106,972 unordered profile pairs, 4,957,570 assignment recursion calls, and all 34 bijections surviving the weaker test; none are compatible. The one relaxed survivor reported previously is therefore rejected. Sum 18 has compatible unfinished unions; the empty side paired with a deepest ordinary state is one. This also improves the common-bag defect order bound to 25, even without final degree requirements.

## 2. Exact union of path-system profiles

For a pair of compatible sides, map the left boundary labels to the right labels. Retain all path systems from either side alone, and consider every pair of path-system records, one per side. They can combine only if neither side's interior boundary labels are used anywhere by the other. Shared endpoints may be identified, yielding paths with endpoint set the symmetric difference of the old endpoint sets; shared endpoints become interior sites. Trace components of the union of the two matchings; discard any combination that contains a cycle component. A valid component has exactly two surviving endpoints. This gives the exact new pairing and interior mask. Convolve total length masks, truncate at 15.

Removing the edges belonging to either side from any actual union path system gives exactly one of these pairs, up to trivial isolated fragments, which need not be represented. Conversely every accepted record corresponds to a physical disjoint family since the two side interiors are disjoint. The transition table contains 148,050 ordered compatible path-system shape pairs; the length truncation is exact for all subsequent short-cycle tests, since added edges have positive length.

This is also an exact edge-addition rule: an ordinary new root edge is a one-pair system of length one, and the same joining rule updates all linear forests. Before adding that edge, reject if an existing simple path between its endpoints has length D−1 for D∈{3,4,8,16}, with any interior boundary occupancy. Such a path produces precisely the prohibited simple cycle using the new edge.

## 3. Exhaustive final bag-edge completion

Enumerate every unordered pair of ordinary states with longest-depth sum 0 through 18. Use exact recursive relative label assignment; the no-other-boundary pair test rejects a partial permutation only if every extension would contain a dyadic cycle. Empty slots in either state are physically isolated and interchangeable. Assign all nonzero left slots first, use the least available right zero slot when choosing a right zero, and map the remaining left zero slots in increasing right-label order. These are pure independent isolated-label symmetries, not a degree restriction. The exact full alternating-cycle test rejects all other incompatible joins.

For each compatible join, sum boundary degrees with clipping at three. Every positive-degree slot is actual. Zero slots are physically identical; enumerate every possible count of actual zero slots (others stay absent), and each candidate actual q with current degree ≤2. Set its target degree exactly two and all other actual bag sites' target degree at least three. The root graph may contain any subset of the 21 possible bag edges; there are no existing bag edges at this point. Search by selecting a deficient vertex and trying every still-available incident edge that does not exceed the defect's degree and does not create a prohibited cycle. If an unsatisfied vertex has fewer allowable neighbors than its deficiency, reject. If all targets are met, accept. State memoization by added edge mask is exact because the actual graph and degree vector are determined by that mask. If a legal completion exists, one of its not-yet-added incident edges can always be chosen for the selected deficient vertex; no edge between already satisfied vertices is required to meet the degree targets. In particular no valid solution is discarded by this branching rule.

Results of the complete scan (sums 0–18):
- 309,722 unordered ordinary state pairs;
- 47,185,238 relative label assignment calls, 2,813,963 isolated-slot symmetry skips;
- 1,683,595 bijections passing the weaker two-path test;
- 59,063 unions passing the full alternating-cycle test;
- 426,341 final actual-bag/defect cases;
- 467,961 root search calls and 41,620 root-edge attempts;
- **zero completed one-defect graphs**.

The higher depth sums were already excluded; every possible rooted split therefore fails. This proves the theorem over every graph order, not merely the 25-vertex bound. The ordinary state bank was independently audited in Pass 148 and re-audited during this pass from literal physical graphs.

## 4. Reproducibility and corrected audit source

- [PathwidthSixOneDefect.js](PathwidthSixOneDefect.js) computes the ordinary closure, high depth screen, full alternating-cycle test at sum 19, then the degree-two final-root completion. Set the optional TIME_CAP_MS higher on slower machines. A capped run or surviving candidate is explicitly reported.
- [PathwidthSixOneDefectResults.json](PathwidthSixOneDefectResults.json) contains executed counts by depth.
- The repository's previous literal-audit source file was found to have a malformed saved wrapper (the substantive code had not been embedded). It has been repaired with a fresh independently implemented literal-graph audit and rerun in full. The corrected [PathwidthSixLiteralAudit.js](PathwidthSixLiteralAudit.js) independently materialized every ordinary representative, checked all 259,827 records, verified absence of target cycles in those representatives, and checked all 731,630 candidate stars, 7,249 survivors, and exact closure membership; 1,851 state buckets, no mismatch. The mathematical counts are unchanged. Replay with the primary closure's `--audit-all` source as in Pass 148.

No claim for arbitrary triangles, larger pathwidth, or arbitrary two-defect bodies. The full alternating-cycle and root completion algorithms use exact integer masks and physically realizable path families, not interval approximations. The unrestricted Erdős #64 problem remains open.
