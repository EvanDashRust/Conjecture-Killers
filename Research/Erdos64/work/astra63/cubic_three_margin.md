# Cubic three-poles below the one-defect minimum

Let \(K\) be a finite simple dyadic-free 2-connected graph
of order below the [one-defect minimum](detour_margin.md) \(N\),
with exactly three bivalent ports \(s,t,w\), all other vertices
cubic. Let \(d,b\) be the shortest and longest simple \(s,t\)
lengths, allowing visits to \(w\).

**Claim.** We have \(b\ge2d\), with equality only in the
triangle and in the seven-vertex graph of mask 439472 for
the pair at distance three. In both exceptions the lengths
fill \([d,2d]\).

This recovers the conclusion of [the cubic turn classification](../shore_push/LowSurplusThreePoles.md)
at the stated order without requiring that this particular
pole embed in a least narrow graph. We use its [cubic torso
decomposition](../shore_push/WeightedTorsoChain.md) with
new numerical inputs. No circumference estimate or historical
graph census is needed.

## Physical comparison and the torso

The [one-spare theorem](spare.md) proves the claim for
\(b\le13\). Among violations choose a smallest graph.
Thus \(b\ge14,\ d\ge7,\ b\le2d\). In a smaller cubic
three-pole every port pair has maximum at least twice distance.
In an ordinary two-pole of order below \(N\) the maximum
is at least twice distance plus **three** by the
[bivalent theorem](third_margin.md).

Suppress \(w\), permitting parallel edges, and add the
artificial root edge \(st\). Reduce two-edge cuts as in
[the torso argument](../shore_push/WeightedTorsoChain.md).
For clarity, before closure the graph remains 2-connected.
The capped graph is cubic and bridgeless. Every two-edge
cut keeps the roots together since otherwise removal of
the artificial edge would leave a bridge. Replace the
shore away from the roots and its two joins by an edge
between the two near tips. The tips are distinct by
2-connectivity of the unclosed graph. The unclosed graph
still has connectivity after one vertex deletion by projecting
paths, allowing the final two-site case. No loop arises.
The final cubic cap has no cut of fewer than three edges.
It is either a triple edge on two vertices or a simple
3-connected cubic graph, since a parallel pair otherwise
gives a cut of size at most two and a simple cubic
3-edge-connected graph is 3-vertex-connected.

Apart from the artificial edge each torso edge stands for
a private physical arm with one incidence at each tip.
All arm interiors are disjoint and \(w\) belongs to just
one. Write \(a,f,\sigma=f-2a+1\) for minimum, maximum
and surplus. A bare edge has \(\sigma=0\).
Each nonbare arm avoiding \(w\) has \(\sigma\ge2\).
The arm containing \(w\) has \(\sigma\ge-1\).
Indeed each arm is a chain of blocks and bridges by
2-connectivity of \(K\). At every cyclic block the two
junctions are distinct bivalents within it by cubicity.
An ordinary block contributes at least three to maximum
minus twice minimum. A block with \(w\) inside contributes
at least zero by the choice of \(K\). There are at most
one more bridge than cyclic blocks, with one additional
bridge allowed if \(w\) lies between consecutive bridges
instead of in a cyclic block. This proves the arm bounds.

In the triple-edge case one of the two physical arms avoids
\(w\). Its minimum is at least \(d\), excluding a bare edge,
so its maximum exceeds \(2d\). Hence the cap is simple.

## The cells

