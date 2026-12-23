# Escaping ears yield a dense minor on intervals of the path

The only role of the host is a three-fan for certain
single-ear components. No dyadic or numerical path comparison is used
until applying [the escape theorem](minor_escape.md).

Let G have maximum degree Δ. Let P have m≥2 edges and be longest
between its ends in its own parity. Mark z vertices such that every
nonempty set off P with at most two outside neighbors contains a
mark. In particular it suffices to mark sites losing any incidence
of a 3-connected host, as deleting two sites leaves part of P.
Suppose n disjoint P-ears each visit graph distance at least R≥1
from P. Their tips are included in disjointness. One can take R an
integer by rounding up.

There is an absolute constant C and, for each Δ, a constant c_Δ>0
with the following property. Split P into v≤C(1+m/R) disjoint
consecutive vertex intervals of at most R sites. There is a simple
graph X on those intervals with

    |E(X)| ≥ c_Δ(n−z) − C v.                                 (1)

X is a minor of G. Each edge is represented by an ear of length at
least R. The selected ears are mutually vertex-disjoint, including
their tips. Even if one requires that each chosen ear have length
at most its index span, the same statement holds with the constants
adjusted. The partition can be refined arbitrarily before the counting
step, with v charged for the new number of intervals.

## Pairing in each exterior component

Write W for a component of G−P. The open interiors of its k≥2
given ears are disjoint paths in W, possibly single vertices.
Take a spanning tree containing all these paths. Contract each to a
marked node and prune to the minimal subtree through these k nodes.
This contracted tree need not have bounded degree. Write l for its
number of leaves, all marked.

* If l≥k/8, retain just the leaf paths as terminals. In the physical
  tree each such path meets the rest of the pruned tree by one edge.
  Expand all internal nodes, in particular every contracted internal
  path. Keep each leaf path contracted as a degree-one terminal.
  This tree has maximum degree at most Δ. It supplies at least
  (l−1)/Δ disjoint terminal pairs linked by mutually vertex-disjoint
  tree paths. Indeed root the tree and repeatedly take a deepest
  vertex having at least two terminal descendants, counting itself
  when relevant. Its descendant subtree contains at most Δ terminals
  since each child has at most one and a terminal root has degree
  one. Link two inside and discard the whole subtree. At most one
  terminal survives. Re-expanding and retaining the entire two
  terminal paths of each pair preserves disjointness. This is why
  a high-degree node produced by contracting a path is harmless.
* If l<k/8, at most l−2 nodes have degree ≥3 by the tree degree
  identity. There are at least k−2l+2 marked degree-two nodes. They
  lie in at most 2l−3 open chains between leaves and branching nodes.
  Pair consecutive marked degree-two nodes along each chain in
  disjoint successive pairs, losing at most one per chain. At least
  (k−4l+5)/2 pairs result. Expand each contracted node back to its
  path. The connectors between the two terminal paths in each pair
  meet no other selected path or connector.

In either case we have Ω_Δ(k) disjoint pairs of original ears, with
a private connector in W joining a site u of the first interior
to a site w of the second and otherwise missing both. Use the whole
first ear, the connector and the longer portion of the second ear
from w to one tip. They form a tripod with three distinct feet,
internally off P. Every pair passage has length ≥R. The first ear
has length ≥2R, and either other passage includes a portion of
length at least half the second ear.

For k=1 ignore W if it contains a mark, costing at most z original
ears over the whole graph. Otherwise the distant site has a three-fan
to distinct sites of P by vertex Menger. Indeed a separator of size
at most two, even using P sites, would leave it in an unmarked set
off P with at most two outside neighbors. The three arms cost at
least R each. Their interiors are in W.

The resulting tripods have disjoint interiors. At most Δ use any
one P site, since they use different incident edges. Keep a greedily
chosen vertex-disjoint subfamily at a loss factor at most 3Δ.
This gives at least c'_Δ(n−z) tripods. No terminal assignment or
maximum-price property inside W is needed.

## A common cut removes every short-bin exception

For each pair of feet in a selected tripod consider the actual
tree path of length p and its closed interval on P, of index span S.
Call it lengthening when p>S. Its saving S−p must be odd, since
P is a parity maximum.

All lengthening intervals meet pairwise. Two in one tripod already
share a foot. Two disjoint intervals from different tripods would
give a simultaneous positive even lengthening. Take a common
integer q by the interval Helly property, omitting this step when
there are none. Make q a singleton bin, cutting each side into
bins of at most R sites. No tripod has two tips in one bin. Such
a passage would have p≥R>S and its interval would miss q. This
works also for real R by first rounding up. It removes the need
to charge an exceptional bin of R sites.

There is a further useful observation about all lengthening pairs.
Two in distinct tripods cannot strictly interlace. If their tips
are a<b<c<d and the paths join a,c and b,d, use the two paths and
reverse the line segment from c back to b. The omitted length is
(b−a)+(d−c), less than the sum of spans, hence less than the sum
of prices. The gain is even since the two gains against their
individual spans are odd. In one tripod strict interlacing is
impossible as well. Thus the simple graph of all bin pairs admitting
lengthening passages in this family is outerplanar, with O(v)
edges.

## Heavy and light pairs

For a bin pair in a tripod record the bit S−p modulo two. Two
tripods using a common bin pair with equal bit must have **reverse**
orders of their tips in those two bins. Otherwise the same reversal
as above omits two within-bin gaps of total length <2R and inserts
two passages of total length ≥2R with an even gain.

