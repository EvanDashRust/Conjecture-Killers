# Bounded pathwidth with exceptional vertices of unrestricted degree

**Deduction, 12 December 2026.** A dyadic cycle is a physical simple
cycle of length \(4,8,16,\ldots\). We use the written
[two-ended argument](../shore_push/VertexSeparatorLimit.md) and
the computer-assisted [robust strand theorem](../shore_push/RobustApexMarkedStrands.md)
from revision becce34. A [hand proof](clean_strands.md) of the
strand result is also available. No numerical threshold or Lean proof
is claimed.

Fix a pathwidth bound \(p\). In a sequence of finite simple graphs
\(G\) of minimum degree at least three and order \(n\to\infty\),
let \(Z\) have size \(o(n)\). Call its elements hubs. Suppose

* the **whole graph** has pathwidth at most \(p\),
* \(F=G-Z\) is 2-connected,
* degrees within \(F\) have uniformly vanishing tails, i.e.
  \(\lim_{L\to\infty}\limsup_{n\to\infty}
       n^{-1}\sum_{v:\deg_F v>L}\deg_F v=0\).

If there is no dyadic cycle, only \(o(n)\) ordinary vertices
have a neighbor in \(Z\). If in addition **\(G\) is 3-connected**,
such a dyadic-free sequence is impossible. This includes one
vertex of unrestricted degree with all others of degree at most
\(\Delta\), at fixed pathwidth and all sufficiently large orders.
For one hub even the length of a forced cycle can be bounded in terms
of \(p,\Delta\).

**Packing version.** Under the same sequence hypotheses including
3-connectivity, there are \(c>0,L<\infty\) such that eventually
at least \(cn\) dyadic cycles of length at most \(L\) can be chosen
pairwise disjoint **outside the hubs**, using no edge inside \(Z\).
In particular they are edge-disjoint, and one can avoid any
specified edge for sufficiently large \(n\). For one unrestricted
vertex the constants and threshold depend only on \(p,\Delta\).
This does not guarantee avoidance of the vertex.

Indeed failure allows a subsequence indexed by \(j\) with maximal
packing of the stated type through length \(j\) of size below
\(n/j^2\). Mark the ordinary sites of the packing as exceptional,
forming a set \(X\) of size at most \(n/j\). Every dyadic through
length \(j\) using no edge inside \(Z\) meets \(X\). In the proof
below we prove mark sparsity for this stronger setting as well
(take \(X\) empty for the original statement).

## Keeping the actual hub ends

Mark all ordinary sites adjacent to hubs. A simple path in \(F\)
between marks together with two spokes can have *different* outer
ends. Allow also a single ordinary vertex with two distinct hub
neighbors. For any fixed power \(D\ge2\), at most \(p|Z|\) such
links of length \(D\) can be packed with disjoint ordinary interiors
avoiding \(X\), for large indices so \(2D\le j\).
A return to one hub would give a dyadic cycle (impossible at length
two by simplicity). Parallel links form a physical \(2D\)-cycle.
The remaining links form a simple minor on the hubs by contraction
of private interiors. It has at most \(p|Z|\) edges since pathwidth
is minor monotone and implies \(p\)-degeneracy. Contracted intervals
are unions of intersecting intervals and the vertex with first right
endpoint sees all its remaining neighbors there. For one hub no
such link exists even under just bounded-length cycle exclusion
as long as the bound includes \(D\).

Thus \(o(n)\) ordinary vertices have multiple spokes, counting
\(X\) too. For each fixed
\(D\), ordinary sites of a maximal packing together with \(X\) form a set of size \(o(n)\)
hitting all links of length \(D\).

## A stationary sequence of bags

Use a path decomposition of \(F\) with one introduction or one
forgetting per step, empty at both ends. Each ordinary site has a
nonempty interval of active bags, and incident intervals overlap.
There are \(2|V(F)|\) steps. Encode in a finite alphabet using \(p+1\)
slots, recording marks and multiple-spoke flags and recording each
edge at the introduction of its later endpoint. View the sequence
from a uniform step. Pass to a subsequence where the laws on every
fixed window converge. Consistency gives a two-sided stationary
process since only a vanishing fraction of origins see an endpoint.

