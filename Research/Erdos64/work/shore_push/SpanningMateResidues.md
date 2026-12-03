# Residues from a spanning pair of physical rails

Let B be the exact bipartite (3,3) six-port shore of `SixPortNonrigidity.md`.
Orient two disjoint paths P,Q from the X mate ends to the Y mate ends, and
suppose these paths cover V(B). The two actual mates join their starts and
their ends. Denote a cross-rung by (i,j), the positions of its ends on P,Q,
each measured from zero. Every unused edge has private ends by the degree
conditions, including at the four mate ends. The two spare sites have no
unused edge. The term chord below is relative to either physical rail.

**If every unused edge is a cross-rung, either B has a dyadic cycle or
the genuine two-mate total lengths realize both even residues modulo four,
except possibly when B is the six-cycle or the three-arm length-three
theta.** The exceptional graphs themselves acquire a C4 or C8 with the
two mates (see `PlanarSix.md`). Under leastness they are excluded.

For an inversion (i,j),(k,l), where i<k and j>l, take the P prefix to i,
the rung to j and the Q suffix; use the Q prefix to l, the rung to k and
the P suffix for the second path. These paths are vertex-disjoint, have
the four required ends, and remove k-i+j-l-2 from the old total. Thus if
all totals agree modulo four, (j-i)-(l-k) is 2 modulo four. Color the
rungs by the high bit of (j-i) modulo four. Two inverting rungs have
different colors. Draw the Hamiltonian circle consisting of P,Q and the
two real mates. The endpoints of two rungs alternate on this circle
precisely when they invert. Draw one color as chords in each of its two
disks. This embeds the augmented graph on the sphere, hence B is planar.
Apply `PlanarSix.md`. Every total is even since both individual paths
join opposite bipartition classes.

**Constraint for a mixed system.** Suppose all totals agree modulo four.
Any same-rail chord skips a segment of length 1 modulo four by the
direct shortcut. It strictly encloses at most two rung ends. In fact for
two enclosed rungs (i,j),(k,l), i<k, an inversion already gives opposite
colors as above. In the other order j<l, shortcut the containing chord
on P and reroute the Q interval [j,l] along both rungs and the abandoned
P interval [i,k]. Relative to the shortcut system this changes the total
by 2+k-i-(l-j). Equal residues force (l-k)-(j-i)=2 modulo four, again
opposite colors. Three enclosed rung ends cannot be pairwise oppositely
colored. Interchanging the rails gives the corresponding bottom bound.

These arguments require a spanning solution for the planarity conclusion.
The inversion and enclosing-chord constraints themselves hold with any
unoccupied vertices. A cycle with length divisible by four still needs
an additional exact length argument to meet a power of two.
