# A larger disjoint end opposite a bare triangle and its moves

Use the [larger disjoint end](high_large_end.md), with terminal
\(s\), at least three marks \(L\), first pair \(x,w\)
disjoint from \(L\), physical interval \(E\) and prefix
\(P\) including the arms. Suppose every mark has degree two
in \(E\). This holds for a minimum by order and then size
as in [the larger shared end](high_shared_end.md), since any
mark of degree at least three would allow deletion of its
whole arm except the ends. The core is 2-connected and all
incidences at these marks lie on this side of the pair.

**Claim.** Suppose \(d\) is the terminal distance and
the maximum is \(2d+2\). The entire opposite side cannot
consist of a triangle at \(t\) with one or both of its other
corners moved by a single edge to \(x,w\), without any other
steps. The result uses the local degree and length bounds
and gives a short classification without a new search.

Write \(k=1,2\) for the number of moves. For \(k=1\)
let \(x\) be the moved exit and \(w\) the stationary one.
The shortest right approaches to \(x,w\) are respectively
\(2,k\). Both exits have an approach of length \(k+1\)
avoiding the opposite exit. At \(k=1\) these use the
nonstationary triangle corner. Thus the left quantities obey
\[
  f_x\ge d-2,\quad f_w\ge d-k,\quad
  U_x,U_w\le2d+1-k,\qquad
  \Psi=U_x+U_w-2(f_x+f_w)\le6 .                          \tag{1}
\]
The right side also gives \(x,w\) paths of lengths \(k+1,k+2\).

## Every complementary pair

