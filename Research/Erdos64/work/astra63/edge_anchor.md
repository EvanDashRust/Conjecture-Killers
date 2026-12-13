# Runs at an arbitrarily prescribed edge in an unmarked block

Let \(B\) be an infinite locally finite simple 2-connected
dyadic-free graph of minimum degree at least three. Assume every
finite subgraph passes the [two-site test](terminal_runs.md).
A dyadic is a power of two at least four. Paths and cycles are
simple and use physical edge counts.

**Theorem.** In a unimodular law with at most two ends, almost
surely **every prescribed edge** \(e\) has runs of \(m+1\)
consecutive even cycle lengths through it starting arbitrarily
far out, for every \(m\). Thus we can require any finite number
of runs with any prescribed multiplicative separations between
successive runs, all through that same edge. In fact whenever
the graph is nonbipartite the analogous conclusion holds also
for odd lengths.

For one end and three disjoint rays, use
[universal turns](universal_turns.md). Take the interior region
for \(e\) and a run of at least \(2m+2\) terms. By 2-connectivity
take a cycle through \(e\) and any edge arbitrarily far away.
Keep the exterior excursion containing that remote edge. Its
two contacts with the region are distinct since the original
cycle is simple and contains an interior edge. Substitute the
region's passage through \(e\) between these contacts. In the
bipartite case the resulting cycles are even. Otherwise the
interval has step one, so both parities are available. The
lengths tend to infinity by local finiteness.

## Finite networks avoiding the prescription

A network here is a finite connected physical subgraph with two
distinct poles, retaining all ambient incidences of each nonpole.
Adding the pole edge if necessary makes it 2-connected if it has
an interior site. Indeed after a deletion each surviving nonpole
can reach a surviving pole, by taking a path in the ambient graph
up to its first pole. Its blocks form a chain between the poles,
with no consecutive bridges by the interior degrees. Each pole
has degree at most two in the network. Otherwise its end block
would be a nonbridge block with minimum degree at least three
except possibly the other end of the block, a forbidden
one-defect subgraph.

If networks missing the **edge** \(e\) have unbounded order,
we get the desired runs for both parities deterministically.
A nonbare network contains a nonbridge block. Pruning any leaf
poles leaves a connected graph to which the
[terminal theorem](terminal_runs.md) applies, with two distinct
terminals of degrees at least two. Restore the one or two
pruned edges if necessary. Thus sufficiently large networks
offer both parity runs of any desired size. Take a cycle through
\(e\) and an edge incident with an interior site of the network.
It passes once between the poles through the network, since
all other incidences are private, and \(e\) lies on the exterior
portion. Replace the network part by the runs. Take the last
\(m+1\) terms of sufficiently long runs to place them above any
prescribed threshold.

