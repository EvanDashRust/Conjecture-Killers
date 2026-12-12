# A lower bound on the remaining distance after a terminal arm

Let \(N\) be finite as in the [detour margin](detour_margin.md).
Let \(Z\) be a 2-connected dyadic-free simple graph of order
at most \(N\), with bivalent terminals \(s,t\) and degree
at least three elsewhere, with terminal distance \(d\) and
maximum simple terminal length \(2d+2\).

Suppose \(Z\) consists of a 2-connected graph \(R\) of order
at least four containing
\(t\) and two distinct sites \(a,b\ne t\), and two arms
from \(s\) to \(a,b\), respectively. Each arm meets \(R\)
only at its indicated end. They meet one another only at \(s\),
and each has degree one at both ends. A bare edge is allowed.
Write \(m_i,B_i\) for the minimum and maximum path lengths in
arm \(i\) and \(L_i\) for the longest simple \(i,t\) path in
\(R\), for \(i=a,b\).

**Claim.** For both arms,
\[
             L_i\ge14,\qquad d-m_i\ge6 .
\]
In fact \(B_i-2m_i\le2(d-m_i)-12\). The proof uses
[the three-terminal classification](spare.md) and does not
assume a stronger margin for proper subgraphs.

## The small remainder

Put \(x_i=d-m_i\), \(\theta_i=B_i-2m_i\), and let \(r_i\)
be the distance from \(i\) to \(t\) in \(R\). Each nonbare
arm has \(\theta_i\ge0\), by the usual
[block count](critical_general.md#private-pieces) using
the two-edge margin on each nonbridge block. The arm with
its end edge added is 2-connected by 2-connectivity of \(Z\).
A bare edge has \(\theta_i=-1\).
Every choice of one arm path and one corresponding path in
\(R\) is physical. Thus
\[
       x_i\le r_i,\qquad
       L_i\le 2x_i+2-\theta_i .
\]

Suppose some \(L_i\le13\). The three possible bivalents
of \(R\) are \(a,b,t\), so \(R\) is one of the four
graphs on seven or eight vertices in the classification.
Both \(r_i\le3\). Neither arm is bare, since \(d\ge7\)
by [spread nine](disjoint_core.md#a-strict-spread-threshold).
Write \(F=|R|-1\), \(r=\operatorname{dist}_R(a,b)\).
Then \(L_a=L_b=F\), and **all offsets in \([r,F]\)**
are available for closing a pair of arm lengths into a
simple cycle. We have
\[
     \lceil(F-2)/2\rceil\le x_i\le r_i,\qquad
                     2m_i\le B_i\le 2d+2-F .
\]

Let \(M=\max(m_a,m_b)\). The five-graph table gives
the following facts.

* If \(F=6\), at least one \(r_i=2\), so \(M=d-2\).
  The minima are \(M,M\) or \(M,M-1\), and the maxima
  are at most \(2M\). If \(r=3\), both minima are
  \(M\) and both maxima are \(2M\).
* If \(F=7\), both \(r_i=x_i=3\), so \(r=2\) and the
  minima are \(M=d-3\). The maxima are at most \(2M+1\).

Every arm has spread at least nine and \(B_i\le2M+1\),
so \(M\ge7\) and the smaller minimum is at least six.

## The scale choice

Each arm supplies a dyadic length by identifying its ends,
which produces neither loop nor duplicate edge by distance.
Only the merger can be bivalent. It also supplies a length
one or two below a dyadic, and a length three to six below
a dyadic. In fact trim its two leaves, then use two edges
to link its new ends to distinct ports of a fresh triangle,
or to the two ports at distance three of
[Seven A](critical_one_disjoint.md#two-private-pieces).
At most one bivalent vertex remains. The comparisons use
at most seven vertices in addition to the arm interior.
The other arm interior alone has more than seven vertices
by its maximum length, so these graphs are smaller than
\(N\). The forced dyadic in a fusion opens between the
ends, and in the other tests it must use both joins.
Their lengths restore the two trimmed edges, giving the
stated offsets.

Let \(P\) be the first dyadic strictly greater than \(M\).
In particular \(P/2\le M\).

1. For \(P-M=1\), use the two minima and offset two
   or three to reach \(2P\) if \(r=2\). If \(r=3\)
   use both maxima and offset four to reach \(4P\).
2. For \(P-M=2,3\) and \(r=3\), use both minima and
   offset four or six. For \(r=2\) the shifted tests
   with offsets one or two force \(P-1\) or \(P-2\)
   on both arms, since \(M>P/2\) and \(2M+3<2P\).
   Combine them with the sum of the offsets to reach \(2P\).
3. For \(P-M\ge4\), take an arm of minimum \(M\).
   If \(M>P/2\) fusion forces length \(P\). At \(M=P/2\)
   its maximum is \(P\) or \(P+1\). In the latter case
   \(F=7\), both minima are \(M\) and \(r=2\). Then use
   the shifted tests with offsets one and two on both arms
   just as in the preceding case. Otherwise use the available
   \(P\) and the test with offsets three through six on the
   other arm. Its comparison length lies strictly between
   \(P/2\) and \(2P\), since \(M-1+3>P/2\) and
   \(2M+7<2P\). The necessary closing offset is available,
   again giving \(2P\).

Each cycle uses one path in each of the private arms and
one in \(R\). This proves the claim.

## At the single bivalent vertex

Take \(Z=G-z\) in the [equality case](one_defect_fork.md).
When the pruned mark sets are disjoint, remove \(s\) and
the interiors of its two arms. The remaining \(R\) contains
the core and the two arms to \(t\). It is 2-connected.
After deletion of a core vertex, every surviving component
of the core sees a surviving mark on the right, hence \(t\).
A portion of an arm whose core end was deleted stays joined
to \(t\) by 2-connectivity of the arm completed by its end
edge. After any internal deletion in an arm both ends remain
connected via the other arm and the core. Deleting \(t\)
leaves both arms attached to the connected core. The core
alone has at least four sites, and the two removed arms
have compulsory end edges by the
[mandatory-edge argument](one_defect_fork.md#mandatory-edges-from-the-defect-side).
The same applies from the other side.

In particular **there must be an interior separating pair**.
Otherwise [the four-mark comparison](one_defect_fork.md#two-restrictions-in-the-other-cases)
leaves one bare side, say the right, and matching sums of
proper crossing minima at most eight. Every crossing from
\(i\) to a right mark has length at least
\(d-m_i-1\ge5\). This makes both sums at least ten,
a contradiction. Also the core is 2-connected. If it had
a cutvertex, [fixed chart selection](fixed_chart.md)
in the cutvertex case would leave no interior separating
pair, since there are just two marks per side.