By [the physical prerequisites](high_large_end.md#physical-prerequisites),
\(x,w\) have degree two in \(E\), both \(U\)'s are at
least fourteen and \(E+xw\) is 2-connected by the one-deletion
condition. The marks are exactly the other degree-two sites.
For the arm to \(i\) use minimum \(a_i\) and maximum
\(B_i=2a_i-1+\sigma_i\), where \(\sigma_i=0\) on an
edge, and \(\sigma_i\ge2,\ a_i+\sigma_i\ge10\) otherwise.

There are marks \(c,d'\) admitting simple traversals in
both orders \(x,d',w,c\) and \(w,c,x,d'\) by the
[fixed selection](fixed_chart.md) and [complementary charts](chart_ports.md).
Here \(d'\) denotes a mark and \(d\) the global distance.
Other marks can be internal. All deductions below apply to
**every** such pair.

Write \(p,q\) for the two matching sums of proper minimum
channel lengths, avoiding the other two named ports.
Put \(S=\sigma_c+\sigma_{d'}\), \(Z=f_x+f_w\).
By [the two traversals](high_large_end.md#the-two-unrestricted-paths),
\[
                  \max(p,q)\le\Psi+2-S\le8-S .
\]
In detail, the traversals together use all four channel
types, with one matching repeated. Prepend a maximum arm
at each starting mark to the reversed traversals and use
\(Z\le a_c+a_{d'}+\min(p,q)\).

Both selected arms are nonbare. If both were bare, reach
both exits separately from the cheaper row of proper minima.
This gives \(Z\le2+(p+q)/2\le10\), impossible by (1) and
\(U_x+U_w\ge28\). If just one were bare, its row sum
is at most \(p+q-2\), so \(Z\le16-2S\). But using the
nonbare arm of minimum \(a\) separately to each exit
gives \(U_x,U_w\ge2a+S\ge20-S\). This requires
\(\Psi\ge8+2S\), also impossible.

For either selected mark put \(z_i=d-a_i-2\). **Every**
simple route in \(E\) from \(i\) to an exit can follow
its arm and precede a right approach avoiding the other
exit, even when the route visits that exit. Thus its length
\(h\) satisfies
\[
 \begin{aligned}
 h&\ge z_i\quad\text{to }x,\qquad
 h\ge z_i+2-k\quad\text{to }w,\\
 h&\le 2z_i+6-k-\sigma_i\le2z_i+4-k .
 \end{aligned}                                            \tag{2}
\]
In particular the two traversals each have length at least
three and are bounded above using their final mark.

## Two moves

Now \(k=2\) and both \(z_i\ge1\). The three legs in
the first traversal cost at least \(2z_{d'}+z_c\)
and those in the second at least \(2z_c+z_{d'}\).
Hence
\[
               2z_{d'}-z_c\le2,\qquad 2z_c-z_{d'}\le2 .
\]
These imply \(1\le z_c,z_{d'}\le2\) and exclude unequal
values. If both are
two then every traversal leg has length two. This gives
an \(x,w\) route of length four, closing an octagon
with the right side. So both are one and every route
in (2) has length at most four.

In each traversal at most one leg can lack a direct edge,
and a missing edge requires a two-edge channel. At least one
of the four types lacks an edge by square exclusion. If just
one edge is absent, the three edges and a two-edge channel
give a pentagon. If two are absent they must be the two
middle types \(d'w,xc\), since the two outer types occur
in both traversals. For distinct middle vertices the two
channels and the outer edges form a hexagon, so there is a
five-edge route from \(x\) to \(d'\), impossible. With
coincident middle vertices there are two triangles meeting
just there.

In either the pentagon or the two triangles the four named
vertices already have their two incidences. No other site
is possible since it could attach only to the single
remaining vertex and \(E+xw\) is 2-connected. The two
triangles have no third mark because the common site has
degree four. Thus \(E\) is the pentagon, with a branch
\(x,i,j,w\) and the other \(x,v,w\). All three interior
sites are marked.

Each of \(i,j\) can be used as \(d'\) with \(c=v\)
in the specified orders, by following the two branches.
Thus all three arms have the same minimum \(m=d-3\).
Every mark is adjacent to some exit and so has a four-edge
route to it. Equation (2) forces all three surpluses to
be two. In particular \(m\ge8\).

Between \(v\) and either \(i\) or \(j\), the pentagon
offers offsets two and three. Between \(i,j\) it offers
four. Let \(Q\) be the first dyadic strictly above \(m\).
For \(m=Q-1\) use two minima and offset two. Otherwise
the [shifted triangle comparison](ordinary_rungs.md#comparisons-with-two-nonbare-pieces)
supplies \(Q-1\) or \(Q-2\) on each arm, since
\[
                  Q/2<m+1\le2m+3<2Q .
\]
Indeed the maximum is \(2m+1\), each arm has two
compulsory leaf edges by the block count at surplus two,
and the comparison omits the other arms, giving order
below \(N\). If any choice is \(Q-1\), pair that arm
with one across an available two- and three-edge offset,
using the sum of the two shifts. Otherwise use \(i,j\)
with offset four. In all cases two private arm transits
and a pentagon arc form a physical cycle of length \(2Q\).

## One move

Now \(k=1\) and both \(z_i\ge0\). The traversal costs
in (2) give
\[
             2z_{d'}-z_c\le1,\qquad 2z_c-z_{d'}\le2 .
\]
Thus \(3z_{d'}\le4\) and \(3z_c\le5\), so both
\(z\)'s are at most one. If \(z_c=0\) both vanish,
forcing two three-edge traversals and a square. For
\(z_c=1,z_{d'}=0\) the second traversal costs at least
\(2+1+1=4\), exceeding its upper bound three. Thus again
both are one.

Every first traversal \(x,d',w,c\) has legs of lengths
\(1,2,2\), since the lower bounds already sum to five.
Write it as
\[
                         x,d',u,w,v,c .
\]
Suppose \(xc\) is absent. The second traversal \(w,c,x,d'\)
then costs at least \(2+2+1=5\) and hence
has legs of lengths \(2,2,1\), and the first must be
through \(v\), since an alternative through \(u\)
would give a square with \(w,v,c\). Write the middle
leg \(c,y,x\). If \(y=u\) then \(u,c,v,w\) form a
square. Otherwise \(y\) is fresh and we have a seven-cycle
with a six-edge route from \(x\) to \(d'\), contradicting
(2).

Thus \(xc\) is present and there is a hexagon
\(x,d',u,w,v,c,x\). The four named sites have no spare
incidences. Every extra component must attach to both
\(u,v\) by 2-connectivity of \(E+xw\). Any such transit
of length \(l\ge2\) gives an \(x,c\) route of length
\(3+l\le5\) by (2). But \(l=2\) closes a square through
\(w\). This leaves only the possible edge \(uv\).
With it there are just two marks, since \(u,v\) both
have degree three. Without it \(u,v\) are marked.
Now take the pair \(u,c\) via the orders \(x,u,w,c\)
and \(w,c,x,u\) on the hexagon. The first traversal must
have \(x,u\) leg of length one by the preceding calculation,
whereas that leg has length two. This last contradiction
excludes the one-move case.
