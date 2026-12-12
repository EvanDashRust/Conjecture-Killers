# The sharp two-unit gain for a prescribed input

Keep the notation and square exclusion of the
[one-unit proof](input_transition.md). No octagon exclusion
is needed. For either prescribed input \(i\),
\[
 \boxed{\displaystyle
 \max\left\{\,\max_k M_{kc}+R_{id},\
               \max_k M_{kd}+R_{ic}\,\right\}
                         \ \ge\ 2A+2.}
\]
Here \(R\) allows the other exit and avoids the other input.
All the lengths refer to physical paths in \(X\).
In particular the same prefix comparison gives
\(\Psi'\ge\Phi+2\).

## The first block

Name the prescribed input \(a\). Label the exits so the
[complementary charts](chart_ports.md) omit \(ac\) and \(bd\).
Set
\[
 u=d_{ac},\quad r=d_{ad},\quad p=d_{bc},\quad q=d_{bd},
 \qquad \delta=|u+q-p-r|.
\]
The two chart traversals give
\[
              M_{ac}\ge r+q+p,\qquad M_{bd}\ge p+u+r.
\]
If the claim fails, using \(u+q+p+r=2A+\delta\) gives
\[
             r\le R_{ad}\le u+1-\delta,\qquad
             u\le R_{ac}\le q+1-\delta.                  \tag{1}
\]

There is no simple \(a,d\) path through \(c\) in \(H=X-b\).
Its segment to \(c\) would cost at least \(u\) and its
remaining segment at least two since \(cd\) is absent.
The graph \(H\) is a chain of blocks from \(c\) to \(d\),
counting bridges as blocks. Indeed \(H+cd\) is 2-connected,
so every component after deleting a vertex of \(H\) contains
a surviving end, and \(H\) itself is connected.

The first block \(K\) at \(c\) ends at a junction \(v\ne d\)
with the rest. Otherwise a single 2-connected block would give
the forbidden \(a,d\) path through \(c\), by a two-fan from
\(c\) to \(a,d\). A single bridge cannot contain three sites.
Likewise \(a\notin K-v\), since a path from \(a\) through
\(c\) to \(v\) in this block could continue to \(d\).
Here a nonbridge block again supplies the two-fan.

Some site \(h\) of \(K-v\) sees \(b\) in \(X\). Otherwise
deleting \(v,d\) in the cap \(J=X+ab+cd\) would strand \(K-v\),
since \(a\) is outside it. Take a simple \(v,c\) path in \(K\)
through \(h\), allowing \(h=c\). Its length is at least \(p\).
In fact, from \(b\) take \(bh\) and then the suffix to \(c\),
a proper path of length at least \(p\), and the original path
has at least one edge before \(h\).
Prepend a **longest** simple \(a,v\) path in \(H\), of length
\(t\) (zero when \(a=v\)). It misses \(K-v\). Thus
\[
                        R_{ac}\ge p+t.                  \tag{2}
\]

## Using rigidity only after excluding the other exit

We recall the rigid-block argument with one exceptional site.
In a 2-connected block with two specified ends, assume that all
internal bivalents except possibly one see a common exterior
vertex, and that the block with these links has no square.
The simple paths between the ends cannot all have the same length.

Indeed take a smallest counterexample. A direct edge between the
ends has a longer alternative. Otherwise two internally disjoint
paths between the ends have the same length at least three by
square exclusion. A connector between their interiors, internally
off both, would increase the total length by twice its length
upon switching the two paths. Thus the deletion of the ends gives
at least two components. Each together with the ends is a chain
of blocks from one end to the other by 2-connectivity of the
original block. Every constituent nonbridge block would be a
smaller counterexample since path choices concatenate independently
and degrees at its internal sites are retained. The chains are
therefore simple paths. On two such paths the first internal
sites cannot both see the exterior vertex, nor can the last
internal sites. These pairs are disjoint, impossible with just
one exception.

In particular, if **all** \(a,d\) paths in \(H\) have length
\(r\), then \(bd\) is present and \(r\le2\). Start at \(d\)
and go to \(a\) on the block chain of \(H\). Any nonbridge block
encountered would be rigid. Its internal bivalents see \(b\)
except possibly the single attachment of the continuation
towards \(c\) or \(c\) itself. The rigid-block argument rules
this out. Hence the chain starts at \(d\) with a path to \(a\),
all sites before \(a\) seeing \(b\) by degree. Three such
consecutive sites give a square. The corresponding assertion
for rigidity to \(c\) gives \(bc\).

Suppose \(R_{ad}=r\). All \(a,d\) paths in \(H\) avoid \(c\)
by (1), so they are indeed rigid and \(q=1\).
Then (1) and (2) imply \(u,p\le2-\delta\).
If \(\delta=1\), then \(u=p=1\) and \(r=1\) by (1),
inconsistent with \(\delta=1\). Thus \(\delta=0\).
For \(u=1\) both \(p,r\) must be one, a square.
For \(u=2\), (1) gives \(R_{ac}=u=2\), and a path in
\(H\) through \(d\) costs at least three. Hence all \(a,c\)
paths there are rigid, forcing \(p=1\) and thus \(r=2\).
The internal sites on the two length-two paths from \(c,d\)
to \(a\) both see \(b\). If distinct they make a square through
\(a,b\). If identical they make a square through \(c,b,d\).
Thus
\[
                      r+1\le R_{ad},\qquad r\le u-\delta. \tag{3}
\]

## The articulation at the prescribed input

Since \(q-p\le r-u+\delta\), (1)–(3) yield
\[
                       t\le q+1-\delta-p\le r-u+1\le1 .
\]
Thus \(a\) separates \(c\) from \(d\) in \(H\). If \(t=0\)
this is the junction \(v=a\). If \(t=1\), the only simple
\(a,v\) path is the edge, so \(av\) is a bridge and \(a\)
is the next junction.

The \(bd\)-omitting chart uses the order \(b,c,a,d\). Its
first two channels after leaving \(b\) are confined to the
\(c\)-side up to \(a\), since they cannot pass through \(a\)
earlier. Consequently its last channel can be replaced by any
\(a,d\) path in \(H\), giving
\[
                          M_{bd}\ge p+u+R_{ad}.
\]
Hence
\[
  2A+1\ \ge\ M_{bd}+R_{ac}
       \ \ge\ 2(p+r)+(u-r)+(R_{ad}-r)+(R_{ac}-p).
\]
All three differences are nonnegative and the middle one
is positive by (3). Therefore \(u=r\), \(R_{ad}=r+1\)
and \(R_{ac}=p\). Also \(\delta=0\) by (3), so \(p=q\).

On each side of \(a\) in \(H\) there is a neighbor of \(b\).
For the \(c\)-side delete \(a,d\) in \(J\), and for the
\(d\)-side delete \(a,c\). Every such neighbor lies on a
path from \(a\) to the corresponding exit. Just as for (2),
this gives \(R_{ad}\ge q\) and \(R_{ac}\ge p\). Now
\(u\le R_{ac}=p=q\le R_{ad}=u+1\).
If \(p=u\), then \(R_{ac}=u\) forces rigidity since \(a\)
separates \(c,d\), so an \(a,c\) path in \(H\) cannot use
\(d\). Therefore \(p=1\), and all four unit edges give a
square. Thus \(p=q=u+1\) and **both** side bounds are equalities.

Take one neighbor of \(b\) on each side. Each must be
adjacent to \(a\), since two or more edges from \(a\)
to that neighbor on the selected path would give strict
inequality in the comparison with the path starting at
\(b\). The two neighbors therefore give a square through
\(a,b\), finishing the proof.

## Sharpness

Take a triangle \(a,h,k\) with edges \(hc,kd,bc,bd\).
Its cap is the triangular prism. The cell has cycles only
of lengths three, five and six. Here \(A=3\),
\(R_{ac}=R_{ad}=3\) and both unrestricted column maxima
are five, by the path \(a,h,k,d,b,c\) and its reflection.
