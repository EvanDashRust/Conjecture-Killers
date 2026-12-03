# Finite power-of-two avoidance by marked cubic vertex replacements

Write f(k) for the minimum order of a cubic graph containing none of
C4,C8,...,C_(2^k), and n3(g) for the minimum order of a cubic graph of
girth g. García's [2026 preprint](https://arxiv.org/abs/2609.04686)
proves f(k) ≤ 15 n3(2^(k−2)+1), with its displayed f(6) ≤ 32640.

## An all-orders improvement

For every k≥4, put P=2^(k−2). Then

    f(k) ≤ 15 n3(P).

The 15-vertex cubic three-terminal block H15 has one central terminal
at internal distance three from both others; the other pair is at distance
five. It contains neither a 4-cycle nor an 8-cycle. Its internal graph
and all these properties are checked in f6_verify.py. Mark one incident
edge at every base vertex; assign it to the central terminal. An external
simple cycle traverses a simple base cycle C: it uses zero or two of the
three edges on any vertex-block boundary. A cycle using external edges
therefore never revisits a block. Each of its |C| transits costs at least
four, including the corresponding external edge. Where the marked incidence
is omitted the transit costs at least six. If b(C) is the number of such
omissions, its minimum possible length is exactly 4|C|+2b(C).

In a connected cubic base of girth P take any cycle R of length larger
than P. To see that one exists, consider a longest simple path: an endpoint
has all three neighbors on it, yielding two simple cycles of different
lengths. Mark edges towards R along a spanning attached forest, and around
R in cyclic order on R itself. The directed graph of marked edges has R
as its only directed cycle and has no opposite pairs of arcs. Any simple
cycle with zero omissions is closed under the successor operation. It
contains R and therefore equals R. It follows that every cycle C of
length P has b(C)≥1. Longer cycles cost more than 4P already.

## Reducing the vertex count on the same base

For g=P (an even dyadic integer) and n=n3(g) one also has

    f(k) ≤ 15n − 8 ceil{g [ceil((n+4)/3)−6] / [2(g+1)]}.

