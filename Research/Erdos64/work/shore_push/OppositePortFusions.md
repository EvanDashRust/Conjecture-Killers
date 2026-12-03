# Two disjoint paths with one prescribed joint arithmetic condition

Suppose a globally least unrestricted counterexample has order N and contains
a proper bipartite six-port subgraph B. Use six distinct degree-two ports,
three in each class, all other sites of degree three. In this note the
six ports are independent in B. This can also be used when port edges
exist if the resulting comparisons are individually checked for simplicity
and degrees. The mates and the rest of the host are absent in the comparison.

Choose *any* bijection between the two triples. Identify each matched
pair into one vertex. Alternatively identify two pairs, joining the third
by a two-edge path with one fresh middle. Call their charges 0,0,0 or
0,0,2 respectively. Apart from the fresh middle every degree is at least
three. Opposite sites have no common neighbor in B, and independence
precludes any collision of edges between different identified pairs.
The orders are |B|−3 and |B|−1. For the second construction assume
2(|B|−1)−1<N, in particular whenever B is the smaller physical shore.
Two copies identified at their sole deficient site then suffice. Each
cycle in this wedge stays in one copy. The all-zero test works for
either size of shore.

In each test a simple dyadic cycle must switch exactly two matched
pairs. At an identified pair, using two edges from the same old vertex
does not switch. At the connector a traversal counts as a switch.
Since these are opposite-color pairs represented by even lengths, the
number of switches in an even comparison cycle is even. Zero switches
would give a simple cycle of the same length in B. Three switches are
impossible. Breaking the other two switches gives two vertex-disjoint
simple B paths on four distinct endpoints. Their matching differs from
the two switches, so their union with them is one circuit. Their
physical length sum plus the two *used* charges is an exact power of
two. With an unused zero-charge pair at most one of its two vertices
can occur anywhere on those two paths. This all-quantified joint test
uses no individual path menu. If both paths pair opposite colors and
the four vertices are the actual mate ends and the used charge is two,
the two actual mates close the required physical dyadic. The tests
also permit other four-vertex sets, charges, and matchings.

On the repaired tracker, all six all-zero tests have minimum dyadic
256. Of the eighteen tests with one long pair, the twelve where it
contains X0 or X2 have minimum 128. **All six in which it contains X1
have no dyadic at any scale in the tracker comparison.** The tracker
has other low-degree vertices, so none of these graphs is a
counterexample. Its finite-horizon crossing completion supplies
physical examples in which these specific comparisons have no dyadic
through any stipulated finite cutoff: any bounded excursion entering
the added reservoir and returning to old sites would contradict
the separation in TrackerWithoutNewMates.md. This is a positive
leastness restriction and an explicit limit on the local consequences
of the extra third incidences.

Run python work/shore_push/paired_fusion_tracker.py. For each of the nine
choices of two X and two Y sites it enumerates the 2^21 binary edge
sets with exactly these four odd sites. The basis consists of the
fundamental cycles of a spanning tree. The compressed maximum degree
is three; each odd site is an original degree-two port and thus has
selected degree one. Trace both paths and reject any residual edge.
This checks simplicity, simultaneous disjointness, length and the
unused-fusion constraint. The JSON retains physical route indices
for each attained category.

**A test regardless of shore order.** A failed (0,0,2) test has just
one deficient site w if B has the stipulated degrees. Each fused site
h has degree four. For every edge hz for which wz is absent and z is
distinct from w, replace hz by wz. This makes the graph simple and
of minimum degree three at order |B|−1<N, even on the larger shore.
Therefore, if the original test contains no dyadic, *every such z*
admits a simple w–z path of length D−1 avoiding hz in the unmodified
test. Its length accounts for the single redirected physical unit
edge, including if z is interior to a compressed route in the tracker.
It may visit h. One may independently remove any one incidence at
the other degree-four fusion, provided its other endpoint can lose
that incidence as well; do not remove it from an ordinary cubic site
without a separate repair. Aligning the sockets X0–Y0, X1–Y1, X2–Y2,
the long pair X1–Y1 fails even this shore-order-independent condition:
the slides from the X0–Y0 hub towards the first private long-ear stub
at X0 and at Y0 both have no dyadic. The two slides from that very hub
into the old terminal trees instead have minimum lengths 64 and 128.
The full exact edge-slide check uses fusion_edge_slides.py. A graph
with a slide obstruction can still realize longer witnesses after a
finite cubic completion.
