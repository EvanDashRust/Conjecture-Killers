# Small edge pieces may share physical vertices

All graphs are finite and simple. Partition the edges of a graph
\(G\) on \(n>0\) vertices into individual ordinary edges and
2-connected pieces of order at most a fixed \(b\ge3\). Form
the incidence graph \(I\) by keeping the ordinary edges and
replacing each piece by a star to **all** its vertices, with
a fresh center. The original vertices are called joints. A
contact of a piece is a joint on it with some incidence
outside the piece. Pieces can meet at vertices. Take girth
in \(I\), allowing a forest. All dyadic cycles required
below are physical simple cycles in \(G\) of length a power
of two at least four.

**Theorem.** For any fixed \(b\) and \(\rho>0\), there are
\(c,g>0\) with the following property. Suppose

* \(I\) has girth at least \(g\), and after deleting joints
  private to just one piece with no other incidence, at
  least \(\rho n\) vertices have degree at least three,
* at most \(cn\) physical vertices have degree below three,
* at most \(cn\) pieces have fewer than two contacts.

Then \(G\) has a dyadic cycle. There is no order restriction
and no maximum degree bound, including at the shared joints.
As usual the last step depends on the written physical
expander argument.

We prove a stronger local reduction that does not need the
branching hypothesis. For every \(\eta>0\), taking \(g\)
large enough and \(c\) small enough in terms of \(b,\eta\),
in a dyadic-free graph under the other two conditions and
the girth condition **the sum of physical degrees at vertices
above a constant threshold is at most \(\eta n\)**.
The threshold depends on \(b,\eta\) only. This also avoids
the expander dependency in this part of the proof.

## High vertices and paths

Assume dyadic exclusion. By [Liu and Montgomery, Theorem 1.1](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf)
the physical degree sum is \(O(n)\) with an absolute constant.
Choose a physical degree threshold \(D\) among \(2^2,\ldots,2^{p+1}\)
and let \(X\) be the joints above it, so \(D|X|=O(n/p)\)
by summing the thresholds. Fix integers \(H=2^l\) and \(K>H\)
and put
\[
                  L=100b^2(K+1),\qquad g>10L.
\]
We will first choose \(l\), then \(K\), then \(p\), then \(c\).
In particular \(D\) is bounded solely in terms of the earlier
parameters. Members of \(X\) are called hubs.

Modify the representation before deleting the hubs.
A piece with at most one hub stays whole. In each piece
\(P\) with at least two hubs, leave edges incident to hubs
ordinary, and decompose \(P-X\) into individual bridges
and nonbridge blocks. Make the latter the new pieces,
again represented by stars. This is a partition of edges
with exactly the original physical graph. Call such a
\(P\) a split piece.

The following two packings will be used. Both keep the
actual hub identities and require interiors disjoint from
all hubs.

1. For each power of two \(2\le h\le L\), take a maximal
   family of physical paths of length \(h\) between different
   hubs, with private interiors. There are \(O(|X|)\) per
   family. Parallel paths would give a dyadic cycle, and any
   dyadic cycle of the simple link graph lifts with multiplier
   \(h\), so use the average degree bound again.
