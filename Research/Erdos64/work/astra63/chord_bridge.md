# Where a chordless longest cycle still needs analysis

The cubic chordless comparison in [Vivian 321](https://github.com/EvanDashRust/Conjecture-Killers/blob/374dcd2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-321.md) and [Vivian 322](https://github.com/EvanDashRust/Conjecture-Killers/blob/64f0f61/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-322.md) has an earlier obstruction. This does not settle the arbitrary-degree claim of [Erdős #64](https://www.erdosproblems.com/64).

## Literature and exact scope

[Thomassen, Chords in longest cycles, Theorem 3](https://backend.orbit.dtu.dk/ws/files/138545849/1_s2.0_S0095895617300965_main.pdf#page=5) gives a chord on **every** longest cycle in a 2-connected cubic graph. [Li and Liu, Corollary 1.6](https://arxiv.org/pdf/2406.07942#page=2) give two in the 3-connected cubic case. The [corner argument](chord_corners.md) below also gives two under just 2-connectivity in the cubic case. We do not assert priority.

For general degrees [Thomassen, 2026](https://doi.org/10.1016/j.jctb.2026.03.001) gives **some** chorded longest cycle in every 3-connected graph. Neither 3-connectivity nor that stronger quantifier about every cycle should be silently introduced in an arbitrary-degree one-defect branch.

## A selected cover at arbitrary degree

Let C be a longest cycle in any finite simple graph. Select a matching M of its chords. Cover every other rim site exactly once with the following objects, private off C.

* A path of length at least three between two of the sites, meeting C just there.
* A connected exterior region with one chosen edge to each of at least three of the sites. All the chosen attachments use these exact edges. Different exterior regions and the interiors of the first type of path are pairwise disjoint.

**Then \(|M|\ge2\).** In particular a chordless longest cycle admits no such cover. A single exterior component may provide an entire region for an arbitrarily large group. It can alternatively supply several objects if they have the required physical disjointness. Having just two sites connected by a single two-edge passage does not suffice for the first type.

To prove the assertion keep just C, M and the chosen objects. In [the corner proof](chord_corners.md) a region supplies a tree to any three of its chosen sites, or one actual path to any pair, as requested. No two sites of a single region can be consecutive along C, since an exterior path would extend it. The paths of the first type serve exactly as the two-tip edges, with the required strict length inequality already given. Each rim vertex now has exactly its two rim edges and one selected incidence. Thus both the forbidden-gap argument and the fixed-edge parity proof apply literally. The comparison graph in the matching theorem is cubic independently of interior degrees in the actual regions. For zero or one selected chord the rim-plus-chords graph has only its original Hamiltonian cycle. The three independent representative choices force at least six exposed tips, impossible with at most four adjacent positions. If there is no exterior object then all sites are matched by M and \(|M|\ge2\) directly.

Equivalently, for an assignment of one incident exterior component to every unmatched rim site it suffices that every used component receive at least three distinct sites, or two with a path of length at least three between them through that component. For two sites this is automatic if their chosen inner neighbors differ. In particular any **perfect matching using only such longer pairs** off at most one selected chord is impossible. Assign pairs to their witness components and then put all pairs assigned to a common component into one region. This last argument requires no simultaneous disjoint paths through a shared high vertex. The same observation rules out a perfect cover combining longer pairs with triples of common neighbors in the exterior component sense.

## Exactly one bivalent in a subcubic graph

Suppose the graph is 2-connected and cubic except for one vertex q of degree two, with neighbors x and y. Then **every longest cycle has a chord**, without any order hypothesis.

If q is outside the cycle and is not a whole one-vertex exterior component, use all the chords and assign the remaining rim sites to their actual components. Every two-tip component then supplies a path of length at least three. Indeed if its two attachment edges meet at one inner vertex, there can be no other vertex in that component by 2-connectivity. A singleton with two contacts can only be q. Thus the preceding selected cover gives at least two chords.

If q is a whole one-vertex component outside the cycle, x and y cannot be adjacent. A rim edge xy would be extendible, and if xy were a chord, x could not have two other rim neighbors. Suppress q. The result is simple, 2-connected and cubic, and the cycle is still longest since every competing cycle expands with no decrease of length. Of its two chords at most one can be the new edge xy.

Finally suppose q is on C. If x and y are adjacent, xy is a chord. The cycle cannot be a triangle, since a 2-connected graph on more than three vertices containing a triangle admits a longer cycle by using a path off that triangle. If x and y are nonadjacent, suppress q again. The cycle after suppression is longest **among cycles through xy**, since each of those gains exactly one on expansion. Take any third vertex on it and apply [Wu and Zhang, Corollary 1.8](https://arxiv.org/pdf/2502.10657#page=3) to the edge and that vertex. This gives a chord which remains a chord on expansion. Suppression in both uses preserves 2-connectivity since any surviving route through q can use xy instead, and when one of x,y is deleted q was just a leaf.

In particular the chordless branch does not occur at a subcubic one-defect minimum, even when the exceptional vertex is on C. At a genuine higher-degree minimum the cover test still applies where its hypotheses are met.

## A control for the representative approach

One might try to avoid using the maximality of the physical circle in the forbidden-gap argument by selecting representatives of triples that admit no closed subcollection. Call a selection closed on a subcollection if its disjoint three-site neighborhoods tile exactly the sites of those triples. On the rim-plus-disjoint-stars example of [the control](check_corner_control.py), every independent transversal has some nonempty closed subcollection, even though the graph has neither a square nor an octagon.

To test this, for each chosen site add over the binary field the indicator of its closed rim neighborhood to the indicator of its tip triple. A dependence on a set of k columns gives a tiling. The sum of the disjoint triple indicators has weight \(3k\), so the k three-site neighborhoods cannot overlap. Conversely a tiling gives a dependence. The [receipt](check_corner_control.txt) records 82 transversals with nullity one and one with nullity two. The control has a 16-cycle and the rim is not longest. It tests only the local selection idea.
