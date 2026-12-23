# Arbitrarily long step-two intervals for all pairs at once

Use the [two-defect comparison](distance_returns.md) at M, with
no maximum degree bound. For a positive integer a call a graph
an **a-patch** here if it is finite, induced and 2-connected
and for every pair of distinct vertices u,v there is some
integer p with simple u,v paths of all lengths
\[
                         p,\ p+2,\ \ldots,\ p+2a .
\]
The starting length can depend on the pair. Only one path at
a time is promised. The paths are in the patch, including
when the ends are interior sites. In particular the property
survives restoring arbitrary extra edges or contacts.

**Claim.** Fix a. There are K and \(c>0\) such that for any
set U in G of order n with \(|N_G(U)-U|+1\le cn\), there are
at least \(cn\) pairwise vertex-disjoint a-patches of order at
most K inside U. No parity or path-packing requirement is
imposed on U. K and c may depend on a.

The new ingredients are the third escape from the small-order
comparison, including on the marked event, and the use of three
disjoint regions to handle arbitrary contacts. The latter
construction also occurs in the separate work on cuts of
excess one. This is a deduction from the written limit and
switching theorems, without an explicit threshold.

## Three disjoint rays

Take a contrary sequence with \(n\to\infty\) and boundary
\(o(n)\), testing \(K=i,c=1/i\) at step i. Apply the
[limit construction on U](distance_returns.md#two-local-consequences-of-the-comparison-at-m).
Both terminals and the additional large-degree vertices are
excluded. Almost surely the component F is infinite, one-ended
and 2-connected. In detail, on the marked event use
[the marked part](one_hub.md#uniform-rooting). On the unmarked
event take the conditional limit of sites far from the marks as
there, and use [the unmarked part](one_hub.md#unmarked-components),
through its exclusion of two ends. The inner boundary is
sublinear and the original 3-connected host suffices for that
proof. The unmarked case has no finite nonempty set behind
at most two sites. All bivalents of F are directly marked.

In the marked case **any finite set behind at most two sites
contains at most two marks**. Indeed retain its sites and their
outside neighbors, with all edges incident with the set, and
adjoin a common fresh vertex at its marks. If there are at
least three marks, the fresh vertex and the interior all have
degree at least three.
Each outside neighbor has at least one edge. If it has just
one edge this costs two deficiency units before pruning, so
we detail the count. Prune any exterior leaves first, charging
one unit each at its remaining neighbor. Each unpruned exterior
site costs at most one unit. They have no edges to one another
in this construction, so these charges suffice. The resulting
graph has total deficiency at most two and is nonempty. A
possible leaf can be pruned as in the
[minimum comparison](../shore_push/UnrestrictedPoleCuts.md).
The graph is dyadic-free by the common-apex test. This is
impossible at bounded order. The argument uses no connectedness
of the finite set. Use a component of the resulting graph if
it is disconnected.

By mass transport there are infinitely many marks on the marked
event. Choose five of them. After any deletion of at most two
sites, the surviving chosen sites cannot all lie in finite
components, since the union of those components would still
contain at least three marks and have boundary of size at most
two. On the unmarked event start with any three vertices and
use absence of finite sides behind two sites. In both cases
Menger to distant spheres and local finiteness yield three
vertex-disjoint rays. This argument allows unbounded finite
two-neighbor pieces carrying only one or two marks.

## Passing from the boundary to every pair

In the unmarked case apply [the through theorem](universal_turns.md).
In the marked case apply [its direct-mark version](marked_hier.md#constructing-the-patch-in-the-limit).
For clarity, these uses are in the infinite law after establishing
three disjoint rays. The latter proof needs no uniform bound on
the degree in its concatenation. It uses change gcd one or two
from [the direct-mark argument](one_end_marks.md#when-the-gcd-is-small),
finitely many generators, remote copies protected by three
guards, the three reserve rays and a finite 2-connected collar.
Choose twice as many increments for unit steps and take alternate
values. Thus every finite set lies in the interior of a finite
induced 2-connected region possessing a step-two interval with
a increments for **every boundary pair**.

Such a region has disjoint copies in the sense of three mutually
disjoint witnesses, with possibly different graphs. Indeed
for each fixed radius use as centers all vertices whose ball
of that radius contains such a region. This invariant set
cannot be finite nonempty by mass transport. Some finite radius
suffices, and local finiteness gives disjoint witnesses.

Enclose these three regions in one finite induced 2-connected
graph L inside F. To see existence, connect their vertex sets
in a finite connected subgraph. For every vertex of this
subgraph add finitely many paths reconnecting the remaining
original sites after deletion of that vertex. These paths can
all have ends in the original subgraph. Their union remains
connected after any single deletion, whether old or new.
Take the induced graph. Given distinct u,v in L choose one
region missing both. Use two disjoint links in L from u,v
to it, stopped at first hits. These hits are distinct boundary
vertices there, so the two exterior links translate the entire
step-two interval to u,v. This proves the a-patch property.
This step would be invalid with only a boundary-pair property
assumed for L itself when the deleted high vertices return.

With positive limiting probability some fixed ball of radius b
at the root contains such an L. Restrict also to at most a
fixed number K' of sites in the ball of radius \(2b+2\), still
with positive probability by local finiteness. This finite
event transfers to a positive proportion of roots in the
truncated graphs. A greedy selection then gives linearly many
disjoint balls of radius b, since each selection excludes at
most K' possible centers. The induced graphs on the witness
sites are physical subgraphs of U. Eventually \(i>K'\) and the
positive packing proportion exceeds \(1/i\), a contradiction.

## Prescribed visits

For fixed a enlarge K and decrease c as needed. Take B off A
hitting every such a-patch of order at most K in G−A.
Then the [oriented return estimate](distance_returns.md)
holds for some positive constant depending only on a. Indeed
a failure gives (2) and (3) there. Remove A from U. Its order
is still asymptotic to \(|U|\), and its exterior boundary still
has size \(o(|U|)\). This forces a patch missing B.

This conclusion is about visits to a hitting set. It need not
give paths fully crossing the patches, simultaneous links to
one patch, or compatible choices across different returns.
Also the density can decay with a.
