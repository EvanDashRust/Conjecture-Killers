# Charging legitimate passages in a private three-contact component

30 December 2026 UTC. This gives an arbitrary-path charge in a
rigid opening even for some restorations which are not slots.
It retains the two distinct exit labels. The passage through a
piece may have to use a **different** pair of contacts in the
cycle covering step.

## 1. Physical prices

Take the rigid opening of an ordinary B below the one-defect
minimum. Its longest consecutive terminal interval has width w.
The skeleton restored with its terminal marker is simple
3-connected, and the marker is reserved for connectivity only.

Take a family of connected logical interiors U, pairwise disjoint
and nonadjacent, excluding both marker ends. The external neighbors
of each U are precisely three different logical sites \(x,y,z\).
At most four logical incidences exit U. Include all its internal
and exiting slots with their genuine physical supports. For a
chosen pair \(a,b\) of its exits we take all proper passages
between them through U, omitting the third exit. Let \(p_{ab}\)
be their true maximum. There are absolute \(F\ge1,\gamma>0\)
and \(D_0\) such that whenever \(p_{ab}\ge D_0\), these genuine
prices contain a unit pair, have excess cardinality at least
\(p_{ab}/F\) and satisfy at the extrema
\[
                       p_{ab}-2d_{ab}\ge\gamma p_{ab}.
\]

Indeed fix the first and last physical edges on a maximizing
passage and delete the three outer sites. The part of the graph
inside is connected: the logical interior is connected, and
each exiting slot stays joined to its inner terminal when its
outer end is deleted. The cut loses at most eight physical edges,
as a slot has at most two incidences per pole. All other interior
degrees were full. The remaining prescribed path has maximum
\(p_{ab}-2\), since any improvement would substitute. For
\(p_{ab}\) large the two new terminals differ. Apply the
[linear ordinary bound](linear_terminal_unbounded.md#1-statement),
[fixed-damage unit step](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short)
and [damaged margin](damaged_margin.md) with bounded deficit.
Restoring the two fixed steps proves the assertion. This proof
also works with those first and last physical edges prescribed
in advance and the maximum taken subject to their use.

## 2. Compression and a weight

Contract each U to a new center, reducing parallel incidences to
one edge per neighbor. Suppose that every outer neighbor of each
U has at least two distinct other neighbors apart from U, still
distinct after the compressions. This holds in the application
below. The result is simple 3-connected provided it still has
at least four vertices. For one compression, when the center is
not deleted this follows by contracting in the graph after the
outside deletions. When it and at most one outer site are deleted,
each remaining component must contain at least two of the three
contact sites. Otherwise no contact is impossible by original
connectivity after deleting the outer site. For just one contact
the component contains another vertex by the two-other-neighbors
hypothesis. Deleting that contact and the already deleted outer
site disconnects the original graph. Two components cannot each
have two contacts. This proves the claim, and it iterates since
the components are nonadjacent.

Give the compressed graph one chosen high pair per selected U
with \(p_{xy}\ge D\) (renaming contacts per center). One of the
two center edges toward x and y has the following property:
**every traversal through the center using this edge** has true
maximum at least \(D/2\). Indeed approach a maximizing x,y
passage from z through the connected physical interior, meeting
that passage at its first interior hit. The two options continuing
to x or y have total cost at least \(p_{xy}\). If the x option
is high put the weight at x, otherwise at y. Only one high
choice needs to be designated per center.

## 3. The path bound

Let P be any simple path in the compressed graph, using no
marker. For \(D\ge2D_0\), the number of those selected centers
through which P uses its chosen high pair is
\[
                              O(1+w/D).                          \tag{1}
\]
The constants are absolute. More generally the same bound holds
for the number of distinct weighted edges on P from §2.

Use [the ten-cycle cover](path_price_cut.md#other-paths) in the
restored compressed graph. A constant fraction of the counted
edges lie on one simple circuit. If the circuit uses the marker,
open it. Otherwise take disjoint approaches from its terminal
sites (the marker ends) to different circuit sites in the
compressed graph without the marker, which is 2-connected.
Stop at first hits, using trivial approaches if needed. Use
the better arc and omit the at most two centers at approach
hits from the count. This leaves a constant fraction up to
bounded losses, all on one terminal route, now with their
possibly changed contact pairs. Each uses the weighted edge,
so §2 gives maximum at least \(D/2\).

Every such compressed route lifts, since each passage misses the
third contact and different centers have disjoint interiors and
private slots. Choose fixed lifts outside those counted passages.
All their menus in §1 are independent on this one terminal
route. For clarity when maximum prices are very different,
put \(H=\lfloor D/2\rfloor\) and pair the passages arbitrarily,
omitting one if necessary. From the first menu in each pair
retain a window of H consecutive integers containing at least
\(H/(2F)\) available values, by partitioning its range into such
windows. From the second retain any unit pair. Their actual sum
has diameter at most H, difference gcd one and excess cardinality
at least \(H/(2F)\). By
[uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test)
the number k of pairs is bounded by an absolute constant or
\(w\ge kH/(4F)-2\): once the summed excess cardinality
exceeds \(48H\), at least half the summed diameter is covered
consecutively up to endpoint rounding. This proves (1) using no
independence on a hypothetical payment at all original contact
pairs simultaneously.

## 4. Particular use with hanging arms

In a successfully folded window of
[the width-window alternative](width_exact_windows.md#2-the-cut-and-the-windows),
consider a bare bivalent x with a whole restoration containing a
logical interior vertex. Let U be its connected logical interior.
Its neighbors lie at x and in H. By 3-connectivity it has two
different neighbors in H, and by the one-defect end comparison
after folding it has at most two incidences to the folded vertex.
Hence it has exactly one incidence to each of two such labels,
and at most two to x. Retain just one restoration per base and
disjoint simultaneous supports. Each x has its two other bare
neighbors, and each real label has at least two other neighbors
after compression since it lost no multiplicity. This verifies
the extra hypothesis of §2. The windows are disjoint off H.

In particular a simple path made by inserting disjoint pairs
of these arms through distinct labels into one real route
retains the bound (1) on the number of arms of maximum at
least D. Here the maximum concerns the **terminal hanging part**
at x and the actually used label. A prefix through an unused
alternative may precede it and is not part of this charge.

At maxima between a growing lower threshold and \(T\ge w\),
say \(D\le T\), (1) is \(O(T/D)\), exactly the matching bound
used in [the sparse station calculation](direct_window_powers.md#5-pricing-a-sparse-list).
Summing the dyadic classes up to T also bounds their total prices
on any such simple path by \(O(T+w\log(2T))\). At prices above T
the constant term in (1) is genuine in this argument. A single
label receiving many high-price arms does not make a long simple
path through those arms. No unconditional summed-cap assertion
for that regime is made here.
