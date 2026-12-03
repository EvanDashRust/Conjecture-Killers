# Finite completion of the actual tracker without adding monochromatic edges

For every finite L≥8,385,632 the repaired six-port tracker embeds as
an induced subgraph in a finite cubic host. Inside the specified
crossing end block B the six old ports still have crossing degree two
and every other site now has crossing degree three. The physical
shore has precisely the two *original* mates. Every old-terminal
simple path through length L in this shore is an old path, with the
same physical vertices, length, and mates; all old disjoint families
survive. The entire host has no dyadic through L. The displayed cut
is globally maximum and bridge-minimal. B has no cyclic edge cut of
size ≤5. None of these claims asserts absence of longer dyadics or
least-counterexample minimality.

Use S for the old crossing graph. The original whole physical shore
and the revised paths, with independent choices of protected powers
or powers minus two for each same-color pair in a perfect matching
and powers minus one for the opposite pairs, were checked in
ProtectedPairDescent.md and repair_tracker.py. The following extra
input is cheap to check on their actual weighted edges. Call an old
unmarked degree-two site a socket. The six ports are not sockets.

| crossing core | X sockets | Y sockets | least number of sockets on a cycle | minimum distance between ports |
|---|---:|---:|---:|---:|
| original | 64,028 | 64,070 | 135 | 63 |
| repaired | 4,192,772 | 4,192,814 | 135 | 63 |

Run python work/shore_push/tracker_completion_geometry.py. It
counts the alternating colors between compressed edge ends and
computes the shortest socket-weighted cycle by omitting each
compressed edge in turn and finding a minimum-weight return,
including exposed private middles. Port distances use ordinary
physical edge lengths. The number of sockets counts incidences
needing repair, not all sites. No large covering graph is needed
for these exact arithmetic checks.

**Reservoir.** Write m for the total socket count and choose an even
degree h>10(m+L+10). Make a simple h-regular h-vertex-connected
base of arbitrarily large girth g by the elementary construction
in ProtectedLengthsAtOneScale.md, replacing 6 by h and starting
at the complete balanced bipartite graph with h+1 sites per color
minus a perfect matching. The connectivity, cycle count after ≤h−1
deletions and the prime-voltage proof work verbatim at this even
degree: at order n≥2(h+1) the retained edge count is at least
hn/2−h(h−1)≥n−(h−1). Replace each site by an alternating C_h along
its Euler-oriented joins. This gives a finite cubic bipartite graph
K of girth at least h (take g>h). It is cyclically h-edge-connected:
if a cut has size r<h, there are q≤r/2 split polygons. Delete these
base vertices and the at most r−2q cut joins between intact polygons.
The intact ones stay connected; the other side consists of proper
polygon pieces from at most q base vertices. These base vertices
induce a forest as q<g. Proper subgraphs of each polygon are forests,
and each joining base edge is represented just once, so that side
is a forest. By taking g arbitrarily large one can also reserve
arbitrarily many edge/vertex locations mutually farther than
3(m+L+10), e.g. along a geodesic of length less than half the girth
in the base.

For each opposite-color pair of old sockets delete a separate edge
of K. Attach its two deficient ends to the two old sockets so both
new edges cross. Group the remaining 42 Y sockets in triples; for
each triple delete one Y site of K and attach its three now deficient
X neighbors bijectively to that triple. Locations of distinct faults
are as far apart as above. The m distinct exposed filler sites each
receive one attachment edge. All new edges cross. No old edges or
ports are removed, no extra mate is introduced, and all degrees
have the asserted values. More generally the surplus is divisible
by three for any such bipartite core with equal numbers of reserved
ports per class, by its two degree sums.

Let K' denote the punctured reservoir. Two different exposed
reservoir sites are at distance >m+L+5 in K'. For a single deleted
edge or vertex this follows from the girth by restoring that edge
or a two-edge path. For different faults it follows by their original
spacing. A simple path between old sites entering K' has to exit
at a different exposed site. The same holds for a simple cycle with
both an old and a filler edge. Thus through L there are no new paths
between old sites or mixed cycles, and no cycles at all wholly in
the reservoir. The preserved properties apply to the physical shore
including its mates, not just to paths avoiding them.

**Small cuts.** For a cut of at most five edges in B, its restriction
to the reservoir (assign all previously deleted sites arbitrarily to
one side in the intact K) has size ≤5+m in K, since at most m old
edges were removed. Cyclic connectivity shows that one reservoir
side induces a forest in K. On this side consider any component A
of the surviving reservoir-induced graph. It is a tree also in K,
and its K-boundary has size at most 5+m (every remaining boundary
edge either crosses the given cut or was removed). Cubicity gives
|A|+2≤5+m. Hence A includes at most one exposed reservoir site,
by the spacing in K'. These arguments include the empty side.

Let U be the old core vertices on this forest side. With the entire
reservoir assigned to the other side, the cut size would be
|boundary_S(U)| plus the socket count in U. Moving each A over
cannot reduce that size: the component contributes at least
|A|+2−1 new reservoir boundary edges and can remove at most one
crossing attachment. Thus the socket count in U is at most five.
The checked lower bound 135 forces S[U] to be a forest. Each A
attaches there by at most one edge, so the entire side of the cut
is acyclic. This proves that B has no cyclic cut of size ≤5.

For connectivity, K' has minimum degree two. If it were disconnected,
two components would contain cycles separated by ≤m deleted edges
in the intact reservoir. Thus K' and B are connected. B has no
bridge, since a bridge would have a cyclic shore on both sides
by minimum degree two. Being subcubic and bridgeless B has no
cutvertex. All six old ports are still mutually at distance ≥63.
Consequently a two-cut has an acyclic shore consisting of a single
port, and a three-cut has an acyclic shore containing ≤1 ordinary
site and ≤1 port: in a tree with p ports and c ordinary sites the
boundary is c+2. A cyclic induced subgraph also has total cubic
deficiency ≥6; if the complement is a forest, its individual omitted
trees contribute c+2−p≥0 above the whole deficit six by port spacing.

**Put it on the required physical seam.** Starting with B and the
two true mate edges, flipping U changes the displayed coloring cost
by |boundary_B(U)| minus the number of split mates. Its cost two
is minimal. Changing relative spare colors costs at least two: a
two-cut cannot split a mate while separating the spares, and a
three-cut splitting both mates and separating the spares would
need three ports on both sides. Use the two-distant-deleted-joins
cap Q and strict exposed-color penalty of SixSynchronizedPaths.md,
with its short-cycle threshold chosen greater than L. (Its isolated
18-gons are nondyadic.) The two spares in Q prefer equal colors,
the old pair opposite. Both relative parities cost at least two
to change, so every global maximum cut crosses exactly one seam
edge. The displayed cut has precisely one crossing bridge. The
two unit seam edges keep the host simple, connected and cubic.
Every winding cycle exceeds L on the Q side alone. Hence all local
tests, simultaneously, can be passed at an arbitrary finite horizon.
Order and horizon are different quantifiers: the reservoir grows
with L and may contain arbitrarily important longer cycles.
