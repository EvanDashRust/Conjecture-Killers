# The terminal core of a least violating graph

A dyadic is a power of two at least four. Use the
[least-order convention](../shore_push/LeastDetourBlock.md).
Thus \(H\) minimizes order among connected simple dyadic-cycle-free
graphs with distinct terminals \(s,t\) of degree at least two,
all other degrees at least three, and maximum simple terminal
length \(B\) at most twice the distance \(d\).
Among order minimizers minimize the number of edges.
Consider only the **2-connected branch**. The other branch
is a triangle attached at a single site. No exclusion of this
other branch is claimed.

**Theorem.** There is a two-site separator of \(s,t\)
different from both terminal neighborhoods. In particular there
cannot be three internally disjoint terminal paths. More precisely,
after pruning terminal arms as below the resulting core
is 2-connected with disjoint mark sets separated by some
pair different from both whole sets, or consists of a single edge with both sites
doubly marked. In that last case the two arms on each side have
equal minimum lengths and all four have interiors.

The theorem relies on the [nested spread](nested_spread.md)
and thus has a computational dependency. It does not assume a
degree upper bound. Minimality throughout is in the narrow class,
including possible graphs with cutvertices.

## Core and arms

By the [least-block proof](../shore_push/LeastDetourBlock.md)
\(st\) is absent and by [terminal nonseparation](../shore_push/TerminalPairNonseparation.md)
\(H-\{s,t\}\) is connected. Mark neighbors of \(s\) on
the left and neighbors of \(t\) on the right. Allow both marks.
While a component of the current graph minus a site \(x\) is
missing some mark type, discard that component and transfer its
marks to \(x\). Call the final graph \(K\) and its mark sets
\(L,R\). The graph remains connected, and every component
after one final deletion meets both surviving sets.

Each mark represents its own private arm between its terminal
and the marked site. Initially it is a single edge. At a pruning
step a component missing both marks is impossible because its
physical interior would be separated by \(x\) in \(H\).
Bundle that component, its edges to \(x\) and all its arms
together with any previous arm of the same type at \(x\).
Thus interiors of different arms are disjoint and have degree
at least three within their arms. This argument retains multiple
physical incidences. Neither a simple path nor its length will
be obtained by counting a bundle as one edge.

Any set of core sites meeting all \(L,R\) paths, counting
trivial paths at doubly marked sites, separates \(s,t\)
in \(H\). Indeed a terminal path uses one whole transit in
an arm at each end, with a path in \(K\) between. A visit
to another arm would have to revisit a site or a terminal.
In particular \(|L|,|R|\ge2\) by 2-connectivity, and
there is no one-site separator. Every site of \(K\) off
the marks retains all its degrees.

For an arm with minimum length \(a\), write its maximum
as \(2a-1+\sigma\). Then \(\sigma\ge0\).
This holds for a single edge with equality. Any other arm
has 2-connected completion by its end edge, since after one
deletion a component missing the surviving contacts would
also be stranded in \(H\). So the maximum is at least
eleven by [nested spread](nested_spread.md). If there are
\(k\) leaf ends, strip their edges and move the ends to their
neighbors. The moved ends remain distinct. A coincident
neighbor of two leaves would have to have further neighbors
by degree, but would separate them from the rest of \(H\).
The trimmed ends have degree at least two. Leastness on
the trimmed graph gives
\[
              2a-1+\sigma-k\ge2(a-k)+1,
              \qquad \sigma\ge2-k .
\]
In particular a nonsingleton arm with \(\sigma=0\) has two
compulsory end edges.

Use \(a_i,\sigma_i\) on the left, \(b_j,\tau_j\)
on the right. Every simple \(i,j\) path in \(K\) of length
\(h\), including \(h=0\) at a common site, satisfies
\[
 z_{ij}=d-a_i-b_j,\qquad
 z_{ij}\le h\le 2z_{ij}+2-\sigma_i-\tau_j.                 \tag{1}
\]
Simply prepend and append the two shortest, or separately
the two longest, transits. These are actual simple paths.

