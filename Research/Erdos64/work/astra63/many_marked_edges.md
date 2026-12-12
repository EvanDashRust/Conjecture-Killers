# Cycles through many marked edges of arbitrary three-connected graphs

All graphs here are simple. A mark is on an **edge**.
All cycles and paths are simple.

**Theorem.** Let \(R_i\) be finite 3-connected graphs,
of orders \(n_i\to\infty\), with uniformly integrable
degrees at the uniform vertex. Mark any set \(A_i\) of
edges. If
\(\liminf |A_i|/n_i>0\), then for **any prescribed edge**
there are cycles through it containing arbitrarily many
marked edges. More precisely, the minimum over prescribed
edges of the maximum such number tends to infinity.

In particular no degree bound on individual vertices is
needed. The uniform integrability condition matters.
In \(K_{3,n}\) mark all edges. A cycle contains at most
six of them.

## A ray passing through many marked edges

Work in a unimodular locally finite infinite connected
graph \(H\), on the event that the component contains
a marked edge. Almost surely every infinite component
after a finite deletion contains infinitely many marked
edges. Indeed use the [nearest-site transport](infinite_turn.md#the-boundary-hypothesis-under-mass-transport)
to vertices incident to marks, increasing the deletion
to include any finite exceptional set. Local finiteness
then gives the edge assertion.

Assume no nonempty finite component can be separated
from infinity by deleting at most one vertex. In the
case of at least two ends, there are double rays between
distinct ends containing arbitrarily many marks. Take
two infinite sides after deleting a finite connected
set. Keep a tail in one and join it to a ray entering
the other by a finite path through the set. We may
extend the latter side repeatedly, keeping just one
escape there. Here are details to handle cut vertices.

Given a finite prefix with tip \(x\) and an escape,
work in the chosen infinite side with the previous
prefix removed except the tip. Take the component \(U\)
of the tip, which is infinite with finite boundary in
\(H\). Join \(x\) and all sites in \(U\) with neighbors
outside \(U\) by a finite tree in \(U\). Any finite
component of \(U-v\) for \(v\in U\) must contain a site
with an outside neighbor, since otherwise it would be
a finite component of \(H-v\). If it misses \(x\),
then \(v\) must be on the tree. All such finite
components missing \(x\), over all \(v\), thus have
finite union by local finiteness.

Choose a marked edge of \(U\) outside this union and
the tree. It lies on an \(x\)-ray in \(U\).
Follow the block-cut tree from \(x\) to its block,
counting bridges as blocks, and arrive at the entry
site \(v\). If this block is finite, some site other
than \(v\) has an infinite continuation off the block.
Otherwise the component beyond \(v\) is finite, misses
\(x\), and contains an endpoint of the chosen edge.
Use a passage from \(v\) to such an exit containing the
edge, possible by 2-connectivity or the bridge itself.
Then continue along the infinite side. For an infinite
block take any ray inside it starting at \(v\). Link
the two marked endpoints disjointly to distinct sites
of this ray, stopping at first contacts. Replace the
intervening ray segment by the passage through the
marked edge. If the ray already uses the edge simply
keep it. This proves the extension. Retain the new
prefix through the edge and iterate.

## Expanding pieces

Fix \(a>0\) and a finite degree bound \(\Delta\).
In growing finite 2-connected graphs of maximum degree
at most \(\Delta\), assume every edge cut with smaller
side \(s\) has size at least \(a s/\log^2(2s)\).
If no cycle has more than \(t\) marked edges for a fixed
\(t\), then the number of marked edges is sublinear.
There are no length restrictions.

Otherwise pass to a uniform-root subsequential limit.
It is infinite and unimodular with positive probability
of marks. No finite component after one deletion is
possible, since it would be witnessed with all its
boundary incidences in the finite graphs. For each
fixed \(k\), deleting at most \(k\) vertices in the
finite graphs leaves one giant component and in total
at most \(C(k)\) other sites for sufficiently large
orders. Indeed each component of order at most half
has cut size at most \(k\Delta\), hence bounded order,
and at most \(k\Delta\) components can meet the
deletion. The limit therefore has at most \(C(k)\) sites in all finite
components together after such a deletion. A violation
would be visible with all boundary incidences on a
finite union of these components.

On the one-ended event with marks the limit is 2-connected and
has three disjoint rays. To see the latter, start
from a ball containing more than \(C(2)+2\) vertices.
After any two deletions some surviving start still
reaches infinity, so use the [ray criterion](remote_switch.md#disjoint-rays-and-guards).
Each marked edge can be taken as a patch with disjoint
external rays. Almost surely there are arbitrarily
many such patches with disjoint enlarged regions
bearing three-ray reserves. This is precisely the
[guard construction](universal_turns.md#three-rays-as-a-reserve),
using mass transport for the presence of a marked edge
with guards and reserve starts within some fixed radius.
Its joining proof uses only the rays and connectivity,
independently of minimum degree. Join \(t+1\) of these
edges successively, keeping all of them on the terminal
path, and close outside the patch by one-endedness.
This contradicts the cycle bound, which passes to the
limit on all finite balls.

With at least two ends take a double ray as above with
a finite segment \(P\) containing more than \(t\)
marked edges. In the approximants remove the vertices
of \(P\), keeping the two exterior portions of the
ray for more than \(C(|P|)\) vertices each, where
\(|P|\) counts vertices. A large enough fixed ball
transfers all these paths with positive probability,
by countability of ball types and finite sizes.
The two portions belong to the same giant component,
so the two ends of \(P\) can be joined outside it,
giving a forbidden cycle. This proves the assertion.

## Splitting near the marked edges

Suppose the theorem fails on a subsequence, with at most
\(b\) marks on any cycle through a particular edge.
Every cycle then has at most \(t=2b\) marks. Indeed if
it misses that edge, use 2-connectivity to link the two
ends of the edge disjointly to the cycle, stopping at
first contacts and allowing trivial links. Neither link
uses the edge. Keep the richer arc.

Take a local limit on a further subsequence retaining
the marks. The compactness and unimodularity argument in
[the marked construction](apex_limit.md#uniform-rooting)
needs only uniform integrability here. The probability
of being incident to a mark is positive in the limit
by the density assumption and uniform integrability.
Let \(E\) be the event of having a marked edge anywhere
in the root component. Take the induced subgraphs on
vertices \(U_i\) at distance at most \(h_i\) from marked
edges, for \(h_i\to\infty\) sufficiently slowly.
Then \(|U_i|/n_i\to\Pr(E)\), and only \(o(n_i)\)
sites there touch the exterior. Indeed the fixed-radius
events increase to \(E\), and the probabilities of
specific distance shells tend to zero as the radius
grows. Use diagonal convergence together with each fixed
rooted ball type. Every fixed-radius neighborhood of
the boundary has size \(o(n_i)\) by uniform integrability,
using degree truncation iteratively. Thus the induced
sequence has uniform-root limit the conditional law on
\(E\).

We claim this induced sequence is edge-hyperfinite.
Use the [block splitting argument](integrable_ends.md#splitting-and-counting-contacts-in-blocks)
with a change to the count of large blocks. Write
\(n=|U_i|\). Uniform integrability holds also relative
to \(n\). For arbitrarily small \(\rho>0\), choose
\(r\) fixed so that eventually all but \(\rho n\)
vertices have an incident mark within distance \(r\).

Fix small \(\delta>0\). Remove at most \(\delta n\)
edges to impose a fixed degree bound \(\Delta\), by
uniform integrability. Then split along cheap cuts
until each piece has cut profile \(a s/\log^2(2s)\)
for some fixed \(a>0\), costing at most another
\(\delta n\) edges. Indeed charge the smaller side,
whose charging sizes at least halve. Each 2-connected
block inherits this profile up to an absolute constant
by placing all attachments on their respective sides.
Damage consists of the original boundary and endpoints
of deleted edges, \(d\le4\delta n+o(n)\) sites.

By the expanding-piece assertion choose \(M\ge1/\delta\)
so large that every remaining block of order \(m\ge M\)
has at most \(\delta m\) marked edges. The sum of block
orders is at most \(2n\) by the block-cut forest.
In particular there are at most \(2n/M\) large blocks.

A nonprivate corner of a block is a vertex in the
block with an edge in the split part outside that
block. The total count at large blocks is at most
\(4n/M+d\). Indeed replace blocks by stars, retaining
bridges, and span the large centers and damaged sites
by a minimal subtree in each part. Every direction
from a large center through a nonprivate corner meets
damage. Otherwise a nonempty portion beyond that corner
would be cut off in the original 3-connected host
by deleting the corner. Sum degree minus two in the
minimal trees to obtain the bound, since all leaves
other than large centers are damaged sites.

Except for at most \(\rho n\) sites, each site of a
large block is within distance \(r\) of damage, a
nonprivate corner of a large block, or an endpoint of
a retained marked edge within a large block. Just
follow the promised short path to a marked edge.
Those three sets together have size \(O(\delta n)+o(n)\).
For fixed \(r\), their radius-\(r\) neighborhoods have
arbitrarily small fractional size for small enough
\(\delta\), again by iterated uniform integrability.
Hence we may delete all edges incident to large blocks
at arbitrarily small linear cost, first choosing \(\rho\)
small enough by uniform integrability, then \(r\),
then \(\delta\).

The remaining parts have bounded degree and block order.
Cut their incidence forests to leave bounded components
at arbitrarily small further linear cost, exactly as in
[the splitting proof](integrable_ends.md#splitting-and-counting-contacts-in-blocks).
No length exclusion is needed for this last step since
all remaining blocks have bounded size. This proves
the claim.

## Closing a double ray from opposite sides

By [hyperfiniteness](integrable_ends.md#counting-separations-into-at-least-three-infinite-sides)
the original limit conditional on \(E\) has at most two
ends. Almost surely no nonempty finite component can
be cut off by deleting at most two sites, by finite
3-connectivity of the **original** graphs.
On the 3-connected event the [three-link merger](../shore_push/ColoredTurnMerger.md)
gives an immediate contradiction if there are marks.
Indeed the finite maximum number \(m\le t\) of marked
edges on a cycle would be positive, every edge lying
on a cycle. Some bounded cycle length attains this
maximum somewhere and then in two disjoint places
almost surely by mass transport. Take three disjoint
links between those two cycles with distinct endpoints,
otherwise missing both. For each pair of links take
the two arcs containing the respective third contacts.
These three cycles count every original marked edge
twice between them, so some cycle has at least \(4m/3\)
marks, impossible.

Otherwise a set \(S\) of at most two vertices leaves
two infinite sides \(U,V\), each one-ended, and
nothing else. Choose a double ray between the two
ends carrying more than \(t\) marks, by the first
observation. Choose a finite set \(K\) containing
\(S\) and a segment of the ray with these marks.
Include all finite components off \(K\) in \(K\),
so there are just two connected infinite exteriors
\(U'\subset U,\ V'\subset V\). Take the segment \(P\)
between the last visit to \(U'\) before the first
visit to \(V'\) and that first visit to \(V'\).
Read the ray from \(U'\) to \(V'\). If necessary
choose \(K\) initially to include the entire finite
middle between tails staying in \(U\) and \(V\),
lengthening it to include all the selected marks.
Then \(P\) retains the marks and its interior lies
in \(K\).

In each exterior retain a finite connected tree
including every neighbor of \(K\) there, in particular
the respective end of \(P\). This is a finite pattern,
including **all** incidences at \(K\). It transfers
to a finite host by local convergence if the event
has positive probability. In that host delete \(S\).
There is still a path between the two trees. Take
one trimmed to meet the trees only at its two ends.
Its interior can be taken outside \(K\). Indeed
\(K-S\) consists of sites on the two sides with no
edge between those sides, and all their exits go
into their respective trees. A connecting path with
interior missing both trees cannot use them for a
crossing. Connect along the trees to the two ends of
\(P\). The result closes \(P\) to a simple cycle,
a contradiction. This proves the theorem.

## Incidence colors

The theorem also holds if instead a positive density of
vertices are designated, each with a local coloring of
its incidences using at least two colors. Count vertices
at which the cycle uses two different colors. Coarsen to
two colors at each site for local convergence. Here are
the changes in the proof.

In the ray extension choose a designated site \(y\)
well outside the finite exceptional union and tree,
away from all neighbors of the deleted set. First
use any incident edge to get an \(x\)-ray through it.
If its turn is monochromatic, take an edge \(yu\) of
another color. The component of \(u\) in \(U-y\)
contains \(x\) or is infinite. From \(u\) head for
\(x\) or infinity accordingly, stopping on first
meeting the old ray, allowing immediate contact.
Replace the side of the old turn thus struck, up to
that contact. If no contact occurs replace the whole
forward tail. This changes the color of just one
incidence of the turn while retaining a ray from \(x\).
When extending further retain the prefix through the
site **and the next edge**. In the one-ended expanding
piece limit, first take a double ray through a designated
site by 2-connectivity and make the same correction
using connectivity after deleting the site. The finite
turn on that double ray is a patch with disjoint escapes.

In the splitting proof count as designated in a block
just the undamaged private designated corners. They
retain both colors. Other designated corners near a
large block are covered by the damage and nonprivate
counts or by the same first-exit argument. In the
three-link merger, a good turn at a contact survives
once intact and at least once more when the connector
is paired in turn with each of the original incidences.
This gives the same factor \(4/3\). A good turn occurs
on a cycle in the 3-connected limit by joining its two
neighbors off the site. In the initial reduction to
a prescribed edge the richer arc can lose at most
two additional turns at the contacts. Thus \(2b+2\)
bounds the count on any cycle in a contrary sequence,
and the rest of the proof is unchanged.
