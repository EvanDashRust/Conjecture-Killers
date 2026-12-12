# Extending a path by a switch far out in one end

Let \(H\) be an infinite, locally finite, simple,
3-vertex-connected graph with one end. Use only finite
simple cycles and physical edge lengths. A ray is a
one-way infinite simple path. In the application \(H\)
is sampled from a unimodular law. The argument works
even if there are only three disjoint rays to the end.

**Result.** Almost surely under any such unimodular law,
for each \(m\ge1\) there is an even arithmetic progression
of \(m+1\) consecutive even cycle lengths. Moreover there
are finite path choices supplying the entire progression
in increments of two while leaving two independent
escapes to infinity. If an infinite class of overlapping
cycles exists at any fixed bounded scale as defined
[here](infinite_block_gaps.md), then **every sufficiently
large even length** occurs. In particular a dyadic-free
law of this kind must have finite classes at every scale.

The unprescribed overlap conclusion was previously proved in
[Short cycle overlap descent](../shore_push/ShortCycleOverlapDescent.md).
The proof here also gives edge prescriptions as detailed below.

The progression alone need not cross a power of two.
The hypotheses are on the infinite graph, including
3-connectivity, which is stronger than the
[unique-block conclusion](unique_block.md).

## Disjoint rays and guards

We use the following elementary form of Menger.
In a locally finite graph a finite start set admits
\(k\) disjoint rays exactly when after deleting any
fewer than \(k\) vertices, possibly starts, some
surviving start still lies in an infinite component.
For necessity use the rays. For sufficiency send
paths to the boundary of each increasing ball containing
the starts, by finite Menger and truncation of escape
paths on first reaching the boundary. A diagonal
subsequence gives the rays. For neighbor-to-exterior
escapes around a finite set, one can delete all its
sites and put back individual starts with their outgoing
edges only. For a chosen subset of starts, rays used
must leave the set immediately and never return.

For a nonempty finite connected patch \(P\), choose
three successively enclosing finite connected guards.
The first is disjoint from \(P\) and separates it from
infinity, and each further one separates the preceding
sets from infinity and is disjoint from them. Indeed take
the unique infinite component outside a finite connected
set. It has a finite nonempty set of vertices adjacent
to the set. Join these by finite paths within the
infinite component. The resulting connected guard
works. Enlarge the enclosed region to include the
finite sides and repeat. All bounded sides together
are finite, by local finiteness and one-endedness.

Suppose two patches with such systems lie in disjoint
finite regions, each region including its guards and
all sites on their finite sides. For any set \(S\)
of at most two vertices, every vertex outside both
regions and outside \(S\) can reach infinity avoiding
both patches and \(S\). Indeed in \(H-S\) take a ray
from it. For each patch choose an intact guard from
its three. If the ray visits the patch, replace the
section from first to last visit to this guard by a path
in the guard. This removes all visits to the patch and
does not introduce any visit to the other patch. The
result contains a ray to infinity. This reasoning also
works with a single patch.

## Joining the patches while keeping two escapes

In each patch specify two distinct terminals with
disjoint rays leaving it immediately, meeting it only
at their own starts. Denote the two pairs by \(A,B\).
Require the two regions above to be at distance at
least three. We can join a terminal of \(A\) to one
of \(B\) by a finite path and send disjoint rays from
the other two. All three paths are vertex-disjoint
and meet the patches only at their starts or ends.

In the graph outside the patches restore the four
terminals with just their outgoing edges, no edges
between terminals. Call the result \(J\). Each pair
still has two disjoint rays, by the escape criterion.
Indeed delete any one vertex and use one surviving
original ray of that pair until it first leaves its
region. That point is in the middle, so can reach
infinity with the deletions as proved above. Moreover
the four terminals together have at least three
disjoint rays. For any two deletions some region,
even enlarged by one neighbor layer, has at most
one deletion. Apply the same argument to that pair,
using the intact initial segment up to and including
the first site outside its region.

Trim three such rays at the last visit of each to
the terminals. Say two issue from \(A\), with union
\(R\), and the third from \(B\), avoiding \(R\).
If the remaining terminal of \(B\) could be used
internally on \(R\) before trimming, no such occurrence
remains on the trimmed rays. Now take two disjoint
rays in \(J\) from \(B\) and truncate both at their
first hits on \(R\), if any. Neither can use the
other start of \(B\). If just one hits, use its
truncation together with the initial segment of the
struck ray as the join, keeping the two unused rays.

