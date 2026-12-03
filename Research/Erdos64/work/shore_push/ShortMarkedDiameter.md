# A diameter bound for three marked edges and for residue-rigid shores

**Routing estimate.** In a finite connected simple graph of maximum
degree three and diameter D>=1 let A,B be disjoint nonempty sets. If
there are k mutually vertex-disjoint A–B paths, there are such paths
using in all at most (D+1)(6D+4)^(k−1) vertices. Trimming at the last
A and first subsequent B makes all interiors avoid both terminal sets.

Use the usual integral unit-vertex-capacity flow network (one input and
one output at each site; both physical edge directions are available).
A first shortest path uses at most D+1 sites. Suppose the current j<k
paths use t sites after discarding circulations. Every unused site has
a path entirely in unused sites to an unused neighbor of the used set,
of length at most D: follow a shortest path to the used set, stopping
just before it. There are at most 3t such neighbors. A multi-source
search partitions the unused sites into at most 3t connected cells of
radius D in their induced graphs (retain predecessor trees). Contract
the input and output nodes of each whole cell to one node in the
residual network, retaining the two nodes per used site and the source
and sink. There is an augmenting path in the original network, hence
one in the contracted network, taken vertex-simple. Each visited cell
is entered at a free input and left at a free output; no current flow
touches it. The two boundary sites can be joined in the cell by a
simple physical path using at most 2D+1 sites, including the singleton
case. This lifts the augment without revisiting a cell or its sites.
Removing circulations after augmentation, the total new support is at
most t+3t(2D+1)=(6D+4)t. The bound is independent of |A| and |B|.

**Three edges.** In a finite simple cubic 3-connected graph T of
diameter D, let E consist of three distinct edges whose deletion leaves
T connected. A simple cycle containing all of E has length at most

    3 + 18(2D+1) + 2(D+1)(6D+4)^2.

First cover E by an even subgraph. In T−E every site has distance at
most D from the at most six marked endpoints (stop at the first such
endpoint on a shortest original path). Use the same multi-source
partition. Between any two marked endpoints there is a path of length
at most 6(2D+1) since the cell adjacency graph is connected. Pair the
at most six odd-degree sites of E in twos and add the paths modulo two
to E. In a cubic graph the resulting even subgraph consists of disjoint
simple cycles. Keep the cycles with marks; their total length is at most
3+18(2D+1). If there are three, take three disjoint links from the
first cycle to the union of the other two (Menger, 3-connectivity).
Use the routing estimate with k=3 and trim their ends. Two end on one
other rim. Join those two rims with those links and one arc from each
rim retaining its own mark. This gives a simple two-mark cycle disjoint
from the third rim. With two rims remaining, find three short links
between them. On the two-mark rim the three open intervals between link
feet partition its edges. One interval has neither mark. Use its two
links, the complementary arc through both marks, and the arc on the
single-mark rim that contains its mark. The added length in either
merge is bounded by the total sites of its three links. This proves the
bound constructively, including when some marked edges share an end.

**Application.** Let B be a genuine hard six-port shore with m sites in
each class. In the cubic physical graph T of `CyclablePorts.md` obtained
by suppressing the two spare sites, mark both mates and the support edge
of either spare. These are distinct. Removing both mates leaves a
subdivision of the 3-connected suppressed crossing kernel, hence a
bridgeless graph; removing the additional marker edge keeps it
connected. The construction of T needs no extra optimization among
maximum cuts: on an edge of the suppressed kernel there can be at most
two ports. A run of three ports would leave a connected complement of
deficiency at most five by deleting the whole run, and that complement
is cyclic since the kernel with one edge deleted still has cycles.
Two consecutive ports have opposite colors, so ends of a given mate
are on distinct kernel edges. Adding each mate by the edge-bridging
extension then preserves simple 3-connectivity as in `CyclablePorts.md`.
The small theta or cycle crossing kernels give local dyadics with the
mates as in `PlanarSix.md`. A cycle through the three
marks expands to a simple physical two-mate cycle R through a spare,
with length L increased by at most two. Moreover diam(T)<=diam(B),
since all B-paths between retained sites shorten or keep their length.
If every two-mate total agrees modulo four, `OffRailResidues.md` gives
2m<=5L: in the nonspanning case, for s>=1 spares on R, the off-rim
deficiency is at most (L−s)+(2−s)<=L. Sum the proved 4(d−2) bound.
Thus with D=diam(T) residue rigidity requires

    |B| <= 5[5 + 18(2D+1) + 2(D+1)(6D+4)^2].

In particular a sequence of such shores with diam(T)=o(|B|^(1/3))
eventually realizes both even residues of the disjoint rail total.
All paths and cycles in the conclusion are physical; the length bound
does not select a power of two. These are written graph arguments.
