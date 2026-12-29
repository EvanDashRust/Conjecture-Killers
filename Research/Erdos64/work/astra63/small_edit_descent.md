# Monotone shortening with sublinear loss of the actual edge set

29 December 2026 UTC. The proof of [vanishing gaps](vanishing_gaps.md) gives more than density in length. We record the change in the extremal parameter and check the stronger obstruction against the actual switches in that proof. The comparison is still the physical [one-defect minimum](terminal_comparison.md) N, with infinity allowed.

## Statement

In any connected finite simple dyadic-free G of order at most N, specify two distinct terminals, let p be their maximum simple path length and count by z the sites of degree below three. For each simple terminal path P define
\[
       \Delta(P)=\min_{\substack{Q\text{ simple, same terminals}\\
                                  |E(Q)|<|E(P)|}}
                            |E(P)\setminus E(Q)|,
\]
using zero when P is shortest. Then for every \(\epsilon>0\) some finite absolute \(K_\epsilon\) satisfies
\[
                   \max_P\Delta(P)\ \le\
                              \epsilon p+K_\epsilon(z+1).       \tag{1}
\]
The denominator for the corresponding vanishing statement is the largest terminal length p. P itself need not be a longest path. We measure undirected edges, so a long interval traced in reverse can still be completely retained.

Thus whenever \(p\to\infty,\ z=o(p)\), **every** simple terminal path can be shortened to a shortest one in strictly decreasing steps with \(o(p)\) edge changes per step, uniformly over all steps. Each individual shortening adds fewer edges than it removes. This strengthening is useful when controlling a second statistic or retaining prescribed positions on most of a large path.

## The extremum

Argue first for the 2-connected class. Failure of (1) gives sequences with \(p\to\infty,\ z=o(p)\) and positive limiting ratio for some \(\Delta(P)/p\) by taking proposed constants to infinity. Let \(\rho\) be the supremum of such limiting ratios over all terminal choices and path choices in this class, including zero, and suppose it is positive. Take a sequence attaining it by diagonalization. In this proof use
\[
                    b=|E(P)|,\qquad g=\Delta(P),\qquad
                    g/p\to\rho,\quad b/g\to B<\infty .
\]

We do **not** assume any numerical gap between consecutive attained lengths here. What is forbidden is
\[
       |E(Q)|<b,\qquad |E(P)\setminus E(Q)|<g                  \tag{2}
\]
on one simple path Q between the same terminals. We verify each use of the gap hypothesis in the proof of the earlier theorem below.

One block calculation will be useful. If a simple terminal path in a connected subgraph is not shortest there, some nonbridge block on the chain of the two terminals admits a shortening of the prescribed segment. Every shortening inside that block alone extends to a shortening of the whole path with exactly the same number of its edges discarded. Thus in at least one such block the local \(\Delta\) is at least the \(\Delta\) in the connected subgraph. Its maximum cannot exceed the whole terminal maximum. If the subgraph has \(o(p)\) low sites, so does each of its nonbridge blocks by the [hanging-component charge](short_generators.md). In particular if the subgraph maximum is at most p and its prescribed path has \(\Delta\ge g\), the selected block has maximum \(p-o(p)\). Indeed its maximum is at least its local \(\Delta\), hence at least \(g=\Omega(p)\). Any fixed fractional decrease in that maximum would contradict the choice of \(\rho\).

## 1. Contacts and the two local tests

