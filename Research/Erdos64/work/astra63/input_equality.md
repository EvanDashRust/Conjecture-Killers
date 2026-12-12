# Equality in the prescribed-input bound

Use the hypotheses and notation of
[the two-unit inequality](unprotected_plus_two.md), excluding
octagons as well as squares. Assume that nonedge two-contact
pieces there have spread at least nine. In particular the following
applies in the regime where every such piece also has \(T\ge2k\).
Name the exits so that the complementary chart orders are
\(a,d,b,c\) and \(b,c,a,d\). As there, set
\[
 u=d_{ac},\quad r=d_{ad},\quad p=d_{bc},\quad q=d_{bd},
 \quad A=\min(u+q,p+r),\quad \delta=|u+q-p-r|,
 \quad U=R_{ac},\quad V=R_{ad}.
\]
Suppose
\[
 \max\{\max_i M_{ic}+V,\ \max_i M_{id}+U\}=2A+2.
\]
The two charts imply
\[
 V\le u+2-\delta,\qquad U\le q+2-\delta .               \tag{1}
\]
Use the [trimmed chain](unprotected_input.md#the-trimmed-chain)
\(H\) of all \(c,d\) paths of \(X-b\), with its contacts to \(b\).
It contains \(a\), and contains every path counted in \(U,V\).

**Theorem.** Equality forces one of the following two graphs, up to exchange
of the exits.

* A triangle \(a,v,y\) and the edges \(vc,yd,bc,bd\).
* A triangle \(d,y,k\) and the edges \(ay,kb,ac,bc\).

Both have \(A=3\) and each unrestricted maximum is five,
so \(G-2A=4\) for the maximum unrestricted matching sum \(G\).
Indeed in the first graph use the six-cycle \(a,v,c,b,d,y,a\)
for the crossings incident with \(b\), and \(a,v,y,d,b,c\)
and its reflection for the others. In the second use the
six-cycle \(a,c,b,k,d,y,a\) for the crossings at \(c\),
and \(a,c,b,k,y,d\) and its reflection for the others.
The maxima avoiding \(b\) are \(U=V=3\) in the first
graph and \(U=1,V=3\) in the second. Each graph is a
six-cycle with one chord cutting off a triangle. Both admit
the two named chart orders. In the first use \(a,y,d,b,c\)
and \(b,c,v,a,y,d\), in the second \(a,y,d,k,b,c\) and
\(b,c,a,y,d\). Thus they satisfy the separator condition
by [the converse chart lemma](chart_ports.md#complementary-omissions),
and the other local hypotheses are immediate.

## Eliminating a visit in a multiple-block chain

Assume first that \(H\) has more than one block.
If an \(a,d\) path in \(H\) visits \(c\), it must end
\(c,h,d\), since \(cd\) is absent and (1) holds. Also
\(\delta=0\), \(V=u+2\), and every traversal \(a,d,b,c\)
is tight in all three channels. The last block of \(H\)
at \(d\) is a bridge. Indeed its junction lies strictly between
\(c,d\) on the path, and a nonbridge would supply a replacement
from that junction to \(d\) of length at least two. Thus
\(h\) is that junction. Degree at \(d\) gives a contact,
and every such contact can replace the second channel in
\(a,d,b,c\) because the other channels avoid its interior.
Tightness forces \(bd\) to be an edge. Replacing the last edge
\(hd\) on a shortest proper \(a,d\) path by \(hc\) yields
\(u\le r\), so \(p=u+1-r\le1\). This gives a square on
\(b,c,h,d\).

Conversely suppose an \(a,c\) path in \(H\) visits \(d\).
The first block \(C\) at \(c\) has junction \(v\), and the
path visits \(v\) strictly after \(d\). In particular \(a\)
is outside \(C\) and \(u\ge2\). Put \(t\) equal to the maximum
length from \(a\) to \(v\) in \(H\), so \(t\ge r+1\).
The chart \(b,c,a,d\) gives a contact in \(C-v\).
The [first junction comparison](unprotected_plus_two.md#the-first-junction)
uses only these conditions. For its contact of lengths \(k,T\)
it gives
\[
 U\ge t+1+p-k,\qquad M_{bd}\ge p+T-k+u+r.
\]
Thus \(u-r+t+1+T-2k\le2\), impossible since \(T\ge2k-1\).

## The two ends when there are no visits

Let \(C,D\) be the end blocks at \(c,d\), and \(v,y\)
their respective junctions. The absence of visits places \(a\)
outside \(C-v,D-y\), by a two-fan from the respective end.
Both these sets have contacts. For \(C-v\) use \(b,c,a,d\).
For \(D-y\) use \(a,d,b,c\), since its first channel uses
\(y\). Write \(t_c,t_d\) for the maximum lengths from \(a\)
to the corresponding junction in \(H\), zero at \(a\) itself.

All four chart orders are available. To obtain \(b,d,a,c\),
take a contact into \(D-y\), go through \(d\) to \(y\) by
a two-fan at \(d\), and follow the chain through \(a\) to \(c\).
For \(a,c,b,d\), go from \(a\) to \(v\), then through \(c\)
to the contact site in \(C-v\) by a two-fan at \(c\).
Go through \(b\) using the contacts, then to \(d\) in \(D-y\).
A contact at the end itself is allowed in either construction.
Consequently
\[
 U\le\min(r,q)+2-\delta,\quad
 V\le\min(u,p)+2-\delta,\quad |u-r|+\delta\le2.           \tag{2}
\]
In particular each traversal of order \(a,d,b,c\) or
\(a,c,b,d\) exceeds its sum of channel minima by at most
four.

Every contact away from \(a\) is direct. Indeed for its
site \(h\ne a\) link \(a,h\) disjointly to distinct ends
\(j,i\) in \(H\). Menger applies since after one deletion
each component contains a surviving end. Use a trivial path
if \(h\) is an end. The path from \(a\) uses the junction of
the block at \(j\), so the \(h,i\) path misses the rest of that
block. Replace the suffix from this junction by a route through
\(j\) to its end contact site, as above. Follow the contact to
\(b\), the specified contact back to \(h\), then continue to
\(i\). This traversal could vary by nine for any nonedge contact.

The first junction comparisons with unit contacts now give
\[
 e_c:=U-p\ge t_c,\qquad e_d:=V-q\ge t_d,\qquad
 e_c+e_d\le4-2\delta.                                    \tag{3}
\]
For instance a longest \(a,v\) path can precede a \(v,c\)
path going through the contact site, whose suffix there can
also follow the direct contact from \(b\).

## If the prescribed input is internal to a block

If \(a\) is not a junction, both \(t_c,t_d\) are at least
two since \(a\) lies in an intermediate nonbridge block.
Thus both are two, \(\delta=0\), and the intermediate part
is just this one block with ends \(v,y\). It is a triangle.
Indeed all its \(a,v\) paths have length at most two, so
square exclusion and 2-connectivity give the edge and exactly
one alternative, containing every other vertex. By (2),(3),
\(U=V=p+2=q+2\) and \(u=r\). Since \(U-u,V-r\le2\)
and the middle triangle contributes one, each end block has
spread at most one. Its internal bivalents see \(b\) directly,
so the [width-one lemma](apex_width_one.md) leaves only
bridges or triangles.

An end bridge gives a unit proper minimum from \(b\) by the
end contact. For a triangle at \(c\), its third vertex \(h\)
sees \(b\) by degree, and \(bc\) would give the square
\(b,h,v,c,b\), so \(p=2\). Hence both end blocks are of
the same type. Two triangles, with third sites \(h,k\),
give the octagon \(a,v,c,h,b,k,d,y,a\). Two bridges give
the first stated graph. Neither \(bv\) nor \(by\) can
occur by squares using the other junction and its end.

## If the prescribed input is a junction

Set \(\alpha=U-u,\ \beta=V-r\). The last channel in
\(b,c,a,d\) can be replaced by the longest \(a,d\) route
because \(a\) separates the two sides. The same holds in
reflection. Thus
\[
 M_{bd}\ge p+u+V,\qquad M_{bc}\ge q+r+U,
\]
giving
\[
 p\ge r+\alpha+\beta+\delta-2,\quad
 q\ge u+\alpha+\beta+\delta-2,\quad
 0<e_c+e_d\le4-2\delta-\alpha-\beta .                     \tag{4}
\]
For strict positivity, otherwise both contacts used in (3)
would have their sites adjacent to \(a\), by equality in
that construction. These distinct sites both see \(b\).

If \(\alpha=0\), every block from \(a\) to \(c\) is rigid.
Any internal bivalent of a nonbridge sees \(b\) directly,
so the [rigid-block lemma](apex_width_one.md#rigid-parts)
forces all bridges. Every site after \(a\) sees \(b\), hence
\(p=1\) and \(u\le2\) by square exclusion. Similarly
\(\beta=0\) would give a square through the two neighbors
of \(a\), so \(\beta>0\). We have \(V\le p+2-\delta\le3\).
The possibility \(r=1,V=3\) gives a square. Thus \(\beta=1\)
and the other side consists of one triangle and at most one
bridge, by the width-one lemma. A triangle first would again
give a neighbor of \(a\) seeing \(b\), a square. Hence we have
\(ay\) followed by the triangle \(y,k,d\) with \(kb\).
Now \(q=2\) by square exclusion, \(r=2,\ V=3\), so (2)
gives \(\delta=0\) and \(u=1\). The edge \(by\) is
excluded by the square through \(a,c\). This is the second
graph. The case \(\beta=0\) follows by symmetry.

If both spreads are positive, (4) forces \(\delta=0\)
and \(\alpha+\beta\le3\). Write \(j=p-u=q-r\). Then
\[
 \alpha+\beta-2+|u-r|\le j\le\min(\alpha,\beta).
\]
If the sum is three, say \(\alpha=1\), then \(j=1\)
and \(u=r\). The first side ends at \(c\) in a bridge
or triangle by the width-one lemma, so \(p\le2\).
This forces \(u=r=1\), impossible as \(V=3\).
Otherwise both spreads are one. Then \(j=0\) by strict
positivity in (4), so \(u=r=p=q\le2\). Four unit edges give
a square. At two each side must end with a triangle, preceded
by one bridge, since an end bridge forces the corresponding
minimum from \(b\) to be one. The two length-four
\(a,b\) routes going through the respective exits give an
octagon.

In either surviving shape (1),(2) and equality bound all
unrestricted maxima by seven. No residual contact at \(a\)
can occur. It would be nonbare since \(ab\) is omitted, and
could precede a path from \(b\) to an exit to exceed seven.

## A single block, reducing to symmetry

We now exclude a 2-connected \(H\) entirely, so the
multiple-block list in fact exhausts equality.

Two-fans give both an \(a,d\) path through \(c\) and
an \(a,c\) path through \(d\). Hence (1) shows that
\[
 \delta=0,\quad V=u+2,\quad r+2\le U\le q+2,\quad
                   \epsilon:=p-u=q-r\ge0.
\]
Every \(a,d\) path through \(c\) ends \(c,h,d\)
with the **same** \(h\) by square exclusion. Every chart
traversal \(a,d,b,c\) is tight in all three channels.
We show
\[
                              U=r+2.                       \tag{5}
\]
Suppose instead \(U>r+2\). Then \(\epsilon\ge1\).
The reflected chart order \(a,c,b,d\) is impossible by (2)'s
comparison \(U\le r+2\) whenever that order exists.
Thus \(u\ge2\), since an edge \(ac\) could replace the first
channel in the given chart and reverse the other two.

Fix a traversal with legs \(P,Q,R\) from \(a\) to \(d\),
\(d\) to \(b\), and \(b\) to \(c\), respectively.
The contacts used are direct by tightness and independent
variation of a nonedge contact. Denote the neighbors of \(b\)
on \(Q,R\) by \(x_Q,x_R\). They are distinct sites of \(H\)
off the ports since \(p\ge3,q\ge2\), and neither is \(h\)
since \(bh\) gives \(p\le2\). The leg \(P\) avoids \(h\),
since otherwise following it to \(h\) and taking \(hc\)
would again give the reflected chart with \(Q,R\).

Let \(T\) be the union of \(a,c\) paths in \(H-h\), and
let \(T_0\) be the corresponding union in \(H-\{h,d\}\).
At least one such path exists as the prefix up to \(c\)
of a path ending \(c,h,d\). Every path defining \(T_0\)
has length \(u\) by appending \(ch,hd\), so neither of the
two neighbors of \(b\) is on \(T_0\). Indeed the prefix up to
that neighbor could be replaced by its edge from \(b\),
giving \(p\le u\).

We give the possible locations of either neighbor \(x\).
On any \(a,c\) path in \(H\) passing through \(d\) before
\(x\), the length is at least
\[
                 r+\operatorname{length}(d\text{ to }x)+p-1.
\]
Since \(U\le q+2\), this requires \(u=2\) and \(dx\)
an edge. Then \(q\le2\), hence \(q=2,r=1\).
In particular **only** \(x_Q\) can occur in this order,
since at \(q=2\) it is the unique common neighbor of \(b,d\).
On an \(a,c\) path through \(x\) before \(d\), the length is
at least the prefix to \(x\) plus \(q-1+2\). Thus that prefix
is exactly one edge. These comparisons use proper channels
obtained by starting with \(bx\).

If \(x\in T\), one of these two descriptions applies since
\(x\notin T_0\). Otherwise \(x\) lies in a component \(W\)
of \((H-h)-V(T)\) with unique attachment \(y\) in \(T\).
The component sees \(h\), and there is a path from \(y\)
through \(x\) to \(h\) internally in \(W\), by a two-fan
in \(H\). The attachment cannot be \(c\). Indeed if
\(d\in W\), the leg \(P\) would have to pass through \(c\).
Otherwise take an \(a,c\) path of \(T_0\), follow it by
the path from \(c=y\) through \(x\) to \(h\), then take
\(hd\), contrary to the forced ending.

We claim that \(y\) is used by \(P\). Suppose otherwise.
In particular \(y\ne a\) and \(d\notin W\), since \(P\)
avoids \(h\). Take any \(a,y\) path in \(T-c\) and extend
through \(x\) to \(h\) as above, then to \(c\). The initial
path exists since \(T-c\) is connected. It cannot use \(d\),
since the resulting path would have at least two edges between
\(d\) and \(x\). Thus we can also end the extended path at
\(d\) instead of \(c\) using \(hd\). For the length \(l\)
up to \(x\) we have
\[
                 l+p-1\le U\le q+2,\qquad
                 l+q-1\le V=u+2.
\]
Thus \(2l\le6-\epsilon\), so \(l\le2\).
Every \(a,y\) path in \(T-c\) is just the edge \(ay\).

Therefore the component of \(T-\{a,c\}\) containing \(y\)
can be entered from \(a\) inside \(T-c\) only via \(y\).
The leg \(P\) avoids the component, since it misses \(y,c,h\)
and no component off \(T\) in \(H-h\) has two attachments.
Now follow \(P\) to \(d\), take \(dh\), go through \(W\)
via \(x\) to \(y\), and continue from \(y\) to \(c\) inside
\(T-a\). This last part stays in the indicated component
up to \(c\). This is a simple path with at least two edges
from \(d\) to \(x\), a contradiction proving the claim.

It follows that \(R\) uses \(h\). Indeed if \(x_R\notin T\),
its component's only attachment to \(T\) in \(H-h\) is
occupied by \(P\). If \(x_R\in T\), then \(ax_R\) is
an edge by the two order comparisons, since \(x_R\ne x_Q\).
Thus avoiding \(h\) on \(R\) would put \(x_R\) on \(T_0\)
by starting with \(ax_R\). Moreover \(R\) must end with
\(hc\), by shortest length. The leg \(Q\) avoids \(h\).

We show that \(Q,R\) miss \(T_0\) except for the end \(c\)
of \(R\).

* If \(x_Q\notin T\), the portion of \(Q\) in \(H\)
  stays in its component off \(T\) in \(H-h\) except
  possibly for the initial vertex \(d\), since the attachment
  is used by \(P\). If \(x_Q\in T\) and
  \(ax_Q\) is present, any hit of \(T_0\) on \(Q\) would
  give a route from \(a\) through \(x_Q\) to \(c\) avoiding
  \(h,d\). Indeed start with \(ax_Q\), go back along \(Q\)
  to the first such hit, then follow a suffix in \(T_0\).
  The remaining case has \(q=2\), so \(Q\) has no site
  other than \(d,x_Q,b\).
* If \(x_R\notin T\), its route to \(h\) stays off \(T\)
  by the same occupied attachment. If \(x_R\in T\), we
  have \(ax_R\), so the same first-hit argument up to \(h\)
  shows the portion before \(h\) misses \(T_0\).

Consequently an \(a,c\) path in \(T_0\) and the two legs
\(R,Q\) give the forbidden reflected chart. This proves (5).

## Excluding the symmetric single block

Both kinds of visits now have the forced ending through \(h\).
In \(H-h\) all \(a,c\) paths avoid \(d\) and have length
\(u\), by appending \(ch,hd\), and likewise all \(a,d\)
paths avoid \(c\) and have length \(r\).
As in the [two-move argument](two_bare_moves.md#when-a-path-visits-both-inputs),
there is a meeting site \(j\), possibly \(a\), with \(c,d\)
in separate components \(C,D\) of \(H-\{h,j\}\) and with
\(a\) outside both. Indeed a meeting block with three distinct
attachment sites would have two fixed lengths from one of
them to the other two by independent extension. On a cycle
through those two, access from the first site meeting the
cycle first at a third point forces both to be antipodal to
that point. If first access is possible only at the two targets,
both are accessible this way by 2-connectivity. Either
access followed by the same arc between targets must have
the same length as the direct access to the other target,
impossible in both directions.
A meeting site cannot be \(c\) or \(d\) since visits were
excluded in \(H-h\).

Only \(c\) in \(C\) sees \(h\), since otherwise one could
approach \(d\) from \(a\) in \(H-h\), then use \(dh\)
and reach \(c\) through another neighbor, contradicting the
forced ending. Likewise only \(d\) in \(D\) sees \(h\).
Each branch with \(j\) restored is a rigid block chain from
\(j\) to its exit, since only these ends have any way out
in \(H\), which is 2-connected. At least one branch has
length at least two, since otherwise \(c,j,d,h\) is a square.
Every such longer branch has a contact to \(b\). Without
one, any component of the branch off \(j\) and its exit has
just those two exterior neighbors in \(X\), contradicting
rigidity by variation.

Any direct contact in \(C\) forces \(j=a,\epsilon=0\),
and its site is adjacent to \(a\). Indeed the site lies on
a \(j,c\) path in the branch. Extend from \(a\) to \(j\)
and then along this path. Its length is \(u\) and the suffix
from the contact site costs at least \(p-1\), whereas
\(p=u+\epsilon\). The prefix to that site includes at least
one edge after \(j\), giving all assertions. The same applies
in \(D\). In particular direct contacts in both branches
give a square through \(a,b\).

If both \(C,D\) have contacts, each supplies a direct one.
If \(h\) has a neighbor in \(H\) outside \(C,D\), reach
\(h\) from \(a\) avoiding both branches, using connectivity
outside \(C,D\) in \(H-h\). Then go through \(d\) to a
contact site in \(D\), use the contact, come back via a
contact in \(C\) and continue inside \(C\) to \(c\).
This is a traversal \(a,d,b,c\). Otherwise \(h\) has a
contact by degree. Go from \(a\) through \(j,D\) to \(d\),
then over \(dh\) and through its contact to \(b\), returning
via a contact in \(C\). Exchange the branches to test a
contact in \(D\). Both orders are tight whenever available,
using \(V=u+2,U=r+2\), so all contacts tested are direct.

If only one branch has a contact, the other is a single
edge with its exit adjacent only to \(j,h\) in \(X\).
Use the original tight traversal \(a,d,b,c\). If \(d\)
is the exit of the single edge, the first two legs use
\(j,h\) at \(d\), so the last leg must reach \(C\) by
a contact there. If \(c\) is the exit of the single edge,
the last leg uses one of \(j,h\) to reach \(c\), and the
first leg uses the other to reach \(D\). The middle leg
therefore uses a contact in \(D\). In either case this
contact is direct by tightness. Consequently \(j=a\)
and \(\epsilon=0\), so the proper minimum from \(b\) to
the exit of the single edge is one. That gives a contact
in the missing branch, the last contradiction.
