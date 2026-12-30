# A lower circumference screen with two bivalent vertices

30 December 2026 UTC. Independent extension of the [one-defect circumference search](circumference_search.md). This uses a minimum **within a prescribed circumference range**. Its upper bound is preserved because the minimum arguments use genuine subgraphs. It does not assume that the one-defect minimum is finite, that any raw test succeeds or that a finite-order census has ruled out an unrestricted counterexample.

**Claim for the completed range.** Every nonempty finite simple graph of minimum degree at least two, at most two bivalents and circumference at most 31 has a simple cycle of length a power of two, of size at least four. No upper degree or order bound is part of the claim.

## Minimum properties

If this fails, take a graph \(H\) first minimizing order and then edge count in the stated class of counterexamples. It is connected since otherwise any component suffices.

It is 2-connected. At a cutvertex take one component of its deletion having at most one of the bivalents. Restore the cutvertex with its incident edges to this component. The only possible new low site is the restored vertex. If a leaf, delete it. Should its neighbor have been bivalent, delete that resulting leaf too. The old component was not a singleton and has a vertex of degree at least three in the original graph. In particular the remaining graph is nonempty, and a further leaf cannot arise since no other old bivalent was in the component. This contradicts minimality.

There are exactly two bivalents. With none one can remove any edge. With one, remove that bivalent vertex. Both operations keep minimum degree at least two and leave at most two bivalents. The two actual bivalents cannot be adjacent. Their other neighbors would be distinct by 2-connectivity and the exclusion of the three-vertex graph. Deleting both bivalents would then suffice. Both neighbors of either bivalent are cubic, by deleting the bivalent otherwise. Two vertices of degree above three cannot be adjacent, by edge deletion.

If a component \(A\) behind two distinct vertices \(x,y\) has nonempty interior on the other side, then **a bivalent lies inside \(A\)**. Indeed otherwise retain \(A\), the two contacts and just the edges incident to \(A\). By 2-connectivity both contacts have at least one incident edge. Remove a contact of degree one if present, and likewise the other. If both removed contacts have the same neighbor, it can become a leaf. Prune this leaf too. Every surviving site has degree at least two with at most two possible bivalents. At least one site of \(A\) survives, since a single interior site could not have had degree three. This yields a smaller counterexample. The same test applies to each component, so there are exactly two components in this case with one bivalent in each and neither contact bivalent.

## Partial construction

Use a longest cycle \(C\) of length \(c\) in \(H\). The partial graph \(G\) will always be 2-connected and contain this cycle. Every path with distinct endpoints in \(G\) and interior outside \(G\), using a fresh edge, has length at most \(\lfloor c/2\rfloor\). Indeed two disjoint first-hit links from the endpoints to \(C\), allowing trivial links, and the longer arc give an old path of length at least \(\lceil c/2\rceil\). The two choices close to a simple cycle.

At any site of current degree two, we may freeze that site as one of the bivalents or require a further incidence. An edge to an old neighbor not already joined gives a chord. A component outside \(G\) has at least two old contacts. In the case of three or more contacts, retain a tripod joining the chosen site and any other two different contacts. This is obtained by keeping a connecting tree in that component with three incident edges to the contacts and trimming to these three leaves. The three arms are positive. If only two contacts occur, the component contains an actual bivalent. Take a path between the contacts through that bivalent, called a paid ear.

The latter path exists by adding the contact edge for connectivity only. The resulting side is 2-connected, since after deleting an interior site each component must still meet at least one of the two contacts, while deleting either contact leaves a connected graph. A fan from the bivalent to the two contacts, stopped at first hits, gives the required path and uses no added edge. It is enough to add any new incidence at the chosen old site. Adding a path or such a tripod preserves 2-connectivity.

The [search](two_defect_circumference.cpp) uses two units of defect allowance. A frozen site uses one. Each paid ear creates one set of possible sites, its newly inserted internal vertices, owing one further unit. The sets are disjoint. Reject a branch when an owed set contains no site still eligible to be bivalent. When a site in an owed set is frozen, release the set, preserving the number of free units. If both actual bivalents lie in such a set, it is harmless to assign its payment to whichever is frozen first. A freezing outside all owed sets needs a free unit. Creating a paid ear also needs a free unit, since all prior paid and frozen sites are old.

A site is eligible only if its degree is still two and it neighbors neither a current high nor an already frozen bivalent. Reject adjacent frozen bivalents, adjacent highs and a frozen bivalent with a high neighbor. A current site of degree at least three next to a high or a frozen bivalent cannot gain further edges. These are necessary tests from the minimum properties.

### Initial symmetry

If \(C\) has a chord, start with one of smallest cyclic span, by rotation and reflection. All subsequent chords among the original cycle sites must have at least this span. Otherwise forbid such chords. If some exterior component has three or more contacts, put in its first tripod and use the dihedral action on its three cyclic gaps to take them in nondecreasing order. No defect placement has yet been prescribed.

These starts suffice. If there were neither chords nor an exterior component with three contacts, and \(k\) bivalents lay on \(C\), the \(c-k\) other cycle sites would need contacts from at most \(2-k\) paid components, two each. This gives \(c\le4\). The square is forbidden. At \(c=3\) there is no possible two-contact exterior since any new ear has length at most one, and the triangle alone has three bivalents.

## Arithmetic and replay

For any two old feet reject every proposed length \(l\) for which some old simple path of length \(d\) between the feet gives \(l+d>c\) or a dyadic \(l+d\). Reject a proposed edge duplicating an existing one. On a tripod each new cycle uses exactly two arms, so checking the three pair sums suffices. Given the two arm sums from the required first foot, try every positive common arm length leaving both other arms positive and check their sum. A paid ear has length at least two.

The DFS and mask optimizations are as in [the original program](circumference_search.cpp). In particular paths continue through saturated sites, which are forbidden as new ends only. A path extension need not continue once the unvisited vertices include no eligible target with a surviving length. The selected deficient site has a complete move list. Only a losing comparison of move counts can stop early. Every discarded branch is inconsistent with the hypothesized minimum. The program aborts if all demands are met, a diagnostic limit is hit or storage is exceeded. No cutoff on the eventual graph order follows from the allocation sizes.

Compile `two_defect_circumference.cpp` as optimized C++20 and run `two_defect_circumference 3 31 12`. The third argument compares masks through 12 with independent direct insertion and cycle DFS before imposing the starting symmetry. The [receipt](two_defect_circumference.txt) records, after circumference, calls, pruned nodes, chords, tripods, paid ears, fixed choices, peak order, depth, computed path rows, literal tests and completion. Ranges can be split and the rows concatenated. This is a finite computational result.

In particular every actual innermost bare opening of an ordinary body has logical circumference greater than 31. A root whose derivation contains such an opening inherits this lower bound on its **maximum** opened circumference. The larger upper bounds in the first crossing argument are separate, and this screen does not establish the unrestricted conjecture.
