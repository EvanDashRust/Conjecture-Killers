# Sharp excess for one cell with four distinct ports

Let \(X\) be a finite simple graph with four distinct ports
\(a,b,c,d\), no edges \(ab,cd\) and no 4-cycle. Assume the cap
\(J=X+ab+cd\) is 3-connected. A proper path joins
\(\{a,b\}\) to \(\{c,d\}\) and has no internal port.
For each cross pair \(ij\) write \(d_{ij},L_{ij}\) for the
smallest and largest lengths of proper paths, and \(M_{ij}\)
for the largest length of any simple path in \(X\) between the
two ports. These lengths exist since deleting the two other
ports leaves the cap connected. Write
\[
\begin{aligned}
 A&=\min(d_{ac}+d_{bd},d_{ad}+d_{bc}),\\
 B&=\max(L_{ac}+L_{bd},L_{ad}+L_{bc}),\\
 G&=\max(M_{ac}+M_{bd},M_{ad}+M_{bc}).
\end{aligned}
\]
The two terms in each sum are optimized independently. Then
\[
                         G+B-4A\ge 2.
\]

## Reduction to a rigid port

The [complementary charts](chart_ports.md) apply. Indeed after
deleting at most two vertices, provided both port sets survive,
any path in the cap from one set to the other includes a proper
crossing in \(X\). Relabel so that the charts omit \(ac\) and
\(bd\), respectively. Each chart concatenates to a simple path
between its omitted ends. With \(p=d_{ac}+d_{bd}\) and
\(q=d_{ad}+d_{bc}\), this gives
\[
                  G\ge p+2q,\qquad B\ge\max(p,q).
\]
If \(p\ne q\), these inequalities already suffice. Suppose
\(G+B-4A\le1\). Then \(p=q=A\) and \(B\le A+1\).
Thus in each of the two matchings at most one pair has
\(L_{ij}>d_{ij}\). All such pairs, if any, share a port.
By renaming the sides and the ports we may take this port
to be \(b\). All proper paths from \(a\) to \(c\) now have
a fixed length, and likewise all from \(a\) to \(d\).

## A rigid port with equal matching sums

We show that under these last two rigidity conditions and
equality of the matching sums, the only neighbors of \(a\)
in \(X\) are \(c,d\). Let \(F\) be the component containing
\(a\) in \(X-\{b,c,d\}\). Give each vertex of \(F\) its
depth, the distance from \(a\) inside \(F\).

Every edge of \(F\) lies on a proper path from \(a\).
In \(J-b\) merge \(c,d\) into one vertex \(z\), discard loops
and duplicates and restrict to \(V(F)\cup\{z\}\). Deleting
\(z\) leaves \(F\) connected. After deleting any vertex of
\(F\), each remaining vertex still reaches \(z\) since \(J-b\)
was 2-connected and the only exits from \(F\) there were \(c,d\).
For \(|F|\ge2\) this gives a 2-connected graph, in which
every edge of \(F\) is on an \(a,z\) path. Indeed add an
\(az\) edge if needed and use a cycle through that edge and
the specified edge. Lift the last edge of the path back to a
port. Also every edge from \(F\) to \(c,d\) ends a proper path
from \(a\), by connectivity of \(F\).

Every prefix inside \(F\) of a proper path from \(a\) is
shortest. A shorter prefix in \(F\) followed by the old
suffix, with loops erased, would shorten a proper path to
the same target. Thus every edge in \(F\) joins consecutive
depths, and proper paths from \(a\) always move forward.
Count edges from \(F\) to \(c,d\) as forward exits as well.
The only remaining possible edges at vertices of \(F\) in
\(X\) lead to \(b\).

Suppose a vertex \(v\in F\) has two predecessors \(u,w\),
choosing the least possible depth \(h\) of such a vertex.
Neither predecessor can have a second forward edge. If
\(w\) did, take a shortest path in \(F\) from \(a\) to \(u\),
append \(u,v,w\) starting at its last vertex, and continue
from \(w\) by a proper path suffix starting with that second
edge. Such a suffix exists by the edge coverage above. The
path to \(u\) has only \(u\) at depth \(h-1\), so it misses
\(w\). The suffix either exits immediately to a target or
starts with a vertex of depth \(h\) different from \(v\).
All later vertices in \(F\) have depth greater than \(h\),
so even if the two forward routes reconverge later, this
suffix misses the entire prefix before \(w\). We obtain a
proper path with a backward edge, impossible.

Thus \(u,w\) each have just one forward edge and, by
minimality, one predecessor. Neither is \(a\). Since nonports
have degree at least three, both must be adjacent to \(b\),
giving the square \(b,u,v,w,b\). Consequently \(F\) is a tree
rooted at \(a\).

Order the targets so that
\(t=d_{ac}-1\le s=d_{ad}-1\). All neighbors in \(F\)
of \(c,d\) have depths \(t,s\) respectively. Every nonroot
leaf needs at least two neighbors among \(b,c,d\).

* If \(0<t=s\), all leaves are at that depth. The root has
  at least two children by its degree in the cap. At a deepest
  branch, two children either are leaves and share a neighbor
  in \(\{b,c,d\}\), or each has one child and must be adjacent
  to \(b\). Either possibility gives a square with their parent.
* If \(0<t<s\), leaves at depth \(t\) need \(b,c\), and
  leaves at depth \(s\) need \(b,d\). Only these depths are
  possible and at most one leaf of each kind is possible by
  square exclusion. The root again has at least two children,
  so there are just two branches, each a path. If \(t\ge2\),
  both first children need \(b\). If \(t=1\), one first
  child has both \(b,c\) and the other needs at least one
  of them. Both cases give a square.
* If \(0=t<s\), a leaf at depth \(s\) needs \(b,d\), giving
  \(d_{bd}\le2\). Equal matching sums give
  \(1\le d_{bc}=d_{bd}-s\). Hence \(s=1\) and \(bc\) is
  an edge. The leaf, \(a,c,b\) form a square.

Only \(t=s=0\) remains. No nonroot leaf is then possible, so
\(F=\{a\}\) and the claim follows.

## Finishing the inequality

If both proper types from \(b\) are also rigid, the same
argument gives a square on the four ports. Otherwise
\(d_{bc}=d_{bd}=k\) by equal matching sums, and after swapping
\(c,d\) we have \(L_{bd}\ge k+1\). A longest proper \(bd\)
path followed by \(d,a,c\) gives \(M_{bc}\ge k+3\).

There are two paths from \(b\) to \(c,d\) meeting only at
\(b\) in \(X-a\) by Menger's theorem. Indeed deleting any
one vertex other than \(b\) still allows a path to one target,
since \(J-a\) is 2-connected and a path can stop at its first
target before using \(cd\). Prepending \(ac\) to the route
from \(c\) through \(b\) to \(d\) gives \(M_{ad}\ge 1+2k\).
Therefore \(G\ge 3A+1\) and \(B\ge A+1\), a contradiction.

## Equality with no dyadic cycle

Take a pentagon \(a,c,u,v,d,a\) and add a vertex \(b\) with
neighbors \(u,v\). The cap is the triangular prism. The only
cycle lengths in \(X\) are \(3,5,6\). In order \(ac,ad,bc,bd\),
\[
 d=(1,1,2,2),\qquad L=(1,1,3,3),\qquad M=(5,5,5,5).
\]
For instance \(a,d,v,b,u,c\) and \(b,u,v,d,a,c\) realize
the first and third unrestricted maxima, and reflection gives
the others. Thus \((A,B,G)=(3,4,10)\) gives equality.
