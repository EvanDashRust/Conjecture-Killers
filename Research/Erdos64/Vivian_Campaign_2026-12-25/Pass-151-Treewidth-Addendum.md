# Pass 151 addendum — exact triangle-free treewidth-five theorem and sharp rooted deficit bound

**Theorem A.** Every nonempty finite simple triangle-free graph of treewidth at most five and minimum degree at least three has a C4, C8 or C16, with arbitrary maximum degree.

**Theorem B.** Every finite simple triangle-free graph of treewidth at most five, order at least three and minimum degree at least one, whose degree-less-than-three vertices lie together in a bag of a width-five tree decomposition, and whose total degree deficit Σ max(0,3−degree) is at most four, has a C4, C8 or C16. The deficit threshold is sharp by C5. In particular any specified edge, or two marked edges whose endpoints are in a common bag, can be avoided in this triangle-free min-degree-three treewidth-five class. A single degree-two defect is covered by any bag containing it.

Treewidth is not pathwidth. The prior Pass 150 pathwidth-six theorem does not imply either new treewidth-five statement, because treewidth five allows arbitrarily large pathwidth.

## 1. Rooted tree decomposition closure

Use a nice rooted tree decomposition (maximum bag size six). Each vertex's occurrence bags form a connected subtree. For each actual edge, the two endpoint occurrence subtrees meet, so their topmost occurrences are comparable along the root direction. Add the edge when the endpoint whose occurrence ends earlier toward the root is forgotten; the other endpoint is still in the bag. This delays all bag-internal edges. At a join, the two processed portions have disjoint interiors and exactly the common bag labels. No internal bag edge appears in either side. Thus every nice decomposition is represented using the following operations:
- introduce an isolated slot (indistinguishable from other degree-zero slots);
- add the star of an endpoint being forgotten and require that its full degree is at least three;
- join any two rooted states along a bijection of their bag labels.

Use the exact degree-clipped-at-three and physically disjoint path-system profiles from Pass 148 with six slots rather than seven. The star/forget rule is unchanged. The join explicitly checks opposite side path systems with the same terminal set, disjoint internal boundary occupancy, connected union of matchings and target length sum (Pass 150). If accepted, combine all pairs of linear-forest records with compatible occupancies and acyclic union of matchings, convolving lengths. All retained lengths are ≤15; one-side systems are retained as well. The proof of exactness in Pass 150 applies to every join, not just a two-sided path-decomposition split.

Canonically identify states only by boundary permutations, with isolated slot symmetry, exact role/length refinement and exhaustive permutations within tied classes. Every unordered pair of nonempty states is joined at expansion of the later-discovered state, including self-pairs; the empty profile is identity and adds no new state. Every new state is appended to the queue. Thus a completed fixed point encompasses arbitrary repetitions and tree-decomposition sizes. A completed nonempty state with all active degrees≥3 is a counterexample; none was found.

## 2. Exact closure and independent full physical audit

Six slots, 435 path-system shapes, 2,145 ordered cycle-compatible shape pairs and 13,500 ordered forest-compatible shape pairs. The exact closure completed with:
- 98 states, all expanded (30 newly discovered by star/forget, 67 by join, plus the empty state);
- 15,861 candidate stars, 162 accepted;
- 4,753 unordered nonempty state pairs; 474,998 label recursion calls;
- 40,776 joins passing the no-other-boundary two-path screen, 1,926 passing the full alternating-cycle test;
- no completed graph.

A wholly literal independent verifier reconstructs every representative from its saved star/forget or gluing parent operations, directly enumerates physical simple paths and mutually disjoint systems, and compares all 9,180 state profile records. It also directly checks cycles in every representative. For each legal star candidate, literal old paths determine whether a forbidden cycle is created, and accepted successors are materialized and directly recomputed. For every unordered join pair, the independent verifier enumerates relative labels under only isolated-slot symmetry, checks the weak screen by literal paths and all remaining joins by full physical simple-cycle DFS. Every accepted join's actual graph profile is freshly recomputed (222,086 records in total); exact closure membership under degree-respecting label bijections is verified.

The literal replay reproduced all 98 states, 15,861 stars, 162 accepted stars, 4,753 pairs, 40,776 weak-screen joins and 1,926 accepted joins without missing successor or completed graph. Maximum physical representative and accepted representative-join order were both 17; these are representative sizes, not a bound on arbitrary derivations. This proves Theorem A over all finite graph orders.

## 3. Sharp root deficit-four bound

For Theorem B, root the tree decomposition at a bag containing every deficient vertex. Delete bag-internal edges until final processing. The entire rooted ordinary graph then belongs to one of the 98 profiles, because every forgotten vertex retains full degree≥3. It is not necessary to split into two separate path portions.

Independently materialized representatives suffice for a root-edge completion test: their exact profiles determine all future root edge cycles and degree changes. Introduce each possible number of actual isolated boundary sites, ignore order≤2 controls, and use an actual-graph variant of Pass 151's deficit-budget search. Direct DFS of old paths determines whether each new edge makes a triangle, C4, C8 or C16. Freeze a positively degreed deficient vertex to spend its remaining deficit, or add a legal incident edge. The branching and unavoidable-deficit pruning proof is the same as in Pass 151. In all **137 root configurations**, **2,987 search calls**, **1,984 edge attempts**, zero budget-four completions. The only empty ordinary profile is the empty representative; a nonempty forgotten graph with empty active boundary would already complete a min-degree-three graph, excluded by Theorem A. Every nonempty ordinary profile has a forgotten degree≥3 vertex and hence order≥4. So excluding the trivial order≤2 cases cannot discard a graph of order≥3.

Therefore Theorem B follows. It gives marked-edge avoidance (delete one edge; its endpoint bag is present), common-bag two-edge avoidance, and the same rooted small-cut obstruction as Pass 151 for treewidth-five connected shores.

## 4. Replay and wider-width control

```
node TriangleFreeTreewidthProfiles.js 6 > tw5.json
node TriangleFreeTreewidthLiteralAudit.js tw5.json
```

Results in [TriangleFreeTreewidthResults.json](TriangleFreeTreewidthResults.json). The seven-slot (treewidth six) exploratory run stopped at 220,065 ms: 305 expanded, 671 discovered, 123,323 candidate stars (1,396 accepted), 46,079 join pairs, 40,516,659 label recursion calls, 5,193,218 weak-screen survivors, 33,396 strong-screen survivors, no completed graph. This is **not a fixed point**, so no treewidth-six theorem follows. The prior triangle-free width-six pathwidth theorem remains distinct. No Lean certification or unrestricted solution is asserted.
