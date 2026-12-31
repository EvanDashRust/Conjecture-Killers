# Two fixed hubs, bridge trees, and a symmetric three-pole reduction

31 December 2026 UTC. Written finite argument. The first part is
independent of degree bounds, local limits, comparison minima and
asymptotic routing theorems. The version with a fixed residual
maximum degree subsequently uses [many hubs](many_hubs.md).

## 1. A quantitative alternative

Let \(H\) be a finite simple 3-connected dyadic-free graph. Take
two different sites \(x,y\), called hubs, and put
\(F=H-\{x,y\}\), which is connected but may have arbitrarily
many cut vertices. Only one copy of either hub exists in \(H\).
Cycles and paths below are simple and count physical edges.

A nonbridge block of \(F\) is a maximal 2-connected subgraph on
at least three vertices. Call it an end block if it has just one
site with an incidence outside the block. For an integer \(B\ge3\)
let \(R\) be the union of the vertex sets of all nonbridge blocks
other than end blocks of order at most \(B\).

A candidate is a nonempty connected \(W\) in \(F\) with exactly
one outside neighbor \(v\) in \(F\), and with another site of
\(F\) outside \(W\cup\{v\}\). Its outside neighbors in \(H\) are
exactly \(v,x,y\). Otherwise deleting at most two sites would
separate \(W\). Take the graph of all edges meeting \(W\). Form
\(T(W)\) from three disjoint copies, identifying their corresponding
poles \(v,x,y\) and making no other identifications. In particular
there are no edges between poles. Call \(W\) successful if this
**new** graph is dyadic-free. Count by \(s_K\) a maximum family of
successful candidates of order at most \(K\) with disjoint open
sets \(W\). Poles may be repeated.

For effective constants \(K,C\) depending only on \(B\),
\[
                     |F|\le C(1+|R|+s_K).                    \tag{1}
\]
Every successful candidate gives a genuine 3-connected
dyadic-free graph of order at most \(3K+3\), with three identical
components after deletion of the three poles. This is a strict
reduction if the original order exceeds that bound. This
alternative does not assume the nonexistence of those finite
graphs. In a host of least order among 3-connected counterexamples
the candidate term is absent above \(3K+3\).

In fact the same statement holds with \(|R|\) replaced by
the sum \(\rho\) of the cycle ranks of the blocks contributing
to \(R\), and thus with the **smaller** of these two charges.
One can also use arbitrary disjoint bounded decorations with just
one attachment to the retained graph, counting the remaining rank.
These improvements are proved at the end of §4.

The ingredient that avoids a full interval or power assumption
on a terminal menu is the use of **two colors of coordinates**
when only a cycle through all three poles obstructs the proposed
smaller graph.

## 2. Exact local criterion

In the candidate graph write \(P,Q,U\) for the price sets from
\(v\) to \(x\), from \(v\) to \(y\), and from \(x\) to \(y\),
respectively, always with all interiors in \(W\). Each is
nonempty. The new graph \(T(W)\) is simple and 3-connected.
After at most two deletions, every surviving interior component
within a copy can still reach a surviving pole in the copy. Use
the 3-connectivity of \(H\) with the same deletions in that copy,
stopping at first contact with a pole. One of the three copies
lost no interior vertex, so joins all surviving poles inside it.

The graph is dyadic-free exactly when the four sumsets
\[
                      P+P,\quad Q+Q,\quad U+U,\quad P+Q+U       \tag{2}
\]
miss every dyadic. A cycle using at most one pole is in one copy
and hence physical in \(H\). All others have one of these prices,
cutting at the two or three visited poles. Conversely one fresh
copy per summand suffices for every price in (2). In particular
this test needs no disjointness for paths inside the original
single candidate. Distinct copies are used in the construction.

There is also a smaller literal output from each successful W.
Identify all three poles of its *single* copy to one vertex.
There is no duplicate since a common neighbor of two poles
would supply a two-edge path, refuted by doubling in (2).
Nor can any path in P, Q or U be dyadic, by doubling it. Thus
the identification is dyadic-free. Every interior star survives,
and the new vertex has degree at least three. This gives a
counterexample of order \(|W|+1\). If the graph on W itself is
2-connected, the output is 3-connected. Removing its new vertex
and one other vertex leaves a connected graph, and when the new
vertex survives, every component of W after two deletions can
still reach a pole by the host argument above. Without the
2-connectivity of W the larger three-copy output is useful.

## 3. A path test including large and variable arm prices

