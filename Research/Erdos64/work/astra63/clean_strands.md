# A hand proof for terminal paths with exceptional bivalent vertices

Let \(F\) be finite and simple with distinct terminals \(x,y\), and
suppose its completion by \(xy\) is 2-connected. Allow the single
edge as well. Suppose \(F\) has no cycle of length four or eight.
Of the bivalent vertices other than the terminals, mark \(d\)
exceptional and call the rest clean. No two distinct clean vertices
may be joined by a simple path of length two or six.

If all simple \(x\)-to-\(y\) lengths agree modulo some \(g>2\),
then
\[
                 |V(F)|+|E(F)|\le 3000(d+1)
\]
with a deliberately loose constant. For \(d=0\) only a path of at most three
edges is possible. In particular for sufficiently large order relative
to \(d+1\), the gcd of the differences of terminal path lengths is
one or two. A constant spectrum would satisfy the congruence for
every \(g\). No degree bound is imposed.

This replaces the finite searches in
[RobustApexMarkedStrands](../shore_push/RobustApexMarkedStrands.md).
We use the [SPQR conventions and band decomposition](../shore_push/UnboundedDegreeRigidPoles.md)
with an [elementary proof of the interior-weight assertion](interior_weights.md).
All lengths of actual paths count physical edges. We never use the
artificial cap in a forbidden cycle or in a path between clean vertices.

## Decomposition and clean pieces

Root the reduced SPQR tree at an additional edge \(xy\), parallel to
the real edge if present. Omit single-edge leaves, keeping their
links in the skeletons. Open each skeleton at its parent edge.
Series nodes S are open paths, parallel nodes P are bundles of at
least two alternatives, and rigid nodes R are simple 3-connected
graphs with the distinguished edge removed. Consecutive S nodes or
consecutive P nodes are merged. A child expands a link between its
two poles with private interior. Every link belongs to some terminal
path, since before opening there is a circuit through it and the
parent edge. Thus the congruence passes to every child by substitution.
One may assign any representative length of a child to its link.

Here are the band properties used for an R node. In the capped
skeleton the proper three-edge cuts containing the parent edge
split the nonterminal vertices into an ordered list of bands. A cut
is proper when each shore has at least two vertices. Each band
has at least two vertices inducing a connected graph. Contracting
the preceding and following shores gives a simple 3-connected graph
with two local terminals. At an end the corresponding original
terminal remains. A contracted terminal has exactly two incident
links besides the parent edge. Thus consecutive bands are joined by
two links with distinct ends on each side. There are no other links
between bands. The weight \(w\) of each link internal to a band
satisfies
\[
                            2w=0\pmod g .
\]
Here are details. Orient each proper cut by its shore containing
the first terminal. These shores are nested. For two incomparable
shores the boundaries of their two nonempty differences have total
size at most four, since the parent edge is counted in both cuts
and neither difference boundary. This violates 3-edge-connectivity.
Two different cuts share just the parent edge, since a second
shared edge would leave at most two edges leaving the intervening
nonempty band.

Both shores of any proper three-edge cut are connected, as the cut
is minimum. Each has at least three vertices by simplicity and
minimum degree three. The three edge ends in each shore are distinct,
since otherwise their deletion would separate a remaining vertex.
Contracting either shore and deleting loops preserves simplicity and
3-connectivity. When the new vertex survives the deletions, compress
paths. If it and at most one further vertex are deleted and several
components remain, each must have at least two edges into the
contracted shore in the original graph. With just one, deleting its
other endpoint and the further vertex separates this component.
Three edges cannot suffice. Thus the two shore contractions around a
middle band can be done successively. After the first contraction
the second cut is still proper, with at least the new vertex and one
band vertex on the retained side. The resulting graph has at least
four vertices and deleting its two local terminals leaves the
connected interior of the band.

