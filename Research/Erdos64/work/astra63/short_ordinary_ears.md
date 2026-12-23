# Short spans at an absolute maximum with an even gap

Let M be the [two-defect minimum](two_defect_hubs.md). We work below
M in the local comparisons, not just below the one-defect minimum.
All graphs are finite simple, paths and cycles simple and lengths
in edges. A dyadic is a power of two at least four.

Consider a connected interior W with contact edges to f distinct
ordinary feet T and to **at most one** further vertex h. Keep
only edges inside W and between it and the indicated contacts.
All vertices of W have degree at least three here. The whole graph
is dyadic-free and of order strictly less than M. Every named
contact occurs. At distinct feet prescribe distinct integer
coordinates in increasing order. A passage joins two feet with
all its internal sites in W, never using h. Suppose

1. every passage costs at most the separation of its feet, and
2. any passage of the parity of that separation costs exactly the
   separation, which cannot be two.

The second condition rules out an exact passage of price two,
as it would make a square with two real path edges. Both conditions
hold for a group of feet of diameter ≤g along an **ordinary**
longest terminal path with no positive even saving ≤g. The graph
including h must pass the comparison separately.

**Claim.** For f≥1 the order of W is bounded by an absolute
constant. The auxiliary facts below include the related estimate

    m = O(1+z)                                                     (1)

when a longest terminal path of length m has **no other length
of its parity** in a dyadic-free graph below M with z vertices
of degree below three. Neither statement needs a degree bound.

## Comparisons used here