## Two arms on the same side

Here are two impossibilities for two different arms with a
common terminal. Require a physical path of length two between
their far ends, outside the arms and avoiding their common terminal.

1. They have equal minima \(a\) and both surpluses zero.
2. There is also an exterior length-one path, and either both
   minima are \(a\) with one surplus zero and the other at
   most one, or the minima are \(a,a-1\) with both surpluses zero.

Every sum of their lengths plus either available offset gives
a physical simple cycle. At equal minimum one the two-edge
offset gives a square. A minimum of two with surplus at most
two contradicts the lower bound eleven. Thus in the unequal
case the smaller minimum cannot be one either. For remaining
arms the minimum is at least three, the maximum at most
twice the minimum plus one, so in fact the minimum is at
least five.

For clarity we give the smaller comparisons. For either arm,
of minimum \(m\) and maximum at most \(2m+1\), its length
set \(S\) satisfies
\[
           S\cap\mathcal D\ne\varnothing,\qquad
        (S+\{1,2\})\cap\mathcal D\ne\varnothing,
\]
where \(\mathcal D\) is the dyadic set. First identify its
ends, which are nonadjacent with no common neighbor. Only
the merger may have degree two. Attach a fresh triangle at
the merger, using its two new sites as terminals. This would
give a smaller narrow graph (distance one and maximum two)
unless the fusion creates a dyadic. Opening it gives the
first claim.

If at most one end is a leaf, add an edge between the ends
and attach a triangle at the possible remaining bivalent or
any site if there is none. A forced dyadic uses the new edge.
With two leaves, trim them, connect the two new ends by
unit edges to distinct corners of a new triangle, and attach
the comparison triangle at the third corner. The new passages
cost three or four, hence one or two more than the original
arm. In each comparison the order increases by at most three
over the arm. The other arm alone has a path of length at
least eleven, private except for the common terminal, so
the inequalities of order are strict. All triangles attached
at a single site are harmless and every other new cycle uses
the indicated passage.

For equal minima that are dyadic, in case 1 the maxima plus
two give \(4a\). In case 2 the two maxima total
\(4a-2\) or \(4a-1\), and both offsets are available.
For minima \(a,a-1\) with \(a\) dyadic just use offset one
at the minima.

Otherwise let \(D>a\) be the next dyadic. In case 2 use
fusion on the arm of larger minimum, choosing the possibly
positive surplus for equal minima. This supplies \(D\)
since the range is inside \((D/2,2D)\). The remaining
zero-surplus arm supplies \(D-1\) or \(D-2\) by the
shifted comparison, since even at minimum \(a-1\) its
shifted range lies strictly between \(D/2\) and \(2D\).
This closes to \(2D\). For case 1 use the shifted comparison
on both. If either supplies \(D-2\), take \(D\) on the
other by fusion. Otherwise both supply \(D-1\). In both
events offset two suffices. This proves the two impossibilities.

## The alternatives in the core

First let \(L,R\) be disjoint. No two sites on each side
can have only the selected whole sides as separators of size
at most two. Indeed the proof of the [weighted comparison](weighted_chart.md)
from the choice of four sites onwards uses only their
separator condition and (1). It gives impossibility 1 above.
The [selection proof](fixed_chart.md) for a cutvertex works
using only the one-deletion test. Thus \(K\) is 2-connected.
The full selection lemma now forces a separating pair different
from both whole sides. In particular no cycle of \(K\)
contains four sites in alternating left, right, left, right
order, as the four arcs would themselves give complementary
charts (and hence the separator condition).

