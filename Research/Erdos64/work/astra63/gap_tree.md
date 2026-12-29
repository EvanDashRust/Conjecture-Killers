# The metric limit of a path above a proportional gap

29 December 2026 UTC. Written argument using [short generators](short_generators.md), [the contact rule](gap_contact.md) and [the four-jump test](four_jump_interval.md). All limits below concern actual graph distances and simple paths. The tree is a limit of metric data, not a proposed graph modification.

## Statement

Let G be finite simple, dyadic-free and 2-connected, of order at most N. Write p for the maximum length of a simple path between two prescribed terminals. Assume \(p\to\infty\), and that the number of bivalent sites is \(o(p)\). Take any consecutive terminal prices \(a<b\) with \(g=b-a\ge\delta p\) for a fixed \(\delta>0\). Take any path P of length b and normalize positions and distances by g. Pass to a subsequence on which \(b/g\to B\), so \(3\le B<\infty\) by [the contact threshold](gap_contact.md).

The metric quotient of a uniform limit of these P distances is a **finite tree**, possibly one point, in the intrinsic length metric. Its topology is also that of the limiting graph metric. The graph metric itself need not agree with the intrinsic tree metric. The induced map
\[
                       \phi:[0,B]\longrightarrow X
\]
to the tree is 1-Lipschitz in either metric. Its ends have the same image, called the root. Every leaf **other than the root** has a closed interval of length at least one mapping to it. In physical terms, a full segment of at least \(g-o(g)\) consecutive P edges collapses to diameter \(o(g)\) near each such leaf. These segments are disjoint for distinct leaves.

At regular levels of each arc from the root, the direct zero-cost connections at the level give a connected noncrossing bipartite graph. In particular, there is a direct connection from a crossing in the increasing direction to the very next crossing in the decreasing direction. The proof below makes the terms “direct” and “regular” precise. This is a restriction on macroscopic gaps, and does not exclude a collapsed segment or prove that the whole path has vanishing diameter.

## 1. The two metrics

Parameterize the path on \([0,B]\) at constant speed \(b/B\), rounding to a nearest site. The functions
\[
                       d_G(P(s),P(t))/g
\]
are bounded, and in either variable a change of size r costs at most \((b/(Bg))r+2/g\). A diagonal choice on a countable dense set gives a uniformly convergent subsequence by this estimate. Write d for the limit pseudometric and X for its metric quotient. It is compact since the quotient map \(\phi\) is 1-Lipschitz and onto. The two endpoints agree by [physical detour divergence](physical_detour_diverges.md).

Use also the intrinsic metric \(d_*\) given by infima of d-lengths of rectifiable curves in X. We have
\[
              d(\phi(s),\phi(t))\le d_*(\phi(s),\phi(t))\le |s-t|.
\]
The last estimate uses the original interval as a curve. Thus X is compact also for \(d_*\), and the continuous identity to the d-metric is a homeomorphism. Lengths of curves in these metrics agree, by bounding each \(d_*\)-increment by the d-length of that subcurve. There is a shortest arc between any two points in \(d_*\), by taking a uniformly converging subsequence of constant-speed nearly minimizing curves and using the partition definition of length. Such an arc, parameterized by arc length, is isometric for \(d_*\).

## 2. A signed area vanishes

