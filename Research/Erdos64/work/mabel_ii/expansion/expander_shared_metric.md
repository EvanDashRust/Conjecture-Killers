# One physical support for arbitrary surviving pairs at the cost of a forest

2 January 2027 UTC. A connected-forest refinement of [the route repair theorem](radial_repair.md). Endpoints, old paths, deleted sites and surviving components may all be repeated. We bound the total number of **distinct edges** needed in the deletion. This is particularly useful when many centers are separated in the new metric but close in the old one.

## 1. Statement

Use X simple, dyadic-free and 2-connected of order \(n\le2N\), with z actual sites below degree three. Use the strict one-defect comparison and the hypotheses of [joint repair](expander_joint_repair.md#1-statement), with \(1/2<\beta<1\) one of its available exponents. Write \(q=1/(1-\beta)>2\). Under the [disjoint-path substitution](radial_signed_rate.md#1-result), every fixed \(2<q<1+p\) works, with \(p=1/(1-\delta)\) at the stated path exponent.

Delete any B with \(b=|B|\). Take any graph A of requested pairs of surviving sites. Require that the ends of every pair be connected in \(X-B\). Let l count the **distinct requested sites**, using no isolated sites. In X before deletion suppose an ordinary subgraph F of m edges connects the ends of every requested pair. It can use B arbitrarily often. It is enough that the requisite pairs are connected in F, without requirements on specific old paths. Then one subgraph of \(X-B\) occupying
\[
               \boxed{\displaystyle
                       m+O\big(z+n^{1-\beta}(b+l)^\beta\big)}    \tag{1}
\]
edges still connects all requested pairs. The coefficient on m is one even when the same edges served several different components' requests. There is no disjointness or simultaneous passage guarantee. In particular (1) does not assert that one can reroute many paths with unit congestion at that cost.

## 2. Selecting the actual incidence demands

For each component U of \(X-B\) containing at least one requested site write \(Z_U\) for the list of requested sites in U. Let \(\mathcal C_U\) be the list of components of \(X-U\) in the original graph. If B is empty no repair is needed. Otherwise
\[
                         \sum_U|\mathcal C_U|\le b+l .           \tag{2}
\]
Indeed contract **all** surviving components to nodes, keeping B sites separate. In a spanning tree each such node U has degree at least \(|\mathcal C_U|\), since the contraction retains all connections off U. The component nodes are independent. Subtracting one edge at each unrequested component node from the total tree edge count proves (2), exactly as in [the counting step](expander_joint_repair.md#2-counting-only-the-requested-components-in-a-2-connected-block).

Fix one U. In F choose one ordinary path per requested pair in U. Along each path record the visits to sites of \(Z_U\) individually and each maximal portion outside U by its member of \(\mathcal C_U\). Between consecutive records retain the actual U portion and any edges of entry and departure. This allows a single U site with no internal edge. An edge leaving U necessarily has its other end in B.

Use those connections as edges of an auxiliary multigraph on \(Z_U\cup\mathcal C_U\), ignoring loops. The two sites of every requested pair in U are connected there, by the record sequence. Take a spanning forest **of that multigraph**, retaining one actual segment per selected edge. It uses at most \(|Z_U|+|\mathcal C_U|\) edges. No simplicity requirement is imposed on paths obtained from the graph by projection.

A visit to a node of \(Z_U\) is an actual literal meeting at that site. Each selected incidence at a node of \(\mathcal C_U\) ends instead at a physical foot in U adjacent to the corresponding B label. To connect the feet at this node take a star of requests from one chosen foot to the others, omitting repeats. Both B labels of each request are connected off U by definition of \(\mathcal C_U\). These are exactly [permitted repair demands](radial_repair.md#2-arbitrary-return-demands-at-the-deleted-sites), even if the two labels agree. The number of all such demands is at most
\[
                    2\sum_U(|Z_U|+|\mathcal C_U|)\le4l+2b .
\]
Apply [the simultaneous cost estimate](radial_repair.md#3-the-parts-of-the-trees-that-actually-cost-length), with the corresponding stronger signed-distance input if used. This costs \(O(z+n^{1-\beta}(b+l)^\beta)\) actual edges in \(X-B\). The retained ordinary portions of the selected forest edges use only edges of the original F in \(X-B\), hence cost at most m **in total**. Add them to the new edges, retaining the needed sites even when an ordinary portion is trivial. All assigned pairs are connected by the forest argument. This proves (1).

A convenient interpretation is the minimal network problem for an arbitrary terminal partition: if several lists of sites each have to remain connected internally, and each one survives in some component, the increase in the minimum connecting order in edges is bounded by the error term of (1). Intersections between different lists or their routes are allowed.

## 3. Simultaneous payments for disjoint balls, without a common surviving component

For any list of r distinct centers \(x_i\) in \(X-B\) let \(y_i\) be surviving sites connected to their respective centers. Take positive integers \(R_i\le d_{X-B}(x_i,y_i)\) with the open \(X-B\) balls of radii \(R_i\) about the centers pairwise disjoint. Then
\[
        \boxed{\displaystyle
             \sum_i\big(R_i-d_X(x_i,y_i)\big)_+
                           \ll z+n^{1-\beta}(b+r)^\beta .}       \tag{3}
\]
Use just the positive terms and the union of their shortest X paths as F. In the new support, follow a simple path from each center to its first visit at distance \(R_i\) in the deletion. Its **open-ball vertices** before this visit are private and number at least \(R_i\). The edge sets of these prefixes could double-count an edge joining the two open balls at their limiting steps. To avoid that problem simply drop the last step of every prefix. This loses at most r from the bill, absorbed since \(r\le n\). Every other step has both ends in its own open ball. Formula (1) proves (3). This control uses no radius cutoff, uniform bound on degrees, or distance information at the intermediate vertices.

For example let W be a set of surviving sites of X-diameter at most \(R/2\). Take any subset of W consisting of centers at mutual \(X-B\) distances above \(2R\), treating different components as infinitely far apart. Omit all centers alone in their respective components on this list. The remaining count r satisfies
\[
                     r\ll z/R+n/R^q+n^{1-\beta}b^\beta/R .     \tag{4}
\]
Indeed choose another center in the same component as target for each of them and apply (3) to the common radius R. Either the linear z term or the b term suffices, or \(rR\ll n^{1-\beta}r^\beta\), giving the middle term. Maximality provides a cover of W by radius-\(2R\) balls in the deletion, paying at most one further center per component containing W sites. The same argument works with **different compact lists** in a component. If a \(2R\)-separated family of centers in the deletion is divided into a groups of X-diameter at most \(R/2\), each lying in one surviving component, its size is at most a plus the right hand side of (4).

## 4. Every actual inward contact, including the high-degree case

For a component U of \(X-B\) put its inward incidences into classes by their **exterior components**: two incidences are in one class if their ends in B are connected off U. Let a foot be the U end of an incidence. When \(c(X-B)=O(b+z)\), there are \(O(b+z)\) classes over all U by the spanning-tree calculation in §2. This count holds under the actual comparison here by [the batching proof](radial_repair.md#4-the-number-of-demands-for-many-different-components). At a genuine minimum with all missing-star sites marked, one may also use the bound \(3b\) for the number of components by the minimum-degree deletion test. The count is about components and classes, with no charge to distinct neighbors in a class.

Choose one representative foot of each class. Consider all feet whose distance inside their own U from their assigned representative exceeds R. They are covered by balls of radius \(2R\) **inside their respective U**, with total number at most
\[
                      O\left(z/R+n/R^q+
                                     n^{1-\beta}b^\beta/R\right).       \tag{5}
\]
If a site has incidences in several classes, include it when any one class supplies the strict distance inequality. Indeed choose a maximal \(2R\)-separated list of such sites in the deletion, with one qualifying incidence per site. Use one simultaneous demand from each to its representative. The [contact repair theorem](radial_repair.md#2-arbitrary-return-demands-at-the-deleted-sites) applies directly since their two exterior labels are connected off U. If r is the number of chosen sites, the total distinct edge cost is \(O(z+n^{1-\beta}(b+r)^\beta)\). Each site requires R of these edges in its own closed ball, disjoint between sites. Inversion as in §3 proves (5).

Thus **all neighbor sites of the deleted vertices**, even at arbitrary degree and arbitrary ambient distances between the labels, have a cover in the punctured metric by
\[
                           O(1+b+z+n/R^q)                       \tag{6}
\]
balls of radius \(2R\). Use the representatives as well and absorb the last term of (5) by Young's inequality. The single representative balls are centered at genuine inward sites.

For a retained [nested block](nested_lower.md#1-physical-statement-and-the-returned-alternative), let \(n=v,\ t=1/\alpha(K),\ k=v/t\). Its inherited marks, or the [augmented short-return marks](expander_intrinsic_opening.md#2-intrinsic-scale-and-simultaneous-price-bounds), give \(b+z=O(k)\). All inward contacts are served by \(O(k)\) centers at radius \(O(t^{1/q})\); for \(R/t^{1/q}\to\infty\), only \(o(k)\) centers in (5) are required **beyond the one per class**. The bound holds on the actual child at its own order. Thus the exposure scale \(t^{1/p}\) for covering **all** ordinary edges differs from the shorter intrinsic contact scale \(t^{1/q}\). We have not controlled the order of a single such ball or provided a disjoint return through every foot at the smaller price.

[Finite checks](expander_metric_checks.py) exercise 3,684 survival requests with 8,298 original label visits, and the reassembly through 1,092 distinct-foot demand steps. [Receipt](expander_metric_checks.txt). The tests concern the finite geometry, independently of the signed-distance input.
