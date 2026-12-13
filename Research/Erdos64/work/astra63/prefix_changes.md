# Independent changes from a prescribed pole

Use the finite two-pole pieces of
[the congruence argument](large_congruent.md), with bounded
group orders. Open each reduced SPQR decomposition at the
added pole edge and call a node varying if its expanded piece
has two different actual terminal lengths. Call a minimal
varying node a leaf of the tree of varying nodes. The
individual expanded leaves have bounded order, by the
[one-node bound](large_congruent.md#bounded-expansions-at-one-node)
since their children are exact.

**Claim.** For every \(r\), in every sufficiently large
piece, from **either prescribed pole** one can start a simple
path missing the opposite pole and traversing at least \(r\)
distinct minimal varying pieces completely. Those passages
can be changed independently while preserving simplicity
and both endpoints. In particular arbitrarily many copies
of a common bounded positive increment are possible.
The path is allowed to end inside the piece. The claim
does not give such a path through both prescribed poles.

## Prefix count

For a piece \(X\) write \(p(X)\) for the smaller of two
maxima. For each choice of starting pole take the maximum
number of minimal varying pieces traversed from pole to
pole on a simple path inside \(X\) from that start avoiding
the other pole of \(X\). Allow length zero. A passage counted
here must lie entirely in the indicated piece. A full
traversal of a descendant prevents any other use of its
interior, since its only exits are its two poles. Distinct
minimal varying pieces have disjoint interiors and edges,
so all changes can indeed be made independently.

Every varying piece admits a full through passage using a
minimal varying piece. Choose any such descendant, realize
the passage there, then at every ancestor use a skeleton
circuit through the child link and the parent edge. Such
a circuit exists by 2-connectivity, also for a parallel
bundle. Expand every other link once, in the required
orientation.

The count \(p\) never decreases on passing to an ancestor.
Given a child with poles \(u,v\), start at either pole of
the parent and delete the opposite one. The remaining
graph is connected, since completion by the pole edge
is 2-connected. At least one of \(u,v\) survives. Take
a path to the first hit of the pair, allowing a trivial
path. It avoids the child interior, so append a prefix
achieving at least the child's count from the hit.
This works even if the other child pole is the deleted
vertex, since the appended prefix avoids it.

If a series node has two varying children \(X,Y\), its
count is at least \(1+\min(p(X),p(Y))\). From either
start traverse the nearer child completely using one
minimal varying piece, and on reaching the farther one
use its prefix. Even if it is the last link the prefix
avoids the forbidden endpoint.

## At a parallel or rigid node

Suppose a nonseries node \(V\) has two varying child links
\(X,Y\) and lies in a proper nonseries ancestor \(W\).
Then
\[
                      p(W)\ge 1+\min(p(X),p(Y)).             \tag{1}
\]
Indeed the poles of \(V\) are disjoint from the poles of
\(W\). If a pole persisted, its degree already at least
two inside \(V\) would gain another incidence at \(W\).
Here a vertex common to a descendant and an ancestor pole
must persist as a pole at every intermediate step, by
privacy of link interiors. A nonseries node has degree
at least two at both poles and at most two by
[the pole degree bound](large_congruent.md#degrees-and-the-short-diameter-test).

From either pole of \(W\), avoiding its other pole, reach
the first pole of \(V\) as above. Neither pole of \(V\)
is now forbidden. In a parallel bundle traverse \(X\)
using a minimal varying piece. From the other end enter
\(Y\) using its prefix, which avoids the already visited
first pole. All interior vertices are private.

In a rigid node the simple 3-connected skeleton minus its
parent edge is 2-connected. Indeed after deleting one
vertex the remaining capped graph is still 2-connected
and losing one further edge cannot disconnect it.
Take a cycle of the opened skeleton through both links
\(X,Y\). From the reached pole of \(V\) take a path to
the cycle stopping at first contact, allowing a trivial
path. Follow the cycle in either direction until reaching
the **start** of the second of these two links in cyclic
order. Traverse the first link fully with one minimal
varying passage. Expand the other links along the chosen
path and arc normally. At the second link append its
prefix from the current vertex. It avoids the opposite
pole, even if that site is the first cycle contact and
has already been visited. The approach to the cycle
used neither link, so all the asserted passages are
compatible. This proves (1).

## Bounded count forces bounded order

Otherwise choose the least integer \(a\) for which pieces
with \(p\le a\) have unbounded orders. Every piece with
\(p<a\), and every exact piece, has order bounded by a
common constant \(H\). Call a piece large if its order
exceeds \(H\). Large descendants in a tree rooted at a
piece with \(p\le a\) therefore all have count \(a\)
and are varying. Ancestors of a large piece are large.

Every series node has at most one large child. The same
holds for every nonseries node having a proper nonseries
ancestor, by (1) and monotonicity. Only the topmost
nonseries node on a branch can be an exception. There
is at most one such exception with a large child in the
whole decomposition, since the root is nonseries or
is a series node with at most one large child, and
consecutive series nodes have been merged.

Below this possible exception all large pieces form unary
runs with other children of order at most \(H\).
By the [run bound](large_congruent.md#runs-and-branching)
their lengths are bounded, and by the one-node bound
their orders are bounded, starting at the bottom with
all children small. These bounds are uniform over the
children of the exception, regardless of their number.
So the one-node bound now applies also at the exception,
and finally at the root. This contradicts the choice
of \(a\). The finite number of possible leaf sizes
bounds all chosen increments, proving the claim.
