# No linear gaps in simple path lengths, even at fixed parity

Use the [connecting forest hypotheses](short_forests.md).
In particular the ambient \(G\) is finite simple and
**2-connected**, has no cycle of length a power of two
at least four, has order \(n\to\infty\) and \(o(n)\)
bivalents, and passes the two stated local tests at every
fixed bound eventually. There is no maximum degree bound.
All paths and cycles are simple.

**Theorem.** Delete any \(o(n)\) vertices and edges,
leaving \(H\). For any two distinct sites of \(H\) and
either parity, the largest gap between successive path
lengths of that parity is \(o(n)\), uniformly over the
sites. The gap is zero by convention with at most one
length. In fact for every fixed \(\eta>0\), every path
of length \(m\ge\eta n\) can be shortened by a positive
even number at most \(\eta n\), with its endpoints fixed.

Thus at any sufficiently large one-defect minimum order,
cycles of fixed parity through **any** prescribed edge
have sublinear gaps on the scale of the whole order.
Delete the edge and restore it after shortening. The
same holds through a prescribed angle by deleting its
middle vertex. This application uses the comparison
justification in the forest theorem. No vanishing relative
gap at scales much smaller than \(n\) follows.

## Path order and the limit

Assume a contrary sequence with some fixed \(0<\eta<1\),
and paths \(P=(v_0,\ldots,v_m)\) with no saving as above.
We keep \(P\) as a distinguished directed path even
though all graph paths under consideration may use edges
in either direction. An ear joins two of its sites by
a simple path missing \(P\) internally. Give it color
\(\ell+i+j\pmod 2\) for length \(\ell\) and endpoint
indices \(i,j\). Retain index parity as a vertex label.

Take the [marked limit](unique_block.md), deleting a set
\(Y\) of \(o(n)\) vertices including the initially deleted
sites, both ends of all deleted edges and all bivalents,
then enough high-degree sites for uniform integrability
off \(Y\). Retain the path labels including which edges
are its directed edges. A mark still means adjacency to
\(Y\) in the full graph, unrelated to the path labels.
The first local comparison test suffices for all family
3 comparisons. Additional labels do not change the
unlabelled conclusions. The uniform-root limit has positive
probability of a path site since \(m\ge\eta n\).

Partition \(P\) into a fixed number of consecutive bins
of index diameter at most \(\eta n/10\). Subdivide
each into at most two further bins as follows. In the
residual graph look at ears of length at most
\(\lfloor\sqrt n\rfloor\) strictly shorter than their
index span, with both ends in the original bin. All
have color one, since an even saving is forbidden.
If any exist choose one minimizing its larger endpoint
index and split the bin just after that index. The
ear's sites are exceptional. Every such ear whose
two ends lie in the right part meets this exceptional
set, since otherwise the two substitutions are disjoint
and give a forbidden even saving in total. Every such
ear with both ends in the left part ends at the chosen
index by minimality. This construction uses only
\(o(n)\) exceptional sites. Mark also the bin boundaries,
the path ends and the surviving path neighbors along
\(P\) of deleted path sites as exceptional. Take the
subsequential limit including the refined bin labels.
All fixed neighborhoods of these exceptional sites
have vanishing root probability by uniform integrability
of the original degrees off \(Y\).

Consequently in a limit component all path sites lie
on disjoint oriented double rays of path edges, called
lines. Each line has a single refined bin. Two path sites
in a bounded ball at bounded index difference in the
approximations are connected there or in a larger bounded
ball by that directed segment, except near the exceptional
sites. Thus any finite ear joining two path sites of
the same bin in the limit has ends on the **same line**
at line distance at most its length. Indeed for a given
ear the alternative would imply strictly shorter ears than
the index span in the approximations away from exceptions.
All such statements about arbitrary finite witnesses
anywhere in the component follow by countably many ball
tests.

Here is a second constraint. Consider two vertex-disjoint
ears of the same color between a fixed pair of different
refined bins, with both pairs of ends strictly increasing
in the path order from the first ear to the second. Write
the four indices as \(i<i'<j<j'\) with ears \(ij,i'j'\).
Then
\[
                 (i'-i)+(j'-j)\le\ell_1+\ell_2.
\]
Otherwise go from \(i\) to \(j\), back along the path to
\(i'\), then across to \(j'\). This gives a simple path
with the same ends, saving a positive even amount at
most \(2\eta n/10\). This inequality transfers to two
ears between a fixed pair of distinct lines for the two
directed orders there, since any finite segments witnessing
these orders transfer.

## At most two lines

Join lines when there is a finite ear between them. This
graph is connected whenever there are lines, by splitting
finite paths at path sites. If there are at least three
lines, one line \(B\) has ears to two different lines
\(A,C\). They may meet or share sites on \(B\). We show
this event has probability zero.

Suppose it has positive probability. Fix a ball radius
\(R\) large enough for positive probability of witnessing
both ears, each of length at most \(R\), and also the
segment between their \(B\) contacts, of length at most
\(R\), in that ball about the root. Fix the three bin
labels and the two colors, and a bound \(J\) for the
order of the radius-\(2R\) ball, still with positive
probability. The central bin differs from either peripheral
bin. When the two peripheral bins coincide, require in
finite graphs that the two peripheral indices differ by
more than an arbitrarily large **fixed** \(M\). This
costs no loss in the lower probability bound coming
from the indicated limit event. Test that there is
no directed segment in either direction of length at
most \(M\) between these contacts and avoid exceptional
sites within \(M\) of the ball. These are fixed tests
for each \(M\).

