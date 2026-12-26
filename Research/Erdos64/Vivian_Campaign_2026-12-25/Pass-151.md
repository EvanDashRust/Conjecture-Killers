# Pass 151 — sharp four-unit degree-deficit obstruction

**Theorem.** Let H be a finite simple triangle-free graph on at least three vertices with minimum degree at least one and pathwidth at most six. Suppose a single bag of a width-six decomposition contains every vertex of degree less than three. If
```
δ(H) = Σ_v max(0, 3 − degree_H(v)) ≤ 4,
```
then H contains a simple cycle of length 4, 8 or 16. No bound on maximum degree. The threshold is sharp: C5 has deficit five and no such cycle, and fits the common-bag condition. The two-vertex edge (deficit four) explains the order restriction.

## 1. Exact deficit-budget root search

Use Pass 150's complete ordinary-state bank, physical two-sided alternating-cycle filter, exact merged profiles and root edge addition. Every deficient vertex is in the chosen root bag. The two side interiors have full degree≥3 and are covered by the same 1,851 states. The high depth exclusions and 59,063 surviving unfinished joins therefore apply unchanged.

For each surviving join, enumerate the actual root set (all positive-degree slots plus every count of isolated slots) and exclude the trivial order≤2 control. We conservatively use the sum of the maximum interior derivation depths and the actual root size as an order upper bound in this exclusion; any graph of order≥3 necessarily survives this preliminary check.

The search maintains the clipped root degrees, added-edge mask, frozen boundary sites, and the total deficit spent on frozen sites. At every step:
- if all actual root vertices have degree at least one and total deficit≤4, a completion has been found;
- otherwise choose a nonfrozen vertex whose degree is less than three;
- either freeze it at its present positive degree, spending its remaining deficit, or try each legal incident root edge to a nonfrozen site. Only edges that avoid forming C3/C4/C8/C16 are allowed; use the exact path-family edge update.
- reject if the spent budget plus the sum of the unavoidable remaining deficits exceeds four. For each unfrozen site, its unavoidable deficit is max(0, current deficiency − count of currently legal incident edges). If a site has degree zero and no legal neighbor, reject. These are necessary conditions, not approximations that can exclude an actual extension. A frozen site never receives another edge.

The added-edge mask and frozen mask determine the degree vector, profile and spent budget for a fixed join and actual root set, so memoizing them is exact. Given any feasible completion, when a deficient site is chosen either it has an as-yet-unadded incident edge of the completion, which occurs among the allowed branches, or its degree is final and the freeze branch is valid. Edges between two already-satisfied sites are never needed to meet the deficit budget; removing such extra edges cannot lower their already achieved degree or create a cycle. Thus every feasible completion has a branch.

The complete run reproduced 309,722 unordered profile pairs, 1,683,595 weak-screen bijections and 59,063 exact compatible unfinished joins. It checked **64,454 actual-root configurations**, 222,355 root search calls and 100,585 root-edge attempts. **Zero winners**, no time cap. This primary exact deficit search is a generalization of earlier audited fixed-defect completions, not a new independent physical audit of all deficit-budget branches.

## 2. Consequences

- A triangle-free minimum-degree-three width-six graph has a C4/C8/C16 avoiding any pair of marked edges whose endpoints all occur in a common bag. Delete the edges; minimum degree remains at least one, deficit is at most four, and any newly deficient vertices occur in that bag.
- In triangle-free width-five graphs, the same conclusion holds for any two incident marked edges: choose a bag containing one edge and extend the interval of the third endpoint to that bag. This adds at most one slot (width≤6). In triangle-free width-four graphs it holds for any two marked edges by extending the intervals of the other two endpoints to the first edge's bag.
- For a triangle-free minimum-degree-three graph G with no C4/C8/C16, let H=G[S] be a connected induced shore of order at least three with at most four cut edges. Then H cannot have a width-six path decomposition containing all endpoint sites of those cut edges in one bag. Indeed H has minimum degree≥1 by connectedness, and its degree deficit is at most the number of cut edges, since original degrees are at least three. The theorem gives a contradiction. This is a rooted small-cut obstruction, not a universal pathwidth bound.

Replay: [PathwidthSixDeficitFour.js](PathwidthSixDeficitFour.js), [results](PathwidthSixDeficitFourResults.json).

## 3. Independent audit of the previous marked-edge theorem

Separately, the Pass 150 nonadjacent common-bag two-defect completion was fully replayed with its literal graph verifier rather than the merged profile root search. All 59,063 compatible unions were materialized as actual disjoint interiors with common boundary. The independent search checked every one of the 1,205,444 actual-root/two-defect configurations, with 1,443,564 physical search calls and 238,120 literal edge attempts: zero winners. Repeated sampled checks physically confirmed 812 rejected joins, 609 accepted joins, and 228,589 merged path-system records. Thus the earlier marked-edge theorem now has the same all-root-completion physical audit as the single-defect theorem. Replay [PathwidthSixTwoDefectLiteralAudit.js](PathwidthSixTwoDefectLiteralAudit.js), [audit results](PathwidthSixTwoDefectLiteralResults.json).

The unrestricted problem remains open; no Lean certification is asserted.
