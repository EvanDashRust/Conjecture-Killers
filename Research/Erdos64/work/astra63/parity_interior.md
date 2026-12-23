# Intervals arbitrarily near the longest length in a prescribed parity

**Theorem.** Let H be any finite simple 3-connected graph of
maximum degree at most a fixed Δ. Delete vertices and edges to
obtain a dyadic-free graph G, and take a longest simple path
P between prescribed distinct terminals in a chosen attainable
parity in G. Write m for its length in edges. Along a sequence
with m→∞ suppose there are only o(m) deletions in all. Then every
Hausdorff limit A of the sets

    { (m−length(Q))/m : Q a simple path in G with those
                         terminals and that parity }

contains a nondegenerate interval inside (0,ε) for **every** ε>0.

This applies also if most of the ambient graph has been discarded
but only o(m) retained vertices are incident to missing edges of H.
It suffices there that G be a physical dyadic-free subgraph and
that the count of those vertices be o(m).

In particular at a [two-defect minimum](../shore_push/UnrestrictedPoleCuts.md)
(minimizing order, then edge count) with bounded maximum degree,
its 3-connected completion needs just
one edge deletion. The theorem needs no minimum-order comparison,
relative order bound or cubic restriction. In a bounded-degree
3-connected dyadic-free graph this applies to either parity of
cycles through any fixed edge or angle after deletion of that
edge or middle vertex, whenever their maximum tends to infinity.
The overall graph need not stay 3-connected after deletion.

The proof uses [interlacing families](interlacing_interval.md),
[short separated windows](separated_windows.md), the elementary
[marked spread inequality](rail_spread.md) and the earlier
[3-connected packing theorem](one_hub.md). The last has ineffective
constants. These are written arguments. The proof does not require
the computer-assisted factor-two detour margin. No density on the
integer grid or individual dyadic follows from the limit conclusion.

## Disjoint short windows

Suppose A avoids nondegenerate intervals in (0,ε) for some ε>0.
The interlacing result then gives the hypothesis of the separated
window lemma. Take its disjoint groups of one or two windows and
their physical subgraphs. They cover Ω(m) sites of P, in o(m)
windows, each of length o(m). We can and do omit the endpoints
of P. In the disjoint union of these subgraphs only o(m) sites
have any incidence of H missing. Call such sites marked. All
allowable substitutions within a window, otherwise off P, are
actual replacements on P.

Discard a group if it has a negative-saving ear with both ends
in a single one of its windows. Such an ear must be odd in saving,
and two such groups would give a negative even saving by using
both. Hence at most one group is discarded, costing o(m) sites.
All remaining ears within one window cost at most their spans,
without a parity qualification.

## Charging all nonexact feet

Let W be a component off P in one of the retained groups, and
let e_W count its incidences to the windows. Write k_W for the
number of marked vertices inside W. Its feet in each of the
at most two windows are taken as one list of distinct sites.
For f≥2 feet in the list, write S for their extreme span and r
for the largest saving between the extremes through W. Then

    2(f−2) ≤ r,               S ≤ 18r + 2(e_W+k_W) + 1.           (1)

For the first bound attach the feet by pendant edges to a tree
in W. The walk through the leaves in index order has length at
most S, yet traverses the path between the extreme leaves of
length at least S−r and each of the other pendant edges twice.
For the second keep W and just the two extreme feet as terminals,
with their incidences and no rail edge. Mark every internal site
that has lost an incidence relative to H. There are at most
k_W+e_W of them. The [marked test](rail_spread.md) passes by
3-connectivity in H. The maximum terminal length here is at
least S−r and at most S, the minimum is S−r. Apply the spread
estimate to get (1).

