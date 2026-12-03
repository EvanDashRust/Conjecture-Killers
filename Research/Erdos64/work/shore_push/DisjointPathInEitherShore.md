# A terminal path disjoint from a cycle on either side of a physical seam

Let H be any finite connected simple graph with distinct designated
sites s,t of degree at least two and every other vertex of degree at
least three, with no upper degree bound. Either H contains a simple
cycle of length 4, 8 or 16, or it has an s–t path vertex-disjoint from
a simple cycle. This applies separately to both actual shores of the
two-edge cut in the question. It does not require a least graph.

Assume H avoids those lengths. If a component U outside a single cut
vertex contains neither terminal and the retained vertices contain an
s–t path, U must have a cycle: a leaf of a tree there has at most one
further neighbor, and a singleton cannot have degree three. So take
any such cycle with the retained path. In the remaining case every
cut vertex splits s,t into exactly two components and neither is a
terminal. In fact if a terminal is the cut vertex, any component on
the other side from the opposite terminal is an unmarked U as above.
If s,t are in distinct components, any third component is such a U.
The block-cut tree is consequently a chain from s to t with no side
branches. At least one block K is nontrivial, since H has minimum
degree two. For that block let a,b be its two distinct required entry
and exit sites (use s,t where appropriate). All other sites of K
have their full H degree at least three, and d_K(a),d_K(b)>=2.
An a–b path and disjoint cycle in K extend to H by following the
chain outside K. The case of 2-connected H simply takes K=H.

If a,b are adjacent, K−{a,b} contains a cycle. Otherwise a component
of that nonempty remainder is a tree: a singleton cannot have degree
three, and two distinct leaves need both a,b as neighbors, making a
square. Use the single edge ab as the terminal path. The same tree
argument applies to any nonempty unmarked component all of whose
outside neighbors lie in a set of at most two sites.

Suppose a,b are nonadjacent. If K+ab is not 3-connected, let W be a
separating vertex pair (K itself is 2-connected and has at least four
sites). Some component U outside W avoids a,b, since any surviving
terminals are joined in K+ab. It is an actual component on deleting W
from K. It has a cycle by the preceding leaf argument. K−U is
connected: each component of K−W has neighbors in both sites of W
by 2-connectivity, and at least one other such component survives.
Choose an a–b path in K−U. Finally, in the 3-connected case apply
`RopeSquareAudit.md` to the physical deletion of edge ab in K+ab.
This finishes the proof, including high-degree entry sites and adjacent
terminals. The general case depends on the cited Costalonga–Reid–Wu
classification and the archived checked five-bag enumeration.

When both actual terminals on a side are identified to a single old
vertex, this two-distinct-terminal theorem is inapplicable: a winding
cycle then consists of an excursion from the shared vertex across both
seam edges and a terminal path on the other side. No positive-length
simple path between the shared site and itself is being asserted.

In a 3-connected capped block K+ab the disjoint pair can be chosen
with its unused cycle induced and K−Z connected by the maximizing
argument in `UnrestrictedPeripheralSpectrum.md`, even for high entry
degrees. In a block with a separating pair or in a pendant branch the
disjoint pair alone need not supply independent links into its path.