If both hit, follow the original third ray to its
**last** intersection with the two finite truncations.
Use the prefix of the intersected truncation up to
this point and then the remaining tail of the third
ray as an escape. The other truncation still supplies
the join. If neither hits, we have two disjoint pairs
of rays. Connect opposite pairs by a finite path
internally off all four, using the unique infinite
component of \(J\) and trimming at consecutive visits
of opposite types. Take the two prefixes and this
connection for the join. In each case the unused
rays avoid all terminals except their own starts,
as required. No simultaneous choice of unrelated
pairwise length witnesses is being made.

## A cycle giving a switch

There exists a finite cycle \(C\) each of whose
vertices has an edge to the infinite component of
\(H-V(C)\). Choose a cycle minimizing the size of
the complement of this infinite component. Cycles
exist by 3-connectivity and the minimum is finite
by local finiteness and one-endedness. Let \(T\)
be the contacts of the infinite component on \(C\).
There are at least three by 3-connectivity (if
fewer, removing them separates a remaining cycle
vertex from infinity). Any chord or path through a
finite complementary component has two ends on the
cycle. At least one open arc between them contains a
contact in \(T\). Bypassing that arc enlarges the
infinite component and loses none of it. Thus there
are no chords or other components, since any finite
component would have two different contacts. The
minimum degree now gives the assertion.

For \(d=|C|\) let \(h=(d-1)/2\) when \(d\) is odd
and \(h=d/2-1\) otherwise. Some pair at circular
separation \(h\) has disjoint rays leaving \(C\)
immediately and missing it thereafter. To see this,
each site has an individual escape and three have
simultaneous escapes by the escape criterion and
3-connectivity, trimming at last visits to \(C\).
More explicitly for up to two deletions, take a path
from a surviving cycle vertex to infinity after these
deletions, retaining only its tail from the last cycle
site. This works in the graph with cycle sites as
sources and no edges among them.

For a finite-radius outer boundary the sets of sources
linkable disjointly to it form a matroid. Use source
leaves in the directed sense, permitting only exits
from cycle sites. This is the usual vertex-capacitated
path matroid, or follows by augmenting a unit-capacity
flow from one independent set in the union of two,
retaining its used source arcs. As the radius grows,
the independent sets decrease and stabilize since the
source set is finite. The limiting sets are exactly
those admitting disjoint rays by compactness, so
independence on the cycle is a loopless matroid of
rank at least three.

If no desired pair were independent, every component
of the graph joining positions at separation \(h\)
would lie in one parallel class. There are at most
two components since \(\gcd(d,h)\le2\), impossible.
The two arcs between the selected sites differ by one
or two. Take the entire cycle as a patch with those
terminals.

For a unimodular law, almost surely we can find such
patches with guards arbitrarily far away. For each
integer \(r\) take all vertices around which a ball
of radius \(r\) contains such a patch with the three
guards and all the required finite sides. This is an
invariant set, measurable by finite certificates for
the bounded sides and the finite-radius tests for
escapes. It cannot be finite nonempty with positive
probability. On that event send one unit from every
vertex uniformly to it, contradicting mass transport.
Some integer \(r\) works at some vertex of every
realization by the construction, so some fixed finite
radius within each realization works at infinitely
many vertices. Local finiteness permits arbitrary
separation from any prescribed finite set.

## Iteration and closure

Start with a cycle and two sites with disjoint
external escapes, using an odd cycle if \(H\) is
not bipartite. The rank-three escape argument works
also for this initial cycle, even though some sites
might have no escapes. Use its two arcs as alternatives.
The patch has a pair of distinct terminals and
two rays. To enlarge it, take its guards and select
a remote switch patch with its own guards as above.
Join the patches by the proved construction. The
new patch consists of the two patches and just the
finite join. Its two remaining terminals have disjoint
rays exterior to the whole new patch. Each former
terminal path can be combined in series with the join
and either new arc. These are physical simple paths.
This maintains all choices even if their orientation
is reversed in a later step.