Any proper three-cut through the local parent edge would lift to a
further cut between consecutive ones. For each link incident to a
contracted terminal, include in its weight a fixed route through
that shore from its original terminal to the link. Thus every local
terminal path avoiding the parent edge expands to a simple path of
the same weight. The two shores are disjoint. The
[interior-link lemma](interior_weights.md) now gives the displayed
congruence inside each band.

A path of clean bivalent interiors has length at most three, since
three consecutive interior sites give a forbidden two-edge path.
Call such a path of length two or three a stretch. Stretches among
the links of a skeleton form a matching, since otherwise two clean
vertices have a common neighbor.

Every subtree with no internal exceptional site is just a path of
length at most three. Indeed, if it has a nonseries node, take a
deepest such node. Its links are actual paths of lengths one to
three. At a P node all lengths would have to agree exactly by the
congruence, impossible by simplicity and the matching rule. At an
R node every link internal to a band must be stretched. Connectedness
and the matching rule leave just two vertices per band, with one
stretched link called its rung. Each vertex meets both local terminals,
so the local completion is \(K_4\). All links incident to the ends of
the rung besides the rung itself are bare unit edges.

At the first terminal, compare entering one end directly with entering
the other and traversing the rung. Both prefixes admit the same
continuation out of the band. Thus the rung length is divisible by
\(g\), forcing \(g=3\) and length three. Every other rung also has
length three by \(2w=0\). One band gives a square on the four bare
arms. Two consecutive bands give an octagon on their rungs and the
two bare joining edges. This proves the clean assertion.

## Accounting at nodes with exceptional descendants

Keep nodes whose interiors contain an exceptional vertex. Charge
each exceptional vertex to the node introducing it, namely the
unique skeleton where it first occurs outside the two poles.
Write \(d_i\) for the local count and \(k\) for the number of
retained children. Call their links holes and collapse all other
links to their actual clean paths.

* At P there is at most one other link by the clean parallel argument.
* At S the holes leave at most \(k+1\) intervening paths, called
  flanks, including the two end paths. Their interiors are bivalent
  in \(F\), and between exceptional vertices at most two consecutive
  clean vertices occur. Their total length is \(O(k+d_i+1)\).
