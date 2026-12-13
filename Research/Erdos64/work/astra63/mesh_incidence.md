# A necessary ordered incidence obstruction for bounded shortening

Use [the path mesh setting](path_mesh.md). The proved mesh has
error sublinear in the order. Here is a reduction for a possible
**constant** error on linear paths. It does not prove that bound.

Suppose along a sequence there are simple paths \(P\) of length
at least \(\delta n\), for fixed \(\delta>0\), with no saving
by a positive even amount at most \(g_n\), where \(g_n\to\infty\).
A saving requires a simple path between the same two endpoints,
and can also be required to keep any bounded list of prescribed
sites or edges, in any order or orientation. As in the mesh
proof we allow any \(o(n)\) prior vertex and edge deletions.

**Necessary condition.** There are finite simple bipartite graphs
of arbitrarily large average degree, with a linear order on the
vertices and a linear order of the incident edges at each vertex,
satisfying the following exclusion.

* For each nonempty edge subset having even degree everywhere,
  list all its incidences vertex by vertex in the given orders.
  Denote the resulting positions by \(1,\ldots,2h\), where \(h\)
  is the subset size. Use the matching of the two incidences
  of each edge. Also match
  \[
                     (2,3),(4,5),\ldots,(2h,1).
  \]
  The union of these two matchings is **disconnected**.

The two orders are arbitrary data, without requiring bipartition
classes to be consecutive. Bounding the average degree in this
finite problem would imply the uniform constant saving for
each fixed \(\delta\) and prescription bound. A counterexample
to the finite bound need not correspond to physical graphs.

## What survives in the limit