Consider a physical path indexed \(0,\ldots,m\) off \(x,y\).
At each serviced index \(i\) use either a direct unit edge to
one of the hubs, or an entire candidate at pole \(i\), disjoint
from the path except at that pole. Candidates have disjoint open
parts. Require a second vertex-disjoint copy of this whole
configuration off the same two actual hubs, with the same roles
and hence the same prices. Each candidate is assumed unsuccessful
and the prices to the hubs from its pole are at most
\[
                             \min(i,m-i)+b .                     \tag{3}
\]
Here \(b\ge1\) is fixed. No bound below \(m\) is required on \(U\).

A dyadic-price path between the hubs using one instance is
impossible. Use its replicate to obtain a simple cycle of twice
the price. Thus two serviced positions may use routes to arbitrary
hubs when testing whether the two prices plus the path distance
are dyadic. Equal hubs already close and different hubs use the
replicate. Also \(U+U\) cannot contain a dyadic by using the
two instances. There are now two types of service.

* At type I choose one actual price \(p_i\) of one color, meaning
  its actual destination hub, with a complementary price of that
  color summing with it to a dyadic. Use \(P+P\) or \(Q+Q\).
  Direct unit service counts as type I with complement one
  and sum two.
* Otherwise choose \(p_{i,x}\in P,p_{i,y}\in Q,c_i\in U\)
  with \(p_{i,x}+p_{i,y}+c_i\) dyadic. This is type II. The
  option \(c_i\) will always use the *second* instance. This
  case exists by (2).

For each sign separately form the coordinates \(i\pm p\) for
all chosen prices, one per type I site and two per type II site.
The coordinates of type I sites are mutually distinct, even
ignoring color. In addition all coordinates of a given color
are mutually distinct. Indeed if \(i+p=j+q\) with \(i<j\),
then \(j-i+q=p\). At type I position \(i\) use its complementary
price. This gives a dyadic by the preceding two-instance test.
The unit exception cannot give the equality since \(q>0\).
At type II position \(i\), for a same-color collision use its
other color, then close by \(c_i\) on the second instance. This
visits each actual hub exactly once. Reflect the order for minus
coordinates. Consequently on any set of \(a\) type I and \(d\)
type II sites, the number of distinct coordinates of either sign,
ignoring color, is at least
\[
                 \max(a,(a+2d)/2)\ \ge\ 2(a+d)/3.             \tag{4}
\]

Let \(h\) count the unserviced sites. Take the largest power
\(D\le m\), assuming \(m\ge16\). If \(D\le 3m/4\) use the first
and last \(t=m-D\) indices. The minus coordinates of the first
group lie in \([-b,t]\) by (3). The plus coordinates of the last
group lie in \([D,m+b]\). Translate the first group by \(D\).
The two sets must be disjoint since an equality gives a forbidden
dyadic price \(D\) across the path. Thus
\[
                        2(2t-h)/3\le t+2b+1.
\]
If \(D>3m/4\), take \(t=\lfloor m/2\rfloor\) at each end and
translate by \(D/2\). The combined available span, counted in
integer sites, is at most \(m-D/2+2b+1\). Therefore
\[
                         2(2t-h)/3\le 5m/8+2b+1 .
\]
In both cases
\[
                              m\le 16h+48b+64 .                  \tag{5}
\]
The actual distances to the two ends, as opposed to one common
price cap \(m/2+b\), matter in these comparisons.

## 4. Turning the path test into (1)

Delete the open interiors of all end blocks of order at most B,
keeping their joints. Record each such interior as a decoration
at its joint. Keep only bridges among the remaining edges. This is
a forest \(T\), with all original nonbridge incidences now either
inside the decorations or at sites of \(R\). If \(F\) is just a
nonbridge block all its vertices are in \(R\). Every component
of \(T\) meets \(R\), except that if \(R\) is empty there is one
component. These facts follow also directly from the block tree.
All decorations have connected open interiors. A decoration with
no other exterior site in \(F\) besides its joint can be set aside
as the bounded entire case.

Here are loose choices of constants, with no degree truncation.
Put \(b=B+1,\ H_0=200(b+1)\). For a size bound \(s\) write
\(L(s)\) for any computable upper bound on the number of types of
graphs on at most \(s\) interior sites with three named poles and
all incidences at interior sites specified. For instance count
all labeled graphs on \(s+3\) sites and multiply by \(s+1\).
Choose
\[
 \begin{split}
   M_0&=1+2B L(B),\\
   M_{j+1}&=M_0+2L(M_j)M_j\quad(0\le j<H_0),\\
   K&=(H_0+2)(M_{H_0}+1).
 \end{split}
\]
Select a maximum family counted by \(s_K\). Flag as anchors the
sites of \(R\) and the forest representatives of every vertex
of its selected open parts. A decoration vertex is represented
by its joint. Add one root per forest component as an anchor.
The anchor count is \(O_B(1+|R|+s_K)\). A candidate of size at
most K with no anchored representative is unsuccessful, by
maximality.

