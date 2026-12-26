# Pass 172 — high-degree structural reductions and exact small-cap audit

December 26, 2026 UTC. **New necessary conditions in a minimum counterexample; general width-six frontier remains incomplete.**

## A. Splitting a high-degree vertex

Let \(T=\{2^k:k\ge2\}\). If a counterexample exists, choose one minimizing edges, and subject to that maximizing vertices (the latter is finite since minimum degree three bounds vertices by twice the edge count divided by three). For a bounded carving-width class the same extremal choice is possible. If a vertex \(v\) has degree \(d\ge6\), replace it by two **nonadjacent** vertices, assigning the incident edges according to a partition of its neighbors into parts of sizes at least three. This preserves simplicity, minimum degree, and edge count; it increases order by one. For a carving decomposition, replace the leaf \(v\) by a cherry, so width cannot increase. The split must therefore introduce a target cycle. Such a cycle cannot use just one clone: identifying that clone with \(v\) would give a simple target cycle in the original. If it uses both, its two paths through \(G-v\) are vertex-disjoint, connect distinct neighbor pairs with both pairs crossing the partition, and their lengths sum to \(D-4\) for some dyadic \(D\). Equivalently, the two cycles through \(v\) in the original have lengths summing to \(D\).

Call a matching of two disjoint neighbor pairs a **bad motif** if such physical disjoint paths exist. Every balanced neighbor split (each side size at least three) must cut both pairs of at least one bad motif. This is a necessary condition, not sufficient evidence of a graph counterexample. It uses actual simultaneous paths, not just separate pair menus.

### Combinatorial lower bounds

There are \(3\binom d4\) possible motifs. Each covers \(4(d-4)\) three-element sides (halved for unordered 3/3 when \(d=6\)), giving the usual counting bound. The graph on neighbors joining endpoints chosen from different pairs of a bad motif has independence number at most two; its complement is triangle-free. Mantel's inequality gives at least \(\binom d2-\lfloor d^2/4\rfloor\) such edges, at most four supplied by a motif, a second lower bound.

Also at least \(d-3\) motifs are necessary. Otherwise choose one pair from each motif and require it to be uncut. The graph of chosen pairs has at most \(d-4\) edges, so every component has at most \(d-3\) vertices. For \(d\ge7\), either one component has size 3 through \(d-3\), or components have size 1/2 and a union of size 3 or 4 is possible. This gives a balanced cut avoiding the chosen pair of every motif. For \(d=6\), at most two chosen edges also always allow a 3/3 cut (a size-three component, or a size-two component and an isolated vertex, or all isolated). Contradiction.

Exact set-cover enumeration of unordered balanced splits (first motif fixed by relabelling; remaining masks branched on an uncovered split, with exact coverage bounds and dominance of smaller remaining sets) gives:

| d | balanced splits | motifs | proved minimum abstract motif count |
|---|---:|---:|---:|
|6|10|45|3|
|7|35|105|5|
|8|91|210|6|
|9|210|378|at least 6; bounded search incomplete|
|10|456|630|at least 7; bounded search incomplete|

For 7, the four-motif search exhausts 694 nodes; a five-motif cover is explicit. For 8, optimized five-motif search exhausts 57,663 nodes; six-motif cover explicit. The degree-nine and degree-ten searches were time-capped and make no stronger claim. The saved results contain the concrete witnesses and exact search flags. This is an **abstract** cover problem; no physical realization is inferred.

Arithmetic screen: if two positive nondyadic lengths sum to a power of two, they have the same 2-adic valuation and their odd parts are opposite modulo four. (Equal valuations are forced; the normalized odd parts are at least three and their sum is a power at least eight.) Thus a split is safe if among paths crossing it, no vertex-disjoint pair has complementary length types. A degree-relaxed limitation of a universal splitting argument is the weighted six-rim wheel with consecutive rim path lengths 1,3,1,3,1,3 and an apex joined to the six rim marks by single edges. It has no dyadic simple cycle: rim length 12, one-to-five consecutive rim arcs plus two apex edges give lengths 3/5, 6, 7/9, 10, 11/13. Yet every 3/3 split cuts both members of some opposite rim-arc pair, producing an 8-cycle after splitting. The six internal subdivision vertices have degree two; this is not a minimum-degree-three counterexample. It shows why actual degree support cannot be dropped.

## B. Marked-core reduction at every high-degree vertex

Edge minimality implies that every neighbor of a vertex \(v\) of degree \(d\ge4\) has degree exactly three (otherwise remove the high-high edge). In \(H=G-v\), exactly those neighbors have degree two and all other vertices have degree at least three. There is no all-degree-two component: it would be a cycle of neighbors, and a two-edge subpath plus \(v\) yields a 4-cycle. Suppress the degree-two paths. Each marked core edge contains one or two neighbors of \(v\) as subdivision vertices: three consecutive such vertices would give a two-edge path between neighbors, hence a 4-cycle. Two distinct marked chains cannot meet a core vertex, for the two nearest neighbors would again form a 4-cycle through it and \(v\). No marked loop is possible (two incident marked neighbors at the same core vertex, or a repeated original edge). Thus the marked core edges form a matching, and unmarked edges are the original simple edges between branch vertices. The unmarked graph \(J\) has minimum degree at least two.