There is no nonempty connected interior with full degrees and at
most two outside contacts, by [pruning](two_defect_hubs.md#two-elementary-tools).
This applies also to any subpiece of the comparison graph.

A bipartite dyadic-free graph below M with at least two sites
on each side has total deficit Σ(3−degree)_+ at least six. Here
are details of the two-column variant of the
[incidence argument](terminal_comparison.md#a-capacity-bound-for-arbitrary-degrees).
Treat one part U as columns, the other R as rows. Retain up to
three edges per row, exactly three when available, e edges in total.
Free two columns. Put a binary variable on each retained edge.
Require even degree in each row and at each nonfree column require

    Σ x_i + Σ_{i<j} x_i x_j = 0

over its incidences in the binary field. Positive selected degrees
there are at least three. To exclude a projection consisting of
one edge between the two free columns, forbid one selected incidence
in their common row, if one exists. There is at most one such row
by square exclusion. This is one linear equation setting to zero
one of its incidences at the free columns.

If e>|R|+2(|U|−2)+1 there is a nonzero solution. Indeed the product
of one plus each left side has total degree below e, so sums to
zero over the cube in the binary field, and the origin contributes
one. Project each used row's two neighbors to an edge. This is
simple by square exclusion, and every dyadic lifts by its private
rows to a dyadic. Drop isolates. The two possible exceptions
to degree at least three are nonadjacent. If leaves, remove them.
Only their neighbors can lose degree, and two leaves at one common
neighbor can leave it of degree one. Then prune it too, leaving
at most one bivalent. At least one nonfree vertex was present and
the last pruning, when needed, leaves its remaining neighbor.
Thus this would contradict M. So e≤|R|+2|U|−3. Sum this bound
and its transpose, using e=3|R| minus the row deficit, to obtain
six. A connected graph with at least three sites and one side
a singleton has deficit at least five, directly. In particular
a connected bipartite graph of deficit ≤4 has at most two sites.

Another consequence used several times concerns W with two
ordinary feet a,c and optional h. If h occurs it has at most
two incidences. Otherwise prune either leaf among a,c, leaving
at most two bivalents, unless both leaves share a neighbor v.
In that event a nonempty remainder behind v would have only v,h
as contacts, impossible. A singleton W cannot have three edges
to h. This proves the assertion, regardless of passage lengths.
Dropping h leaves at most four sites below degree three, counting
a,c. If all a–c passages have one parity, W together with the
two feet (without h) is bipartite. In fact any component off the
chain of blocks between a and c attaches at one site and can
reach only h besides that site, which is impossible. An odd
cycle in a chain block gives opposite parities by disjoint access
to the cycle from the two ports. For an end port on the cycle
one link can be trivial. This is the usual two-path consequence
of 2-connectivity. In the bipartite case prune leaf contacts
a,c. The deficit is now at most four, since losing h costs at
most two and each end costs at most one after pruning, measured
at its neighbor if it was a leaf. Consequently W has at most
two sites.

## Equal-length passages with finitely many outside contacts

We need an elementary bound on **length**. In a graph below M,
take a connected two-terminal graph Y with at least one terminal
path, all of whose simple terminal passages
have the same length d and every edge of which lies on one.
Each internal site has degree at least three counting also
decorations that exit to a fixed set H of k additional sites
outside Y. Here a decoration is a direct edge to H or a connected
piece attached at a single site of Y, with all its other contacts
in H, full interior degrees and disjoint from the other such
pieces. The entire graph with decorations must be dyadic-free
and below M. Then

    d ≤ 2 · 9^k.                                                 (2)

Use the [series and parallel decomposition](square_root_gap.md#exact-passages)
of an equal-length union, including bridges. It applies also
at each subexpression. For length ≥3 some extra site must be
used at least once but at most twice by decorations based at
internal sites, counting incident decoration edges at the extra
site. Otherwise retain precisely the subexpression
with these decorations and the extra sites used. All but its
two terminals have full degree. Pruning a leaf at either terminal
costs at most one bivalent apiece. The two leaves do not have
the same neighbor since the length is at least three. This
contradicts M.

Any subexpression of length d≥3 contains two subexpressions of
length at least d/3 with disjoint interiors. At a parallel node
take two children. At a series node flatten consecutive series
joins. If a child has length ≥d/3 and is not an edge, it splits
in parallel and we use two of its children. Otherwise group a
prefix reaching d/3 for the first time, leaving at least d/3
in the suffix. Internal vertices of every selected subexpression
retain all their incidences of Y. For d>18 do this twice, giving
four pieces of length ≥d/9. At most two use the rare extra site
in their internal decorations. Apply induction with one fewer
extra site on any of the others. For k=0 length ≥3 is already
impossible, and for k≥1 length ≤18 needs no split. This proves (2).

For application take the union Y of all simple passages between
specified terminals in a connected graph, omitting k named sites
before taking this union. These passages must all be exact for
the length bound. The block chain shows that remaining components
off Y attach singly and serve as decorations. It suffices that
all sites other than the terminals and the omitted sites have
full degrees. Components hanging at the terminals can be dropped.

## Geometry of the ordinary feet

The usual tree with feet as leaves, colored by depth plus coordinate
modulo two, gives f≤4. Three leaves of one color would have the
three distances of a line. In any such tree the outer leaves of
**any triple** have opposite colors. Indeed the tree distance
between the outer leaves is strictly less than the sum of the two
distances to the middle leaf, and hence is strictly less than
their separation. An arbitrary passage between two feet can be
extended to such a tree, by extending its interior path to a
spanning tree of W, then attaching one edge per other foot.
Thus every passage between nonconsecutive feet has parity opposite
its separation.

For four feet a<b<c<d this forces the same leaf color on a,b
and the opposite color on c,d. Thus every passage within either
pair is exact and all cross passages have the opposite parity.
For three feet a<b<c, the two extreme leaves have opposite
colors. If passages from b to one extreme all have the same
parity, there is a fixed exact pair involving b, and passages
to the other extreme also have fixed parity. Otherwise the
passages from b to **each** extreme have both parities, by
extending each choice to a tree.

When the parity of each pair is fixed, W with the ordinary feet
and without h is bipartite. For clarity, complete on the feet by
joining a fresh vertex to each. This is 2-connected for f≥2.
Deleting an ordinary foot leaves W connected to another foot.
On deleting any interior site every remaining component of W
sees an ordinary foot, or it would be a full part behind just
the deleted site and possibly h. Thus an odd cycle in W would
allow disjoint links to two different feet and hence opposite
passage parities. One can link to the set of feet directly in
the graph without the fresh vertex, by the same deletion test,
stopping at the first feet. Once W is bipartite, all neighbors
of each foot in W have a common color, by using arbitrary
incidences to another fixed foot. This proves the assertion.
It does not split a vertex into two copies, which could introduce
a spurious cycle.

## Three ordinary feet when both parities occur from the middle

Let Y be the chain of all a–c passages without b or h. It is
bipartite because all a–c passages have fixed parity. It contains
all contacts from a,c by connectivity of W. For any passage from
b to a or c, let w be its first site on Y. It is internal on Y,
and the initial piece is either an edge bw or a path through a
component U off Y attached at w. The remaining part must stay
in Y. Such a U can only have contacts w,b,h, with both w and b
required by the two-contact exclusion. The comparison for two
feet shows that U has at most two edges to h. Between w and b
through U there are at most two lengths. Indeed fix a price p
and take a passage through w in Y from a to c. The prefix and
suffix lengths together have parity opposite c−a. Thus joining
this b-arm to one of them has the parity of that pair's
separation and is exact. For either parity of p this fixes p
using the fixed passage in Y. By the
[terminal count](terminal_length_count.md) on U with w,b and
no h the maximum of these prices is absolutely bounded. The
order is below N, there are at most four sites of degree below
three, and m≤C(1+log(2m)) bounds m absolutely in that count.

Take now any exact b–a passage. With its prefix to w fixed,
**all** w–a paths in Y avoiding c have its remaining length by bipartiteness
and exactness. These are all w–a paths in W with a appended but
without b,c,h, since no exterior component joins two chain sites.
Apply (2), with the extra sites among b,c,h, to bound the remaining
length. Thus b−a is bounded. An exact b–c passage similarly bounds
c−b. In the case at hand both exist. This proves a uniform bound
on the hull of the three feet.

With no h, we have the following particular consequence. If W
has three ordinary feet, either its hull is bounded as above,
or all pair parities are fixed. In the latter case prune leaf
contacts in the bipartite graph. Total deficit is at most three,
so it has at most two sites and in fact no connected graph with
an edge qualifies. A singleton W adjacent to all three would
force an exact passage of length two by the tree coloring.
Thus only bounded hulls need be considered.

## A parity maximum with no shorter length of that parity

We prove (1) before finishing the general claim. Here P is an
ordinary longest path between its two prescribed ends in a
graph below M, and all paths of the same parity have length m.
Each full component W off P (all sites of W have degree ≥3)
with its contact edges satisfies the setup without h. Exact
price two is excluded by square-freeness. A component containing
a deficiency still has at most four feet by the leaf argument.
These latter components together touch at most 4z sites.

A full component needs at least three feet by the comparison.
Those having three cover only a bounded number of sites.
In fact their hulls have bounded length and a passage joining
the extremes has positive odd saving. Two disjoint such hulls
would give a positive even saving. Hence all these hulls meet
one common site by the interval property.

For four feet the graph is bipartite as proved above. After
pruning its leaf contacts the deficit is at most four. Hence
|W|≤2. A singleton is impossible by exactness within the two
pairs. On a single edge each foot can see only one endpoint by
bipartiteness. Full degree and exactness force one foot of
each pair at each end of the edge. Thus the two pairs are
a,a+3 and b,b+3, with a+3<b, and all cross passages give
odd savings. In particular they have positive savings.

All the chord intervals and all the **middle** intervals
[a+3,b] of these edge configurations have a common cut strictly
inside them, unless the list is empty. Indeed each chord has
odd positive saving as well. Two intervals disjoint even just
in their interiors allow simultaneous substitutions, including
when their end sites coincide. The interiors off P are from
different connections. So the open intervals meet pairwise.
Use a nonintegral cut in the intersection.

This gives two sectors. The edge-configuration calculation at
the end of the [square-root proof](square_root_gap.md#local-agreement-and-conclusion)
now applies without any local agreement requirement. Every
remaining chord or four-foot connection from a+1 necessarily goes
to the opposite sector. In the calculation, a reversal of two
cross passages is even and hence must preserve m. The same
holds for the two disjoint price-two passages of one edge
configuration. All conclusions of that calculation therefore
apply, regardless of the width of the sectors. In particular
a+1 has no such connection. It is among O(1+z) exceptions
(path ends, sites below degree three, sites covered by a
deficient component or by a three-foot component). By symmetry
the same holds at the other pair. Therefore all edge configurations
together cover just O(1+z) sites.

Finally all but O(1+z) sites have a chord to the other sector.
The chord calculation of the same reference is particularly
simple with one cut. The targets are weakly decreasing since an
increasing reversal would give a square. Fix one target per
covered site. For consecutive sites with chords in a sector,
the targets y,y' satisfy y−y'≥3 by parity and square exclusion.
No chord may start at y−1, by weak order, parity and square
exclusion. These y−1 sites are distinct within each sector's
count. Thus only O(1+z) adjacent pairs are both covered, and
m=O(1+z). If the list for the cut was empty, all sites were
already exceptional. This proves (1).

## Bounding the order from ordinary passage lengths

For use here, if f≥2 and all ordinary passage lengths are at
most D for an absolute constant D, then |W| is absolutely bounded.
Join a fresh vertex to T in the graph on W and T without h.
The completion is 2-connected by the preceding deletion test.
Any cycle disjoint from the fresh vertex has two disjoint links
from different feet to distinct sites of the cycle with link
interiors off the cycle and off the feet, allowing trivial links.
Indeed deleting any one site leaves the graph connected to
the surviving feet from all surviving cycle sites, by the test.
Truncate the links at the last feet. If the cycle already uses
two or more feet, just split it there and use fD as a bound on
its length. For one foot choose one link trivial there and take
another by avoiding it, using connectivity to the remaining feet.
With at most one foot on the cycle, the longer arc between the
link ends lies on an ordinary passage, so circumference is at
most 2D in these cases. A cycle through the fresh vertex has
length at most fD+2 by splitting its complementary path at any
intermediate feet. Thus the 2-connected completion has bounded
circumference, and bounded longest path by the
[2-connected circumference inequality](https://arxiv.org/abs/1604.00366v2).

Only W itself needs this last path bound. Applying the
[bounded-path order estimate](terminal_budget_and_escape.md#few-external-neighbors-and-bounded-internal-path-length-imply-small-order)
in the actual graph with boundary T and h (if present) now
bounds |W|. Here the boundary is bounded, all W sites have
their full degrees and the comparison is below N. Equivalently,
successively peel roots of depth-first search trees on W.
There are boundedly many levels. With boundary of size r, each
remaining component supplies a passage between distinct boundary
sites of power length, by the apex comparison, bounded by the
longest path bound plus two. Each pair and price occur at most
once since a repetition gives a dyadic cycle. Thus each level
adds only boundedly many sites to the boundary.

## Completing the claim with an additional contact h

For f=1 the two-contact exclusion applies. For f=2, if all
passages have the opposite parity to the span, the bipartite
two-foot conclusion above applies. Otherwise the span is the
ordinary maximum and the only length of its parity in W with
the two feet and without h. There are at most four deficient
sites in this graph. Thus (1) bounds the maximum, giving the
order bound.

For f=3 the case of varying parity at the middle foot has been
handled by the hull estimate and the order bound. In the remaining
cases f=3 or 4, group the feet into two groups, each a singleton
or a double with every internal passage exact, using the tree
coloring above. The graph without h is bipartite. For each
double take the corresponding chain Y between its feet.
By (2) every such chain has bounded terminal length, using the
other group and possibly h as the extra sites. Its **order**
is also bounded. In the flattened series-parallel decomposition,
series arity is bounded by the length and depth by twice the
length plus one, as length drops on a series step. Every child
of a parallel node has internal sites since its length is at
least two. At most two children can have the same set of extra
contacts through their internal decorations. Indeed keep three
such children together with those decorations and extra sites.
The two end sites have at least three incidences, the extra
sites have at least three, and all other sites have full degree,
contradicting M. Thus the arities at parallel nodes are bounded
as well.

To account for W outside these chains, first suppose there is
one double chain Y and one singleton c. Any component off Y in
W attaches at one site w. It must see c, by the two-contact
exclusion with w,h. Taken with w,c and possibly h it has one
parity between w and c by bipartiteness without h. Thus it has
at most two sites by the two-foot comparison. Ordinary passages
from the double to c have bounded length since they can use
only one such component, and that at their end.

If there are two double chains, each contains all W neighbors
of its own feet and remains connected on deleting its own
feet. If they meet, a component off the union cannot have two
attachments to it. Otherwise one attachment lies exclusively
on each chain and continuing on the second to the first
intersection gives two attachments to the first. A single
attachment together with h is impossible. If the chains are
disjoint, each component off them must attach at one site
on each, again by the two-contact exclusion. All such components
use the same pair of attachment sites. Indeed the part of W
off the first chain containing the second has just one attachment
to the first, and conversely. Each such piece with these two
sites and h has at most two internal sites by the bipartite
two-foot comparison. An ordinary passage can cross between
the chains only once, so all ordinary lengths are bounded.
The order bound applies, proving the claim.

The additional site h in this result may stand for identified
hubs only **after** excluding coincident incident neighbors and
power passages between distinct hubs. Merely splitting a site
by color in a graph with mixed contacts would not justify
dyadic exclusion. All the arguments are about physical simple
paths, with parity compared to the original integer coordinates.

A separate adversarial reading checked the extra-contact and
pruning arguments, the equal-length recursion, the parity
maximum and the final order bound. No formal replay is claimed.
