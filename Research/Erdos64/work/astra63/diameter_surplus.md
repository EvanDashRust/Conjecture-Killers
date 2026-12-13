# Three extra vertices beyond twice a terminal distance

**Theorem.** Let \(G\) be a finite simple 2-connected graph
without a square or an octagon. Let \(s,t\) be distinct,
and require degree at least three at every other vertex.
Write \(d=\operatorname{dist}(s,t)\), \(n=|V(G)|\). Then
\[
                            n\ge2d+3 .
\]
In particular an \(s,t\) Hamilton path has length at least
\(2d+2\). The proof uses no comparisons, order bound,
regularity or Hamilton path.

## The first layers

Suppose \(n\le2d+2\). Use distance layers \(L_i\) from
either root \(s\) or \(t\). Two internally disjoint paths
between the roots give \(|L_i|\ge2\) for \(1\le i<d\),
as in [the width argument](../shore_push/ChordMatchingPathShortening.md).
For \(d\le2\), note that
\(\sum_v\binom{\deg v}2\le\binom n2\) by square exclusion,
while the left side is at least \(3n-4\). This excludes
\(3\le n\le5\). At \(n=6\) the four nonroots are cubic
and both roots bivalent. Each cubic has a bivalent
neighbor since three cubic neighbors would give six
distinct two-step destinations other than itself. Thus
the roots have disjoint neighborhoods, impossible at
distance two, and distance one already requires \(n\le4\).

Take \(d\ge3\). The sum \(|L_1|+|L_2|\) is at most six.
Inside \(L_1\) the edges form a matching, and different
vertices of \(L_1\) have disjoint neighbor sets in \(L_2\),
both by square exclusion. Three first neighbors would
therefore require at least four second neighbors, and
four or more require at least as many. Thus at each root
the first neighbors are just \(A,B\). Write \(k=|L_2|\),
so \(2\le k\le4\). Partition \(L_2\) into two nonempty
classes by their unique parents \(A,B\).

* If \(k\le3\), then \(AB\) is present by degrees.
  No edge joins the two classes, by square exclusion.
  Sites in different classes have paths of lengths three
  and four via \(AB\) and via the root, respectively.
  Sites in one class have a path of length two via
  their parent.
* If \(k=2\), write \(L_2=\{a,b\}\), with parents \(A,B\)
  respectively. Every \(a,b\) path interior to the exterior
  of the radius-two ball has length different from four
  and five, by closing with those two internal paths.
  Each of \(a,b\) needs at least two neighbors in \(L_3\),
  with at most one shared neighbor. Thus \(|L_3|\ge3\).
* If \(k=3\), the singleton in one class needs two
  neighbors in \(L_3\).

Here and below pairs of paths closing a square or an
octagon have only their ends in common.

## Small distances

**Distance three.** There are two pairs of first
neighbors, \(A,B\) and \(C,D\), and at most two other
vertices beyond them and the roots. The direct edges
between the pairs form a nonempty matching by square
exclusion.

Each extra vertex needs three neighbors. It can use at
most one from each pair, so if there is any extra vertex
there must be two, adjacent, both linked to one site
of each pair. If one pair sees them at distinct sites,
that pair cannot have an internal edge by square
exclusion. If a pair sees them at the same site, the
other site in the pair needs both an internal edge and
a direct edge. For its degree this is enough, but the
opposite pair must see the extras at distinct sites
to avoid a square through their shared neighbor.
That opposite pair then lacks an internal edge, so
both its sites need direct edges. They form a perfect
matching. The two extra vertices, their common
neighbor and the site matched to that neighbor now
give a square, using the link from that matched site
to one extra vertex and the edge between the extras.
Thus both pairs see the extras at distinct sites,
giving an octagon through the two roots using both
two-edge links. Finally if there are no extras, degrees
force both internal edges and a perfect matching,
again a square.

**Distance four.** Remove the two roots and their four
first neighbors, leaving \(X\) of size at most four.
Write \(S,T\subset X\) for the two second layers.
Their intersection is nonempty. Two different common
sites cannot be in the same class at both roots (square)
or in different classes at both (octagon via the roots).
Thus there are at most two common sites, since among
three binary pairs two agree in both entries or differ
in both.