Take the uniform-root [marked limit](path_mesh.md#path-order-and-the-limit)
off the usual enlarged deletion set \(Y\), retaining the oriented
path edges, their vertex labels including path index parity,
and the order along \(P\) of all path sites in each finite ball.
This extra finite data at bounded ball order passes by the same
diagonal procedure and preserves unimodularity. Include all
protected sites and ends of protected edges in \(Y\). All
path sites in the limit lie on oriented double rays called
lines. Distinct lines have an unambiguous relative order.
Indeed their finite segments are disjoint segments in the
approximants, and enlarging such segments preserves their order.
A pair of sites on different lines must have diverging index
separation under local transfer, since bounded index separation
would exhibit a finite directed segment between them. The
exceptional path ends and sites next to path deletions are
absent everywhere in the limit by uniform integrability off
\(Y\).

An ear is a finite simple path between line sites, otherwise
missing all lines. Its color is its length plus the two
endpoint parities modulo two. Each of the following constraints
holds almost surely throughout every sampled component.

1. Same-line ears are at least as long as their index spans.
   For precision take \(q_n\to\infty\) with
   \(2q_n\le g_n,\ q_n=o(n)\), and partition the finite path
   into consecutive bins of at most \(q_n\) sites, separating
   all protected items by singleton bins at their sites.
   Within a bin consider only strictly shorter ears of
   length at most \(\sqrt{q_n}\). A single even saving or
   two disjoint odd savings on disjoint intervals are
   impossible. Choose one such ear with smallest larger
   endpoint index, if any. Mark its sites and the bin
   boundaries exceptional, at cost \(O(n/\sqrt{q_n})+o(n)\)
   sites. Every other strictly shorter ear in the bin of
   these bounded lengths either starts at or before that
   larger endpoint and ends at or after it, or intersects
   the chosen ear. Any supposed finite same-line shortening
   thus meets a fixed neighborhood of an exceptional site
   in the approximants, impossible.
2. Two disjoint ears of the same color between two fixed
   lines have opposite contact orders whenever the sum of
   the line gaps exceeds their combined length. Otherwise
   the [two-ear substitution](path_mesh.md#path-order-and-the-limit)
   gives a strictly positive even saving. The two gaps need
   only be finite in the limit. No bound on the distance
   along \(P\) between the two different lines is needed.

In the second constraint both deleted intervals are on
the individual lines. All such finite tests transfer with
savings eventually at most \(g_n\), even if distinct
lines map to indices in the same bin. The finite deleted
intervals avoid the protected items.

## Recurrent neighbors

Two lines are neighbors if some ear joins them. This
defines a connected graph on the lines of a component
whenever there are any. Call them recurrent neighbors if
for some finite \(R\) there are infinitely many ears
between them of length at most \(R\).

Recurrent neighbors form a matching. To see this, first
consider just contacts arbitrarily far forward on one
directed line \(B\). Two different neighbors \(A,C\) with
such contacts of bounded ear lengths are impossible.
For each neighbor choose a recurring color, and bound both
ear lengths by a fixed \(R\). Choose four ears in alternating
order on \(B\), naming the other two lines in cyclic order
\(A,B,C\) in the lifted path order. Use \(A,C,A,C\) in
**decreasing** order on \(B\). This can be arranged by
choosing the reversed list in increasing order. All ears
can be disjoint and all same-line contacts separated by
more than \(10R\). Each previous choice excludes only
finitely many possibilities by local finiteness. The second
constraint gives increasing contact order on each peripheral
line. Exactly the [four-ear move](path_mesh.md#at-most-two-lines)
now gives a single path with a strictly positive even
saving. All four deleted intervals are finite sections
of individual lines. Thus the move is forbidden, proving
uniqueness on the positive tail. The negative tail has
the same uniqueness.

Whenever a positive-tail neighbor exists, that neighbor
is therefore distinguished. For each fixed \(R\), the
sites having an ear of length at most \(R\) to it cannot
have a first or last site, if present. Otherwise send a
unit from every site of that line to its extremal site,
contradicting mass transport. Apply this also to a
negative-tail neighbor. Infinitely many bounded ears
require contacts unbounded in some direction on each of
the two lines by local finiteness. This proves the matching
assertion. The transports apply to covariant sets on all
lines simultaneously, using that a covariant null set of
roots is absent throughout the rooted component.

## Infinitely many lines are necessary

If a component has finitely many lines, all neighbors
are recurrent. They are individually distinguishable
by the order of the lines, so the same transport gives
this conclusion for any nonempty family of contacts to
a given neighbor with any fixed length bound. Thus such
components containing lines have just one or two. By the
[nearest-site proof](path_mesh.md#two-ends) with constraints
1 and 2 above, they have two ends, no marks and just
one line, in a double chain of finite blocks.

This last possibility cannot have positive probability.
Here is the detail if other components have infinitely
many lines. Root at a path site and call the invariant
double-chain event \(E\), of probability \(p>0\) under
this rooting if it occurs, by visibility. The law on
path sites is stationary along their lines. The
[stretch extraction](short_forests.md#extracting-whole-stretches-of-the-chain)
on the event \(E\) gives a linear family even without
requiring it to cover the whole path. Indeed for fixed
large \(t\) the test for a passage covering all but
\(2\lceil\sqrt t\rceil\) edges of an interval of \(t\)
path sites, of stretch order at most \(H(t)\), has
conditional probability tending to one on \(E\) as
\(t\to\infty\) for suitable finite \(H(t)\). Additionally
require at **every** site of the interval a finite-ball
test approximating \(E\) in path-rooted probability up
to \(1/t^2\). Such tests exist by approximation from
finite windows. This loses at most \(1/t\) in probability
by stationarity.

Take \(t\) growing sufficiently slowly for these tests and
the large-block tests in that extraction. Choose an offset
of the disjoint \(t\)-site groups retaining at least the
average number of successes. They have linear total passage
length. For the tightness of the large-block tails, each
counted tail now also passes the finite approximation to
\(E\). The limiting upper bound for the fraction at size
threshold \(B\) is at most the probability on \(E\) of
membership in a block larger than \(B\), plus the test
error, vanishing as in the cited proof. This is precisely
the linear family excluded by the
[second forest argument](short_forests.md#the-second-forest).
This excludes finite line counts on the line event.

## Passing to an ordered finite system

Path sites have positive root probability. In each
line-containing component the graph of lines is infinite
and connected. Hence there is an ear between two lines
that are not recurrent neighbors. For some fixed \(R,K\)
there is positive probability of such an ear of length
at most \(R\) incident to the root, with at most \(K\)
ears of length at most \(R\) between its two lines.
This follows by countability and visibility. Fix one
color and a bound on the order of the radius-\(2R\)
ball at the root, keeping positive probability.

For every **fixed** \(B\) the finite graphs therefore
have at least \(\alpha n\) disjoint ears of that color
and length at most \(R\), where \(\alpha>0\) is independent
of \(B\), with the following properties.

* The two endpoints are not joined by a directed segment
  of remaining path edges in either order of length at
  most \(B\).
* At most \(K\) ears of length at most \(R\) join the
  two path sections within \(B\) steps of the endpoints,
  following surviving path edges in either direction.
* Contacts of different selected ears are separated
  by more than \(4R\) positions on \(P\).

The first two properties are finite tests with probabilities
bounded below by the indicated positive probability.
Greedy thinning costs a fixed factor for disjointness
by the bound on the radius-\(2R\) ball, and then another
fixed factor for separation along the path.

Choose any sufficiently small \(\epsilon>0\). By
[hyperfiniteness](hyperfinite.md) off \(Y\), at most
\(\epsilon n\) further vertex deletions break the graph
into components of order at most some fixed \(B\).
Use that value for the preceding tests. At most
\(\epsilon n\) chosen ears meet the new deletion set.
The surviving segments of \(P\), including singletons,
are at most \(\epsilon n+o(n)\) in number. Retain the
surviving ears between them. Each ear is in a single
component together with its two segments. Its ends are
on distinct segments by the first property. Each segment
pair has multiplicity at most \(K\) by the second.

Keep one ear per pair and take a bipartite subgraph
retaining at least half the edges. For at least one
component the ratio of the retained count to the number
of segments is at least
\[
               \frac{(\alpha-\epsilon)n}
                    {2K(\epsilon n+o(n))}.
\]
This ratio can be arbitrarily large. Take these segments
as the ordered vertices, sorted along \(P\), with incident
edges ordered by the positions of their contacts.

Suppose an edge subset as in the necessary condition
has a connected union of the two matchings. On each
segment delete the intervals between contacts 1 and 2,
3 and 4, and so on, in that segment's restricted order.
Retain the endpoints and use the chosen ears. All contacts
are distinct and each deleted interval has length greater
than \(4R\). There are \(h\) such intervals and \(h\)
ears of lengths at most \(R\). Each retained exterior
portion between successive intervals connects precisely
the positions paired by the second matching, closing
the two path ends temporarily for this description.
Thus connectivity gives one simple path with the original
ends, and every protected item survives. The saving is
even because a bipartite even-degree edge subset has even
size, and the ears have the same color. The saving is
positive and bounded by the order \(B\) of the component,
since all deleted intervals are disjoint within it.
Eventually \(g_n>B\), a contradiction. This proves the
necessary condition.
