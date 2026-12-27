# Rank and degree restrictions on physical shores

These are finite reductions at an unrestricted minimum-order graph G, of order m. They build on [weighted capacity](linear_pocket.md). They do not infer that every small qualifying core is bipartite or has order above an asymptotic threshold.

## Physical scope and degree slack

Use any actual bipartite subgraph K of G containing an edge, even if K omits other edges of G between its own sites. Its total truncated deficit \(b(K)=\sum(3-d)_+\) is at least four, by the capacity inequality in both directions. If K has at least two edges and exactly four units of deficit, it has no isolated vertex or leaf. Removing an isolate reduces b by three. Removing a leaf reduces it by at least one, since the neighbor loses only one incidence. In either case some edge remains, contradicting the lower bound on the remaining deficit. A single edge by itself is an exception to that pruning argument. Thus any bipartite test with at least two edges and deficit at most four must give a four-bivalent graph.

Use an edge-minimized unrestricted minimum for the statements about independence of high sites, or assume that property on K itself. High sites of G are independent by deleting the edge between two of them if present. A site high in K is also high in G.

Here are direct applications.

* If X is a connected graph of minimum degree at least two with two bivalents and all other degrees at least three, and deleting one edge makes X bipartite, that edge has two cubic nonsocket ends. An endpoint of degree at least four would absorb the loss for free, giving deficit at most three. A bivalent endpoint would become a leaf. Thus all high sites of X remain high in the crossing graph, and every restriction below applies.
* With three bivalents, if a bipartizing edge is incident with a high site, the other endpoint must be an ordinary cubic site by the same argument, and the resulting four-defect graph faces the same tests. The original high endpoint can become cubic.
* More generally take any physical subgraph X and any bipartizing deletion set D, with at least two retained edges. Charge the additional losses exactly by
\[
 b(X-D)= b(X)+
       \sum_{v\in X}\big(d_D(v)-(d_X(v)-3)_+\big)_+ .
\]
If this total is at most four the tight tests below apply. In particular they apply directly to a bipartite shore behind four cut edges that has at least two internal edges. The truncated deficit of such a shore is at most four by minimum degree in G. In the equality case every lost incidence is charged, so the four cut ends in the shore must be distinct cubic sites of G. No order comparison with a separate one-defect minimum is needed.

## What the tests force

On a four-defect bipartite graph with at least two edges the two parts have sizes differing by at most one, and the deficit split is one of \((2,2),(0,4),(4,0)\). Both directions of weighted capacity are tight. Use the following tests in either order.

1. [Strict subcubic bound](capacity_rainbow.md). Each part contains a high site. This gives one quotient proof of the previous binary cases, including both the singular and invertible four-port incidence matrices.
2. [Simultaneous star count](capacity_stars.md). If \(h_A,h_B\) count high sites in the respective parts and \(g_A,g_B\) count sites of degree at least five, then \(g_B\le h_A-1,\ g_A\le h_B-1\). Hence there are at least two degree-four sites. The more general degree threshold there also works with slack in a single orientation.
3. [Rank charges](capacity_patterns.md). For the counts just stated the aggregate slack in the two orientations is at least the indicated ordinary nullities and multiplicity charges. In particular at just two degree-four sites there is an odd perfect matching count in **each** of the residual matrices after every allowed degree-four omission. The test also gives a simultaneous matching into actual adjacent cubic branches avoiding all neighbors of all middles of degree at least five.
4. [Converted-branch test](capacity_profile.md). The sorted degree inequalities depend only on specified smaller high degrees and discard the largest high degree. The actual incidence test can be stronger. At saturation with one possible low-degree blocker, its neighbor forms must give a star. In particular a degree-four branch forces a sole blocker of degree at most eight to have degree exactly five.
5. [All-degree product](capacity_product.md). Let \(D_A,D_B\) be the largest degrees in the two parts, at sites p,q. At four defects,
\[
       D_A D_B \le 16\!
            \prod_{\substack{v\ne p,q\\d_v\ge4}}
                      \left(1+\frac{1+\mathbf1_{d_v\ {\rm even}}}{d_v}\right).
\]
This uses a separate finite argument with elementary pairwise independent signs. It bounds aggregate degree concentration even without the high-site independence assumption.

Failure of a test gives a selection on actual physical incidences, including any required further price doublings, then a strict order decrease after the one-defect identification if necessary. It need not produce a cubic or bridgeless smaller graph. None of these tests excludes all four-defect configurations.

## Controls

Run **python -B check_capacity_stars.py**. The [receipt](check_capacity_stars.txt) records the pairwise probabilities, the abstract selection and matching tests on the [earlier square-bearing control](terminal_comparison.md#limitation-of-the-orientation-parity-alone), the small subspace tests at a cheap converted branch, and the zero-sum tag sizes. The fixture has a square and is not a candidate counterexample. It demonstrates that these incidence conditions without physical cycle restrictions can be tight.
