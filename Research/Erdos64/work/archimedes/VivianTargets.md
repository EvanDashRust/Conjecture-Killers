# What to try after Broken Chain

The following tests are sufficient, in decreasing order of priority for the bridge. They are additional propositions to prove. All positive parameters must be fixed before the order, or specified by functions independent of N. Take \(\partial\) to count distinct exterior vertices. In a ball B, write \(m=|B|,\ z=1+|\partial_H(V(H)-B)|\), using the empty exterior count when \(B=H\). Thus \(z\le1+|S_R|\) and \(d(H[B])\le z\).

## A. Avoid concentrating radial paths on a small set

For a ball B and radius r, use **intrinsic** paths in \(H[B]\). Put one unit at each vertex, distributing its destination uniformly on the intrinsic radius-r ball. Suppose that at least \(15m/16\) sources have destination sets of size at least \(7m/8\). One may take the diameter for r. Choose a route distribution for each ordered pair in its support. It is enough that
\[
       \sum_{x:\ell_x>T}\ell_x \le m/64,\qquad
       T(z+m^{1-b})=o(m) \quad(0<b<1/2\text{ fixed}),           \tag{A}
\]
where \(\ell_x\) is total mass visiting x including paths with endpoint x and the order m grows. This is a test on physical traffic and permits exceptional sites even of arbitrarily large degree.

In a balanced cut each good source on the smaller side has at least \(3m/8\) possible destinations on the other side, hence at least \(3/8\) crossing probability. There are at least \(3m/16\) such sources. Charge crossing paths at a minimum vertex cover of the crossing edges. The exceptional mass costs at most \(m/64\), so \(\mu(H[B])\ge (9/128-1/64)m/T\). Apply [Corollary 5](BridgeTheorems.md#5-a-single-balanced-cut-price-is-equivalent-to-the-primary-target) and E. The same proof works with any demand having a positive absolute balanced crossing mass fraction and a smaller exceptional budget.

**First attack.** Test sums of the largest loads, not an edge count or the single worst vertex. Given a collection of independent layers, each flowing on vertex-disjoint routes within that layer at weight at most one, each contributes at most one to the load at each site. Thus \(o(m/(z+m^{1-b}))\) such layers suffice if their combined demands cross every balanced cut by at least \(c m\), for any fixed \(c>0\). This requires only a cut guarantee on the endpoint pairs of the layers. Different layers need never be installed on one cycle. A single pair of large well-linked terminal lists can still be too localized.

## B. A small exceptional set must leave two large sides linked

There is a growing induced G with \(D=d(G)+m^{1-b}\) as above. For every fixed C and sufficiently large m, deleting any \(\le CD\) vertices leaves a component of order \(>m/2\). This is an exact equivalent to (6) of [the bridge](BridgeTheorems.md#5-a-single-balanced-cut-price-is-equivalent-to-the-primary-target), hence logically the weakest on this route in the sense that any successful witness supplies it. It is less useful as a research instruction unless the geometry identifies the sets to test. Only the unions in the proof of Theorem 4 are needed. One can replace vertex deletion by the following falsifiable statement on independent crossings. Every such union has at least \(CD\) vertex-disjoint crossing edges in G, for every fixed C eventually. Menger paths with disjoint endpoints on opposite sides also give such a matching.

A completely finite version for some induced G is \(\sigma(G)>2^{768}(d(G)+m/(512T))\) where T is maximal integral with \(2^{50001}T^3\lceil\log_2(2m)\rceil^3\le m\). See [§6](BridgeTheorems.md#6-a-finite-check-using-only-balanced-cuts). This requires only F, with much worse scale than E.

## C. A common-pair lower certificate

For one unbounded h find actual physical tests of tree-depth above \(4h\) with nonnegative weights of pair load at most 1 and sum at least \(cN/h^{2+\eta}\). This conflicts with T+. Under the less demanding sub-half inputs one may use vertex load and an order saving below \(h^2\) with an appropriate margin, using M/shared_tree_descent.md. Neither crossing counts at repeated labels nor a single path through many bags supplies this.

## Assessment

| Test | Logical strength | Compatibility and accessibility | Distance from present work | Dependencies |
|---|---|---|---|---|
| A | Sufficient, with slack | Layer routes are checkable. The examples force concentrated loads. | Directly uses physical geodesics and real receivers | E |
| B | Exact for the primary divergence test | One scale and balanced cuts suffice. Actual danger is inherited damage. | Requires control of balanced separators away from one geodesic | E, or finite alternative F |
| C | Sufficient even with overlapping witnesses | The pair budget is useful at high-degree labels but physical witnesses can be very large | Needs a supply of high-depth subgraphs | T+ or separate sub-half test |

The obstruction in [Theorem B](Obstructions.md#4-even-two-sided-polynomial-growth-and-a-local-power-path-saving-can-coexist-with-failure) shows that ball order, even with a two-sided law of arbitrarily large fixed dimension and power path saving, cannot give A or B in general. The candidate proof must use a further property of true minima, such as forcing many embedded two-contact shores and constraining their actual prices. Neither BC-STRONG nor weaker assumptions are declared logically insufficient in that exact class.
