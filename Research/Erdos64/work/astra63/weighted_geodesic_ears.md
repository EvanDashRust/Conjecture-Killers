# Weighted path control and many distinct prices at physical hubs

**Weighted path.** Let R be a finite simple 3-connected graph with a marked edge st of weight zero. Put nonnegative weights on all other edges. Write p for the maximum weight of a simple s-to-t path in \(R-st\). Then every simple path in R has weight at most \(5p\).

Indeed a cycle using the marker has weight at most p. For any cycle missing the marker use two disjoint approaches from s,t to different cycle sites, with trivial approaches allowed. These exist by 2-connectivity, stopping at first hits, and cannot use the marker since both terminals are occupied. Using the heavier of the two cycle arcs bounds the cycle weight by \(2p\). By [Locke's cycle cover theorem for a path in a k-connected graph](https://www.sciencedirect.com/science/article/pii/0095895682900363) with \(k=3\), there are ten cycles covering each edge of the path at least four times. Multiply by the nonnegative weights and sum. The edge coverage is important here, since arbitrary edge subdivisions need not preserve 3-connectivity.

In particular use a genuine rigid atom and assign the maximum physical price of each of its actual slots. Then p is exactly the physical terminal maximum of this opening by private substitution. The path conclusion is on the **logical** skeleton with these weights. It need not hold for arbitrary physical paths turning inside and then returning to a partly occupied slot.

## An arbitrary matching on one path

Let P be any simple path in R. Use a vertex-disjoint collection of k proper P-ears of weight at least Q each, with \(Q>0\). An ear has distinct ends on P, no P edge, and open interior off P. Its two tips are included in the disjointness. Then
\[
                            k=O((p/Q)^{7/3}).                   \tag{1}
\]
There is no requirement of compatible order, variations in the ears or upper bound on the weight of a single edge.

Associate to each ear the interval of path edges between its tips. Any subfamily with disjoint intervals can be substituted simultaneously for those parts of P, giving a path of weight at least Q times the count. It has size at most \(5p/Q\) by the weighted result. Greedy stabbing at the earliest remaining right endpoints therefore assigns all intervals to at most \(5p/Q\) individual path edges. At any one assigned edge split P into the two rails on its two sides. Every assigned ear is a rung between them. If there are \(m\ge2\) such rungs, the [arbitrary permutation lemma](permutation_rungs.md) gives a simple path traversing at least \(m^{3/4}/4096\) of them. Thus \(m\le(20480p/Q)^{4/3}\), also true for one rung since any ear itself is a path. This proves (1).

For a geodesic P in the opened atom at actual minimum weights, use the physical coordinates along the chosen minima. Let d be the physical length of P. Every proper logical P-ear avoiding the marker and spanning at least Q in these coordinates has maximum-weight price at least Q, since otherwise it shortens the geodesic. Hence there is a set of \(O((p/Q)^{7/3})\) sites meeting every such ear of span at least \(2Q\). To see it, in three tests divide the coordinate line into half-open bins of width Q. Omit one residue class of bins modulo three and color each remaining run of two bins differently, ignoring empty bins without changing indices. Delete the omitted P sites, P edges and the marker. Apply the [nonzero-path theorem](https://www.math.uwaterloo.ca/~jfgeelen/Publications/paths.pdf#page=2) with the remaining P sites as terminals, and oriented differences of these color potentials as labels, zero potential elsewhere. Different colors require separation at least Q. Trimming at consecutive differently colored terminal hits if necessary gives an ear counted by (1). Thus each cut costs at most twice (1). Every pair spanning at least \(2Q\) is tested together with different colors somewhere.

For instance if \(p=O(d)\), \(Q=d^\alpha\) for any fixed \(\alpha>4/7\) gives a cut of size \(o(d/\log(2d))\). This is a physical-span conclusion about ears at logical tips, and it does not remove all weight at lower scales.

## Price count from a sparse set of high labels

Here is an independent estimate, using the [inward-pair idea](geodesic_fan_scales.md). In a finite simple dyadic-free graph use any physical shortest s-to-t path of length d, and let p be the maximum s-to-t length. Write \(S\) for the whole through spectrum. At r distinct positions of the shortest path suppose there are actual paths of power prices \(c_i\), allowing one and two, to h hubs off that path. The arms meet the shortest path only at their own bases, their open interiors miss all hubs, and distinct arms are disjoint except possibly for their common hub. No 3-connectivity, degree or order condition is needed. Then
\[
                      r^2\le C p\big(|S|+h\log(2d)\big)        \tag{2}
\]
with an absolute C. In particular \(p=O(d),\ h=o(d/\log(2d)),\ r=\Omega(d)\) imply \(|S|=\Omega(d)\).

Use positions \(i=0,\ldots,d\). For each hub, two arms there satisfy \(c_i+c_j\ge |i-j|\) by geodesicity. The closed intervals of radii \(c_i\) about their positions have a common center x, by which we mean a point in their intersection. We may take it within the span of the positions. Put \(R_i=|i-x|\le c_i\). On a given side call a tip good when its immediate inward predecessor on that side has gap at most \(\epsilon R_i\), where \(\epsilon=r/(100p)\) and \(r>0\). Charge any central tip separately. At most \(C_0\log(2d)/\epsilon\) tips per hub are lost. Indeed the failed radii starting at one increase by a factor greater than \(1/(1-\epsilon)\), and on each side at most one positive radius is below one. Also \(0<\epsilon\le1/50\). We may assume \(r^2>C_1 p h\log(2d)\) with a sufficiently large constant \(C_1\), else (2) holds already. Thus at least \(7r/8\) are good and \(h\le r/32\).

Process the good tips by nonincreasing \(c_i\). Keep the interval from the tip to its predecessor unless the hub was already selected or its closed interval meets a selected one. Each selected interval has a detour via the two arms of gain at least \((1-\epsilon)c_i\). These can be used at once because the closed intervals are disjoint and no selected hub repeats. Consequently the sum of selected prices \(c_i\) is at most \(2p\).

Rejections for an intersection with the selected interval at i have their tips within \(2\epsilon c_i\) of i. Thus at most \(8\epsilon p+h\) positions are lost to all such rejections. Assign every other good tip to the selected one of its own hub, including each selected tip itself. At least \(r/2\) positions remain. The cluster assigned to i lies within \(2c_i\) of i by geodesicity and the price order. Write \(I_i\) for the closed span of that cluster, counting integer sites. Hence \(|I_i|\le 5c_i\).

Discard clusters of size less than \(2+r c_i/(16p)\). Their total size is at most \(2h+r/8\), leaving at least \(r/4\) distinct positions. Choose disjoint cluster spans greedily in descending size. The union of the original remaining spans is covered by extending each chosen one by its size to either side, so \(\sum |I_i|\ge r/12\) over the chosen family.

On each chosen span hold the first cluster tip fixed and use the detour through the hub to any later tip j of the cluster. The resulting gains are distinct. Indeed they depend injectively on \(j-c_j\), and if \(j-c_j=k-c_k\) with \(j<k\), then the two arms and the intervening geodesic give a cycle of length \(2c_k\), impossible. Here \(c_k>c_j\ge1\). Include also the original span as an option, allowing for one tied value. Distinct spans make independent choices on one true simple terminal path because the clusters have different hubs. The old path and all detours are available even if two detour options *within* one span overlap.

The gain set of a cluster of size m thus has cardinality at least \(m-1\). By elementary sumset addition the total satisfies
\[
            |S|-1\ge \sum_{\rm chosen}(m-2)
             \ge \sum_{\rm chosen}\frac{r|I_i|}{80p}
             \ge \frac{r^2}{960p}.
\]
This proves (2). The argument supplies a linear count in the indicated regime. It gives neither an interval with a specified excess nor the original family of private power arms. The two assertions are written with the indicated inputs.
