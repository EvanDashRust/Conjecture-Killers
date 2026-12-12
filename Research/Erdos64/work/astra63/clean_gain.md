# A gain when a longest prefix arrives clean

Take the [disjoint cell](transition.md) with ports \(a,b\)
and \(c,d\), missing edges \(ab,cd\), no squares or octagons,
and 3-connected completion by those edges. In addition to
\(d_{ij},L_{ij},M_{ij},A\), write \(S_{ij}\) for the longest
path from \(i\) to \(j\) avoiding the **other output** only.
The other input can occur internally.

**Theorem.** With \(\Phi=\max U+\min F-2Z\) as in
[the transport proof](transition.md), if \(\max U=\max F\)
before the cell, then \(\Phi'\ge\Phi+1\) after the cell.

## A rigidity observation

In a 2-connected block with distinct ends, suppose all paths
between its ends have one length, and all bivalent sites other
than its ends and at most **one** exceptional internal site see
one additional apex. If the block and these links have no
square, this is impossible.

Indeed, take such a block of least order. A direct end edge
is impossible. Two internally disjoint end paths have common
length \(k\ge3\) by square exclusion. A connector between
their interiors off the paths gives two paths of total length
strictly greater than \(2k\) by switching in opposite directions.
Thus there are at least two components after deleting the ends.
Each together with the ends forms a chain of blocks between
them, since every vertex lies on a simple end path by
2-connectivity. Each constituent nonbridge block would have
the same rigidity and inherit the apex condition at internal
sites, contradicting leastness. Hence the chains are simple
paths of length \(k\). Among the two paths the two first
internal sites cannot both see the apex, and neither can the
two last internal sites. These are disjoint pairs, impossible.

Now if \(S_{ac}=d_{ac}\) **and no \(a,c\) path in
\(X-d\) uses \(b\)**, we claim \(ad\) is present
and \(d_{ac}\le2\). The graph \(X-d\) becomes 2-connected
on adding \(ab\) since it is the cap minus \(d\). Thus
\(X-d\) is a chain of blocks from \(a\) to \(b\).
It is connected by deletion of the added edge, and every
edge belongs to an \(a,b\) path by taking a cycle with the
added edge. On the block chain from \(a\) to \(c\) every
path choice is rigid. Any nonbridge block there has all
internal bivalents joined to \(d\), except possibly the site
of attachment of the continuation towards \(b\) or \(b\)
itself if the continuation is empty. There is at most one
such site by the chain structure. This contradicts the
observation. Thus only bridges occur, and the chain from
\(a\) to \(c\) is an initial segment of the chain from
\(a\) to \(b\). The degree requirement at \(a\) gives
\(ad\), and every internal vertex of the segment must also
see \(d\). Three consecutive neighbors of \(d\) give a
square, proving the claim. We can exchange \(a,b\).

To check the avoidance premise, abbreviate the proper minima
as \(u,p,r,q\) in order \(ac,bc,ad,bd\). Certainly
\(S_{ac}\le p\) suffices, by taking the suffix starting
at \(b\). Also, when \(S_{ac}=u\), the inequalities
\(r>u,\ q\ge u\) suffice. In fact no neighbor \(h\) of
\(d\) can occur on an \(a,c\) path in \(X-d\). If
\(b\) has not yet occurred through \(h\), use the prefix
to \(h\) and edge \(hd\) to contradict \(r>u\).
Otherwise the part from \(b\) to \(h\) and that edge
contradict \(q\ge u\), since the prefix before \(b\)
costs at least one and the suffix from \(h\) costs at least
one. Here \(cd\) is absent. If some such path used \(b\),
then \(c\) would be in the last block towards \(b\), off
its junction with earlier blocks. Every vertex of \(X-d\)
would lie on an \(a,c\) path by the block chain, impossible
since \(d\) has a neighbor in \(X\).

## Using complementary charts

Let \(F_a=\max U\), \(F_b=\min F\), and suppose \(F'_c\)
is the smaller output clean maximum. Put
\[
 u=d_{ac},\quad p=d_{bc},\quad r=d_{ad},\quad q=d_{bd},
 \qquad \delta=|u+q-p-r|.
\]
Let \(M=\max M_{ij}\) and \(M_a=\max_j M_{aj}\).
If the theorem fails, the comparisons
\[
 F'_c\ge\max(F_a+S_{ac}, F_b+S_{bc}),\qquad
 \max U'\ge\max(F_b+M,F_a+M_a),\qquad Z'\le Z+A
\]
give
\[
               M+S_{ac}\le 2A,\qquad M_a+S_{bc}\le 2A.
\]
The [chart lemma](chart_ports.md) supplies complementary
omissions. Each omitted pair has an unrestricted path of
length at least \(2A+\delta\) minus its proper minimum.

If the omissions are \(ac,bd\), using \(M_{ac}\) in
both comparisons gives \(u\le S_{ac}\le u-\delta\) and
\(p\le S_{bc}\le u-\delta\). Thus \(\delta=0\) and
using \(M_{bd}\) gives \(q\ge u\). If \(p<u\), then
\(r=u+q-p>u\). In either case one of the two avoidance
tests applies. The rigidity observation gives \(r=1\). Then
\(u+q=p+1\) forces \(q=1,p=u\), and \(S_{bc}=p\).
Both sides are rigid. At length one the ports make a
square, and at length two the two internal neighbors of
\(c\) on the bridge chains both see \(d\), again a square.

For omissions \(ad,bc\), using \(M_{bc}\) and \(M_{ad}\)
respectively gives
\[
       u\le S_{ac}\le p-\delta,\qquad
       p\le S_{bc}\le r-\delta .
\]
If \(S_{ac}=u\) then \(r=1\), forcing \(p=u=1\)
and \(\delta=0\), hence \(q=1\), a square. So
\(S_{ac}\ge u+1\) and \(q\ge p+r-u-\delta\ge r+1\).
Also \(S_{bc}>p\), since equality would give \(q=1\)
by the second avoidance test with inputs swapped
(\(q>p,\ r\ge p\)) and rigidity.
In particular \(S_{ac}<r\).

## The continuation to the other input

No \(a,c\) path in \(X-d\) uses \(b\), since its final
segment would cost at least \(p\). Nor can it contain a
neighbor of \(d\). Otherwise its prefix up to that neighbor
and the edge to \(d\) would give a proper path of length
at most \(S_{ac}<r\), since \(cd\) is absent.

Thus the union \(T\) of the \(a,c\) paths in \(X-d\) is
an initial chain of whole blocks in the chain from \(a\)
to \(b\). The continuation towards \(b\) attaches at a
single site \(v\) of \(T\). It cannot be \(c\), since
deleting \(c,b\) in the cap would isolate the part at \(a\)
from \(d\). A shortest proper \(a,d\) path must go via
\(v\), so \(r=x+n\), where \(x\) is the shortest
\(a,v\) length in \(T\) avoiding \(c\), and \(n\)
the shortest \(v,d\) length through the continuation avoiding
\(b\). These choices are independent and \(n\ge1\).

Every neighbor \(h\) of \(d\) in \(X\) lies in that
continuation beyond \(v\) and differs from \(b\) as \(q>1\).
Take a \(v,b\) path through \(h\) there, possible by
the block chain. The part before \(h\) costs at least
\(n-1\) and the rest at least \(q-1\), by attaching
\(hd\) to each separately. Precede this path by a path from
\(c\) to \(v\) in \(T\), costing at least one. This gives
\[
                S_{bc}\ge n+q-1\ge n+r> r,
\]
a contradiction. This proves the theorem.
