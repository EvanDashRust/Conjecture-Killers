# A weighted four-port comparison

Let \(K\) be connected, finite and simple, with no square or
octagon, and let \(L,R\) be disjoint sets each of size at
least two. Require the two hypotheses of [fixed chart
selection](fixed_chart.md). Give each left site \(i\)
numbers \(a_i,\sigma_i\), each right site \(j\) numbers
\(b_j,\tau_j\), all integral with \(\sigma_i,\tau_j\ge0\).
Assume that for an integer \(d\), **every** simple crossing
from \(i\) to \(j\) has length in
\[
 [z_{ij},2z_{ij}+2-\sigma_i-\tau_j],\qquad
                   z_{ij}=d-a_i-b_j .
\]
Unselected sites are allowed as interior vertices of crossings.

**Theorem.** There are two left sites of equal \(a\), with
both \(\sigma=0\), joined by a two-edge path. Likewise on
the right. In fact on the four selected sites every \(z=1\).
The four sites occur on a physical pentagon or on two
triangles sharing a vertex.

## Proof

Use the selection lemma. Call the chosen left sites \(a,b\)
and the right sites \(c,e\). The letters now denote sites.
Apply the [chart lemma](chart_ports.md), naming them so that
the two omissions are \(ac,be\). Use minima \(m_{ij}\) of
proper paths (avoiding the other two selected ports).
These exist since deleting the unused ports leaves a crossing.
Let
\[
 p=m_{ac}+m_{be},\quad q=m_{ae}+m_{bc},\quad
 A=\min(p,q),\quad Z=z_{ac}+z_{be}=z_{ae}+z_{bc}.
\]
Write \(M_{ij}\) for unrestricted maximum lengths. The
traversal of three channels in each chart yields
\[
 p+q-m_{ij}\le M_{ij}\le 2z_{ij}+2-\sigma_i-\tau_j
                       \qquad (ij=ac,be).
\]
Adding,
\[
      3A\le p+2q\le2Z+4-\sum\sigma-\sum\tau\le2A+4
\]
with the sums over just these ports. Thus \(2\le A\le4\).

**Four.** We have \(p=q=Z=4\), each minimum equals
its \(z\) and each chart channel is shortest. Both omitted
types have \(m\ge2\) by their individual inequalities, hence
both have length two. The other two lengths are two and two
or one and three. Each two-edge route is unique by square
exclusion.

If all four lengths are two, uniqueness makes both common
channels the same in the two charts. All four internal sites
are distinct unless the omitted types share their intermediate
site. Such a coincidence gives a common neighbor of all four
ports, forcing also the two other intermediates to equal that
site by square exclusion, contrary to the charts. But four
distinct sites give an octagon.

Otherwise let \(ae\) be the edge and write \(a,u,c\)
and \(b,v,e\). We have \(u\ne v\) since \(bc\) has
minimum three. Take the chart using \(b,v,e\), with
\(bc\) route \(b,h,k,c\) avoiding \(v\).
Then \(u\ne h\) by the same minimum. If \(u=k\), use
\(a,u,h,b,v,e\). Otherwise use \(a,u,c,k,h,b,v,e\).
Both exceed \(M_{ae}\le4\). This comparison allows
different length-three channels in the two charts.

**Three.** Necessarily \(Z=3\). For \(p=q=3\)
an omitted type of length one has maximum at least five,
above the limit four. Otherwise \(p=4,q=3\) with
equality throughout the long comparison. For either omitted
type \(m+2z=5\), with \(m-z\) either zero or one since
\(p-Z=1\). This is impossible modulo three.

**Two.** Having all four edges gives a square. Thus
\(p+2q\ge7\), forcing \(Z=2\), and the only
possibilities for \((p,q)\) are \((2,3),(3,2),(4,2)\).
In the first two there are three edges and a proper two-edge
route. These form a pentagon. Each edge has an alternative of
length four, so its \(z=1\) and both its incident surpluses
are zero. By additivity the fourth \(z=1\), and on each
side the two sites share a neighbor.

For \(p=4,q=2\) both omitted types have \(m+2z=4\)
by equality, with \(m\ge1,\ z\le m\) and the two
\(z\)'s totaling two. Thus each has \(m=2,z=1\).
The other two types are edges with \(z=1\) as well.
Distinct middles of the omitted routes would give a hexagon
and a length-five alternative to a unit edge, impossible.
A shared middle gives two triangles and supplies the claimed
two-edge routes. All four surpluses vanish by equality.
This proves the theorem.
