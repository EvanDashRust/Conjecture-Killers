# Variable role projections at scales two and four

Finite working note. All graphs simple undirected, all cycles physical
and simple. Let N denote the least order of a dyadic-free graph of
minimum degree at least two with at most one bivalent vertex (infinity
if absent). Let M be the analogous minimum allowing two bivalents.
Thus a negative answer to #64 is equivalent to N finite by the
copy construction of terminal_comparison.md. Only one direction is
known for M. None of the criteria below asserts existence of an
appropriate family of stars in every minimum obstruction.

## Why varying the two-edge roles alone is insufficient locally

In a cubic graph without squares, a private two-edge subdivision of
a graph with degrees three except for at most one bivalent exists
exactly when the binary adjacency matrix A has a nonzero indicator
x of an independent set with \(|Ax|\le1\), using Hamming weight.
Indeed a cubic branch must use every incident edge. An edge between
branches cannot be used at either end, requiring two deficient
branches. At every nonbranch row the selected neighbors pair,
except possibly a single omitted incidence. Conversely at the
unique odd row, if present, omit one selected neighbor and pair
any other two. Every branch keeps degree three, except possibly
one bivalent. The rows are private. A repeated pair would be a
square. This already optimizes over **all** choices of roles,
including an unassigned set. For general degrees the entire
two-edge search is equivalently a disjoint-role search for columns
with retained degree ≥3 except one allowed 2 and noncolumn neighbors
retaining degree zero or two.

See ../reviewer/findings.md for the earlier cage and overlap barriers.
A dynamic choice of independent branch set at scale two does not
by itself avoid the cage barrier. A cycle entirely in the induced
support of a binary solution can make even a nonzero solution
unusable, since a projected cycle can reuse a physical vertex.

## Four-edge criterion with dynamic middle choices

Here is a different finite projection. Take a nonempty collection
of vertex-disjoint stars, not required to be induced, with center
set A and port set B of all their leaves. Each port has one owner
in A by its star. Allow arbitrary other physical vertices outside
\(A\cup B\) as middle sites C. Keep any chosen port-to-middle
incidences such that every port has at most two and every middle
site at most three. This last restriction is automatic in subcubic
graphs. A port having zero such neighbors is allowed. Form a graph
J on B by joining different ports with a common retained middle
neighbor. Components and orders below refer to **ports**, not
centers or middle sites.

**Pairing lemma.** All ports can be paired by different middle
sites if and only if every component of J has even order. If there
are t odd components, exactly t uncovered ports suffice, and fewer
cannot suffice. One can prescribe the uncovered port in each odd
component provided deletion of that port leaves every component
of the remaining port graph even. In particular any non-cutvertex
of an odd component works, including its only vertex in a singleton.

Necessity follows by parity. For sufficiency make a multigraph on
the middle sites. A port with two choices becomes an edge between
them, a port with one becomes an edge to its own fresh leaf. Treat
a port with no choice as an isolated singleton component of J,
which must stay uncovered. The other components of J are precisely
the edge sets of connected components of the multigraph. For an
even number of edges, orient the edges for even indegree everywhere.
For example orient non-tree edges arbitrarily and choose the tree
directions from the leaves up, leaving the root parity automatic.
Fresh leaves cannot receive an edge. Every used middle site now
receives exactly two edges by its degree cap. Pair the corresponding
ports. A non-cutvertex exists in any finite connected graph by a
spanning tree. Removing the chosen ports first proves the rest.

Each pair b,b' at c supplies a physical route
\[
                a-b-c-b'-a'
\]
between the owners. A return to the same owner is a physical square,
and two routes with the same unordered ends give a physical octagon.
Thus under dyadic exclusion this produces a simple graph on A.
Every projected simple cycle lifts to a physical simple cycle with
four times the number of edges. All interiors are disjoint, and
all are off A. No coordination with a previous two-edge quotient
is required.

In particular in a graph of order at most N without dyadics,
one cannot have all stars of size three and all components even,
or just one odd component. The paired graph would have minimum
degree at least three except possibly a single bivalent, and its
order is strictly smaller. For the least two-defect comparison M,
one may also have two odd components and leave one port in each,
provided the omissions are on distinct stars. If they coincide,
delete that one leaf center from the paired graph, leaving its
neighbor at worst bivalent. This also works for N. The two-defect
conclusion here applies only under the M comparison.

