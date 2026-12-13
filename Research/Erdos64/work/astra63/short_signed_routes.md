# Short cycles of each attainable parity through two prescribed edges

Assume the [connecting forest hypotheses](short_forests.md).
Delete any \(o(n)\) vertices and edges to obtain \(H\). The
following holds uniformly for any two distinct prescribed edges
\(e,f\). For **each parity attained** by a physical simple cycle
through both edges in \(H\), there is such a cycle of length
\(o(n)\). More generally one may prescribe any one attainable
binary sum on the cycle edges, with arbitrary labels
\(\sigma:E(H)\to\mathbb F_2\). Only ordinary physical lengths
are used for the size bound. In particular the theorem does
not shorten one parity by switching to the opposite parity.

We use the sublinear forest property in the form of
[short routes](short_routes.md). Its path parity assertion works
with arbitrary binary labels. In place of a nonbipartite block
use a block with a circuit of sum one. A breadth-first tree,
with vertex colors given by root-path sums, has a conflicting
edge and gives such a circuit of length at most twice the
diameter plus one. Otherwise the coloring proves fixed
path sums. Both arcs of the circuit used at the end of that
argument give different sums.

## A signed criterion

We recall the signed two-edge criterion of DeVos and Nurse
([Theorem 1.1](https://www.journals.muni.cz/eurocomb/article/download/35582/31459/58972#page=2)).
Here is an independent proof for the case used below, via
[acyclic currents](../shore_push/FourConnectedMarkedFlow.md).
In a finite simple 3-connected \(F\) with disjoint marked
edges, give the unmarked edges arbitrary binary labels. The
two-path totals in \(W=F-\{\text{marks}\}\) between the
two endpoint pairs, requiring vertex-disjoint paths and
allowing either pairing, attain both sums if and only if
\(W\) contains a cycle of sum one. A cycle through both
marks is exactly such a pair with the marks restored.
Necessity follows by taking the symmetric difference.

Call the ends of the marks sources and sinks respectively.
The graph \(W\) is connected by 3-edge-connectivity.
First suppose \(v\) cuts \(W\). Contracting the components
of \(W-v\) in \(F-v\) gives a connected bridgeless
multigraph with at most two edges between components.
Thus \(v\) is not a port, and there are exactly two
components, each with one source and one sink.
A cycle of sum one is contained in one component with
\(v\) restored. Its two ports admit disjoint links to
the cycle there. Otherwise after deleting one site some
surviving cycle site could not be reached from either
surviving port. More precisely Menger would leave **all**
surviving cycle sites separated from all surviving ports.
Deleting \(v\) as well would then separate a remaining
cycle site from the opposite component in \(F\).
Use the two arcs and a fixed path in the other component.

Suppose now \(W\) is 2-connected. Average a finite
collection of directed linkages from sources to sinks
so every port incidence is positive and every ordinary
vertex has throughput strictly less than one. To see
existence, one can avoid any ordinary site by Menger
in \(F\) minus that site. To use a first edge \(ax\)
at a source \(a\), find two disjoint paths in \(F-a\)
from \(x\) and the remaining source to the sinks by
2-connectivity. Trivial paths are allowed at a common
site. Reverse for sinks. Such disjoint paths cannot use
a mark since its two ends belong to different paths.

Cancel directed cycles of flow, including opposite
arc pairs, to leave acyclic positive support on its
active sites. No port incidence is canceled. If the
support is disconnected it has two components with a
source and sink each. Link the components by two
vertex-disjoint paths in \(W\), with interiors off
the support. No tip is a port by positivity there.
Send tiny equal positive rational amounts on these
paths in opposite directions across the two components.
Balance within each component by signed changes on an
undirected path between its tips. Preserve every old
sign and strict ordinary capacity. Choose the orientation
of the two new paths so no directed path in the first
component leads from its incoming tip to its outgoing
tip, possible by acyclicity. Thus the support is now
connected and still acyclic as a directed graph.

If this support has no undirected cycle of sum one,
its vertex coloring agrees with each supported label.
A cycle of sum one in \(W\) gives an ear with distinct
ends in the support and color-disagreeing sum. Indeed
with two or more contacts split the cycle at them.
Otherwise link the support to the cycle disjointly
twice by 2-connectivity, trimming both ways and using
a trivial link for an existing contact. Choose the arc
giving disagreement. Direct the ear in topological
order of its ends and add a tiny rational flow, again
balancing within the old support by signed changes on
a path. The same strict conditions persist. We now have
an acyclic support with an undirected cycle of sum one.

Split ordinary vertices by unit-capacity arcs with
label zero, and give the other arcs capacity one too.
The rational current is positive and strictly below
capacity on split arcs. The same holds on ordinary
arcs since they are incident to a split site or to a
port with at least two positive incidences. Lift the
signed traversal of the odd-sum cycle to a circulation
on the split graph by balancing at every split site.
For sufficiently divisible \(q\), both \(q\) times the
current and that integral flow plus the circulation
are in the box \([0,q]\). Each decomposes into \(q\)
unit linkages. Indeed for a \(q\)-box flow \(x\) with
the port demands multiplied by \(q\), use lower and
upper bounds \(\max(0,x-q+1)\) and \(\min(1,x)\).
The flow \(x/q\) is feasible and integrality gives an
integer choice with the same demands. Subtract it and
repeat. Acyclicity and split capacity make each choice
an actual linkage. The two total binary sums differ,
so individual linkage sums cannot all agree. This
proves the criterion.

## Reducing to one rigid node

Take a short cycle through \(e,f\) by [the unsigned result](short_routes.md).
If its sum is wrong, compare it with a cycle of the desired
sum. Both lie in one nonbridge block. Follow the
[reduced SPQR path](../shore_push/VertexPairStripCells.md#extracting-cells)
in that block between the two edge leaves, retaining the
actual expansions off the path. At each node remove just
the two interface links. The two cycles give choices of
disjoint passages between the two interfaces, possibly
with a stationary path. Some node has different binary
totals in the two choices. It suffices to obtain the other
total there with sublinear physical order. All remaining
choices are kept from the short cycle. Running intersection
and privacy of the expansions make this substitution valid
in either pairing. In particular a parallel node cannot be
the changed node.

We clarify inheritance of the forest property throughout.
It is inherited by the whole block since paths between
its sites stay there. It is inherited by a connected
portion with a bounded number of contact vertices, also
allowing several components. After any further small
deletion, include the surviving contacts among the terminal
sites. Remove these contacts temporarily, so the remaining
components are whole components of the exterior-deleted
graph in the block. Reconnect via auxiliary cliques at
the terminals and contacts, as in
[the first forest transfer](short_routes.md#from-forests-to-simultaneous-connectivity).
Only sublinearly many sites are needed. This applies
uniformly to the physical node minus its marks, to
each individual unmarked expansion and to the unmarked
chains at a series node. The scale for all order estimates
remains the original \(n\). All uses of short routes inside
these pieces need only the inherited forest property.

At a series node the through paths run along two fixed
chains of links. For a change of sum some link used in
the short choice has a passage of the other sum. Take a
short one there by the path result. At a rigid node with
incident marks the common site stays stationary. Remove
it and use the same path result between the two other
ends. This leaves the rigid case with disjoint marks.

## Capturing an odd circuit in a small completion

Write \(F\) for the simple 3-connected skeleton at this
node and \(W\) for its graph without the two marks.
Each unmarked link \(g\) is represented by a physical
network touching the rest only at its two poles. Give
\(g\) length equal to the shortest physical passage
length and label equal to the binary sum on one such
passage. Every individual length is \(o(n)\), uniformly
by the forest property. Also the resulting length metric
on \(W\) has diameter \(o(n)\), since between skeleton
vertices distances are exactly the physical distances
in the expanded unmarked node. The latter is connected
since \(W\) is.

We can ensure a cycle of binary sum one in \(W\),
changing the representative of **at most one** link.
Indeed, if the projected linkages with the chosen labels
have different sums, their difference suffices. Otherwise
some link \(g\) used in one of the linkages has a physical
passage of the opposite binary sum. It has such a passage
of length \(o(n)\) by the path result. This link belongs
to a cycle of \(W\). A bridge would form a three-edge
cut together with the marks by 3-edge-connectivity, so
could not be used on a cycle containing both marks.
If the labels gave no cycle of sum one, reverse just
this label by changing the representative. Diameter
and largest individual length are still \(o(n)\) because
only one link changed.

Take a shortest-path tree of \(W\) in these positive
lengths. A conflicting edge for the tree binary colors
gives a fundamental cycle \(C\) of sum one and length
at most twice the diameter plus the largest edge length.
Protect the sites \(S\) of this cycle and the four ports.
These number \(o(n)\), with at least four distinct sites.
Apply [short routes](short_routes.md) with \(k=2\) to
the expanded unmarked node with terminals \(S\), restoring
the two virtual marks for connectivity tests only.
Project the resulting small subgraph back to \(F\),
keeping the marks, its skeleton vertices and any links
for which it contains a complete passage. Also keep
\(C\) in full. In this small skeleton, after deletion of
any at most two vertices all surviving members of \(S\)
are connected. Indeed in the expanded graph they are
connected after such skeleton deletions by 3-connectivity
of \(F\), and short-route paths between skeleton vertices
project to whole links.

Every simple cycle of this small skeleton has sublinear
total length in the representatives chosen above. For
links off \(C\) apart from the one possible change,
the chosen passages are shortest and are no longer
than the complete passages in the small subgraph.
These have disjoint interiors, and the number of links
on a simple cycle is at most the small skeleton order.
The cycle \(C\) and the one exceptional representative
cost \(o(n)\) separately.

Finally make a 3-connected completion. Whenever deletion
of at most two vertices disconnects the current graph,
discard one component missing \(S\). If it has two
attachments add a single edge between them if absent,
represented by a path through that component and labeled
by its binary sum. This preserves the surviving connectivity
condition on \(S\), by compression after each possible
deletion. It also preserves the cycle \(C\), its labels
and the marks. The process ends with a simple 3-connected
graph since there are at least four protected sites.
Every added edge has a private expansion by construction.

The signed criterion in this graph yields cycles through
both marks of both binary sums. They expand to simple
cycles of the small skeleton, hence to sublinear physical
choices with the marks removed. This proves the theorem.
The argument concerns a single prescribed pair at a time.
It neither fixes a pairing of the two routes nor asserts
one sublinear support for all signed two-edge queries.
