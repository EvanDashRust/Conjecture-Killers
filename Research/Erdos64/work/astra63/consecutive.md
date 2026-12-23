# Consecutive integer lengths through a prescribed passage

Use finite simple undirected graphs. A dyadic is \(2^j\)
with \(j\ge2\). All unweighted lengths count physical edges.
Use N as in [the one-defect comparison](terminal_comparison.md).
These are written deductions, using computer-assisted inputs
through [the parallel-label theorem](parallel_labels.md).

**Theorem.** For every fixed r, let G be connected, dyadic-free
and of order below N, with distinct roots s,t of degree at
least two. All other vertices have degree at least three except
possibly one further bivalent. If the union of simple s,t
paths has sufficiently large order, there are r consecutive
integers among their lengths. The paths witnessing them have
the **same first edge and the same last edge**, chosen in the
proof. In a 2-connected graph this union is the entire graph.
With no further bivalent it is also the entire graph by N.

The distinction from the [previous runs](spare_progressions.md)
is that there is a single interval of integers with no parity
filter. No location is claimed. The result applies also at
order at most N, in the uniform threshold sense explained
at the end.

## Rigid skeletons with almost all substitutions bounded

We use [rooted reduced SPQR decompositions](clean_strands.md#decomposition-and-clean-pieces)
with an additional edge between the terminals. Each child is
a link with private interior and two distinct poles. Each node
is opened at its parent edge. S gives a series path, P parallel
alternatives and R a 3-connected simple skeleton minus its
parent edge. Any child can be used on a path at its parent by
a circuit through the parent and child edges. A menu using one
child lifts through arbitrarily many ancestors by fixing all
outside choices and reversing its traversal if needed. No
assumption is made that all children occur together.

Let R have growing order n and parent edge e. Mark \(o(n)\)
other edges as exceptional with arbitrary nonempty through
menus. Every ordinary edge of \(R-e\) is expanded by a single
edge or a connected link, 2-connected upon adjoining its pole
edge, with all internal degrees at least three. Assume a
uniform bound w on the internal path lengths within each such
link. The ordinary physical graph X with the skeleton sites,
omitting e and all exceptional links, is dyadic-free and of
order at most N. Then the expanded traversals between the
ends of e in \(R-e\) have arbitrarily long intervals of
consecutive integers with fixed end incidences.

Indeed mark the ends of e and the exceptional links in X,
padding to at least three skeleton sites. This is \(o(|X|)\),
and includes every low site of X. No connected two-contact
interior off the marks contains a skeleton site. Otherwise
its nonempty set of skeleton sites has at least three
outside neighbors in R by 3-connectivity. Follow a physical
passage towards each such neighbor on an appropriate edge.
The first exits are distinct by privacy, as no exceptional
edge is incident to the inside set. With no skeleton site
the interior is in one link and has no path longer than w.

Restore the exceptional edges as edges for routing only.
This gives a 2-connected host. Indeed \(R-e\) is 2-connected
by 3-connectivity. Replacing an edge in a 2-connected graph
by a 2-terminal link as above preserves 2-connectivity.
After an interior deletion each remaining fragment reaches
a pole, and the poles are still linked on the outside. After
a pole deletion the link stays connected to the other pole.
Thus [the last application of the parallel passage argument](parallel_passage.md#from-a-central-block-to-arbitrary-terminals-in-a-larger-graph)
applies. The incidences are physical when actual passages
are supplied at the exceptional links. With abstract integer
menus choose one price at each such edge and fix it for the
whole run. This proves the assertion, including the case
of **all bare** ordinary edges.

## Ordinary links

An ordinary link other than a bare edge is made of nonbridge
blocks with possibly one bridge at each interface or end.
Both ports of each nonbridge block are bivalent within that
block by N. At least one such block exists, as consecutive
bridges would give an internal bivalent. Thus the link has
a unit change by [unit passage](unit_passage.md).

First prove the ordinary conclusion without fixing the end
incidences. Suppose there is a contrary growing sequence.
There are boundedly many blocks by unit addition. Take a
growing nonbridge block. All its descendant links fail
to have r consecutive lengths by lifting. For each nonbare
link X write \(k(X)\ge1\) for its largest width of a
consecutive run, i.e. a run of \(k(X)+1\) prices.

At P the width is at least the largest child width. At S
it is at least the sum of the nonbare child widths. At R
we claim
\[
                 k(\text{node})\ge k(X)+1
                 \quad\text{for every nonbare child X}.       \tag{1}
\]
This follows from [the rigid menu proof](canopy.md#every-rigid-parent-adds-a-menu)
with the [two-mark step theorem](two_mark_step.md)
in place of its gcd assertion. Here are the details.
Denote the relevant two edges by e (parent) and f (child).
It suffices to get two increments one or two apart outside
X along circuits through both. A run of at least two integers
and its translate by one or two unite to an interval.
A third nonbare link on a common circuit supplies the unit
increment directly. Assume there is none.

* If e,f meet at a, all edges of \(R-a\) are bare since
  each lies on a path between their other ends in this
  2-connected graph. Also a has skeleton degree three
  as both poles of the opened expansion have degree two.
  Indeed their degrees are at least two and no other site
  is low. Thus \(R-a\) has at most one bivalent besides
  the indicated ends. Use [the spare unit](spare_unit.md).
* If e,f are disjoint and all other links bare, the
  two-mark theorem applies since \(R-\{e,f\}\) is
  physical, hence has no square or octagon.
* Otherwise for disjoint e,f every other nonbare h makes
  \(\{e,f,h\}\) an edge cut by [the three-edge criterion](two_mark_boundaries.md#a-body-behind-three-sites-away-from-the-ports).
  For independent edges this is Lovász's criterion in
  [DeVos and Nurse, Theorem 1.2, p. 350](https://www.journals.muni.cz/eurocomb/article/download/35582/31459/58972#page=2).
  If h meets one of e,f, delete that common site and use
  2-connectivity to go through the remaining edge. There
  is at most one such cut, by the nesting and difference
  argument in the rigid menu proof. The two shores are
  nontrivial since e,f are disjoint. They are physical,
  2-connected, with at most one extra bivalent each besides
  the ends of e,f there. Use the spare unit in one,
  fixing a passage in the other.

All these choices still allow every passage of X, independently
of orientation. This proves (1).

Choose the least K for which links with \(k\le K\) among
all these decompositions have unbounded orders. By (1)
all children of rigid nodes of width K have uniformly
bounded orders. Therefore the expanded rigid nodes of
width K also have bounded orders, since otherwise their
skeletons grow and the preceding rigid result applies
with no exceptional links.

Now use the [aligned-tree argument](canopy.md#bounded-numbers-of-menus-force-aligned-trees).
For clarity the only properties of its menu rank needed
here are the inequalities just proved. At S there are
at most K nonbare children separated or flanked by at most
\(K+1\) bare edges. Unless a single nonbare child of width K
is the whole list of nonbare children, the expansion is
bounded. Thus P nodes of width K have unbounded orders.
Each has exactly two alternatives, each giving one incidence
at each pole by N. Each nonbare alternative is a series
piece with two end bridges, the remainder being either
bounded or another P of width K. This uses the reduced
tree and the bounded expanded R case. At most one alternative
is bare. Expanding until the bounded remainders gives the
two aligned copies of a rooted tree with bounded insertions
at its leaves, allowing bare edges between corresponding
internal vertices. The tree height must become unbounded.
The [height bound including bare levels](power_extras.md#excluding-unbounded-aligned-trees-with-bounded-insertions)
forbids this. Its order comparisons apply here exactly
as in [the ordinary finite argument](terminal_progressions.md#assembling-the-finite-graph).
This proves the ordinary assertion without fixed incidences.

To fix both end incidences in an ordinary 2-connected block,
take its root node. This cannot be series. Every child of
a P or R incident to a root has just one incidence at that
root since its degree in the block is two. A growing child
therefore suffices by the result just proved, even if the
end incidences at other poles within the child vary. With
only bounded children use the rigid result, since P has
two children. On a growing chain freeze its end blocks if
there are many blocks. With boundedly many use a growing
block and fix all others.

## One further bivalent

Use the [chain to the spare](spare_progressions.md#the-chain-to-the-spare)
in a 2-connected graph. A contrary growing sequence has
bounded ordinary children off this chain by the fixed-edge
ordinary result and lifting. Every rigid skeleton on the
chain has bounded order by the rigid result here, omitting
the one continuing link as exceptional. The S and P bounds
in the chain argument are unchanged. For S one need only
freeze the first and last links before summing the unit
changes. Thus the chain grows.

Count exactly the nodes in that argument, including its
additional R slots with no internal bivalent. A counted
node gives an increment of one or two outside the freely
usable continuation. To choose a unit independently at
the bottom, reserve the **whole expansion** of the deepest
counted node. If it is S, use its counted ordinary child
and fix the rest. If it is R, the opened expansion has
terminal degrees at least two, all other degrees at least
three except for the spare, so use the spare unit theorem.
All higher increments are compatible with these options.
Their sums with a unit give consecutive integers.

Here is the end check. If arbitrarily many counted nodes
give a unit outside the continuation, use only those units
and freeze a bottom passage, losing at most two increments
by [tracking the first departure of a pole](spare_progressions.md#fixing-the-end-incidences).
Otherwise arbitrarily many counted nodes have disjoint
parent and continuing edges, since all counted S and
adjacent-edge R nodes give a unit. Fix choices through
one such disjoint transition above an unbounded number
of counted nodes, and through its ancestors. Neither
root can remain a pole below that transition, so the
deepest unit and the increments beneath the transition
are free, with end incidences fixed.

We thus have bounded count and a growing uncounted
subchain. Its exclusion by [the physical rails](spare_progressions.md#two-rails-and-the-sum-of-their-displacements)
and [the slot and spacing argument](spare_progressions.md#excluding-long-remaining-runs)
uses only bounded ordinary links off the chain and
the same comparisons. This is a contradiction.
For connected graphs the [block-chain reduction](spare_progressions.md#connected-graphs)
charges at most one loss outside the two ports across
all the nonbridge blocks and consecutive-bridge joints.
This proves the stated path-union version.

## Cycles through every edge

In a graph H attaining N, every prescribed edge e is on a
cycle of each of r consecutive lengths, for sufficiently
large comparison order depending on r. One can keep the
two cycle edges immediately next to e fixed as well.
Indeed H is 2-connected. In \(H-e\) the paths between
its ends cover the whole graph by cycles through e and
any second edge. Use the theorem at the two ends, allowing
the possible extra bivalent. If e meets the unique defect,
first delete the leaf it creates and start the passage at
the other neighbor of that defect. The remaining roots
are distinct, of degree at least two, with all other
degrees at least three. The missing leaf edge is fixed.
In either case restore e at the end.

All threshold conclusions here are uniform implications
with the stated order comparisons. In particular an unbounded
sequence of failures of the theorem at orders at most N
would force \(N=\infty\), where all the strict comparisons
hold. There is no explicit finite threshold, and no inference
that a finite minimum can be replaced by an arbitrarily
large one. A run at an unspecified position can miss every
dyadic. This result and [the lower bound on the number of
lengths](parity_global.md) do not determine the needed
arithmetic position.