Hence in all sufficiently large graphs there are at
least \(\alpha n\) mutually disjoint such configurations,
where \(\alpha>0\) is independent of \(M\). Indeed each
chosen center excludes at most \(J\) other centers by
the radius bound. Passing to a smaller positive constant
independent of \(M\), fix the relative order of the two
peripheral contacts, and require index distances greater
than \(10R\) between all contacts of different
configurations within each bin. This last greedy thinning
costs only a bounded factor by distinctness of the sites
in different configurations.

Sort these configurations by **decreasing** central
indices, well-defined for both central contacts by the
separation. Both peripheral index lists are strictly
**increasing** by the second constraint applied separately
to each ear type. Select four configurations in which all
three groups of contacts lie in pairwise disjoint path
intervals within their respective bins. For distinct
peripheral bins this is immediate. For coincident bins
choose \(M\) so large that the sum of the peripheral
spans over the thinned family exceeds \(4n\). Some
cut between successive indices is straddled by at least
four spans, giving the required separation.

Name the peripherals so that the three intervals are
in cyclic order \(A,B,C\) on the path (any cyclic shift
is possible). Number the four configurations 1 through
4 by decreasing central indices. Take just the \(AB\)
ears from 1 and 3 and the \(CB\) ears from 2 and 4. Denote
their contacts by
\[
                 a_1<a_3,\qquad b_4<b_3<b_2<b_1,
                 \qquad c_2<c_4 .
\]
Delete the sections between \(a_1,a_3\), between
\(c_2,c_4\), between \(b_4,b_3\) and between \(b_2,b_1\),
keeping all contacts. Insert the four ears. These connect
the left of each interval to the right of its cyclic
successor, using \(b_2\) down to \(b_3\) for the passage
from \(c_2\) to \(a_3\). This gives **one** simple path.
In physical order \(X,Y,Z\), the prefix takes us to
the left of \(X\), then we jump to the right of \(Y\),
follow the old path to the left of \(Z\), jump to the
right of \(X\), follow to the left of \(Y\), jump to
the right of \(Z\) and finish. Each removed section
exceeds \(10R\) and all insertions together cost at most
\(4R\). The saving is at most \(3\eta n/10\) and is
even since each ear type has its color used twice.
This contradiction proves the claim.

## Two ends

Condition on the invariant event of having line sites.
Give each vertex to a nearest line site, using iid
continuous priorities at line sites for ties. Each
cell is connected, since its shortest routes to its
center stay in that cell. By sending a unit of mass per
vertex to its center the expected size of the root cell
conditional on a line root is finite. The latter law is
stationary under moving to the next line site, by mass
transport along the directed edges. Thus for a line
numbered by consecutive integers, the cell radii satisfy
\(r_i=o(|i|)\) almost surely in both directions. This
follows by summability of the tails at \(\epsilon |i|\)
for every rational \(\epsilon>0\), without independence.
This holds on **every** line since a covariant null
set of roots is absent everywhere by mass transport.
In particular cells are finite.

With just one line use its original orientation. With
two, use the original orientation on the first and
reverse on the second. Number them from arbitrary origins.
Each edge crossing cells gives an ear between their
centers of length at most \(r_i+r_j+1\), using paths
inside the two cells. On the same line the distance
constraint therefore forbids edges between cells with
large indices of opposite signs. For two different
lines fix one reference ear of each occurring color
between them. An edge between cells with indices of
opposite signs, both large in absolute value, gives an
ear disjoint from these reference ears, since they meet
only finitely many cells. Against the reference of its
color it is strictly ordered in the **same** direction
on both original lines. The index differences sum to
at least \(|i|+|j|-O(1)\), exceeding the combined length,
again impossible. Hence removing finitely many central
cells separates the positive and negative tails. The
component has at least two ends.

By [the limit dichotomy](unique_block.md) this component
has no marks and has exactly two ends. By
[the two-ended exclusion](spacing_mean.md), applied
conditionally on the invariant event of an infinite
2-connected block here, it must be a double chain of
finite blocks and bridges. Any double ray in it traverses
every block from contact to contact. Indeed escaping
finite sets forces opposite directions along the chain
since each intervening cut vertex can be used only once.
There is therefore just one line.

## Returning to the finite graphs

Biasing the original uniform root to a path site now
gives exactly the stationary longitudinal chain needed
for [extraction of whole stretches](short_forests.md#extracting-whole-stretches-of-the-chain).
The uniform root on the original path gives the same
limit since only \(o(n)\) path sites were lost. For
the finite tests require no marks, so that full
incidences transfer in the ambient \(G\). Here the
forest for the extraction consists of just the single
oriented path. The extraction itself needs only the
stated limit, negligible segment ends and linear total
passage length. We get a linear family of disjoint
stretches with sublinear count and tight passage tails
(1) of that proof. This is impossible by its
[second forest and physical counting](short_forests.md#the-second-forest).
This proves the theorem.

## Strengthening

One can preserve any fixed number of prescribed sites
and edges of the path. Subdivide the original bins at
these sites and each endpoint of each such edge, making
them singletons. The bin count is still bounded and no
deleted interval contains any protected item. The order
or orientation of preserved items need not be fixed.
The total number of edges deleted from the path in a
shortening can in fact be taken at most \(\eta n\),
as this is true in every substitution in the proof.
For any sequence of linear paths there is thus a
positive even saving with edge symmetric difference
\(o(n)\), by taking the tolerance down slowly. Repeating
at a fixed tolerance provides the length gap conclusion
even with the protected items.
