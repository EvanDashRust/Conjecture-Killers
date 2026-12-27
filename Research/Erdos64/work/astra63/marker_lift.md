# Marked caps and inactive runs without a fixed-matching assumption

The following variant of connected_two_cuts.md needs only the
two-comparison condition of [signed_two.md](signed_two.md). It avoids
assuming that a variation in a compressed graph is a physical variation
of the same size.

## The marker invariant

Start with proper nested two-edge cuts in a connected simple bridgeless
cubic host with no dyadic cycle. Assume the cuts are pairwise edge-disjoint.
Every cut has both sides connected since each component would need at
least two incidences. Its ends on each side are distinct. A singleton
would have cut three, and two cut edges at one site of a larger side
would leave an internal bridge. No edge can skip a layer since it would
belong to two cuts. Cap each intervening layer by a marked edge joining
its two left ends and another joining its two right ends. Distinguish
these labels even when parallel. The cap is a bridgeless cubic
multigraph. A physical bridge there would also be a bridge before
compression, and the two exterior pieces can each be restored along a
path connecting their contacts. In a connected layer each marker itself
has an alternative path.

We use a slightly broader induction statement. A connected loopless
bridgeless cubic multigraph has two distinct marked edge labels.
Every unmarked edge is bare or represents an expansion consisting of a
nonempty connected interior and two incident edges, one to each skeleton
end. The interiors are private and all their vertices are cubic counting
these two edges. The represented graph including the two marks is
bridgeless, and its physical part after removing them is simple with
no four- or eight-cycle. The physical part need not be connected in a
recursive call.

Every two edges of the capped skeleton lie on a common cycle. For a
bridgeless cubic multigraph there is no cut vertex, since each component
after deleting one would need at least two incidences. When there are
at least three vertices, simplify parallel edges and use the usual
two-edge-on-a-cycle property of 2-connected graphs for different edge
classes, restoring the chosen labels. Two parallel edges themselves
give a digon, which also covers the two-vertex case. Removing the two
marks from a cycle containing them leaves precisely two disjoint passages
with the required contacts. Incident marks give one trivial path, and
a marked digon gives two trivial paths. The marks are never counted.

**Claim.** Either the physical through totals are adjustable, or the
physical part is a ladder of the kind in connected_two_cuts.md. Each
position has one vertex on each rail. Consecutive positions are joined
by unit rail edges and each position has a unit rung or one private
two-edge expansion joining the rails. The incoming pair is at the
first position, the outgoing pair at the last.

## Expansion and cut reductions

A traversed expansion supplies two signed comparisons summing to two.
Its two internal contacts are distinct, since a common tip would yield
a bridge or a singleton of insufficient degree. In its interior \(K\)
the contact vertices have degree two and all others degree three.
Restoring the port edge produces a bridgeless cubic multigraph, as any
other bridge would separate a part with neither contact. Simplification
preserves vertex connectivity. The chain-of-blocks fact in §1 of
signed_two.md applies. There is a nonsingleton block since every
internal degree of \(K\) is at least two. In such a block the two chain
ends have degree two, with every other vertex cubic. Its two comparisons
lift by fixing all other portions of the traversal. The physical cost is
the true \(K\)-path length **plus both attachment edges**. Taking
differences cancels the attachments.

Thus if any skeleton cycle containing both marks uses an expanded
edge, the conclusion follows. Otherwise induct on the skeleton order.

* If a two-edge cut contains a mark, take a side with no mark internal
  to it. A cycle using both marks crosses both cut edges. After expanding
  internal links, this unmarked side is a connected physical two-port
  graph with two distinct bivalents and all others cubic. It has the
  same block-chain argument as \(K\) above. If a cut edge is itself
  expanded, its traversal was already sufficient. This case includes
  the possibility that the two marks form a cut.
* If both marks are internal to one side of a two-edge cut, absorb the
  opposite side and any expansions of the cut edges into a new expanded
  link. Its two attachment sites are distinct. This keeps the represented
  graph unchanged, reduces skeleton order and preserves bridgelessness.
  In particular the link is **not** assigned unit cost in a length
  calculation.
