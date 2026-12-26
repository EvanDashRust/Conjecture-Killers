# Pass 175 addendum — marked paths force an 8-cycle

Strengthen the finite marked-core support bound of [Pass 174 addendum](Pass-174-Addendum.md). Use its notation: edge-minimal target-free graph, high vertex v, marked edges after suppressing degree-two neighbors of v, unmarked graph J, marked endpoints M, unmatched sites U with t=|U|. Distinct marked edges have disjoint endpoints and paths. Each marked chain has one or two suppressed neighbors of v, and a four-edge unmarked path between marked endpoints of different marked edges gives C8 using their nearest neighbors.

**New local lemma.** There is no simple four-edge unmarked path \(x_0,x_1,x_2,x_3,x_4\) all of whose vertices are marked. In fact:

1. The endpoints must be partners on the same marked edge. Otherwise the nearest boundary neighbors and v close C8 on that path.
2. That marked chain must contain just one suppressed vertex u: if it contains two, start at v and use the far neighbor and the near neighbor to reach x0 in three edges. Continue on the first three path edges to x3 and return via its nearest neighbor (on a distinct mark) to v in two edges. This forms C8.
3. Let a,b be the nearest suppressed neighbors of x1,x3. If a≠b, the eight-cycle is \(x_0,x_1,a,v,b,x_3,x_4,u,x_0\). If a=b, the side mark is a singleton between x1,x3. Let z be the nearest suppressed neighbor on x2's distinct mark. Then \(v,z,x_2,x_1,a,x_3,x_4,u,v\) is a simple 8-cycle. In both cases the matching of marked chains and the distinct path vertices guarantee physical simplicity.

Thus the induced marked graph has longest simple path at most three edges. A connected component is a star or double star if acyclic; if cyclic its only possible cycle is a triangle. Every outside vertex must attach directly to the triangle (a longer approach gives a path of four edges), to at most one triangle vertex (else C4), and must be a leaf (an edge between two outside vertices gives a four-edge path). Leaves may attach at only one triangle vertex, by the same four-edge path restriction. Therefore each component is a star, double star, or a triangle with leaves at a single vertex.

For a nontrivial marked component inside a mixed component of J, let r be its number of distinct unmatched neighbors. It has at most \(2r+2\) vertices: a star has at most r leaves; a double star at most 2r since an unmatched vertex cannot meet two leaves with the same center (C4); a triangle with leaves has at most r leaves and three triangle vertices, with r≥1. A two-vertex component also satisfies the bound. Each unmatched vertex meets at most two nontrivial components, by the earlier four-edge path endpoint restriction (use a two-edge extension into each of three components). Thus the sum of their r values is at most 2t, and their number is at most 2t. Total vertices in nontrivial mixed marked components ≤8t. The singleton auxiliary-graph argument from Pass174 still gives at most t singleton components. Mixed marked total ≤9t. Pure triangle components require at least two distinct singleton marked edges each leading to mixed marked vertices, so their total marked count is at most 3(9t)/2. Consequently
\[
              2|M|\le45t,\qquad d\le |M|,\qquad
                 t\ge\lceil 2d/45\rceil.
\]
This improves the prior d/803 linear bound. In particular \(|G|\ge1+d+2\lceil d/2\rceil+\lceil 2d/45\rceil\). These unmatched vertices have distance at least three from v in the connected counterexample. No disjoint support across different high vertices is assumed.

Independent finite local control enumerated all 26 partial matchings of a five-mark path (unmatched vertices paired to private outside core endpoints), with every combination of one/two suppressed vertices on the marks: 312 physical systems, all 312 contain C8, including 126 with C4 as well; no misses. This checks a necessary local subgraph pattern, not realizability of a minimum-degree-three host.

## General width-six continuation

From 46,547 / cursor501 to **49,350 / cursor570** (2,803 additional), cuts 3–6:6/159/3551/45634. Stage36,243 pairs,130,133 pair-cuts;67,453 count,54,854 Hall rejects;132,108 CSP nodes,74,056 pair and195 four-conflict prunes,1,068 equivalent assignments;28,334 accepted,25,531 dominated,1 retired-row and223 retired-pair skips. Time cap incomplete, no empty state. All 49,350 raw/signature hashes restored (33,349 appended), all 1,140 prior cover maps and 12 multi-cross cap witnesses rechecked. Exact small-cap audit across all representatives: 49,350 single,456,340 two-isolated,1,176,837 adjacent-pair,4,844,835 three-path and4,196,795 triangle assignments; zero accepted empty, eight/four larger-cross rejects. Conditional terminal skips not yet used.

[FiveMarkAndFrontierAudit.js](FiveMarkAndFrontierAudit.js) replay (--core for local test, --continue seconds cap for general grammar), [GeneralCarvingSixBitset49350Delta.json](GeneralCarvingSixBitset49350Delta.json) latest 2,803-parent append, [results](Pass175AddendumResults.json). Combine delta with the prior 46,547,39,001,29,001 and original 16,001 files. All finite bounds and grammar frontiers are partial; no unrestricted or Lean-certified solution.
