# The longer branch in the parallel equality case

Use the [parallel case at the single defect](one_defect_fork.md#two-restrictions-in-the-other-cases).
Thus \(G\) has the one-defect minimum order \(N\),
its bivalent vertex is \(z\), and \(G-z\) is the parallel
union of two branches \(A,B\) with minima \(d,d+1\) and
maxima \(2d+2\). Here \(d\ge8\) is dyadic. Take the
branch \(B\) and strip the two compulsory end edges,
giving \(W\) with ports \(s,t\).

**Restriction.** The graph \(W\) is a single 2-connected
block. Deleting the ports leaves it connected. Its
[pruned core](core_detour.md#core-and-arms) is 2-connected
with disjoint mark pairs and an interior separating pair.
In every maximal pair chain neither end can begin with an
active interval. A first rung can only be a single edge,
and if it occurs the two arms at that end are either both
bare or both nonbare. With two bare arms exactly one
corner other than the port in that terminal triangle
has degree above three.

The local argument below leaves chains beginning with
disjoint intervals or unit rungs. The
[general two-deficit theorem](parallel_closure.md) now
excludes this case completely. Here the direct active
estimate does not require a stronger surplus on smaller
arms.

## Phase inside the longer branch

The minimum and maximum port lengths in \(W\) are
\[
             D=d-1,\qquad b=2d=2D+2 .
\]
The deficits one and four are absent from \(b\). Indeed
the original length \(2d+1\) would close with length
\(2d-1\) in \(A\). Length \(2d-2\) would close by the
two edges at \(z\). Deficits two and three are present
by the parallel comparison.

By [the compulsory edges](one_defect_fork.md#mandatory-edges-from-the-defect-side)
the stripped graph is a chain of nonbridge blocks with
ordinary degrees away from the two bivalent ports. With
\(k\) such blocks the [margin](detour_margin.md) gives
\(b-2D\ge2k-(k-1)\), so \(k=1\). Recall also that
every nonbare private two-contact piece with ordinary
interior and 2-connected completion by its contact edge
has minimum \(a\), maximum \(2a-1+\sigma\) with
\(\sigma\ge1,\ a+\sigma\ge10\). Its maximum is at
least fourteen by [the ordinary bound](spare.md#replay-and-independent-checks).
These comparisons take place within \(W\). Its order is
at most \(N-8\) by the omitted branch.

If deleting \(s,t\) disconnects \(W\), there are two
components, and each sees both ports by 2-connectivity.
Restore the ports separately to each component. The
two pieces have both ends leaves, and each has minimum
\(D\) or \(D+1\), since its maximum is at least twice
its minimum. Keep a shortest path in one. Strip one
leaf in the other and identify its new ends. Their
distance is at least \(d-2\), so there are no loops
or duplicate edges, and every vertex now has degree
at least three. A forced dyadic must open at the
identification to a length in \([d-2,2d-1]\), hence
\(d\). Restore the leaf to get \(d+1\) opposite the
shortest \(d-1\), a forbidden cycle.

## Private arms and common marks

Each port gives two marks by its degree and
2-connectivity. The [compulsory-edge observation](one_defect_fork.md#mandatory-edges-from-the-defect-side)
applies locally to every nonbare pruned arm, with a
slight change to the final contradiction. At the port
there is a leaf of the arm since the other arm also
meets that port. At the core end there are two outside
incidences in \(W\), either in the core or by using the
other arm when that site is a doubly marked leaf.
Swapping unequal end degrees would make the port
ordinary while preserving degree at least three at the
core end. This would leave only the opposite port
bivalent, impossible already within order \(|W|<N\).
Likewise the operation separating two successive blocks
while contracting the first leaf edge would give the
same contradiction. Thus the arms have both ends
compulsory and only bridge interfaces.

The [one-common-mark proof](one_defect_fork.md#one-common-mark-is-impossible)
now applies in \(W\). It needs the one-deletion
property, the two-contact bounds above, the same
crossing bound from \(b=2D+2\), and the smaller
comparisons on the two arms at one port. The latter
add at most three vertices, allowed by the order bound.

For two common marks the [crossed bounds](one_defect_fork.md#two-common-marks)
again give a single core edge. A bare side would have
both arms bare and the maximum terminal path could be
shortened by one by using the other exit from the
triangle. Thus all four arms are nonbare. By the same
bounds the minima agree within each side and the
surpluses are one or two. Each side minimum \(a\) is
therefore at least eight. The first paragraph of the
[four-arm phase comparison](one_defect_fork.md#four-nonbare-arms-are-impossible)
gives \(a=Q\) or \(Q+1\) for some dyadic \(Q\).
Indeed only one closing edge between sibling arms is
needed, with the same fusion and translated tests.
The two side minima sum to \(D\) by a trivial crossing.
Their sum is zero, one or two modulo eight, whereas
\(D=d-1\) is seven modulo eight.

## An interior separating pair

In the disjoint case the [arm-distance argument](arm_distance.md#at-the-single-bivalent-vertex)
applies in \(W\). It uses only the bound on order,
the two bivalent terminals with ordinary degrees
elsewhere, 2-connectivity, absence of dyadic cycles,
the margin equality and the compulsory arms proved
above. Thus the core is 2-connected with an interior
separating pair.

Here is also a shorter last step using the missing
predecessor. If there is no interior pair the
[weighted matching comparison](one_defect_fork.md#two-restrictions-in-the-other-cases)
gives both matching sums at most eight with one side
bare and the other nonbare. Remove the nonbare arms
and their common port, leaving a 2-connected remainder
\(R\) with possible bivalents just at the two exposed
sites \(i,j\) and the bare port \(t\), as in the
arm-distance proof. Write \(a_i\) for the arm minimum
at \(i\). One of \(D-a_i,D-a_j\) is at most five
since the matching consists of two crossings of lengths
at least \(D-a_i-1,D-a_j-1\). Say \(D-a_i\le5\).
Every \(i,t\) path in \(R\) has length at most
\(2(D-a_i)+2\le12\) using the long arm at \(i\).
By [the spare classification](spare.md) both pairs
\(i,t\) and \(j,t\) have a predecessor to the
corresponding maximum, contradicting the missing
predecessor in \(W\).

## Charging with two missing deficits

Use [gap transport](gap_transport.md) with
\(\lambda=1/2\), replacing the allowed deficit set by
\[
                    E=\mathbb Z_{\ge0}\setminus\{1,4\}.
\]
Explicitly charge a finite nonempty family \(L\) by
\[
 \widehat L=\tfrac12(\max L+\min\{j:j-L\subset E\}).
\]
Inclusion, translation and the opposite-family sum
inequality hold by exactly the same proof. The gap
and step estimates therefore apply unchanged with
these charges on both clean and unrestricted families,
using ordinary clean minima. Two consecutive lengths
at the top add at least one to the maximum. Three
consecutive lengths there add \(5/2\), since each
displacement from zero through four is ruled out.
The two extreme steps are distinct and their charged
values \(O\) sum to at most \(2(b-2D)=4\).

Each end gives at least zero. This follows for
intervals by [ordinary transport](core_budget.md#adding-the-estimates)
and monotonicity over ordinary maxima. For a rung
of length \(h\) the ordinary estimate is
\(\Sigma+h-2\), where \(\Sigma\) sums the two arm
surpluses. Thus it remains only to check the bare
unit triangle. There both clean maxima are one and
both unrestricted charges are at least three, so
\(O\ge0\).

## An active interval costs more than four

Use \(a,w\) as the input and \(v,w\) as the output.
Use \(l\) for the proper moving minimum and
\(B_0,P,M,T\) for the four maxima denoted by
\(B,P,M,N\) in [the active proof](fork_active.md#local-comparisons).
Here \(B_0\) is the proper moving maximum, \(P\) the
proper \(a,w\) maximum, \(M,T\) unrestricted from
\(a,v\) to \(w\), respectively. Use a hat on a
maximum to charge its path family.

The following facts in that proof are independent
of which deficits are missing.

* Unless all links are direct and \(T\le13\), we have
  \(M+T\ge2l+8,\ T+B_0\ge2l+7\) and
  \(\max(M,T+P)\ge2l+7\). In fact each possible
  failure there was reduced to the one-spare comparison.
* In the exceptional case of all direct links with
  \(T\le13\), apply the spare classification after
  stripping \(w\) if it is a leaf. A two-edge
  exterior path between \(a,w\) is impossible. The
  maxima \(M,T\) both have predecessors. Except in
  the triangle row they have both immediate predecessors.
* Always \(M,T\ge l+2\) and
  \(T+\min(B_0,P)\ge2l+3\) by
  [strict active transport](strict_active.md).

Let \(X,Y\) be the actual arm maxima at \(a,w\),
and write \(Z\) for the sum of their minima.
Thus \(X+Y-2Z=\Sigma-2\). In the output use
\(Z'\le Z+l\) and
\[
 \widehat U'_w\ge X+\widehat M,\quad
 \widehat U'_v\ge Y+\widehat T,\quad
 \widehat F'_v\ge X+\widehat B_0,\quad
 \widehat F'_w\ge\max(Y,X+P).
\]
The first case above gives \(O\ge\Sigma-2+7\)
by [charging the output](fork_active.md#charging-the-output)
with ordinary lengths. In the exceptional case
\(\Sigma\ge1\) since two bare arms would supply
the exterior two-edge path. Except in the triangle
row the charges at \(M,T\) gain \(5/2\) each.
Consequently
\[
   \Phi\ge\Sigma-2+3+5/2,\qquad
   \Psi-1\ge\Sigma-2+4+5-1 .
\]
Both exceed four.

In the triangle row there is one leaf edge to \(w\)
at the third site of the moving triangle. Thus
\[
 l=1,\quad \widehat B_0=3,\quad P=2,\quad
 \widehat M=\widehat T=4 .
\]
This gives \(\Phi\ge\Sigma+2\) and
\(\Psi-1\ge\Sigma+3\), sufficient unless
\(\Sigma\le2\).

With just one nonbare arm of minimum \(m\), we have
\(m\ge8\). If it is at \(w\), the output clean
minimum there is at most three via the other arm.
Thus \(Z'\le Z+1-(m-3)\), sufficient. If at \(a\),
both unrestricted charges are at least \(X+3\)
and both clean charges at least \(X+2\), while
\(Z'\le m+2,\ X\ge2m\). This also suffices.

It remains to take two nonbare arms of surplus one.
If \(Y\ge X+3\), use \(\min\widehat F'\ge X+3\)
with \(\widehat U'_v\ge Y+4\) to give \(\Phi\ge5\).
If \(X>Y\), use \(\min\widehat F'\ge X+2\)
with \(\widehat U'_w\ge X+4\) for the same bound.
In both cases \(\Psi-1\ge5\) already. Equal
minima are impossible by the
[surplus-one test](weighted_strict.md) with the
two-edge return. Thus only minima \(m,m+1\) and
maxima \(2m,2m+2\) could remain.

The triangle with its leaf supplies closing lengths
two and three. Let \(Q\) be the next dyadic strictly
above \(m\). At \(m=Q-1\) the maxima close with
offset two. Otherwise both arms supply \(Q\),
using the shorter arm's maximum at \(m=Q/2\)
and fusion in every other case. At \(m=Q-2\)
use \(m,Q\) and offset two. At \(m\le Q-3\)
the shifted test supplies \(Q-1\) or \(Q-2\)
on either arm since \(2m+4<2Q\). A \(Q-2\)
closes with the other \(Q\), and otherwise use
both \(Q-1\)'s. This excludes the triangle and
proves that a first active interval exceeds the
budget.

## Extreme rungs

A nonempty component at an extreme pair supplies
a rung of length at least fourteen, too much even
by the ordinary estimate. A unit edge with one
bare and one nonbare arm is also impossible by
[the rung comparison](fork_blocks.md#no-rung-at-a-mark-pair)
through its equation (3). Indeed the nonbare arm
has minimum \(m\ge2\) since its port is a leaf,
and \(\Sigma+2(m-2)=2m-1+\Sigma-3\ge11\).

With a bare terminal triangle \(s,x,y\), every
longest port path uses both \(x,y\) nonconsecutively.
If it missed one, routing through that site would
lengthen the path. Consecutive use permits shortening
by one. Thus the later corner has degree at least
four, since the path enters and leaves it away from
the triangle edges. Both corners cannot have degree
at least four since deleting \(s\) would leave only
\(t\) bivalent in a graph smaller than \(N\).
Hence every longest path starts at the cubic corner
and visits the higher-degree corner later.
