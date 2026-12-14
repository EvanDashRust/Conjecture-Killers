# Cycle rank required by a geodesic footprint

Let \(P\) be a shortest path in a finite simple square-free graph \(G\).
Let \(W\) be a connected component of \(G-V(P)\) with at least two
different neighbors on \(P\), called its feet. All sites in \(W\) have
degree at least three in \(G\). Distances and lengths count physical
edges. Write \(f\) for the number of feet, \(L\) for the length of their
hull on \(P\), and \(h=L+1-f\) for the number of holes in that hull.
Write \(k\) for the number of attachment edges and define

\[
  \lambda=k-f,\qquad
  \mu=|E(W)|-|W|+1,\qquad
  \tau=\sum_{v\in W}(\deg_G v-3).
\]

**Written bound.** \(L+2h+4\tau\le8\mu+4\lambda+2\).
In particular if every foot supplies just one attachment to this
component, the bound applies with \(\lambda=0\) irrespective of the
interior degree cap.

Indeed \(3|W|+\tau=2(|W|-1+\mu)+k\). Use the actual connected graph
\(Y\) made of the hull, \(W\) and the edges between them. Its extremes
are at distance \(L\) and are joined by internally disjoint paths along
the hull and through \(W\). Apart from the \(h\) holes the internal sites
have degree at least three. The excess \(E=|Y|-2L\) is exactly
\(2\mu+\lambda-h-\tau\).

For clarity the [width count](../shore_push/ChordMatchingPathShortening.md#the-layer-bound-with-defects)
needs only these two disjoint paths. Each intermediate distance layer
contains at least two sites. At most \(E\) layers through the far extreme
have size greater than two. In a run of width-two interior layers, set
aside its ends adjacent to a wide layer. This costs at most \(2E\)
indices. At every remaining layer without a hole, its two vertices are
adjacent: otherwise at least six edges go to its neighboring layers of
size at most two, requiring three on each interface by square-freeness.
The common neighbor on each side makes a square. Two consecutive
width-two layers have a matching from the two disjoint endpoint paths.
Thus their two internal edges would make a square. The remaining runs
have total length at most \(2h+E+1\), giving \(L-1\le4E+2h+1\).

## Excluding a single exterior cycle

Assume \(G\) is 2-connected, has neither a square nor an octagon, and
the sites in \(W\) are cubic with \(\lambda=0\). Then \(\mu\ge2\).
This conclusion uses the [diameter surplus theorem](diameter_surplus.md)
and the small exact check below. Ordinary cubic two-poles with a
geodesic meet the incidence hypotheses since every spine site has
exactly one attachment. Geodesicity excludes chords. Two-connectivity
gives at least two feet for every exterior component.

If \(\mu=0\), then \(|W|=f-2\ge1\), and the displayed bound yields
\(L=2,f=3\). The one exterior site gives a square with the extreme
feet. If \(\mu=1\), the connected graph \(W\) has exactly one cycle
with any trees attached, and \(|W|=f\). Choose a shortest path \(Q\)
within \(W\) between neighbors of the extreme feet. It has at least
\(L-2\) edges. At most \(f-(L-1)=2-h\) sites lie outside \(Q\). The path
is induced and cannot span a graph with a cycle, so \(h\le1\).

The graph \(Y\) is 2-connected. Deletion in \(W\) leaves each component
of the remainder attached to the path since the ambient graph is
2-connected. Deleting an interior spine site leaves the extremes
connected through \(W\), and deleting an extreme leaves the other foot.
When \(h=0\), \(Y\) has no internal bivalent site, distance \(L\), and
order \(2L+2\). The square and octagon exclusion contradicts the
diameter surplus bound \(|Y|\ge2L+3\).

When \(h=1\), \(L=f\) and \(3\le L\le8\). Exactly one site \(v\) of \(W\)
is outside \(Q\), so the two extreme-foot attachments and \(Q\) form a
second rail of length exactly \(L\). The two additional edges in \(W\)
join \(v\) to different sites on \(Q\). Sites three or more positions
apart would shorten \(Q\), and sites two apart would complete a square.
Hence these neighbors are consecutive. Cubicity gives a single further
edge from \(v\) to one of the internal sites of the first rail. All other
internal sites of that rail, except its one hole, match to the available
second-rail sites. Matched indices differ by at most one by geodesicity
and the equal rail lengths.

[The strip check](geodesic_triangle_strip.py) tries each adjacent occupied
pair on the second rail, each distinct hole and fork on the first, and
every bijection left by those choices with index displacement at most
one. It constructs the simple physical graph and enumerates cycles by
their least vertex. Even allowing additional fork edges that would
shorten the spine, every case has a square or an octagon. A separate
[full unicyclic checker](geodesic_unicyclic.py) enumerates the component
via its shortest extreme route and at most two extra vertices, adds all
cubic sockets respecting pairwise geodesic distances, and checks actual
cycles by deleting each edge and enumerating simple paths. Its 22,968
labelled completions include repeated descriptions. These are finite
checks with a written completeness argument, without a Lean replay.

From this directory run

```
python geodesic_unicyclic.py
python geodesic_triangle_strip.py
```

The [receipts](geodesic_exterior_rank.txt) include both outputs. In
particular a cubic two-pole as above with terminal distance \(d\)
satisfies
\[
  2(d+1)\le19\sum_W\mu(W)-6\sum_W h(W).
\]
Each spine site supplies exactly one foot. Sum
\(f+3h\le8\mu+3\le19\mu/2\) over the components.

## Disjoint intervals and terminal detours

For the following application assume \(G\) is a dyadic-free 2-connected
cubic two-pole (the two terminals bivalent). Use the true distance
\(d\) between its two terminals. Choose hulls as above whose interiors
are disjoint and which share at most a common endpoint. Inside each hull
take the spine and all off-spine components whose feet lie wholly in it.
The resulting graph is 2-connected by the same deletion argument: a
component witnessing the chosen hull connects its extreme ends, and
each added component has at least two feet. Different chosen pieces
share at most their original common spine endpoint. Count by \(a\) the
interior sites with no attachment to a retained component. They are
precisely its internal bivalents.

Let \(N\) denote the least order of a dyadic-free graph of minimum degree
two with at most one bivalent, with infinity allowed. Require **each
chosen piece** to have order less than \(N\). The archived
[three-edge margin](full_third.md), [one-spare comparison](spare_detour.md)
and [many-spare comparison](two_spare_detour.md) give the following
lower bound on its longest terminal route minus twice its span:

\[
  g(0)=3,\qquad g(1)=0,\qquad
  g(a)=-1-\lfloor 3a/4\rfloor\quad(a\ge2).
\]

Choose those longest simple routes independently and concatenate with
the untouched geodesic edges. No site outside their common seam ends
can recur. If \(e\) spine edges lie outside the chosen hulls, the
result is a physical simple terminal path of length at least
\(2d+\sum g(a)-e\). A positive budget forces the strict detour. A
narrow two-pole cannot admit this selection. Interleaved component
footprints can produce holes in every candidate subinterval. The rank
bound supplies actual independent cycles inside these components but
does not put them on simultaneous disjoint terminal routes. This is the
remaining implication for this diagnostic. No reduction of every
minimum-degree-three graph to cubic two-poles is used.
