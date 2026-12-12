# Full path intervals between every pair of boundary sites

Let \(H\) be a unimodular random infinite locally finite
simple 2-connected graph of minimum degree at least three.
Assume there is just one end and that **three disjoint rays**
exist. No upper degree, expansion, finite approximants or
minimality hypothesis is needed. All lengths count physical
edges of finite simple paths or cycles.

**Theorem.** Almost surely, for every finite vertex set \(S\),
every edge \(e\) and every \(m\), there is a finite induced
2-connected \(W\) containing \(S\) and \(e\) in its interior.
For *every* two distinct vertices of \(W\) incident with edges
leaving \(W\), the paths between them inside \(W\) through
\(e\) realize an arithmetic progression with \(m+1\) terms,
of step two in a bipartite graph and step one otherwise.
The starting length may depend on the pair.

In particular through each prescribed edge there are
arbitrarily long runs of consecutive even cycle lengths.
If some [class of overlapping cycles](infinite_block_gaps.md)
at a fixed finite scale is infinite, then **every sufficiently
large even length** occurs through each prescribed edge.
In the nonbipartite case this holds for all sufficiently
large lengths of either parity. These conclusions also hold
through any specified finite path already on a double ray,
with threshold depending on the prescription. In a
3-connected graph one can instead prescribe two edges
simultaneously as in [the original result](remote_switch.md#prescribing-two-edges-and-the-finite-consequence).

This removes the assumption of 3-connectivity from the
switch construction, retaining a condition at infinity.
It gives no estimate comparing progression length and
starting length.

## Three rays as a reserve

Use the [patch construction](remote_switch.md#disjoint-rays-and-guards).
A patch is a finite connected subgraph with two distinct
terminals and two disjoint rays from them meeting the
patch just at their starts. A guard is a finite connected
set disjoint from what it encloses, separating it from
infinity. Fix a finite connected region containing the
patch and the starts of some three disjoint rays. Form
three disjoint successive enclosing guards around this
region as in that construction. Each guard meets all
three rays. Include the guards and their finite sides
in the enlarged region.

For two patches with disjoint enlarged regions, delete
their vertices except their four terminals, kept with
outgoing edges only. In this graph each terminal pair has
two disjoint rays, and the union of the pairs has three.
Indeed, for any at most two deletions, consider a region
containing at most one deletion. From its pair, use one
surviving original terminal ray up to an intact guard of
that region, staying inside the region up to this contact.
In the guard reach the **last** visit of one of the three
reserve rays avoiding the deletions. Its remaining tail
avoids this patch. If it visits the other patch, reroute
between the first and last visits of the tail to an intact
guard of the other region. These visits enclose all such
excursions, and this modification misses the first patch
and all deletions. The resulting walk contains an escape.
For one deletion this works from either pair and for two
deletions from at least one. The disjoint-ray version of
Menger gives the assertions.

Now [the joining argument](remote_switch.md#joining-the-patches-while-keeping-two-escapes)
applies from the trimming of the three rays.
The modified graph still has just one infinite component.
We obtain a connector between the patches and two disjoint
escapes for the unused terminals, all disjoint, hitting
the patches only at the prescribed ends. Thus the two
path menus can be added with a fixed cost, and the new
patch again supports two disjoint escapes.

## A small step despite finite traps

Every graph under consideration contains a patch with
two terminal lengths differing by one or two. In the
3-connected case use [the rim argument](remote_switch.md#a-cycle-giving-a-switch).
Otherwise some separating pair \(a,b\) cuts off a
nonempty finite component \(D\) by one-endedness.
Choose such a triple minimizing \(|D|\). The two roots
have disjoint escapes avoiding \(D\) by 2-connectivity
and Menger. For example after any one deletion follow
a ray from a remaining root and trim to its last root.
No tail after that point can enter \(D\).

Complete \(D\) with its two roots and the edge \(ab\),
called virtual even if present. This is 3-connected.
It has at least four vertices by the degrees in \(D\).
After at most two deletions any remaining roots are
together, and any component separated from them would
be cut off in \(H\) by the deletions. It is a proper
subset of \(D\) since at least one interior vertex must
have been deleted if there is a separation. Deleting
both roots simply leaves \(D\) connected.

In this completion some peripheral cycle contains \(a\)
and misses \(b\). Take any cycle through \(a\) after
deleting \(b\) and [decompose it](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided)
into peripheral cycles avoiding \(b\), keeping a
summand using an edge at \(a\). For cycle length \(d\)
choose a site at circular separation \((d-1)/2\) for
odd \(d\), or \(d/2-1\) for even \(d\), from \(a\).
This site has an edge to the connected complement by
inducedness and degree. Reach it from \(b\) through
that complement and use either arc to \(a\).
These two paths avoid the virtual edge, giving the
desired patch in the physical graph.

On the nonbipartite event an odd cycle also gives a
patch with an odd length difference. Take two disjoint
escapes from its vertices by the same trimming and
Menger argument, and use both arcs.

For each required type of patch, almost surely infinitely
many choices exist with pairwise disjoint enlarged regions.
Indeed the set of possible terminals of that type is
invariant. More precisely, fix a radius and require
that the patch and its whole enlarged region, with
reserve starts, fit inside that radius about the terminal.
The existence of the rays can be tested by compactness.
If this set of centers were finite nonempty, sending
one unit from every vertex uniformly to it would
contradict unimodularity. Take a countable union over
radii, then space the choices out by local finiteness.

## Intervals, collars and cycles

Start with the edge \(e\) itself. Its ends admit disjoint
rays by 2-connectivity, so this is a patch. Likewise
one can start with any finite path on a double ray,
or the two-edge prescription in the 3-connected case.
Take a finite connected set containing the patch and
\(S\). Include also the two ray segments through their
last visits to this set, using those last vertices as
the new terminals. The fixed segments extend the chosen
path and the remaining disjoint tails avoid the whole
enlargement.

If nonbipartite append a distant odd patch as above
with length difference \(\delta\). In the bipartite case
put \(\delta=0\). Take \(q=m+\delta+1\) and append
\(2q\) distant small steps successively, always enlarging
the current region with fresh guards before the next
join. Pair steps of one and use steps of two singly.
This yields independent increments \(0,2,\ldots,2q\)
above a fixed base. Also using the odd step, if present,
gives all integers from \(\delta\) to \(2q\) as increments.
All paths retain the prescription and the last patch
\(P\) still has disjoint escapes.

There is an infinite 2-connected block \(B\) in \(H-P\)
with finite connected complement \(R\) in \(H\).
Indeed, in the unique infinite component of \(H-P\)
join its finitely many neighbors of \(P\) by a finite
tree. Every cut vertex lies in this tree since every
piece at the cut must still see \(P\) by 2-connectivity
of \(H\). Thus there are only finitely many blocks
by local finiteness. Two infinite ones would yield
different ends. Each component outside the infinite
block in that infinite component has a single attachment
there, hence must touch \(P\). This is the
[finite puncture argument](../shore_push/TwoCollarPeripheralAudit.md)
with only 2-connectivity required.

Stop the two escapes at their distinct first hits of
\(B\). In \(B\) take a finite 2-connected subgraph
\(A\) containing all neighbors of \(R\) there, including
these two hits. Start from a cycle and add finite ears
through missing requested sites by the two-fan lemma.
Take \(W\) induced on \(R\cup V(A)\). It is 2-connected
since after one deletion every surviving point of \(R\)
still reaches \(A\) by first exit in \(H\). Its boundary
is in \(A\). Any two distinct boundary sites link
disjointly within \(A\) to the two hits in some pairing,
allowing trivial links. Thus the patch paths extended
to these hits supply the stated intervals. Only the
individual links for the chosen pair are needed.

Finally one can close the patch itself by connecting
its disjoint escapes outside it, using one-endedness.
In the bipartite case every closure is even. Otherwise
take the initial interval sufficiently large to retain
the desired number of terms of each parity. For an
infinite overlap class at scale \(L\), choose the patch
interval of width at least \(2L\). After deleting the
patch there remains an infinite such class. As in the
[closure proof](remote_switch.md#iteration-and-closure),
the terminals link disjointly to distinct sites of this
class. The paths inside it have unbounded lengths with
eventual successive gaps at most \(L-2\). Adding the
two links and the independently adjustable patch fills
the whole claimed tail, using only even totals in the
bipartite case.

## One region for finitely many prescriptions

The same region can serve all the edges of any fixed
finite set, **separately**, and likewise all the eligible
path or edge-pair prescriptions in a finite list.
Take an individual region for each and choose a finite
induced 2-connected supergraph containing all those
regions and their neighbors, by finite ears as before.
For any two boundary sites of the supergraph take two
disjoint links into the desired individual region.
By first contact they hit two distinct boundary sites
there, so the old intervals still work with a fixed
added cost. This also proves inheritance under any
further such 2-connected enlargement.

In the finite sequences of [the original result](remote_switch.md#prescribing-two-edges-and-the-finite-consequence),
for fixed radius and fixed \(m\) the single region for
all pairs of edges in that ball can therefore be taken
within a bounded larger ball at all but an arbitrarily
small fraction of sites, for sufficiently large order.
This follows by the same limit proof. The entire boundary
is detected by looking one radius farther. Take step
two throughout, requesting twice as many terms in the
step-one case. Step one transfers when the initial ball
contains an odd cycle. Mere nonbipartiteness of the
approximating graphs may disappear in the limit.
