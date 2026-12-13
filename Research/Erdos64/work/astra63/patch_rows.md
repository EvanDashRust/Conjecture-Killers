# Clearing repeated visits to a path patch

We work in a finite simple graph with a simple path \(P\) from
\(x\) to \(y\). For bookkeeping close it by an extra formal edge
\(yx\). All our operations leave that edge in a **single** circuit,
so removing it gives a simple path with the original ends.
Changes can reorder or reverse path sections.

A row consists of a finite connected patch \(W\) and disjoint
intervals of \(P\), its visits. They lie in the interior of \(P\).
All hits of \(P\) on \(W\) are in the visits and each visit hits
\(W\). An interval can include excursions outside \(W\), or be a
single site. Rows under consideration have disjoint patches and
all their visits are pairwise disjoint. Thus an excursion within
a visit hits no other patch. We call a visit deep if it has at
least two distinct hits.

For switch rows, assume that between any two distinct first or
last hits from the relevant visits we can take simple paths in
\(W\) whose lengths contain \(a+\{0,2,\ldots,2m\}\), where
\(m\ge1\) and \(a\) can depend on the pair. It is enough to
have this property between the first and last hits of a single
specified deep visit when applying the odd case below. In the
[universal region](universal_turns.md), first and last hits
are boundary sites, since the path enters from outside and
leaves again. One can trim a visit down to its first and last
hits without changing these requirements.

## Separated tracks and helper rows

Suppose a collection of rows has \(t\) visits each. There
are \(t\) disjoint intervals called tracks in increasing
order on \(P\), each containing one visit per row. We will
use a bounded list of helper rows, with the same order in
every track after choosing the direction of each track
independently. Call these directions left to right.
There is a middle row, or a family of middle rows, between
the left and right helpers in every track. We need no
ordering among the middle rows. Take, for instance, \(4t+4\)
helpers on each side. Assume there are no prescriptions
inside the tracks. Any vertices and edges outside them on
\(P\) are retained.

At a helper row make a graph on the tracks, joining two
when an arc through this patch between their visits has
interior avoiding **all** the visits. This graph is
connected, by taking a path in the patch and splitting
it at visits. If some tracks are already unused at this
row, require avoidance of only those still in use. The
resulting graph on the remaining tracks is again connected.
All these arcs can be taken within the patch and their
interiors then avoid the exterior of the visits on \(P\).
Each arc we use ends at a hit on each of its two visits.
Continue along the original track up to that hit, dropping
the rest of the visit on the unused side.

View the exterior sections of the closed path between
tracks as a matching of the \(2t\) ends. We grow paths
inwards from either side, maintaining a matching on the
unprocessed tips. At a fresh left helper, pair two
remaining left tracks by one of the indicated arcs,
continuing all other remaining tracks straight. The
two tips **must not already be matched**. Thus we join
two paths, with their two other tips now matched, and
make no closed component. With at least three remaining
left tips this is always possible, since the available
graph is connected and the forbidden pairs form a
matching. The same rule applies at the right helpers,
independently of which tracks have been stopped on the
left. A final pair of tips can of course be joined to
close the single circuit.

At a fresh helper one may also move an active tip to
a vacant track via an edge of the original connected
graph, continuing the other tips straight. The arc
avoids their visits. In particular a lone tip can
be moved to any desired track using at most \(t-1\)
successive helpers **provided the helper graphs agree**.
We may require agreement by finite coloring throughout.
Alternatively for a lone tip one can make this transfer
in one helper, using connectivity with no other visits
to avoid. Each unused track section between helpers is
dropped entirely. No reconnection uses any dropped
vertex outside the patches besides the retained original
track sections, so the matching argument certifies
physical simplicity also.

## Odd track count

For \(t\) odd, reduce both sides to one surviving tip
each. Move these to the same chosen track before
entering the middle from either side. In that track
traverse every middle row, using the switch between
first and last hits of the designated deep visit.
All designated visits must have the same track index.
Every other track through the middle is unused. Thus
there is one simple path with **independent switches
on every middle row**, even if their order differs
between tracks. This includes \(t=1\). A switch here
means all its alternatives are permitted with fixed
surrounding sections.

## Even track count