Suppose there are two common sites \(u,v\). They share
one parent on the \(s\) side and split on the \(t\)
side, after exchange. Thus \(|S|\ge3\).

* If \(|T|=3\) then \(|S|=3\). The singleton in \(S\)
  is outside \(T\). Beyond its parent its only possible
  neighbor is the one site of \(T\setminus S\), impossible.
* Otherwise \(|T|=2\). The pair \(u,v\) is nonadjacent.
  Besides their parents on both sides they need distinct
  neighbors \(x,y\) in \(X\setminus\{u,v\}\), by their
  common parent. If the first neighbors of \(s\) are
  adjacent, then a site in the other class of \(S\)
  cannot supply either neighbor. That other class is
  nonempty and contained in \(\{x,y\}\), impossible.
  Hence the two classes of \(S\) have size two each
  and \(x,y\) share the second parent. Now
  \(u,x,\text{second parent},y,v\) is a forbidden
  exterior four-edge path for \(T\).

Suppose there is only one common site \(u\). Up to exchange
\(|S|=2\), and \(|T|\le3\). Write \(S=\{u,v\}\).
If \(|T|=3\), its singleton needs two outside neighbors.
Only \(v\) is available beyond the first layers. If the
singleton is \(u\), it can also see its first neighbor
on the \(s\) side, but then cannot see \(v\). Either way
the demand fails. If \(|T|=2\), write \(T=\{u,y\}\).
The site \(v\) must see \(y\), since it misses \(u\)
and needs two further neighbors after its parent.
Now close the edge \(vy\) with the three-edge internal
path from \(v\) to \(u\) and the four-edge one from
\(u\) to \(y\), an octagon.

**Distance five.** The two radius-two balls are disjoint.
Let the second layer sizes be \(k\le l\). Outside the
balls there are at most \(6-k-l\) sites.

Suppose \(k=2\), with sites \(a,b\). If \(l\le3\), no
two independent edges can join these two layers.
Indeed on the \(l\) side their ends would be connected
internally in two or three steps, giving a forbidden
exterior path of length four or five between \(a,b\).
Thus the nonempty set of direct edges is a star.

* For \(l=3\), both \(a,b\) need a direct edge since
  there is at most one extra site. They consequently
  see the same direct neighbor and both need that extra
  site, a square.
* For \(l=2\) a single direct edge leaves one site
  unmatched on each side, both needing the same two
  extra sites, a square. For two edges of the star
  assume \(a,b\) share a direct neighbor. The other
  site of that opposite pair needs both extras.
  The sites \(a,b\) need different extras, giving a
  forbidden exterior four-edge path through those extras
  and the other site.

For \(k=2,l=4\) there are no extras. If the first
neighbors at the \(l\) side are adjacent, the same
star argument applies, impossible since both \(a,b\)
need two neighbors. Otherwise the two classes there
have size two each. Both \(a,b\) must see one site
in each class, since seeing both in one gives a square.
They cannot see different sites of a class by the
exterior four-edge prohibition. Sharing both neighbors
gives a square.

Finally \(k=l=3\) leaves no extras. Each singleton must
see the opposite singleton and at least one member
of the opposite doubleton, since seeing both members
would give a square. Use the two edges from singletons
to opposite doubletons and close with the internal
three-edge paths on both sides, an octagon.

## Tight radius-three balls

For the remaining cases, two patterns around a root
will be useful. Their digits list successive layer sizes.

**223.** Use \(a,b\) as above. In \(L_3=\{u,v,w\}\) the
edges from \(a,b\) are exactly \(au,av,bv,bw\).
The pair \(u,w\) has internal paths of lengths five
and six via \(a,b\). Therefore it cannot have an
alternative two- or three-edge path through vertices
outside the radius-two ball. In particular \(v\)
cannot be adjacent to both \(u,w\). No two of
\(u,v,w\) can share a neighbor in \(L_4\), by this
prohibition or a square through \(a\) or \(b\).
Also, if \(uw\) is present then \(v\) sees neither
of them by square exclusion.

