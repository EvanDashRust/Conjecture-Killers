# An elementary spread estimate using two rails and their cross contacts

Let F be a finite connected simple graph with distinct terminals
s,t. Mark a set Z of k vertices other than s,t. Assume the following
test, in which neighbors outside a set are counted as distinct
vertices in F.

    Every nonempty unmarked set U avoiding s,t has ≥3 outside
    neighbors whenever some vertex of F is neither in U nor
    adjacent to U. In addition each unmarked nonterminal has
    degree ≥3 in F.                                                (T)

In particular a set separated from the rest by at most two
contacts must contain a marked site if it avoids both terminals. Write b,d for maximum
and minimum lengths of simple s–t paths, and h=b−d. Then

    b ≤ 17h + 2k + 1.                                             (1)

For a 2-connected block F with at least three vertices,

    b + 1 ≤ 17h + 2k.                                             (2)

No girth, cycle-length prohibition, upper degree, minimum-order
comparison or computational input is used. In particular a physical
subgraph of a 3-connected graph meets (T) on marking all internal
vertices with any incidence missing, since a separation without
a marked site lifts to the ambient graph. We include the proof
for (T) itself below.

## Counting contacts without an order assumption

Let P,Q be two internally disjoint simple s–t paths with different
edge sets, of lengths l and l'. Parameterize each from s. Let
b bound the length of every simple s–t path in their ambient graph
and put T=2b−l−l'. A rung joins an interior site x of P to an
interior site y of Q and otherwise avoids both paths. Direct edges
are allowed. Then

    at most 3T sites of P are ends of rungs,                       (3)

and similarly on Q. No disjointness among the given rungs is
assumed. If a component off the rails meets tip sets X on P
and Y on Q, it gives every pair in X×Y.

Use the distinct coordinate pairs (x,y) of rungs as points.
For a point put u=x−y. Among remaining points select a pair
of points (possibly the same point) with x₁≤x₂ and y₁≥y₂,
maximizing

    w = (x₂−x₁)+(y₁−y₂) = u₂−u₁.

Delete all points with first coordinate in [x₁−w,x₂+w] and
repeat. Count at most 3w+1 different first coordinates deleted.
For each selected pair keep the two points as alternatives.
Every later selected point is strictly before both in **both**
coordinates or strictly after both in both. Indeed its horizontal
distance from either is greater than w. If the vertical order
failed, the reversal or tie would have given a larger w at
that step. Since a later pair is weakly reversed, its two
points must be on the same side of the earlier pair. Thus the
pairs of alternatives are totally ordered along both rails.

For each choice of one point from each pair, realizing rungs
can be taken with disjoint interiors. To check this for a point
of an earlier selection and one of a later selection, suppose
a common exterior component allowed both. It would allow the
crossed combination as well. At the earlier step this point
might have been deleted already, but deletion uses **only**
the first coordinate. Consequently the point with the later
first coordinate and the earlier second coordinate is present
at that step, contradicting the maximal w by a tie. Direct
edges require no interior.

Make two simple s–t paths on separate occasions. Start one
on P, the other on Q, switching rails once in each successive
pair in the total order. The paths may choose different
alternatives in a pair. A switch from P to Q contributes
p+u to the total length measured against the length of the
**final** rail, and from Q to P contributes p−u, where p is
the rung price. This follows by summing the intervening rail
distances. At a given pair take the larger u on the path
moving from P to Q and the smaller u on the other path.
The two paths have different final rails. Their summed length
is at least

    l + l' + Σ(w+2),

since each used rung has price at least one. Hence Σ(w+2)≤T.
The deletion count proves (3). Repeated sockets have not been
made into separate vertices, and no simultaneous disjointness
between these last two paths is needed.

## Induction on order

Use (1) first for a graph which is not a single nonbridge block.
In the chain of blocks between s and t, all attachments of
components off the chain are at single sites. Each off-chain
component contains a marked vertex by (T), since at least one
terminal is beyond its sole attachment. Add a mark at each
internal attachment if not already marked, charging a separate
original mark. A mark used at a junction is not also counted
as a mark inside a block. Every nonbridge block in this chain,
with its two transit sites as terminals, satisfies (T) with
the internal marks. In fact unmarked sites off the two transit
sites have kept all their incidences. Any witness violating
the first clause of (T) would still have a vertex outside
its closed neighborhood in the larger graph.

Let a be the number of nonbridge blocks. There are at most
a+1 bridges plus the number of junctions between consecutive
bridges. Each such junction is marked since its degree in the
chain is two. Apply (2) inductively in the nonbridge blocks,
which have smaller order. Both b and h sum over the chain as
all choices in different blocks concatenate independently.
The −1 for each nonbridge block pays for a bridges. The
remaining bridge charge is at most 1 plus the number of marked
junctions. This proves (1), including a chain of bridges only.
A single edge with its ends specified satisfies (1) directly.

Now F is 2-connected, of order at least three. Choose P,Q
internally disjoint and distinct between the two ends maximizing
their **joint** length l+l'. Existence is by 2-connectivity.
Write T=2b−l−l' as above.

Construct two sides. On the P side keep the rail P, chords
between its sites, and all off-rail components meeting its
interior but not the interior of Q, with all their incidences
to P. Here off-rail means off the union of the two rails.
Treat Q symmetrically. The edge st, if present, may be kept
on both sides. Components meeting neither interior need not
be kept. Mark on each side the original marks there and all
internal rail sites incident to rungs. The sides are connected
and their vertex sets intersect only at the terminals. The sum of the internal
mark counts is at most

    k + 6T

by (3). Every unmarked nonterminal in each side has **all**
its incidences in F and thus the test passes to the sides.

The maximum on the P side is exactly l by joint maximality,
since a longer route would be internally disjoint from Q and
could not duplicate a direct edge Q. Likewise for Q. Each
minimum is at least d, so the sum of the spreads in the two
sides is at most 2h−T.

For using induction both sides must be smaller. If Q has an
interior vertex then the P side is smaller. When Q is just st,
we instead have l'=1 and d=1, so h=b−1 and (2) holds directly
since b≥2. The same applies on interchanging P,Q. Thus suppose
both rails have interiors. In case T=0 there are no rungs by
(3). Each side's nonempty interior then has outside neighbors
only at s,t and the other rail has an interior vertex. By (T)
each side contains an original mark, giving k≥2.

Apply (1) on both smaller sides, using (2) when a side is
2-connected. This gives

    2b = l+l'+T ≤ 17(2h−T) + 2(k+6T) + 2 + T,
    2(b+1) ≤ 34h + 2k + 4 − 4T.

If T≥1 this implies (2), and when T=0 the two marks just
proved suffice. This completes the simultaneous induction.

This estimate is much weaker than a factor-two detour when
the latter is available. Its role is to charge physical boundary
losses without any ambient order comparison or assumed prohibition
of small cycles.
