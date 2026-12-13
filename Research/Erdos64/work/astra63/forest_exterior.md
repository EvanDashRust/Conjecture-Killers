# Long paths with a forest outside force dyadic cycles

A graph is finite, simple and undirected. All paths and
cycles are simple. A dyadic cycle has length a power of
two at least four. An edge transversal meets every such
cycle. A feedback vertex set meets every cycle.

**Theorem.** There is an absolute constant \(c>0\) such
that the following holds for every 3-connected graph \(G\)
of order \(n\). If the union of at most \(cn\)
vertex-disjoint paths and cycles contains a feedback
vertex set, then **every edge transversal of the dyadic
cycles has at least \(cn\) edges**.

The paths and cycles here can have any length, including
singleton paths. In particular the result applies to a
sufficiently large 3-connected graph with a dominating
cycle, or even a path whose deletion leaves a forest.
There are no upper degree assumptions, local comparisons
or minimum-order hypotheses. The proof extends the
[almost spanning argument](one_hub.md#almost-spanning-paths-remove-every-degree-restriction).
It does not assert a linear number of vertex-disjoint
dyadic cycles.

Here is a related conclusion without a feedback hypothesis.

**Complementary cycles.** For each fixed \(\alpha>0\)
there are \(b\) and \(\delta>0\) as follows. Suppose at
most \(\delta n\) disjoint paths and cycles in \(G\)
cover at least \(\alpha n\) vertices. Then either every
dyadic edge transversal has size at least \(\delta n\),
or the complement of these vertices contains at least
\(\delta n\) vertex-disjoint cycles of length at most \(b\).
The latter cycles need not be dyadic.

## Why a feedback cover has positive density

For the first assertion suppose to the contrary that
there are graphs with a transversal \(X\) of \(o(n)\)
edges and a feedback set covered by \(o(n)\) disjoint
paths and cycles. The orders must diverge since a
3-connected graph contains a cycle. Write \(P\) for
the covered vertex set. We show \(|P|=\Omega(n)\).

Put \(D=G-X\), dyadic-free, and let \(R\) be \(P\)
together with the endpoints of \(X\). Then \(D-R\)
is a forest and all its sites have degree at least
three in \(D\). A family of paths of fixed length
two or four between sites of \(R\), with mutually
disjoint interiors off \(R\), has size \(O(|R|)\).
Indeed use one fixed length at a time. For distinct
ends the projected edges form a simple graph on \(R\).
Parallel edges would give a dyadic by using the two
paths, and every simple dyadic in the projection lifts
to one with length multiplied by two or four. Thus
the [hereditary linear edge bound](apex_limit.md#choosing-the-thresholds)
applies.

Each isolated site or leaf of the forest has at least
two distinct neighbors in \(R\), so there are \(O(|R|)\)
such sites by the length-two bound. By the forest
degree sum the total degree at branching sites is
\(O(|R|)\) too. The degree-two sites thus form \(O(|R|)\)
path intervals, allowing singletons. Take successive
disjoint triples in each. Both ends of a triple have
neighbors in \(R\), and two such neighbors cannot
coincide since the triple would give a square with
that common neighbor. Each triple therefore supplies
a length-four path in the bound above. Only \(O(|R|)\)
sites of the forest remain, so \(n=O(|R|)\), which
proves the claim.

## A limit with off-path vertices

It suffices now to prove the complementary cycles assertion.
Otherwise, with \(\delta=1/i\) and \(b=i\), take a
sequence with \(n\to\infty\), with \(o(n)\) paths and
cycles covering \(P\) of size at least \(\alpha n\)
and a dyadic transversal \(X\) of \(o(n)\) edges.
For each fixed bound there are only \(o(n)\) disjoint
cycles of order below that bound in \(G-P\). Choose
a diverging bound slowly enough that a maximal packing
of cycles up to it in \(G-P\) uses \(o(n)\) sites.
This is possible also by taking the bound
\(\lfloor\sqrt i\rfloor\). Remove the vertices of
this packing in the initial deletion below.

Open each designated cycle by forgetting one edge of
its path decoration and orient all the resulting paths.
Work in \(D=G-X\). Take the [marked uniform-root limit](one_hub.md#uniform-rooting)
off a set \(Y\) of \(o(n)\) vertices, including the ends
of \(X\), ends of all paths, the small-cycle packing
just selected and enough high-degree sites for uniform
integrability in the residual graph. A mark records
adjacency in \(D\) to \(Y\). Degrees in the limit are
at least three counting at most one mark, and the
graph stays dyadic-free when all marks are joined to
a single fresh apex. This uses the [hub packing test](apex_limit.md#marks-and-path-packing)
for the dyadic-free \(D\).

The remaining path sites lie on disjoint double rays
called lines, with root probability at least \(\alpha\).
Indeed the path breaks have only \(o(n)\) neighboring
path sites, invisible in each fixed neighborhood by
uniform integrability. Outside the lines the induced
limit graph is a forest by the initial packing deletion.
All statements apply throughout the root component by
mass transport.

## The finite-side tests

The two tests in the [one-hub proof](one_hub.md#uniform-rooting)
hold in this limit.

* There is no finite nonempty set with at most one
  exterior neighbor. A set meeting a line already has
  two exterior neighbors on that line. Otherwise take
  a connected component of the set, a finite tree. A
  singleton needs at least two physical neighbors by
  the degree condition with at most one mark. In a
  larger tree, two different leaves must each see the
  sole exterior neighbor and also have a mark. This
  gives a square through the common apex, impossible.
* There is no finite nonempty **unmarked** set with
  at most two exterior neighbors. Transfer such a
  connected set with all its incidences back to an
  approximant. Its sites avoid \(Y\), have no edges
  to \(Y\) in \(D\) and are not endpoints of \(X\).
  Thus their full stars are present even in \(G\).
  Deleting at most two sites would separate a bounded
  nonempty set from the rest of a growing graph,
  against 3-connectivity.

For the first assertion of the note, where the
complement is itself a forest, one can simply omit
the small-cycle packing deletion.

## Excluding the lines

Now the [marked and unmarked exclusions](one_hub.md#marked-components)
apply. To detail the scope, the marked proof uses only
the first test, unimodularity with finite mean, the
degree condition and dyadic exclusion with a common
apex. It rules out lines on a marked component. On
the unmarked event the conditional finite-host splitting
uses the 2-connectivity of \(G\), the vanishing inner
boundary in the residual graph and the initial damage
from the endpoints of \(X\). The extra sites placed
in \(Y\) cause no change, since every contact with
\(Y\) was marked. Hence at most two ends remain and
the required edge deletions to finite components are
available. The second finite-side test excludes traps.
The two-ended and the [one-ended line arguments](diffuse_unbounded.md)
of the same proof then rule out a line root here as
well. This contradicts the positive root probability
and proves both assertions.

## A stronger hand argument for a cactus outside

A theta graph consists of three internally vertex-disjoint
paths with the same two distinct ends, the paths being
distinct. A graph with none is called a cactus, allowing
a forest or disconnected graph. Its blocks are single
edges or cycles. Indeed any additional edge or path
between two sites of a cycle, otherwise missing the
cycle, would give a theta graph. A 2-connected block
containing a cycle can have nothing else by this test
and the two-fan lemma. This also works in a locally finite
infinite graph.

**Strengthening.** There are absolute \(c>0\) and \(b\)
such that for **any** family of at most \(cn\)
vertex-disjoint paths and cycles in an \(n\)-vertex
3-connected graph \(G\), at least one of the following
holds.

* Every dyadic edge transversal has at least \(cn\) edges.
* Outside the family there are at least \(cn\)
  vertex-disjoint theta graphs of order at most \(b\).

Here the family can be empty. For this formulation
require \(n\ge b\). In particular it suffices in the
first theorem to leave a cactus outside the covered
sites, for all sufficiently large orders. This strengthening
uses no finite width calculation.

### A finite cactus cannot hang between two sites

Suppose a finite nonempty connected cactus \(U\) has
edges also to two additional sites \(v,z\), with no
further neighbors. Require every site of \(U\) to have
degree at least three after adding these incidences.
We show that there is a square or an octagon. The edge
\(vz\) is unnecessary.

Call \(v,z\) the two colors. A site seeing one is said
to carry that color. Every degree-two site in \(U\)
carries at least one color, and every leaf carries both.
Sites connected by a two-edge path in \(U\) cannot share
a color, by the square. The singleton case violates the
degree condition. Two leaves give a square using both
colors. If \(U\) is just a cycle, a triangle would need
three colors. On a cycle of length at least six take
two disjoint triples of consecutive sites. In each
triple its ends must carry opposite colors, yielding
two internally disjoint length-four paths between the
color sites and hence an octagon. A cycle of length
four already suffices, and length five is impossible
since steps of two would require alternating colors
on an odd cycle.

Assume there is more than one block. An end block of
the block-cut tree is either a leaf edge or a cycle.
An end cycle of length at least five gives a length-four
path between the color sites avoiding the cut vertex,
by three consecutive private sites. It also gives a
length-three path avoiding the cut vertex, by taking
two adjacent private sites with different colors. Such
a pair exists by choosing one color per site of the
triple. In an end triangle the two private sites have
different colors by their two-edge path through the
cut vertex, so they give a length-three path avoiding
the cut vertex and a length-four one using it.

Two end cycles therefore close an octagon by their
length-four paths, except possibly two triangles
sharing the same cut vertex. In that case two private
sites of different triangles carrying the same color
give a square with the common cut vertex. Thus there
can be at most one end cycle. There must be exactly
one end cycle and one leaf edge, since there cannot
be two leaves. The block-cut tree is a path.

Let \(f\) be the leaf and \(w\) its neighbor. A site
at distance two from \(f\) in \(U\) cannot carry
either color. If \(w\) lies on a cycle, at least one
of its two cycle neighbors is a non-cut site, since
the cycle has at most two cut sites including \(w\).
That neighbor needs a color, impossible. Thus \(w\)
has degree two in \(U\), with another neighbor \(q\).
This \(q\) has no color and so degree at least three
in \(U\). It is the first cut site on a cycle.
If this is the end cycle, both its neighbors there
need colors, both different from a color of \(w\).
They would share a color at distance two, impossible.
Otherwise at least one of its two cycle neighbors,
say \(u\), is a non-cut site with a color. The path
\(f,w,q,u\) extends by different colors at its ends
to a length-five path. It avoids all private sites
of the end cycle. Close it with the length-three path
there to obtain an octagon. This proves the finite claim.

### Transfer without a positive path fraction

For a contrary sequence take \(c=1/i,\ b=i\), so
\(n\to\infty\). Use precisely the previous limit
construction with a maximal packing of theta graphs
of order at most \(\lfloor\sqrt i\rfloor\) in the
exterior in place of the small cycles. Their vertices
are \(o(n)\) as before. In the limit the off-line
graph is a cactus. A finite nonempty side behind at
most one site must be off all lines, so take its
connected component with its one possible attachment
and the formal apex. All interior degrees are at least
three including the mark edges. Missing attachment
sites can be added as isolated sites for this check.
The finite cactus claim rules this out. The second
finite-side test is unchanged.

As before, the one-hub argument excludes any line.
It remains to rule out a component with **no** line,
which would now itself be a cactus. All its blocks
are finite. On the marked event this contradicts the
[all-finite-block part](one_hub.md#marked-components)
of the marked exclusion, using the first finite-side
test. On the unmarked event the at-most-two-end result
and that same test leave a double chain of finite
blocks and bridges by the [block argument](unique_block.md#proof).
It has a nonbridge block by minimum degree three, so
its interior off the two contacts violates the second
finite-side test. Thus there are no possible components,
proving the strengthening.

## A separate computer-assisted variant

The first theorem also holds, with a possibly smaller
absolute \(c\), if every component left outside the paths
and cycles has either treewidth at most two or pathwidth
at most three. Different components can use different
bounds. This uses the previous finite width checks.

In a contrary sequence remove the \(o(n)\) transversal
edges. The covered set \(P\) again has order \(\Omega(n)\).
Indeed apply [external expansion](external_vertices.md)
to the entire exterior in the dyadic-free graph, since
it has treewidth at most three, all exterior neighbors
are in \(P\), and at most \(o(n)\) sites have lost degree.
Take the same limit without needing any small packing
deletion. Every finite connected off-line subgraph has
one of the two width bounds, by local transfer and
heredity.

For the first finite-side test take such a finite
connected side with its attachment and the formal apex.
These two additional sites are the only exceptions to
degree at least three. They can both be placed in
every bag of the original decomposition. The resulting
width is at most five for a path decomposition in the
second case, so the [prefix calculation](width_dp.md)
excludes this graph even with arbitrary degrees at the
two exceptions. Indeed the two exceptions are retained
in a final bag. In the first case the resulting treewidth
is at most four even upon completing the two exceptional
sites to a clique. Use the [two-boundary consequence](external_vertices.md#a-bounded-length-lemma-with-one-merged-vertex)
there, stripping possible exceptional leaves as in
that argument. The clique completion is for the
decomposition only, and the forced dyadic uses physical
edges in the component with the formal apex. Thus the
first test holds in either case. The second test and
the exclusion of a positive line probability are
unchanged, a contradiction.
