# The speed of a locally longest line with sparse cuts

Let a stationary oriented line L have all the hypotheses of
[ambient tiles](ambient_tiles.md). Impose two further conditions.

1. Each component W off L has at most two ends.
2. Every finite connected induced set F off L can be realized
   in a finite 3-connected host with losses only at the sites of
   F with neighbors outside F in the given graph, and passes the
   [site comparison](site_deficit.md) hereditarily, including F.

These hypotheses concern the connected graph seen by the root.
In particular L is the only line in the given decoration. We prove

    ambient metric speed v < 1/2 almost surely.                 (1)

The 3-connected host and comparison requirement is available
by local transfer in the application. We allow infinite components
off L. There is no moment condition on the size of a finite component.

## Sparse contact sets

Call the neighbors on L of W its feet. We first show that almost
surely every W has o(n) feet in [−n,n]. This is immediate for a
fixed finite W.

Here are details allowing the choice of a distinguished component
if the assertion fails. Give the components independent uniform
marks in [0,1] conditional on the graph, all distinct almost surely.
At each L site put unit mass at the mark of each incident component.
By stationarity these measures averaged along each tail have a
common almost sure weak limit, by the ergodic theorem on a countable
dense family of continuous functions and the degree bound. If one
component has positive upper density, its mark is an atom of this
measure (apply the closed-set bound to its singleton). Thus on an
invariant event of positive probability one could select one such
component invariantly. For example restrict to positive upper
density above a fixed rational bound and take the least mark in
the finite set. The ergodic theorem applied anew to the selected
feet gives a positive common density on both tails. In particular
the consecutive gaps at distance n are o(n), by subtracting counts
at endpoints of intervals of length a fixed positive fraction of n.

Each block of W is finite. Otherwise from an infinite 2-connected
block take two disjoint links to L with distinct endpoints on both
sides, trimmed at last and first hits respectively. This uses
2-connectivity and Menger for two links, since no one vertex cuts
the sets apart. The links up to L stay in W. The block has
arbitrarily long paths between the two specified sites. Indeed
there are paths through arbitrarily distant vertices by two-fans
and local finiteness. This contradicts local maximality on L.

Fix one neighbor in W at each selected foot and join successive
neighbors by shortest paths inside W, using independent continuous
labels to break ties equivariantly. The length in W plus two is
at most the corresponding gap by maximality. Coincident neighbors
require no edges within W. The resulting walk has two proper tails
going to different ends of W. In detail, a step based at index i
lies within o(|i|)+1 of L_i as |i| grows. By positive metric speed
each finite set is eventually avoided. The two tails eventually
miss one another by the uniform ambient distance estimate on
[−n,n] with n the larger absolute index. If they went to the same
end of W they would have to pass through the same distant cut
vertices, since W has only finite blocks. Here the block-cut tree
is locally finite, and a proper tail tends to an end of that tree.

The walk trace is connected, with finite blocks and exactly two
ends. The two proper tails exhaust it apart from finite middle
segments. Follow the unique double chain in its block-cut tree,
choosing a shortest passage in the trace across each visited block
with the same tie convention. This gives an invariant oriented
double ray Q off L. Orient it toward the positive walk tail. The
orientation and the construction use no root.

Mass transport can now be used on the union of L and Q. Assign each
site of Q to the start foot of the earliest walk step visiting it.
There are only finitely many visits to each site. At a start foot
the assigned number is at most the gap to its successor. This has
expectation at most one per L site, including zeros, by sending one
unit from every line site to the preceding foot including itself.
Add each line site to its own cell. Weight the root law by cell size
and then choose a uniform site of that cell. This has finite positive
normalization. Transport on L of the total transport between cells
proves mass transport on the two lines. But the
[two distinguished lines argument](line_root_one_end.md#if-two-lines-can-be-distinguished)
excludes this situation. Its finite-line step needs no cut hypothesis.
This proves the sparse contact assertion.

## Finite connected pieces across a growing span

Suppose v≥1/2 on a set of positive probability. We work in a
realization there satisfying all the preceding almost sure results.
There exist finite connected induced sets F in components W off L,
with all of the following properties, along a sequence.

* The extreme feet of F have indices x≤0≤y and n=y−x→∞.
* The number of edges from F to L is o(n). In particular W itself
  has o(n) feet in [−n,n].
* At most two sites of F have neighbors in W outside F.

If some W is infinite, its feet are unbounded in both directions
almost surely. A component with finitely many feet separates an
infinite side from the line tails on their deletion, contrary to
one-endedness of the ambient graph. For components with an extreme
foot and infinitely many feet, send one unit from each foot to
that extreme, treating minima and maxima separately. The degree
bound and stationarity rule this out. Now exhaust any such W by
finite parts with at most two exits. In the locally finite block-cut
tree of finite blocks cut at one distant articulation along each
of its at most two ends, retaining the middle and the cut sites.
Any infinite remaining branch would give a further end. Include
all finite branches in the middle. This gives the required sets
by the sparse contact assertion.

If all components are finite, one-endedness gives paths outside
each growing central interval connecting the two tails. Between
successive hits of opposite sign there is a crossing ear. It
cannot be a chord for large central intervals by positive speed.
Take F=W its entire component. The spans diverge, and the orders
do too by the same speed bound. For each fixed K count sites
in [−n,n] incident to components of order >K. Their conditional
frequency tends to zero as K increases by the ergodic theorem and
conditional monotone convergence. This proves the assertions also
for these varying components.

## Crossing a dyadic

At each actual incidence from u in F to L_i use the coordinate i−x
on u. Keep all such incidences. Any passage in F between sites
carrying distinct coordinates extends by two edges to an ear. Its
length before extending is between half the coordinate separation
minus o(n) and the coordinate separation. Use the ambient speed
estimate and local maximality, respectively. The
[cluster separator theorem](cluster_separator.md) now gives mesh
o(n) among the feet. Its losses away from the incidences are at
most two. The pair comparison does not require a choice between
different hosts of the same foot.

Take a spanning tree of F and add one edge to each distinct foot
as a leaf, choosing any of its actual incidences. Give each leaf
the color equal to its tree parity plus its line index modulo two.
For a pair of like color at distance S on L the tree path has a
price p of the parity of S. Local maximality and ambient speed give

    vS−o(n) ≤ p ≤ S.

No power of two can lie in [p+vS+εn,p+S−εn] on pairs of separation
Ω(n), for any fixed ε>0 and sufficiently large n. Indeed use
[ambient tiles](ambient_tiles.md) to close by a path inside the
line interval and off W, avoiding the remainder of L. This gives
one physical simple cycle.

For clarity, two colors cannot maintain this avoidance on a mesh
of size o(n). Rescale the interval to [0,1], and take convergent
subsequences of the two closed color sets in Hausdorff distance
(allow one empty). Their limits cover [0,1], so one contains a
closed interval of positive length. On that interval the points of
that color, allowing o(1) at its ends, have successive gaps o(1).
In original indices start at their first leaf a and move through
them in order. Write T=Ω(n) for their span and

    f(j) = dist_tree(a,j) + (1+v)(j−a)/2.

Here j,a stand for the corresponding line indices. The first value
is zero and the last ≥T−o(n) since v≥1/2. Every jump is o(n)
by the triangle inequality and the upper bound on tree prices.
Take a dyadic D in [T/4,T/2]. At first crossing, f(j)=D+o(n)
and S=j−a≥T/8−o(n). Since v<1, D is strictly inside the forbidden
interval by a positive multiple of n for some fixed ε. This proves
(1). A fixed rational choice of the necessary small tolerances
suffices in each realization.
