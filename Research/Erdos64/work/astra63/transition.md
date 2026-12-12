# A two-path estimate through arbitrary disjoint cells

This gives a single propagation rule through arbitrarily many
changes of the shared vertex, regardless of the matching of
available chart types in intervening disjoint cells.

## The missing local alternative

Use a [cell](cell_two.md) \(X\) with four distinct ports
\(a,b\) on the left and \(c,d\) on the right. It has no
square, octagon, \(ab\) or \(cd\), and \(X+ab+cd\) is
3-connected. Use proper (no interior port) minima \(d_{ij}\)
and maxima \(L_{ij}\), and unrestricted maxima \(M_{ij}\).
Let \(A\) be the smaller sum of proper minima over the two
matchings, \(B\) the larger sum of proper maxima, and set
\(M=\max M_{ij}\), \(\ell=\min L_{ij}\).
Then
\[
                   \boxed{\max(M+\ell,B)\ \ge\ 2A.}
\]
The minimum here runs over **all four** types.

Suppose \(M+\ell<2A\). Use the [cut analysis](arbitrary_transition.md)
through its section on the residual cut. Relabel so
\[
  L_{ac}=\ell,\quad u=d_{ac},\quad p=d_{bc},\quad
  r=d_{ad},\quad q=d_{bd}.
\]
In particular \(p,r\ge\ell+1\). In \(X-\{b,d\}\) the union
\(T\) of the \(a,c\) paths is a chain of blocks. There
is exactly one component \(W\) off it, attached at one internal
site \(v\), and neither \(b\) nor \(d\) sees \(T\).
Both see \(W\), and \(T-v\) is connected.

We have \(\ell\ge u+1\). Otherwise each block of \(T\)
is rigid between its two chain ends, since its paths can be
varied independently. Internal sites of such a block have
degree at least three in the block except possibly \(v\).
Indeed these sites are not chain junctions and all edges in
the chain belong to \(T\). A nonbridge block would contradict
the [rigid case of the punctured graph lemma](apex_width_one.md),
using a fresh apex adjacent only to \(v\) if necessary.
A chain of bridges contradicts connectivity of \(T-v\).

Write \(x,y\) for the shortest \(a,v\) and \(c,v\)
lengths in \(T\) avoiding the other terminal. Write \(m,n\)
for the shortest \(v,b\) and \(v,d\) lengths with interiors
in \(W\). By the single attachment, \(p=y+m,\ r=x+n\).

Take a neighbor \(h\) of \(d\) in \(W\). Inside
\(W\cup\{v,b\}\) there is a \(v,b\) path through \(h\).
Indeed deleting one vertex leaves each component meeting a
surviving end, since deleting that vertex and \(d\) cannot
disconnect the cap. Apply the two-fan version of Menger.
The portion \(v\) to \(h\) has length at least \(n-1\)
by appending \(hd\), and the rest has length at least
\(q-1\) by prepending \(dh\). Precede this by the path of
length \(y\) from \(c\), which avoids \(a\). The result
is proper. Reversing roles gives the other inequality below.
\[
 \begin{split}
 L_{bc}&\ge y+n+q-2,\qquad L_{ad}\ge x+m+q-2,\\
 B&\ge p+r+2q-4\ge2(\ell+1)+2q-4
                 \ge 2(u+q)\ge2A .
 \end{split}
\]
The two long paths are used separately, so it causes no
problem if both use \(v\).

## The quantity to carry

At any cut pair in the [separator chain](separator_budget.md)
let \(U_i,F_i\) be the unrestricted and clean maximum path
lengths from the start to site \(i\) in the prefix. Clean
means avoiding the other member of the pair. Use \(Z\) for
the sum of the two shortest clean lengths and put
\[
                    P=\max_i U_i+\min_i F_i-2Z .
\]
It lies between the minimum and maximum of
\(c_i=U_i+F_i-2Z\). For the lower bound use a minimizer of
\(F\), and for the upper bound a maximizer of \(U\).

Across a disjoint cell, write primes for the outputs. We have
\(Z'\le Z+A\) by matching. Every unrestricted prefix extends
cleanly through any proper crossing from its end. A clean prefix
extends by any unrestricted crossing from that end. Thus
\[
 \min F'\ge\max U+\ell,\qquad
 \max U'\ge\min F+M.
\]
For a second comparison extend **both unrestricted** prefixes
by the proper matching attaining \(B\). This gives
\[
 \max U'+\min F'\ \ge\ F'_c+F'_d
          \ \ge\ U_a+U_b+B\ \ge\ \max U+\min F+B .
\]
It follows from the boxed bound that \(P'\ge P\), with no
restriction on the input site or on the previous cell.

Across an overlap \(\{a,w\},\{z,w\}\) with interior vertices
use \(D\) for the shortest \(a,z\) length avoiding \(w\).
Each of the three pairs has a [proper path](turn_charge.md)
of length at least \(D+1\). Follow either unrestricted prefix
to the new site \(z\) by the corresponding proper path.
From a clean prefix at \(a\) either output can be reached
cleanly by such a path. No other old sites are used. Hence
\[
 \max U'\ge\max U+D+1,\qquad \min F'\ge\min F+D+1,
 \qquad Z'\le Z+D .
\]
So \(P'\ge P+2\). Across an elementary overlap just keep the
stationary paths and extend the others by the moving edge.
Then \(P'\ge P-2\).

## The resulting theorem

Let \(H\) be finite and simple without squares or octagons,
with distinct nonadjacent terminals \(s,t\) and \(H+st\)
3-connected. Let \(d,b\) now denote the shortest and longest
physical lengths between them. For \(d\ge3\), take the maximal
chain with boundary neighborhoods as in the
[arbitrary-degree theorem](many_exits.md#consequence-for-a-terminal-graph).
Suppose there is an interior pair and the first and last interior
pairs are disjoint from the respective end neighborhoods.
Among transitions **between interior pairs** count \(m\)
overlaps with interior vertices and \(e\) elementary overlaps.
Then
\[
                         b-2d\ge 1+m-e .
\]
In particular every sequence with \(e\le m\) gives the strict
detour. The shared vertex can change freely and the intervening
disjoint steps are unrestricted.

Indeed at the first interior pair both \(c_i\ge1\) from the
left, so \(P\ge1\). At the last interior pair at least one
\(c_i\ge P\ge1+2m-2e\) from the left and both \(c_i\ge1\)
from the right. Join at this site, using unrestricted with
clean in each order, and use the two clean shortest joins
for the distance bound. This gives
\(2(b-2d)\ge 2+2m-2e\).
With no interior pairs use the single-interval theorem instead.
These are sufficient conditions for a detour and retain the
3-connected completion hypothesis.