For any real functions f,h on X which are Lipschitz in d and any closed rectifiable curve in X we have
\[
                            \oint f\,dh=0.                       \tag{1}
\]
This uses [short generators with small total extra length](short_generators.md#near-preservation-of-total-length). First extend f approximately to the sites of G, with Lipschitz constant L in graph distance divided by g, using a common L for f and h. For example put
\[
 f_G(v)=\min_{0\le i\le b}\left\{
                f(\phi(iB/b))+L\,d_G(v,P_i)/g\right\}.
\]
At \(P_i\) these values converge uniformly to the intended ones, by the uniform convergence of distances and the Lipschitz bound. Use the same extension for h. On a directed edge uv assign
\[
               \tfrac12(f_G(u)+f_G(v))(h_G(v)-h_G(u)).
\]
This is antisymmetric. Its sum on any closed walk of length \(O(g)\) is \(o(1)\). Indeed on a cycle of length l, subtract the f-value at one site throughout the sum. The absolute bound is \(L^2 l^2/g^2\). Decompose the walk by splitting repeated sites and ignoring immediate reversals. For any fixed \(\epsilon>0\) the cycles shorter than \(\epsilon g\) cost \(O(\epsilon)\) in absolute sum. There are only boundedly many remaining cycles. Each has a splitting into cycles of maximum length \(o(g)\) and total length \(O(g)\), so has \(o(1)\) sum. This uses the circumference bound \(c\le2p\) by two disjoint terminal approaches, and \(g=\Omega(p)\). All extra edges cancel in opposite orientations. Let \(\epsilon\) tend to zero after the limit.

For a closed rectifiable curve take a fixed subdivision into subcurves of length at most r. Lift the subdivision points to P sites approaching their assigned positions via \(\phi\), and join them in order by actual graph shortest paths. The scaled length of each is at most the corresponding subcurve length plus \(o(1)\). The scaled total is at most the curve length plus \(o(1)\). On each of these paths replacing f by its initial value has total error bounded by \(L^2\) times the square of the scaled length. The same estimate holds for the integral and the initial-value sum on each subcurve. This integral exists since on an arc-length parametrization both functions are Lipschitz. The closed walk estimate therefore yields (1) by letting r tend to zero.

There is no simple closed rectifiable curve in X. If there were one, divide it cyclically into four successive nontrivial arcs. Choose f to be zero on the first and one on the third, h to be zero on the second and one on the fourth. Each can be taken Lipschitz in d by its distance to the zero arc divided by the sum of distances to the two opposite arcs, whose separation is positive by compactness. Traversing the curve in order gives integral one.

Consequently in \(d_*\) every two points have a unique shortest arc, since different arcs give a simple rectifiable circuit by taking a segment of one between consecutive visits to the other. Every geodesic triangle is a tripod, possibly degenerate. Indeed the arcs from one vertex to the other two agree up to a last common point by uniqueness, and the two remaining portions form the third side or else there is again a simple rectifiable circuit. This is the tree property in the intrinsic metric.

## 3. Regular levels

Fix a shortest arc from the root to a nonroot leaf y. A leaf means a point whose deletion leaves X connected. Such leaves exist beyond each nonroot point, with the point itself allowed. To see this take, among the points whose arc from the root passes through that point, one farthest from the root. The set is closed by the distance identity, and a further branch would contradict maximal distance. In a tree this maximality means precisely that there is no component past the chosen point. One can see the component test directly: two points off a given site lie on the same side if the arc between them misses the site. By the tripod property these classes are open in the complement and arc-connected.

Let \(F:[0,B]\to[0,D]\) be the length of the projection of \(\phi\) along the chosen arc, measured from the root, with \(D=d_*(\text{root},y)>0\). Projection is given by the final common point of the two paths from the root. The coordinate is 1-Lipschitz by the tripod description and the Lipschitz bound on \(\phi\). It vanishes at both ends and reaches D. For all but countably many \(t\in(0,D)\) the level \(F=t\) consists of visits to **one** point of X. In fact the open components branching off the arc at different interior sites are disjoint and nonempty, hence occur at only countably many such sites by separability.

For almost every such level there are finitely many visits, all strict crossings. One elementary proof counts sign changes of \(F-t\) on successive dyadic partitions. Ignore partition values and all local extremal values, a countable set by maxima and minima on rational intervals. The counts increase with refinement and their integrals over t are at most B by total variation. Thus the limiting count is finite for almost every t. Each occurrence must see both signs arbitrarily close by the extremum exclusion, so any finite collection of distinct occurrences needs at least as many changes on a sufficiently fine partition. The occurrences are therefore finite and each crosses. These will be the regular levels with one projected point and no other point above it in the projection fiber.

Fix one such t and enumerate its visits
\[
                           r_1<\cdots<r_{2k}.
\]
They cross upward at odd indices and downward at even indices.

## 4. The graph of direct contacts

Use a compact relation \(\mathcal E\) of pairs \(x<x'\) of positions on \([0,B]\). Take all limiting shortcuts on P with price \(o(g)\), after the nested compact subsequence choice of [the endpoint calculation](gap_shoulder.md#contacts-and-disjointness), now with arbitrary fixed B. Explicitly, diagonalize the finite sets of tip pairs with relative price at most \(1/j\), for all positive integers j, and take the intersection of the resulting nested limits. The projections cover every position by [gap isolation](gap_isolation.md#statement). Every such limit is realized along all sufficiently late indices by a choice with errors and relative price tending to zero. Conversely any such subsequential limit is included. By construction
\[
        (x,x')\in\mathcal E
                 \quad\Longrightarrow\quad
        \phi(x)=\phi(x'),\qquad x'-x\ge1.                       \tag{2}
\]
In selecting regular t, also omit the at most countably many levels taken on isolated contacts of \(\mathcal E\).

Join two distinct visits by an edge if they are a pair of \(\mathcal E\).

**Connectivity.** Given two visits, the corresponding P sites can be connected by a graph path of length \(o(g)\). Every hit of P on such a path approaches the finite set of visits. Otherwise a contrary subsequential hit limits to a new position with the same \(\phi\) image, hence another visit. Group the hits by the nearest visit. A transition between different groups gives a proper P-ear with positive limiting span and vanishing scaled length, hence a shortcut. If the visit graph were disconnected, some pair of groups in different components would have such transitions infinitely often, contradicting the definition of \(\mathcal E\).

**Opposite crossing signs.** Let an edge join x to \(x'\). It has distinct contacts in \(\mathcal E\) converging to it. Eventually neither endpoint of these contacts is fixed. Indeed the level t has only finitely many visits, so the common F-value of these approaching pairs must differ from t. If the signs of the crossings at x and \(x'\) agreed, both tips would move in the same direction. For a sufficiently close but fixed such contact, the two chords would strictly interlace with positive total within-group displacement below one. This violates [the crossing rule](gap_contact.md#the-limiting-contact-relation). Thus every edge joins opposite signs. In particular the pairs approaching this edge have their tips moving in opposite directions.

**Noncrossing.** Suppose two edges of this graph interlace. Approximate each by the contact itself and one nearby contact as above. These form two interlaced pairs of groups with reverse tip order within the two group pairs. The four actual shortcuts can be chosen with disjoint open interiors. Here are details for the cross-group check, where distances between different groups could be large.

Take successive nearby contacts converging to each of the two edges. For each stage use a sufficiently late graph approximation to preserve all strict tip orders, with total error and price divided by g arbitrarily small compared with the least of the four positive within-group separations. Two shortcuts in the same pair cannot meet on their interiors. Such a meeting gives a proper return between the two nearby tips at smaller price than their separation, hence a saving strictly between zero and g. Across the two pairs, if open interiors met at infinitely many stages, take arms from two original limiting tips of the **same sign**, one from each pair, up to the meeting. After erasing loops this gives a proper P-ear of length \(o(g)\) between positions converging to these distinct visits. It must be a shortcut, so would be an edge joining like signs. This is impossible. Hence at a late stage all four open interiors are disjoint. The [four-jump test](four_jump_interval.md) saves the sum of the four within-group separations minus the four prices, strictly between zero and g, a contradiction.

## 5. A long excursion into each end

At \(2k\) cyclically ordered vertices, a noncrossing bipartite graph with the two colors alternating has at most \(k-2\) diagonals when \(k\ge2\). Add all boundary edges. Every diagonal partitions an even polygon into even polygons, so the number of interior faces is at most \(k-1\), by counting the total excess of face lengths over two. Thus if none of the k pairs
\[
                         r_{2i-1},r_{2i}\qquad(1\le i\le k)
\]
is an edge, there are at most \(k+(k-2)=2k-2\) edges. This contradicts connectivity. For \(k=1\) the pair is itself an edge by connectivity.

We have shown that at each regular level there is a plus-to-minus excursion between consecutive visits whose endpoints are directly linked. Its parameter length is at least one by (2), and F on the whole interval is at least that level. Let the levels increase to D and take converging endpoints. The resulting closed interval \([u,v]\) has \(v-u\ge1\), \(F=D\) throughout, and \((u,v)\in\mathcal E\). Since y is a leaf, the sole point projecting to the end of this arc is y itself. Thus \(\phi\) is constant on \([u,v]\).

The intervals for different leaves are disjoint, bounding the number of nonroot leaves by \(\lfloor B\rfloor\). Since every nonroot point is on a path to such a leaf, the tripod property makes X a finite union of intervals joined as a finite tree. The case of a single point was vacuous.

## 6. Further restrictions on a leaf

Write \(L_y\) for the span of the full fiber of the leaf, i.e. largest position minus smallest. Then \(L_y\ge2\). Otherwise, after translating the fiber into \([0,L_y]\), its interval of length at least one contains a point in \((L_y-1,1)\). Such a point could not have a contact to another position of this fiber, contrary to (2) and contact coverage. If the whole fiber is an interval, in fact \(L_y\ge3\). Restrict \(\mathcal E\) to that fiber and translate its first position to zero. It covers every position of the interval, has spans at least one, and has the same two-jump restriction as [the normalized contact relation](gap_contact.md#the-limiting-contact-relation). The threshold argument there applies verbatim with \(L_y\) in place of B.

There is a topological distinction between a single point of the limit X and a single actual graph vertex serving many accesses. No assumption of the latter is implicit in the tree proof, even at a constant interval. In particular no length test has been made using two visits to a limiting point in place of distinct actual sites.

[Finite checks](check_gap_tree.py) and [receipt](check_gap_tree.txt) test the polygon obstruction. The metric, limiting and physical arguments here are written mathematics.
