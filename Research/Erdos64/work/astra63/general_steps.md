# Paths two apart through a fixed edge

**Theorem.** Let \(J\) be a finite simple 2-connected graph of
minimum degree at least three, \(xy\) any edge, and \(K=J-xy\).
If \(K\) contains no square, then there are
two simple \(x\)–\(y\) paths in \(K\) whose lengths differ by
exactly two.

Equivalently, two simple cycles of \(J\) containing \(xy\) have
lengths differing by two. Triangles are allowed, and there is
no upper degree bound at the roots or elsewhere. Lengths always
count physical edges. The conclusion prescribes neither the parity
nor the absolute lengths. In particular it does not force either
to be a power of two.

**Written argument, 2026-12-11.** The proof below gives the common
setup and reductions for the [connected case](step_connected.md)
and [split case](step_split.md). It uses no minimality. The
[vertex version](vertex_steps.md) fixes two incidences at a cubic
vertex, and the [terminal application](terminal_comparison.md#steps-of-two-in-both-minimal-cases)
covers both branches of the comparison with Erdős #64.

## The 3-connected case

Assume first that \(J\) is 3-connected. Suppose no two simple
\(x\)–\(y\) paths in \(K\) have lengths differing by two.
We call \(x,y\) the roots. Set \(D=J-\{x,y\}\), which is connected.

### If \(D\) has no even cycle

There is no theta in \(D\), since two of the three arms of a theta
have the same parity. Hence each nonbridge block is an odd cycle,
since any chord or further ear would give a theta. Every leaf
must be adjacent in \(K\) to both roots by minimum degree, so
there is at most one leaf by square exclusion. A vertex of degree
two in \(D\) must be adjacent to at least one of \(x,y\). Color
each such vertex by a choice of one of those roots. Two sites
separated by a two-edge path in \(D\) cannot have the same color,
as that would give a square in \(K\).

If \(D\) is just a cycle, this coloring is impossible since stepping
by two on an odd cycle gives another odd cyclic order. A single
vertex violates minimum degree and a lone bridge gives two leaves.
Thus we may use the at least two end blocks of \(D\).

In a cycle end block of length \(m\ge5\) number the consecutive
noncut vertices \(1,\ldots,m-1\). Their colors at separation two
are opposite. In particular some neighboring sites have opposite
colors. There are also sites three apart with opposite colors. If
\(m=5\), sites 1 and 4 have different colors by the two-edge arc
through the cut vertex. For \(m\ge7\), take sites 1 and 4 if the
first two colors agree, and 2 and 5 otherwise. The one-edge and
three-edge segments between the respective pairs extend by their
root incidences to paths of lengths three and five in \(K\).

Thus all cycle end blocks are triangles. The two noncut vertices
in each such triangle have opposite colors by their two-edge path
through the cut vertex. They supply paths of lengths three and
four between the roots. If there is a leaf, use its length-two
path with length four. Otherwise take two triangle end blocks.
Join their cut vertices by a simple path, trivial if they coincide.
This path avoids the noncut sites of both triangles. From \(x\)
use the first triangle's \(x\)-colored site and reach its cut vertex
either directly or by the other triangle site. At the other end
use the analogous routes to \(y\). The two unit increments are
independent, so the two shorter choices and the two longer choices
give a difference of two. This finishes the case without an even
cycle in \(D\).

### Choice of an even cycle and exterior

Use even cycles \(C\) in \(D\). Call the case **connected** if
some such \(C\) admits an \(x\)–\(y\) path in \(K-V(C)\).
In that case restrict attention to such cycles. Let \(Y\) be
the component containing the roots in \(J-V(C)\), and \(L\)
the 2-connected block of \(Y\) through \(xy\), which exists by
the exterior path. **First maximize the order of \(L\)**, then
maximize the order of \(Y\), then minimize the length of \(C\).
In particular an alternative cycle disjoint from \(L\) whose
exterior contains an ear enlarging \(L\) is impossible, even if
other vertices of \(Y\) are lost.

Otherwise call the case **split**. Write \(X,Y\) for the components
of \(x,y\), respectively, in \(K-V(C)\). Maximize the order of
\(Y\), allowing exchange of the root names, then minimize the
length of \(C\).

In both cases write \(|C|=2h\), so \(h\ge3\).
Number the sites of \(C\) modulo \(2h\). There is at most one
chord, and its ends have the same parity. Indeed a chord spanning
an odd number of steps gives a shorter even cycle. Two chords of
even separation sharing an end give a shorter even cycle by using
the arc between their other ends avoiding the shared end. Two
noncrossing disjoint chords replace two disjoint even arcs by
single edges. For two crossing chords the two cycles using both
chords and opposite arcs are even, and their lengths sum to
\(2h+4\), so one is shorter. All these shortenings preserve or
enlarge the chosen exterior structures.

A **link** is an edge from a cycle site to a vertex off \(C\).
A site with a link is **available**. Unavailable sites can only
be chord ends, since each site has degree at least three.
On the available sites form the **index graph** \(F\) joining
indices at cyclic separation \(h-1\). If two adjacent sites of
\(F\) admit disjoint paths in \(K\) to \(x,y\) with interiors
outside \(C\), the same two tails joined by either arc of \(C\)
give the required lengths differing by two. Hence this cannot
occur.

Before removing unavailable sites the index graph has
\(\gcd(2h,h-1)\) components. For odd \(h\) the two parity classes
are the components and both possible deletions are in a single
class, so \(F\) has at most three components. For even \(h\)
the original order is cyclic, so \(F\) has at most two components.
An isolated site occurs precisely when there is a chord at cyclic
separation two and **both ends are unavailable**. If the chord
ends are \(i-1,i+1\), the unique isolated site is \(j=i+h\).
Indeed these are the two index neighbors of \(j\) before deletion.
The site \(i\) is available since it is not a chord end.

### Parity and the exterior of the cycle

**Tree parity observation.** Given three links from a connected
region outside \(C\) to three distinct cycle sites, join the
exterior ends by a tree within the region and retain the three
links as pendant edges. Comparing the two binary colorings on
the tree and cycle shows that some pair of the three sites has
the same path parity in both. Joining the tree path by either
arc between those sites gives an even cycle. In particular we
can omit any specified site different from the two ends. When
the region avoids \(Y\) and both roots, omitting a site linked
to \(Y\) enlarges that component and preserves \(L\) if present.

**Two-contact lemma (auxiliary path lemma).** Let \(W\) be a
nonempty connected set off \(C\), disjoint from the roots.
Suppose that in \(J\) all
its neighbors outside \(W\) are among three distinct vertices
\(a,p,q\), where \(p,q\) are sites of \(C\) each linked to \(W\).
Form \(T\) from \(W\) and its links to \(p,q\), retaining all
edges within \(W\) and **omitting** the edge \(pq\) if present.
Suppose \(T\) has no even cycle and no \(p\)–\(q\) path of the
same parity as the arcs of \(C\) between those sites. Then \(T\)
is a path whose internal vertices all meet \(a\), and
\(|W|\in\{1,2\}\). In particular its sites \(p,q\) have opposite
parity for \(|W|=1\) and the same parity for \(|W|=2\).

To prove the lemma, every nonbridge block of \(T\) is an odd
cycle by the theta argument. A leaf can only be \(p\) or \(q\),
since each vertex of \(W\) has lost at most its edge to \(a\).
In a cycle end block, if all its noncut vertices belong to \(W\),
then each has degree two in \(T\) and so meets \(a\). Two of
these sites have a two-edge path within the block, also in a
triangle by using the cut vertex. This gives a square in \(K\).
Thus when \(T\) has several blocks, every end block contains
\(p\) or \(q\) as a noncut vertex, so the blocks form a chain
from \(p\) to \(q\). A cycle block permits both parities by
using either arc between its entry and exit. The same holds
for a single cycle block. Hence \(T\) is a path. All internal
vertices meet \(a\), and three consecutive such vertices would
give a square in \(K\). This proves the lemma.

**No extra exterior component.** Suppose \(A\) is a component
of \(K-V(C)\) with neither root. Its neighbors are at least
three distinct sites of \(C\) by 3-connectivity. If it contacts
four or more, choose three missing a fixed site linked to \(Y\)
and apply tree parity in \(A\), omitting that site. This enlarges
\(Y\) while preserving \(L\) if present. If it contacts just
three, apply tree parity to these three. The same contradiction
follows unless the chosen pair includes every contact of \(Y\).
In the connected case \(Y\) has at least three distinct contacts
by 3-connectivity, so this already excludes \(A\).

In the split case both \(X,Y\) have at least two distinct contacts
since \(xy\) is their only other exit. The remaining possibility
is that \(A\) contacts \(p,q,r\) and \(Y\) contacts exactly \(p,q\).
Use the two-contact lemma on \(W=A\), with sites \(p,r\) and
external vertex \(q\). An even cycle in the corresponding \(T\)
would avoid \(Y\) and \(q\) and allow \(Y\) to grow. A parity-agreeing
\(p\)–\(r\) path also permits growth by closing it with the arc
omitting \(q\). Thus all vertices of \(A\) meet \(q\). Interchanging
\(p,q\) in the same argument shows they all meet \(p\) as well.
Two vertices of \(A\) would give a square in \(K\). For a singleton,
two of its three contacts have the same parity. The two links
and the shorter arc give an even cycle of length at most
\(h+2<2h\), disjoint from \(Y\). This also contradicts the choice
of \(C\). Hence all exterior components contain a root.

### Projections and sides

In the connected case project the outer end of each link to itself
if it lies in \(L\), otherwise to the unique vertex of \(L\)
where its component off \(L\) attaches. Distinct projections of
links at adjacent sites of \(F\) give forbidden disjoint tails.
Indeed subdivide \(xy\) in \(L\), take a two-fan from the new
vertex to those projections and remove the new vertex. This
gives disjoint paths from \(x,y\) in \(L-xy\) to the projections,
allowing trivial paths. Extend through separate attached components
where necessary and along the two links. Therefore on each
**nontrivial** component of \(F\) all links have the same projection,
including multiple links at one site. At the possible isolate no
such assertion is made.

Every vertex of \(L\) with a neighbor outside \(L\) occurs as a
projection, since an attached component missing \(C\) would give
a cut vertex. At least three such vertices exist by 3-connectivity
and \(|L|\ge3\), including when \(L\) is a triangle.

In the split case each available site is linked to \(X\) or
\(Y\). Adjacent sites of \(F\) cannot have links to opposite
sides since disjoint tails then exist. Thus each nontrivial
component of \(F\) uses only one side. Again an isolated site
may have links to both sides.

The [connected case](step_connected.md) and the
[split case](step_split.md) complete the 3-connected argument
from these common facts.

## Passing from the 3-connected theorem to 2-connectivity

Once the connected and split cases are proved, the 2-connected
statement follows as below. If \(J\) is not 3-connected, take
a two-vertex cut \(\{a,b\}\) and a component \(W\) of its
complement avoiding \(x,y\). Such a component exists since
\(xy\) is an edge. Choose the cut and component minimizing
\(|W|\). Both cut vertices have neighbors in \(W\), and
\(|W|>1\) by minimum degree. If one cut vertex has a unique
neighbor \(w\) in \(W\), replace that cut vertex by \(w\) in the
separator. A component in \(W-\{w\}\) gives a smaller eligible
choice. Thus \(a,b\) each have at least two neighbors in \(W\).

Form \(J_0\) from \(J[W\cup\{a,b\}]\) by adding \(ab\) if
absent. It is simple with minimum degree at least three. It is
2-connected, since after any vertex deletion a path in \(J\)
may replace an excursion through the exterior by \(ab\). There
can be no such excursion in a simple path when only one cut
vertex remains. It has no two-vertex cut. After any pair deletion
other than \(a,b\), one or both of \(a,b\) remain in a single
component, and any other component would be strictly smaller
than \(W\) and separated by the same pair in \(J\). Deleting
\(a,b\) itself leaves \(W\) connected. Thus \(J_0\) is
3-connected. Its edge-deleted graph \(J_0-ab\) is a subgraph
of \(K\), including when \(xy=ab\). Apply the 3-connected
result at \(ab\).

If \(xy=ab\), these paths already suffice. Otherwise \(J-W\)
with \(ab\) added if necessary is also 2-connected by the same
excursion argument. It has at least three vertices. Take a cycle
through \(ab\) and \(xy\), which exists by subdivision and
2-connectivity. Removing \(ab\) leaves a physical \(a\)–\(b\)
path through \(xy\) outside \(W\). Together with each of the two
paths just obtained it makes a simple cycle in \(J\), since the
two sides meet only at \(a,b\). Remove \(xy\) from each to get
the required paths.

## Arbitrary terminal degrees

**Corollary.** Let \(A\) be a finite simple graph of order at
least three with distinct terminals \(u,v\). Suppose \(A+uv\)
is 2-connected, every vertex other than \(u,v\) has degree at
least three, and \(A-uv\) has no square. There are two simple
\(u\)–\(v\) paths avoiding the possible edge \(uv\), with lengths
differing by two. There is no degree hypothesis at the terminals.

Delete \(uv\) if present. This preserves the completion and all
nonterminal degrees. Both terminals retain at least one neighbor.
If both have degree at least two, the fixed-edge theorem applied to
the completion suffices. Otherwise suppose \(u\) has sole neighbor
\(u'\). Delete \(u\), replacing that terminal by \(u'\). The
new completion is 2-connected. Indeed it suppresses the bivalent
vertex \(u\) in the old completion, so paths after any one vertex
deletion can replace the excursion through \(u\) by \(u'v\).
The old graph had at least four vertices by the nonterminal
degree condition, so the new completion has order at least three.
The interior degrees still suffice and the graph before completion
is a subgraph of the preceding square-free deletion. Induct on
order, deleting the new terminal edge as well if it exists.
Extend the two paths by \(uu'\), without repeating a vertex.
The alternative leaf at \(v\) is symmetric.

In particular, in a 2-connected square-free graph of minimum degree
at least three, for **any** distinct \(u,v\) and **any** component
\(W\) after their deletion, there are two such paths internally in
\(W\). Restrict to \(W\cup\{u,v\}\). Completing the pair preserves
2-connectivity by the same excursion replacement, and all nonterminal
degrees are unchanged. This is a separate pair per component, with
no assertion that different components realize the same lengths.
