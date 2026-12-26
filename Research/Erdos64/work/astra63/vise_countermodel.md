# What simultaneous high stars and long private returns do not imply alone

This is a countermodel to a possible *intermediate* inference. It does not have the interior host degrees of [the embedded problem](bare_high_linkage.md). It works even with a longest path, all dyadic cycle exclusions, and deletion of arbitrary sparse sets of **actual** packing sites.

Fix \(d\ge 3\). Form one finite two-terminal graph as follows.

* Make two chains \(x_0,\ldots,x_d\) and \(y_0,\ldots,y_d\). Each chain link is a path of length three.
* Join \(x_d,y_d\) by a path of length \(6d\). Call the resulting \(x_0,y_0\) path the spine. It has length \(12d\).
* At each \(0\le j<d\), join \(x_j,y_j\) by d separate paths of length \(3d\). Every indicated path has a fresh interior.

Every simple \(x_0,y_0\) path through this graph has length at most \(12d\). At the two ends it either uses a single path directly between them, or must take both forward chain links. In the latter case repeat at the next pair, since the used links cannot be revisited. Crossing at j costs \(6j+3d\) and reaching the last pair costs \(12d\). This argument does not bound paths with free ends inside the graph.

Use \(b=d^4\) copies in series, identifying the last terminal of each with the first of the next. Let \(u=12d+1+d^2(3d-1)\) be the order of one copy. Add a tail of length \(3u\) at each outer end. Let A consist of the two tails and all spines in series. The graph is simple. All cycles are inside individual copies and have length divisible by three, since all links between branching sites have lengths divisible by three. There is no dyadic cycle.

A is a longest path of order \(m=6u+12db+1\). A simple path using edges of both tails uses full terminal traversals in every copy. One missing a whole tail can gain at most \(2u\) additional edges in partially visited copies, since only copies at the ends of its interval of visited copies can be partial. It loses at least \(3u\) tail edges. This also covers paths entirely in one copy or tail.

## Checks of the proposed ingredients

Use \(h=1,\ C=\varnothing,\ T=A\). The entire graph is its return core G. At \(1\le j<d\), the \(2(d-1)b\) indicated chain sites have degree \(d+2\), and are reachable by trivial disjoint paths. There are also \((d-1)b\) mutually vertex-disjoint T ears of length \(3d\), using one path at each such pair. The two fractions tend to \(1/6\) and \(1/12\), respectively. One can instead take linkage paths of length one from neighboring packing sites to the indicated sites, but then they are not trimmed to their last packing contact.

After deleting \(o(m)\) arbitrary vertices, discard every indexed pair losing an endpoint, a neighbor along a chain, or an interior site of any of its d paths. Only \(o(m)\) pairs are discarded: a vertex of one of the added open paths belongs to exactly one such pair and a chain vertex affects at most two. Each retained path is still a return. The chain neighbors are retained terminals. Thus in the new induced core these retained sites have **zero** drop in degree. Excluding \(o(m)\) terminals while keeping them physically present gives the same conclusion with the same discard. The construction also fails [bare localization](bare_localization.md). Missing fewer than \(m/20\) packing sites leaves a positive fraction of m of the high sites. Their first neighbors along the added paths are all distinct. A set containing those high sites with outside boundary at most \(m/20\) therefore has order \(\Omega(dm)\).

On the other hand a positive fraction of A, and almost all vertices of the entire graph, are bivalent. Making a 3-connected host by adding incidences requires damage at all those sites. The example need not pass any global minimum-order test. In particular no inference is made about N from this construction.

**Implication for strategy.** Neither extreme concentration, sparse-cut persistence, positive densities of diverging disjoint returns nor simultaneous exclusion of *all* dyadic lengths suffices jointly without using further conditions. Every open path in the example is rigid. The [bare branching prohibition](stretched_branches.md) under the full hypotheses would already obstruct its long bivalent strings after an appropriate cut. A proof must transfer further structure to the supports or use a direct finite comparison.
