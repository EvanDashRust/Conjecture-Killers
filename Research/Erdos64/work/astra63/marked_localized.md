# No marks near a localized path system, allowing many ends

Take the setting of [private marked pieces at a line root](decorated_line_root.md).
Drop the bound on ends, and assume instead the
[finite-volume localization property](line_intensity.md) with
vanishing outside boundary intensity. Then, again, **there are
no marks**. We use the written deterministic and stationary
arguments cited below. We do not assert that the intensity of
all off-line sites is finite.

## Branching witnesses

Prune to the bare B of that proof and collect the groups at its
vertices. This restriction preserves finite-volume localization,
taking intersections with B. Recall that no finite side behind
one vertex survives, and every group containing a mark offers
a power arm. Work on the event of marks and at least three ends,
the only remaining case. Conditioning on a positive-probability
invariant event is understood throughout.

There is no isolated end in B. Use the proof of
[the marked block argument](many_ends.md#ends-and-available-paths)
with the no-lost-direction assertion of the intensity lemma.
In detail, centers whose closed r-ball separates at least three
infinite sides occur for some r. They must occur arbitrarily
deep in each infinite side, by that assertion. A single-ended
side behind a connected finite set cannot contain such a ball
missing the set, since all the other sides stay joined through
the set.

Here is the recurrence rule we need. Given two distinct ends,
a change h on a double ray between them and a power arm of cost
c on a possibly different double ray between those same ends,
\[
                                  4c\mid h .                 \tag{1}
\]
Use [the finite patch](many_ends.md#a-repeatable-finite-patch)
with the two nominated infinite sides. This construction does
not need 2-connectivity once the two double rays are given.
Enclose the witnesses in a finite connected hull separating
these ends and a third end. Use connected guards on the two
sides beyond the witnesses, reached on both rays past their
last visits to the hull, and trim at the guards. An entry
from either nominated side can be joined within its guard
to the corresponding end of either passage, so both the
armed option and the h change are available. Private groups
are retained at their bases.

If (1) fails, such patches exist at fixed finite bounds on
a positive-probability event. Use disjoint occurrences and
the [truncated guard count and traversal](line_intensity.md#counting-branching-patches-lost-at-a-truncation).
On lifting the resulting simple quotient paths choose the
change and arm options alternately. The O(k) cost for k
occurrences includes all the finite guard connections. The
residue and integer selection argument of the two-ended
case gives a dyadic, since \(4c\nmid h\). This uses only
countably many finite choices. In particular (1) holds
simultaneously even for pairs selected after seeing B.

When B is 2-connected, the rest of
[the many-ends proof](many_ends.md#passing-to-an-infinite-reduced-graph)
is deterministic under (1), no isolated ends and the group
comparisons. In particular the power arms used in the link
count are universal since any specified edge can be put on
a double ray between any two distinct ends there. This
excludes that case.

## A cutvertex and a variable turn

Suppose B has a cutvertex. Call the corners of a block live
if there is an infinite direction from that corner away from
the block. Include bridges in the incidence tree. Every
component off a block attaches at a single corner and is
infinite. Every finite nonbridge block has at least two
live corners, since otherwise its interior lies behind one
site. Each infinite block has infinitely many live corners,
and after a finite deletion every infinite part in that
block still contains a live corner. This follows by the
last paragraph of [the direction lemma](line_intensity.md#no-lost-infinite-direction),
using the invariant set of cutvertices in B. Every nonlive
corner has its full bare degree inside the block.

A turn is a path between different live corners of one block.
Suppose some such turn has two lengths with difference \(h>0\).
It extends to two double rays with the same tails going to
different ends. We claim that h is divisible by \(4c\) for
every one of the following costs c occurring anywhere in B.

* A power arm in a private group.
* A power arm from one pole of a finite parallel part through
  an unused branch avoiding the other pole. Require the interior
  of the part to have no other exits in B and the used branch
  to have an interior vertex. These are exactly the local
  spare arms used in the [expanded-link count](variable_core.md#charging-the-expanded-links-when-qge8).

For the claim, designate as a target the base of the first
kind, or a vertex internal to the used branch of the second.
Impose a fixed finite bound on the size of a witness, large
enough for the occurrence in question. The targets recur in
every infinite direction by the direction lemma. Choose one
in an outward direction from the initial corner, so far away
that its support stays in that direction.

From the initial corner x a simple ray into that component
can be made to visit any such target v. Indeed in the component
with x restored seek a path from v to x and a ray from v
disjoint except at v. With x deleted the component is infinite.
After deleting any one other site different from v, the
component containing v either reaches x or is infinite, since
otherwise B has a finite component after one deletion. Finite
Menger from v to x and a distant sphere with the latter
contracted to a second target, then local finiteness, gives
the paths. Take the sphere beyond a fixed v,x path so deleting
that target is harmless. One can equivalently give v capacity
two and use unit capacity at x and at the sphere target.
If paths to x have bounded length along a subsequence, take
a fixed path to x and a limiting ray. If the paths to x
grow without bound, compactness first gives two rays from v
meeting just at v. Join x to their union stopping at the first
contact. Follow the contacted ray backwards to v and use the
other for the escape, with either choice at a first hit of v.
In the parallel case the ray must pass between the poles
and can use the chosen branch, leaving the other branch free.
Extend the far end of the turn in its own outward direction.
Thus the change and the arm are available between the same
two ends. This proves the claim by (1).

At least one cost of the first kind exists. The costs above
have a largest L by the claim. Put \(q=4L\). Every turn's
lengths agree modulo q. The proof for
[finite variable blocks](variable_core.md#reducing-one-block)
or the [infinite version](infinite_turn.md) gives a contradiction.
To specify the cost hypothesis, both deterministic proofs
use the bound \(q/4\) on arms at the nonlive bivalents and
on the unused-branch arms of exact parallel expansions.
The first kind lies in private groups. The second has the
property in the second bullet, because such expansions use
only suppressed nonlive interiors and their equal branches
have length at least three. The method never needs an upper
bound on costs of other arms for this deterministic reduction.

It follows that all turns have fixed lengths. In each block
there are then at most two live corners, since among three
one can make a path between two through the third by a
two-fan, with any corner in the middle. The three resulting
equalities of distances are impossible. In particular no
block is infinite.

## A stationary walk on a finite-intensity part of the tree

Collapse each finite block with two live corners to a single
tree edge of its common passage length d. Retain the bridges
at length one. This gives a tree T on physical cutvertices,
with minimum degree at least two. Its degree at a site is
at most the corresponding bare degree. Nonbridge edges of
T will be called cells. Choose one physical passage in each
cell, independently of traversal direction. Their interiors
are disjoint. Since there are at least three ends there is
a branch vertex in T.

We give the truncation details. Take the degree-truncated sets
U of the intensity lemma on B and their boundaries S. Retain
T vertices in \(U\cup S\), keeping only edges whose chosen
passage is wholly in this graph with edges inside S omitted.
The intensity and degree integral are finite. Indeed each
retained incidence uses an edge touching U, payments at most
twice, and the total intensity of the lengths, counting each
edge once, is finite by the same bound. For the latter count,
assign each used physical edge to an endpoint in U, then
transport its unit to either endpoint of the corresponding
T edge. The intensity of retained T sites losing any T
incidence is at most \(3\mu(S)\). For an endpoint in U,
follow the absent passage to the first boundary site. It
must be internal to the chosen passage, since reaching its
other endpoint in S on the last edge would retain the passage.
Such interiors are private and there are at most two ends.
Endpoints in S themselves cost at most \(\mu(S)\). Write
D for the sites with a loss.

Keep the subtree on all double rays in each remaining component,
discarding components with none. The following two errors
have intensity \(O(\mu(S))\).

1. Original T branch vertices in U absent from the retained
   double-ray forest.
2. Vertices of that forest whose degree fell from at least three
   in T to two.

Here is the counting proof. In the truncated forest each vertex
of degree at most one belongs to D. Outside the double-ray
forest every vertex has at most one infinite direction.
In infinite components such a vertex has exactly one.
Orient it towards that direction. Each finite direction
from it reaches a leaf. For every such vertex of current
degree at least three, send one unit in each of two finite
directions, to the first branching vertex or leaf. A vertex
can receive at most one unit, since sends are away from the
unique infinite direction. Thus the branching count there
is at most the leaf count by finite-intensity transport.
A finite direction from the double-ray forest has a leaf
as well, and different such directions at sites in that
forest are disjoint. Charge one leaf for each site there
losing a direction in pruning. On finite components ordinary
tree counting and averaging suffice. Also charge D directly
for any earlier drops. This proves both bounds.

For some fixed sufficiently good truncation there is a
positive intensity of surviving branch vertices with one
of the following features at bounded distance in the
retained T forest. Either a cell survives there, or a site
with a marked group survives there. More precisely the
intensity can be kept bounded **below independently of**
the truncation. Indeed in the full tree either there is
a cell or the graph consists of bridges and some site
has a marked group. Fix one such possibility on a
positive-probability event. Choose branch vertices with
a witnessing finite tree path and feature within a fixed
bare radius R, including the chosen passages, and bound
the doubled bare ball order by a fixed constant. Restrict
to finite positive intensity by also requiring bounded
distance to a line site with bounded ball order. These
choices are possible by countability and visibility.
The paths and features survive the initial truncation
except for intensity tending to zero by exhaustion.
Every vertex on the chosen paths, including both ends
of a specified cell, remains in the double-ray forest
unless a branch was lost, or there was a site of degree
at most one or an original branch losing a direction on
the way. To see this directly, starting from a retained
branch in that forest, the first step leaving it goes
into a finite direction, so the site just before the step
has lost an incidence in the forest and still has degree
at least two. Include **all** forest sites losing a
direction in the preceding leaf charge, even if more than
two remain. The doubled ball bound controls bounded-radius
preimages of all these errors. Thus the intensity of
retained cells or retained marked joints is bounded below.
Many choices of the same feature cost only the fixed ball
factor.

## The entropy count tolerates these errors

Normalize on the retained double-ray forest and use the
stationary nonbacktracking walk of [constant turns](exact_line.md),
choosing among forward neighbors uniformly. Equivalently use
oriented edges with intensity one on each orientation and
then the physical clock on the chosen passages. The sum
\(\lambda\) of outgoing edge lengths in intensity is finite
and positive. In units of \(1/\lambda\) each oriented
edge contributes its length in times, with its initial
vertex included and final vertex omitted. Detailed balance
on reversed transitions and the half-open convention give
the stationary, reversible physical walk. The entire original
graph and the truncation may be retained as scenery. In
particular the future direction at a branch, conditional on
the arrival and scenery, is uniform.

Place arms as in the [position count](exact_line.md#counting-positions).
Each oriented cell of length d supplies at least \((d+3)/2\)
armed times. A joint between bridges gets a mark when its
group offers an arm. Let p be the armed probability, q the
probability at a branch, c the probability of starting a cell,
and b the probability of starting a bridge. Let r count in
probability the starts of a bridge just after a bridge,
and j just those such starts at a branch which are armed.
Write e for the probability of a bridge-bridge joint which
is unarmed at degree two in this forest. Such a site must
have lost a direction, since at original degree two it
would be bivalent in B and have a marked group. Hence
\(\lambda e=O(\mu(S))\) by the error count. If h is
the unarmed bridge-bridge probability then \(h\le q-j+e\)
and \(h\le r\). Also \(b\le c+r\). Thus
\[
  2p\ge 1-b+3c+2(r-h)
      \ge 1-q+2c+j+(r-h)-e .
\]
On an event with cells, \(\lambda c\) stays bounded below
by the surviving cell count. When there are only bridges,
\(\lambda(r-h)\) stays bounded below by the surviving marked
joint count. Choose the truncation sufficiently far out.
This gives \(2p>1-q\).

The [reverse entropy bound](exact_line.md#the-opposite-inequality)
applies without change. The two forward directions at a
branch have disjoint expansions and groups before the apex,
even in the full graph, by the original block incidence tree.
Each mark used lies in the chosen direction, and all
arms meet the walk only at their bases. A fixed truncation
of arm costs gives the two disjoint projection events at
arbitrarily many power shifts. A positive conditional chance
of either event forces the transition at the corresponding
branch under conditioning on that event, paying at least
one bit there. The chain-rule bound in each time direction
gives \(2p\le1-q\) on removing the cost cutoff. This is
the desired contradiction.

This last step controls only the marked event. Without
marks, variable bare core blocks and many-ended 3-connected
regions still require a separate exclusion.
