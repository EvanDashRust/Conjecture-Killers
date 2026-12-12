# Long terminal progressions at bounded degree

A dyadic is \(2^k\), \(k\ge2\). All graphs are simple,
finite and undirected, and all paths and cycles simple.
Use the [one-defect minimum](terminal_comparison.md)
\(N\), allowing infinity.

**Theorem.** Fix \(\Delta,m\). In a sufficiently large
connected dyadic-free graph \(X\) of order **below**
\(N\), with distinct terminals \(s,t\) of degree at least
two and all other degrees at least three, and maximum
degree at most \(\Delta\), the simple terminal lengths
contain \(m+1\) terms in steps of two **of each parity**.
The two runs need not be near each other. In particular
the maximum possible size of an alternating-parity gap
between such runs is not controlled here.

There is a different uniformity in the proof. The maximum
degree bound can be replaced by uniform integrability along
every growing sequence of rigid skeletons in the terminal
decompositions. That hypothesis is on the skeletons, not
just on the large graphs as a whole.

**In a least graph.** Minimize order, size and then prefer
a defect as in [the minimum comparison](terminal_comparison.md).
At sufficiently large order for fixed \(\Delta,m\), if
the maximum degree is at most \(\Delta\), there are
\(m+1\) consecutive even cycle lengths through the defect,
or through **each prescribed edge** in the branch with no
defect. In either case this covers the actual minimum with
the specified bound. The proof does not give a bound on
the maximum degree of the general minimum. More importantly,
a run can lie entirely between successive powers of two.

## Short paths of prescribed parity in a large skeleton

Let \(R\) range over a sequence of finite simple 3-connected
graphs of growing orders \(n\), with uniformly integrable
degrees. Let \(e=ab\) be a specified edge. Suppose some
set of \(o(n)\) exceptional edges, including \(e\), meets
all dyadic cycles. Give each edge of \(R-e\) an arbitrary
label in \(\mathbb Z/2\). For **each attainable label sum**
some simple \(a,b\) path in \(R-e\) with that sum uses
\(o(n)\) skeleton edges.