At most \(p+1\) intervals span any step, so the fraction of sites
with interval length above \(L\) is \(O_p(1/L)\). Almost surely
every introduction and every forgetting in the limit belongs to a
finite interval, by counting their endpoints and taking \(L\to\infty\).
Slots occupied forever may be ignored. Indeed the degree-tail
hypothesis implies that sets of vanishing relative size have
vanishing relative total degree, by cutting at any fixed degree
then taking the limit. Thus the sites of interval length above \(L\)
are incident with \(o_L(1)n\) edges in the iterated limit. Each
incident edge has a unique recording step, so almost surely no
edge recorded anywhere touches a permanent slot. All incidences of
any finite-interval vertex are visible within its interval.
Similarly no multiple-spoke flag occurs. A fixed finite link
would include a hitting site whose introduction is in the finite
window containing all its ordinary intervals. The probability of
this is zero, first for each window and then over the countable
union. Consequently no two distinct marks in the limiting graph
have a simple path of length \(D-2\) for any dyadic \(D\ge4\).
Ordinary dyadic cycles are absent too since no introduction
in the limit belongs to \(X\).

Every unmarked site has degree at least three and every marked
one at least two. There is no finite nonempty component behind
the deletion of at most one vertex, by 2-connectivity of \(F\)
and transfer of all incidences of that finite set. In particular
each component is infinite. If mark sparsity fails, pass to a
subsequence with positive limiting probability of a marked introduction.

## Finding a sequence of bounded separators

The union of intervals in a physical component is an interval
unbounded in at least one direction. At most \(p+1\) components
extend to positive infinity, since any finite collection of them
meets one common bag. The same bound holds to the left. Thus the
set of finite extremes of all components is stationary and of
bounded cardinality, hence empty almost surely (sum the equal
probabilities over integer positions). Select a component uniformly
among the finitely many. This choice is stationary. With positive
probability the origin introduces a marked site in that component.

At such a step the component's active bag is finite, so there is
a finite connected subgraph containing it, including the newly
introduced mark. Call this a guard. For some fixed \(h\) this
event with a guard of order at most \(h\) still has positive
probability. For some fixed \(w\), also require every interval
of every vertex within graph distance \(4h+10\) of the guard
to lie entirely in the window of radius \(w\). This still has
positive probability by local finiteness. Use the pointwise
ergodic theorem for this indicator and choose a sample with
positive limiting frequency to the right. This needs no assumption
of ergodicity since the expected limiting frequency is positive.

Thin greedily to spacing greater than \(2w+2\), preserving positive
lower density. The resulting guards are pairwise at distance
greater than \(4h+10\). A path from the far left to the far right
must meet every intermediate guard, because its intervals cover
every intermediate bag index. Work with long finite lists of these
guards, retaining a number linear in the total index span \(N\).
Join the first and last by a shortest ordinary path \(P\). All visits
to any one guard span at most \(h-1\) edges of \(P\), by connectedness
and shortestness. Hence visits to different guards are not interlaced
and are ordered, since reaching a later guard requires first meeting
every intervening bag. Drop the outermost guards. The part of \(P\)
between their last and first visits, respectively, has length \(O(N)\).
In fact its internal intervals must lie strictly between the two bag
indices, with at most one introduction per index.

## A bounded comparison inside the path

Group guards in successive triples. At the first guard take
a shortest path in the guard from its chosen mark to \(P\), stopping
at first contact. The length may be zero. These arms have disjoint
supports. The other two guards bound a slot. Write \(s,t\) for
the last visit to the second and the first visit to the third.
The segment \(P[s,t]\) is strictly inside the two bag indices
except at its ends. For a slot take all vertices of the component
with intervals strictly inside, together with \(s,t\), deleting
every other site of \(P\) outside the segment. Take the induced
edges. Its number of edges leaving to the original component is
bounded by a constant \(B\) depending only on \(h,w,p\).

Indeed the only possible exterior neighbors for internal intervals
before deletion are at the two boundary bags. A deleted prefix site
strictly inside the indices comes after a visit to the left guard,
so is within \(h\) steps of it by shortestness. The same holds
for the suffix at the right. The bag vertices, \(s,t\), and all
such deleted sites have uniformly bounded number and degrees by
the required neighborhood windows. This proves the bound.

Keep only the union \(U\) of simple \(s,t\)-paths in the slot.
It is 2-connected upon adding \(st\), since after any one
deletion each surviving path fragment still reaches a surviving
end. There is no missing edge of the slot between vertices of
\(U\). Both ends are in the block containing the added edge
in the capped slot, and every edge of that block lies on a
common cycle with the added edge. Each component left outside
\(U\) in the slot has at most one neighbor on \(U\), by
the same block property applied to an ear. Each such attached
component has a leaving edge of the slot, or removal of its sole
attachment traps a finite nonempty piece. Thus at most \(2B\)
sites of \(U\) have lost incidences, counting direct exits too.

