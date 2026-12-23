# A limiting interval of terminal lengths at unrestricted degrees

Use the [setting and comparisons of the measure theorem](hub_measure.md).
In particular G is finite simple, dyadic-free, of order below the
one-defect minimum N. The distinct connected terminals s,t have
longest path P of length \(m\to\infty\). Assume only that the number
of sites of degree less than three is \(o(m)\). Neither maximum degree nor
ambient order per path edge is bounded.

**Theorem.** Every Hausdorff limit A of
\[
           \{1-|Q|/m: Q\text{ a simple s,t path}\}
\]
contains a nondegenerate interval. Here lengths are in edges.
The interval is in the limit, with no specification of its location
or of which integers are realized. The proof uses the same
computer-assisted physical comparisons as the measure theorem.

Suppose on the contrary that A has empty interior. As it is compact
it is nowhere dense. After subselection let the fractional part of
\(\log_2 m\) tend to \(\theta\), and put
\[
             T=\{0\}\cup\{2^{j-\theta}: j\in\mathbb Z\}.
\]
Prices and positions in limiting arguments below are scaled by m.
By Baire's theorem \(A+T\) contains no interval.

## A single component with many feet suffices

Every component W off P has \(o(m)\) distinct feet, uniformly.
Otherwise make a tree in W with a pendant leaf at each of its
\(\Omega(m)\) feet using one incidence per foot. Take a centroid
for the leaf weights, so that each branch off this point has at
most half the leaves. Such a point is obtained by following any
branch with more than half until none remains. Group the branches
in two classes each containing at least a quarter of the leaves,
by accumulating until reaching a quarter. Denote leaf positions
by i, and distances from the centroid by \(l_i\), in physical units.

Keep linearly many leaves in each class with all sites of one class
strictly preceding those of the other. For instance, cut at a median
of the first class and use the side containing at least half the
other class for that class, the opposite side for the first.
Each left i and right j give the saving
\[
                       (j-l_j)-(i+l_i).
\]
Both maps \(i\mapsto i\pm l_i\) are strictly increasing on all
leaves. For \(i<j\) the tree path between them costs at most
\(j-i\) by longestness, and at least \(|l_i-l_j|+2\) by the
two pendant edges. The two projected sets used in the saving have
positive-measure compact limits after subselection and scaling, by
integer spacing and their linear sizes. Their difference lies in A
and has interior. We use throughout that the sum or difference of
two bounded measurable sets of positive measure contains an interval,
by continuity and positive integral of the appropriate convolution.

## A power price at almost every sampled position

A connection is a chord or a component W off P with its incidences
to P. A full component has no low site in W. Assign to each eligible
P site x just one incident connection with at least two different
feet. All but \(o(m)\) positions are eligible. Indeed only \(o(m)\)
sites of P are low, and a component with just one foot contains a
low vertex by N, hence there are only \(o(m)\) such components.

