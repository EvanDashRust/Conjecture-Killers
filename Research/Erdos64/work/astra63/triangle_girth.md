# Expansion for high-girth quotients by disjoint triangles

Use the [one-defect minimum](explicit_girth.md), allowing
\(N=\infty\). Set
\[
             T=2^{104},\qquad p=2^{90},\qquad C=2^{2p}.
\]

**Theorem.** Let \(G\) be a finite simple dyadic-cycle-free graph
of order at most \(N\). Partition a vertex set \(U\) into
\(u\) singletons or actual triangles, with at most one edge
between each two parts. Suppose the simple quotient of \(G[U]\)
has girth at least \(T\), allowing a forest. If \(Z\) is the
set of distinct physical neighbors outside \(U\) and \(b\)
counts the vertices of \(U\) of degree below three in \(G\), then
\[
                       u\le C(|Z|+b).
\]
In particular \(|U|\le3C(|Z|+b)\). There is no upper degree
bound on the quotient or on \(G\).

For comparison the earlier
[bounded-region theorem](../shore_push/ContractedPhysicalRegions.md)
permits much more general internal graphs and assumes bounded
quotient degree and a global minimum-degree hypothesis. Here
the explicit local bound permits arbitrary boundary multiplicity,
including at arbitrarily high degree. We adapt the
[high-girth deletion argument](explicit_girth.md) on the quotient.
Both the entropy argument and the [switches](triangle_switches.md)
use physical lengths, including all triangle turns.

## Deleting high-degree sites

Call the parts sites. Suppose \(u>C(|Z|+b)\). Keep every
triangle internally and retain an inclusion-minimal family of
other edges meeting \(U\) which preserves degree at least
three at all required physical vertices there. Each retained
edge can be charged to a required vertex whose degree is
exactly three. Thus there are at most \(3u\) such edges,
since a single site has total external requirement three
or less, whether a singleton or a triangle.