A shortcut is a proper P-ear cheaper than its linear span, chords included. By (2) its **span** is at least g. Its saving need not be at least g. The proof of [gap isolation, Section 3](gap_isolation.md#3-no-isolated-interval-on-the-original-path) that every fixed positive portion of P has a vanishing-price shortcut tip is unchanged. At a hypothetical missing interval, every passage costing less than the buffer and leaving from that interval has price at least its span, by the very definition of the missing interval. This gives (4) there and the same contradiction via the bounded cut. The distance lemmas in its Sections 1–2 use no gap. Thus take the compact contact relation on \([0,B]\), with vanishing-price tips covering the whole interval and every limiting span at least one.

The two short-rail tests remain exact even at arbitrary rung prices.

* A proper return between two sites of one short rail has price at least their separation, since replacing a single span below g would otherwise give (2).
* For two rungs inverted in the opposite rail coordinates, their prices sum to at least the sum of the two within-rail separations if the combined rail lengths are below g. In fact the two-rung reversal with disjoint open interiors loses just those two short intervals of P. The entire long middle is kept, with every undirected edge. Thus a violation gives (2). At an interior meeting split the two paths there and use the first test separately.

Likewise a two-jump or four-jump reversal on small groups with positive limiting savings and total normalized within-group spans below one is still forbidden. In the [four-jump order table](four_jump_interval.md#three-possible-orders-for-four-jumps) all three intervening portions are kept in full. Only the within-group edges are lost. When the argument requires disjointness of the jumps at small positive start separation, a meeting itself gives (2) by the single-span test. No length-only replacement using more of the old edges is needed.

## 2. Crossing and metric collapse

Use [the crossing proof](gap_collapse.md#2-keeping-an-interval-with-sparse-loss) in the **original graph** G. No persistence under preliminary deletions is needed in this version. The bounded rail rank and short-prefix steps cited there use a lower price for all proper ears from an interior interval to its exterior. For an uncrossed contact that lower bound follows by taking a limit, since the two intervals are separated by a fixed positive fraction of p. The remaining tests count disjoint physical paths and use the original unweighted maximum p and circumference at most \(2p\), not a gap in the lengths.

Thus as there an uncrossed proper contact, meaning any contact other than the pair of global ends, gives a connected subgraph F containing a whole interval I of P and no other P site. It has \(o(p)\) deficient sites and the contact itself restores a shorter option than I. The local maximum is at most \(p-(b-|E(I)|)=p-\Omega(p)\). But **any** shortening of I in F splices on P, with the same edge loss. Therefore \(\Delta_F(I)\ge g\). The block calculation at the start gives a contradiction. Every proper contact is crossed.

The endpoints of P have distance \(o(p)\) by [physical detour divergence](physical_detour_diverges.md). Apply the [intrinsic tree argument](gap_tree.md) and [regular level refinement](gap_collapse.md#3-a-regular-level-has-only-two-visits). The signed-area argument uses ordinary short generators. The only contact restrictions in the refinement are the vanishing-price metric identifications, ordinary two- and four-jump tests and shortcut span condition already checked. Connectivity at each regular level uses actual \(o(p)\) paths in G. A nontrivial tree would give an uncrossed proper contact, so the original diameter on the sites of P is \(o(p)\).

## 3. Reassembly and edge loss

Use [the finite decomposition](finite_strips.md). Its occupied interval and order tests were verified in Section 1. The crossing and small diameter give the two layouts and a short traversal on each isolated trim as there. The proof of [the interior perturbations](strip_perturbations.md) uses exactly the same two local tests on the rails, including in its rank steps. To be explicit, the exterior isolation and the marked-path cuts use the absence of a vanishing-price contact from an interior point to an outside point, the actual one-rail layouts and the original maximum and circumference bounds. The [distant rank proof](distant_strip_rank.md) takes the inversion and span bounds of Section 1 as its only order inputs for [guided alternatives](guided_activations.md), [long same-rail steps](long_same_rail.md), [third exits](internal_exit_count.md) and [high openings](high_arm_failures.md). Neither maximizing a family of independent prices nor the ambient distance and signed-interval tests need a numerical gap. The two rail tests also suffice for [the traversal conversion](corridor_conversion.md).

Apply [the mixed partition](strip_partition.md) and [paired assignment](paired_strip_parity.md). They produce one simple terminal path Q with
\[
          0<b-|E(Q)|\le c g,\qquad |E(Q)\setminus E(P)|=o(g)
\]
for some constant \(c<1\). For the second assertion, every longitudinal passage uses ordinary edges of its two rails except for actual rungs of **total** price \(o(p)\). Every other change uses only finitely many vanishing-price links, with margins and checkpoint joins on P.
 The count of pieces and trims is fixed before taking the asymptotic error. Cross-support disjointness uses the one-span shortcut test at distinct starts and the absence of escaping limiting contacts from the isolated trims. No orientation matters in counting the retained edges. It follows that
\[
               |E(P)\setminus E(Q)|
                   = b-|E(Q)| + |E(Q)\setminus E(P)| < g
\]
eventually, contradicting (2). This proves (1) for 2-connected G. The initial block calculation proves it for connected G with an enlarged constant. In that calculation a local maximum can be smaller than p and the local bivalent bill is at most \(2z+2\).

## Consequences under sparse deletions

Suppose G is 2-connected with \(p\to\infty,\ z=o(p)\). Delete any \(o(p)\) edges while keeping the terminals connected. Work within their surviving component. It has \(o(p)\) low sites, the same order permission and maximum at most p. Its minimum is \(o(p)\) by [the external distance estimate](external_distance.md), using the original shortest path as ambient witness. Therefore (1) permits a sequence of shortenings from **any** surviving terminal path to a surviving shortest path changing \(o(p)\) edges at each step. Two shortest paths differ by \(o(p)\) edges even without an interpolation. This connects any two surviving paths with \(o(p)\)-size steps and nonincreasing then nondecreasing lengths. In particular the proof of the edge-loss bound in the original graph did not need the edge-deletion assertion it now implies.

For any real-valued statistic f on undirected path edge sets with
\[
                 |f(R)-f(S)|\le |E(R)\triangle E(S)|,
\]
the successive attainable values have gaps \(o(p)\). This holds uniformly even if f varies with the graph or the deletion, including negative edge weights in \([-1,1]\), the number of retained edges in an arbitrary set, minimum distances to prescribed path families in symmetric difference, and the minimum over a finite collection of such scores. No simultaneous interpolation of separately specified values is implied.

The connectivity and statistic conclusions in fact hold on an arbitrary connected graph of this class with \(p\to\infty,\ z=o(p)\). The shortest length may then be macroscopic. Connect two shortest paths one nonbridge block at a time. The maximum of the **individual** block minima is \(o(p)\) by physical detour divergence applied with the same bivalent bills, so each exchange costs \(o(p)\) in symmetric difference. Compulsory bridges need no change.

In particular the theorem supplies the weighted scalar conclusion for every assignment of weights in \([-1,1]\), including the count of retained edges of a prescribed set. For nonnegative weights on a 2-connected graph, the weighted minimum is also \(o(p)\) by the ordinary minimum. The [reservation argument](power_reservations.md) uses the stronger proximity in edge sets to transport simultaneous choices across a power.

This is a written strengthening using the same dependencies. Its scope is the scale of the maximum, and the small edits need not be single elementary exchanges or preserve parity.

The [finite controls](check_small_edit_descent.py) and [receipt](check_small_edit_descent.txt) exercise the directed loss measure on all 174,551 terminal paths in labelled graphs through six vertices with the same fixed pair of labels, including 35,164 articulation splices. They check the component and edit bookkeeping independently of the dyadic comparison or asymptotic conclusion.
