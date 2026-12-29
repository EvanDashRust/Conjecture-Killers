# A finite price test on a side containing one of two defects

29 December 2026 UTC. This is a test on actual bare graphs, not on arbitrary slot assignments. Suppose a finite simple graph of minimum degree at least two with at most two bivalents avoids all dyadic cycles. One may prescribe an upper bound on its circumference before minimizing. Minimize order among these graphs, then edges. See [the direct circumference test](two_defect_circumference.md) for the minimum properties. There are exactly two bivalents.

Take any component behind two different contacts \(x,y\), with a nonempty interior on the other side. Keep all its incidences to the two contacts, but no direct \(xy\) edge. Both sides contain a bivalent away from the contacts, since a side containing neither would violate minimality by pruning the contacts. In particular the side has exactly one interior bivalent. All its other interior vertices have degree at least three. Adding the cap \(xy\) makes it 2-connected by the one-deletion test. This cap is not charged as a real edge.

If the maximum simple \(x,y\) path length on this side is at most 15, then the actual path spectrum contains at least one of
\[
                  \{2\},\quad [3,4],\quad [4,7],\quad [5,8],
                     \quad [6,15].
\]
Every number in any one returned interval is a true alternative through price. Preserving the lower bound 2 on the degree of the contacts is not assumed within the side.

## Exhaustion

Use [the profile program](priced_ear_profiles.cpp), adapted from [short_independent.cpp](short_independent.cpp). Let \(b\) be the maximum through price. Start at an actual longest \(x,y\) path, labeled \(0,\ldots,b\), with its cap only for the connectivity argument. Every partial graph has a 2-connected completion by that cap. Branch at an interior site of current degree two.

* One such site can be frozen permanently as the possible exceptional bivalent.
* A missing incidence with an old site is a chord. In a new component with at least three old contacts retain a tripod to the chosen site and two other old sites. This uses a connecting tree in the component and three contact edges.
* A new component with only two old contacts necessarily contains the actual bivalent of the side. Indeed the old graph already contains \(x,y\), so this component has precisely those two old contacts also in the full minimum. A component containing no bivalent is excluded by the same minimality test. Thus, provided the bivalent has not been frozen, we may allow **one** extra ear with at least two edges. Use a path between the two old feet through its bivalent, which exists by the fan argument in the cap completion of the new component. The program overestimates by not requiring the future frozen site to be on this extra ear.

New cycles use an ear, or two arms of the new tripod. Test all old paths between each proposed pair of feet to exclude resulting cycles of lengths four, eight and sixteen. Ignoring longer dyadics is a relaxation. Also exclude any new through path longer than \(b\). This can be done by enumerating old simple terminal paths with a compulsory jump between the two feet in either order. When the first of the two feet is visited, jump immediately to the second, because a later return to that foot would repeat it. There is such a path since the cap and the new ear are on a common cycle in the completed graph. Thus every new ear cost is at most \(b\). Check the three pair sums separately before adjoining a tripod. Connectivity after the cap persists, and all of this applies to every step.

As soon as at most one nonpole still has degree two, record the full current through spectrum. Every subsequent continuation keeps this spectrum as a subset. Similarly, stop whenever an earlier recorded spectrum is contained in the current one. It suffices to keep the inclusion-minimal recorded masks. This same argument works across the successive rows for \(b\), since the recorded prices refer to actual lengths independent of the labeling of the poles. The procedure seeks a necessary list, with no claim that an arbitrary recorded graph extends to a minimum.

## Replay

Compile `priced_ear_profiles.cpp` as C++20 with optimization and run `priced_ear_profiles 15 9`. The [output](priced_ear_profiles.txt) gives the maximum terminal length tested, node count, covered or complete stops, chord branches, paid branches, tripod branches, frozen-site branches, peak order, depth and number of current minimal masks. The lines beginning with “through” show the new masks at that maximum. The second argument checks ear masks through maximum nine by physically inserting each candidate and traversing paths and cycles independently. Storage overflow or failed comparisons abort the program.

This auxiliary test was not used to prune the separate direct circumference screen. It holds for the indicated sides of a minimum, not for arbitrary damaged pieces with many exceptional sites.
