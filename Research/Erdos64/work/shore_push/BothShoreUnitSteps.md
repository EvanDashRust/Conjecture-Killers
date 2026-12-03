# Consecutive path lengths on both sides of a physical two-edge cut

Suppose G has minimum order globally among finite nonempty simple graphs
of minimum degree at least three without a simple dyadic cycle. If two
edges ac,bd separate it into connected shores P,Q with distinct ends
a,b in P and c,d in Q, then **each physical terminal-path spectrum
contains two consecutive integers**. The graph need not be cubic.
Either pair of terminals may be adjacent. In particular there exist
three consecutive physical simple cycle lengths through both cut edges.

Use the proved-in-writing polynomial implication of TangledDescent.md:
G has no cyclic bipartite subgraph with at most three vertices of
degree below three within the subgraph. Briefly, peel to a cyclic
2-core, with a,b vertices per side and at most three degree-two
sites. One orientation has 2b−(number of low midpoints) ≥2a−1.
The binary incidence-pair polynomial, omitting one branch test, has
degree at most 2a−2 and value one at zero. Its parity sum forces a
nonzero routing whose branch graph has at most one low site. A parallel
edge gives a physical square; otherwise every cycle doubles using
private middle sites. Prune a leaf if needed. A lone degree-two site
is repaired by wedging two copies, of order at most 2a−1<a+b≤|G|.

**Localize the cut.** G is connected by leastness. For an articulation
v choose a smallest component U of G−v. Three or more neighbors of v
in U give a physical smaller counterexample. A single neighbor gives
a graph on U with at most one degree-two site; wedging at that site
costs at most 2|U|−1<|G|. Two neighbors give a graph on U+v whose
double wedge has order 2|U|+1. Thus only equality is possible: v has
exactly two components, of equal order, with two contacts in each.
Another articulation would separate a component properly inside one
of those two sides, violating the same equality. In particular there
is at most one articulation. A cycle through the two cut edges exists
by the two connected shores, so they are in a common 2-connected
block J. In J all vertices have degree at least three, except for one
possible articulation of degree two. Every other vertex in J has its
full G degree. Any terminal path in a shore of J is physical in G.

**Extract a piece with real internal edges.** Within J take either
shore and cap it by a distinguished edge e between its terminals
s,t, allowed parallel to a real st. The capped graph is 2-connected:
excursions through the opposite shore can be replaced by e after any
single deletion, and a remaining terminal connects its own shore when
the opposite terminal is deleted. If a nonterminal site w has degree
two, suppress it as a single link of physical length two. There is at
most one. Keep a record of this link; other physical edges have unit
length. Suppression preserves 2-connectivity at orders at least three.
If the link parallels a physical unit edge, the two options already
give the required lengths. A cycle containing both the root and that
edge exists by 2-connectivity; for a parallel root use the two
terminal paths directly. If a physical edge or link merely parallels
the virtual root, discard the physical copy for the test. This
preserves the underlying simple graph and interior degrees. At order
two only a physical triangle before suppression could work: a sole
one-edge or two-edge physical terminal path would leave both terminals
of degree two in J, which is impossible. The triangle gives lengths
one and two. The remaining simple capped torso F is 2-connected and
every nonterminal vertex has at least three distinct neighbors.

If F is 3-connected use it as K and take x=s,y=t. Otherwise choose,
over all its separating pairs x,y, a least-order component U of
F−{x,y} avoiding s,t. Such an unmarked component exists since s,t
are adjacent in F when both survive. Let K=F[U∪{x,y}]+xy with one
copy of xy. Both K and the analogous exterior with U removed and
xy added are 2-connected, by shortening excursions across the split.
Every nonsplit site in U has at least three distinct neighbors, so
|U|≥2. A separating pair in K would leave a component strictly
contained in U avoiding x,y: surviving boundary vertices are joined
by xy, and removing both leaves U connected. Such a component is also
a component after removal of the pair in F, contradicting minimality.
Thus K is 3-connected. In all cases K−xy uses real physical edges
after expanding the one possible two-edge link. It has a cycle by
2-connectivity of the deletion of an edge from a 3-connected graph.
At most x,y and the single subdivision site have degree below three.
The polynomial implication therefore makes this physical graph
nonbipartite.

**One subdivision does not obstruct a unit change.** In a simple
3-connected graph K with marked edge xy, give one different edge
optionally weight two and all others weight one. If the physical
expansion of K−xy is nonbipartite, it has simple x–y paths differing
by one. The proof of OddPeripheralTerminalLengths.md works with the
modulo-two functional on the *weighted* cycle space. K−{x,y} is
connected, so if both K−x and K−y had no cycle of odd weight, their
parity colorings would agree there after one global flip and would
give a coloring of K−xy. Choose a peripheral cycle Z of odd weight
avoiding y (interchanging the roots if needed), using Bruhn's finite
bridge lemma as in that note. In the expanded odd rim of length h,
at most one site has no exterior contact, the middle of the subdivided
edge. If x is on Z, at least one of the two sites at cyclic distance
(h−1)/2 from x has an exterior contact reaching y in the connected
complement. If x is outside Z, two disjoint links and a spanning tree
through xy partition the complement into connected x- and y-sides,
with distinct guaranteed contacting rim sites. Color every original
rim site by a side it touches, retaining both colors. A length-two
contact can be expanded on its leaf side. The cyclic shift (h−1)/2
is a Hamilton cycle on the h positions. Deleting at most one uncolored
site leaves it connected, so one shifted pair is bichromatic. In both
cases fix the two outside links and use the two complementary rim
arcs. Their lengths differ by one and every route is simple. The same
argument realizes difference r for each odd 1≤r≤h−2 coprime to h.

To restore the end piece, if xy is the root pair take these two paths
directly. Otherwise the capped exterior has a cycle through the root
and a distinguished copy of xy, including when these edges meet at an
end. Replace this xy by each actual end-piece path and delete the root.
The paths have identical external segments, which only meet the
inserted interiors at the designated boundaries. The single suppressed
site is used at most once and only by its owning segment. This gives
the asserted consecutive pair in each actual shore. The joins ac,bd
and either path in each disjoint shore always form one physical simple
cycle.

In fact, writing g_P,g_Q for the odd girths of the two physical shores,
the argument in the non-parallel case supplies a local odd rim of
length h≥g on each and hence a pair differing by h−2. A physical
parallel pair above is a triangle with h=3 and also fits. If the other
shore supplies its unit switch, combining the choices gives two pairs
of consecutive winding lengths whose starting values differ by h−2.
The positions of these lengths relative to the dyadic witnesses of
SeamContractionOffsets.md are not controlled.
