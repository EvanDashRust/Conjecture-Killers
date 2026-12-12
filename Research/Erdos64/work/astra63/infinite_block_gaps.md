# Cycle lengths in an infinite block

There are two issues in continuing
[the vertex packing argument](vertex_rank.md) inside an
infinite 2-connected block. Even an infinite region of
overlapping short cycles need not give the desired residues.
Also, stationarity and minimum degree with **no marks**
permit arbitrarily large multiplicative gaps.

All graphs below are simple and locally finite. All paths
and cycles considered for lengths are finite and simple.

## A sufficient condition and the geometry of large gaps

For \(L\ge3\), relate edges by chains of cycles of length
at most \(L\), consecutive cycles having an edge in common.
Include the trivial relation of each edge to itself.
Call the resulting equivalence classes the classes at
scale \(L\). An infinite class is itself 2-connected on
the incident vertices, by taking unions along finite
chains and using connectivity after each deletion.

**Proposition.** In an infinite 2-connected graph \(H\),
every edge lies on arbitrarily long cycles. If some class
at a fixed scale \(L\) is infinite, then for **every**
edge the successive gaps in its cycle lengths are at most
\(L-2\) from some point onwards. The same conclusion holds
for the unbounded set of simple path lengths between any
two prescribed distinct vertices.

To see unboundedness, two edges of a 2-connected graph lie
on a common cycle, by subdividing them and using two disjoint
paths. Likewise there is a path between any prescribed pair
through any prescribed edge, by two disjoint links to its
ends, allowing trivial links. These uses of Menger hold for
finite terminal sets also in an infinite graph, for instance
by the finite number of augmentations in the disjoint paths
algorithm. Edges arbitrarily far from a fixed vertex exist
by local finiteness.

Start with a cycle through the prescribed edge, or a path
between the prescribed terminals, using some edge of the
infinite class. Carry a designated edge along successive
short cycles to a distant edge of the class. In one move
a cycle \(C\) of length at most \(L\) shares the current
designated edge with the current path or cycle. Choose the
next designated edge on \(C\). If it is not already in the
current object, take the arc of \(C\) containing it between
consecutive contacts with the current object. The ends are
distinct since there is a shared edge. Replace the old
segment between the ends, in the cycle case choosing the
one omitting the prescribed edge. This stays simple,
retains the prescription, and increases length by **at
most** \(L-2\). Decreases are allowed. The first crossing
of any sufficiently high length threshold proves the
proposition.

The same proof gives a necessary condition for large gaps.
Fix an edge \(e\) and two successive cycle lengths \(a<b\)
through it. For \(L\le b-a+1\), every edge in its class at
scale \(L\) is on some cycle through \(e\) of length at
most \(a\). Indeed start on the \(a\)-cycle and none of
the moves can cross the gap. Thus that whole class is in
the radius \(\lfloor a/2\rfloor\) ball around either
endpoint of \(e\). Unbounded successive ratios therefore
require arbitrarily large scales \(L\) at which the whole
class at \(e\) has radius \(o(L)\) along those scales.
If the distance reached by these classes divided by \(L\)
tends to infinity, the successive ratios tend to one.

## Parity and a test by disjoint links

Suppose again that some class is infinite at fixed scale
\(L\). Removing any finite vertex set leaves such an infinite
class somewhere. Indeed the graph of short cycles with
edge overlap is locally finite, and only finitely many
short cycles touch the removed vertices. Deleting finitely
many vertices from its infinite connected component leaves
an infinite component.

If \(H\) is bipartite the through-cycle result already
gives even lengths. Otherwise choose any finite odd cycle
\(D\) of length \(d\) and an infinite class \(J\) avoiding
it. Take two vertex-disjoint links between \(D\) and \(J\),
shortening to avoid both internally. For the infinite
target it suffices to use two prescribed distinct sites
there before shortening. Write \(p,q\) for the resulting
contacts with \(D\) and \(x,y\) for those with \(J\).
For every simple \(x,y\) path of \(J\), the two arcs
between \(p,q\) close two cycles of opposite parity
through every edge of either link. The choices of arc
length differ by \(\delta\le d-2\). Each parity therefore
occurs unboundedly through a **common** edge with eventual
successive gaps at most \(L-2+\delta\). Indeed take
the \(x,y\) lengths in increasing order and at each one
choose the closure of the required parity. The increase
at each step is bounded by that number and a threshold
crossing suffices. This does not give both parities at
an arbitrary prescribed edge.

