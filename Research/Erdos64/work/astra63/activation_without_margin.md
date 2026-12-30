# No positive margin is needed for activation

30 December 2026 UTC. This removes the individual relative minimum-price condition in [the local charge for activation](long_span_activation.md#3-counting-the-remaining-labels-in-this-class), including its use for arbitrary fixed crossing prices. The projected graph can now have polylogarithmic density. The argument uses a simple quotient cycle with a chosen total price scale, before making any changes of the individual prices.

## 1. Projection

Use t disjoint physical paths of at most CP sites and h additional sites off all of them, with \(C\ge2\) fixed. Form a **simple** bipartite graph between paths and additional sites. Every edge has a menu of at least \(P/C\) different positive lengths of maximum at most CP, including two consecutive integers. Assume each simple quotient cycle can be realized as a genuine simple cycle with all its menu choices independent and a fixed cost per turn between zero and CP. This holds for private links at prescribed tips to the additional sites, open parts avoiding all named sites and paths, even when a single turn has coincident endpoints.

For large P a dyadic-free union has at most
\[
                       O_C((t+h)\log^6(2+t+h))                  \tag{1}
\]
edges. No hypothesis compares the maximum with twice the minimum.

Write \(L=\lceil\log_2(2+t+h)\rceil\), \(T=L^4\), and let d be half the initial edge count divided by \(t+h\). Suppose \(d>K L^6\) for a sufficiently large constant K depending on C. It suffices to consider unbounded orders, since the graph is simple. Choose a minimum-order subgraph with r vertices and at least
\[
                            d(2r-r/\log_2(2r))
\]
edges. Every degree is greater than d by one-vertex deletion. Its vertex expansion is at least \(c/L^2\), by [the two-side comparison](repeated_passive_changes.md#2-small-order-after-expansion). Indeed for a set of size \(s\le r/2\) with \(y<s/2\) outside neighbors the two proper induced subgraphs covering all edges have orders \(s+y,r-s\). With \(f(a)=a/\log_2(2a)\), minimality gives \(2y>f(s+y)+f(r-s)-f(r)\ge c' s/L^2\), using \(s+y\le3r/4\).

Fix \(A=20C\). After deleting any at most \(A T\) vertices, the diameter of the remaining graph is \(O(L^3)\). In fact every set of size between \(2ATL^2/c\) and half the remaining order still grows by a factor at least \(1+c/(2L^2)\) on including its outside neighbors. From a singleton one step already gives more than \(d-AT\ge2ATL^2/c\) vertices for K large enough. Two such growing balls must meet. The factor \(L^2\) between the density assumption and the allowed deletions is needed here.

## 2. Stopping by the sum of midpoints

For each edge charge the mean of the smallest and largest actual prices. It lies between \(P/(2C)\) and CP. Pick a dyadic \(Q\in[PT,2PT)\). Grow a simple path, adding each edge charge and the cost at its starting turn, with no starting turn on the first edge. Stop at the first sum at least Q. In the physical setting each new turn uses the linear interval between the arrival contact and the chosen departure contact. Thus a turn is fixed before the path is closed. More generally the stated fixed-turn assumption means the charge depends only on the two incident edges and their order of travel. The number of edges k satisfies
\[
                          T/(2C)\le k\le4CT+1 .
\]
There is always a fresh neighbor before stopping by the minimum degree. The overshoot is at most \(2CP\).

Delete the internal path vertices when finding a shortest connection from the last vertex back to the first. This costs \(O(L^3)\) additional edges with no internal repetition. Since \(k\ge2\) for large L, even a direct closing edge gives a simple circuit. Restore the two open end turns, using the actual bin intervals where needed. All previous turn charges remain unchanged. Let M be the sum of midpoint charges with all turns now included. Then
\[
                            Q\le M\le Q+O_C(PL^3).
\]
The total range of the independent edge menus is at least \(k(P/C-1)\gtrsim_C PT\). By [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test), their sum covers every integer between its extreme sums at distance at least \(O_C(P)\) from either end. Indeed the individual diameter is at most CP, and the ratio of total diameter to total excess cardinality is \(O_C(1)\). Adding all turns translates this interval. Its midpoint is M up to integer rounding, so it contains Q for large L. This contradicts dyadic avoidance and proves (1). The tested cycle is simple in the quotient; no repeated traversal of a bin or a site is used.

## 3. Consequences

In [the activation charge](long_span_activation.md#3-counting-the-remaining-labels-in-this-class) apply (1) inside each section. The bound on records whose bin-label pair occurs once becomes
\[
                    O((U^{1/4}(1+|H|)+m/P)\log^6(2m)).
\]
This is \(o(m/F)\) since \(P\ge F^5\), \(\log m=F^{o(1)}\), and \(|H|\le m/U\). In a matched repeated pair use the actual arbitrary-path bill just as in that proof; the set of remaining labels thus has its former estimate. Nothing in the local same-section count used the margin: averaging the actual arm prices still leaves a common price on a positive fraction of any node's assignments. The later [shorter-span argument](short_span_activation.md) uses no individual margin either. The same replacement applies when changing the fixed crossing price and using a different light-pair extraction in the horizontal argument, provided the section sizes and losses above apply.

In particular an actual final nonbare slot or a permissible three-contact restoration used at a fixed label can now have a fixed prefix of length **at most a fixed constant times the terminal part's maximum**. Its absolute cardinality, unit pair and residue coverage persist on translation, and its price is still within a constant factor of the paid maximum. All physical disjointness and the bill on simultaneous uses remain necessary. The initial part is not itself charged as a separate ordinary slot.