* If each side contains one mark internally, the cut edges are used on
  every cycle through the marks, hence are bare in the remaining case.
  On each side replace the omitted side by a new mark joining its two
  distinct cut ends. The caps are bridgeless by the same compression
  argument. Induct with the two marks on each side. Through linkages
  combine independently by joining corresponding seam tips across the
  two physical edges. Both tracks run from the first side to the second,
  so changing the matching in either side cannot create a separate
  cycle. Adjustment on either side propagates, and two ladders otherwise
  concatenate, with the rail names exchanged on one side when necessary.

Simplicity and absence of squares and octagons in the unmarked physical
graph survive these operations. In the last case both artificial cap
labels disappear when the pieces are rejoined. No vertex strictly inside
a link can hide an unaccounted exterior edge, because the only lost
incidences in each represented side are exactly its current marks.

## The rigid case

With no smaller cut left the skeleton is a triple edge or a simple
3-connected cubic graph. A parallel pair otherwise cuts off its endpoints
by two edges. In a simple cubic 3-edge-connected graph a two-vertex
separator would leave two components each of cut three. Adding a separator
vertex to the component meeting at least two of its edges would produce
a cut at most two. The triple edge gives one ladder position, its unmarked
edge being the rung, possibly expanded.

For incident marks \(ws,wt\), the skeleton minus \(w\) is 2-connected.
Every edge of this deletion lies on a simple \(s\)-\(t\) path by a
two-fan after subdividing the edge. Thus every edge in the deletion
is bare in the remaining case. Its two roots are bivalents, and the
third neighbor of \(w\) is the only possible further bivalent. Use
the fixed-pair lemma of signed_two.md and the trivial passage at \(w\).

For disjoint marks use the following three-edge fact. In a simple
3-connected cubic graph, three specified edges lie on a common cycle
unless they constitute a cut. If their deletion leaves a connected
graph, choose a spanning tree avoiding them. The symmetric difference
of their three fundamental cycles has even degrees and contains all
three edges. In a cubic graph it is a union of disjoint cycles. Ignore
cycles without prescribed edges. If there are three cycles, take
three disjoint paths from one to the union of the other two, trimming
at the last departure and first arrival. Two end on the same cycle.
Use the arcs retaining the two respective prescribed edges to merge
those two cycles, staying disjoint from the third. With two cycles,
take three disjoint paths between them. On the cycle containing two
prescribed edges, removing those edges gives two paths, possibly with
one a single vertex. Two of the three contacts are in the same path.
Keep the complementary arc between them, hence both prescribed edges.
On the other cycle keep the arc with the last prescribed edge. The
two joining paths and those arcs give the desired cycle. The disjoint
path claims use Menger's theorem with end sets of size at least three.

In particular any untraversable expanded edge must complete a three-cut
with the two marks. There is at most one completing edge, since two
such cuts have a nonempty two-edge cut as symmetric difference.

* If such a three-cut exists, even with a bare third edge, its sides
  have no other expanded edges. A singleton side is excluded by
  disjointness of the marked edges. The three cut ends on each side
  are distinct, since moving a repeated end across would lower the
  cut. Each side is connected and bridgeless. An internal bridge would
  need at least two of the three outgoing incidences on each side of
  it by 3-edge-connectivity. Hence each side is 2-connected. Apply the
  fixed-pair lemma to the two ends of the marks on one side, with the
  third cut end as a spare. Fix a path between the marked ends on the
  other side. The third link is unused.
* Otherwise the whole skeleton is bare. Deleting the two marks leaves
  a connected graph. A bridge would supply the third edge of a three-cut,
  already handled. Thus the deletion is 2-connected by the subcubic
  degree bound. It has four different bivalents and any nonempty set
  avoiding them has cut at least three. Apply the paired theorem from
  §3 of signed_two.md.

This proves the claim. In particular the physical part of a general
rigid cap is not assumed to remain 2-connected after the two marks
are deleted. The three-cut case must be handled separately for this
proof.

## A self-contained bound for inactive runs

Take a sequence of \(n\) ladder positions. Each rung has either the
unit price or a set of integer prices at least three, with two prices
summing to a power of two. Repeated prices are allowed. Each price is
less than \(T/2\) for a power \(T\ge8\). The interiors used at different
positions are disjoint from one another and from the rails. Permit
\(s\) exceptional positions where no promise about prices is made,
retaining both unit rails throughout. Suppose the host has no simple
dyadic cycle.