More generally let each star have \(d_a\ge3\) ports. Join each odd
component to every star owning a permissible uncovered port in it,
for example any non-cutvertex. Match the odd components into the
stars with capacities \(d_a-3\), increased by one at any one
designated star. Success contradicts N. This follows by making
the chosen omissions before orienting. Thus in any minimum
obstruction, for every disjoint family, every trimming and every
designated star there is a Hall deficit among the odd components
against these capacities. If all stars are trivalent there must
even be a Hall deficit with the designated capacity increased by
two, by the leaf-center observation. These are finite necessary
conditions at **unrestricted** host degrees.

For subcubic inputs there is a particularly simple exact test for
a private scale-four one-defect projection, assuming no C4 or C8.
Enumerate all choices of disjoint three-port stars and at most
one two-port star, using all the neighbors of a three-port center.
No other packing restrictions are needed. Keep all middle sites
and all remaining incidences. The test is that all components of
J are even for one choice. It is necessary by taking the first
steps of the subdivided edges and sufficient by the lemma.
This includes branches at bivalents and stars with omitted
incidences: the omitted neighbor can still be a middle or a
port elsewhere. A graph of order n needs only
\(r\le(2n+3)/11\) centers, since \(3r-1\) or \(3r\) ports
require another half as many middle vertices.

## A simultaneous affine version

The matching test is not needed separately on each subset of an
already available star family. Here is one sufficient test with
a single binary system. Start with some compulsory stars and a set
of optional stars, all disjoint. All have three ports, except
possibly a compulsory star of size two. Reserve the same C and
the same incidences throughout. Group the compulsory ports by
components of their induced J. Each optional port chooses an
adjacent compulsory component, if possible; otherwise group it
in its own singleton. One can instead group uncovered optional
ports by a shared middle site, assigning each such group to
that one site.

Use a binary variable per optional star. Require even occupancy
in every group, counting the compulsory ports as present and the
three ports of an optional star by its common variable. This is
an affine linear system. Each occupied group is connected on its
present ports: it has the fixed connected base with selected
adjacent ports, or it is a clique. Different groups may merge
inside the induced J on all present ports, never split. Parity
therefore suffices by the pairing lemma. If at least one star
is compulsory, consistency is impossible under N. Equivalently,
for every such choice there is a collection of groups containing
an odd number of compulsory ports together and an even number of
ports of every optional star, by binary linear duality. A count
using just the original components without preserving a connected
base would be unsound, since removing unselected ports can split
components. With no compulsory stars and cliques of three ports,
there are as many equations as star variables. A nontrivial kernel
works, and if the incidence matrix is invertible one odd group can
be allowed. Its odd occupation costs a single port. A triangle
of the port graph can use three different middle sites, e.g. a
six-cycle alternating ports and middle vertices.

## Explicit control beyond the two-edge obstruction

The first cyclic graph used in descent_stage2/crossing_kernel.py
works. Take four fibers of size 11 with vertices \(11i+j\).
For the base edges
\[
        (0,1),(1,2),(2,3),(3,0),(0,2),(1,3)
\]
use shifts \(0,0,0,1,1,3\) respectively modulo 11. Each directed
base edge with shift t joins fiber coordinate j to j+t, with the
physical edges undirected. This graph has no C4 or C8. Its binary
adjacency matrix has rank 44. The 44 singleton right-hand sides
all give supports spanning at least nine edges. Thus **no** private
two-edge one-defect projection is possible. In contrast the
following four-edge paths give a private cubic projection:
~~~
25  2 34 23  0
16  5 37 12  1
21 10 42 17  6
 0 11 22 33  1
25 14  3 35 21
 1 24 13 38  6
16 27  4 36 25
 6 29 18 43  0
21 32  9 41 16
~~~
For example the projected square 25,16,1,0 gives C16. This is a
positive illustration of the stronger mechanism and a negative
control for relying only on scale two. It is not a counterexample
to #64. The graph with the same shifts on size-13 fibers also has
no C4 or C8, has rank 52 and minimum overlap 14 on the 52
singleton systems, yet admits a scale-four projection on four
vertices.

Replay in this folder with Python 3 and its standard library.
~~~
    python3 -B cap_controls.py 11 13 > /tmp/cap64.log && diff -u cap_controls.txt /tmp/cap64.log
~~~
The script tests simple cycles at lengths 3 through 6 and 8,
chooses the first admissible shifts per indicated size, computes
binary elimination and checks the solutions directly. It checks
the fast four-edge criterion against direct recursive pairing
with distinct interior sites on all enumerated stars in the two
examples. Treat the first center as marked and normalize its
coordinate to zero by simultaneous cyclic shift. Its actual fiber
and, if bivalent in the projection, each omitted incidence are
enumerated. The other centers are unrestricted disjoint stars.
The numbers of tested marked choices by r=4,5,... are
~~~
11: 10488,129159,51288,196393,15232
13: 23608,417674,300564,2016381,394616,938107
~~~
All comparisons agreed. The r≥4 cutoff uses simplicity and
minimum degree two with at most one bivalent; the order bound is
the one above. No transfer from a finite computation to all orders
is claimed.