Take a spanning tree T with L ≥ ceil((n+4)/3) leaves, which exists by the
[Griggs–Kleitman–Shastri theorem](https://doi.org/10.1002/jgt.3190130604)
since the base has no triangles. We first choose a cycle R longer than g
using at most three edges outside T.

Take a terminal component B after removing all bridges from the base
(if there are no bridges, use the entire graph). At most one bridge
leaves B. The component is nontrivial since all vertices originally have
degree three. Internally, at most one vertex has degree two and the others
have degree three. Hence B contains a cycle and has at least g vertices.
Its cycle rank is at least three. Its restriction of T is a spanning tree.
Its fundamental cycles have a connected intersection graph: each edge of
B is on a fundamental cycle (there are no bridges), and any path of edges
between these cycles joins their intersection components. In this subcubic
graph two cycles sharing a vertex also share an edge.

If any fundamental cycle in B is longer than g, use it. Otherwise choose
two intersecting fundamental cycles. Both have length g and their common
tree edges form a path of positive length d. Their symmetric difference
is a simple cycle of length 2g−2d. If it fails to exceed g, it equals g
by girth, so d=g/2. The two cycles then form a theta with three internally
disjoint branches of length g/2. There is a third fundamental cycle
meeting their union, containing a new nontree edge. A maximal segment
of that cycle outside the theta is an ear with distinct endpoints. Neither
endpoint is a branch vertex, since these are already saturated. In an
equal-branch theta any two such endpoints have simple connecting paths
of different lengths. On the same branch, with separation s strictly
between 0 and g/2, the alternatives have lengths s and g−s. On different
branches, write s,t for the distances of these endpoints from the first
branch vertex. The two paths traversing the third branch have lengths
g+s−t and g+t−s, distinct when s differs from t. If s=t, the route
through the first branch vertex has length 2s<g. Thus the ear produces
cycles of distinct lengths, one necessarily longer than g. This proves
the asserted existence of R.

Inside T plus those at most three chords choose a spanning connected
unicyclic U whose only cycle is R: start with R and attach single new
vertices along available edges. Every T-leaf untouched by all three chords
is still a leaf in U, so there are at least L−6. Orient U towards and
around R. The number of omitted marks on any base cycle C is exactly
the number of its edges outside U, since every edge in U is marked by
exactly one of its endpoints. Every leaf of U has its two ordinary
(noncentral) incidences on edges outside U.

The base subgraph on these leaves has maximum degree two. Its path
components have independent sets on at least half of their vertices.
Even cycles have the same property; odd cycles have length at least
g+1 and independent proportion at least g/(2(g+1)). Hence there is an
independent leaf set S of the size asserted in the bound.

Replace the block at each S vertex by H7, whose incidences have weights
1 on the marked edge and 2 on the other two edges (compared with 1 and
3 for H15). This only decreases weights of edges outside U, and since
S is independent each edge loses at most one. The minimum cost of C is
therefore at least 4|C|+b(C), which is strictly greater than 4g
whenever |C|≥g: the sole exception to b(C)>0 is R, already longer than g.
Each replacement saves eight physical vertices.

## A constant-factor improvement in the required base girth

For k≥14 the following bound also holds:

    f(k) ≤ 15 n3(ceil(200·2^(k−2)/201)).

Set P=2^(k−2) and g=ceil(200P/201). In a cubic base of girth g select
each of the three incident edges as the mark independently and uniformly at
each vertex. A base cycle C of length s between g and P has b(C) distributed
as Binomial(s,1/3). Its bad event 4s+2b(C)≤4P implies b(C)≤g/100 since
P≤201g/200. By stochastic domination and the binomial Chernoff bound the
event probability is at most exp(−Dg), where

    D = .01 log(.01/(1/3)) + .99 log(.99/(2/3)) > .35639.

Put r=floor((g−1)/2). A simple s-cycle through vertex v can be specified
by choosing its first s−r nonbacktracking edges, at most 3·2^(s−r−1)
choices. Its r-edge return path is unique if it exists: two distinct
simple paths of length r between the same endpoints produce a cycle of
length at most 2r<g. Summing geometrically, v is contained in fewer than
3·2^(P−r) relevant cycles. Each cycle event is independent of all events
on sets of vertices disjoint from it. The maximum dependency degree d
thus satisfies d+1 ≤ 4P·2^(P−r).

Since r≥g/2−1, the symmetric Lovász local lemma applies as soon as

    8e·(201/200) g exp(−[D−.505 log 2]g) < 1.

The constant in square brackets exceeds .00635. The left side is already
below 1 at g=2048 and decreases for larger g. For the stated k one has
g≥2048. Avoid all bad events simultaneously; cycles longer than P and
cycles inside the block are treated exactly as above.

## Explicit f(6) samples

* The [published 936-vertex girth-16 graph](https://doi.org/10.37236/14834)
  gives f(6) ≤ 14040 by the all-orders theorem. A [pinned graph6
  copy](https://github.com/AGT-Kulak/smallRegGirthGraphs/blob/8031c913c757ff2504e307c14faa063c79716785/genLifts/data/graphs/cage/n936_k3_g16.g6)
  and f6_936.json give an independently verified explicit instance.
* The Biggs–Hoare sextet graph CAT(620,1) from the [Conder–Potočnik
  Foster census](https://fostercensus.graphsym.net/) admits a particularly
  short construction. Label its Hamiltonian cycle cyclically, using the
  [LCF table](https://fostercensus.graphsym.net/files/CAT_lcf.txt) record
  copied in census620.lcf. Mark every predecessor. Then b(C) is exactly
  the number of matching chords in each proper base cycle: the intervening
  disjoint Hamiltonian arcs each have precisely one endpoint omitting the
  predecessor. (For the Hamiltonian circle both numbers vanish.) Every
  15-cycle of this graph has at least 3 chords and every 16-cycle uses at
  least 2. There are 1984 and 4185 of these cycles respectively. The
  all-15-block graph therefore has order 9300 and minimum external cycle 66.
* On substituting the seven-vertex block H7 at all 31 vertices v ≡ 5
  modulo 20 and H15 at the rest, keeping the same marks, the order is
  9052 and the minimum external cycle is 65.
* A separate explicit graph has order 8892. It uses 51 H7 blocks and
  569 H15 blocks with the marks in f6_620_greedy_442.json. Its physical
  edges are in f6_8892.edges.gz. The uncompressed SHA256 is
  283a770252412d629949069535a6d74f496aa4326c059f4d442295b1ae6c342c.

The independent f6_verify.py verifies all internal simple-cycle lengths and
all terminal-pair distances on the blocks. It materializes the cubic edge
list and computes weighted girth by removing each base edge and finding a
shortest path between its endpoints. The central and noncentral half-edge
weights of H15 are 1 and 3, those of H7 are 1 and 2, and summing the
two half-weights on each edge gives exactly the minimum metric for any
base cycle. Both mixed graphs have weighted girth 65.

The materialized 8892- and 9052-vertex graphs each have actual simple
cycles of all dyadic lengths 128 through 8192. f6_higher.py found explicit
vertex sequences and verified every edge against the decompressed physical
edge list. All sequences are in f6_8892_higher_cycles.json and
f6_9052_higher_cycles.json. These graphs settle only the finite-target
upper bound on f(6).