After \(2m+1\) enlargements there are at least \(m\)
independent increments of two, by pairing increments
of one and using increments of two singly. Close by
an exterior path between the two terminals. This exists
by the disjoint rays and one-endedness, taking a first
connection between them away from the patch. In the
bipartite case the cycle is automatically even. Otherwise
choose the initial arc to give even total length. The
paired increments remain free. This proves the assertion
about progressions.

Now suppose short cycles of length at most \(L\) have
an infinite class under edge overlap. After any finite
deletion there is still an infinite such class \(J_0\)
by [local finiteness of the overlap graph](infinite_block_gaps.md#parity-and-a-test-by-disjoint-links).
Choose \(m\) with \(2m>L+\delta\), where \(\delta\)
is zero in the bipartite case and otherwise is the
length difference at the initial cycle. Take \(J_0\)
after deleting the entire enlarged patch.
There are disjoint links from its two terminals to
distinct vertices \(x,y\) of \(J_0\), otherwise off
the patch and \(J_0\). Indeed restore only those two
terminals with their external edges. After deleting
one vertex at least one of the two rays survives,
as does an infinite part of \(J_0\). They connect by
one-endedness. Finite Menger suffices by taking an
initial path to \(J_0\) and one avoiding each of its
vertices separately. Trim at first contact.

The simple \(x,y\) lengths in \(J_0\) are unbounded
with eventual gaps at most \(L-2\) by [ear substitution](infinite_block_gaps.md#a-sufficient-condition-and-the-geometry-of-large-gaps).
In increasing order use each such length and both
fixed links for closure, varying the initial arc if
needed for parity. The even baselines tend to infinity
with upward jumps at most \(L-2+\delta\) eventually.
Each admits every even increment from zero through
\(2m\), independently of the closure. Thus every
sufficiently large even length occurs.

## Prescribing two edges and the finite consequence

The progression and eventual coverage can both be
required through **any two specified distinct edges**.
Take a cycle containing them, possible by subdividing
both and using two disjoint paths as in the
[finite-subgraph argument](infinite_turn.md#the-reduction-stabilizes-locally).
Of three sites with simultaneous escapes, two belong to
the same component after deleting the two edges from
the cycle. Thus one arc between these two sites uses
both edges. Keep that arc fixed inside the first patch.
For parity in a nonbipartite graph first append an
odd-cycle patch with two escapes, by the same joining
argument. Such odd patches with guards can be found
arbitrarily far away almost surely on this invariant
event, applying the same mass transport separately
with the odd-cycle condition. The subsequent increments
and closures are unchanged.

In particular fix \(\Delta,m,r\). In any growing
sequence of finite simple 3-connected graphs of maximum
degree at most \(\Delta\) with no dyadic cycle, the
following would hold. Given \(\eta>0\), there is a
fixed \(B\) such that eventually at least \(1-\eta\)
of vertices have this property. For every pair of
distinct edges in the ball of radius \(r\) about the
vertex, there are cycles in its radius-\(B\) ball
through both edges realizing \(m+1\) consecutive even
lengths, with positive even initial length. For any
fixed \(L\), the sizes of the classes at scale \(L\)
meeting that radius-\(r\) ball are also tight.

Indeed by [the archived limit theorem](../shore_push/VertexSeparatorLimit.md)
every uniform-root subsequential limit is one-ended and
3-connected almost surely. It is unimodular and has no
dyadic cycle by local convergence. The assertions follow
by taking bounded local tests and increasing the bounds.
There are finitely many edge pairs near the root.
A class of size above a fixed cutoff can be detected
by following overlapping short cycles until exceeding
the cutoff, inside a bounded radius. Failure of either
uniform conclusion gives a contrary limit by diagonal
extraction.

The uniform degree cap here can also be replaced by
uniform integrability of the degree under uniform rooting.
Use the [end bound](integrable_ends.md) instead of the
bounded-degree hyperfiniteness step. Tightness follows by
the [neighborhood estimate](apex_limit.md#uniform-rooting).
The limit is infinite and remains free of finite
components after deletion of up to two sites, since any
such trap and all incidences at the trapped vertices
would be visible in a bounded ball of a finite host.
Minimum degree three also transfers. The
[two-ended exclusion](../shore_push/VertexSeparatorLimit.md)
then applies as written to the unimodular limiting
graph. Its guard ordering, finite mean mass by transport
to a guard center, and finite cell comparisons have no
maximum-degree parameter. With one end and no finite
traps the limit is 3-connected, giving the same result.