Suppose first that the exterior matching has some
left-right pair. Their number \(q\) is even. Reduce
the left tips to two, keeping \(q\ge2\). Whenever
\(q=2\) and more than two left tips remain, take
an edge joining a cross-paired tip to a non-cross-paired
tip, by connectivity. This leaves \(q\) unchanged.
Other allowed moves decrease \(q\) by at most two.
Now reduce the right tips to two by the same rule.
Pair the two remaining left tips by a helper since
they are cross-paired. This leaves exactly two right
tips. Close these at **one** middle row through its
patch. The hits are on two different tracks, thus
distinct. Use all its alternatives, requiring the
full two-hit property here. This proves a single
switch. Relative to the original path orientation,
the initial \(q\) is positive exactly when the track
directions do not alternate cyclically.

A second case allows any number of middle rows.
Suppose one distinguished track \(h\) can be kept
straight everywhere. Require the helper arc graph
on the other tracks avoiding \(h\) to be connected.
Assume every middle switch on the intended deep
visit of some common track different from \(h\)
misses the straight visit on \(h\). Include the entire
straight \(h\) in the exterior matching, which simply
merges the two adjacent exterior sections. Now apply
the odd case to the other tracks. When moving one
tip between those tracks, take a path in the helper
avoiding the visit on \(h\), permitting passage also
along the unused visits. The helper arc graph and
the intervals of those unused visits supply the
required connection. This gives independent switches
on all the middle rows.

## Finding a linear number of middle rows

In the separated setting, let \(N\) rows satisfy
the starting requirements with the same \(t\) tracks.
Assume the visits used for switches and any distinguished
index are fixed by thinning to a common type. For fixed
\(t\) there exist the required helper rows with
\(\Omega_t(N)\) middle rows, as \(N\to\infty\).
The directions of the tracks are supplied by this
selection, so the first even case requires a check.

Indeed every \(K\)-subset for sufficiently large fixed
\(K\) contains a list of \(s=2(4t+4)+1\) rows ordered
monotonically in every track. Order by the first track
and apply finite Ramsey to the signs of pairwise
comparisons on the others. Double counting gives at
least \(\binom Ns/\binom Ks\) such lists. By pigeonhole
some choices of the \(s-1\) outer rows admit linearly
many middle rows, with their track directions given
by the outer rows. For disjoint rows of bounded order
one can use as small a fixed fraction of the available
switches as desired. The symmetric difference from
the original path is bounded by the sum of the track
lengths plus the total order of all patches whose arcs
are actually used.

For instance, in a fixed finite-order witness involving
an odd number of lines of a path limit, suppose there
are linearly many disjoint occurrences with the visits
in pairwise separated index bins, one bin per line.
Subdivide the bins further and fix subbins of total
length less than any prescribed positive fraction of
the ambient order, retaining linearly many occurrences
by finite pigeonholing, ignoring visits crossing subbin
boundaries. Thus the preceding argument gives a path
within that edit budget, with some positive density of
independent switches. The density may depend on the
budget. Its size compared with the actual change of
path length is not controlled.

## When visits are not separated

There is also a finite selection that needs no prior
separation. Suppose there are arbitrarily many rows,
each with \(k\) visits in path order, where \(k\)
is fixed. Put the visits in a fixed list of ordered
bins, with repetitions allowed, after thinning to
a common bin pattern. Require at least one common
deep visit. To keep edits small, choose bins of
diameter at most \(\epsilon n/k\), avoiding protected
items and discarding visits straddling bin boundaries.
For fixed positive \(\epsilon\) this costs only boundedly
many discards and a fixed thinning factor in a linear
family on paths of order at most \(n\). One may put
each of boundedly many protected items in its own
singleton bin.

Select \(2(4k+4)+1\) rows homogeneous in the relative
order of **all** their visits for each pair of rows,
ordering rows by first visit. This is finite Ramsey
with finitely many order types. For visit indices
\(i<j\), either all visits in column \(i\) are before
all those in column \(j\), or the two columns have
the same sign and the two visits in each row together
precede both visits in the next row in that sign order.
Indeed an inversion between the \(j\)-visit of one
row and the \(i\)-visit of another forces the second
pattern by homogeneity and the within-row order.
The latter case is possible only in a single bin.