At any site, three identical decorations would give a successful
candidate by their actual union on the three common poles. More
precisely, apart from the decorations meeting selected open parts,
at most two of each type occur. For otherwise any one of the three
open parts supplies a further disjoint successful candidate. Hence
the total weight of all undecorated forest sites with their
**unselected** decorations is bounded per site by \(M_0\).
Decorations meeting selected open parts contribute at most
\(BKs_K\) additional sites in all.

Root the forest at its anchors chosen for that purpose. A
descendant subtree avoiding all anchors and of height at most
\(j\le H_0\) has total order, with its decorations, at most
\(M_j\). This assertion is needed only for subtrees attached
to a parent with another forest site outside the subtree and its
parent. At height zero use the decoration count. For the induction
each child subtree is a whole candidate with its parent as the
pole and has order at most \(M_{j-1}\). Three identical children
give a successful candidate, so there are at most
\(2L(M_{j-1})\) children. At a forest root with no exterior site,
the same child count applies whenever there are two or more such
children, since each has the other as an exterior site. A sole
child meeting no such condition needs only the size bound,
which itself follows by induction on its children.

Keep a core consisting of all ancestors of anchors, including
the anchors, and every forest site of descendant height at least
\(H_0\). It is a rooted subtree in each forest component. Outside
it all child subtrees at any core site have bounded order and
bounded count by the preceding argument, including at anchored
sites. Thus the total original order is \(O_B(|\mathrm{core}|+
Ks_K)\).

Two kinds of bounded connected pieces in the original graph will
be used. In each include all the small decorations specified at
the sites of the piece.

* At a nonanchor leaf of the core use its entire descendant
  subtree. It has height exactly \(H_0\), no anchor and at most
  \(M_{H_0}\) sites.
* In the nonanchor unary runs of the core, partition consecutive
  stretches into disjoint groups of \(H_0+1\) vertices, leaving
  a shorter remainder on each run. At each group include all
  children off the core and their descendants. Each group with
  these additions has order at most \(K\) by the same counts.

Each of the two lists separately has pairwise disjoint pieces
off the hubs. In the forest tree of a piece there are at most
two places with possible exterior incidences besides the hubs
and its own included decorations. These are the top and possibly
bottom of the piece. Use a diameter path in that tree, of length
\(m\ge H_0\). Project each of the at most two places to its first
hit on the diameter, and omit those hits and both endpoints from
service. This leaves at most four exceptions. At any other
diameter site, the two path edges do not exhaust its star in
\(H\). If there is a direct hub edge use it. Otherwise choose
a whole side subtree or a decoration at this site. This is a
candidate, since the side misses all the possible exterior
places, and its size and anchor conditions make it unsuccessful.

All prices to a hub in this side are bounded by (3). A path
from the diameter into a side follows a tree path of length at
most the distance to the nearer diameter end, by maximality of
the diameter. Once in a decoration it cannot exit except at
its one joint, so it uses at most B further edges including its
hub incidence. This proves the bound even when some leaves are
very far from the diameter. If two of the bounded pieces have
the same type, recording the tree, decorations, boundary places
and actual hub incidences, §3 applies. It contradicts (5) at
\(h\le4\). Consequently each list has bounded length by the
finite number of types on at most K sites.

The number of core leaves is now at most the number of anchors
plus a constant. So is the number of branching sites after
unary sites are suppressed. Splitting also at anchors gives
\(O_B(1+|R|+s_K)\) unary runs. Their shorter remainders and the
bounded number of full groups give the same bound for the
entire core, as required in (1).

For the rank version use the same small decorations, but take
a spanning tree in the remaining graph and flag both ends of
each omitted edge. There are at most \(2\rho\) such sites since
cycle rank adds over blocks. Every unanchored vertex then keeps
its whole star relative to the original tree test. In particular
any anchor-free hanging child subtree has precisely the same
outside neighbors in \(F\) as in the restored tree with
decorations. The two bounded-piece tests also avoid the new
anchors. This proves the rank improvement. The same proof only
needs each chosen open decoration to be a connected set of size
at most B with exactly one exterior neighbor in F, all those
neighbors outside the union of the disjoint open decorations.
If the retained graph is a singleton, the count of decorations
at it still applies whenever there are at least two of them.
With only one decoration this last case has order at most \(B+1\).

## 5. Bounded residual degrees

