# All six protected pairs can hit the same two lengths and still miss the target

Fix a dyadic D≥32 and a finite horizon L≥D+2. There exists one
actual cubic graph with a bridge-minimal global maximum cut and a
crossing end shore B having precisely three degree-two sites per
color and all remaining sites cubic. EACH of the three pairs of
X sites and three pairs of Y sites has crossing paths of lengths
D−2 and D avoiding all other ports. One X-pair and one Y-pair can
be prescribed simultaneously, with either length independently.
The graph has no physical dyadic cycle through L. B has no cyclic
edge cut of size ≤5, so this obstruction persists outside the
three-cut chain branch. This construction tests the consequence
of synchronizing exponents *within* both actual mate pairs; its
oppositely colored packets are far apart. It supplies no upper
bound on all dyadic lengths of the resulting graph.

Take an 18-regular simple 18-vertex-connected graph J of girth
g>100(L+D+10), constructed exactly as in ProtectedLengthsAtOneScale.md
starting with K(19,19) minus its diagonal perfect matching. After
at most 17 deletions at least two sites of each class and at least
11 of one class survive, so it remains connected. In each later
18-regular graph of order n≥38 deletion of r≤17 leaves at least
9n−18r≥n−r edges. Thus all cycle-voltage constraints required for
the connectivity-preserving prime lifts exist. Use an Euler
orientation and replace every base vertex by a physical 18-cycle
with incoming and outgoing sockets alternating, naming the two
colors X,Y. Only the joins between distinct polygons project to
base edges.

Plant two rooted three-arm trees of joins in J, with centers at
base distance greater than 4L+4D. All prescribed trees and their
outward end edges are small compared to the girth and may be
grown nonbacktracking: there are nine incidences of each sign at
each vertex. The following choices specify the unused ordering of
sockets on the visited polygons. At the first center, three outward
arm sockets at positions 0,6,12 have color X. At the other center
the analogous three sockets all have color Y. Along each arm take
a join followed by an arc of the next polygon. Give these successive
pairs of moves lengths 9,3 and then as many 2's as necessary to
sum to t=D/2−4. This works since t is even and at least 12. Each
length 9 uses an eight-edge arc whose complement has ten edges.
At each polygon select the exit incidence with the required parity
relative to the entry, and place it at the specified distance.
Name the final site of each arm as a port and delete its outward
join. The three ports of each packet have the color of their center
sockets because t is even. There are six distinct loose *outer*
endpoints at the opposite ends of the deleted joins. Pair those
of opposite color bijectively across the packets by three new joins.
The only missing incidences are now at the six named ports.

In the remaining base before its three new joins, the six outer
endpoints are mutually at distance >2L. Each is also >2L from
the inward chart of its own packet, and from the other packet.
Within a packet any shorter route would give a short base cycle
with the original tree, since the unique tree route uses a deleted
join. Between packets the separation of the centers suffices.
Consequently no newly joined pair duplicates a surviving edge
and the new base is simple. A short base cycle using a new join
needs a passage between two distinct outer endpoints in the graph
without the new joins, since the new joins form a matching. This
is impossible up to L. Old base cycles also exceed L. Every physical
cycle through L in the resulting crossing graph B is therefore an
18-gon. A path of at most L between the two inward charts is likewise
impossible, even allowing the three new joins. The labels inside
one packet are physical vertices along its arms, not the outward tips.

Between any selected two ports of a packet, use their disjoint arms
and the six-edge arc of the center polygon. The length is 2t+6=D−2.
Take the complementary arc in the first transit polygon of just
one selected arm to obtain D. No other terminal lies on either path.
The two packets have disjoint vertex sets. Add the actual two mates,
one between the chosen two nonspare sites of each color. Every cycle
using just one mate is odd. A cycle using both must travel between
the two far packets using B. It exceeds L regardless of the two
short local paths just constructed.

Even after the removal of six base edges the remaining base graph
stays connected after up to eleven further mixed edge/vertex deletions:
after vertex deletions use the residual lower bound on edge connectivity.
The three new joins only improve connectivity. For a physical edge
cut of size ≤5 at most two 18-gons can be partly cut. Delete their
base vertices and the cut edges joining the intact polygons. All
intact polygons are on one side. The other side lies in proper
subsets of at most two polygons with at most one interpolygon join,
and is a forest. The crossing graph has no bridges (a tree side
with one boundary is impossible in a graph of minimum degree two).
Every cyclic subgraph has cubic deficiency at least six. This follows
at once if its complement is cyclic. Otherwise each omitted tree of
c ordinary sites and p original ports contributes c+2−p above the
total deficit six. If p≥3 the spacing of ports forces c≥4. In fact
distinct ports cannot be at physical distance two: routes through
the plant have to travel to the center, and alternative routes
shorter than this require either a short cycle of the base or a
long passage to one of the outer sockets. The same spacing and tree
identity show that every two-edge cut isolates a single port. A
three-edge cut either has a tree side with at most one ordinary site
and at most one port, or else would have two cyclic sides.

In the coloring of the resulting shore P, flipping a set costs
its B-boundary minus the number of split mates. The minimum cost
is two and changing the relative spare colors adds at least two.
Indeed improvement by ≤1 while changing parity would have to use
a two-cut splitting a mate (cannot also separate the spares),
or a three-cut splitting both mates and separating the spares,
whose two sides would each need at least three ports. Obtain an
opposite shore Q by deleting two widely separated joins of a
fresh *unmodified* 18-gon graph and adding one edge between their
like-colored ends. Its two other ends are equal-colored spares.
All terminal paths exceed L, by the deleted-join distance and
spacing test in ProtectedLengthsAtOneScale.md. Its minimum cost
is one. A parity-changing flip costing less than two requires a
two-cut of the crossing graph splitting the two spare ends and
also the two mate ends. Restoring the two deleted joins then adds
either zero or two boundary edges. Zero violates original
3-edge-connectivity. Two would give a four-cut whose tree side
has two adjacent vertices, impossible for the two distant joins.
The crossing graph in Q is bridgeless by the same three-cut check
as in the earlier construction.

Join the spares across the seam by two independent unit edges. Both
relative parities are strict with cost at least two to change, so
every global maximum cut has one monochromatic seam edge. The
displayed cut has just one crossing bridge and hence minimizes
the number of crossing bridges among global optima. B is 2-connected
as well: it is bridgeless and subcubic, so a cutvertex would give
a bridge. Winding cycles must use the long Q passage. This certifies
the finite-horizon claims, not the all-orders hard branch.
