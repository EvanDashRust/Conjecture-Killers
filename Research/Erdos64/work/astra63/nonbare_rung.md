# No extreme rung with two nonbare arms at the two-edge margin

Use the [ordinary rung setting](ordinary_rungs.md) with
terminal extremes \(d,b=2d+2\) and order at most the
one-defect minimum \(N\). All terminal lengths below \(b\)
are allowed. Use the [predecessor theorem](predecessor.md)
only on smaller pieces. As before the pruned core is
2-connected with two disjoint mark pairs.

**Theorem.** A unit rung at the extreme pair cannot have
both its terminal arms nonbare. Thus by the
[ordinary mixed and long rung bounds](rung_two_gaps.md#long-rungs-and-mixed-arms)
and the [terminal triangle reduction](ordinary_triangle.md),
the approach to the first interval from either end is either
two raw arms or a bare triangle followed by one private gap.

Use the [ordinary budget](core_budget.md) and the notation
\(f_i,F_i,U_i,Z,H_0,\Phi,\Psi,I,O\) there. An interval
means an active or disjoint step. At least one interval
exists by the [all-rung exclusion](ordinary_rungs.md).

## The only possible phase

Suppose a unit rung joins the two marks at \(s\), both
with nonbare arms. First bound the ordinary estimate
\(I_R\) coming from \(t\) just before this rung.
We have \(I_R\ge2\).

* If the opposite end also has a nonbare rung, the two
  terminal pieces there have surplus sum at least two.
  The approach from \(s\) gives at least one arriving
  there. Thus the [common bound](ordinary_rungs.md#a-common-bound-at-either-kind-of-end)
  implies that a surplus sum of two would require minima
  differing by at most two, impossible by Test 1 there.
  Hence the opposite rung gives \(O\ge2\).
* Otherwise use the [ordinary first-interval estimates](ordinary_triangle.md#ordinary-positive-estimates)
  from \(t\). An estimate below two is possible only for
  the exceptional hexagon or seven-site active prefix,
  each giving [at least two before any subsequent rung](ordinary_triangle.md#leaving-either-weak-prefix).

Write \(m\le n\) for the arm minima at \(s\) with
surpluses \(\sigma,\tau\). The same common bound, from
the two clean closures, gives
\[
           2\le I_R\le5-\sigma-\tau-2(n-m-1)_+ .         \tag{1}
\]
Again Test 1 excludes both surpluses one. Therefore
\(I_R=2,\ \{\sigma,\tau\}=\{1,2\},\ n-m\le1\).

Put \(P\) equal to the first dyadic strictly above \(m\).
Suppose \(n=P\), so \(m=P-1\). The two maxima sum
to \(4P-1\), closing with the rung. Thus \(n<P\).

Let \(u\) be the minimum of the surplus-one arm, \(v\)
that of the surplus-two arm. If \(P/2<u<P\), the
surplus-one arm offers \(P,P+1\) by the same argument
as in [Test 1](ordinary_rungs.md#comparisons-with-two-nonbare-pieces).
Indeed fusion forces \(P\). At \(u=P/2+1\) the
predecessor is \(P+1\), and for \(u>P/2+1\) delete
one leaf and fuse to force it. On the other arm \(v=P-1\)
itself works, and for \(v\le P-2\) the shifted test gives
\(P-1\) or \(P-2\) since \(2v+3<2P\). These close with
the rung to \(2P\).

Thus \(u=P/2\). Its maximum and predecessor are \(P,P-1\).
If \(v=P/2+1\), fusion gives \(P\) there since
\(2v+1<2P\), closing with \(P-1\). We have proved
\[
                 m=n=P/2 .
\]
Name the mark on the surplus-one arm \(x\), and the other
\(y\). The maxima are \(P,P+1\), respectively. The second
arm lacks \(P-1,P\), since either closes with a length
on the first. Thus the shifted test gives \(P-2\) on it.
In particular there is **no alternate two-edge route**
between \(x,y\) in the rest of the graph, by using
\(P,P-2\) and that route.

## A compulsory move at the smaller maximum

Retain the core and the two arms from \(t\), including
the rung \(xy\), and call the result \(R\). It is
2-connected by the [one-deletion argument](arm_distance.md#at-the-single-bivalent-vertex).
Apart from \(x,y,t\) all degrees are at least three
there. Put \(r=d-m\). We claim
\[
                            r\ge6.                      \tag{2}
\]
In fact the maximum \(x,t\) length in \(R\) is at most
\(b-P=2r+2\) by prepending the first arm's maximum.
If \(r\le5\), the [one-spare theorem](spare.md) at \(x,t\)
with possible spare \(y\) forces all three bivalent. Since
\(x,y\) are adjacent only the triangle row is possible.
Yet the core already contains the four distinct marks.

Continue to measure ordinary data from \(t\) up to \(x,y\)
**excluding** \(xy\). Equality in (1) requires \(Z_R=2r\)
since the bound used \(f_i\ge r\) at both marks and
subtracts \(2Z_R\). Thus \(f_x=f_y=r\).
The direct closures and the rung give
\[
 U_x\le2r+2,\qquad U_y\le2r+1,\qquad
                F_x\le2r,\qquad F_y\le2r+1 .             \tag{3}
\]
If \(x\) had degree at least three in \(R\), apply the
[two-edge margin](detour_margin.md) to \(R\) with terminals
\(y,t\). Their distance in \(R\) is \(r\), since both
clean minima are \(r\) and any visit to the other mark costs
another edge. Their maximum is at most
\(\max(U_y,1+F_x)\le2r+1\), impossible. Hence \(x\) has
just one neighbor in \(R\) besides \(y\).

There must be a private move at \(x\) on the gap from
the terminal rung to the next listed step. Otherwise that
site would have at least two further incidences. In a
disjoint step use the two charts. In an active step use
the moving block or the stationary link and an incidence
toward the remaining side. At another rung use its first
edge and an incidence toward the remaining side. Here \(x\)
is not an opposite mark, and the open side toward \(t\)
meets both sites of its boundary pair by 2-connectivity
of the ordering graph.

Every move on this gap is bare. To prove this, look
from \(t\) just before this gap, after the last step
of that approach. If \(O\ge2\), the
[rail estimate](paid_rails.md) rules out any positive
rail surplus since \(I_R=2\) at the tested rung. This
leaves only the two weak prefixes of
[the triangle reduction](ordinary_triangle.md), because
they give at least two once any further step has been
taken. Their \(O\)'s are zero and one, so the total gap
surplus is at most two. Each nonbare rail would have
minimum at least eight by spread nine. If just one
is nonbare, the other site can be reached cleanly in
at most four edges (at most three before the gap and
one afterward), contrary to (2). If both are nonbare
only the exceptional hexagon can precede the gap.
Both unrestricted maxima seven then extend cleanly,
giving \(H_0\ge2\) and \(I_R\ge3\), also impossible.

## The first interval seen from the rung

There is no further rung at the end of this bare gap.
A unit rung after one move would give an alternate
two-edge route between \(x,y\), already excluded.
After both moves it would close a square through \(xy\).
The incoming data from \(s\) in order of the rails of
\(x,y\) are
\[
\begin{array}{c|c|c|c|c}
  & f & F & U & H_0\\ \hline
 \text{only }x\text{ moves}
     &(m+1,m)&(P+1,P+1)&(P+3,P+1)&0\\
 \text{both move}
     &(m+1,m+1)&(P+3,P+2)&(P+3,P+2)&1
\end{array}
\]
by the two arms and the unit rung. Thus a long rung
would give \(O\ge14\), contrary to the budget.

Let \(E\) be the ensuing interval. The left incoming
\(I_L\) at \(E\) is two in both rows. A disjoint step
gives \(O'_L\ge3\) by the
[one-unit gain](narrow_interior.md), which uses just the
ordinary local interval and two-contact bounds. An active
step gives at least three by [strict active transport](strict_active.md).
In the first row an active step would in fact gain seven
over \(H_0\) by the [exterior two-edge path](fork_active.md#charging-the-output),
using the move and \(xy\). This is impossible against
even \(I\ge-1\) on the right.

From \(t\) the output of \(E\) satisfies \(O'_R\le2\)
by joining with \(I_L=2\). Likewise the incoming right
\(I\) at \(E\) is at most one by joining with \(O'_L\ge3\).
It follows that the opposite end cannot be a nonbare
rung, and one of two cases holds.

## If the two first intervals coincide

The right approach is two raw arms or a bare triangle
and its initial gap by the [terminal reduction](ordinary_triangle.md).
Since \(O'_R\le2\), the following list suffices.

* Two bare raw arms give at most three in each clean
  minimum at the output, by the [bare chart](bare_ordinary_chart.md)
  at a disjoint step. An active step would gain seven.
* A bare triangle followed only by bare moves gives
  the exceptional hexagon or the seven-site active prefix,
  again with both clean minima at most three. This
  follows from the [one-move](one_move_chart.md) and
  [two-move](two_moves_ordinary.md) charts, and from
  [the active calculation](ordinary_triangle.md#a-weak-active-step-after-two-bare-moves).
  In that calculation the same dichotomy holds at \(O\le2\),
  since its large-gain alternative gives at least five.
* With any nonbare piece even the preliminary reduction
  of the [nonbare approach bound](nonbare_interval.md#two-nonbare-pieces)
  leaves only \(f=(q,q),\ U=(2q+3,2q+3)\) for some \(q\).

The first two cases give clean lengths at most four
after the remaining bare gap to \(x,y\), contradicting
(2). In the last case if only the \(x\)-rail moves then
the final clean minima are \(q+1,q\), contradicting
equality. Indeed neither unrestricted minimum can beat
the equal clean minima. If both move then \(r=q+1\) and
the unrestricted route to the \(x\)-rail extends cleanly,
giving \(F_x\ge2q+4>2r\) contrary to (3).

## If the two first intervals differ

The right approach to \(E\) has \(I\le1\). It must consist
of one weak prefix (the exceptional hexagon or seven-site
active prefix) followed by an empty gap or bare moves.
Indeed a further step or a nonbare move gives at least
two by [persistence](ordinary_triangle.md#leaving-either-weak-prefix).
All clean minima on this right approach are at most four.

If \(E\) is active both left rails moved. The stationary
site of \(E\) is still reachable from \(t\) by a short
approach of length at most four, and one more edge reaches
its successor at \(x,y\) cleanly. Thus \(r\le5\), impossible.

Let \(E\) be disjoint and let \(A,G\) denote the least
proper minimum and greatest unrestricted maximum matching
sums. Use \(Z_L,H_L\) and \(Z_R,H_R\) for the two inputs
to \(E\), with \(H=H_0\). By the
[matching join](rung_two_gaps.md#joining-and-the-shared-step-cases)
keeping the short slack, and [small matching](small_matching.md),
\[
 \begin{gathered}
  e=Z_L+Z_R+A-2d\ge0,\qquad
  G-2A+2e\le4-H_L-H_R,\qquad G-2A\ge\max(4,A).
 \end{gathered}                                           \tag{4}
\]
In particular \(H_L+H_R\le0\); at equality the two
small matching graphs have \(A\le3,\ G\le10\).

For the seven-site prefix \(H_R\ge0,\ Z_R\le7\).
Thus \(H_L=0\), so \(Z_L=P+1\) by the table. But
\(A\ge2d-Z_L-Z_R\ge2r-8\ge4\), impossible.

For the hexagon let \(j=0,1,2\) be the number of bare
moves on the right gap. Then \(Z_R\le6+j,\ H_R\ge j-2\).
The right prefix offers every inter-site length from
\(2+j\) to \(7+j\). Hence every route in \(E\) joining
its right inputs has length at least \(7-j\) by octagon
exclusion. Both [complementary traversals](chart_ports.md)
contain such a route and at least one more edge, so
\(G\ge16-2j\).

If \(H_L=1\), (4) gives \(A\le5-j\) and
\(G\le3(5-j)\), contradicting the last bound.
Let \(H_L=0\), so \(Z_L=P+1\).

* With two moves the clean sums have nonnegative total,
  forcing \(G\le10\) instead of \(G\ge12\).
* With one move (4) gives \(A\le5\), \(G\ge14\) and
  \(G-2A+2e\le5\). Thus \(A=5,\ e=0\).
  Here \(Z_R=7\) exactly. The hexagon has ordinary
  unrestricted minima three at both exits, so moving
  one adds one to that sum. But then
  \(0=e=P+1+7+5-2d=13-2r\), impossible.
* With no move use just the two-edge return in the
  hexagon, treating its middle site as terminal, as in
  the [bare chart comparison](ordinary_triangle.md#leaving-either-weak-prefix).
  The resulting ordinary output through \(E\) is at most
  the actual \(O'_R\le2\). Indeed from the real terminal
  one may replace each initial edge by a clean five-edge
  approach in the long estimates and a three-edge one
  in the short estimates. The [ordinary bare chart](bare_ordinary_chart.md)
  now gives both temporary clean minima at most three.
  Restoring the real approach adds at most two. Since the
  \(y\)-rail stays put in the final left gap, \(r\le5\),
  a last contradiction.

This proves the theorem.
