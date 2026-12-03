# Both protected lengths at one scale can miss the physical mate cycle

For every power of two D≥16 and every finite L≥D+2 there is a finite
simple connected cubic graph with a certified global maximum cut and
a (3,3) end shore of its crossing graph. For the SAME prescribed
X-mate the crossing graph of that shore has protected simple paths
of lengths D−2 and D between its ends. Neither uses the spare X site.
Yet the entire physical graph has no dyadic cycle of length ≤L.
Within the physical shore the mate lies on odd cycles of BOTH lengths
D−1 and D+1, bracketing the missed power. Any cycle using both mates
is longer than L. This separates an absolute-length obstruction from
the existential switches in SingleMateUnitSwitch.md. It is a family
depending on L, with no claim about absence of longer dyadics,
global counterexample minimality, minimum bridge count among optima,
or the reciprocal binary-label hypotheses.

**Base graph.** Use a finite simple 6-regular 6-connected graph J
of girth g>100(L+D+10). Here is an elementary existence argument.
Start with K(7,7) minus a perfect matching. Deleting up to five sites
leaves both parts of size ≥2 and one of size ≥5. Any two sites in
the smaller part have a common neighbor; every site of the larger
part still has a neighbor, so the remainder is connected. In a
6-connected 6-regular graph of order n≥14, deletion of r≤5 vertices
leaves ≥3n−6r≥n−r edges, hence contains a cycle. Choose one such
cycle for each deletion set, together with all cycles at the current
girth. Over a prime field of order exceeding the number of chosen
cycles, take edge voltages whose signed sum on each chosen cycle is
nonzero. Each excluded equation is a proper hyperplane since the
cycle is simple. In the cyclic cover the full preimage of each
corresponding connected remainder stays connected (one nonzero
cycle voltage generates the prime field). After at most five lift
vertices are deleted, use their base projections as the deletion
set. All surviving vertices over that set still have a neighbor
outside it. This preserves 6-connectivity; connectedness itself
follows also from the empty set case. A shortest possible cycle
of the old girth in the cover would project to a cyclically
nonbacktracking closed walk of that length, which must be a simple
old shortest cycle, contrary to its nonzero voltage. Iterate.

Orient the edges of J by an Euler tour so three enter and three
leave each site. Replace each vertex by a hexagon with these six
incidences alternating in/out around its rim. Keep each old edge
as a single join. The result K is simple cubic and bipartite
(outgoing sockets X, incoming sockets Y, or their global reversal).
Any simple cycle using a join projects to a closed trail of distinct
base edges, hence uses at least g joins. Otherwise it is a hexagon.
Every cyclic edge cut of K has at least six edges. In a hypothetical
cut of size ≤5 there are q≤2 partially split hexagons, costing at
least 2q rim edges. Delete their q base vertices and at most 5−2q
remaining cut joins. The unsplit base vertices stay connected, by
6-connectivity (deleting q vertices leaves edge connectivity at least
6−q). All unsplit clusters are therefore on the same side. The other
side consists of parts of at most two hexagons, with at most one
join between them by simplicity of J, hence is acyclic. In particular
K is 3-edge-connected, as a tree side in a cubic graph has boundary
at least three.

**The prescribed chart.** Take a base path through k=D/4−1 consecutive
clusters with an entering join A and exiting join B. Choose its two
sockets in one cluster at rim distance two, and in each other cluster
at distance three. This can be arranged before choosing the cyclic
orders. Follow directed incidence pairs except for one reversal at
a vertex, where two edges of one direction are used. Nonbacktracking
and high girth make the resulting base path simple. Alternating
orders realize distance three on the opposite-direction pairs and
distance two on the like-direction pair. Both inward sockets of
A and B have the same bipartite color, since the crossing distance
between them is 2+3(k−1)+(k−1), which is even. Name this color X.
Choose a third join C at base distance >2L+2D from the chart;
the girth bound supplies distant edges (a ball of radius <(g−1)/2
is a tree and 6-regularity lets it extend).

