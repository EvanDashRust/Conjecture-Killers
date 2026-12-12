# A larger end cannot be the sole region

Use the [smallest critical graph](smallest_critical.md) in the
disjoint-mark case. Fix a maximal chain and the
[list of steps](core_budget.md#the-steps-and-the-numbers).

**Theorem.** If the chain has only one region, it is between
two pairs. In particular a chain with a larger end has exactly
two regions by the [central bound](critical_center.md#consequence-for-all-regions).

Suppose the sole region is the left end, with terminal \(s\)
and at least three marks \(L\). Write \(X\) for its exit
pair. The right terminal \(t\) has two marks \(R\), forming
the rightmost pair. We have \(R\ne X\) since there is an
[interior separator](critical_chart.md) and \(R\) is comparable
with every pair. From \(R\) to \(X\) we have private rail
gaps and rungs only, starting with a rung at \(R\).
Write \(d\ge8\) for the terminal distance, so the maximum
is \(2d+1\).

At \(X\) keep on the left only the components of the core
off \(X\) with left marks, their incidences into \(X\), and
the left arms. Both sites of \(X\) have degree at least two
in this piece. Indeed a marked exit has its arm and a neighbor
in a component with a further mark, by core 2-connectivity.
At an unmarked exit with only one such neighbor, replacing
the exit by that neighbor would give an earlier separating
pair. Every path reaching the exit first from the left must
use that neighbor, and the open left side strictly decreases
since it loses the neighbor.

## Truncation at a unit rung

At a unit rung \(ij\) consider clean lengths \(f_i,F_i\)
from \(t\) on the right, avoiding \(j\). Suppose the left
part without the rung gives at least one incidence at \(i\)
and two at \(j\). Then
\[
                              F_i<2f_i .                    \tag{1}
\]
Indeed retain the left part and the rung with new terminals
\(s,i\). The retained graph is connected since every part
reaches the pair or \(s\) and there is access from \(s\)
to the pair. All degrees suffice, and \(t\) is omitted.
Any new terminal path can be extended at \(i\) by a clean
path of length \(f_i\), or separately by one of length
\(F_i\). Thus the new minimum is at least \(d-f_i\)
and maximum at most \(2d+1-F_i\). This proves (1) by
minimality.

In particular, if \(F_i\ge2f_i\) at **both** sites of a
unit rung, it cannot be at \(X\), and both rails must move
before or upon reaching the next rung or \(X\), whichever
comes first. Indeed a stationary site there has at least
two incidences to the left of the present rung, supplied
by the next rung and a further left incidence, or by the
left end at \(X\). Each site has at least one incidence
toward \(s\) without its own rung, by access avoiding
its mate.

## Right prefixes

The larger end gives \(O\ge1\) by the
[strict end estimates](critical_chain.md#obtaining-a-positive-estimate).
Thus every right \(O\) after a rung and \(I\) after a gap
is at most one by transport and joining. The first rung
must be a unit edge and
\[
                         \Sigma\le2 ,
\]
where \(\Sigma\) sums all right-arm and moving-rail
surpluses. Indeed the first rung of length \(h\) gives
at least \(h-2\) plus the arm surpluses and gaps add
their rail surpluses. Every nonbare arm or rail has
surplus at least one and minimum at least eight by
the [nine-edge spread](disjoint_core.md#a-strict-spread-threshold).

All rungs are unit edges. As in the
[rung count](critical_rungs.md#the-budget-and-the-rungs),
up to a first long rung there are at most two gaps with
nonbare rails, at most three bare gaps between unit rungs
and at most one more bare gap to the long rung. Between
unit rungs a bare gap gives a triangle and two such
successive gaps give a square. Starting at \(H_0\ge-2\),
only a single bare move can lose one and two moves reset
the lower bound to at least minus two, since \(O\ge-1\).
Thus \(H_0\ge-6\) would hold at a long rung, impossible
since \(h\ge11\) gives \(O\ge H_0+h\).

At \(X\) let \(c_i,C_i,V_i\) be the right minimum and
maximum clean lengths and the unrestricted maximum. Set
\(\rho_i=C_i-2c_i\). We claim that either

* \(c_1=c_2\) and both \(\rho_i\ge0\), or
* the right side is a bare terminal triangle with one gap
  from \(R\) to \(X\).

To prove this, first consider any unit rung with both
clean maxima at least twice their respective minima
\(m_i\) and no surplus available for subsequent rails.
Both rails must move by (1), hence by bare edges. A next
rung gives a square, so the new pair is \(X\).
Using the old clean path to either end, optionally
crossing the rung, gives
\[
             c_i\le m_i+1,\qquad
             C_i\ge\max(2m_i+1,2m_j+2).
\]
If \(m_i>m_j\), then \(\rho_i\ge-1,\rho_j\ge2\),
contrary to \(\sum\rho_i=H_0\le I-1\le0\). Thus the
minima agree and these same bounds force the first
alternative. This applies directly if both right arms
are nonbare.

Mixed right arms are impossible by the
[balance test](critical_rungs.md#balance-at-either-end)
at \(R\), since the clean minima differ by at least
seven, each maximum is at least twice its minimum minus
one, and a gap must follow. So let both right arms be
bare. If the first gap moves both rails by nonbare pieces,
each has surplus one. At its output, a rail of minimum
\(m\) gives clean lengths \(1+m,2+2m\) by using the
rung on the longer approach. If the gap ends at a
second rung the preceding two-move argument applies.
Otherwise we have the second alternative.

If a second rung occurs otherwise, the first gap must
use exactly one nonbare rail. A bare gap would close a
square with the terminal triangle or with the first
rung. The longer clean minimum at the second rung is
\(1+m\ge9\) with maximum at least \(1+2m\), the
other minimum one or two with maximum at least twice
its minimum minus one. The balance test now forces
this second rung to be at \(X\). But if the short
rail stays, its site has clean lengths one and two.
If it moves, the long rail gives \(1+m,2+2m\) or
better by crossing the first rung on the long approach.
Either violates (1) at \(X\).

This proves the claim. In the second alternative the
following are the exact data for the final gap.
When both rails move, with minimum \(m_i\) and surplus
\(\lambda_i\) on each,
\[
                    c_i=1+m_i,\qquad \rho_i=\lambda_i-1 .
\]
When only rail \(i\) moves,
\[
 \begin{aligned}
       c_i&=1+m_i,&\rho_i&=\lambda_i-2,&V_i&=C_i+1,\\
       c_j&=1,&\rho_j&=0 .
 \end{aligned}                                               \tag{2}
\]
These follow by the clean approaches around the triangle.
Crossing the unit rung to reach a moving rail is clean
exactly when the other rail moves too. In particular
\(\sum\rho_i\ge-2\), with equality only for bare moves.

## No shared mark at the larger end

First assume \(X\cap L=\varnothing\). Use the
[first-interval charts](weighted_first.md#the-two-unrestricted-paths)
for two left marks with minima \(a_i\) and surpluses
\(\sigma_i\). For every crossing from a selected mark
\(i\) to exit \(j\), even through the other exit, its
length \(h\) satisfies
\[
         z_{ij}\le h\le2z_{ij}+2-\sigma_i-\rho_j,
               \qquad z_{ij}=d-a_i-c_j .                  \tag{3}
\]
This uses the private arm at \(i\) and clean approaches
at \(j\). If both \(\rho_j\ge0\), the
[weighted four-port calculation](weighted_chart.md)
forces two bare left marks joined by a two-edge path,
a square through \(s\).

Otherwise some \(c_j\le2\) by the right list. We claim
both selected arms are nonbare. For matching sums \(p,q\)
of the proper minima, label so the charts omit the two
entries of \(p\). As in that calculation, (3) gives
\[
 \max(p,q)\le p+2q-2\min(p,q)
                    \le4-\sum\sigma_i-\sum\rho_j\le6 .
\]
A bare mark paired with the short exit already costs at
least \(d-3\ge5\). Its matching sum is at least six,
forcing both arms bare and \(\sum\rho_j=-2\). Then both
exits have short lengths at most two, giving matching
sums at least ten, impossible.

If both \(\rho_j\ge-1\), use (3) with nonnegative
weights \(\sigma_i-1,\rho_j+1\). The same fixed-quartet
calculation forces equal left minima and original
surpluses one, with a two-edge route between the marks.
This contradicts the [surplus-one sibling test](weighted_strict.md).

Only one bare move from the terminal triangle remains.
Write \(x\) for the moved exit, \(w\) for the stationary
one. The right side supplies an exterior two-edge
\(x,w\) path. For a selected mark \(i\) put
\(z_i=d-2-a_i\). Crossings to \(x,w\) respectively
cost at least \(z_i,z_i+1\), and to either cost at most
\(2z_i+3\) by (3). Label the marks \(i,j\) so the
orders are \(x,j,w,i\) and \(w,i,x,j\). Each traversal
costs at least four since its part between the exits
costs at least three by the exterior path. Thus both
\(z\)'s are positive. Adding the three channel minima
within each traversal gives
\[
                   2z_j\le z_i+1,\qquad
                   2z_i\le z_j+2 .
\]
Both \(z\)'s equal one. The first traversal is
\(x,j,u,w,v,i\), of length five. If \(ix\) is
present, the six-cycle gives length-five crossings
from both marks to \(x\). Thus (3) forces both
\(\sigma=1\), again contradicting the sibling test
via \(x\). Otherwise the second traversal must be
\(w,v,i,y,x,j\), since its lengths are at least
two, two and one and the two-edge route to \(i\)
is unique. We have \(y\ne u\) by the square
\(u,w,v,i,u\) that would result. But then
\(j,u,w,v,i,y,x\) exceeds the crossing bound.

## Both exits marked

Now suppose both exits are in \(L\). Each must have
moved from \(R\) by disjointness of marks, so
\(\rho_i\ge-1\) for both. A further left mark gives
an exit-to-exit path in the core on the left of length
\(h\ge2\). For either ordering \(i,j\), use the long
arm at \(i\), this path and the clean right maximum
at \(j\), against \(d\le a_i+c_i\). Thus
\[
                  h+\sigma_i+\rho_j\le2+2(c_i-c_j).
\]
The two \(c\)'s must agree. If both \(\rho\)'s are
nonnegative then \(h=2\) and both left arms are bare,
giving a square. Otherwise the common \(c\) is two
by the right list. Thus \(a_i\ge6\) and both left
arms are nonbare, forcing \(h=2\) and both surpluses
one. The same comparison against \(d\le a_j+c_j\)
forces \(a_i=a_j\), again impossible by the sibling
test.

## One shared mark

Write \(X=\{a,w\}\) with only \(a\) in \(L\). Use the
[shared-exit block construction](weighted_shared_end.md#the-two-paths-through-the-block).
Write \(c\) for the unique left core neighbor of \(a\).
In the left core piece with \(w\) removed, take any
outermost marked block rooted toward \(a\), with junction
\(u\ne a\), mark \(i\ne u\), and contact site \(v\ne u\).
This contact leads to \(w\) by an edge or an unmarked
two-contact piece. Write its minimum and maximum as
\(q,Q=2q-1+\lambda\), where \(\lambda\ge1\) unless
it is an edge. Write \(r\) for the block distance
between \(i,v\).

Take the two routes back to \(a\) through the block in
orders \(v,i,u\) and \(i,v,u\), allowing \(i=v\).
As there they exist by two-fans or the bridge case.
Use the same continuation from \(u\) to \(a\). Write
their lengths as \(r+2+e_1,r+2+e_2\), with \(e_j\ge0\).
In particular
\[
                 r\le 2+e_1+e_2                         \tag{4}
\]
by using the parts from \(i,v\) to \(u\), respectively.
If \(u\ne c\), both \(e_j\ge1\).

Set
\[
 \Delta=c_a-c_w,\quad \eta=V_a-2c_a,\quad
 \theta_a=a_a+c_a-d,\quad
 \theta_i=a_i+q+r+c_w-d .
\]
Both \(\theta\)'s are nonnegative by the actual short
paths. Use the long arm at \(a\), the first route in
reverse, the longest contact and \(C_w\). Separately
use the long arm at \(i\), the second route to \(a\)
and \(V_a\), allowed since this route avoids \(w\).
The two terminal upper bounds give
\[
 Q+r+e_1+\sigma_a+\rho_w+2\theta_a
 \ \le\ 2\Delta\ \le\
 2q+r-e_2-\sigma_i-\eta-2\theta_i .                       \tag{5}
\]
In particular
\[
 e_1+e_2+\sigma_a+\sigma_i+\lambda+
                 2\theta_a+2\theta_i\le1-\rho_w-\eta .     \tag{6}
\]

Since \(a\notin R\), its rail has moved. We have
\(\rho_w\ge-1\), since a single mover must be \(a\).
Thus (5) forces \(\Delta\ge0\), and equality would
require \(\rho_w=-1,\sigma_a=0\). Then \(c_a=c_w=2\),
impossible by distance. So \(\Delta>0\).

For just one bare move, \(c_a=2,c_w=1,\rho_w=0\)
and \(\sigma_a\ge1\). Hence (5) forces
\(Q=1,r=e_1=0\). In particular every such \(i\)
sees \(w\) and \(c=u\).

In every other remaining case the moving rail to \(a\)
is nonbare and \(\eta\ge0\) by the right list and (2).
If \(\rho_w=-1\), then \(c_w=2,c_a\ge9\).
An edge contact would give \(r\le4\) by (4),(6),
and \(2\Delta\le6\) by (5), impossible. Thus
\(\lambda\ge1\) in this case. Whether \(\rho_w=-1\)
or \(\rho_w\ge0\), (6) now implies
\[
      e_1+e_2+\sigma_a+\sigma_i\le1,\qquad
                  \theta_a=\theta_i=0 .
\]
In particular \(u=c\). If \(a\)'s arm is nonbare,
then \(\sigma_i=e_1=e_2=0\). Thus \(i\) has a bare
arm and sees \(c\). If \(a\)'s arm is bare, (5) gives
\[
 a_i=a_a+\Delta-q-r
       \le 1-\tfrac12(r+e_2+\sigma_i+\eta).
\]
Again \(i\) has a bare arm, and \(r=e_2=0\) gives
the edge to \(c\).

In all cases every outermost marked block has junction
\(c\). As in the [shared-exit equality proof](weighted_shared_end.md#why-equality-cannot-survive),
all other marks besides \(a\) must then occur off \(c\)
in these blocks. Indeed every marked block is ancestral
to an outermost one or itself outermost, and \(ac\) is
the initial bridge. If \(c\) itself were marked its core
degree two would leave only one forward edge, necessarily
a bridge to the sole other mark. That mark would block
all routes from \(L-a\) to \(w\) avoiding \(a\), giving
an earlier separating pair with \(a\).

There are at least two of these marks \(i\). With one
bare move both see \(c,w\), a square. In all other
cases both see \(c,s\), again a square. This finishes
the proof.