Measure site degree by the total number of retained external
incidences including edges to \(Z\). Summing dyadic thresholds
as in [the high-degree reduction](explicit_girth.md#removing-hubs-and-boundary-vertices),
choose \(D\in\{2^2,\ldots,2^{p+1}\}\) so that the sites
\(X\) of degree above \(D\) satisfy \(D|X|\le12u/p\).
Indeed the sum of thresholds below a degree is less than
twice that degree and the degree sum is at most \(6u\).
Let \(Y\) consist of \(Z\) and **all physical vertices** at
sites in \(X\), so \(y=|Y|\) satisfies \(Dy<37u/p\).
Let \(F\) be the remaining quotient, of maximum degree
at most \(D\).

For each \(j=1,\ldots,35\) take a maximal family of physical
paths of length \(2^j\) between distinct vertices of \(Y\)
with pairwise disjoint interiors outside \(Y\) at sites of
\(F\). Endpoints can repeat. Use only retained edges and
triangle edges. Parallel paths give a forbidden dyadic.
The simple graph of paths on \(Y\) has no dyadic cycle,
by multiplication of lengths on lifting. Since \(y<u\le N\),
every nonempty subgraph has a vertex of degree at most two.
Thus at most \(2y\) paths occur in each family.

Put into \(B\) all sites of \(F\) containing an interior
vertex of a packed path or a physical vertex deficient in
\(G\). Then
\[
 |B|\le2^{37}y+b,\qquad D|B|<2^{-47}u.
\]
In particular, no physical path of these lengths through
sites of \(F-B\) can connect two hub vertices of \(Y\).
If the two hub ends coincide and length is at least four,
the corresponding simple cycle is forbidden as well.

Every site of \(F-B\) has lost at most one edge to \(Y\).
Indeed two such edges at a common socket give a two-edge
path between distinct hubs. At different sockets they give
a four-edge path or cycle using the third corner. Thus every
site off \(B\) has degree at least two in \(F\). We now bound
the number of residual degree-two sites.

## A walk that records physical lengths

Expand each triangle of \(F\) to a star with one new center
and one leaf for each corner that has an external edge in
\(F\). Attach those external edges at the corresponding leaves,
called sockets. Keep singleton sites unchanged. Call this walk
graph \(K\). It has at most \(6u\) edges and the sum of degrees
over the vertices of any one site is at most \(D+6\).
Replace \(B\) by its full preimage when discussing the walk.

Off \(B\), mark the following vertices in \(K\).

* Mark a singleton of degree two.
* Mark the center of every two-leaf star.

Each mark has degree two. Every site of quotient degree two
off \(B\) supplies one mark. Indeed before deleting \(Y\) each
triangle off \(B\) had an external edge at each of its corners.
Losing at most one edge leaves at least two live sockets,
and if only two external edges remain it leaves exactly two.
The dead corner of any two-leaf star had an edge to \(Y\).
Likewise a marked singleton has an edge to \(Y\).
Every walk vertex off \(B\) has degree at least two and the
only unmarked vertices of degree two there are sockets with
one external edge. Therefore among three consecutive unmarked
vertices on a nonbacktracking walk off \(B\), at least one
has degree at least three. Otherwise the middle one would be
a socket with one of its two walk neighbors a star center.

Any nonbacktracking segment in \(K-B\) of length less than
\(T\) is simple and visits each site in a single passage.
Indeed inside sites the stars are trees. The sequence of
external edges cannot backtrack since those edges are unique
and an internal return would backtrack in a tree. A repeated
site on that sequence would thus yield a quotient cycle of
length below \(T\).

A segment of positive length between marks in this range
can be extended to physical hub ends. Every **internal** star
center gives a passage between different sockets. Its two walk
edges can be realized by two physical edges through the third
corner, or shortened by one. At a marked endpoint which is a
star center, replace the walk edge from its live socket by the
single physical edge from that socket to the dead corner.
In either endpoint type add just the one edge to \(Y\).
Consequently a segment of walk length \(l\) with \(a\) internal
star centers realizes all lengths
\[
                        l+2-a,\ldots,l+2
\]
between hub ends. The end sites are distinct, the interior
is off \(Y\), and the construction is simple even when equal
hub ends close it into a cycle. None of these lengths can be
\(2^j\) for \(2\le j\le35\).

## Allowing extra walk steps

Take the stationary nonbacktracking walk on \(K\), reversing
at leaves, with uniform directed-edge law. There are edges
since most sites are off \(B\). Use the vertex window
\([-H,H]\), where \(H=2^{34}+1\), and condition on the event
\(E\) that the whole window avoids \(B\) and time zero is
marked. Assume \(E\) has positive probability.

For each of 32 radii \(r=2^i-1,\ 3\le i\le34\), on each
side of zero allow distance \(r\). Also allow distances
\(r+1,r+2\) on that side if there are at least two star
centers at distances strictly between zero and \(r\) there.
Call this the extra condition for that side and radius.
The window length is far below \(T\).

There cannot be marks at allowed positions on both sides
for the same radius. Indeed, with extra distances \(j,k\)
from zero to two, the walk segment between them would lift to
length \(2^{i+1}\) by shortening \(j+k\) internal star turns,
using the available turns separately on their respective
sides. Thus one side has no marks among its allowed positions.
If the extra condition holds there, one of those positions
has degree at least three by the three-vertex observation.
If it fails and the lone position has degree two, this is an
unmarked socket. One of the two adjacent times on that side
is then a star center. Such failures occur for at most two
radii per side. The witness centers for different radii are
distinct, and at any third failure the two earlier centers
would certify the extra condition.

In total, at least 28 radii have an allowed position of degree
at least three on one side or the other. Under \(E\) the
vertex window has reversal symmetry by the stationary
edge law and the equal interior factors for the reversed
walk. Thus the expected number of such positions on the
negative side is at least fourteen. Positions for different
radii never overlap.

## Forced transitions and degree deficit

The negative-side extra condition is monotone in the radius.
Partition \(E\) according to the first radius where it holds
there, including the possibility of none. This gives at most
33 classes. In each class the negative allowed times are
fixed. At **every** such time the next edge is determined
by the prefix under this conditioning. Include the incoming
edge at time \(-H\) in the prefix. Indeed two positive-probability
continuations departing by different edges would give a
nonbacktracking segment from one marked time zero through
the divergence to the other marked time zero. It has length
\(2(r+j)<T\) where \(0\le j\le2\) is the allowed extra distance.
When \(j>0\), the two continuations together supply at least
four internal star centers. The physical length \(2^{i+1}\)
is therefore obtained by shortening \(2j\) turns, impossible.

For each positive-probability class \(E_c\) the expected
base-two log of the conditional path probability divided by
the original probability is \(\log_2(1/\Pr(E_c))\).
Factor the ratio into successive conditional ratios as in
[the entropy proof](explicit_girth.md#removing-hubs-and-boundary-vertices).
Each prefix contributes a nonnegative expected log ratio by
Jensen's inequality for the inverse ratio. At a forced transition
from a site of degree at least three the contribution is at
least one bit. Average over classes with weights
\(\Pr(E_c\mid E)\). The preceding count thus gives
\[
       14\le \log_2(1/\Pr(E))+\log_2 33 ,
       \qquad \Pr(E)<1/256 ,
\]
since the class entropy is at most \(\log_2 33\).

The probability of a marked time zero is at most this event
probability plus the union bound for hitting \(B\). Multiplying
by twice the edge count of \(K\), and using degree two at
marks, gives
\[
   \#\{\text{marks}\}
   \le 6u/256+(2H+1)(D+6)|B|/2 <0.025u .
\]
Here \(2H+1<2^{36}\), \(D+6\le3D\), and
\(D|B|<2^{-47}u\). Hence
\[
   \Phi(F)=\sum_v(3-\deg_F(v))_+
          \le0.025u+3|B|,\qquad
   L(F)=\Phi(F)-0.06|V(F)|<-0.03u
\]
since \(|V(F)|>0.99u\).

## Deleting the quotient cycles

Apply the [deletion and tree estimates](explicit_girth.md#deleting-cycles-by-scale)
to \(F\). In each band \([t,2t)\), starting at \(t=T\) and
doubling, process the three types in
[triangle switching](triangle_switches.md) separately. These
types belong to each cycle and remain unchanged while the
cycle survives. Use \(R=t/256\). The maximal disjoint active
families and all good and bad sites are taken in the quotient.
The switching theorem forces an active cycle with more than
\(0.54\) of its sites bad whenever an active family is nonempty.

To spell out the cost accounting, deleting quotient edges
and trimming sites only measures \(L\) on the quotient.
Every remaining block still has exactly its original physical
turns, so the switching theorem continues to apply. The
[off-cycle trees](explicit_girth.md#charging-the-off-cycle-trees)
are disjoint up to depth \(R\) throughout each round, by
the same girth and badness argument. The cost per good
site is at most \(1.06\), including its first trimming when
it starts at degree three. Indeed deletion of both cyclic
edges at degree three costs two, then removing the resulting
leaf or isolate saves at least \(0.94\). At a higher degree
the initial cost is at most one. Bad-root trees avoid all
these sites. The allowance per bad site is \(-0.92\), so
\(0.46(1.06)-0.54(0.92)<0\). The same recursion shows
that every bad site
exceeding its allowance has more than \(2^{R/2}\) depth-\(R\)
sites and excess less than three. Thus the total cost per
round is at most \(3u\,2^{-t/512}\).
Trimming never increases cost. There are at most \(2Dt+1\)
rounds per type, since each surviving cycle of the type loses
at least two in degree sum by maximality. The total increase
is at most
\[
       u\sum_{t=T,2T,\ldots} 9(2Dt+1)2^{-t/512}<0.001u .
\]
Indeed \(D\le2^{p+1}\), and the summand is less than
\(2^{-t/1024}\) starting at \(t=2^{104}\). The empty quotient
has cost zero, a contradiction.

## A density consequence

In fact uniqueness of intersite edges in the theorem is automatic
by square exclusion. If two edges between a pair of sites share
an endpoint, their other endpoints lie in a triangle and the
path via its third corner gives a square. If they have four ends,
the two internal triangle edges give a square.

In any \(G\) as above, with \(n\) vertices and \(b\) vertices
of degree below three, take an arbitrary maximal packing of
vertex-disjoint triangles and form its quotient, using
singletons elsewhere. Then \(G\) has a vertex-disjoint packing
of at least
\[
                  \frac{n/3-Cb}{(3C+1)T}
\]
objects, each of one of these two kinds.

* A physical cycle of length between five and \(2T-1\).
* Two actual triangles meeting in a single vertex.

Indeed take a maximal disjoint family of quotient cycles
shorter than \(T\), covering \(a\) sites. The remaining
sites have at most \(3a\) distinct physical outside neighbors.
Hence \(n/3\le a+C(3a+b)\). The family has at least \(a/T\)
members. Each cycle with minimum turns lifts to a physical
cycle of length at least three and less than \(2T\).
If the lift has length three, then it visits three different
sites and must meet a packed triangle by maximality. Its
intersection with that triangle is a single vertex. Including
the whole packed triangle in the object uses only sites of
the same quotient cycle, preserving disjointness.

Thus unless the deficient vertices already have positive
density, one of the two kinds of objects does. In a subcubic
graph only the first kind is possible. In particular this
forces a positive density of bounded cycles other than
triangles in the cubic branch of the minimum, even if the
graph already contains a positive density of triangles.