The sum of e_W is O(m), and that of k_W is o(m). Fix 0<δ<1/36.
For lists with 0<r<δS absorb the term 18r to obtain total
S=O(m) uniformly in δ, since each component occurs at most
twice. Thus total f=O(δm) using f≤5r/2. Consider the other
positive lists, with r≥δS. Take the first window per group,
then the second. For either family their hulls cover o(m) sites.
Indeed otherwise greedy disjoint selection in decreasing span
gives total span Ω(m), since each rejected interval is covered
by the triple of a selected one. Use the attaining ears.
Each component occurs only once in this selection. Pair the odd
savings and use the even ones individually, omitting at most
one odd saving. We have independent choices, each saving o(m),
and total Ω(m). The scaled partial sums would put an interval
starting at zero in A. Thus total f here is o(m) by bounded
degree. Send δ to zero. It follows that all positive lists cost
o(m) feet counted with multiplicity.

Remove all W having a positive list or a mark inside. Only o(m)
components are removed, and any other list on a removed component
has at most two feet. Thus the removal costs o(m) new marked
sites along P. In every remaining W all its H incidences are
present, each window has at most two feet, and all passages
between two feet of one window are exact. That is, they cost
precisely the separation, which is at least three by simplicity
and square exclusion.

## Why very large external pieces cannot remain

A full W now has at least three feet. With only one or two,
their deletion in H would separate W from an omitted site of P,
contradicting 3-connectivity. The same argument excludes any
nonempty interior of W attached to the rest of H at just one
or two sites.

Use the [equal-passage analysis](square_root_gap.md#exact-passages)
for the double list or lists. The union Y of passages between
two feet in one window has at most 3e_W internal sites. Indeed
a graph where every edge lies on a terminal path and all
simple terminal paths have the same length has
at most 3k−2 internal sites for k internal bivalents, for length
at least two. Each such bivalent needs a separate exit to
the other window, directly or through a component hanging off
the block chain, giving k≤e_W. Every incidence of the first
two feet to W belongs to this chain since W is connected.

If the other window has just one foot, a component in W off
Y would have only its one attachment to Y and that other foot
as possible exits, impossible. If the other window has two
feet its corresponding chain Z meets Y. Otherwise all exits
from Y would go through one site since Z minus its two feet
is connected and contains all the opposite neighbors. This
would imply k≤1, incompatible with exact length ≥3 by the
equal-passage bound. When the two chains meet they cover W.
Indeed a component off their union has no further foot, and
can attach at most once to each chain. Distinct attachments,
one exclusive to each chain, would give a second attachment
to Y by following Z to the intersection. With only one
attachment the component cannot exist. Hence in every case
|W|≤6e_W. These arguments use 3-connectivity of H where the
earlier equal-passage analysis used small-order tests.

## Closing the boundary for the packing theorem

Keep the windows, all their retained chords and the remaining
W with their incidences. This physical graph J has order O(m),
is dyadic-free, and its set B of sites missing an H incidence
has size o(m). It omits a vertex of H. Therefore after deletion
of any at most two J vertices, every nonempty remaining component
contains a surviving member of B. In H avoiding the deleted
sites one can travel to the omitted vertex. Stop just before
the first edge of this walk not in J. In particular B is nonempty.

Add a fresh prism (two equal cycles with corresponding vertices
joined) with each cycle of length max(3,3|B|). Join each member
of B to three different private vertices of the prism. This
is a simple 3-connected graph. The prism remains connected
after up to two vertex deletions: if both are on one cycle,
the other cycle joins what remains, and if one on each there
is still a surviving rung. Every remaining J component reaches
it by at least one spoke at a surviving B vertex. The maximum
degree is bounded by max(4,Δ+3). Deleting the new edges, o(m)
in all, meets every dyadic cycle.

The augmented graph has order Θ(m) and a vertex-disjoint
packing of paths covering Ω(m) vertices in o(m) members.
Discarding paths shorter than any fixed threshold costs o(m).
This contradicts the [edge transversal bound](one_hub.md)
for bounded-degree 3-connected graphs. It proves the theorem.

**Scope for Erdős 64.** The intervals occur in the limits, even
for paths whose length is sublinear in the ambient order. We do
not know how to fill them at integer resolution, extend them
far enough to straddle a power, or reduce every minimum-degree-
three graph to the hosts here with the needed properties.