Use the [nested cut construction](../shore_push/NarrowThreeConnectedExclusion.md#chain-of-cuts)
for this last cap, taking every proper cyclic three-edge
cut through the artificial root edge. These cuts are nested
by uncrossing, since the edge joins the intersection to the
exterior and incomparable shores would give total boundary
at most four for their two nonempty differences. Between
successive cuts the two real cut edges on each side go to
the adjacent piece. An edge skipping a piece in addition to
the artificial edge would leave that piece boundary at most
two. Treat the two edges from each root as another pair of
connectors. This gives a chain of cells with two longitudinal
connectors at every interface including the ends. In each
cell, adjoining adjacent hubs joined to its two pairs of
tips recovers a simple 3-connected cubic graph. Indeed
contract the two exterior shores, possibly singleton roots.
Small edge cuts would lift, and the cap has more than two
sites. No proper cyclic three-edge cut through the hub edge
can remain, since it would lift strictly between the listed
cuts. The tips within either pair are distinct. At a proper
cut a repeated tip could be moved across to give a smaller
cut, and at a root use simplicity. Expand real edges back
to their private arms, keeping the cells disjoint from the
connector interiors.

In each physical cell write \(m,q\) for the smaller and larger
matching sums of crossing distances, and \(M\) for the larger
matching sum of maximum lengths. For a common tip use only
the trivial passage to itself. Put \(E=M-2m-2\). The bounds
from the [physical cell calculation](../shore_push/WeightedTorsoChain.md)
are
\[
                  M\ge2m+q,\qquad E=0\text{ or }E\ge2,
\]
and zero is possible only for a single bare rung. We spell
out why the marked arm causes no exception.

* With four distinct tips the skeletal cell has no separator
  of at most two vertices meeting every crossing except the
  whole sides. Otherwise assign the components after deletion
  to their respective sides, assigning neutral components
  arbitrarily. In the capped graph put the two hubs on their
  respective sides, and assign each deleted vertex to the
  side of a majority of its three neighbors. If the two
  deleted vertices are adjacent, assign them together to
  the majority among the four remaining incidences. Thus
  at most two edges cross in addition to the hub edge.
  Each shore has a hub and at least one undeleted tip, so
  this is a proper cyclic three-edge cut, since a forest
  shore of order at least two in a cubic graph has boundary
  at least four. The [complementary charts](chart_ports.md)
  therefore give the matching bound by expanding their
  three-leg traversals. When \(q\le3\), each matching
  has an edge and not all four types are edges. With
  three edges the remaining two-edge leg has a fresh
  middle vertex by saturation at the other tips. The
  resulting pentagon gives \(M\ge8,\ m=2\).
  With just two edges they share a tip, say \(a\)
  adjacent to \(x,y\). The other tip \(b\) reaches
  \(x,y\) in two edges via distinct fresh vertices
  \(p,r\), by square exclusion and saturation. The
  resulting hexagon has a further \(p,r\) passage
  outside it. At least one of \(p,r\) is cubic,
  and an extra incidence must lead back to the other
  since the four tips are saturated and \(K\) has no
  cutvertex. Hence \(b,p,\ldots,r,y,a,x\) costs at
  least five, as does the alternate path from \(a\) to
  \(y\) around the hexagon. This gives \(M\ge10,\ m=3\).
* With one common tip \(v\), the hub triangle at \(v\)
  sends three edges into the rest, at three distinct
  vertices \(a,b,c\) by cubic edge connectivity. Here
  \(a,b\) are the other tips, \(c\) the neighbor of
  \(v\). The rest is 2-connected, by contracting the
  triangle and deleting its hub. The rest has at least
  three sites since \(a,b\) are distinct and the size
  is odd. Paths from \(c\) to each of \(a,b\) through
  the other exist by fans. Expanding these and the arm
  from \(v\) to \(c\) proves \(M\ge2m+q\) since
  \(m\) is the \(a,b\) distance and \(q\) the sum
  of distances from \(v\) to both. Here \(q\ge4\).
* With two common tips any additional skeletal sites would
  be behind at most two edges. Thus the physical cell is one
  arm between these tips, with \(E=2f-2\). This includes
  a possible subdivision at \(w\).

Taking two complementary minimum tracks through the cells
and independently two complementary maximum tracks gives
\[
             \sum E+\sum_{\rm longitudinal}\sigma
                          \le2(b-2d)+2\le2 .              \tag{1}
\]
Indeed each longitudinal pair contributes its two arm
lengths to the two paths. There is one more pair than
cells. Each track is individually simple because its
cell and connector passages are private.

## Locating the marked arm

Call a zero-charge cell a rung. Two consecutive rungs
with two bare connectors between them give a square.

If \(w\) lies inside a cell, its cell has positive charge,
so it is the only nonrung by (1), all longitudinal
connectors are bare, and \(m\le q\le4\) there.
At most one rung on either side remains. Each tip can be
reached from the corresponding root in at most two edges,
and some crossing in the cell costs at most two. This
gives \(d\le6\).

Suppose \(w\) is longitudinal. If there is also a nonbare
ordinary longitudinal arm, it is unique, and all cells are
rungs by (1). If the two expansions are in the same pair,
there is at most one rung on each side. Each such rung
with its root forms a bare terminal triangle. Writing \(c\)
for their number, \(d=c+\min a\) and \(b=2c+\max f\)
over the pair. The ordinary expansion has \(f\ge2a+1\),
impossible. If the expansions are in different pairs,
there are at most three rungs since each internal connector
pair must contain an expansion. Use bare connectors across
all pairs, switching at most once on a rung between the two
expansions. This gives \(d\le5\).

Finally the marked longitudinal arm has a bare mate and all
other longitudinal connectors are bare. There is at most one
nonrung and its \(q\le5\). Cut at the distinguished pair.
One side, not containing a nonrung, is a single root or
its triangle. Write \(c=0,1\) respectively. If neither side
has a nonrung, use the bare mate to get \(d\le3\).
Otherwise the side containing the nonrung is a 2-connected
three-pole, with its root and the two exposed tips bivalent.
Indeed in the torso contract the opposite shore across the
three-edge cut including the artificial edge, then remove
the contracted hub. All arms remaining on this side were
expanded inside the cells, which preserves 2-connectivity.

Let \(l,B\) be the distance and maximum in this side from
its root to the tip on the bare mate. Then
\[
                  B+1+2c\le b\le2d\le2(l+1+c),
                  \qquad B\le2l+1 .
\]
We have \(l\le6\). To see this, the nonrung has at most one
rung on either side. Its two near tips are each reachable
from the root in at most two edges. For either requested
far tip some crossing to it costs at most four. Indeed for
four distinct tips this follows from \(q\le5\), and for an
overlap one can start at the common tip, using the bound
on the sum from that tip. If there is no further rung this
suffices. With a further rung, a crossing costing at most
three to the requested side suffices by adding the bare edge
to the exposed tip. If the two costs to that side both
exceed three then both costs to the other tip are at most
one by \(q\le5\). Use that other tip and cross the last rung.

Thus \(B\le13\). The [one-spare theorem](spare.md) gives
\(l\le3\), whence \(d\le5\), the last contradiction.
All order comparisons used smaller physical pieces of \(K\).