All other internal bivalents are marks, with no two joined in
\(U\) by a path of length two or six. There is no square or
octagon. By the robust strand theorem the gcd of all length
differences between the slot's terminal paths is one or two
as soon as the segment is sufficiently long in terms of \(B\).
In applying this, thin the guards once more **before** grouping
to take every \(k\)-th, for a sufficiently large fixed \(k\).
This increases the minimum segment length since the path meets
all the skipped disjoint guards. The bound \(B\) is unchanged.
The resulting slots are pairwise disjoint, miss all the arms
by window separation, and meet \(P\) only on their own segments.

## Closing the marked path

Since the slots are disjoint with total order \(O(N)\), linearly
many have bounded order. Pass to linearly many with the same menu
of path lengths and same arm length \(a\) (excluding the formal
spoke). All constants can be chosen uniformly along arbitrarily
large lists by the finite number of possibilities. By Bézout,
a fixed number of these slots together admit two choices whose
total lengths differ by exactly two. Indeed express two as
an integer combination of menu differences, allocating one
slot per unit of coefficient and reversing alternatives for
negative signs. Group the selected triples in successive packets
of this size. For each packet keep just its first arm, and take
the lower total for a baseline through all its slots.

Use cumulative baseline coordinates at these retained contacts
on \(P\). Keep one parity with at least half the contacts. Between
two surviving ranks \(i<j\) at least \(j-i\) complete packets
can change independently. Thus with translated coordinates
\(F_i\) we have simple marked paths of all lengths
\[
               F_j-F_i+2a+2u,\qquad 0\le u\le j-i.
\]
The arms miss the slot interiors even under the changed choices.
Coordinates have linear total span and linear count. The
[integer selection lemma](discrete_scales.md) with closing
constant \(2a+2\) gives a length \(D-2\) for some dyadic
\(D\), a contradiction. This proves mark sparsity.

## Returning to 3-connectivity

Apply the [pathwidth descent](../shore_push/BoundedPathwidthCubic.md)
in bulk to \(F\). Here are the details for nonuniform degrees.
Keep a disjoint family of induced connected regions, total size
\(n-o(n)\), each of pathwidth at most \(q\), initially \(q=p\).
The number of regions, total ordinary edges leaving them (counted
with multiplicity), and total marks (including \(X\) from now on) are all \(o(n)\).

The sum of their diameters is \(o(n)\). Otherwise some fixed
positive fraction of the total order lies in regions with
diameter at least a fixed positive fraction of their order.
Choosing among these to minimize (one plus leaving edge count
plus mark count) divided by order gives a growing region with
vanishing ratio. Layer it by intrinsic distances from one end
of a diameter. In a window about a uniform layer the expected
number of sites is bounded for every fixed window size. With
probability tending to one a fixed window sees neither a mark
nor a lost incidence. Thus exactly the stationary layer proof of
[VertexSeparatorLimit](../shore_push/VertexSeparatorLimit.md#transfer)
applies. All incidences of any fixed finite set in the limit
transfer to the original graphs, all ordinary vertices there
have degree at least three, and no finite nonempty piece can
be trapped by removing at most two sites, by 3-connectivity
of \(G\). The two-ended argument rules out such a dyadic-free
limit. This invokes only its local hypotheses, with no degree
bound or connectivity assumption on the regions beyond connectedness.

In each region delete a shortest path between the first and
last nonempty bags of a width-\(q\) path decomposition. Its
intervals meet every bag. Total deleted order is \(o(n)\),
so total ordinary degree there is \(o(n)\) by the tail condition.
The remaining components therefore satisfy all invariants at
width \(q-1\), since each has a lost incident edge. Width zero
is impossible with a sublinear number of connected regions.
This proves the second claim and the packing version. The
uniformity in the one-hub case follows by taking a sequence
violating successively the bounds \(L=j,c=1/j^2,n\ge j\)
at fixed \(p,\Delta\).

The remaining difficulty even at bounded pathwidth includes finite
orders, and graphs where removing the vertices responsible for a
large incidence mass leaves pieces attached at a single ordinary
vertex. Such pieces cannot simply be discarded in the slot proof.