Merge consecutive columns of the second kind, replacing
their visits in each row by the entire intervening
path interval. This is consistent along a run of such
columns. If columns \(i,j\) and \(j,l\) both have the
second pattern, take three ordered rows in their common
sign order. The last column in the first row precedes
the middle column in the second row, which precedes
the first column in the third row. Homogeneity now
gives the second pattern for \(i,l\) too. Thus merged
visits are mutually disjoint and the resulting columns
give separated tracks with the required orders.
All intersections with the chosen patches are still in
their own visits. Each track lies in one bin, so the
total track length is at most \(\epsilon n\).

The odd argument therefore gives at least one switch
whenever the resulting count \(t\) is odd. The first
even argument gives one also for nonalternating directions
with the full two-hit property. In both cases a single
middle row suffices. The second even argument applies
with a suitable surviving distinguished track. If
patch orders are uniformly bounded, the number of
additional edits beyond the track lengths is bounded
in terms of those orders and \(k\).

This last Ramsey selection alone does not give a
linear number of simultaneous switches. In particular
merged visits can contain long intervening path sections.
Nor does the proof resolve the general even alternating
case without an avoidable track.

## A nearby menu without a separation hypothesis

Here is a consequence which also resolves the even alternating
case for **one** middle switch under an end condition. Use the
uniform-root path limits of [local changes](local_reservoir.md),
keeping the original path directions. Suppose with positive
probability the root component \(B\) is one-ended, simple,
2-connected, has minimum degree at least three and contains at
least two lines. Assume on this event the underlying graph
satisfies the [universal region theorem](universal_turns.md).
This holds in the setting there since two disjoint lines
give four disjoint rays. Conditional rooting on this invariant
event preserves unimodularity.

Fix \(m\ge1\). Eventually there is an \(x,y\)-path obtained
from \(P\) by \(o(n)\) edge edits and carrying
an independent menu of \(m+1\) lengths of step two. More
precisely all the paths of the menu differ from \(P\) by
\(o(n)\) edges and the varying portion can be chosen within
a single finite region with fixed ends and common exterior.
The menu need not start on any specified side of \(|P|\),
and its parity is uncontrolled at this stage. Any fixed
bounded list of vertices and edges on \(P\) can be kept,
in arbitrary order and orientation.

### Simultaneous relative orders

Suppose some fixed \(\epsilon>0\) of the ambient order
is too small an edit budget on an infinite subsequence.
Choose one realization of the indicated event with the
universal property in which each finite rooted labeled
ball has positive probability. This last assertion follows
by countability of the finite types. Work with integer
radii \(r\) increasing to infinity in the realization.

At radius \(r\), for each line meeting the ball include
the entire line segment from its first to its last hit,
extending one step farther at both ends. There are \(k_r\)
segments, each finite. Assume \(k_r>0\). Their union and
the ball are contained in a fixed larger ball. Take a
larger ball still to bound also the order of twice the
latter radius. There are linearly many disjoint occurrences
of the required labeled pattern in the finite graphs, for
this fixed \(r\), by convergence and the greedy ball bound.
We work in the retained graph off the small deletion of
the limit construction. Full membership in \(P\) is known
at the retained sites, and all indicated line edges are
actual path edges. Thus the copied segments are disjoint
intervals of \(P\), covering every path hit of their
copied ball of radius \(r\). Regard these occurrences as
rows, with visits labeled by their original lines using
fixed individual isomorphisms.

Use bins of diameter at most \(\epsilon n/(3k_r)\),
avoiding prescribed items as before. After discarding
rows straddling bin boundaries at a visit and thinning
to common visit order and bin pattern, we can still
choose an arbitrarily large fixed number of homogeneous
rows for this \(r\). Use at least \(10k_r+20\). This
can be done at some arbitrarily large index of the
contrary subsequence. In particular the total order
of these selected balls and their segments can be taken
below \(\epsilon n/3\). Apply the preceding Ramsey
argument to the labeled visits. We obtain their total
order along \(P\), the sign of each line for the order
of the rows, and their partition into merged tracks.

