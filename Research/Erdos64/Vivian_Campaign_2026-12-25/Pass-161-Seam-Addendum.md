# Pass 161 addendum — exact two-bag seam capacity and connected-cut threshold

This is a complementary decomposition shortcut suggested by an independent internal research pass and independently extended here. It requires the *whole* glued physical graph to be triangle-free, unlike the more general path-menu cut results.

Let a bipartite simple cut graph K have endpoint sets A,B, sizes a,b, no isolated vertices on these sets. Each endpoint set is contained in one bag of a supplied width-six shore decomposition. Clique up A and B for bookkeeping (not in the physical graph). A decomposition of their co-bipartite seam can be restricted to a path between bags containing the two cliques: any vertex occurrence along this path is an interval containing its corresponding end, and an edge witnessed off the path is also witnessed at the path attachment. Thus it suffices to use a path beginning with A and ending with B.

In a normalized seam path, remove A vertices one by one, introducing exactly the needed right vertices before removal and retaining those right vertices to the end. After removing prefix S, the next left vertex x requires a bag of size a−|S|+|N(S∪{x})|. This is necessary because the unremoved left vertices and all right neighbors of removed/next vertices must coexist at that step; it is sufficient by constructing those bags and appending the final B bag. Hence the exact minimax subset recurrence is
D(∅)=a,
D(T)=min_{x∈T} max(D(T−{x}), a−|T|+1+|N(T)|).
The seam capacity is max(b,D(A)); recording minimizers gives an explicit bag schedule. For capacity<=7, glue the supplied shores along this path, obtaining a width-six decomposition. The audited Pass 154/155 theorem gives a C4/C8/C16 in a globally triangle-free minimum-degree-three physical graph. Seam failure only rules out this co-bag gluing method, not a width-six decomposition of the physical graph by other means.

## Connected incidence graph: sharp edge-count threshold

Enumerate all nonempty sorted row-neighborhood masks up to a<=b<=6, with positive column degrees and prescribed edge count. These are representation counts (right vertices still labelled), not unlabeled isomorphism counts. The original independent pass checked sizes 7–9; this extension checks through 12. A separate feasible-prefix search with a separate connectivity traversal agrees on every connected count and failure count.

| Edges | Representations | Seam capacity >7 | Connected | Connected failures |
|---:|---:|---:|---:|---:|
| 7 | 4,431 | 0 | 801 | 0 |
| 8 | 19,543 | 15 | 4,188 | 0 |
| 9 | 72,859 | 400 | 22,241 | 0 |
| 10 | 230,248 | 5,370 | 95,298 | 0 |
| 11 | 620,437 | 45,988 | 375,294 | 0 |
| 12 | 1,438,007 | 265,558 | 1,094,991 | 118,552 |

For fewer than seven edges, the bipartite cut has endpoint sizes or total edge count sufficiently small for a capacity<=7 schedule. More explicitly, when removing left vertices in order of nondecreasing degree, the ith prefix has sum of degrees <=floor(i*k/a), hence the maximum bag size is bounded by max(b,max_{i=1..a}(a-i+1+min(b,floor(ik/a)))); for k<=7 and a,b<=6 the bound with the better side orientation is <=7. At eight edges, all 15 failures are isomorphic to K2,2 plus four isolated edges; at nine edges all failures are disconnected, with at least two isolated-edge components, in the original audit. The new sharp connected result is that **every connected seam with at most six endpoints per side and at most 11 edges has capacity at most seven**. At 12 edges K2,6 is a connected witness of failure: before either left vertex leaves, all six right vertices and both left vertices coexist (capacity eight). This extends the shortcut to arbitrary surplus 10/11-edge connected cuts under its endpoint/bag/global-triangle-free hypotheses.

## Two analytic controls

* **Every forest seam has capacity at most max(a,b)+1.** Assume a<=b. During removal let r be the number of left vertices remaining and s the number of as-yet-unintroduced right vertices. Maintain s>=r. The residual bipartite forest has at most r+s-1 edges when r>0. Some remaining left vertex has at most s-r+1 new right neighbors: otherwise the edge count is at least r(s-r+2)>=r+s, contradiction. Removing that vertex after introducing its new neighbors keeps s>=r and the bag size at most b+1. Repeat. In particular balanced connected 6+6 seams with 11 edges are trees, and the conclusion follows without enumeration.
* **Perfect matching characterization at the first possible capacity.** In a balanced seam a=b=t possessing a perfect matching, capacity<=t+1 iff the perfect matching is unique. Identify matched pairs, and form a directed graph on them with arc i->j for each nonmatching cross edge from left i to right j. For a prefix T, N(T) contains its |T| matched partners. Thus the threshold requires a prefix ordering with no arc from T to its complement. Such an order exists iff the directed graph has no cycle (reverse topological order). A directed cycle is precisely an alternating cycle, which yields another perfect matching, and conversely the symmetric difference of distinct perfect matchings contains one. This analytic equivalence is independent of the finite census.

Replay: `node RootBagSeamCapacityAudit.js` generates the counts and independent connected scan. The JSON includes concrete failure examples and bag-capacity histograms. This does not prove that an arbitrary minimum host has a connected small seam or the requisite rooted decompositions.