When the three sites have degrees at least three,
they need at least three distinct neighbors in \(L_4\).
Indeed with \(uw\) each site needs one. Without it,
one of \(u,w\) needs two and the other needs at least one.

**232.** Write \(a\) for the singleton with parent
\(A\), and \(b,b'\) for the other class with parent
\(B\). Write \(L_3=\{f,g\}\). Then \(a\) sees both,
and \(b,b'\) see different members, say \(f,g\)
respectively, by degrees and their common parent.
Also \(bb'\) is present. The internal \(f,g\) paths
have lengths including every value from two through six,
via the following lists of internal vertices:
\[
        a,\quad b b',\quad b B b',\quad b B A a,
                \quad b B s A a ,
\]
where \(s\) denotes the current root. Thus no \(f,g\)
path with all intermediate sites beyond these three
layers can have length one through six, by a square
or octagon. In particular if \(f,g\) are nonroots
and \(L_4\) has size two, its sites each have a
different unique parent in \(L_3\), and cannot be
adjacent. If they too are nonroots, their four required
forward neighbors must be distinct by the same prohibition.
Then \(|L_5|\ge4\).

**Distance six.** Let the second layers have sizes
\(k\le l\). There are at most \(8-k-l\) sites in
the middle, outside the two radius-two balls. The
third layers from both ends are contained there.

For \(k=l=3\) there are at most two middle sites,
and both singletons need both, a square. For \(k=2\)
the first root needs at least three middle sites,
so \(l\le3\). If \(l=3\) all three middle sites
form its opposite root's pattern 223. The singleton
of the size-three second layer needs two of them,
impossible by the prohibition on shared forward
neighbors in 223.

Let \(k=l=2\), writing the second layers as
\(a,b\) and \(p,q\). At least two middle sites
each see both layers since each third layer has
size at least three and the middle has size at
most four. Two such sites cannot share a neighbor
on either side. Indeed if they share \(a\), then
having the same neighbor opposite gives a square,
and having different neighbors gives a forbidden
exterior four-edge path between \(p,q\) via \(a\).
Thus there are exactly two such sites, each seeing
just one vertex of each layer. The middle must
have size four and each third layer has size three.
Use the labels \(u,v,w\) of 223 at the first root,
where \(u,w\) see \(p,q\) respectively. The fourth
middle site \(v'\) sees both \(p,q\).

The site \(v'\) cannot see \(u\) or \(w\), since
this gives a three-edge path between \(u,w\)
through \(v'\) and \(p\) or \(q\). Hence \(vv'\)
is necessary, since all three available forward
neighbors \(p,q,v'\) must be used in 223. But then
\(v,v',p,u\) closes an octagon with
\(u,a,A,B,b,v\).

**Distance at least seven.** Both radius-three balls
have at least eight sites and are disjoint. Between
them the layers of indices \(4,\ldots,d-4\) from
the first root supply at least \(2(d-7)\) more sites.
Thus equality holds throughout. Each ball is of
type 223 or 232, since the third layer has at least
two sites. If \(d\ge8\), the fourth layer has size
two from either root, and the fifth at most three
(for \(d=8\) it lies in the opposite third layer).
This contradicts both patterns.

For \(d=7\) all links between the balls go between
their third layers. A 223 ball needs another 223 ball
opposite for its three distinct forward neighbors.
With two 232 balls, both \(f,g\) must see the
opposite pair at different sites, giving a forbidden
four-edge path through that pair and its common
parent.

With two 223 balls the links form a perfect matching
since no pair on either side can share a forward
neighbor. Thus \(uw\) is necessary on each side,
since otherwise one of \(u,w\) would need two forward
neighbors. Choose two matching edges whose ends
include the middle site \(v\) on each side, taking
any second edge if these two middle sites are matched.
Inside either ball \(v\) has a three-edge path to
either other matched site, via \(b,w\) to \(u\) or
via \(a,u\) to \(w\). These paths and the two matching
edges give an octagon. This finishes the proof.