* At R mark each band incident to a hole, at most \(2k\) bands.
  A band with \(k'\) internal holes has at most \(2(k'+1)\) vertices.
  Its connected interior consists of holes and a matching, and
  removing the holes leaves at most \(k'+1\) components. An unmarked
  band has two vertices and a stretched rung, with all other
  incident links bare. The unmarked rungs all have the same length,
  since \(g>2\) cannot divide both four and six. Two consecutive
  length-three rungs give an octagon. In three consecutive length-two
  bands, use the outer rungs and the two two-edge rails through the
  middle band to obtain an octagon. Thus there are \(O(k+1)\) bands
  and \(O(k+1)\) vertices. The number of links is also \(O(k+1)\),
  counting the internal matching and holes, two links per seam,
  and links at the original terminals by simplicity.

Consequently each retained node accounts for \(O(k+d_i+1)\) vertices
and edges including its collapsed clean paths, excluding the interiors
of the holes. It remains to bound runs of nodes with \(k=1,d_i=0\).
In such a run write \(u,v\) for the residues of the whole node and
of its hole, respectively, always read from outside inward.

## The single-hole R node

We show that the only possibility is a single \(K_4\) band with
the hole on a terminal arm, \(g=3\), \(u=2,\ v=1\).

First suppose the hole is on an arm or a seam. All bands have two
vertices and a stretched rung. At least one end terminal has both
arms bare, so the prefix comparison above gives \(g=3\) and all
rungs have length three. An entirely bare seam makes an octagon.
The only multiband case left is two bands with the hole on their
seam. From a clean vertex one step from the first rung end off the
bare seam, go to that end, through the end terminal to the other
rung end, across the bare seam, and two steps into the second rung.
The length is \(1+2+1+2=6\), forbidden. In the single band the
direct two-arm paths give \(v+1=2\pmod3\), proving the claim here.

Now suppose the hole is internal to one band. Its connected interior
is a path on two, three or four vertices, consisting of the hole
and at most one matching edge at each end. Both endpoints of this
path have to meet both local terminals to attain degree three.

**Single band.** If the path has at least three vertices, one
endpoint meets a stretch, so both arms there are bare. At the
other endpoint at most one arm is stretched. The two terminal
paths via these endpoints have lengths two and at most four, so
agreement modulo \(g>2\) forces equality, a square.
For two vertices denote the arm lengths to the first terminal by
\(a_1,a_2\), and to the second by \(b_1,b_2\). Comparing paths
ending on the same arm or starting on the same arm gives
\[
                 v\equiv \pm(a_1-a_2)\equiv
                      \pm(b_1-b_2)\pmod g
\]
with both signs valid. The differences have magnitude at most
two. Either both are zero, giving all bare arms and a square,
or \(g=4\) and both magnitudes are two. Then each terminal has
arm lengths one and three, giving an octagon.

**Several bands.** At least one end band is ordinary, with a true
stretched rung and bare arms. Again \(g=3\) and every true internal
stretch has length three. No two ordinary bands are consecutive.
If the band containing the hole has at least three vertices,
it must be an end band. Two contracted terminals would each spend
both links on the path endpoints, leaving the intermediate vertices
of degree two in the skeleton. Thus there are just two bands.
An endpoint incident with a true stretch meets the ordinary band
by a bare seam edge. Go one step from a clean vertex on that
stretch to the endpoint, across the seam, two steps through the
ordinary end terminal to the other rung end, and two steps into
the ordinary rung. This again gives six.

If the band of the hole has two vertices and is between two ordinary
bands, join the ends of the two ordinary rungs by two seam edges
through a common middle vertex. Going two steps into each rung
gives a six-edge clean path. If it is an end band, both its seam
edges are bare. The paths using one terminal arm on each side and
one seam edge force its two outer arm lengths equal modulo \(g\),
hence equal and both one. The ends of the ordinary rung are now
joined by four edges through the seams and this outer terminal.
One step into the rung from each end gives distinct clean vertices
at path length six. This finishes the classification.

## Bounding a run by hand

An S node has flanks of lengths \(a,b\in\{0,1,2,3\}\), with
\(r=a+b>0\) and \(u\equiv v+r\). A P node has a bypass of length
\(p\in\{1,2,3\}\) and \(u\equiv v\equiv p\). Denote it by \(P_p\).
In listing the nonseries nodes of a run, between two successive
entries there is at most one S. Set \(a=b=r=0\) if absent.
Consecutive P entries require an S. All flanks and bypasses have
clean interiors. The matching restriction applies at shared poles,
including the coincidences caused by zero flanks.

**An R can only be first among nonseries entries.** Write \(U,V\)
for its outer poles and \(U,A\) for the hole. There is a fourth
vertex \(B\), with bare edges \(UB,BV,VA\) and a length-three
stretch \(BA\). Thus the outer poles have actual routes of lengths
two and five clear of the hole. The hole poles have a route of
length four outside the hole, via \(B\).

If another R precedes this R, the intervening flanks have
\(r\equiv1-2\equiv2\pmod3\). At the previous \(A\) the flank has
length at most one because of the stretch there, so \(r\le4\)
and \(r=2\). The previous four-edge route and the flanks join
the new outer poles by six edges, making an octagon with their
two-edge route.

If \(P_p\) precedes R, then \(p\equiv2+r\pmod3\). For \(p=1\)
we have \(r=2\) or \(5\). The outer bypass including the flanks
has length three or six, giving an octagon with the five- or
two-edge route, respectively. For \(p>1\) each flank has length
at most one. For \(p=2\) we get \(r=0\) and a square. For \(p=3\)
we get \(r=1\). The end of the bypass on the nonempty flank is
two steps from \(B\) through that flank and one bare arm. Going
two steps into each of the two stretches gives a six-edge clean
path. This excludes all predecessors.

**Two successive parallel entries.** For \(P_p,P_{p'}\) the
flank sum satisfies \(p\equiv r+p'\pmod g\), and the bypasses
and flanks form a cycle of length \(p+r+p'\). If either bypass
is stretched then \(a,b\le1\). If both are stretched, neither
flank can vanish, so \(a=b=1\). The only way \(g>2\) divides
\(2+p'-p\) is \(p=2,p'=3,g=3\). This yields a seven-cycle with
two consecutive clean vertices on the length-three bypass.
Its complementary six-edge arc is forbidden.

If \(p>1,\ p'=1\), we need \(p=r+1\) since \(r=1\) or \(2\).
The choice \(p=2\) makes a square. Thus \(P_2\) has no successor
and \(P_3\) can only be followed by \(P_1\) with both flanks unit.

**There is no third entry after starting with \(P_3,P_1\).**
If the next bypass is stretched, at least one of its flanks is
unit. From a clean vertex two steps inside the first bypass on
the opposite side, go to that end, along the unit flank, across
the middle bypass, down the specified unit flank, and one step
into the final bypass. The length is six.

If the next bypass is bare, its flanks have sum a positive multiple
of \(g\), hence at least three. A sum of six gives an octagon.
Call the longer flank \(s\ge2\) and the other \(e\le2\).
Start \(i\) steps inside the first bypass on the side of \(e\),
go to its end, take the unit flank and then the flank of length
\(e\), cross the last bypass and go \(j\) steps into the longer
flank. The length is \(i+1+e+1+j\). For \(e=0,1,2\), respectively,
choose \((i,j)=(2,2),(2,1),(1,1)\). When \(e=0\), \(s=3\),
so these choices always end at clean vertices and give six.

**Three successive \(P_1\) are impossible.** Each intervening
flank sum is a positive multiple of \(g\) at most six. Six gives
an octagon, and five gives a seven-cycle with consecutive clean
vertices on its length-three flank. Hence both sums are three
or both four. In the former case the two five-cycles share
exactly their middle bypass and its ends. The remaining arcs make
an octagon. In the latter case a pair of length-two flanks would
prevent any stretch on the other pair at the shared bypass. Thus
both pairs have lengths one and three, with the stretches on
opposite sides. From the clean site of the first stretch one
step from its shared pole, travel two steps outward, across
the first bypass, and down the unit flank to the other shared
pole. Two steps into the second stretch give length six.

All these paths are simple. The bypasses and flanks have private
interiors, and zero flanks just identify corresponding consecutive
poles on a side. After the possible initial R there are therefore
at most two initial \(P_1\) entries, followed by at most one
stretched bypass and one further \(P_1\). The whole run, counting
S nodes, has at most eleven nodes. No optimized bound is needed.

## Total size

For \(d>0\) each retained leaf introduces an exceptional vertex.
Leaves and unary nodes with positive local charge together number
at most \(d\), and there are fewer branching nodes than leaves.
Every maximal remaining unary run ends immediately above a distinct
one of these nodes. Hence the retained tree has \(T\le24d\) nodes.

For explicit accounting, an R node has at most \(b=6k+2\) bands
since at most \(2k\) are marked and each intervening run has
length at most two. The total number \(h\) of interior vertices
is at most \(2(k+b)\le14k+4\). There are at most
\(k+h/2+2(b-1)+2h\le48k+12\) nonroot links, counting internal
links, seams and terminal links. Expanding the matching of stretches
adds at most \(h+2\) new vertices and the same number of extra
edges. Counting the \(h\) skeleton vertices outside the poles too
gives a total at most \(90k+28\).

An S node's flanks have at most \(d_i+2(d_i+k+1)\) internal sites
altogether, hence at most \(3d_i+3k+3\) physical edges. Allow
\(2k\) further sites for hole ends. A P node contributes at most
five from its possible extra link. Thus \(90k+28+6d_i\) covers
every type. Since \(\sum k=T-1\), including the two original
poles gives at most \(2+118T+6d\le3000d\). The clean case
already gives the stated bound for \(d=0\).