More generally suppose a finite connected set \(S\) and
such a surviving \(J\) have two disjoint links with interiors
off both. If the link ends in \(S\) admit \(L-2\) consecutive
path lengths within \(S\), all sufficiently large lengths
are realized on cycles through both links. Indeed the
intervals obtained by translating those lengths by the
two link lengths and a path length in \(J\) leave no gaps.
When \(J\) is bipartite it suffices to have \(k\) consecutive
lengths of the required parity in steps of two, where
\(2k\ge L-2\). Thus in a dyadic-free block every such
pair of link ends must fail the consecutive-length test.
For example a connected finite region where **every**
pair of distinct contacts passes the first test is
excluded by 2-connectivity. This argument never assumes
simultaneous compatibility of separate path witnesses.

## A unimodular example with unbounded ratios

Here is an obstruction to obtaining a ratio bound from
stationarity, cubic degrees and the local comparisons
alone. It is a graph with **no marks**. No assertion is
made that its finite approximants have global dyadic
exclusion.

Start with a hexagon \(Q_0\), one edge designated for
attachment to its parent. Recursively choose
\(m_i\equiv2\pmod4\), \(i\ge1\), so large that
\(m_i>2^i|V(Q_{i-1})|\). On an \(m_i\)-gon designate
every other edge, reserving one designated edge for
its parent. Glue a separate copy of \(Q_{i-1}\) along
each of the other \(b_i=m_i/2-1\) designated edges
by identifying just that edge with the copy's parent
edge. Use fixed cyclic orders and orientations for these
identifications. This defines \(Q_i\). Write
\(n_i=|V(Q_i)|\), so that
\[
                n_i=2+b_i n_{i-1}.
\]
The shared edges in each polygon are a matching. The
graphs are simple and 2-connected, with degrees two and
three. The polygon adjacency graph is a tree. Every
vertex belongs to just one polygon or to the two on a
shared edge.

Every simple cycle has length
\[
                 2+\sum_{A\in U}(|A|-2)                   \tag{1}
\]
for a nonempty connected set \(U\) of polygons.
For instance, strip leaf polygons one at a time. A
cycle using a private edge of a leaf contains its whole
path away from the shared edge. Unless it is just the
leaf cycle, replacing this path by the shared edge gives
a simple cycle in the remaining graph, shortening by
the leaf length minus two. The selected polygons in the
remaining graph include the neighbor, since only that
polygon now uses the shared edge. This proves the formula
and the connectivity claim by induction, with the
additional observation that every cycle edge belongs to
a selected polygon.

### The infinite block

Root \(Q_j\) at a uniform vertex. It has a local limit
\(X\) with an infinite ancestral line of polygons and
all the prescribed finite side branches. Assign a vertex
to its highest-level polygon. For a nonroot polygon of
level \(i\) the number it owns is \(m_i-2\), with
\(m_0=6\). The top polygon owns two more. Put
\(B_0=1,\ B_i=\prod_{h=1}^i b_h\). The mass at each
level \(i\le j\) is proportional to \((m_i-2)/B_i\),
with an extra \(2/B_j\) at the top. These weights are
summable since for \(i\ge1\) they are \(2/B_{i-1}\).
The limiting mass at level zero is positive.

At each fixed level, conditional on ownership there,
the root is uniform on the owned sites and the successive
child indices leading up to the top are independent
uniform choices at the corresponding levels. Taking
this infinite sequence constructs the limit. A bounded
physical ball sees only boundedly many steps up the
ancestral line, since consecutive shared edges have
disjoint ends. Thus this is local convergence. Uniform
finite rooting gives unimodularity of \(X\) by passing
the mass transport identity to the limit on bounded
balls and then increasing the radii. The degrees are
bounded throughout.

Almost surely \(X\) is the nested union of the finite
2-connected graphs along its ancestral line, hence is
2-connected. Formula (1) applies to every finite cycle.
In particular all cycle lengths are two modulo four.
Furthermore every cycle shorter than \(m_{i+1}\) uses
only polygons of levels at most \(i\). By connectivity
of \(U\) it lies in one copy of \(Q_i\). Therefore
\[
          \text{no cycle has length in }(n_i,m_{i+1})
                  \qquad(i\ge0).
\]
Since \(m_{i+1}/n_i\to\infty\), even the total cycle
spectrum has unbounded successive ratios. The same is
true at every edge by unboundedness of through-cycle
lengths.

