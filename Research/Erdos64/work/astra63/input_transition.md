# A strict two-path estimate with one prescribed input

Let \(X\) be a finite simple cell with distinct entry ports \(a,b\)
and exit ports \(c,d\). Assume \(ab,cd\) are absent, \(X+ab+cd\)
is 3-connected, and \(X\) has no square. No octagon exclusion is
needed. Write \(d_{ij}\) for the shortest proper length, with no
other port internal, and \(M_{ij}\) for the maximum unrestricted
simple length. Write \(R_{ij}\) for the maximum simple length
**avoiding the other input**, so the other exit is allowed.
Let \(A\) be the smaller matching sum of the four proper minima.

**Claim.** For either prescribed input \(i\),
\[
 \max\left\{\,\max_k M_{kc}+R_{id},\
               \max_k M_{kd}+R_{ic}\,\right\}
                         \ \ge\ 2A+1.
\]

## Proof

Name the prescribed input \(a\). Label the exits so the
[complementary charts](chart_ports.md) omit \(ac\) and \(bd\).
Set
\[
 u=d_{ac},\quad r=d_{ad},\quad p=d_{bc},\quad q=d_{bd}.
\]
The two chart traversals give
\[
              M_{ac}\ge r+q+p,\qquad M_{bd}\ge p+u+r.
\]
If \(R_{ad}\ge u+1\), the first bound suffices since
\((u+q)+(p+r)\ge2A\). Thus suppose
\[
                        r\le R_{ad}\le u.
\]

There is no simple \(a,d\) path through \(c\) in \(H=X-b\).
Its segment to \(c\) would already cost at least \(u\).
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
deleting \(v,d\) in the cap would strand \(K-v\), since
\(a\) is outside it. Take a simple \(v,c\) path in \(K\)
through \(h\), allowing \(h=c\). Its length is at least \(p\).
In fact, from \(b\) take \(bh\) and then the suffix to \(c\),
a proper path of length at least \(p\), and the original path
has at least one edge before \(h\). Prepending a shortest
\(a,v\) path in \(H\) gives
\[
                    R_{ac}\ge p+\operatorname{dist}_H(a,v).
\]
When \(v\ne a\), we are done by
\[
 M_{bd}+R_{ac}\ge 2(p+r)+(u-r)+1\ge2A+1.
\]

Suppose \(v=a\). The same reasoning on the entire portion
from \(a\) to \(d\) gives \(R_{ad}\ge q\). Indeed deleting
\(a,c\) in the cap forces an actual neighbor of \(b\)
in that portion off \(a\), and every site there lies on
an \(a,d\) path. We have
\[
 M_{bd}+R_{ac}\ge 2(p+r)+(u-r)+(R_{ac}-p).
\]
If the claim fails, equality forces \(p+r=A,\ u=r,\ R_{ac}=p\).
Thus \(R_{ad}=u=r\), and the first chart bound forces
\(p+r+q+u=2A\), so \(q=p\). But \(p=R_{ac}\ge u\) and
\(u=R_{ad}\ge q\). All four minima are equal. Both the
\(a,c\) and \(a,d\) paths in \(H\) are rigid, meaning all
simple paths for each pair have the same length.

Every block of the chain on either side of \(a\) is now rigid
between its chain ends, by varying that block alone. Internal
vertices of a block have all their \(H\)-edges in the block.
Any internal bivalent sees \(b\) in \(X\) by minimum degree
in the cap. Hence the
[rigid case of the punctured graph lemma](apex_width_one.md#rigid-parts)
with apex \(b\) rules out nonbridge blocks. Thus \(H\) consists
of two paths from \(a\) to \(c,d\) of the same length. At length
one all four cross edges form a square. At greater length the
two first sites after \(a\) both see \(b\), again a square.
This proves the claim.

## Consequence for a separator chain

At a pair use \(F_i,U_i\) for the clean and unrestricted longest
prefixes, and \(Z\) for the sum of the clean shortest lengths.
Write \(\Phi=\min F+\max U-2Z\) as in the
[disjoint transition](transition.md) and put
\(\Psi=U_a+U_b-2Z\).
Take \(i\) maximizing \(U_i\). Follow this unrestricted prefix
by the selected \(R\)-route, which avoids the other input.
Use a clean prefix at the maximizing \(k\) for the other
exit, appending its unrestricted \(M\)-route. These two
comparisons are separate and each concatenation is simple.
As \(Z'\le Z+A\), this gives
\[
             \Psi'\ge\Phi+1 .
\]
Extending two clean prefixes by a longest unrestricted matching
also gives \(\Psi'\ge F_a+F_b-2Z+G-2A\), with \(G\)
as in the [cell estimate](cell_two.md).
