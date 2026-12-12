# Density of bounded cycles other than triangles

Let \(N\) be the [one-defect minimum](terminal_comparison.md#exact-reduction),
allowing infinity. All graphs are finite and simple. Set
\[
        T=2^{160},\qquad p=2^{146},\qquad C=2^{2p}.
\]

**Theorem.** Let \(G\) be dyadic-cycle-free of order at most
\(N\), and let \(U\) be any vertex set such that the only
cycles of length less than \(3T\) in \(G[U]\) are triangles.
Write \(Z\) for the distinct physical neighbors outside \(U\)
and \(b\) for the number of vertices in \(U\) of degree below
three in \(G\). Then
\[
                       |U|\le22C(|Z|+b).
\]
There is no degree bound. In particular even arbitrarily many
triangles meeting at a single vertex are allowed. A local
packing consequence is given below.

We use the [cycle deletion method](explicit_girth.md) and
[physical switching](menu_switches.md). The main issues in
applying these to the quotient are its potentially much
smaller order and the need for exact physical lengths when
discarding high-degree sites. We adapt the
[star walk](triangle_girth.md) to a common center of many
triangles and to two kinds of boundary paths.

## The windmills

Suppose \(n=|U|>22C(|Z|+b)\). Retain an inclusion-minimal
set of edges meeting \(U\) which preserves degree at least
three on the \(n-b\) required vertices of \(U\). Call the
retained graph \(J\), with vertex set \(U\cup Z\). Each edge
has at least one required endpoint of degree exactly three.
Thus vertices of degree above three are independent.

In \(J[U]\) no two triangles share an edge, by square exclusion.
A shared vertex has degree at least four. Since two such
vertices cannot be adjacent, each connected component of the
union of triangle edges is a windmill, with one center incident
to every triangle and the other corners occurring once each.
Indeed after a shared vertex is present no triangle through
it can extend the component via another shared vertex. For an
isolated triangle choose its high vertex as center if present,
otherwise any vertex. Each noncentral corner has degree at most
three in \(J\), so has at most one edge outside its triangle.
Call the two noncentral corners of any triangle mates.

Take these windmills and all remaining singletons of \(U\)
as sites, with a singleton its own center. Write \(u\) for
the number of sites. Between different corners of a site the
physical minimum distance \(a\) is one or two, and every
length through \(2a\) is available by traversing one or two
triangles. A corner pair in different petals uses the center
exactly once. No extra edges inside a site exist, since an
edge between corners in different petals gives a square
via the center and one mate.

There is at most one edge between any two sites in \(J[U]\).
Two would give a simple cycle of length three to six by the
minimum internal turns. A triangle already belongs entirely
to one site and the other lengths are excluded. The simple
quotient has girth at least \(T\), since a cycle of length
below \(T\) lifts by minimum turns to a physical cycle of length
below \(3T\) visiting more than one site.

## Counting the physical corners

An external edge means an edge between sites or one from a
site to \(Z\). If there is a windmill, then \(u+|Z|<N\).
Regard vertices of \(Z\) as additional centers. Each external
edge gives a path between distinct centers.

* Between centers, use length one.
* With one noncentral end, use length two via its spoke.
* With two noncentral ends, use length four via a direct
  spoke at one end and two edges through the mate at the
  other end.

In the third group, color the edges with at most three colors
so that two edges meeting the same petal at noncentral corners
have different colors. The conflict graph has degree at most
two since each mate has at most one external edge. Thus within
each of at most five classes the paths have a common length
in \(\{1,2,4\}\), with interiors disjoint and avoiding every
center. For the second class this uses the same external degree
bound. Parallel paths are impossible by simplicity or dyadic
exclusion. The graph on the centers for any class is dyadic-free,
by multiplying cycle lengths on lifting. Every nonempty
subgraph then has a vertex of degree at most two by the order
bound. Peeling gives at most \(2(u+|Z|)\) edges per class.
If all sites are singletons, there are at most \(3u\) retained
edges by charging each to a required endpoint of degree three.

Hence there are at most \(10(u+|Z|)\) external edges. Every
noncentral corner is deficient in \(G\) or uses an external
edge, so
\[
      n-u\le20(u+|Z|)+b,\qquad u>C(|Z|+b).
\]

## Removing hubs using physical paths

Score a site by its external degree in \(J\) plus its number
of noncentral corners. The total score is at most
\(40(u+|Z|)+b<41u\). For some \(D\) among
\(2^2,\ldots,2^{p+1}\), the sites \(X\) scoring above \(D\)
satisfy \(D|X|\le82u/p\), by summing thresholds below each
score. Let \(F\) be the quotient on the remaining sites,
of maximum degree at most \(D\). The set \(Y\) of hubs
consists of \(Z\) and just the **centers** of the sites of
\(X\). Thus \(y=|Y|\) satisfies \(Dy<83u/p\).

Call an edge from a remaining site to \(Z\) or a site of \(X\)
a lost edge. Each gives an arm starting at its physical
endpoint in the remaining site, ending in \(Y\). There are
two kinds.

1. If it goes directly to the hub, use length one.
2. If it reaches a noncentral corner at the hub site, use
   length two or three, via its spoke or via its mate.

For each \(j=1,\ldots,59\), take a maximal family of simple
physical paths of length \(2^j\) with distinct hub ends
and pairwise disjoint interiors avoiding \(Y\). Use paths in
\(J\) consisting of two arms and an intervening path through
sites of \(F\), allowing a trivial intervening path. Endpoints
may be reused. As before, parallel paths are forbidden, and
the graph of paths on \(Y\) has at most \(2y\) edges by
multiplication on lifting and \(y<N\).

Put the following sites of \(F\) in a set \(B\).

* Include all sites containing a deficient vertex of \(G\)
  or any interior vertex of a packed path.
* For each packed arm of kind 2 include every remaining site
  with a lost edge to either noncentral corner of that arm's
  hub petal. This costs at most two sites per arm, by the
  external degree bound at those corners.

Thus
\[
     |B|\le b+2y\sum_{j=1}^{59}(2^j+4)\le b+2^{62}y,
     \qquad D|B|<2^{-77}u.
\]
Any such path using sites only in \(F-B\) between its arms
would be disjoint in its interior from the packed family
for that length, including in the hub petals, contradicting
maximality. When the ends are the same hub, a physical simple
cycle of any of the indicated lengths at least four is
already forbidden.

Each site of \(F-B\) has at most one lost edge. Otherwise
use two of them and an internal transit between their
endpoints, of minimum length \(a\) allowing zero. If \(q\)
of the two arms are of kind 2, every length from
\(2+q+a\) to \(2+2(q+a)\) occurs. For \(q+a=0,1,2,3,4\)
these intervals respectively contain \(2,4,4,8,8\).
The two hubs are distinct unless they are the same vertex
of \(Z\), since the quotient is simple. In this last case
both arms have kind 1, with distinct physical starting
vertices by simplicity, and the closure has length at least
four when using the indicated power. This proves the claim.

Off \(B\) every noncentral corner initially has exactly one
external edge, and every singleton at least three. An isolated
triangle must also have an external edge at its chosen center.
Thus each site off \(B\) has degree at least two in \(F\),
and a site with two or more petals has at least three.

## Building the walk graph

Expand every petal of every remaining site to a three-leaf
star with a fresh middle vertex. Stars at a windmill share
the original windmill center. Restore the edges of \(F\) at
their original physical sockets. Remove any leaf of a star
having no other incidence, including the original center in
a one-petal site if it has no remaining external edge. Make
just this one simultaneous removal. Denote the resulting
graph by \(K\). It has at most
\[
            10(u+|Z|)+3(n-u)/2<41u
\]
edges, and the degree sum over any site is at most \(3D\)
by the definition of score.

Avoiding \(B\) in \(K\) means avoiding all vertices of those
sites. Off \(B\), mark every degree-two singleton and every
degree-two fresh middle vertex. Each corresponds to a lost
edge, at the singleton itself or at the deleted corner of
the star, so assign the mark the kind of that arm.
Every quotient site of degree two off \(B\) gives a mark.
All vertices off \(B\) have degree at least two, since at most
one edge per site is lost. Every unmarked vertex of degree
two there has at least one fresh middle vertex among its
neighbors. This includes an original center with two petals
and no exterior edges. Consequently any three successive
unmarked vertices of a nonbacktracking walk off \(B\) include
one of degree at least three, since otherwise the vertex in
the middle has a marked neighbor on the walk.

A nonbacktracking segment off \(B\) of length less than \(T\)
is simple and visits each site in just one continuous passage.
Indeed the internal graphs are trees. Its external edges cannot
backtrack on the quotient, since each link there is unique and
an internal return would backtrack in the tree. A repeated
site on the sequence of external edges thus yields a quotient
cycle of length less than \(T\).

Consider such a segment of positive length \(l\) between marks.
Its endpoint sites are distinct since there is at most one mark
per site off \(B\). At each internal fresh middle vertex one
can realize the two walk steps by the two-edge route through
the third corner of the triangle or shorten them to a single
edge. In a windmill there is no interference between these
shortenings. The internal tree path uses at most two stars.
If it uses two, the common center is the junction and the
unused corner of either star is private to that petal. If it
uses just one, the third corner is unused by the segment.
At an endpoint that is a fresh middle vertex, replace the
step from its live neighbor by the physical edge from that
neighbor to its deleted corner. This has the same length and
is compatible with the other turn of the site if there is
one.

Now extend the segment at its marks by their lost edges
and corresponding arms to hubs. Thus if there are \(a\)
internal fresh middle vertices, we can realize every length
\[
        l+d_1+d_2-j,\quad 0\le j\le a,\qquad
        d_i\in
        \begin{cases}
             \{1\}&\text{at a mark of kind 1},\\
             \{2,3\}&\text{at a mark of kind 2}.
        \end{cases}                                       \tag{1}
\]
Here and below use segments with \(l+2<T\). The only possible
common hub is in \(Z\), because two arms to the same removed
site of \(X\) would give a quotient cycle of length at most
\(l+2\). Thus no two arms interact inside a hub petal.
All transits and arms in (1) together are physical simple
paths or cycles. None of the lengths in (1) can be \(2^j\)
for \(2\le j\le59\).

## Two entropy estimates

Take the stationary nonbacktracking walk on \(K\), reversing
at leaves, with the uniform directed-edge law. This law exists
since most sites are off \(B\). The vertex window law is
reversible since the initial edge law is constant and the
interior transition factors agree under reversal.
Put \(H=2^{58}+1\) and use the 56 scales
\(L=2^i,\ 3\le i\le58\). For either event below we will prove
\[
                         \Pr(E)\le\varepsilon=57\,2^{-24}.       \tag{2}
\]

**Kind 2 first.** Let \(E_2\) be the event that time zero is
a mark of kind 2 and the window \([-H,H]\) avoids \(B\).
For each \(L\) put \(r=L-2\). On either side of zero allow
the two distances \(r,r-1\). Also allow \(r+1,r+2\) on a side
if at least four fresh middle vertices occur on that side
at distances strictly between zero and \(r\). Call this the
extra condition.

If both positions at distance \(r\) are marked, both marks
have kind 1. Otherwise their two arms can sum to four, giving
length \(2L\) in (1). In that case **both** positions at
distance \(r-1\) are unmarked. A kind 1 mark there would
give length \(L\) together with the mark at time zero,
and a kind 2 mark there would give length four with the
adjacent kind 1 mark. In fact a kind 1 mark at distance
\(r-1\) is always impossible by the first of these tests.

On a side satisfying the extra condition all three distances
\(r,r+1,r+2\) have unmarked positions. A mark at \(r+j\)
would give \(L+j+d\) using arm two at time zero and arm
\(d=1\) or \(2\) at that mark. Remove the excess \(j+d\le4\)
by shortening internal turns, contradicting (1). Thus at
least one of these three positions has degree at least three.

**Kind 1 next.** Let \(E_1\) be the event that time zero is
a mark of kind 1, the larger window \([-2H,2H]\) avoids
\(B\), and neither position at distance \(r=L-1\) is a mark
of kind 2 at any of the 56 scales. For this event use the
distance \(r\), and also \(r+1,r+2\) under the same extra
condition on each side as before. At least one position at
distance \(r\) is unmarked. Indeed two marks of kind 1
would give \(2L\) in (1). On either side with the extra
condition, all of \(r,r+1,r+2\) are again unmarked by the
same test \(L+j+d\), now with arm one at time zero.

**Counting forced times.** Work under either event, assuming
positive probability. Except at most eight scales, some
allowed position on one of the two sides has degree at
least three. Indeed a failure requires both sides to lack
the extra condition. There is then an allowed unmarked
position at distance \(r\) or \(r-1\) on one side. If this
vertex has degree two, one adjacent time on that side is a
fresh middle vertex. Such witnesses are distinct for different
scales since the radii differ by at least eight. Thus at most
four failures per side are possible. A fifth would already
have four earlier witnesses at distances strictly between
zero and its own \(r\).

By reversal symmetry of each event, the expected number
of allowed positions of degree at least three on the negative
side is at least \(48/2=24\). Partition the event by the
first scale with the negative-side extra condition,
including the possibility of none. This gives at most 57
classes, with the negative allowed times fixed in each,
by monotonicity. Include in the walk the incoming directed
edge at the first time of the window.

Within any class and at any negative allowed time the
prefix determines the next edge. Otherwise two continuations
leaving by different edges would give a nonbacktracking
segment between their marked times zero via the divergence.
Its length is \(2(r+j)\) where \(j\in\{-1,0,1,2\}\).
For \(j=0\) take the two arms of the kind of the event at
their minimum lengths to obtain \(2L\). For \(j=-1\)
the event is of kind 2, so take both arms at length three.
For positive \(j\), both continuations have the extra
condition and shortening \(2j\) internal turns suffices.
All cases contradict (1).

Use the [conditional path entropy calculation](triangle_girth.md#forced-transitions-and-degree-deficit).
For a class of probability \(q>0\), the expected base-two
log of the ratio of its conditional walk probability to the
original probability is \(\log_2(1/q)\). In the chain rule
for this quantity each prefix has nonnegative expected
contribution by Jensen's inequality, and every forced step
at degree at least three contributes at least one bit.
Averaging over classes conditional on the event gives
\[
            24\le \log_2(1/\Pr(E))+\log_2 57 .
\]
This proves (2) for each event.

## Passing to the quotient deficit

For a kind 1 mark at time zero on a walk avoiding \(B\)
in \([-2H,2H]\), failure of \(E_1\) gives a kind 2 mark
at one of 112 specified times in \([-H,H]\). At that time
the whole window of radius \(H\) still avoids \(B\), so
this is a translated \(E_2\). Thus
\[
  \Pr(\text{mark at zero})\le114\varepsilon+
        (4H+1)\frac{3D|B|}{2|E(K)|}.
\]
Here the last term bounds hitting \(B\) by stationarity
and the degree sum per site. Every mark has degree two.
Consequently their count is at most
\[
        41u\cdot114\varepsilon+(4H+1)3D|B|/2<0.017u ,
\]
using \(4H+1<2^{61}\). Therefore
\[
   \Phi(F)=\sum_v(3-\deg_F(v))_+ \le0.017u+3|B|,\qquad
   \Phi(F)-0.06|V(F)|<-0.04u ,
\]
since \(|V(F)|>0.99u\).

Apply [quotient cycle deletion](triangle_girth.md#deleting-the-quotient-cycles)
with the [physical switching theorem](menu_switches.md),
\(W=2\) and \(R=t/256\) in each band \([t,2t)\).
The three types refer to whether there is any nonzero
internal turn on the cycle and, if not, its parity.
Physical turn choices persist unchanged on every surviving
quotient cycle. The cost estimates in the quotient itself
are unchanged, including the allowances \(1.06,-0.92\)
for good and bad sites. With \(T=2^{160}, D\le2^{p+1}\)
the total cost increase is at most
\[
     u\sum_{t=T,2T,\ldots}9(2Dt+1)2^{-t/512}<0.001u
\]
since each summand is less than \(2^{-t/1024}\).
This cannot reach cost zero on the empty graph. The local
bound follows.

## Packing nontriangular cycles

Take any \(V\subseteq V(G)\), with \(z\) distinct physical
outside neighbors and \(b\) vertices deficient in \(G\).
Let \(S\) be the union of a maximal vertex-disjoint family
of physical cycles in \(G[V]\) of lengths from five through
\(3T-1\). The graph on \(V-S\) satisfies the theorem since
squares are already excluded. Thus
\[
         |V|\le (22C+1)|S|+22C(z+b).
\]
The family has at least \(|S|/(3T)\) members. In particular
a positive density of bounded cycles other than triangles
is required in graphs of order at most \(N\) with sufficiently
small deficiency fraction. Neither disjointness of the original
triangles nor any upper degree bound was assumed.

## At the least order

If \(G\) itself attains \(N<\infty\), then a maximal such
packing on the whole graph is nonempty and satisfies
\[
                         |S|\ge \frac{N}{44C+1}.
\]
It suffices to prove nonemptiness, since then \(z=0\) and
\(b\le1\le |S|\). Otherwise the theorem gives \(N\le22C\).
Repeat the initial edge minimization on the whole graph.
If there is a bivalent vertex, its degree must stay two,
since otherwise deleting it leaves a smaller graph with
at most one bivalent vertex and all other degrees at least
three. This deletion leaves a nonempty graph by the degree
requirements in the original one.

In the resulting windmill quotient every site has degree at
least three, except possibly one of degree two. A site with
\(m\ge2\) petals has at least \(2m-1\) external edges at
its noncentral corners. For a one-petal site at least two
corners have an external edge and all three do unless the
defect is in that site. The quotient has girth at least \(T\).
Breadth-first search from the possible degree-two site, or
any site in its absence, gives at least two children per
nonfinal vertex through depth \(T/2-1\). Consequently
\(N\ge u\ge2^{T/2}-1>22C\), a contradiction.