### Cubic ambient graph

The bivalents of \(X\) have positive root probability,
since all four owned sites of a level-zero hexagon
are bivalent. Fill these degrees by bridges to
other copies in a unimodular way. For each fixed \(j\)
take two equal groups of many disjoint copies of \(Q_j\),
root uniformly, and choose a uniform bijection between
the sets of bivalent vertices in the two groups, adding
one edge at each pair.

As the number of copies tends to infinity, any fixed
explored neighborhood almost surely in the limit meets
a tree of copies. Indeed at each fresh matching exposure
the conditional probability of returning to an already
explored copy tends to zero. A first arrival lands at
a uniform bivalent site of a fresh copy. These choices
are independent in the limit. Next let \(j\to\infty\).
The root copy converges locally to \(X\) and the arriving
copies to independent versions of \(X\) rooted conditionally
on being bivalent. This conditioning is valid by its
positive limiting probability. Only boundedly many
explorations are needed at each fixed radius by the cubic
degree bound. Thus the final rooted law is unimodular,
again by the finite laws and bounded degrees, and is
stationary for simple random walk by cubicity.

Every matching edge is now a bridge, and each component
after its deletion is infinite. All cycles are confined
to single copies of the infinite block and have the
gaps above. No finite connected subgraph with minimum
degree two and at most one bivalent exists. In a cubic
graph its vertex set could have at most one edge leaving
it, whereas there is no finite component and no bridge
with a finite side. Thus the empty-mark local comparisons
in [the vertex theorem](vertex_rank.md) hold as well.

This example is not a finite counterexample to Erdős 64.
It leaves open the effects of a positive probability of
marks joined to a common apex, and of requiring global
dyadic exclusion in finite approximations. Individual
infinite blocks in this example have bivalents repaired
by other infinite directions.

## Dense finite windows from metric diameter

Here there is a positive result requiring neither stationarity
nor a degree condition. A sequence with bounded ratios on
an arbitrarily long **finite window** is weaker than bounded
ratios of the entire increasing spectrum.

Let \(G\) be any graph. Measure the diameter \(D(C)\) of
the vertex set of a simple cycle using distances **in the
ambient graph**. Suppose
\[
                         |C|\ \ge\ 56\cdot 4^K D(C)             \tag{2}
\]
for an integer \(K\ge1\). Then there are \(K+1\) cycles,
including \(C\), through one common edge, in decreasing
order with consecutive lengths satisfying
\[
                 \tfrac12 n_i\le n_{i+1}\le\tfrac78 n_i.
                                                                    \tag{3}
\]
Thus, for any \(L>1\) and \(m\ge2\), taking
\(K=(m-1)\lceil\log_{8/7}L\rceil\) gives \(m\) cycles
through one edge in **increasing** order with successive
ratios in \([L,2L)\). Indeed work down the list, stopping
each time the length first becomes at most \(1/L\) times
the last chosen length, then reverse the selected list.
This applies also to finite graphs.

To prove (3), start with any current cycle of length \(n\)
and diameter \(D\), where \(n\ge56D\). Join two vertices
at cyclic distance \(\lfloor n/2\rfloor\) by a shortest
ambient path \(P\) of length at most \(D\). Split \(P\)
at all its contacts with the cycle. For each resulting
section take a shorter arc of the cycle between its ends,
choosing arbitrarily in a tie. These arcs have connected
union containing the original two vertices, so cover at
least \(\lfloor n/2\rfloor\) cycle edges.

Choose edge-disjoint arcs of total length \(s\) with
\(n/7\le s\le n/2\). If a single arc suffices, use it.
Otherwise all lengths are below \(n/7\). Greedily take a
longest remaining arc and discard those sharing an edge
with it. The discarded arcs and that chosen arc together
cover at most three times its length, since they extend by
at most that length on either side. The full selection
therefore has total length at least
\(\lfloor n/2\rfloor/3\ge n/7\). Stop on first reaching
\(n/7\), before reaching \(2n/7\).