Use only a unit price where available, and otherwise all prices with
a companion summing to a power. As in pocket_amplification.md, the
images
\[
                         2i+a,\qquad 2i-a+T
\]
of retained prices are distinct. For equal positive images at \(i<j\)
one has \(a=2(j-i)+b\), so \(a\) is nonunit. Its companion at \(i\)
and price \(b\) at \(j\) close a dyadic. For equal negative images use
the companion at \(j\). A mixed collision is impossible by size or
gives \(a+b+2(j-i)=T\). The case of two signs at one position is
excluded by \(a+b<T\). The two private supports and the intervening
rail segments give one physical simple cycle in every collision.

Number positions from zero. The image range lies in
\([1,2(n-1)+T-1]\). Thus fewer than \(s+T/2\) positions have multiple
kept prices. Delete those from consideration as well. The resulting
number of holes satisfies \(h<2s+T/2\). Every remaining position is
either a unit or has a single power price \(a_i\ge4\), since that
price is its own companion.

Here is a direct aligned count. Let \(u\) count unit positions and
\(e=n-h-u\) the retained even positions. Write \(\tau=T/2\) and
\(p_i=a_i/2\) on the even positions. These \(p_i\) are powers at
least two. The two images per even position, divided by two, are
\[
                         i+p_i,\qquad i-p_i+\tau .
\]
They are distinct in a range of at most \(n+\tau\) positions.
Consequently \(z=n-2u\le\tau+2h\). Two units cannot be separated by
\(2^k-1\) for \(k\ge1\), since the rail cycle then has length
\(2^{k+1}\). In particular the number \(D\) of consecutive pairs of
nonunit positions, holes included, is at most \(n-1-2u+2=z+1\).

Count images falling on unit positions.

* A unit at \(i+p_i\) forces \(i+1\) to be nonunit by the forbidden
  gap \(p_i-1\). Charge the pair \(i,i+1\).
* For a unit at \(m+\tau\) with \(m=i-p_i\), negative \(m\) cost
  at most \(\tau\) images. Otherwise \(m+1\) is nonunit by the
  forbidden gap \(\tau-1\). If \(m\) is nonunit charge \(m,m+1\).
  If \(m\) is unit then \(i-1\) is nonunit by the forbidden gap
  \(p_i-1\), so charge \(i-1,i\).

Each of the three pair charges is separately injective by its index
or by distinctness of the negative images. Thus
\[
 2e\le n+\tau-u+3D+\tau,\qquad
 n\le4h+4\tau+6D-z\le14h+9\tau+6.
\]
Using the bound on \(h\) gives \(n\le28s+15T+6\). This proves the
needed aligned count, including discarded large rungs in a mean-order
argument. The lower bound three on nonunit prices matters for the
step using \(p_i-1\).

## Returning to the nested cuts

In an inactive run concatenate the ladders. Every nonbare rung interior
is an actual connected two-edge shore of the host. It contains no
external lost incidence. The two edges at its rails lead to distinct
internal ports, so its prices are at least three and at most \(B+1\)
for layers of order at most \(B\). If its price set \(A\) has no
dyadic in \(A+A\), the three-copy construction in
pocket_amplification.md yields a connected simple bridgeless cubic
dyadic-free graph of order at most \(3B+2\). Internal bridges of the
rung separate its ports, so each lies on a path completed to a cycle
through another copy. The new graph is strictly smaller when the
chain is sufficiently long, since each layer has at least two sites.

Otherwise take the least power \(T\ge8\) strictly above \(2(B+1)\).
By the aligned count, an inactive run has at most \(15T+6\) positions.
With the two rails as reference in every inactive layer, its cost
including the two seam units is twice its number of positions. Thus
[chain_bound.md](chain_bound.md) applies with \(G=2(15T+6)\).
It gives \(h=O(B^2)\) or the smaller graph, and at most
\(O(B\log B)\) active layers in the bounded case.

If each layer separately has four distinct bivalent ports, is
2-connected and satisfies the port-free three-edge lower bound,
§3 of signed_two.md applies directly to each layer. There is then no
inactive branch and the whole chain has length \(O(B\log B)\).