## An exact arbitrary-degree cut condition

The cap restrictions on the port and middle degrees can in fact
be removed. Keep disjoint compulsory port stars and let H consist
of their ports B, middle sites C and all allowed B-C incidences.
For \(X\subseteq B,\ Y\subseteq C\) let
\(o_B(H-X-Y)\) count connected components containing an odd
number of B sites. Isolated ports count. The minimum number of
uncovered ports is exactly
\[
               u=\max_{X,Y} (o_B(H-X-Y)-|X|-2|Y|).            \tag{1}
\]
In particular in a minimum one-defect obstruction, for **every**
disjoint family of trivalent stars there are X,Y with the
displayed expression at least two, and at least three if the
number of stars is odd. In a minimum two-defect obstruction
replace two by three. Here we are applying the comparison only
when the order is at most the corresponding minimum.

Proof: replace each c by two adjacent twins, each adjacent to its
original B neighbors. A matching can be normalized without loss
of size by matching the twins together whenever one or both are
unmatched. Thus a maximum matching leaves only unmatched ports.
Every middle pair not matched internally then takes exactly two
ports, with no port used twice. Conversely a solution with u
uncovered ports gives a matching with u unmatched vertices.
By the Tutte–Berge formula the deficiency is the maximum, over
deleted sets, of the odd component count minus the deleted size.
If just one twin has been deleted, restore it. It joins precisely
the component of the other twin, so the odd count drops by at
most one. The objective cannot decrease. Thus a maximizing
deletion removes both twins or neither, giving exactly (1).
Equivalently one can obtain the formula from Tutte's perfect
matching criterion by appending a clique of universal vertices
equal to the proposed deficiency, of the correct parity.

When u=2 both omitted ports can never lie in one star in an
N-obstruction. If this happened, dropping its single surviving
edge and its center leaves at most one bivalent in a nonempty
graph. If u≤2 in an M-obstruction, distinct owners would also
give an immediate contradiction. Calls with H having port degree
at most two and middle degree at most three have their maximum
in (1) already at X=Y empty by the earlier orientation proof.

## Quota matching for optional ports at every dyadic scale

More generally fix an even power \(D=2(l+1)\) of two. Reserve
pairwise disjoint physical sets A of ordinary branches, C of
midpoints and \(V_1,\dots,V_l\) of optional intervening layers.
Allow edges only between consecutive layers from A to C,
with \(l=0\) interpreted as direct A-C incidence. Use vertex
disjointness outside branches and paired midpoints. At branch a
require a number of selected incidences in
\([r_a,d_a]\), with \(d_a\) its allowed degree and \(r_a=3\)
except for at most one 2. Disallow a lower quota above capacity.
For \(l=0\) expand each permitted A-C edge into one optional
abstract gate as below so it can be taken at most once. These
abstract gates do not count toward physical lengths.

There is an exact **single perfect matching test** for the entire
simultaneous choice. For each intervening physical site install
two adjacent vertices representing entrance and exit. Allow each
exit to meet the next layer's adjacent entrances. At each c use
two adjacent clones as above, both available to the final exits.
For each a create \(d_a\) slot vertices adjacent to all corresponding
first-layer entrances. Designate \(r_a\) slots as compulsory.
The remaining slots over **all** branches form a clique. If
\(\sum d_a\) is odd, add one more vertex to just this clique.
For \(l=0\) the gates are entrance-exit pairs indexed by actual
edges, each with its designated c and owner a.

A perfect matching leaves an unused site with its two copies
matched together. Otherwise it has exactly one predecessor and
one successor by the layer rules. Strictly increasing layer
indices rule out detached cycles. Each used midpoint gets two
arrivals, each branch meets its quotas, and no physical site
outside them is reused. Conversely realize any solution by
matching the used arrivals and departures and matching unused
sites internally. At a use all mandatory slots first. Since
the total number of arrivals is even, the residual optional
clique including its possible dummy has even size. This gives
a perfect matching.

For \(D=2\) a return at one owner cannot use two distinct
physical edges to the same c. For larger D it would give a
dyadic, and in every case parallel projected edges would give
a physical \(2D\)-cycle. A permitted grouping therefore yields
a smaller simple graph under dyadic exclusion. Any nonempty
choice of A and any such layering in a graph of order at most N
must fail the perfect matching criterion. At M, two lower
quotas may be 2. This uses no upper bounds on any degrees.

