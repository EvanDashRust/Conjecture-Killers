# Valuation at many real ports via a virtual apex

30 December 2026 UTC. A written structural lemma for nonconstant-price [dense color activation](dense_color.md). This argument selects a *power arm*, and by itself does not guarantee a unit pair ending at that same actual label.

## Setting

Let B be a finite simple 2-connected graph with a set R of at least three distinct real ports. For every unordered pair \(r,s\in R\), consider all its simple paths in B and their integer lengths. A path here may pass through additional ports. At least one pair varies. Indeed, given three distinct ports, a path between any two through the third exists by a two-fan. If all pairs were exact then each of the three positive lengths would be the sum of the other two.

Let q be the largest power of two dividing every same-pair difference simultaneously. Choose a pair and a positive difference a on it having \(2^{\nu_2(a)}=q\). Suppose \(q\ge8\).

At bivalent vertices of B outside R require actual private decorations to one common vertex z outside B. A decoration can be a direct edge, or one of the hanging parts of [the pendant test](pendant_unit.md) after a successful one-joint fold. It carries a power arm, allowing one and two. Require the whole decorated graph to be simple and dyadic-free and have order strictly below the one-defect minimum N. These are the [decorated-slot assumptions](nonbare_path.md), including the provision for one apex incidence. A successful common fold to z is sufficient for the following existence conclusion, because any one arm to z unfolds to one actual label. Its physical use must still satisfy the indicated hypothesis on that label.

**Conclusion.** For *every* prescribed pair of distinct real ports there is a passage with a private power arm to z of length \(c\ge q/2\), hence \(q\mid2c\). This applies in particular to the pair selected for a. The arm starts at a passage site, possibly a pole, and otherwise misses the passage. Only one test is made at a time.

## A weighted torso

Form a graph with a new auxiliary vertex o adjacent to all R, distinct from the decoration vertex z. The o edges are virtual. The graph is simple and 2-connected. Removing o still leaves a 2-connected graph.

Suppress a separation pair x,y by retaining the component containing o, the two poles and all edges there, providing one link xy for all other sides. If an actual link xy already existed include its expansion in this same compressed link. No separation pair contains o because the graph without o is 2-connected. Each discarded side outside its poles is free of R, since a port is adjacent to o. Every step preserves simplicity and 2-connectivity both in the graph and after omitting o. Indeed connectivity after one deletion is preserved by projecting excursions into the removed sides to xy, or ignoring them at a single surviving pole. In the graph without o there are still at least three vertices, namely R. Every compressed link represents an actual two-pole network, 2-connected on adding the pole edge, or just a single edge. For the one-deletion test in the network, use the connectivity of B after that deletion and project every outside excursion to the cap. Distinct link interiors stay disjoint and every interior site has its full B star in the network. The only edges incident to o remain the original virtual ones.

Each step strictly decreases the order and the final graph J has at least four sites. It is simple and 3-connected. All links e of \(J-o\) represent such slots. Prescribe an arbitrary actual passage for each and write \(w(e)\) for its length. In fact the passage prices of each slot are all congruent modulo q. Given any two ports, in B link them disjointly to the two poles of this slot by 2-connectivity, allowing trivial approaches. These links miss its open interior, since the poles are occupied and no real port lies inside. Substituting any passage gives the congruence. This also shows that *any* slot power arm meeting its own passage just at its base, supported in that slot and the decorations of its internal bivalents, suffices for every port pair.

Write \(P_{rs}\) for the common residue of the r,s lengths in B modulo q, and \(P_{rr}=0\). The two-fan argument through a third port gives
\[
                   P_{rs}=P_{rt}+P_{ts}
                  \qquad(r,s,t\text{ distinct}).
\]
Thus \(2P_{rs}=0\) by combining two orders of this equality. Fix \(r_0\in R\), and give each virtual link or weight \(-P_{r_0r}\). Every cycle through o then has total weight zero modulo q.

Every cycle C in \(J-o\) also has weight zero modulo q. Take three disjoint approaches from o, apart from o itself, to three different sites of C, meeting C just at their ends. These exist by 3-connectivity. Comparing both arcs between each pair of ends using their same two approaches shows that twice the weight of each of the three successive gaps equals the total weight of C. Summing proves the assertion. For a real link e take two internally disjoint alternatives between its ends after deleting e, by 3-connectivity. The three cycles of this theta have weight zero, giving
\[
                          2w(e)=0\pmod q .
\]
In particular each real passage has length at least \(q/2\), hence at least four. The virtual edges have been used only for comparability of residues.

## Marks on a real cycle

Assume the required conclusion fails. By the extension argument at the slots, each power arm to z in any real slot, off one of that slot's passages, has length at most \(q/4\). All its internal bivalents have decorations because the slot is free of R inside. For \(q\ge16\) apply [the armed slot theorem](armed_slots.md) with \(L=q/4\), and for \(q=8\) use [its small numerical variant](nonbare_path.md#what-a-varying-slot-must-offer). The one-incidence provision and the use of off-route power bounds suffice as there. In both cases each slot is exact. By the [exact passage excess](nonbare_path.md#exact-passages) there is a route with private power arms to z at strictly more than half its length many **internal** positions, since its length is at least four. The marks used are of length at most \(q/4\) by the standing assumption.

Take any cycle of \(J-o\), available by 2-connectivity. Expand each link on it by this route. This yields a genuine physical cycle of length \(n\ge3q/2\) with more than \(n/2\) distinct marks, disjoint off z. This contradicts the [cyclic placement bound](armed_slots.md#two-placement-bounds). Indeed in cyclic coordinates each mark at i with power cost b gives placements \(i+b,i-b+q\) modulo n. Equal signs at distinct sites would close a dyadic at twice the larger power on the short arc of length the cost difference. Opposite signs would close at q using the arc of length q minus the two costs, strictly between zero and n. The two placements of a single site are distinct as well. The required large power therefore exists.

## Smaller or fewer ports

With just two ports and a varying menu of step valuation q, use [the varying-slot rule](nonbare_path.md#what-a-varying-slot-must-offer) directly when there is an internal bivalent. If the menu has no step of one or two, there are at least three internal bivalents by [the fixed two-spare test](fixed_two_spare_step.md). Exact two-port menus do not come under this argument.

For any number of ports and \(q\le8\) one noncore bivalent carrying a successful two-lead pendant already suffices. Use a passage through that vertex, possible for any prescribed pair by 2-connectivity. Its power is at least four, and the same true arm has a unit pair. If \(q\ge8\), the structural proof above also works without such a two-lead site, but it may obtain its arm through a fixed prefix to a direct edge or other label. A projection requiring a unit at that same endpoint must justify this separately.