Call a pair heavy when it occurs in at least five selected tripods.
Heavy pairs cannot interlace strictly. From each of two such pairs
choose two tripods of the same bit for that pair, using four distinct
tripods in all. This is possible even after discarding the first
two chosen tripods. Number the eight used tips in path order.
The pairs are 16,25,38,47. The trace

    1,6,7,4,5,2,3,8

with the old prefix and suffix is one simple path. It omits only
gaps 12,34,56,78 of total length <4R. The new price is ≥4R,
and the gain is even by the two agreements of bits. This is
impossible.

The heavy pairs thus form an outerplanar graph. It has O(v)
triangles, for instance by peeling vertices of degree at most four.
Each triangle supports at most eight selected tripods. Two with
the same three bits would have agreeing tip orders in some two of
the three bins, contrary to reverse order there. Thus O(v) tripods
use only heavy pairs.

From every remaining tripod choose one light pair. Keep just one
tripod per resulting bin pair, losing a factor of at most four.
If desired drop all representatives with lengthening passages,
at cost O(v) by the earlier outerplanarity. Retain the actual
selected paths and the intervals of P, deleting all unused edges
including those joining consecutive bins. Contract each bin to
one vertex and each selected path to one edge. The internal sites
of these paths are disjoint from all bins and from each other,
so this is the claimed physical minor X. The assertion (1) follows.

## Extensions

If G excludes a fixed clique minor, Mader's linear edge bound for
simple minors gives n=O_Δ,h(1+m/R+z). This implies (E) of
[the escape theorem](escape_paths.md) whenever z=o(m), with its other hypotheses still
required for the exact path conclusion.

Here are several less restrictive hypotheses giving the same escape
conclusion.

1. If G has Euler genus g then n=O_Δ(1+m/R+g+z), by the elementary
   simple-graph surface edge bound on X. In particular g=o(m)
   suffices, including unbounded genus and unbounded clique minors.
2. Suppose deleting a set Y of vertices and edges makes G a member
   of an arbitrary fixed proper minor-closed class, or makes its
   Euler genus g. Do this **after** the physical tripod extraction.
   Discard tripods meeting a deleted vertex or edge. There are at
   most |Y|, since the tripods are vertex-disjoint. Split bins at
   deleted path edges and omit deleted path sites, increasing their
   count by at most O(|Y|). All retained turns and bin contractions
   are now available in G−Y. The same bounds hold with O_Δ(|Y|)
   added. Thus one may also allow |Y|=o(m).
3. More generally, let a(t) bound the average degree of every simple
   minor model consisting of disjoint P intervals of at most t sites
   linked by disjoint ears of length ≥t and at most their respective
   index spans. Only tip-disjoint ear models are needed. If a(t)=o(t)
   uniformly in the sequence, (1) gives (E), since
   limsup n/m ≤ O_Δ((1+a(t))/t) at R=t. One may pay o(m)
   deletions for each fixed t before imposing this bound as in 2.
   This density hypothesis concerns the distinguished path and
   includes no restriction on minors remote from it.

Conversely if (E) fails, along a subsequence take n≥ρm and
R tending to infinity as slowly as desired. In (1) we get
Ω_{Δ,ρ}(m) edges on O(m/R) vertices. The maximum degree is at
most R since tips are distinct. By deleting vertices of small
degree one obtains a subgraph with minimum degree Ω_{Δ,ρ}(R)
and Θ_{Δ,ρ}(m/R) vertices, still represented by those long ears.
One may first keep a bipartite subgraph with at least half the
edges. This is a stronger obstruction than just unbounded clique
minor order. In particular the Euler genus needed, even after
arbitrary o(m) edits, is linear in the path length.

A drawing variation permits **linearly many crossings away from P**.
Suppose there is a drawing on a surface of Euler genus g=o(m)
with only o(m) crossing points involving any P edge, and O(m)
crossings otherwise. Use ordinary drawings in general position.
Delete the edges involved in crossings with P as in item 2.
For the retained simple X one can contract the crossing-free
bin segments in small neighborhoods and smooth the internal sites
of the chosen ears. This gives a drawing of X with at most O(m)
crossings. Erase self-loops of drawn arcs at their self-intersections
if needed, keeping endpoints, so crossings are only between distinct
edges. These edges have at least three distinct endpoints.

Induce on vertices retained independently with probability p. Discard
one edge per remaining crossing and use the surface edge bound, then
take expectations. Writing e=|E(X)| and q=O(m) for the crossing
count before sampling gives

    p² e ≤ 3pv + 3g + p³ q.

For fixed R use p=R^(−1/2) and take the upper limit as m grows.
The bound (1) gives limsup n/m=O_Δ(R^(−1/2)) with constants also
depending on the drawing bound, provided z=o(m). Thus (E) holds.
The distinction for crossings on P is needed for this argument.
Contracting an arbitrary crossed path need not preserve crossing
number.

For completeness the fixed clique input can be replaced by the
following elementary weak estimate. Put a_2=1 and a_h=2a_{h−1}+1
for h≥3. Every nonempty simple graph with at least a_h times
its order in edges has a K_h minor. Induct on h and take a
smallest-order counterexample at this density. It has an edge,
and contracting any edge then simplifying loses more than a_h
edges by minimality. Thus each edge has at least a_h common
neighbors. The neighborhood of any nonisolated vertex has
minimum degree at least a_h and therefore edge density at
least a_{h−1}. By induction it has a K_{h−1} minor. Add the
original vertex as one more branch set. The base h=2 is immediate.