Call a core vertex marked when it is incident to a marked edge. If marked vertices \(x,y\) belong to distinct marked edges, a simple unmarked path of length four between them gives an 8-cycle through \(v\) by using the nearest neighbor along each marked chain. Therefore every marked vertex has at most one other marked vertex reachable by an unmarked simple four-edge path: only its own marked-edge partner is permitted.

**Pure marked components are triangles.** Suppose a component of \(J\) consists entirely of marked vertices. It has minimum degree two and no 4- or 8-cycle. If a longest path has length two, the component is a triangle (the endpoint's extra neighbor closes it, and any attachment extends the path). Length three is impossible: on \(x_0x_1x_2x_3\), minimum degree and no 4-cycle require chords \(x_0x_2,x_1x_3\), giving a 4-cycle. For a longest path of length at least four, take a further neighbor \(x_i\) of its first vertex \(x_0\), necessarily on the path. If \(i=2\), the two paths from \(x_4\) through \(x_3,x_2\) to \(x_1,x_0\) in reversed orders have distinct endpoints and length four. If \(i\ge3\), the chord forms a cycle of length \(i+1\), not 4 or 8; for length at least five, the two four-edge arcs from a vertex have distinct endpoints. Both cases violate the marked-vertex restriction. Hence only triangles occur.

A marked edge cannot have both endpoints in a pure triangle, because a singleton subdivision chain closes a 4-cycle with the unmarked two-edge triangle path, and a double chain closes a 4-cycle with the direct triangle edge. At most one double-marked edge can meet a pure triangle: two such edges yield an 8-cycle through \(v\) using the far subdivision neighbors (two edges to the triangle endpoints), the unmarked two-edge triangle path, and the two apex edges. A singleton-marked edge cannot connect two pure triangles: select distinct other marked edges incident to those triangles, use their nearest subdivision neighbors, one unmarked triangle edge on each side, and the central two-edge singleton chain. The result is a simple 8-cycle. The side edges can be chosen distinct since each triangle has two other incidences. Thus each pure triangle has at least two singleton marked edges leading to mixed components.

Consequently **the core cannot be entirely marked**. Otherwise all components of \(J\) would be pure triangles, every marked edge would run between them and would have to be double, contradicting at most one double edge incident to each triangle. In addition to the \(2\lceil d/2\rceil\) distinct marked core endpoints, there must be at least one unmatched core vertex. Any edge-minimal counterexample with a degree-\(d\) vertex therefore has at least \(d+2\lceil d/2\rceil+2\) vertices (\(2d+2\) for even \(d\), \(2d+3\) for odd \(d\)). This is a strict refinement of the basic distance-two count; the unmarked mixed-component case is not ruled out.

## C. General width-six continuation and small caps

The exact bitset grammar resumed from 29,001 states / cursor 360 and reached **39,001 states / cursor 421** (cut sizes 3–6: 6, 158, 3,258, 35,579). Stage: 23,775 state pairs, 83,987 pair-cuts, 34,864 count and 36,815 Hall rejects, 272,937 CSP nodes, 227,121 two-cross and 943 four-cross prunes, 2,172 equivalent assignments, 51,585 accepted, **10,000 new**, 41,585 dominated, 185 retired-pair skips. The state cap stopped the search; no empty state encountered. All 39,001 raw/signature hashes were restored, including 23,000 appended to the original 16,001 bank; all 1,140 prior retirement maps rechecked. No conditional terminal skips yet.

Separately tested **every current bank representative** against all degree-valid assignments of up to three new cap vertices, with width at most six stubs: a single vertex, two isolated vertices, two adjacent vertices, a three-vertex path, or a triangle (the other 3-vertex cap graphs need more than six stubs to give minimum degree three). Exact cap path-family masks come from simple paths on the small graph, with simultaneous paths vertex-disjoint. After rejecting duplicate physical edges and single-pair target cycles, evaluate all surviving full joins using the exact multi-cross grammar. This is not an exhaustive search of all larger caps or all graphs. Results on final 39,001 bank:

| cap | labelled assignments tested | larger-cross rejects after pair screen | accepted empty |
|---|---:|---:|---:|
|single vertex|39,001|0|0|
|two isolated|355,790|8|0|
|adjacent pair|922,529|4|0|
|three-vertex path|3,784,665|0|0|
|triangle|3,284,514|0|0|

All 12 larger-cross witnesses were rechecked with the exact join routine. The 29,001-state precursor also had zero accepted closures across all cap classes. This accelerates detection of any small-cap completion in unexpanded rows without equating that with full closure.

## Reproducibility

- [HighDegreeSplitAndCapAudit.js](HighDegreeSplitAndCapAudit.js), default restores latest checkpoint and audits caps; --splits recomputes exact split cover for degrees 6–8; --probe9 bounded probe; --continue seconds cap advances the general grammar.
- [GeneralCarvingSixBitset39001Delta.json](GeneralCarvingSixBitset39001Delta.json) stores the next 10,000 parent derivations separately (combine with [29,001 mixed checkpoint](GeneralCarvingSixBitset29001.json) and its [16,001 base](GeneralCarvingSixCSP16001.json)).
- [Pass172Results.json](Pass172Results.json) exact split witnesses, cap results and verified frontier statistics.

No Lean verification, unrestricted proof, or width-six closure. Next: exploit the marked-core mixed components and actual split-path support; continue the exact general frontier without conflating finite cap tests with closure.