Double-subdivide the three joins. From its inward socket outwards
A now runs through Y1,X1 and B runs through Y0,X2. On C name the
new sites X0,Y2 by their colors. Let B0 denote this physical crossing
graph. Add the genuine mates X1X2, Y1Y2 and leave X0,Y0 exposed.
This is the physical shore P. Every local crossing traversal from
X1 to X2 within the specified chain uses 2+2 edges on the two
end stems, k−1 intercluster joins, and the independent arc choices
of its hexagons. Its lengths are exactly

    4+(k−1)+3(k−1)+{2,4} = {D−2,D}.

These are all crossing X1-to-X2 paths through L. A distinct
base route of at most L joins through the end edges would form
a base cycle of length ≤L+k+2<g with the displayed base route.
More explicitly, any base trail used by a short path remains in
a tree together with that route; each join can be used only once,
so an excursion from the unique tree path cannot return. The
unused halves of A and B cannot connect outside the chart at
these lengths. The added X mate therefore yields short odd
cycles D−1,D+1. A cycle with just the Y mate must traverse from
the far cluster C to A without that mate. A cycle with both
mates must traverse from C to A or B in its crossing portions.
All such traversals exceed L. The remaining short cycles are
hexagons. In particular the short protected paths cannot be
normalized to ones using the Y mate of length D−1.

The diagnostic two_lengths_local.py runs actual path and cycle DFS
in the complete bounded chart at D=16 (four paths at each of 14
and 16; three hexagons and four cycles each of 15 and 17). It
also evaluates the independent arc counts for D=32,64. The
high-girth part is an existence proof rather than a saved finite
graph of the chosen large order.

**Cut and deficit checks.** Any connected cyclic subgraph of B0 has
cubic deficiency ≥6. It suffices first to consider the vertex-induced
case. If its complement contains a cycle, suppression projects the
two cyclic sides into cyclic sides of K with no larger cut. If its
complement is a forest, an omitted tree containing c old cubic sites
and p new ports costs c+2−p above the whole graph's deficiency six:
its boundary has c+2 edges and it removes p ports. This is nonnegative
if it meets only one of A,B,C, and if it meets two then c≥4 by their
spacing. Indeed even the two closest support joins A,B have a shortest
port-to-port chart distance at least D−4, requiring at least four old
sites (the remote join is much farther). Deleting further internal
edges increases deficiency.

Flipping a set of sites in the displayed coloring of P changes its
cost 2 by the B0-boundary size minus the number of split mates.
B0 is bridgeless. A size-two boundary can only cut off a subpath of
at most two new consecutive ports, since K is 3-edge-connected.
Thus the cost cannot fall; a tie cannot both split the two mates
and change the relative color of the spares, as that subpath would
need at least three distinct ports. A change of relative spare
color therefore costs at least one.

**The opposite shore.** In a fresh copy of K delete two joins a₁b₁
and a₂b₂ at base distance >2L+2D, naming the a ends in one color
and the b ends in the other. Add a₁a₂ and leave b₁,b₂ exposed.
The residual crossing graph is connected and bridgeless: a bridge
would give a cut of size ≤3 in K containing the bridge and some
of the chosen joins. Three-edge cuts are singleton cuts, and two
disjoint deleted edges cannot be in one singleton cut. The
displayed cut cost one is minimal. Changing the equal spare colors
to opposite ones raises that cost by at least one by bridgelessness,
since only one mate could then be saved. All short cycles on this
shore are hexagons. Any crossing path replacing a deleted join
uses at least g−1 old joins, by the closed-trail test. Crossings
between the two far joins take >L. Hence every b₁–b₂ path is
longer than L, including those using a₁a₂.

Join the two pairs of exposed sites by two independent unit edges.
The displayed cut loses one of these seam edges and is globally
maximum: to save that edge at least one shore must change its
relative exposed colors, costing at least one. Both crossing shores
are connected and the only crossing seam edge is a bridge. The
crossing graph B0 of P is 2-connected (as a subdivision of a
simple cubic 3-edge-connected graph), so is a crossing end block.
The physical graph is finite, connected, simple and cubic. Winding
cycles use a terminal path on the opposite shore and exceed L.
No bounded-horizon check in this construction certifies the absence
of dyadic cycles at all orders.