First, after deleting \(e\) and **any** \(o(n)\) vertices,
the sum of the diameters of the remaining components is
\(o(n)\), and the number of components is \(o(n)\).
The latter follows by uniform integrability and connectivity.
For the former, the sites incident with exceptional edges
or neighboring a removed vertex number \(o(n)\). If the
sum were linear, use the
[uniform-layer argument](cycle_escapes.md#a-region-of-linear-diameter)
with complete distance layers from a diameter end in each
component. Concatenate their lists and choose a uniformly
random layer. The number of seams and the number of layers
meeting exceptional sites are negligible. The mean layer
mass stays bounded. Thus exactly the same argument gives
a stationary strip with no physical dyadic and with no
finite component behind at most two vertices, since a
finite trap with all its incidences would have been one
in \(R\). This contradicts the
[arbitrary-degree strip theorem](../shore_push/VertexSeparatorLimit.md).
In this application \(n\) counts skeleton vertices.
Only unexceptional unit edges are used for the local
cycle and incidence tests.

Now \(R-e\) is 2-connected. Apply the
[short linkage argument](../shore_push/ShortParityShorePaths.md)
as follows. For any cycle \(C\) there are two disjoint
paths from \(a,b\) to distinct sites of \(C\), permitting
trivial paths, with \(o(n)\) edges altogether. Indeed
use the vertex-split unit-capacity network with source
arcs at \(a,b\) and sink arcs at the sites of \(C\).
Send one path by a shortest route. The vertices \(W\)
therefore used number \(o(n)\). A residual augmentation
exists by 2-connectivity. To find a short one, contract
each component outside \(W\) to a single node in the
residual network, keeping the split nodes at \(W\).
Lift a simple augmenting path in this contraction using
a shortest path inside each visited component, at most
once each. Every such component is free of the first
path, so entry is at an input node and departure at an
output node, including the source or sink arcs.
The cost is bounded by a constant times the sum of
\(|W|\), the component count, the sum of diameters
and one. Cancel any circulations, decompose the
resulting integral flow and trim at first hits.

If there is an odd-sum cycle, some fundamental cycle
of a breadth-first tree has odd sum, by summing
root-to-vertex labels modulo two along each edge.
Its length is at most twice the diameter plus one.
Use this cycle for \(C\) and either arc between the
two hits. These give short paths of both sums.
Otherwise all paths between the fixed ends have the
same sum, by decomposing their symmetric difference
into cycles, so a shortest path suffices.

## Rerouting with a fixed parity

Now require label one on every unexceptional edge.
For every fixed \(m\), for sufficiently large indices
each attainable sum admits a progression of \(m+1\)
path lengths in steps of two, all with that sum.
Here unexceptional edges have length one and
exceptional edges other than \(e\) may have arbitrary
positive integer lengths of their indicated parity.

Pass to a subsequential local limit at uniform roots.
As in [the skeleton limit](canopy.md#large-skeletons-with-few-expanded-links),
it is almost surely infinite, one-ended and 3-connected.
In this abstract version there need be no host block.
Apply the splitting proof of
[integrable ends](integrable_ends.md#splitting-and-counting-contacts-in-blocks)
directly to \(R\) minus the exceptional edges. Charge
their endpoints as initial damaged sites, numbering
\(o(n)\). The linear edge bound and the expander
theorem apply to this physical subgraph. Each use of
ambient connectivity to rule out an undamaged hanging
part holds in \(R\), since every exit via an omitted
edge would meet damage. This gives at most two ends.
Deleting the edges does not change the rooted limit,
by uniform integrability. Finite traps behind two or
fewer sites are impossible by 3-connectivity in \(R\).
The two-ended case is excluded as in the cited limit
argument. Thus the hypotheses of the
[universal interval theorem](universal_turns.md) hold.

Consequently with probability bounded away from zero
in the approximants there is a finite induced 2-connected
region \(W\) containing the root within a fixed radius,
with colors \(c:V(W)\to\mathbb Z/2\), such that
between any two different boundary sites \(u,v\) it
has an \(m+1\) term run in steps of two of parity
\(c(u)+c(v)\). In the bipartite limit use the
bipartition. Otherwise take longer step-one intervals
and keep just the even entries, using color zero.
The property including all exits is a ball test, looking
one radius farther. No assertion of bipartiteness
of the whole approximant is used.

Choose an attainable parity and a short path of that
parity as above. With \(e\) it makes a cycle \(Z\).
Take \(W\) disjoint from \(Z\) and all exceptional
endpoints, possible by uniform integrability. Color
\(Z\) by partial sums along \(Z-e\) from \(a\).
Take three disjoint links between \(Z\) and \(W\),
missing both internally, by 3-connectivity.
Label each link by its sum plus the two colors at
its ends. Two agree. Replace the interval of \(Z-e\)
between the corresponding contacts by these two
links and any of the indicated paths in \(W\).
The parity is preserved, the paths are simple and
the lengths vary in steps of two as claimed.

## Assembling the finite graph

Argue along a putative sequence of failures with
unbounded order and fixed \(m\). The order comparisons
below work on each member individually. Equivalently
one may replace the condition of order below \(N\)
by the local comparison condition given at the end.

Every nonbridge block of \(X\) lies on the block
chain between \(s,t\). Indeed a branch off this
chain would have just one attachment and full
internal degrees, giving a forbidden one-defect
graph on pruning a possible leaf at the attachment.
There are no consecutive bridges or first or last
bridges, by the degree conditions. Every nonbridge
block has bivalent ports, since otherwise it is
itself a forbidden graph. Every such block has
both parities and a difference of one or two.
For parity add the port edge if absent, and identify
the ports if they have no common neighbor, as in
[the block argument](canopy.md#path-choices-in-the-decomposition).
Both comparisons are below \(N\). For the difference
use [the two-spare theorem](fixed_two_spare_step.md).

If there are at least \(2m+1\) nonbridge blocks,
reserve one for parity and choose one pair in
each of \(2m\) others. Taking the steps of two
and pairing the steps of one gives at least \(m\)
independent increments of two. Paths concatenate
without overlap except at the specified joints.
Otherwise some nonbridge block grows without bound.
All other passages can be fixed.

Root the reduced SPQR decomposition of this block at
an extra edge between its ports, as in the cited
block argument. Use its terminology of bare and
nonbare links. If the orders of the rigid skeletons
are bounded, the [menu proof](canopy.md#every-rigid-parent-adds-a-menu)
and [aligned-tree exclusion](power_extras.md#excluding-unbounded-aligned-trees-with-bounded-insertions)
apply unchanged to these finite blocks. For clarity,
the only comparisons used in that argument are the
absence of one-defect subgraphs, edge addition and
identification at ports of a nonbridge block, and
the tests on unused children in aligned trees.
The first three are below \(N\), and the last were
proved for the order condition directly. Exterior
neighbors used to justify family 3 operations are
unnecessary for the order comparisons. Thus an
unbounded sequence with bounded numbers of menus
is impossible. With unbounded numbers we obtain
arbitrarily long consecutive integer intervals,
a contradiction.

Pass therefore to growing simple 3-connected skeletons
\(R\), with parent edge \(e=ab\). Their degrees are
uniformly integrable by hypothesis. A maximum degree
bound on \(X\) suffices, since each skeleton incidence
lifts to a different incidence at its vertex, allowing
one extra parent incidence. Any path from \(a\) to
\(b\) in \(R-e\) extends after expansion to a passage
in the whole block by using a circuit through the
relevant link and parent edge at each ancestor.
All extra passages can be fixed independently of
the chosen path in \(R-e\). At every stage the
interiors of the expanded links are private. Each
nonbare link has both parities and a small step by
the same block argument, now allowing initial or
final bridges. A chain of bridges alone can only
be a single edge.

If the number of nonbare links has positive lower
density relative to the skeleton order, the
[many marked edges theorem](many_marked_edges.md)
supplies a cycle through \(e\) using at least
\(2m+1\) such links. Open at \(e\) and use their
independent increments and parity as before.
In the remaining case pass to a subsequence
of vanishing density. Take those links and \(e\)
as exceptional. The other links are physical,
so every dyadic cycle of the skeleton meets the
exceptional set. Both parities are attainable.
If some link is nonbare, take a cycle through
it and \(e\) and vary its parity. Otherwise
\(R-e\) is itself a physical 2-connected graph
with degrees at least three away from \(a,b\),
so apply the two port comparisons directly.
For **each** desired parity freeze a representative
path for every link to realize it on some route.
Apply the rerouting result with these lengths,
then expand. This supplies both required runs
and proves the theorem.

## Scope of the comparisons and the minimum

The same proof works for a finite 2-connected
two-contact block of the [exhaustion](canopy.md#exhaustion-by-finite-regions)
under the hypotheses there, using family 3 throughout.
Indeed those are exactly the comparisons justified
there, including for every expanded link and for
the all-bare rigid case. Thus at bounded degree
every finite set in that setting lies inside a
two-contact block with arbitrarily long step-two
runs of **both** parities. Under unimodular rooting
there are arbitrarily long consecutive cycle lengths
by closing against a disjoint bounded odd cycle as
in the [sparse case](canopy.md#large-skeletons-with-few-expanded-links).
A sufficient general finite alternative hypothesis
is that there is no one-defect subgraph, every
nonbridge block used in the decomposition or the
initial chain has both terminal parities, and the
two even tests of the aligned-tree proof hold for
each unused child. This last formulation makes the
asymptotic content independent of whether \(N\)
is finite.

At the minimum with a defect \(q\), delete it and
use its neighbors as terminals. They have degree
two after deletion and the graph is connected.
Close the even run with the two edges through \(q\).
In the [no-defect case](serial_reassembly.md) the graph
is cubic and 3-connected. Use the *skeleton* rerouting
result directly with just the prescribed edge exceptional.
In the graph minus this edge some terminal path is
odd. Otherwise 2-connectivity gives bipartiteness
by linking the terminals to any odd cycle and using
both arcs. A bipartition with both ends on the
same side is impossible, since the degree sums
on the two sides would differ modulo three.
Close the odd run with the prescribed edge.
Neither application gives an absolute scale for
the start of the progression.