If either side has at least three sites, **every common site
is a leaf** in \(K\). Indeed remove the arm of that side at
the common site, retaining the two ends. The corresponding
terminal still has degree at least two, and if the common site
has at least two core neighbors it retains degree at least
three using the other mark. The retained graph is connected
by the core and surviving arms. Deleting a nonsingleton arm
reduces the order, deleting a single edge reduces the size,
and the maximum cannot increase or the distance decrease.
This contradicts minimality.

Exactly one common site is excluded in the
[one-site proof](core_common.md).

Suppose two different sites \(x,y\) carry both marks.
We have \(z_{xx},z_{yy}\le0\). Apply (1) to any simple
path between them of length \(h\) in both directions.
Since \(z_{xy}+z_{yx}=z_{xx}+z_{yy}\), we have \(h\le2\).
Equality forces all four surpluses zero and all four \(z\)
zero, contradicting impossibility 1. So there is just a
single edge between them and it is a bridge. There cannot
be a third common site, since three pairwise edges would
give a length-two path.

Consequently with two common sites we have just those sites
in \(K\). Indeed if either side is larger, the two adjacent
leaves exhaust \(K\), impossible. If both are of size two,
after removing \(x\) every component must contain \(y\),
and conversely. This excludes any other site on either side
of the bridge.

Now \(z_{xy},z_{yx}\ge0\) by (1) on the edge \(xy\),
so all four \(z\)'s vanish. Thus the two arm minima agree
on each side, and
\(\sigma_x+\tau_y,\sigma_y+\tau_x\le1\).
If one arm is a bare edge then the other on its side also
has minimum one and maximum at most two, hence is bare by
the eleven-edge bound. The opposite arms have both offsets
one and two. If both surplus values there are one, each
has maximum \(2a\) at common minimum \(a\).
For \(a=1\) the square is immediate, and otherwise \(a\ge5\)
by the maximum bound. For dyadic \(a\), use one maximum
with the other arm's shifted comparison at \(2a\).
For \(a=D-1\) immediately below a dyadic use both minima
plus two. Otherwise take the next dyadic \(D>a\).
Fusion supplies \(D\) and the other arm's shifted comparison
supplies \(D-1\) or \(D-2\), since \(2a+2<2D\).
Thus both surpluses one is impossible, and every other case
is excluded by impossibility 2.

Finally any interior two-site separator in \(K\) is a
physical separator by the projection argument. It cannot
be a terminal neighborhood since that would put all marks
of that side among its two sites. In the single-edge case
the two core sites themselves separate the terminals, and
all four arms have interiors with no direct edge. This
completes the proof.

## Recovering the two physical end edges

In the single-edge case **each arm has a leaf at each end**.
Suppose an arm with minimum \(a\) fails this test. Then
its surplus is one by the trimming argument and the crossed
bounds, so its maximum is \(2a\). The same-side mate
has minimum \(a\), maximum \(2a-1\) or \(2a\).
In particular \(a\ge6\). Since the first arm has at most
one leaf, the added-edge comparison above forces a dyadic
in its lengths shifted by **exactly one**. Fusion forces
a dyadic in the unshifted lengths of the mate.

If \(a\) is not dyadic, both dyadics must be the next one
\(D>a\), since \(2a+1<2D\). The two paths with the
central edge yield length \(2D\). If \(a\) is dyadic,
the shifted witness has physical length \(2a-1\).
Pair it with the mate's maximum if that is \(2a\), and
otherwise pair the two maxima. Again the central edge gives
a dyadic, now \(4a\).

Consequently deleting the two compulsory end edges of each
arm leaves an actual connected child of minimum degree at
least three except at its two distinct ports of degree at
least two. The hypotheses of the older
[diamond theorem](../shore_push/FourStemPhases.md) are
therefore met. In particular the side scales are separated by
a factor of at least four, and both arms on at least one
side have minimum a dyadic \(D\) and maximum \(2D-1\).
Their trimmed children have shortest length \(D-2\) and
longest \(2(D-2)+1\). These are necessary restrictions.
They do not exclude such children.
