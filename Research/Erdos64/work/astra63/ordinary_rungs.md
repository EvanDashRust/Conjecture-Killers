# The two-edge margin needs an interval

Let \(X\) be 2-connected, dyadic-free and simple, of order
at most the [one-defect minimum](detour_margin.md). The
terminals \(s,t\) are bivalent and all other degrees are
at least three. Assume minimum terminal length \(d\) and
maximum \(b=2d+2\), **with no missing-length assumption**.
Suppose deletion of the terminals leaves a connected graph
and the [pruned core](core_detour.md) is 2-connected with
two disjoint pairs of marks. Take any maximal separating
pair chain and the [listed steps](core_budget.md#the-steps-and-the-numbers).

We use the following consequence of the
[predecessor theorem](predecessor.md) on proper private
two-contact pieces. Write \(m,B=2m-1+\sigma\) for the
minimum and maximum transit length of a piece. A nonbare
piece has \(\sigma\ge1,\ B\ge14,\ m+\sigma\ge10\)
by the margin on its block chain, the
[ordinary lower bound](spare.md#replay-and-independent-checks)
and [spread nine](disjoint_core.md#a-strict-spread-threshold).
**If \(\sigma=1\), then \(B-1\) is attained.**
Indeed the [block count](rung_two_gaps.md#a-unit-rung-with-two-nonbare-arms)
in this case gives one strictly smaller block at the
two-edge margin between two leaf edges. The smaller block
has bivalent ports by minimality of \(N\), and a predecessor
there suffices. A bare edge has \(\sigma=0\).

**Theorem.** There must be at least one disjoint interval
or active overlap. In particular a bare terminal triangle
cannot lead all the way to the other terminal by rungs
and private rails alone.

## Comparisons with two nonbare pieces

We first record two local closing tests. The two transit
pieces are disjoint except that in the first test they
share their terminal. All stated closing offsets are
physical and avoid both interiors.

Whenever the two surpluses are at most two, minima are
at least eight. Each piece supplies a dyadic length by
identifying its ends. A piece of surplus one also supplies
a length one above a dyadic by deleting one leaf and
identifying the new ends. The joins are simple by distance.
The merged vertex is the only possible bivalent. For the
[shifted comparison](core_detour.md#two-arms-on-the-same-side)
one can always force a transit one or two below a dyadic.
Explicitly, if an end is a leaf, delete the leaf and
use an edge from its neighbor to a corner of a new triangle.
If the end is not a leaf, identify it with that corner.
Use distinct corners for the two ends. The third corner
is the only possible bivalent, and the two new possible
cycle lengths through the piece add exactly one or two
to its original transit. These constructions have order
below \(N\) since the other piece alone omits at least
thirteen interior sites. Each forced cycle uses the
identification or new triangle since the pieces are
dyadic-free and a triangle alone does not count.

**Test 1.** Two surplus-one arms at a terminal, with a
unit rung between their marks, cannot have minima \(m\le n\)
with \(n-m\le2\).

Let \(P\) be the first dyadic strictly above \(m\).
Thus \(P/2\le m\le P-1\). When \(P/2\le n\le P-1\)
the arm of minimum \(n\) supplies \(P\), by its maximum
at \(n=P/2\) and by fusion otherwise. At \(n=P/2\)
both arms have maximum \(P\), so use one predecessor
\(P-1\) and the rung. For \(P/2<n<P\) the same arm
also supplies \(P+1\). At \(n=P/2+1\) this is its
immediate predecessor, and for larger \(n\) use the
one-leaf deletion test since \([n-1,2n-1]\) contains
only the dyadic \(P\). Now the minimum \(m=P-1\)
or the shifted test for \(m\le P-2\) supplies \(P-1\)
or \(P-2\) on the other arm. Choose \(P\) or \(P+1\)
to close with the rung to \(2P\).

When \(n=P\), pair its minimum with \(m=P-1\), or
its length \(P+1\) from the leaf deletion test with
\(m=P-2\). When \(n=P+1\), necessarily \(m=P-1\).
The two maxima sum to \(4P\), so use one predecessor
and the rung. This proves Test 1.

**Test 2.** Suppose a triangle at a terminal is followed
by two nonbare rails and another unit rung. Write \(m\le n\)
for the two minima and \(\sigma,\tau\) for the surpluses.
If
\[
                     \sigma+\tau+2(n-m-1)_+\le4 ,
\]
then \(\sigma+\tau=4\).

Otherwise the sum is two or three. Each surplus is at
most two, at least one is one, and \(n-m\le2\), with
both surpluses one if the difference is two. The two
rails have closing offsets two and three from the unit
rungs and the alternative through the terminal. Again
take \(P\) the first dyadic strictly above \(m\).

For \(n\le P-2\) each rail supplies \(P-1\) or \(P-2\)
by the shifted test, since all shifted values lie strictly
between \(P/2\) and \(2P\). Use the sum of the two shifts
as closing offset, unless both are two. In this last case
a rail of surplus one also supplies \(P\), by fusion or
its maximum, giving the closing offset two.
If \(n=P-1\), the two minima suffice at \(m=P-1,P-2\),
and otherwise take the shifted test on \(m=P-3\) and
the minimum \(P-1\) opposite.

If \(n=P\) and \(m=P-2\), use both minima and offset
two. At \(n=P,\ m=P-1\), the two maxima sum to
\(4P-2\) or \(4P-1\). In the latter case take the
predecessor on the surplus-one rail. Close with offset
two. Finally \(n=P+1\) forces \(m=P-1\) with both
surpluses one. Use both predecessors and offset two to
reach \(4P\). This proves Test 2.

## The ordinary budget

Suppose all listed steps are rungs. There are \(k\ge2\)
such steps since both ends require a first step and the
mark pairs are disjoint. Write \(\Sigma\) for the total
surplus on the four terminal arms and all moving rails
of the intervening gaps. Use the ordinary
[budget](core_budget.md) with
\(2(b-2d)=4\). Every \(I\) before a step and \(O\)
after a step is at least minus one and at most five
by propagation and joining. The extreme rung lengths
\(h_1,h_k\) satisfy
\[
                       h_1+h_k-4+\Sigma\le4 .
\]
Thus both extremes are unit and \(\Sigma\le6\).

In fact every rung is unit. Approach the first longer
rung from each end if such a rung exists. At least one
approach uses at most three gaps with a nonbare move.
Between unit rungs an all-bare gap moves just one rail
since two moving edges give a square. Two consecutive
such gaps give triangles sharing a rung and hence a
square. Thus at most four all-bare gaps between unit
rungs and at most one more to the long rung occur on
this approach. The [clean sum](critical_center.md#clean-sums-at-a-gap)
\(H_0=F_1+F_2-2Z\) starts at least at minus two.
One moving rail loses at most \(1-\sigma\) in that sum
and two moving rails reset its lower bound to at least
minus two, since \(\Psi\ge O+1\ge0\). Thus \(H_0\ge-7\)
at the long rung. The rung has length at least fourteen
by taking the longest available transit, giving
\(O\ge H_0+14>5\).

At each extreme either both terminal arms are bare
or both are nonbare by the
[ordinary mixed-arm estimate](rung_two_gaps.md#long-rungs-and-mixed-arms).
We call these a bare and a nonbare end, respectively.

## The first gap after a bare end

The gap from a bare end to the next unit rung uses two
nonbare rails. Indeed a bare gap would give a square
using either the terminal or its rung. Suppose just one
rail is nonbare, with maximum \(B\ge14\). Let \(e=0\)
if the other rail is stationary and \(e=1\) if it moves
by an edge. Just after the second rung, both clean maxima
are at least two, and both unrestricted maxima are at
least \(1+B\) by following the long rail and optionally
using the second rung. Thus
\[
                       O+2Z\ge B+3 .
\]
There are unrestricted short approaches of lengths at most
\(1+e,2+e\), using the short rail then optionally the
rung. Join these to opposite clean minima, giving
\(Z_R+3+2e\ge2d\). The joining estimate before substituting
the short sums gives
\[
          O+2Z\le2b-2Z_R-I_R\le4+2(3+2e)+1\le15 ,
\]
impossible. This argument is local, even if the second
rung is the last.

## A common bound at either kind of end

For a nonbare end keep its two arms up to the initial
rung. For a bare end take its triangle and both nonbare
rails up to but excluding the second rung. In this
paragraph suppose the two ends use disjoint sets of
pieces, as holds except for \(k=2\) with both ends bare.
The two clean minima on the chosen side are \(L_1,L_2\),
with clean maxima
\[
                       K_i=2L_i-1+\sigma_i .
\]
Here \(L_i=m_i\) at a nonbare end, with \(m_i\) the arm
minimum. At a bare end \(L_i=1+m_i\) with \(m_i\) the
rail minimum, and the longest approach uses the initial
rung, giving \(K_i=2+B_i\) as required.

Use ordinary opposite data \(Z_R,F_i,U_i,I_R\) up to
the unit rung at the chosen pair, omitting this rung.
We have \(I_R\ge1\). Indeed the other end has the same
two-piece description and therefore \(H_0\ge0\) at its
chosen pair. The estimate \(I\ge1\) propagates to the
present pair, including the case of coincident chosen pairs.
Closing clean paths either way and unrestricted paths
directly gives
\[
 \begin{aligned}
 Z_R&\ge 2d-L_1-L_2+(|L_1-L_2|-1)_+,\\
 U_i&\le b-K_i,\qquad F_i\le b-\max(K_i,1+K_j)
                         \quad(i\ne j).
 \end{aligned}
\]
In particular \(\max(\max U,1+\max F)\le b-\min K\)
and \(\min F\le b-1-\max K\). Consequently
\[
 1\le I_R\le5-\sigma_1-\sigma_2-2(|m_1-m_2|-1)_+ .       \tag{1}
\]
A bare end now spends at least four units of \(\Sigma\)
by Test 2. A nonbare end spends at least three by Test 1,
since a surplus sum of two would force minima differing
by at most two. As \(\Sigma\le6\), both ends must be
nonbare and all intervening moves bare. Between unit rungs
there can be only one such gap and it moves only one rail,
contrary to disjointness of the extreme mark pairs.

## Two bare triangles joined by a single gap

It remains to treat \(k=2\) with two bare ends. The two
nonbare rails have minima \(m\le n\), so \(d=m+2\).
Each terminal path consists of one rail transit plus
two, three or four edges on the two triangles. Hence
\[
                  \max(B_1,B_2)=b-4=2m+2.
\]
Since \(B_2\ge2n\), \(n\le m+1\). The rails together
also close with every offset two through four.

Again take \(P\) the first dyadic strictly above \(m\).
If \(m\le P-3\), both shifted tests have all eligible
lengths strictly between \(P/2\) and \(2P\), since
\(B_i+2\le2m+4\). The sum of the two shifts closes to
\(2P\). These tests still apply when a surplus is three,
as minima are at least seven by spread. If \(m=P-2\)
the two minima close with offset three or four. If
\(m=n=P-1\) the minima close with offset two.

Thus \(m=P-1,\ n=P\), and \(B_2=2P\) with its predecessor
\(2P-1\). If \(B_1=2P-2\) or \(2P-1\), take a suitable
one of these two choices opposite it to close with offset
two. Hence **both** maxima equal \(2P\). Now identify
the terminals \(s,t\). This gives a strictly smaller
simple graph of minimum degree at least three, since
their neighbors are disjoint and \(d=P+1\). A forced
dyadic opens at the identification to a terminal path
of length \(2P\), the only dyadic in \([P+1,2P+2]\).
But this path uses one rail with an offset two through
four. The other rail supplies \(2P\) and the same offset
is available for closing the two rails, giving a
forbidden cycle of length \(4P\) already in \(X\).
This finishes the proof.
