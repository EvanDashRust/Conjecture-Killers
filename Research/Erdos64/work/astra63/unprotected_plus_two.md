# Two units at a prescribed input with a 2-connected cap

Let \(X\) be a finite simple square-free disjoint interval with
input pair \(a,b\) and output pair \(c,d\), omitting \(ab,cd\).
Assume its cap \(J=X+ab+cd\) is 2-connected. Require that
the only sets of at most two vertices meeting every crossing
of the two sides in \(X\) are the whole sides. All sites
off the four ports have degree at least three.

Use the following local hypothesis for a connected nonempty
set of interior vertices whose neighborhood outside it
consists of exactly two sites. Take the minimum \(k\)
and maximum \(T\) of the paths between those sites with
nonempty interior in the set. Require \(T\ge2k-1\).
This includes sets attached at a nonport. In a disjoint
interval of the [least narrow graph](core_detour.md)
this holds when all incident edges of the interior sites
are retained, by the two-contact comparison
in [three port sums](three_port_sums.md#two-elementary-facts).
This also gives \(T-k\ge3\) by the elementary bound below.
A direct edge by itself has \(T=k=1\)
and is treated separately below.

With the notation of [the one-unit bound](unprotected_input.md),
write \(d_{ij}\) for shortest proper lengths (avoiding the
other two ports), \(M_{ij}\) for unrestricted maxima and
\(R_{ij}\) for maxima avoiding only the other input. Put
\(A=\min(d_{ac}+d_{bd},d_{ad}+d_{bc})\).
For either prescribed input, say \(a\), we have
\[
 \max\bigl\{\max_{i\in\{a,b\}} M_{ic}+R_{ad},\
             \max_{i\in\{a,b\}} M_{id}+R_{ac}\bigr\}
                 \ \ge\ 2A+2 .
\]
In particular the [two-unit transport](input_plus_two.md)
for \(\Psi'\ge\Phi+2\) holds under these hypotheses.
The proof does not require that deleting a port preserve
2-connectivity.

## Six edges inside a two-contact piece

A nonempty connected interior with exactly two exterior
neighbors in the cap, having all its degrees retained, supplies
a path between them of length at least six with interior in
the piece. Only square exclusion and the degree and cap
conditions are needed. Take a smallest offending interior
and a longest such path \(P\), with \(m\le5\) edges.
Any component of the interior off \(P\) must see at
least two sites of \(P\) by 2-connectivity of the cap.
Two such sites cannot be consecutive by maximality. At
distance two any path between them through that component
would either make the original path longer or give a
square. Thus the attachments are pairwise at least three
apart. There can be only two. This strictly smaller interior
would then supply a path of at least six edges replacing
a segment of at most five, impossible.

Hence all sites of the piece lie on \(P\), labeled
\(0,1,\ldots,m\). Each internal site needs a chord.
Chords spanning three edges are forbidden by squares, as
are two chords of span two whose starting indices differ
by one. For \(m=2\) the middle site has no chord. For
\(m=3,4\) site 1 needs the chord to 3 and site 2 needs
an incompatible chord to 0 or 4. For \(m=5\) the only
way to provide chords at 2 and 3 is \(02,35\).
Sites 1 and 4 then require \(15,04\), giving the square
\(0,1,5,4,0\). This proves the bound.

In particular \(T-k\ge3\) when \(k\le3\), and for
\(k\ge4\) the same follows from \(T\ge2k-1\).

## The first junction

Use [complementary charts](chart_ports.md), naming the
exits so the traversals \(a,d,b,c\) and \(b,c,a,d\)
exist. Write
\[
 u=d_{ac},\quad r=d_{ad},\quad p=d_{bc},\quad q=d_{bd},
 \qquad \delta=|u+q-p-r|,\qquad U=R_{ac},\quad V=R_{ad}.
\]
Assume the asserted maximum is at most \(2A+1\).
Since \(M_{ac}\ge r+q+p\) and \(M_{bd}\ge p+u+r\),
\[
          r\le V\le u+1-\delta,\qquad
          u\le U\le q+1-\delta.                           \tag{1}
\]
Thus no \(a,d\) path in \(X-b\) visits \(c\), since
its prefix to \(c\) would cost at least \(u\) and at
least two edges would follow.

Use the [trimmed chain](unprotected_input.md#the-trimmed-chain)
\(H\) of all \(c,d\) paths in \(X-b\). It contains \(a\)
and consists of blocks in order from \(c\) to \(d\).
Every component off it in \(X-b\) attaches at just one
site of the chain and also sees \(b\). Call an edge to
\(b\) or a transit to \(b\) through one such component
a contact. The first block \(C\) at \(c\) meets the
remaining blocks at a junction \(v\) with \(a\notin C-v\).
Otherwise the two-fan at \(c\) gives the forbidden path
through \(c\). The traversal \(b,c,a,d\) supplies a
contact at some \(h\in C-v\), since its \(c,a\)
portion uses \(v\).

Put \(t=\max |P|\) for \(a,v\) paths in \(H\), zero
when \(a=v\). For this contact with lengths \(k,T\),
the [two local orders](unprotected_input.md#recovering-the-loss-at-a-contact)
give
\[
 U\ge t+1+p-k,\qquad M_{bd}\ge p+T-k+u+r.
\]
Indeed follow a longest \(a,v\) route by a path in \(C\)
through \(h\) to \(c\). The \(h,c\) portion could follow
the short contact. For the other bound use the long contact,
then \(h,c,v\) in that order, and continue through \(a\)
to \(d\). The initial \(b,c\) segment costs at least
\(p+T-k\) since the contact alone can be varied.
Both orders exist by a two-fan in a nonbridge block, with
the evident edge or \(h=c\) cases.

Adding and using \(p+r\ge A\) gives
\[
                 u-r+t+(1+T-2k)\le1 .
\]
Consequently \(t\le2\), since \(u-r\ge\delta-1\).
If \(t=2\), we must have \(r=u+1\) and \(V=r\),
so every \(a,d\) path in \(H\) has the same length.

In all cases \(a\) separates \(c,d\) in \(H\).
Otherwise \(a\) is internal to a nonbridge block after
\(C\). Such a block contributes at least two to \(t\),
so \(t=2\), it starts at \(v\), and all its \(v,a\)
paths cost at most two. It is a triangle. Indeed two
internally disjoint paths of length two would be a square,
so \(va\) is present and there is just one other route,
and every vertex lies on a route. In this triangle there
are paths of two distinct lengths from \(a\) to the
junction towards \(d\), or to \(d\) if it is the last
block. Extending them contradicts \(V=r\).

## Eliminating all noncentral branches

Let \(D\) be the last block at \(d\) with junction
\(y\) towards \(a\), possibly \(y=a\).
The traversal \(a,d,b,c\) gives a contact in \(D-y\),
since the first channel uses \(y\). We already have one
in \(C-v\).

The order \(a,d,b,c\) is now available using **any**
contact on the \(c\)-side of \(H-a\) as the beginning
of the last channel. Follow the chain from \(a\) to \(y\),
go through \(d\) to the chosen contact site in \(D-y\),
use that contact to \(b\), then the specified contact
and a path to \(c\) within its side. The order inside
\(D\) follows by a two-fan at \(d\), allowing a contact
at \(d\) itself. The two sides and contact interiors are
disjoint. By reflection \(a,c,b,d\) is available with
any contact on the \(d\)-side as the beginning of its
last channel. This is where the new separation at \(a\)
is used.

The respective excesses of these traversals above
\(r+q+p\) and \(u+p+q\) are at most
\[
             u-r+1-\delta,\qquad r-u+1-\delta ,
\]
by the assumed upper bound paired with \(V\ge r\)
and \(U\ge u\), respectively. Thus
\(|u-r|+\delta\le1\) and each excess is at most two.
A nonedge contact can be varied by at least three.
Since the version using the shortest contact already
costs at least the indicated sum of minima, this is
impossible. All contacts away from \(a\) are edges.

## The remaining equalities

The reflected traversal also gives \(U\le r+1-\delta\).
The first-block comparison on each side, now with unit
contacts, yields \(U\ge p\) and \(V\ge q\). Moreover
\[
                      M_{bd}\ge p+u+V .
\]
Indeed in the traversal \(b,c,a,d\) the part up to \(a\)
uses only a contact and the \(c\)-side, so a longest
\(a,d\) path in \(H\) can finish it.

If \(V=r\), the entire \(a,d\) side is rigid between
its ends, so it consists only of bridges. Otherwise a
nonbridge block on it would be rigid between its two chain
ends, since choices of paths in different blocks concatenate.
All bivalent sites internal to such a block see \(b\)
by degree and the exclusion of nonedge contacts there.
This contradicts the [rigid-block lemma](apex_width_one.md#rigid-parts),
which uses only square exclusion here. The end contact in
\(D-y\) is therefore \(bd\), giving \(q=1\). Similarly
\(U=u\) implies \(p=1\).

If \(\delta=1\), then \(u=r\), \(U=u\) and \(V=r\),
hence \(p=q=1\), contradicting \(\delta=1\).
Thus \(\delta=0\). If \(r=u+1\), then \(V=r\)
and \(q=1\), contradicting \(q=p+1\). The reflected
case is identical. Hence \(r=u\) and \(p=q\).

Suppose one side is rigid, say \(V=r\). Then \(p=q=1\),
so \(u\le U\le2\) by (1). If \(u=1\) the four
edges give a square. Otherwise both sides are rigid of
length two. The two distinct middle sites both see \(a\)
and \(b\), giving a square again. The same conclusion
holds with the sides exchanged, using the reflected chart
\(b,d,a,c\) for \(V\le p+1-\delta\). This chart uses
the end contact in \(D-y\), then \(d,y\) towards \(a\),
and continues along the other side.

Finally \(U=V=u+1\). The inequality
\(2A+1\ge M_{bd}+U\ge p+u+V+U\) forces \(p\ge u+1\).
Thus \(p=q=U=V\). On the \(c\)-side choose an end
contact at \(h\in C-v\). On an \(a,c\) route through
\(h\) the part from \(h\) to \(c\) has length at
least \(p-1\), since it could follow \(bh\).
Hence \(ah\) is an edge. The end contact on the other
side similarly has its site adjacent to \(a\). These two
sites are distinct and both see \(b\), the final square.