2. Consider any simple path in the modified incidence graph
   from one hub to another, of at most \(L\) steps, with no
   interior hub. Using ordinary edges literally, one may vary
   the turn through any star along the path using simple
   internal paths between its two joints. A turn that is
   not at the end of the route must avoid any hub of that
   piece, possible by 2-connectivity. More precisely, in a
   star of a piece containing one hub, a passage between two
   low joints must avoid the hub. A passage to the hub may
   end at it. Call the route useful if some available physical
   lengths have gcd a power of two, including one. In
   particular it suffices to have two lengths differing by
   one, two or four.

   The support consists of all its low joints and all low
   vertices in stars traversed, including unused ones.
   Pack a maximal family of useful routes with pairwise
   disjoint supports. It has at most \(O_{b,K}(|X|)\)
   members. To justify this, first note that each route can
   be physically realized simply and its different turns
   chosen independently. Off the hubs, the part of the
   modified incidence graph within each split piece is a
   forest, by the block tree. A simple segment in that
   forest has private block interiors, and a hub edge at
   either end is incident with only one low joint. Distinct
   original pieces on the path meet only at consecutive
   joints of passage, apart from possible unused hubs.
   Indeed compress each maximal stretch in an original
   piece to the two steps through its old center. Between
   distinct end hubs this gives a nonbacktracking walk of
   length at most \(2L\) in \(I\), hence a simple path.
   An additional common low joint, even one off the route,
   would give a short cycle in \(I\). This proves simplicity
   also when concatenating the chosen paths in the stars.

   Two routes with the same hub ends project to the very
   same short path in \(I\), by girth. If that projection
   has an intermediate joint then the supports overlap.
   Otherwise the routes use just an ordinary edge or one
   original piece, so their multiplicity is bounded in terms
   of \(b\) (pack each route just once). Thus we may keep
   a constant fraction with a simple link graph. Color by
   the sets of available physical lengths, all bounded by
   \(bL\). Apply the [finite set packing argument](hub_links.md#packing-paths-of-a-given-number-of-links).
   A monochromatic cycle lifts with independent lengths
   since the supports are disjoint. This proves the count.

Let \(Z\) be the set of low vertices covered by these two
packings, using full supports for the second, together with
all low vertices of physical degree below three. Thus
\[
                    |Z|\le C(b,K)|X|+cn .
\]
In particular a low vertex outside \(Z\) has at most one
ordinary edge to a hub, by packing 1 at length two.

## The remaining incidence graph

Delete the hubs in the modified incidence graph. Also delete,
in one pass only, each joint whose only remaining incidence
is to a star. Call the result \(F\). Keep a record of all
these deleted joints. A contact of a star means here a
vertex of that piece with another incidence **before** these
deletions. At a whole piece containing a hub, include that
hub as a contact regardless. There are two kinds of marks.

* Mark a surviving joint with an ordinary edge to a hub.
* Mark a star that lost a spoke to a hub or lost a joint
  which itself had an ordinary edge to a hub.

These marks record all hub incidences except ordinary
edges between hubs. A lost spoke to a low joint with no
other original incidence carries no mark.

Exclude from the walk tests a set \(B\) consisting of
the joints in \(Z\) still present, and **all star centers**
arising from an original piece containing a vertex of
\(Z\) or having fewer than two original contacts. Writing
\(d_F(B)\) for the sum of degrees in \(F\) there, we have
\[
     |B|+d_F(B)=O_b(D|Z|+cn).
\]
Indeed each low vertex of \(Z\) meets at most \(D\)
original pieces, each producing boundedly many stars
of bounded degree. No extra factor \(D\) is spent on
the other low joints of those pieces. In particular both
quantities divided by \(n\) can be made as small as desired
after \(K\) by choosing \(p\) large and then \(c\) small.

Every segment of a nonbacktracking walk in \(F\) of length
at most \(2L\) is simple. A short cycle would either be
in the forest of a split piece, or compress to a nonempty
cyclically nonbacktracking walk in \(I\) of length at most
\(4L\). Every joint outside \(B\) has degree at least two
in \(F\). Indeed if there is no incident star this follows
from its physical degree and at most one lost edge.
With a star it follows from the one-pass deletion.

At a star off \(B\) the contacts cover all bivalents of
the corresponding 2-connected graph, since even a low
bivalent had physical degree at least three. There are at
least two contacts. This is immediate for a whole piece.
In a split piece any block of \(P-X\) has paths to hubs
in \(P\) from at least two different vertices of the block
with no other vertices of the block on the paths. Otherwise
removing a single vertex would disconnect \(P\).

## A direction away from marks

At a star off \(B\), call a surviving incidence blind if
no simple path from this star starting with that incidence
and staying in \(F-B\) reaches a mark in one to \(K\)
steps. We claim **each star off \(B\) has a blind incidence**.

Suppose the contrary at the star of a piece \(Q\).
Choose an extension from each contact to a hub.
A contact which is a lost hub already gives the endpoint.
At a deleted joint use its ordinary edge to a hub.
At a surviving contact use the witnessing path, extending
it from the mark to the hub. At a marked star this uses
a lost spoke or a deleted joint with its edge. In the
modified incidence graph these extensions from the center
have length at most \(K+2\) and avoid other hubs.
All supports avoid \(Z\), including the deleted low
vertices of any traversed star, by the exclusions in \(B\).

Two extensions in different directions have disjoint
low interiors, since a first intersection would give a
short cycle off the hubs. They cannot conflict at the
last added deleted joint either, as each such joint was
private to its star after the hubs were removed. If they
reach the same hub, the two extensions together lie in
one original split piece. Indeed a simple short cycle
through just one hub must lie in a single original piece.
Otherwise, by grouping successive edges within each
original piece around the cycle, the two ends of each
group are distinct and compression gives a short
cyclically nonbacktracking walk in \(I\). A whole piece
is represented by a star and cannot itself contain such
an incidence cycle.

For a whole piece all chosen hubs are therefore distinct.
For a block of a split piece we can arrange that at least
two different hubs are chosen. If all are the same, take
the component of \(P-X\) containing \(Q\). It has at
least two different neighboring hubs in \(P\), since
otherwise removing its unique such neighbor would
disconnect it from another hub of \(P\). Reach one
different from the common choice from \(Q\) within
that component and one final edge, starting at the last
contact with \(Q\). This gives a replacement extension
in that direction. Represent the approach in the block
forest and use the actual final edge. Its length is at
most \(2b+2\), it meets no vertex of \(Z\) by the
exclusion of whole original pieces at star tests, and
the same disjointness by girth holds. All combined lengths
in these arguments are less than \(L\).

On the contacts of \(Q\), join pairs for which one can
change the internal path length by one, two or four.
This graph is connected by the [marked-vertex theorem](movable_marks.md).
In the exceptional cycle of length \(2\bmod4\) all
vertices are contacts and a pair at distance half the
length minus two joins the parity classes by a difference
of four. Choose an adjacent pair with different hub choices.
For a whole piece with a hub choose the pair incident to
that very hub, possible by connectivity and distinct choices.
Thus the variation never uses a hub internally. Any other
star on the resulting path needs only a fixed turn, possible
even avoiding a hub by 2-connectivity. This is a useful
route missed by packing 2, proving the claim.

In particular every star off \(B\) has positive degree.
If the degree is one, the star is marked since originally
it had at least two contacts. Its unique live edge is
blind.

## Counting the marks

Use the stationary nonbacktracking walk on \(F\), reversing
at leaves, with uniform law on directed edges. Its vertex
window is reversible. Write \(m=|E(F)|=O(n)\), since
each star has at most as many spokes as physical edges
of its piece. We may assume \(m>0\). If there are no
edges, there are no joints or stars off \(B\) in \(F\),
and all low vertices are either in \(Z\) or among at
most \(b|B|\) deleted private joints, impossible for the
parameter choices. Put
\[
        q=\frac{d_F(B)}{2m},\qquad
        \alpha=\frac1{K+1}+(K+1)q .
\]
For a clean segment (avoiding \(B\)) of length at most
\(K\) from a mark, no leaf can occur after the start.
The reversal up to a first leaf would see the starting
mark along its blind edge. Also after a blind departure
a clean segment cannot reach a mark in the next \(K\)
steps. It cannot reverse before a first mark because
all leaves off \(B\) are marked.

As in [the bounded-site calculation](bounded_sites.md#a-walk-that-tests-all-sockets)
a marked start with a blind departure has probability at
most \(\alpha\). Either the window visits \(B\), bounded
by stationarity, or the mark has no successor in the next
\(K\) steps. Such times are spaced at least \(K+1\) apart.
Thus there are at most \(2m\alpha\) marked stars off \(B\).

At a time \(1\le j\le H\) a clean prefix from a mark
reaching a star has conditional chance at least \(1/b\)
of leaving by a blind edge. The incoming edge cannot be
blind by the reversed prefix. Hence the probability of
such a prefix is at most
\[
                   b((j+1)/(K+1)+(K+1)q),
\]
since either the next \(K\) steps visit \(B\) or some
mark among the first \(j+1\) times has no successor for
\(K\) steps. Reversal gives the same bound in the other
direction.

Consider the event \(E\) of a marked joint at time zero
in a clean window \([-H,H]\) containing **no star**.
For \(r=2^i-1,\ 1\le i\le l\), the two sites at distances
\(r\) on opposite sides cannot both be marked. Their
segment uses ordinary edges and attaching both hub edges
would give a physical path of length \(2r+2\) missed by
packing 1, or a physical dyadic cycle at a common hub.
Also, under \(E\) at each time \(-r\) the next edge is
forced by the prefix. Two different continuations through
ordinary edges to the marked centers would give the same
forbidden length since their two arms cannot meet again
by the girth of \(F\).

Every unmarked joint at these strictly interior times has
degree at least three in \(F\). Its two walk edges are
ordinary edges. If they were its only edges, there would
be no incident star and its physical degree would be two.
This uses that it is unmarked, and that no star is deleted
by the one-pass joint deletion. Reversal symmetry now gives
at least \(l/2\) forced transitions at vertices of degree
at least three in conditional expectation. The
[entropy calculation](explicit_girth.md#removing-hubs-and-boundary-vertices)
gives \(\Pr(E)\le2^{-l/2}\). Namely each such transition
contributes at least one bit in the chain rule for the
expected log likelihood ratio. Thus the number of marked
joints off \(B\) is at most
\[
  2m\left(2^{-l/2}+(2H+1)q+
           2Hb((H+1)/(K+1)+(K+1)q)\right).
\]

Each low vertex in \(Z\) costs at most \(D\) ordinary
edges to hubs. Outside \(Z\) there is at most one per
vertex. These vertices are marked joints, or deleted
joints recorded at a marked star. A mark at a star
accounts for at most \(b\) such edges and at most \(b\)
physical incidences at its own hub if any. Include all
excluded stars at the same allowance. Edges between hubs
cost \(O(|X|)\) by the average degree theorem in the
physical subgraph. Consequently the total physical degree
at \(X\) is bounded by a constant depending only on \(b\)
times
\[
 |X|+D|Z|+|B|+
 n\big(2^{-l/2}+O_b(H^2/K)\big)+O_b(HK)d_F(B).
\]
First choose \(l\) large, then \(K\) large, then \(p\)
large and finally \(c\) small to obtain the asserted
\(\eta n\) bound. All packing constants were fixed before
the degree threshold.

## Applying the bounded-degree result

Take the tolerance \(\delta\) from [the bounded-degree
lemma](bounded_edge_finish.md) at \(b,\rho/2\).
Apply the reduction with \(\eta>0\) sufficiently small
in terms of \(b,\rho,\delta\), also requiring
\(c\le\delta/2\). Return to the original edge partition.
Keep the same physical vertex set, deleting every ordinary
edge and every whole piece incident with any hub. This
affects \(O_b(\eta n)\) physical vertices and as many
incidence edges. A joint made private by this deletion
can take away just one further contact from one remaining
piece. Hence at most \(O_b(\eta n)\) more vertices or
pieces fail the tests, and at least \(\rho n/2\) branching
vertices remain. Incidence girth cannot decrease.
The maximum physical degree is now at most \(D\).
Increase \(g\) for the bounded-degree lemma, taking the
maximum over the finite range of \(D\). That lemma gives
a physical dyadic cycle, proving the theorem.
