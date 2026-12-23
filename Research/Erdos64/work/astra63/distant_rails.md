# Few disjoint passages between distant parts of a geodesic

All lengths count edges of simple paths and cycles. Here is an
elementary estimate with no degree cap or dyadic hypothesis.

Let P be a shortest s–t path of d edges in a finite connected simple
graph G, let b be the greatest s–t path length and put marks on z
vertices, possibly on P. Suppose every nonempty set off P with at
most two outside neighbors contains a mark. It suffices that G
is a subgraph of a 3-connected host, with every site losing an
incidence marked, and d≥2. Indeed at least one of the d+1 sites
of P survives deletion of two sites. In that application marks on
P count towards the retained mark budget but can be omitted from
the additive path-count loss.

**Separator theorem.** One can first delete vertices outside P,
marking at most 2z sites in the surviving graph in total, keeping
the same terminals and geodesic. If all sites originally losing
incidences of a host are marked, this remains true. In the resulting
graph, simultaneously for every prefix A and suffix B of P separated
by length L≥3 on P, there are at most

    10^4 (1+b/L)^4

vertex-disjoint A–B paths, counting even a path in P. In particular
there is a vertex separator of at most this order, allowed to meet
the rails A and B, by Menger. The separator can depend on the cut.
In the original graph the path count increases by at most 2z.
The same proof works with zero marks when no vertices are deleted.

## Cleaning off the geodesic

Here and below a fan to P has three paths meeting only at their
starting site, ending at different sites of P and otherwise off P.
Remove all sites off P without a fan. We use the existence of fans
in the **original graph** for the remaining sites.

For the mark count, any nonempty set U off P with ≤2 outside
neighbors is wholly removed, by the separator condition on fans.
Conversely a site off P without a fan lies in such a set by Menger
(with terminals on P allowed in the separator). Thus every
inclusion-maximal such set is removed and these cover the deletions.
To handle overlaps, first remove maximal sets off P with just one
outside neighbor. They are disjoint by submodularity of the outside
neighbor count on intersecting sets and connectivity. Each contains
a mark. Mark their outside neighbors. They are all retained at this
first step, since distinct maximal such sets cannot even be adjacent
(otherwise their union has at most one outside neighbor). This costs
at most z marks in the remainder.

No nonempty set off P in that remainder has just one outside
neighbor, as restoring every discarded piece with its attachment in
the set would give such a set originally. In the remainder the
maximal nonempty sets off P with at most two outside neighbors are
disjoint, by the same submodularity since every nonempty intersection
has boundary at least two. Each contains a mark, since otherwise
it lifts with no lost neighbors and no mark. Remove these sets
and mark all surviving neighbors, for a final count at most 2z.
No earlier one-contact piece enabled a fan from a remaining vertex
to P. Every site retained off P therefore had a fan originally.
Vertices in this second removal also could not have had such a fan.
Any disjoint path family between the rails loses at most 2z members
using the removed sites, since every such path meets a surviving
marked neighbor. One may take just the component containing P.

## Ordered rungs

Take a family in the cleaned graph, truncating each path to have
interior off both rails. Order the two rails so that a monotone
subfamily has the same tip order on both, reversing a rail if
necessary. Write the rungs of this subfamily as R₁,…,R_h.
Each costs at least L by geodesicity. Work in the *original* G.
The connected ladder formed by the rails and these disjoint rungs
is 2-connected after trimming the rail tails outside the first
and last rungs (assume h≥2).

Every cycle **meeting P at least twice** has length at most 2b.
Use the first and last P sites in path order on it and the longer
arc, with the untouched prefix and suffix of P. This is the only
circumference estimate needed.

Give both tips and all internal vertices of rung i the coordinate i.
Interpolate strictly on rail gaps, assigning 1 and h on the two
outer tails. Call the full union, tails included, the ladder.
An additional path meeting this ladder just at its two ends
has coordinate span at most

    K = ⌈2b/L⌉+4.

Indeed start at its lower end, using a partial rung to reach a
rail if needed. Follow the rails in increasing order, switching
at every rung of strictly intermediate index, dropping the last
switch if required to meet the rail of the higher end. Finish by
a partial rung if needed. When the span exceeds K this forms, with
the additional path, a cycle meeting P at least twice and using
more than 2b/L full rungs. All intermediate crossings have separate
sites, and neither end can lie on an intermediate rung. This proves
the bound. An unused edge between two ladder sites counts as an
additional path.

## A long return to one rail near each index

Call a return local at i if it joins two distinct sites on the same
rail, otherwise off both rails, and its ladder sites all have
coordinates in [i−K,i+K]. For every i with K+1<i<h−K, with at
most one exception, there is such a return of length at least L/2.
Moreover its vertices outside the ladder lie in components of G
minus the ladder incident with ladder sites in this coordinate range.

First suppose the interiors of R_i and some other rung R_j are
joined by an additional path. Then |i−j|≤K. Use that link and
the two subrungs to the first rail, or the two to the second rail.
The lengths sum to at least 2L. Both are local returns.

Otherwise the component W of G minus the two rails containing
the interior of R_i contains no internal site of any other rung.
Indeed take a first connection to a different rung interior to
obtain the previous case. At most one such isolated-rung component
can meet the intervening portion of P, since that portion is
connected. Omit it. All rail contacts of W are at coordinates
within K of i. Follow a path from the contact through W to the
first hit of R_i. This is an additional path unless the contact
is already a tip at i. Interior sites of this approach miss the
entire ladder.

There is a vertex v of R_i at distance at least ⌊L/2⌋ from both
rails. Take a first site on it at distance ⌊L/2⌋ from A and use
the distance between the rails. This site survived cleaning.
Its original fan to P must end on the rails since W misses
the middle of P. Two of the three ends lie on the same rail.
The corresponding arms give the required return. The only
ladder sites it can meet are contacts on the rails or on R_i.
Every component of G minus the ladder that it uses has such
an attachment. This also verifies the stated locality in the
first case.

## Summation

Choose an index and its return, discard all remaining indices
within 3K of it, and repeat on the eligible indices. The returns
chosen have disjoint ladder ranges. They cannot even meet the same
component off the ladder, since any two distinct ladder attachments
of such a component have coordinate difference at most K by the
additional-path bound. Consequently their interiors are disjoint.
Replace their disjoint rail intervals simultaneously on the cycle
formed by the two outermost rungs and the intervening two rails.
All replacement interiors avoid the rails and both outermost
rungs. The result is a simple cycle meeting P at least twice.
Thus at most 4b/L returns were selected. In particular

    h ≤ 2K+4 + (6K+1)4b/L ≤ 100(1+b/L)^2.

Any family of more than the square of this last bound contains
a larger monotone subfamily by Erdős–Szekeres applied to its
distinct tip orders. This proves the theorem.

The distance hypothesis is substantive. Without it the midpoint
of an isolated rung might have short routes to both rails. A plain
ladder with subdivided rungs also shows why a third exit or an
adequate charge for losses must be required.