In particular this applies if finite components behind two
sites have unbounded order and \(B\) has two ends. For any
fixed edge there are only finitely many networks containing it,
by the [escaping-pole proof](three_tracks_unit.md#a-deterministic-reduction-to-three-connectivity).
That proof only needs **two** disjoint longitudinal double rays
for this particular assertion, since each traversing ray must
use both poles. Two such rays exist by
[2-connectivity](two_ended_marks.md#ends-and-guards).
This includes prescriptions in private finite pieces. The
[three-track](three_tracks_unit.md) and
[two-track](two_tracks_unit.md) results exclude all remaining
two-ended cases almost surely.

## Surrounding a fixed edge by annuli

It remains to consider one end without three disjoint rays.
In this case every finite set lies in the interior of a finite
induced 2-connected subgraph with just two boundary vertices,
by [the exhaustion argument](canopy.md#exhaustion-by-finite-regions).
Here a boundary vertex is one incident to an edge leaving the
subgraph. Nonexistence of three disjoint rays implies that
no vertex has three rays meeting only there, by dropping that
vertex. The exhaustion only uses the absence of physical
one-defect subgraphs. Choose nested such subgraphs \(B_i\)
with \(e\) in the interior of \(B_0\), each entire \(B_i\)
strictly interior to \(B_{i+1}\). The distances between
successive boundary pairs can be made arbitrarily large by
including a sufficiently large ball around the preceding finite
set.

Assume all networks avoiding \(e\) have order at most \(K\).
We claim that **every sufficiently wide annulus** between
successive boundary pairs admits two vertex-disjoint through
paths, with the total length having two options differing
by one or two. The pairing is free. This is deterministic.

Write \(X,Y\) for the inner and outer pairs. Replace the whole
inner subgraph by the virtual edge across \(X\) and complete
\(Y\) by a virtual edge, using no physical edge across either
pair. The finite cap is simple and 2-connected, since excursions
into the inner graph can be compressed before or after a
vertex deletion. Use the
[reduced SPQR path](../shore_push/VertexPairStripCells.md#extracting-cells)
from the \(Y\)-edge to the \(X\)-edge with all unmarked links
expanded. A node on the path has two marked links, the outer
and inner interfaces. Every unmarked link expands to a network
avoiding \(e\). Indeed the interior sites of the expansion do
not include any boundary vertex, since both marked leaves are
outside the expansion. The endpoints of either distinguished
edge can occur in an unmarked expansion only as poles.

There is an important degree constraint in this direction.
At **each node**, open at its outer link, expand the remaining
links, and restore the whole inner physical subgraph at \(X\).
The result is a network. All sites besides the outer pole pair
retain their incidences since the only missing edges go to the
outer side at that pair. In particular the two outer poles of
this opened node each have degree at most two in its full inward
expansion, even when the path from the node down to \(X\) is
long. Hence at a rigid node either outer pole has degree three
in the skeleton. At a parallel node the opened expansion gives
degree two at both poles, with one incidence in each of its two
alternatives.

Take a pair of passages at each node as in the
[two-track band](two_tracks_unit.md#a-finite-band). These are
stationary at a parallel node, the two unmarked arcs at a series
node, and a cycle through the two marks with those marks removed
at a rigid node. A common mark endpoint gives a trivial passage.
By running intersection, matching the actual sites at every
interface yields disjoint simple paths through the annulus, and
any change of the total at a single node propagates.

Each rigid node permits a change of one or two.

* A usable nonbare unmarked link gives a
  [unit change](unit_passage.md) in its network.
* Otherwise with disjoint marks use the
  [rigid-node argument](two_tracks_unit.md#options-at-the-nodes).
  If all unmarked links are bare, the
  [two-mark step theorem](two_mark_step.md) applies. The
  unmarked graph is physical so contains neither square nor
  octagon. Otherwise there is a unique unused nonbare link,
  forming a proper three-edge cut with the marks. Either
  physical shore is 2-connected with at most one bivalent
  outside the two chosen contacts, giving a change of one or
  two by the [fixed-pair theorem](fixed_two_spare_step.md).
* With common mark endpoint \(w\), deleting it leaves a
  2-connected graph. Each edge there occurs on a path
  between the two other mark endpoints, by 2-connectivity.
  All are therefore bare. The degree-three constraint at
  \(w\) leaves at most one bivalent besides those two ends.
  The fixed-pair theorem again gives a change of one or two.

Suppose no change of one or two is available. There are then
only alternating parallel and series nodes. At series nodes
all unmarked links are bare by the unit change. The total
advance is one or two, since otherwise some consecutive bare
unmarked edges meet at a full-degree site of degree just two.
Between two parallel nodes the advance must be **two**.
Indeed with advance one there is a common stationary vertex
at both parallel nodes. It already has two incidences in the
inward expansion of the inner parallel node and receives at
least one more in the extra alternative at the outer parallel
node. This violates the pole bound there.

At each parallel node use the unmarked alternative as a
rung, choosing a power length \(c_j\), allowing one and two.
Such a length is available in every network. Use a direct edge
or common neighbor if possible. Otherwise identify the two
poles. The graph is simple with the fused vertex of degree
at least two and all others of degree at least three.
A dyadic cycle forced by the test must open to a pole path,
since no physical dyadic cycle exists. The rung lengths are
bounded by \(K\), since the alternatives miss \(e\).
For parallel nodes \(i<j\), the two rungs and the intervening
tracks give a simple cycle of length
\[
                        2(j-i)+c_i+c_j .
\]
The rung interiors are private and the tracks disjoint.
Both tracks move one edge at each intervening series node.
The [power spacing bound](nonbare_path.md#an-elementary-spacing-bound-including-cost-two)
bounds the number of parallel nodes in terms of \(K\) alone.
There is at most one more series node than parallel nodes.
Thus the total advance is bounded, contradicting sufficiently
large distance between \(X\) and \(Y\). This proves the claim.

## Closing with the required parity

Take all annuli sufficiently wide. Start with an inner boundary
path through \(e\) in \(B_0\), by 2-connectivity. Concatenating
the independent choices in \(n\) annuli gives paths joining
the boundary sites of \(B_n\) through \(e\), for either pairing
at any annulus. Indeed distinct annuli only meet at their shared
pairs, with boundary edges omitted. For \(n\) large there
are at least \(2m\) changes of one common size, one or two.
Pair unit changes if necessary to get \(m\) independent
increments of two.

There are odd cycles arbitrarily far away almost surely.
A first odd cycle exists by the unit change in \(B_0\).
The set of vertices on odd cycles of one fixed length cannot
be finite nonempty, by mass transport. Take the countable
union over lengths and use local finiteness. Thus choose an
odd cycle arbitrarily far from \(B_n\). By 2-connectivity
link it to \(B_n\) by two disjoint paths, trimmed to avoid
both sets internally. They necessarily meet the two different
boundary sites. The two arcs of the odd cycle give arbitrarily
long exterior closures of either parity. Closing the interior
run proves the theorem. This last step only needs distant odd
cycles, and does not presume independence of paths sharing any
interior sites.


## Prescribed finite paths at one end

In the one-ended case the same theorem holds with a fixed finite
path \(P\) on a double ray in place of \(e\). This is the exact
condition for arbitrarily long cycles containing \(P\) in this
setting. Necessity holds just by local finiteness. In arbitrarily
long cycles through \(P\), take arbitrarily long disjoint initial
sections of the exterior arc from both ends of \(P\), and take
a diagonal limit. For sufficiency the
[three-ray result](universal_turns.md#intervals-collars-and-cycles)
already allows this prescription. For the nested annulus proof
choose \(B_0\) enclosing all of \(P\) and follow the double ray
out from each end to the first inner boundary contacts. They
are distinct and give the required initial path. Use any edge
of \(P\) as \(e\), extending a trivial prescription by one edge
along its double ray if needed.

For completeness consider arbitrarily large networks missing
\(e\). Outside the vertices of \(P\) there is a 2-connected
infinite block \(J\) covering all but finitely many vertices
of \(B\), by [finite puncture](universal_turns.md#intervals-collars-and-cycles).
Follow the two tails up to their distinct first hits of \(J\).
Networks missing \(e\) of sufficiently large order have no
interior site in any prescribed finite set. Otherwise, fix a
repeating interior site and pass to a subsequence of the poles
as in the escaping-pole argument. Every site except possibly
one fixed pole eventually lies in the interior, forcing the
edge \(e\) to be included after all.

In particular choose these networks with interiors avoiding
\(B-V(J)\) and all the fixed tail segments including their hits.
An interior site is then in \(J\), and we can take an incident
edge of \(J\) there. It belongs to the network. Join the two
hits within \(J\) through that edge by 2-connectivity. This
closes a cycle containing \(P\) and making a passage through
the network. Replacement of that passage by the two parity
runs preserves \(P\), since every interior site misses it and
a passage using an interior site does not use a direct pole
edge. This proves the extension.
