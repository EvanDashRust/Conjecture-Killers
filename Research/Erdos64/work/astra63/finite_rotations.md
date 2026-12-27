# Incidence avoidance in the cubic branch and rotations in the defect branch

These are finite tests at the same N as [terminal coverage](terminal_coverage.md). The preference for one bivalent after order and edge count matters. For the last section use one further tie-break after the degree-square sum. No growing or embedded assumption is used.

## Every nonedge in a cubic minimum

Suppose H has no bivalent, so it is cubic by [the minimum comparison](terminal_comparison.md#exact-reduction). For **any two distinct nonadjacent vertices** r,x the simple paths from r to x of length \(D-1\), \(D\) a power of two at least four, have at least two different first edges and at least two different last edges.

Indeed prescribe any edge xu at x. Delete xu and add rx. This is simple since rx was absent. Vertex x is still cubic, u is now bivalent, and r has degree four. All other sites are cubic. This comparison keeps order and edge count exactly and is strictly earlier by the third criterion. A forced dyadic uses rx since the graph without it is a subgraph of H. Opening at rx gives the required r,x path **avoiding xu**. Interchange r and x to avoid a prescribed first edge. In particular no one incidence at either end meets every witness.

Two paths can be chosen whose first edges differ and whose last edges differ. Make the bipartite graph of occupied first and last incidences, retaining one path per occupied cell. With no two disjoint edges all edges would share a common vertex, contrary to the two bounds. The selected paths can have common internal vertices and different powers.

Delete any site r and use its three neighbors as terminals. Every other surviving site x is thus reached at exact price \(D-2\) from **at least two different terminals**. For a prescribed final edge at x, at least one such path avoids it. Conversely every pair of terminals misses every \(D-2\), since it would close through r. This describes a simultaneous coverage requirement at **every choice of r**. A path may pass through the third terminal, so even an equal-exponent pair need not combine simply.

## An exact turn test and a contraction test

Every two-edge path \(r,v,x\) with nonadjacent ends lies in a cycle of length \(D+1\). Delete v and add rx. Both ends are cubic again, the third neighbor of v is bivalent and the order drops. A dyadic must use rx. Replace it by the two actual edges through v, gaining precisely one. The route avoids v before the replacement. This is a one-longer cycle constraint.

Every edge rx, even one in a triangle, lies on a \(D+1\) cycle. Identify its endpoints, remove the loop and keep one of each duplicated edge. There is at most one common neighbor by square exclusion. Without one, the merger has degree four. With one, the merger has degree three, and just the common neighbor becomes bivalent. A dyadic is forced by strict order decrease. It must pass through the merger. If its two incidences have a common original end they lift at unchanged length, impossible. In particular a duplicated edge at a common neighbor cannot be used. Thus the two incidences require different original ends and restoring rx gives a simple cycle longer by one. No other old site has been duplicated by the lift.

## Rotating an actual defect

Now let q be the bivalent. Let x be missed as in [the finite test](terminal_coverage.md#what-a-missed-site-would-force), so \(H+qx\) is dyadic-free. For **every cubic neighbor u of x in H**,
\[
                            H'=H-xu+qx
\]
is a minimum tied through the degree-square sum, with its defect now at u. Indeed q becomes cubic, u bivalent and x keeps its old degree. All cycles are in \(H+qx\). The order, edge count and degree multiset do not change. This operation is reversible by the corresponding missing incidence. It cannot be used at a site already adjacent to q.

When high sites exist, take as last tie-break the minimum distance d from the defect to the set of sites of degree at least four. The nonempty set is unchanged by these rotations. Every nonterminal cubic site x **at distance at most d from that set** is reached. If its distance is at least two, choose u one step nearer on a shortest path. The remaining u-to-high suffix avoids xu and survives in \(H'\), giving a strictly smaller distance. If x has distance one, its high neighbor h can instead be used in \(H+qx\) as follows.

* If some high site in \(H+qx\) remains high after removing xh, delete one more edge there. This gives a strictly earlier one-defect comparison, impossible.
* The remaining possibility is a sole high h of degree four in H. In that case \(H+qx-xh\) is cubic and dyadic-free, of the same order and edge count. This is **not** earlier under the bivalent preference. Instead choose a neighbor u of h other than x and form \(H+qx-hu\). It is tied through the square sum with the defect now at u, the sole high site now x, and a two-edge path u,h,x. Hence \(d\le2\), and \(d\ge2\) since the defect has cubic neighbors. So H has a path q,b,h with b distinct from x because x was missed and nonadjacent to q. But q,b,h,x,q is a square in \(H+qx\), a contradiction.

Thus distance one is covered even for a sole degree-four high site. One may replace the last tie-break by minimizing distance to a preserved witness subgraph, provided the proposed rotation leaves that entire subgraph available. Deleting an edge of the witness does not suffice.

## Scope and checks

Neither having two start choices in the cubic case nor having a rotation in the defective case supplies a pair of internally compatible arms with the needed lengths. In particular the [auxiliary coverage control](terminal_coverage.md#a-physical-control-for-the-compatibility-gap) tests a single terminal pair with additional bivalents. It does not test the simultaneous every-root constraints of a cubic minimum.

Run `python -B check_finite_rotations.py` and compare [the receipt](check_finite_rotations.txt). [These checks](check_finite_rotations.py) test the degree moves and simple-cycle lifts in small cubic graphs, including graphs with dyadics. The order-minimality implications are written proofs.