Replace just the chosen arcs by their corresponding
sections of \(P\). This produces a physical simple cycle.
The new interiors miss the old cycle, are disjoint from one
another since \(P\) is simple, and the old arcs can meet
only at ends, allowing two replacements to abut. The
total replacement length is at most \(D\). The resulting
cycle has length between \(n/2\) and
\(6n/7+D\le7n/8\), with at most \(D\) edges outside
the old cycle. Every new vertex is within \(D/2\) of
the old cycle, so the new ambient diameter is at most
\(2D\).

Starting with (2), at step \(i\) the length is at least
\(|C|/2^i\) and diameter at most \(2^i D(C)\), so all
\(K\) steps are possible. All edges introduced in all
steps together number at most \((2^K-1)D(C)\), less
than the length of the last cycle. An edge of that
last cycle which was never introduced must occur on
every cycle. This proves the claim.

Consequently, if the desired window with ratios
\([L,2L)\) is absent, **every** cycle inside an ambient
radius-\(R\) ball has length less than
\(112\cdot4^K R\). This bound is uniform in the ball
center and in the graph. It restricts the remaining
case of [the scale theorem](edge_scales.md) to graphs
with linear bounds on the circumference of metric balls.
It does not produce a dyadic just by crossing a scale.

## A hereditary width consequence

Fix \(m,L\) as above and put \(\kappa=112\cdot4^K\).
If the window of \(m\) cycles with successive ratios
in \([L,2L)\) through one edge is absent, then every
finite subgraph \(F\) on \(n\ge2\) vertices has
\[
                 \operatorname{tw}(F)
                 \le 4\sqrt{\kappa n\log n}.
\]
Also every finite subgraph within an ambient radius-\(R\)
ball has treewidth at most \(\kappa R\) for \(R\ge1\).
These statements concern absence of the window at **all**
sizes under consideration, not merely failure of a
positive-density packing at a particular cutoff.

For the local assertion take a depth-first search tree
in each component of the subgraph. The bag at \(v\)
contains \(v\) and each proper ancestor with a neighbor
in the descendant subtree rooted at \(v\), including
\(v\) as a possible neighbor. These are tree decomposition
bags. Every edge has comparable ends and is covered at
its lower endpoint. Each occurrence of an ancestor below
its own bag brings it into all intervening bags. An
included ancestor other than the parent, joined to a
descendant by the indicated edge, gives a cycle closed
by the tree path. Its distance up the tree from \(v\)
is less than the circumference, bounded by \(\kappa R\).
The parent alone causes no difficulty even for a forest.

For the global assertion fix an integer \(R\ge\log n\).
In the current remaining graph take a ball of some
radius \(i<R\) whose next layer has at most
\((n^{1/R}-1)\) times its order. Such a radius exists
from any center by multiplying the growth factors from
radius zero through radius \(R\). Keep this ball as a
piece, set aside the next layer, and remove both before
repeating. No kept pieces have edges between them.
The union \(Z\) of the set-aside layers has size at most
\(2n\log n/R\), since \(\exp(x)-1\le2x\) on \([0,1]\).
All pieces have treewidth at most \(\kappa R\) by their
ambient radius. Add \(Z\) to every bag, joining decomposition
trees arbitrarily, to obtain
\[
              \operatorname{tw}(F)
                   \le \kappa R+2n\log n/R .
\]
If \(n\ge\kappa\log n\), use
\(R=\lceil\sqrt{n\log n/\kappa}\rceil\). Otherwise the
trivial bound \(n-1\) suffices.

In particular there are balanced vertex separators of
order \(O(\sqrt{\kappa n\log n})\). Assign each vertex
to one containing bag and take a weighted centroid of
the decomposition tree. Removing the centroid bag leaves
components of order at most \(n/2\), since vertices outside
that bag have their bags confined to a single branch.
By recursion, for any \(\epsilon>0\) one can delete at
most \(\epsilon n\) vertices to leave components of order
bounded solely in terms of \(m,L,\epsilon\). Indeed stop
at order \(B\ge3\), and among pieces of order in
\((2^j B,2^{j+1}B]\) the total order is at most \(n\)
since no two such pieces are ancestor and descendant.
The total fraction removed is at most a constant times
\[
                 \sum_{j\ge0}
               \sqrt{\frac{\kappa\log(2^j B)}{2^j B}},
\]
which tends to zero. This is a vertex deletion conclusion.
An edge deletion bound also needs control of degrees.