With \(\Delta(F)\le\Delta\), every nonbridge end block has order
bounded solely in terms of \(\Delta\), by [the many-hub
theorem](many_hubs.md). Indeed keep that block, all its edges to
the two hubs, and the hubs. In (T) of that theorem take the joint
and two other vertices as exceptions. Any tested set has two
external neighbors in the block by 2-connectivity. Without hub
contacts all its original incidences are in the block, forcing
three exterior neighbors by 3-connectivity of the host. Hence
one fixed \(B=B(\Delta)\) suffices. The case of a lone block
follows in the same way.

In particular for bounded residual degree and sublinear order of
the union of non-end nonbridge blocks in a growing contrary
sequence, **linearly many** bounded successful open parts are
necessary. They have only finitely many types, so one type occurs
linearly often off its three poles. Each occurrence gives the
same finite 3-connected obstruction constructively by §2.
Neither (1) nor this implication asserts that those bounded
three-pole obstructions do not exist. A large graph at an
arbitrary order need not itself be least among counterexamples.

## 6. Preserving the subcubic residual class

When \(\Delta(F)\le3\) one can require **exactly one edge from
the pole \(v\) to W** in every counted successful candidate.
This holds also for the [odd polygons](two_hub_odd_blocks.md)
and [other bounded unit-gcd blocks](two_hub_unit_blocks.md).
Indeed at bounded degree no success is needed in the elementary
count of short child subtrees and their number. There are at most
three children or decorations at each physical site. One can use
larger order bounds depending only on the fixed cutoff and this
degree. Anchor only the chosen open parts for this restricted
family, as well as the ordinary anchors. At each service position
used in the path test two physical path edges are occupied, leaving
at most one more incidence in F. If service is not direct this is
exactly a single bridge to the candidate. Thus every invocation
of the three-pole success test satisfies the restriction.

In \(T(W)-\{x,y\}\) the new common site \(v\) has degree exactly
three, and all other residual degrees were retained. If the
original graph was cubic off the two hubs, so is this new
3-connected graph. Thus the reduction is **within the same
comparison class** both for a subcubic residual and for a
host cubic off the two hubs. The two retained hubs in \(T(W)\)
have degrees divisible by three. This is an additional feature of
the finite reduced case. It makes no assumption that these degree
restrictions enforce the conjecture.

## 7. What the symmetric alternative means at arbitrary degree

A successful W can be copied any number \(j\ge3\) times on the same
three poles. The connectivity proof in §2 applies, and every
simple cycle uses at most three copies unless confined to one
already. Its length therefore still misses the powers. Conversely
consider any growing sequence of dyadic-free 3-connected graphs
in which deletion of three designated sites leaves components
of bounded order. There are unboundedly many components, each
seeing all three deleted sites. Three copies of some identical
type occur, so retaining just their incidences gives the graph
\(T(W)\) of §2. Its connectivity follows by the same argument.

In particular, without a degree restriction, the existence of
any growing family as in §1 with sublinear remaining rank after
removing **some uniformly bounded one-joint decorations** implies
the existence of a growing family with only three designated
sites outside components of uniformly bounded order. Conversely
the latter families on repeated W have the former form after
deleting just two of the three poles. The remaining pole carries
all the bounded decorations. The same forward implication applies
to the two nonbridge extensions. The reverse construction makes
the third degree unbounded and is not a reverse implication in
the subcubic or uniformly integrable residual classes.

## 8. A one-hub comparison on a terminal block

Let a nonbridge end block J of F, attached at \(z\), occur in
two disjoint copies off the hubs with the same interior marks
and actual label names. At least two interior sites of each
block are marked. In fact x and y are both needed by
3-connectivity, and a site seeing both would give a square
in the two copies. Form \(J'\) by adjoining one new apex a,
joining every marked interior site to it and adding \(za\).
The graph is simple and 3-connected. With a deleted, use the
2-connectivity of J. With a surviving, every component after
at most two deletions in J either contains z or reaches a mark,
since in the original host it could only leave through z or by
an actual spoke to a hub. All cycles avoiding \(za\) miss the
dyadics by the two-copy test.

Thus either \(J'\) is a finite 3-connected dyadic-free graph
with just one new high site, or a z-to-label passage through
this block has price one less than a power of two. In the
second case a bridge leading into z supplies an actual power
price at its other end. In the first case maximum degree in
\(J'-a\) is at most the original residual bound. If H was
cubic off the hubs, all sites of \(J'-a\) have degree exactly
three in \(J'\), since an articulation in a nonbridge end
block has precisely two incidences there in this cubic case.
The cap comparison does not justify dropping a step from
the price when the block is attached without a bridge.

[Local controls](check_two_hub_returns.py) and [receipt](check_two_hub_returns.txt)
are separate from the proofs.