Here is the small-hull observation we use, also for connections
obtained by cutting off some parts of W. Suppose the retained interiors
are disjoint, each connected and containing its selected neighbors
of its retained P feet, with low sites in these interiors counted
using only the retained edges and contacts. If the total number of
such low sites is \(o(m)\), connections of span at most Bm cover
a vanishing fraction of the path as \(m\to\infty\) first, then
\(B\downarrow0\). Count singleton-foot cases against their low
sites. This follows from [the recovery of savings](hub_measure.md#recovering-a-positive-total-saving)
or [(B) of the audit](hub_measure_review.md#two-elementary-comparisons).
In fact discard each damaged connection whose hull length is at
most 100 times its own number of low sites. They cover \(o(m)\)
positions. In every other one there is a saving of at least a
tenth of its hull length, by the exposure estimate with at most
three units of deficit per low site. This holds for chords too.
If the remaining hulls cover a fixed fraction, disjoint closed
hulls of positive total scaled length give independent substitutions,
hence an interval in A by successive partial sums as B tends to
zero. This argument needs only empty interior.

Sample uniformly among the assignments. Retain x and the nonempty
compact set of all pairs \((y,l)\) of another foot and a proper
x,y passage price in the connection, including the single edge
for a chord. Use a limiting law of these records with Hausdorff
distance for the compact sets. The x marginal is uniform on [0,1].
Any one connection has sampling mass \(o(1)\) uniformly. In particular
any fixed finite collection of support records can be approximated
simultaneously by records of **different** connections. Fixed open
neighborhoods have positive lower limiting mass. Pass to arbitrarily
small neighborhoods by diagonalization. Every recorded pair at
distinct positions has \(|x-y|-l\in A\).

**Claim.** Almost surely the limiting list contains some
\((y,p)\) with \(y\ne x,\ p\in T\).

Suppose the claim fails with positive probability. By the small-hull
observation almost surely some other foot has positive separation.
On the failing event the x prices are positive for every positive
separation. For each fixed positive separation cutoff, all such
prices are separated from T by a positive distance depending on
the record, by compactness. In particular chords do not occur on
this event. Failure is measurable, since success is a countable
union of compact tests with separation at least \(1/k\).

Use [the scale argument (4) through (6)](hub_measure.md#near-feet-must-be-almost-rigid-and-separated-in-scale).
Rigidity (4) still holds almost surely, as its proof only needs
that an interval cannot lie in A. The approach to the same record
by pairs of different connections gives (5) exactly as there.
The avoidance of power prices needed for (6) is supplied by the
failure event itself.

Fix arbitrarily small B. Select finitely many tuples from that
argument, requiring also a foot y with \(|x-y|>\delta\), by
first taking \(\delta\) sufficiently small for each record.
All conditions are open, so for all large m they retain a fixed
positive fraction of all assignments independently of B. Here are
the conditions explicitly, in scaled units, with the common a chosen
last, positive and less than every \(b/1000\).

* \(b<\min(B,\rho/100,\delta/10)\). All feet are either in L at
  distance below \(b/1000\) from x including x, or in R at distance
  greater than b. The foot y just specified is in R.
* All prices from x to R exceed a. For separation \(S\le\delta\)
  they exceed \(0.99S\) and for \(S\ge\delta\) they are at distance
  greater than \(\rho\) from T. In particular every price to y is
  greater than \(\rho\).

Apply [the finite exceptional-foot bound](hub_measure.md#a-finite-bound-on-the-exceptional-feet)
at \(a/3\). Omit its boundedly many exceptional components and
assignments at actual sites of its bounded list H. This costs \(o(m)\)
positions at fixed B by the uniform foot bound. In each remaining W
take a retained representative x with tuple maximizing the number
of retained assignments in L. Each retained site can be given one
qualifying tuple before this choice. Split as follows.

1. If some two R feet have maximum price at least a, **every R
   foot belongs to H**. For any other R foot one of those two
   feet has maximum price distance to it at least \(a/2\) by
   the triangle inequality. Apply the three-foot bound with x
   as the third, using \(x\notin H\). The initial two feet
   themselves use their own triple with x. Thus all retained
   assignments of W lie in L.
2. Otherwise all R,R prices are less than a. Any retained
   assignment at an R foot would put all of R in its own near
   group, by the common price cutoff. Thus the chosen L covers
   at least half the retained assignments in W.

In the second case W necessarily has a low site. Indeed all L,L
prices are at most \(2b/1000\). In the
[two-group construction](terminal_difference_measure.md#a-long-passage-between-two-small-groups)
these internal price bounds suffice in place of coordinate diameters.
For a group with at least two feet every point of its core is
accessible from any prescribed foot for at most twice the within-group
price bound, by the same-neighbor argument in the measure proof.
Use x and y as prescribed feet. Intersecting cores or a direct
incidence from a singleton to the opposite core would give an
x,y price much less than \(\rho\). Otherwise in a full W the
middle pole gives a power price, counting 1 and 2, as proved
in the two-group construction. The accesses from x and y lie
in disjoint cores, or cost zero at a singleton. They add at most
\(6b/1000\) in total. The normalized power differs from T by
\(o(1)\) uniformly, contrary to the \(\rho\) separation at y.
Hence there are only \(o(m)\) components of this second kind.

For every W with \(|L|\ge2\), keep the L core with all components
off it having no R incidence and all L incidences. A direct
incidence from R to the core is impossible by the tuple tests
and the access bound. Every component removed attaches to the
core at just one q. For \(|L|=1\) take all W as the removed
part with \(q=x\). We show that the **total** number of distinct
attachments for these operations, counting singletons as one,
is \(o(m)\).

* For the first kind take one removed U per attachment. Those
  containing original low sites are at most \(o(m)\) in all.
  Each other selection gives a passage of power price between
  two different R feet, with interior in \(U\cup\{q\}\), by
  [the fold and the two-incidence check](hub_measure.md#cutting-off-the-far-feet).
  This local argument needs full degrees only in U. The selected
  supports are disjoint and miss H. Hence at most
  \(O_B(\log(2m))\) such selections are possible.
* In the second kind, if \(|R|=1\), the same local argument
  forces every removed U to have a low site since two different
  R feet are unavailable. If \(|R|\ge2\) there is at most one
  attachment per W. For multiple L feet, the R core is connected,
  disjoint from the L core by the x,y price bound, and contains
  all neighbors in W of R. Thus just one component off the L core
  has an R incidence. The singleton convention already costs one.

This proves the count. Drop the singleton L cases. Every remaining
retained interior is connected and the total number of its possible
low sites across W is \(o(m)\), by charging the original losses
and the counted attachments. The retained feet are on hulls of
span at most Bm in physical units and still serve a positive
fraction of the path uniformly in B. This contradicts the small-hull
observation and proves the claim.

## Choosing the support pairs

For almost every record choose one such \((x,y,p)\) measurably.
For instance enumerate the choices of p and of lower bounds \(1/k\)
on separation. Use the first passing test and the least eligible y,
which is measurable by the same compact tests. Take the resulting
probability measure on triples. At any support point with positive
separation the limiting passage can be approximated arbitrarily
well in open neighborhoods using any fixed number of **different**
connections. This follows from the preceding approximation property,
or by projecting the closed incidence relation on records and triples.
In particular prescribed distinct limiting tips remain distinct
and in their required order. We do not need to implement a
limiting selection rule on the finite graphs.

Split the law countably according to p, which endpoint is x, and
whether y is an atom of the original second marginal. Separate the
individual atoms. Call the remaining pieces diffuse, so that y is
atomless there. On every piece x has bounded density. Write
\([a,b]\) for the interval with ends x,y and \(S=b-a\).
In the following arguments take the supports of the separate pieces
away from the diagonal. Every neighborhood within a piece has positive
mass at each such point. We have
\[
                             S-p\in A .                     \tag{1}
\]

## Diffuse pairs do not cross

Suppose two diffuse support intervals strictly interlace. Use
four disjoint short open bins in increasing order, with one
positive-mass family between the first and third, the other
between the second and fourth. Work with the pieces of fixed
price and orientation. Both coordinate marginals in each
family have no atoms, and the designated coordinate x has
bounded density.

In any smaller positive-mass rectangle in either family we
can find three strictly nested pairs in its support. Otherwise
the support there splits into at most two weakly increasing
chains, assigning to each pair the maximum length of a strictly
decreasing sequence ending there in increasing first coordinate.
This is measurable by strict inequalities. In a positive-mass
chain take the support of its restricted measure. The projection
\(a+b\) has bounded density since the x variation over any
projection interval is at most the width of that interval.
Ties in either coordinate have zero probability for independent
samples. Thus all positive differences between distinct support
values are limits of differences at strictly increasing pairs.
For such a pair the reversal of the intervening portion of P
gives a saving equal in the limit to that difference minus \(2p\).
If \(p>0\), arbitrarily small positive differences violate
longestness. If \(p=0\), the difference set contains a neighborhood
of zero, contradicting empty interior of A.

If either family has positive p, take the four bins sufficiently
short compared with it. Choose two nested pairs from each family.
The [four-ear trace](square_root_gap.md#reversals-and-four-ears)
visits the eight tips in order \(1,6,7,4,5,2,3,8\), following P
between successive ear traversals. The omitted portions lie in
the four bins. The positive prices exceed their total, impossible.

If both prices vanish, use [the six-rectangle argument](interlacing_interval.md#six-small-rectangles).
Here are the details of the needed sampling extension. Take three
strictly nested support pairs in each family, with twelve disjoint
small projection windows. Retain positive mass per rectangle at
positive distance from its window boundaries. For each fixed
large n choose n support pairs per rectangle with their x sites
spaced at least \(2\eta/n\) within each rectangle, for a fixed
small \(\eta>0\). Greedy choice works by the x density bound.
All other ties may be avoided by atomlessness. Approximate this
finite list by actual passages in different connections. This
gives private disjoint rungs, spaced on their designated rail
at least \(\eta m/n\) apart, with no spacing requirement on the
other rail. Their total price can be made at most \(m/n\).
Pass diagonally with \(n\to\infty,\ n=o(m)\). Use the designated
rail as the first rail in each rectangle, allowing reflection.
Retaining a common color in each rectangle if needed costs at
most a factor two. Alternatively omit parity throughout the
[two-route proof](interlacing_interval.md#two-disjoint-routes-in-any-matching).

Thus in each rectangle one matching of its four rail ends has
a positive-measure compact limit of savings. This proof uses
only the spacing on one rail, private ends, negligible total
cost and interior placement. Take a common subsequence for
these finitely many matching sets. The six-rectangle gluing
gives a single terminal path using two such choices independently.
In detail, in order on P use \(S_0=12,34\), \(R=13,24\) and
\(C=14,23\) for the three matchings. Use two \(S_0\)'s if
available. Otherwise omit at most one such choice. A C can
be combined with C or R of the other family, using the traces
\(1,6,7,4,5,2,3,8\) or \(1,6,7,3,2,5,4,8\) on the ends of
the four windows, reflecting if necessary. With only R, take
two in the same family. The windows are nested by pairs, and
the trace is \(1,7,6,4,5,3,2,8\). All local routes are
disjoint across rectangles. Their summed savings give an
interval in A. This proves the noncrossing assertion.

## Repeated destinations and the chain

In every sufficiently small positive-mass rectangle around a
diffuse support pair, the span S has a bounded density. Indeed
any two intervals there are weakly nested since their left and
right bins are separated and strict crossing was just excluded.
So the variation of x is at most the variation of S. On a piece
with y fixed, both S and \(a+b\) have bounded densities directly.

Two atomic-destination intervals cannot strictly interlace.
Otherwise the two-ear reversal puts in A all differences of
\(a+b\) from their respective positive-mass neighborhoods,
in the prescribed order, minus their two fixed prices.
This yields an interval.

Now let an atomic-destination interval strictly interlace a
diffuse one. Reflect so that the atomic-destination interval
starts first. Use **two** strictly nested diffuse intervals
near the latter, chosen with both coordinates different by
atomlessness. Keep all six tips in separate small windows, so
that the pairings in their increasing order are
\[
                              14,\quad 26,\quad 35.
\]
Use the trace \(1,4,5,3,2,6\) with the prefix to 1 and the
suffix from 6, following P on \(45\) and backwards on \(32\).
All sites are used at most once. The omitted length is the
span of 14 plus the span of 26 minus the span of 35. Fix
the third interval. Vary the first two independently in these
windows and subtract the three fixed limiting prices. This
again puts a translate of the sum of two positive-measure sets
in A. Hence no two support intervals strictly interlace.

No two support intervals can be strictly disjoint either. If
they were, make one independent substitution in each of two
strictly separated neighborhoods. The two span laws there
have positive-measure supports by the density bounds just
proved. Their sum minus two fixed prices gives an interval in A.

Every two support intervals therefore meet. They have a common
point c by the interval intersection property. Intervals that
touch only at c on opposite sides can still prevent nesting.
For these take care with endpoint atoms. If \([a,c]\) and
\([c,b]\) are supported, all other intervals must contain c.
The subfamily with c as right endpoint is a chain by inclusion,
and likewise the one with c as left endpoint. Every interval
having c strictly inside must contain any interval having c as
endpoint, by noncrossing.

Take the closure of the interval family, including possible
limits of zero span. All its members contain c, all spans
belong to \(A+T\) by (1) and compactness at bounded prices,
and the endpoints cover [0,1] since the x law is uniform.
If there is any interval \([a,c]\) with \(a<c\), every
\(a<x<c\) is a left endpoint and its right endpoint must be c.
Indeed a larger right endpoint would give strict crossing.
Thus \([0,c-a]\subseteq A+T\), impossible. The other side is
symmetric. In the remaining case the closed family is nested.
It has nonconstant span by endpoint coverage. A gap in its
compact span set would have endpoints represented by nested
intervals. At least one corresponding endpoint moved strictly
between the two. No interior point of that movement could be
an endpoint of any interval, since every interval is contained
in the smaller or contains the larger, and the other endpoints
are on the other side of c. This contradicts coverage. Hence
the span set contains an interval, the final contradiction.

The argument uses individual path substitutions, two- and
three-ear reversals, and explicit compatible pairs of routings.
It never takes a sum of overlapping, independently asserted
terminal paths.
