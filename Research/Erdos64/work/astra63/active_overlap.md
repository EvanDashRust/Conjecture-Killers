# Two extra edges through the stationary site

Use the [three-port lemma](three_port_sums.md) in a physical
overlap with input \(\{a,w\}\), output \(\{z,w\}\).
Work in the least narrow class of that lemma. Suppose
\(a,z\) belong to a 2-connected subgraph avoiding
\(w\) and a site of this subgraph other than \(a,z\)
has a link to \(w\) with no internal site in the subgraph.
Omit edges \(aw,zw\). Require the ordinary components off
the three ports to retain all degrees, at least three, and
have no other exterior contacts. Use only edges of the region.

Write \(B,P,Q\) for maximum proper lengths on \(az,aw,zw\)
respectively, and \(D\) for the proper minimum on \(az\).
Proper means avoiding the third port. Write \(M,N\) for
the unrestricted maxima on \(aw,zw\). Then
\[
                      M+Q\ge2D+2,\qquad N+P\ge2D+2 .
\]

## Keeping the actual route through the moving endpoint

A two-fan from \(z\) to \(a\) and the site of the link
gives a simple \(a,z,w\) route, so \(M\ge D+2\).
The other bound is symmetric. Suppose \(M+Q\le2D+1\).
If \(D=1\) this is already impossible as \(Q\ge2\).
Fix such an \(a,z,w\) route. Its part before \(z\)
runs in an ordinary component \(C\) with contacts \(a,z\).
If \(C\) misses \(w\), replace this part by its maximum,
at least \(2D-1\) by the two-contact bound. The remaining
part is outside \(C\) and costs at least two, impossible.
Thus \(C\) sees all three.

Form \(S\) in \(C\) as in the three-port proof, the union
of the simple \(a,w\) paths avoiding \(z\) in this piece.
Our actual path reaches \(z\) via a final approach from a
site \(v\) in \(S-\{a,w\}\) and stays in \(S\) until
then. Indeed each component off \(S\) attaches at just
one site and neither \(a\) nor \(w\) has such an attachment.
Use \(q\) for the approach minimum, with maximum at least
\(2q-1\). Let \(J\) be the union of the \(v,w\) paths
in \(S-a\). Let \(u\) be the first site of \(J\) met
from \(a\) towards \(v\) on the actual path. Thus \(u\ne w\)
but \(u=v\) is allowed.

If \(au\) is the initial edge, use it as an initial piece
with \(r=1\). Otherwise take the component of \(S-a\)
outside \(J\) containing the first neighbor after \(a\)
on our path. Its unique attachment in \(J\) is \(u\).
Enlarge it by all components off \(S\) attached inside
it, giving \(R^*\). Its contacts are \(a,u\) and possibly
\(z\). In that last case apply the three-port lemma with
ordinary set \(R^*\) and extend its two routes to \(u\)
by a path in \(J\) to \(w\). The proper \(a,z\) minimum
in this piece is at least \(D\), so \(P+Q\ge2D+2\),
impossible. We thus have a two-contact initial piece.
Use \(r\) for its minimum.

## The additional length

Let \(t=\operatorname{dist}_{J-w}(u,v)\). We have
\[
    D\le r+t+q,\qquad Q\ge (2q-1)+t+1,\qquad
    M\ge D+r+1 .
\]
For the first take the initial piece, a shortest path in
\(J-w\), and the final approach. These pieces are disjoint
apart from the indicated joins, since the final approach
is an edge or hangs at \(v\) off \(S\). For the second
use the long final approach in reverse, then a \(v,w\)
path in \(J\) through \(u\), which exists by definition.

For the third take the **actual** route through \(z\)
chosen at the start. Replace just its initial piece up
to \(u\) by a longest one, of length at least \(2r-1\).
No later segment can visit its interior since both contacts
are already used. The unchanged part from \(u\) to \(z\)
has length at least \(D-r\), since it could follow a
shortest initial choice. The remainder from \(z\) to \(w\)
has length at least two. This proves the third comparison
also when the initial piece was a single edge.

Adding gives \(M+Q\ge D+r+t+2q+1\ge2D+q+1\),
the contradiction. Reversing the moving endpoints proves
\(N+P\ge2D+2\). In fact the proof requires only the two
through-routes in the stated orders, each used separately.

## Consequence for transport

In the [transport notation](full_transport.md), the outgoing
value \(O'\) is at least the incoming \(I\). More precisely
\[
 \Psi'\ge\Phi+2,\qquad \Phi'\ge\Phi,\qquad
 \Phi'\ge\Phi+2\quad\text{if }\max F=\max U .
\]

Indeed we have \(Z'\le Z+D\) and
\[
 \min F'\ge F_a+\min(B,P),\qquad
 U'_z\ge\max(U_a+B,U_w+Q,F_w+N),\qquad
 U'_w\ge F_a+M .
\]
A clean prefix at \(a\) avoids \(w\), so it uses proper
routes to reach either output cleanly and an unrestricted
route to reach \(w\) without such a condition. Likewise a
clean prefix at \(w\) can use an unrestricted route to
\(z\). An unrestricted prefix can reach \(z\) by a
proper route starting at its actual last site. These paths
are chosen separately.

Since \(B\ge D\) and \(M,N\ge D+2\), the two extra
edge bounds above give \(M+\min(B,Q)\ge2D+2\) and
\(N+\min(B,P)\ge2D+2\). The first proves the assertion
for \(\Psi'\). The second gives
\(\max U'+\min F'\ge F_a+F_w+2D+2\), proving the last
assertion. Finally the [three-port sums](three_port_sums.md)
give \(\min(B,Q)+\min(B,P)\ge2D\), proving the middle
assertion. A three-contact component exists by following
the internal link and using 2-connectivity of the moving
block, since each of its components off the ends sees both.
