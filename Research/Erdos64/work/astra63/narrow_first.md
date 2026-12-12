# Before and through the first region of a narrow chain

Use the [core budget](core_budget.md) in a least narrow graph,
in the disjoint-mark case. Call a larger-mark end, a disjoint
interval between pairs, or an active overlap a region. Other
listed steps are rungs and the gaps consist of private rails.

**Theorem.** Each disjoint interval between pairs is the first
region from some two-mark end. Thus there are at most two such
intervals, at most one if either end has more than two marks,
and none if both do. No positive surplus assumption is used.

We obtain \(O\ge0\) after the first region from either end
when it has an outgoing pair in that direction. Otherwise the
first region is the opposite larger end, leaving no disjoint
interval to count.
For a larger-mark end this is the
[end estimate](overlap_run.md#composition-and-ends). Once
obtained, the bound persists through all steps and gaps by
the budget, giving \(I\ge0\) before each later region. Thus
an interval preceded by a region on each side contradicts
the [two-sided disjoint bound](narrow_interior.md).
We prove the remaining assertion for a two-mark end.

## Clean maxima before the first region

Use \(H_0=F_1+F_2-2Z\) as in the budget. Before the first
region we have either already obtained a nonnegative estimate
or
\[
                         I=-1,\qquad H_0\ge-4 .           \tag{1}
\]
For the calculation normalize all long lengths by subtracting
the current short sum, so \(H_0=F_1+F_2\) and
\(\Phi=\max U+\min F\).
The two initial arms have \(H_0\ge-2\) and \(I\ge-1\).
Suppose no nonnegative estimate occurs, meaning \(I<0\)
before each step and \(O<0\) after each rung. Thus these
values are all \(-1\). Before each step \(H_0\le-2\).
Each rung under consideration is a unit edge as long as
\(H_0\ge-4\), since a longer one has length at least six
by the [two-contact bound](unprotected_plus_two.md#six-edges-inside-a-two-contact-piece)
and gives \(O'\ge H_0+\text{length}\).
After a rung, \(I=O=\Phi=-1\) since each unrestricted
maximum is at least the opposite clean maximum plus one.
Also \(U_1+U_2\ge0\). Any moving rail has surplus zero,
by [private transport](paid_rails.md).

An empty gap leaves \(H_0\) unchanged and leads directly
to a region, since all pair resources at one pair are counted
as a single rung. Both rails moving give clean sum at least
\(U_1+U_2-2\ge-2\) after renormalization.
If just \(a\) moves and \(w\) stays, write \(l\ge1\) for
the moving minimum. As the moving maximum is \(2l-1\)
and the short sum increases by at most \(l\),
\[
\begin{aligned}
 F'_a&\ge F_a+l-1,& U'_a&\ge U_a+l-1,\\
 F'_w&=U'_w\ge U_w-l,& H'_0&\ge F_a+U_w-1\ge H_0-1 .
\end{aligned}                                                \tag{2}
\]
Here the new moving site inherits the name \(a\). The
stationary path is clean since its new mate is fresh and
the moving rail alone cannot return to the old prefix.

Consider a sequence of successive nonempty gaps with \(H'_0\le-3\),
starting after \(H_0=-2\). Each uses one moving rail. At
the preceding rung, (2) requires \(F_a+U_w\le-2\),
so \(U_a=h>U_w\) by \(\Phi=-1\).
Throughout such a sequence the same rail moves. Otherwise
the new mover was previously stationary and had \(U_a=F_a\)
before the rung. After it, \(h=\max(F_a,F_w+1)\).
The first choice contradicts \(U_a+U_w\ge0\), and the
second gives \(\Phi\le F_a+F_w+1\le-2\).

At the start of the sequence \(U_w=F_w\), since the two
clean lengths sum to \(-2\). Also \(F_w\ge F_a+1\).
Hence \(F_a=-h-1,\ F_w=h-1\), and \(h\ge1\)
by \(U_a+U_w\ge0\). If \(l\ge2\), (2) gives
\(\Phi'\ge\min(2l-3,2h-2)\ge0\). Thus the first move
is a single edge. Equality is necessary in the clean bounds
of (2), and the new data are
\[
                F_a=-h-1,\quad F_w=U_w=h-2,\quad U_a=h .
\]
The last equality uses \(I<0\). Another unit rung does
not change these four values.

If the second move is also a single edge, no further unit
rung can occur, by the square through the three consecutive
moving sites and \(w\). If instead its minimum \(l\ge2\),
(2) gives \(\Phi'\ge\min(2l-3,2h-3)\), forcing \(h=1\).
Thus the new moving clean maximum is at least \(l-3\ge-1\).
At any further unit rung, \(U_w\ge F_a+1\) then gives
clean sum at least \(2F_a\ge-2\) after another gap on the
same rail. So each such sequence has at most two moves.
Each move loses at most one by (2), proving (1) inductively.

## A bound at the active interval

For a disjoint first region, (1) suffices by the
[one-sided gain](narrow_interior.md). At **any** active
interval we prove
\[
               H_0\ge I-3\quad\Longrightarrow\quad O'\ge I+1 .
\]
This gives \(O'\ge0\) under (1). Use the
[overlap geometry](overlap_run.md#geometry-of-an-overlap)
with moving block \(G\) between \(a,z\) and stationary site
\(w\). Use \(D,B\) for the minimum and maximum moving
lengths in \(G\), \(P,Q\) for the proper maxima from \(a,z\)
to \(w\), and \(N\) for the unrestricted maximum from \(z\)
to \(w\). A proper path avoids the third port. The proof
uses the three pairwise sums of \(B,P,Q\), all at least
\(2D\) by [three port sums](three_port_sums.md).

Write \(\lambda=I\), assume \(H_0\ge\lambda-3\) and
suppose \(O'\le\lambda\). The [strict active gain](strict_active.md)
forces \(H_0=\lambda-3\), hence \(\Phi=\lambda\).
By [active transport](active_overlap.md#consequence-for-transport)
we have \(\Psi'\ge\Phi+2\), so \(\Phi'=\lambda\).
Set \(h=\max U\) at input, still normalized, and let
\(C=B\) if \(U_a=h\), \(C=Q\) otherwise. Put \(L=\min(B,P)\).
Before subtracting the increase in the short sum, the new
unrestricted maximum is at least \(h+C\), and also at
least \(F_w+N\). The new clean minimum is at least
\(F_a+L\). Thus
\[
     \lambda=\Phi'\ge h+F_a+C+L-2D\ge\lambda,\qquad
     \lambda\ge H_0+N+L-2D .
\]
Consequently \(F_a=\lambda-h=\min F,\ F_w=h-3,\ 2h\ge\lambda+3\), and
\[
                       C+L=2D,\qquad N\le C+3.           \tag{3}
\]
If \(U_a<h\) and \(P<B\), equality of the clean minimum
requires \(F_a+P\ge U_w=h\), since the moving clean
output costs at least \(F_a+B\) and the stationary one
can keep the old unrestricted path. In particular \(P\ge3\)
in that case. We now rule out (3).

### An equality involving the moving maximum

If \(B=D\), some internal bivalent of \(G\) has a nonedge
link to \(w\) by the [rigid-block argument](apex_width_one.md#rigid-parts)
and degree in the interval. Its maximum is at least six.
A two-fan at \(a\) to \(z\) and that site followed by
the long link gives \(N\ge D+1+6\). But \(P,Q\ge D\)
and (3) gives \(C=D\), impossible.

Suppose \(B>D\) and \(B+P=2D\). Here \(D\ge2\)
because \(P\ge2\). Each ordinary component off the three
ports meets all three. Indeed each meets both moving ends
by the overlap geometry, and one missing \(w\) would
give \(B\ge2D-1\).
In each component take the chain \(S\) of proper \(a,w\)
paths, as in the [moving-maximum proof](three_port_sums.md#the-inequalities-using-b).
Each approach from \(z\) into \(S\) ends at an internal
site \(v\), either directly or through a component off
\(S\) attached only at \(v\) apart from \(z\). For its
minimum \(m\), maximum \(T\), and the initial length \(l\)
to \(v\) on any \(a,w\) path through it in \(S\), we have
\[
          D\le l+m,\qquad B\ge l+T,\qquad
          T\ge2m-1,\qquad P\ge l+1 .
\]
Equality is necessary everywhere. In particular \(vw\)
is an edge, \(l=P-1\) and \(B-D=m-1\).
Since \(B>D\), the approaches are nonedge and their spread
is at least nine. Thus \(B-D\ge9\). This last conclusion
holds also when \(B>D,\ B+Q=2D\), by interchanging
\(a,z\). In that case \(C=Q\) in (3) would give
\(N\le Q+3<D+2\), contrary to the through-route from
\(z\) through \(a\) to \(w\).

Return to \(B+P=2D\) with \(C=B\). Take two internally
disjoint \(a,z\) paths in \(G\). Each reaches \(z\)
from its last site \(v_i\) on the corresponding \(S\) by
one of the approaches above. Its prefix stays on \(S\) by
the unique attachment of each component off \(S\), and has
length \(P-1\) since it can end with \(v_iw\). The two
sites are distinct. Using the first approach at its maximum,
go from \(z\) through \(v_1\) to \(a\) and then through
\(v_2\) to \(w\) on the second prefix. The approach interior
misses both prefixes. Thus \(N\ge B+P\), forcing \(P\le3\).

For \(P=2\) the two sites both see \(a,w\), a square.
For \(P=3\) write the prefixes \(a,y_i,v_i\).
One \(y_i\) misses \(w\), again by square exclusion.
It cannot have an approach to \(z\) since every approach
site sees \(w\). Hence it has degree at least three in
its \(S\). Every edge there lies on an \(a,w\) path of
length at most three. Such a path through \(y_i\) has to
start with \(ay_i\) and go next to a neighbor of \(w\).
There is just one possible such neighbor by square exclusion,
contradicting its degree.

### Equality between the stationary routes

Only \(U_a<h,\ C=Q,\ L=P<B,\ P+Q=2D\) remains. We have
\(P\ge3\) as noted after (3). A component meeting only
the two moving ends would yield a path from \(z\) to \(a\)
of length at least \(2D-1\), followed independently by a
proper \(a,w\) path of length \(P\). Thus
\(N-Q\ge2P-1>3\), impossible.

In each remaining three-contact component take the union \(S\)
of the proper \(z,w\) paths. We recall two equality consequences
of [the three-contact proof](three_port_sums.md#the-inequality-between-the-other-two-maxima)
with the moving ends exchanged. Every approach from \(a\)
to \(S\) ends at a site \(v\) seeing \(w\) directly. Also,
on a \(z,w\) path through \(v\) the prefix to \(v\) can be
made to cost \(Q-1\) without newly meeting any other approach
site or any approach interior.

Indeed equality in \(P+Q=2D\) forces equality in that
proof for every approach and path. In the case called
\(y\in J\) there, \(Q\) equals the distance from \(z\)
to \(v\) in \(S-w\) plus one, proving both statements
without any change of path. The three-contact case at
\(R^*\) gains two and is impossible. In the two-contact
case replace the initial part through \(R^*\) by its
maximum. Equality forces the remaining part through \(v\)
to have length \(t+1\), with at least \(t\) edges before
reaching \(v\), so \(vw\) is an edge and the modified
prefix costs \(Q-1\). The interior of this replacement
contains no other approach site since \(R^*\) was enlarged
by all off-chain branches there and has no contact to \(a\).
The replacement stays in \(S\) because those branches have
only one attachment in \(S\).

Take two internally disjoint \(z,a\) paths in \(G\). As
before, each has a prefix in \(S\) followed by a reversed
approach from \(a\), with distinct approach sites \(v_1,v_2\).
Both sites see \(w\), so at least one approach is nonedge
by square exclusion. Extend the first prefix provisionally
by \(v_1w\) to apply the preceding equality argument to
that prefix. After making its length \(Q-1\), continue
from \(v_1\) to \(a\) and then to \(v_2\) on the two
longest approaches, and finish with \(v_2w\). The approach
interiors are disjoint by their distinct attachments and the
modified prefix misses \(v_2\). This gives
\(N\ge Q-1+6+1+1>Q+3\), the final contradiction.

This proves \(O'\ge0\) through an active first region as
well, and hence the asserted count.