Conversely any private uniform subdivision of the prescribed
degree pattern supplies such a layering by indexing the two
halves of each route inward. Thus existence over the possible
layerings is exact. The test for a fixed layering is polynomial.
It does not make the simultaneous search over all layerings
polynomial or prove that one succeeds.

## Allow turns selected after seeing a cycle

At scale four one may also prescribe disjoint regions as logical
branches. Each region has distinct designated gates. For every
pair of its gates require **some** simple internal path of length
two between them. Allow its unchosen gates or other internal
vertices on that path. Use the gates as ports in (1) and take
middle sites outside every region. Alternatively the quota test
uses an optional entrance-exit pair at each gate, linked only to
the slots of its own region and to actual available middle sites.

A loop closes a four-cycle by a single internal turn. Two
parallel edges give an eight-cycle using one turn in each of
two disjoint regions. In a simple projected cycle a region
is visited only once. Choose just the turn corresponding to
the two required gates, independently in each visited region.
It may use another gate of that region because the latter's
connector is not used by this cycle. Thus each h-cycle becomes
a physical \(4h\)-cycle. These choices need not give a single
subdivision containing all projected edges. The order decrease
is strict in any quota success with nonempty branch set.

For three gates in a subcubic graph without squares, the elementary supports of such
a region are precisely a three-port star, a triangle and the
three alternating gates of a six-cycle. Indeed if two pair
mediators coincide, all three gates use that common neighbor
by square exclusion. If a mediator is itself the third gate,
say c mediates a,b, the other two mediators may both be their
third gates (a triangle). There is also a possibility requiring
care: if a,b are nonadjacent while both meet c, the a,c and b,c
pairs would have to complete two triangles sharing just c.
This is a bow tie at a vertex of degree at least four, and it
also works. If all mediators are distinct and outside the gates
they form the six-cycle. Thus the three listed types exhaust
the **subcubic** case, and the shared-corner pair of triangles
must be added at unrestricted degrees.

## A simultaneous barrier for private scales two and four

Suppose a simple cubic graph is tiled by pairwise disjoint triangles
covering all vertices. Each corner has exactly one external edge.
Then **neither** a private two-edge **nor** a private four-edge
subdivision of a simple graph of minimum degree two and at most one
bivalent can occur.

Let there be r branch vertices. Necessarily \(r\ge4\), and at most
one branch is not full, since all are at most cubic. Two full
branches cannot be adjacent and a bivalent branch cannot neighbor
a full branch: a full branch must use every incident edge, and
the first step of a subdivided edge cannot be a branch. Hence
each branch lies in a different triangle.

At scale two the two triangle neighbors of every full branch
must each serve as an internal vertex connecting that branch
to another branch, by their respective external edges. A branch
can receive such a connection only via its one external edge.
Thus \(2(r-1)\le r\), impossible.

At scale four both triangle neighbors of a full branch are its
ports. Their middle sites are forced by their external edges,
since the center and the other port are already used. No two
of these **full-branch internal ports** can be paired at a
common middle: each can reach its middle only by that middle's
unique external edge. Thus at least \(2(r-1)\) such ports
require distinct partners. There are at most \(r+1\) other
ports (one per full branch plus at most two at the unique
bivalent). Again this is impossible. This argument allows a
bivalent to omit any of its three incidences.

Examples without C4 or C8 are obtained by replacing each vertex
of a simple cubic base of girth at least five by a triangle,
assigning its three edges to the three corners. A simple cycle
meeting the external matching can visit each triangle only once
since there are just three external incidences. It projects to a
base cycle and uses at least two physical edges per base step.
The Petersen graph gives one explicit base. Yet the projection
with turns chosen separately for each cycle solves every such
tile graph at a minimum N: contract each triangle, retaining
only its external adjacencies. A parallel pair would give a
physical square, a loop is impossible, and each simple base
cycle lifts with exactly twice its length by the one-edge
transit in every triangle. This also explains why the barrier
does not refute #64. Both fixed and dynamic roles have to retain
the actual cycle-dependent lift, and a fixed choice of private
routes alone cannot imply the desired general descent.

## Open point

The finite obstruction extracted here is simultaneous failure
of the cut inequalities' pairing target (for every choice of
valid ports), the affine compulsory/optional tests and the
matching test over the available layerings. None implies success
for some layering at arbitrary order. The problem to close is
to force a choice with small matching deficiency in a genuine
minimum obstruction, or to use its unavoidable obstructions
to build a physical dyadic by other means. In the tiled case
it is essential to let the local turns respond to the cycle.
