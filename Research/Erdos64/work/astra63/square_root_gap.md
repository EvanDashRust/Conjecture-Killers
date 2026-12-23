# A square-root gap below the longest path of either parity

Let G be a finite simple graph with no cycle of length 4,8,16,...
and of order below the [one-defect minimum](terminal_comparison.md)
N, with infinity allowed. Choose distinct s,t and either attainable
parity. Let P be a longest simple s–t path **of that parity**, with
m edges. Use

    Δ = max(1, maximum degree in G at sites of P),
    z = number of sites of degree below three in G.

Let g be the largest integer in [0,m] for which there is no s–t path
of the chosen parity with positive saving at most g from m. Then

    g = O( z + sqrt(Δ (m+1)) ).                                  (1)

The constant is absolute. In particular if z=o(m) and Δ=o(m) there
is a strictly shorter path of the same parity of length m−o(m).
No restriction is made on degrees off P or on the order relative to
m. At a minimum obstruction this includes longest even paths in the
[cubic branch after deletion](terminal_comparison.md#exact-reduction),
and the genuine defect branch subject to the stated dependence on Δ.
The proof does not give a savings menu on one route or an exact
saving of two.

The proof below uses only elementary comparisons with N, including
the forced parity prices. It does not require the computer-assisted
detour theorem. Paths, circuits and replacement costs here are
physical. In particular the four-ear exchange is used only in
orders giving one simple path.

## Reversals and four ears

Suppose on a sequence the ratio of g to the right side of (1) tends
to infinity. Then g→∞, z=o(g), Δ=o(g) and Δm=o(g²). Label P in
order. A connection is one chord or one component W off P with all
its contact edges. The feet of W are the distinct P sites incident
with it. An ear goes between two distinct feet with interior in W,
or is a chord. Its price p counts edges and its color is its saving
modulo two, namely x+y+p modulo two for feet x,y. In any substitution
saving an even integer ≤g, that integer must be zero. Negative
even savings contradict maximality in the chosen parity.

A component has at most four feet in any interval of diameter at most
g. Append one contact edge for each of the feet as leaves of a tree
in W. Color the leaves by depth plus P index modulo two. Between
same-color leaves tree distance equals index separation, by the
even-saving rule. Three same-color leaves are impossible, since
the middle leaf has positive distance to the path between the others.

Let A,B be two disjoint intervals of diameter at most g/4, A before
B. Two ears in distinct connections, of the same color, with feet
x<x' in A and y<y' in B, give the reversal saving

    (x'−x)+(y'−y)−p−p'.

Indeed go x to y by the first ear, backwards to x' on P, then by
the second ear to y'. This saving is even and at most g, so is
zero. Three ears of common color in distinct connections cannot
have both lists of feet strictly increasing. Adding the first two
equalities and subtracting the outer one would give 2p_middle=0.

Use four disjoint intervals A,B,C,D in order, each of diameter at
most g/4. Suppose there are four ears from A to C, of one color,
in strict reverse order at the two ends. Suppose also there are
two from B to D of one color, again in strict reverse order.
All six connections must be distinct. **This is impossible.**
In fact, take any two of the first list and both of the second.
Label the eight ends 1,...,8 in P order. The ears pair

    16, 25, 38, 47.

The intervening retained sections are 23,45,67, with prefix to 1
and suffix from 8. The trace is 1,6,7,4,5,2,3,8. It is simple.
The saving is the sum of the four within-interval gaps minus the
four prices. It is even, and at most g, hence zero for every
choice. Put h_i=x_i−y_i for the increasing first feet x_i and
decreasing second feet y_i of the four A–C ears. For a fixed
constant c we have

    h_j−h_i = p_i+p_j+c       (i<j).

For triples 123 and 234 this gives 2p_2=2p_3=−c. The middle
pair then gives h_3=h_2, impossible.

## Finding an interval served almost entirely from inside

Partition P into consecutive bins of at most w sites, all but
possibly the last of size w, choosing w so that

    sqrt(Δ(m+1)) = o(w),       w=o(g).

Let K be the number of bins. Then ΔK=o(w). Call a bin pair
large if there are at least 20 ears between them, in distinct
connections and with distinct feet on each side. Large pairs do
not strictly interlace in the order of bins. Indeed among 20
such ears one color occurs at least ten times. Sorting by the
first feet, the second list has no increasing triple, so a
decreasing list of length at least five exists (partition by the
longest increasing subsequence ending there). Take four. From
a strictly interlacing large pair omit these four connections
and obtain a reversed pair of one color in the same way, forbidden
by the preceding exchange.

For a bin pair that is not large, at most O(Δ) connections touch
both. A maximal such selection has at most 19 members. Any other
connection meeting both bins has either a foot among the at most
38 selected ends or could extend the selection. Use the degree
bound at those ends. Thus in each bin only O(ΔK)=o(w) sites have
any incidence to a connection reaching a different bin with which
it makes a pair that is not large, by the four-feet bound.

Put d=⌈g/(16w)⌉. Among large pairs whose bin indices differ by at
least d choose one minimizing their difference, and take as I
the interval of bins **including** both bounding bins. If there
is no such pair, take all of P as I. Write L for the number of
sites of I. We have L=Ω(g). We retain the path on I and just the
following connections:

* chords wholly in I and of span at most g/4,
* components with every internal site of degree at least three in
  G, every foot in I and hull (extreme foot separation) at most g/4.

All but o(L) sites of I are incident with a retained connection.
Here are the losses.

1. O(z+1) path sites may be ends or deficient. At most z exterior
   components have deficiencies, touching O(z(1+L/g)) sites of
   I by the four-feet bound on successive intervals.
2. Do not demand coverage at sites of the two bounding bins,
   costing at most 2w=o(L) sites. The bins themselves are kept.
3. Disregard the o(w) sites per bin just counted for pairs that
   are not large. For any other site strictly between the two
   bounding bins and any incident connection, all feet must
   remain in I by noninterlacing. A foot in a bounding bin is
   allowed. Every other bin reached differs from the site's bin
   by less than d, since even reaching a bounding bin gives a
   strictly smaller index difference than the selected pair.
   Consequently the hull is at most 2dw<g/4 eventually. With
   no bounding bins the same conclusion follows directly.

## A bounded number of different regions

Every retained connection has a nonneutral ear (price different
from span). For a chord this is immediate. A retained W has at
least two feet. A finite nonempty set of full-degree sites with
at most one outside neighbor is impossible below N, by adjoining
that neighbor and pruning it if it is a leaf. If some W site sees
two feet use price two. Otherwise replace all feet by a single
apex adjacent to their neighbors in W. The apex has degree at
least two and all W degrees are retained. A dyadic cycle is
forced below N. It opens to an ear of power price between different
feet, as equal feet would already give that cycle in G. Any power
price p≥2 equal to its span gives a forbidden cycle of length 2p.

All nonneutral ears of retained connections have odd saving. For
each sign of the saving, two with disjoint closed spans and from
different connections are impossible. Switching both would give
nonzero even saving ≤g. A disjoint family of spans of either sign
therefore uses just one connection and has size at most two by
the four-feet bound. Stab all these intervals by at most four P
sites in total, greedily taking the first right end for each sign
and repeating on intervals still missed. Each retained connection
has all its feet within g/4 of one of the sites. Since all but
o(L) sites are covered, L=O(g).

Make the stabbing sites singletons, and split the remaining
intervals further into sectors of diameter ≤g/8. The number of
sectors is bounded by an absolute constant. Any ear of a retained
connection within one sector is neutral. At most two feet of a
component can be there by the three-leaf argument without colors.
No retained connection meets just one sector.

Only O(Δ) retained connections meet three or more sectors.
Indeed fix three and choose one foot in each per connection.
Greedily keep triples disjoint in these sites, losing a factor
at most 3Δ. For each triple choose one ear per pair and thin
by the three colors, losing a factor at most eight. On any
coordinate pair the maximum chain length for strict increase in
both is at most two, by the reversal test. Record at each triple
the three chain lengths ending there. Two triples cannot have
the same record since at least two coordinate comparisons go
the same way. Hence at most eight triples survived. Summing over
the boundedly many choices and discarding costs O(Δ)=o(g) covered
sites. We may now use two groups of at most two feet each.

## Exact passages

Here are details to control the sizes and prices in the two
groups. Only path degrees are bounded. For a double group a,a'
let Y consist of the union of all passages through W between them,
using only W and the contact edges to this group. They all have
the same length, their separation, at least three by simplicity
and square exclusion. In particular the paths are geodesics.
Every edge of W between Y sites belongs to Y and so do all
contacts from a,a'. Indeed a path through W from one internal
Y site to another, otherwise off Y, or from a foot to an internal
site, can be included in a passage by the block chain from a to
a'. More explicitly the union of passages in this graph is
precisely the chain of blocks between the ends, including bridges.
Each component off the chain attaches at just one site. All
neighbors of the ends belong to it since W is connected after
removing the ends. Y with its ends removed is connected too, since
a path in W between two of its components would give an outside
link between different chain sites.

We use a simple size bound. In a connected two-terminal graph assume
that **all** simple terminal passages have the same length,
every edge is on such a passage and the length is at least
two. If k internal vertices are bivalent, then k≥1 and the
number of internal vertices is at most 3k−2. To see this, decompose
at cut vertices in series. Every cut separates the terminals,
since every edge lies on a passage. If there is no cut and the
graph is not a single edge, take two internally disjoint terminal
paths. There can be no link between their interiors otherwise
missing both paths, since the two opposite recombinations would
have sum of lengths greater than twice the common length. Thus
deleting the ends disconnects the graph. Split it in parallel
according to these components, with their end incidences. Each
child still has length at least two. In series or parallel every
child has the equal-length property by substitution.

In the resulting expression the number of parallel nodes is at
most k−1 for a graph of length at least two. For a series of
edges this is immediate. For a series with a nonedge child, sum
the bounds over children of length at least two, since their
internal bivalents survive. At a parallel node sum over at least
two such children and add one. This induction also proves k≥1.
Each internal vertex of degree at least three is an endpoint
of a parallel node. Indeed it is first made internal at a series
join and has at least two incidences on one of its sides, so tracing
that end into the expression reaches a parallel split. Hence there
are at most 2(k−1) such sites, proving the bound.

Each internal bivalent of Y needs an exit toward the other group.
It can be direct or through a component off Y with its unique
attachment. Every such component must see the other group by
the one-outside-neighbor comparison. Different bivalents use
different incidences at the opposite feet. Thus k≤2Δ and Y has
at most 6Δ sites.

If both groups are double, the two such chains Y,Z meet in W.
Indeed if disjoint, Z minus its ends is connected and contains
all neighbors in W of the opposite group. Hence Y could have
exits at only one site, giving k≤1, inconsistent with separation
at least three by the size bound. When they meet, they cover W.
A component off their union has no contact edges to the feet,
and would need two distinct attachments. At most one can be in
each chain. One in Y outside Z and another in Z outside Y would
give two attachments to Y, by continuing through Z to the first
intersection. Consequently in this case W has at most 12Δ sites.

## Removing large prices without charging their total volume

In a dyadic-free two-terminal piece of order below N with distinct incident
ends, no edge between the ends, nonempty connected interior and
all interior degrees at least three, there is a price of each
parity at distance ≤5 from zero or some power of two. For clarity,
strip any leaf ends, using their neighbors as new ends. These are
distinct, since a common sole neighbor would have another branch
with no exit. After stripping, both ends have degree at least two.
Use the [two parity comparisons](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths)
and restore the zero, one or two removed edges. The odd comparison
before restoration uses an edge or price D−1, and the even one
uses two, four, D or D+2, with D dyadic.

Use this first on W with two feet total. If one group is double
a,a' and the other a singleton b, and W extends outside Y, use
one component off Y with its contact w on Y and b as ends.
Retain only incidences from the component at those ends. It
has both prices. From either a or a' take the prefix to w in
Y of length at most 6Δ, then such a passage to b. The interiors
are disjoint. Thus in both cases **every** foot is covered by
a cross pair having a passage of the parity of its span and
of price within 6Δ+5 of zero or a power. Its price must equal
its span, since the hull is short.

These connections together cover o(g) sites. Indeed the possible
spans at most g/4 in that price list number

    O(Δ (1+log(g/Δ))) = o(g),

by merging the windows around powers ≤Δ and counting larger
powers separately. For fixed sectors and one span, at most two
distinct endpoint pairs occur among those selected. Three would
increase strictly in both coordinates, with all three colors
zero. The ears would come from distinct connections, since
in the cases being counted each has a singleton group and cannot
give two distinct pairs at the same span. This contradicts the
reversal test. Repeated physical pairs do not increase the number
of covered sites.

We have left chords and components W of size at most 12Δ. If
any cross passage has color zero, it has price equal to span at
most 12Δ+1. The feet of that pair are near a sector boundary.
Any additional foot of the same group is at distance at most
6Δ from it. Dropping all these connections loses O(Δ)=o(g)
sites. Henceforth **all** cross passages have color one.

## The residual four feet

We give an elementary classification. In it a two-foot component
is impossible, since both parities are available. For three feet
take the chain Y between the two on the same side. Any component
off it gives both parities by the preceding argument. Thus Y
contains all W. All internal bivalents of Y must directly see the
single opposite foot b. If Y has a parallel node, take a deepest
one. Its paths are internally disjoint chains of edges of equal
length ≥2. Two of their first internal vertices are bivalent in
Y and share a neighbor. They cannot both see b by square
exclusion. Thus Y is just a path and its at least two consecutive
internal vertices see b, giving opposite parities from a to b.
This is impossible. This three-foot argument works for a dyadic-free piece below
N with connected full-degree interior and an abstract boundary
with one double group and one single foot,
provided that double passages are exact with common length ≥3
and passages from each fixed double foot to the single one have
constant parity. It needs no bound on the degree of the single
foot.

Suppose now both groups are double, a,a' and b,b'. No component
can lie off Y. Such a component has one attachment w in Y, and
contacts in the opposite group. With just one opposite foot it
would give both parities. With two, its passages between b and
b' have the required common length, and its passages from w to
either have constant parity by prefixing in Y. Apply the
three-foot argument with w as the single foot.

Each internal bivalent of Y thus sees b or b' directly and
cannot see both. If there is a deepest parallel split, its child
paths have a common length h≥2. Length two gives a square.
At least one split endpoint w is in W, since a split with
ends a,a' would disconnect Y minus its ends. The internal
neighbors u,v of w on two child paths have different labels
by square exclusion. Their route through w forces the common
b–b' length to equal four. As h≥3 the next site after u on
its child path away from w is another internal bivalent.
It must see one label, but its distances along these paths
to u and v are one and three. Joining it to the site with
the other label contradicts the common length. These routes
all stay in W between the two contacts. Hence Y is a path. Each of its internal sites
sees exactly one of b,b'. Both labels occur, so somewhere
they are consecutive. Every unlike pair must be at distance
one, and two like labels at distance two make a square. Thus
there are just two internal sites. W is one edge, with each
end incident to one foot of each group. Each double group
has spacing three.

## Local agreement and conclusion

The surviving connections, chords and those single edges with
their four feet, cover all but o(g) sites of I. Label each
covered site by the opposite sector for each connection at it.

Only o(g) sites have a label different from one at the same or
an adjacent site in their own sector. Otherwise Θ(g) witnesses
use the same central sector A and two different outside sectors
B,C in cyclic order A,B,C. At each witness choose the two
connections and one ear in each from its indicated central site
to the indicated sector. Their prices are at most three. Select
four witnesses in order with the two-site windows separated by
more than 12, all chosen connections different, and contacts
in each outside sector separated by more than 12. This greedy
selection is possible since each contact neighborhood excludes
O(Δ)=o(g) witnesses, using the bounded number of feet per
connection and the degree bound on P. Each outside list is in
strict reverse order by the reversal test and the spacing.

Use respectively the ears to B,C,B,C from the four witnesses.
In cyclic order starting at A the eight ends have ear pairs

    16, 28, 35, 47.

With the retained sections 23,45,67,81 the trace is
1,6,7,4,5,3,2,8,1. Interpret the cyclic list by closing P
with a formal auxiliary return from t to s and cutting it
again after the exchange. The return is retained, since all
four omitted sections are within the sectors. The result is
a simple s–t path. The sum of the omitted lengths exceeds the
sum of the prices and is at most 3g/8 (two disjoint gaps on A).
Its saving is even by the four colors one, a contradiction.

Consider an edge configuration with a,a+3 in A and b,b+3 in B.
The price-two pairs must run in reverse order, since if increasing
their two disjoint interiors give a reversal saving 3+3−2−2=2.
Thus the pairs (a,b),(a+3,b+3) cost three. A connection at a+1
to B must be different. Let it have a passage of price p to y.
The increasing-pair equalities apply even when B precedes A.
For y<b, the comparisons with (a+3,b) and (a+3,b+3) require
p=b−y and p=b−y+2. For y>b+3, comparing with (a,b) and (a,b+3)
again gives different prices. For b<y<b+3 the comparison with
(a,b) gives p=y−b−2≤0. For y=b+3 it gives p=1 and a square
with the two-edge passage from a to b+3. For y=b the comparison
with (a+3,b+3) gives p=2. This must come from another edge
configuration, whose other opposite foot would have to be b+3
by the exclusions just made. Its price there is three instead
of one.

So a+1 is uncovered or witnesses local disagreement. This
accounts for o(g) distinct sites a,a+3, even with repetition.
The same argument applies from the other sector. Discard all
edge configurations at cost o(g) sites.

Almost every site must now have a chord, with local agreement
outside o(g) sites. For chords to one other sector strict
increase is impossible. It would force two gaps of one,
making a square. Thus their other ends are weakly decreasing.
For Θ(g) consecutive pairs x,x+1 in some sector A both have
chords into the same B, fixing B by the bounded sector count.
Choose one chord per site consistently. Write y,y' for their
targets. They are distinct by color one and y>y'. A gap one
would give a square, so y−1 lies strictly between. Any chord
from y−1 to A must hit x or x+1 by weak order. Color one
rules out x and a square rules out x+1. Hence y−1 is uncovered
or disagrees locally with y. The values y are distinct for
different such pairs since after each first site the list
strictly drops. This contradicts the o(g) exceptions. It proves
(1).

The proof controls the gap at a parity maximum. The replacement
need not itself be longest in a class where the argument can
be repeated. No assertion about gaps deep in the spectrum or
about general paths of prescribed length follows.


**Review.** A separate proof reading identified a point where
one end of a parallel split could be an exterior foot. The proof
here uses the internal endpoint w only. The corrected argument
passed the independent reading. No kernel verification is claimed.