These data restrict consistently within each selection
to any subset of the lines. In particular being in the
same track is precisely the second pairwise pattern
of the merging argument. Shortening individual visits
to subintervals has no effect. Take a diagonal subsequence
over radii on which, for each finite set of lines in
the realization, the restricted data stabilize. We now
have a total order on all lines, an equivalence relation
with convex classes, and a sign per class. Within each
class order its sites lexicographically by line and
then by directed line position, reversing this entire
order for a negative sign. This is the left-to-right
order of all their copied contacts within a row in
that track. These data are only used for the chosen
realization. They need not define invariant random
labels.

Thus in any subsequent fixed finite construction we can
choose the finite support **after** seeing these data.
Use a sufficiently large selected radius containing it,
keeping just the segments of the lines meeting that support.
Merge them into tracks by the stabilized partition.
Each track lies in a single bin. Enlargements of the
segments outside the support within the same bin cause
no problem. The total track lengths and all patch orders
used are within the prescribed budget.

### Selecting the switch region

If there are infinitely many classes, choose a finite
universal region \(W\) containing an interior segment of
one line. Use its step-two menu, taking sufficiently many
terms in the step-one case. If \(W\) meets an even number
of classes, append a shortest path from \(W\) to a line
site of any class absent from \(W\), minimizing over all
such sites. This adds exactly one class. Use this enlarged
connected patch for helpers. It meets an odd number of
tracks. On the designated deep track use the menu inside
the original \(W\) between its first and last hits there,
keeping the initial and final parts of the visit up to
these hits. Their interiors avoid \(W\), and all other
tracks have been stopped, so the odd argument applies.

If there are finitely many classes, choose a representative
line of each and a universal region \(W\) containing an
interior segment of each representative. Use \(W\) itself
for helper connections. On every track the first and
last hits of \(W\) are distinct boundary sites. If the
track count is odd or its signs do not alternate cyclically,
the preceding arguments supply a switch. We detail the
remaining case.

### A bypass in the unique end

For each class take the sites in it strictly before
its first hit of \(W\) and those strictly after its last
hit of \(W\), in its left-to-right order. Call these its
left and right sets. Both contain a ray, namely the
appropriate tail of the extremal line hitting \(W\).
All these sets are disjoint and outside \(W\).

The alternating case has no exterior cross pair. Reduce
the left tips to two by the helper procedure, and likewise
the right tips to two. Thus the remaining exterior
matching pairs the two left tips and pairs the two right
tips. The classes of surviving tips on the two sides need
not coincide. For every possible choice of these two
pairs prepare the following finite bypass in \(B-W\).
The union of the two corresponding left sets and the union
of the two right sets both meet the same infinite component
there by one-endedness. Take a path between them, trimmed
to two consecutive visits of opposite types. Its interior
avoids all four sets.

Include all these finitely many bypasses in the finite
support used for choosing the rows, together with \(W\).
This adds no class. The support need not be connected
outside \(W\). For the helpers we need only \(W\), which
meets all the tracks, and every visit includes any extra
hits of its class on the support. Hence the helper
procedure is unchanged.

In the middle row, take the indicated bypass joining
one surviving left tip to one surviving right tip.
Follow each of those tracks up to its bypass hit.
From the remaining left and right tips go to their
first encounters with \(W\), and take a menu path there.
These two encounters are distinct even if the tips
are on the same track, by the deep segment requirement.
All continued track sections outside \(W\) are disjoint.
In fact on a track used from both sides one section
stays strictly on the left of its first hit of \(W\)
apart from a possible final contact there, and the
other strictly on the right of its last hit apart from
its possible final contact. Every intersection with the
bypass could occur only on a copied line in the support,
and the order of those contacts agrees with the order
used in trimming. Thus the bypass is disjoint from all
these sections except at its two intended contacts.
It avoids the menu in \(W\) outright. No support site
on \(P\) can lie outside the chosen visits. The two
through connections close a single circuit because the
exterior pairing is internal on each side.

This contradicts the contrary budget. Taking the minimum
required edit budget at each index gives the \(o(n)\)
conclusion. An arbitrary finite list of such menus can
also be requested one at a time. The argument alone
does not ensure that a listed parity is obtained or that
the resulting menus are available simultaneously.
