# An infinite-price component cannot have two rim colors

30 December 2026 UTC. Written application of [mixed-score ladders](mixed_score_ladders.md), [logical localization](mixed_rim_localization.md), [two-rail tails](two_rail_tails.md) and [the spaced link estimate](sharp_even_word.md#an-ordered-ladder-application).

## 1. Law and conclusion

Use [the mixed maximizing circuit](mixed_score_ladders.md#1-mixed-score-and-statement) of length \(m=\Theta(M)\) in the indicated rigid opening at fixed bounded logical degree. Pass to a subsequential local limit at uniform C sites as \(M\to\infty\). Color C by a bounded number of consecutive vertex intervals, one color per interval. Retain the colors, oriented rim, region flags and slot maxima, allowing the value infinity as the limit of divergent maxima. Include the full actual expansion as a decoration at every finite price, with orientation by its two ends. This can be done because a fixed price maximum bounds order. In a raw block any cycle has length at most twice the terminal maximum by two disjoint approaches, so the [order bound](enclosed_prices.md#2-all-roots-together) bounds its order. On a serial slot with bounded total maximum there are boundedly many blocks, all of bounded price. For compactness one can use a single point at infinity for all divergent orders.

The oriented limit lines each have a single color since there are only boundedly many breaks. Call a component mixed when it has line sites of two or more colors. This is a root-invariant event.

**Claim.** Almost surely on the mixed event, every visible slot, including every off-line slot, has finite true maximum. Further, the expected true maximum of the outgoing line edge at the root is finite, also after conditioning on a positive probability of this event.

Indeed the line-price assertion follows at once by clipping on C. For each fixed cap K, the summed capped maxima are at most \(C_0 M+JK\) with J absolute. Divide by m and take limits, then increase K. By transport no infinite price occurs on any visible line edge. The remaining assertion about off-line edges takes some work.

## 2. Finite monochromatic ladders

Fix a logical length bound L, independent of the stages. Take a matching of C-ears of at most L edges each with at least one slot of maximum \(\ge h\), for any \(h\to\infty\) with \(h\le T\), where T is the score cutoff. All have score at least h. By [the tail on two separate paths](two_rail_tails.md#1-statement), just \(o(m)\) such ears have tips of different colors. Indeed use the two color arcs as paths, testing each pair separately. Omit these ears.

Apply [the ladder theorem](mixed_score_ladders.md) to the rest. The rails of its \(o(m)\) ladders are disjoint C intervals. Cut any ladder at color boundaries of either of its rails, keeping corresponding parts together. Trim each part back to its actual rung tips, dropping singletons. This loses only a bounded additional number of rungs and cuts. After deleting \(o(m)\) of the original rungs we now have **monochromatic ladders**, including both rails of each. Let B denote the set of remaining rung tips. On any single simple circuit at most \(O_c(M/h)=o(m)\) of the remaining rungs can be traversed, by score. This does not require that they all have the same price scale.

Give each ladder the common rank coordinate increasing on both rails, interpolated strictly in each gap. The following two observations are about **bounded** logical distances, without any price bounds on the connecting paths.

1. For fixed r, all but \(o(m)\) C sites at cyclic distance at most r from B are on a ladder rail, away by any prescribed fixed number of ranks from its ends. Indeed the ends cost \(o(m)\) sites and only \(o(m)\) rung tips are in the indicated end ranks. A further \(2r+1\) ranks of margin suffice, since different tips on the same rail occupy different sites.
2. At all but \(o(m)\) such nearby sites, **every** C-ear of at most r logical edges returns to the same ladder at rank distance at most \(D_r=100(r+1)\).

For the second observation suppose a positive proportion fails, increasing the end margins in the first to \(10D_r\). Choose one offending link per source. A bounded number of these candidates can meet any fixed vertex by the degree bound and r. A bounded number of eligible sources lie in any rank interval of bounded length, since each is within r steps of a rung tip on that rail by the margin choice. The same rung of at most L edges can be touched by only a bounded number of candidates. Thus one may keep a positive proportion with disjoint links, source spacing \(10D_r\), and disjoint lists of touched rungs. These lists include rungs whose tips are hit and have at most \(r+1\) members.

For the retained indices put a conflict if the list of one deletes a rung within \(2D_r\) ranks of a different source on its ladder. The resulting graph is of bounded degeneracy as each list has only boundedly many outgoing conflicts. Thin again to positive density, then temporarily remove every rung touched by the surviving links. At a surviving source, at most \(r+1\) ranks disappear in its own \(2D_r\) neighborhood. After trimming and renumbering, the source is still internal with margin at least six, and distinct sources still have spacing at least six. A destination remaining in the same ladder is at least five ranks away, since the first \(D_r\) ranks toward it lose at most \(r+1\) rungs, allowing two rounding errors. Otherwise it is exterior. No link uses any remaining rung or meets its open interior. Use the [ordered-link bound](sharp_even_word.md#an-ordered-ladder-application) with \(o(m)\) rungs usable on one circuit and \(o(m)\) ladders. It gives only \(o(m)\) links, proving the second observation.

## 3. Passing an occupied line to every neighbor

Pass to a further local limit including B. Call a line occupied if it has a B site. These are labels on actual vertices, and all assertions below are simultaneous for every fixed r. Any site on an occupied line lies at a finite line distance from B. We claim that every finite ear on the limit line system starting at such a site ends on an occupied line of the **same color**.

For fixed r take source distance and ear length at most r. By §2 the destination is on a rail of that same ladder with probability tending to one for all such witnesses at the uniform root. In particular it has the same color. We need a further check that it sees a tip at finite line distance. For \(s\ge1\), a destination farther than s along C from B lies in a rank gap of length above s in logical edges. There are at most \(m/s\) such gaps over all ladders. A given gap can affect only \(O_r(1)\) possible source sites, since their ranks are within \(D_r+2\) of it and they are within r of a tip. The probability of a bad source at the root is at most \(O_r(1/s)\) in the limit. Let s increase to infinity, then use countability of r and transport from line sites. A property holding at the root almost surely holds at every visible line site, by the [nearest-site argument](visible_line_transfer.md#preliminaries).

Between any two line sites in this connected component there is a finite path. Split at successive line visits. Each step is along a line or is such an ear. The claim shows that if **one** line is occupied, all are occupied with that one color. This excludes any B site on a mixed component.

## 4. Capturing arbitrary divergent edges

It remains to ensure that a single divergent edge, on a mixed component, could not have been lost by our choice of matching or our cuts.

For fixed L, consider a local witness at the root consisting of a C-ear of length at most L starting there and containing an edge of price at least j. For every fixed j the event is a finite test in the compactified price marks. The probabilities in the limit decrease to the probability of a limit ear at the root of length at most L having an infinite-price edge. Here we use bounded degree so the list of possible ears of this length is finite.

Choose h increasing to infinity sufficiently slowly, \(h\le T\), that the probability of the finite witness at threshold h converges to this last probability. In each finite graph take an inclusion-maximal matching of these high ears of length at most L and carry out §2.

Retain a bit at each site recording existence of the rooted threshold-h witness. In the joint limit the bit implies a witness at every fixed j, hence one at infinity. By the equality of probabilities these events agree almost surely. A finite threshold-h witness meets a matched ear by maximality. Except at \(o(m)\) roots that matched ear was not discarded: the radius-\(2L\) neighborhoods of the discarded ears' tips together cost \(o(m)\) by bounded degree. Thus a root with the bit sees B within \(2L\) in the logical graph. This implication transfers in the decorated law. By §3 such a root cannot be on a mixed component.

The marginal law before the further selections has therefore zero probability of a mixed component with such an infinite-price witness at its root. Apply line-site transport and then increase L over the integers. By [logical localization](mixed_rim_localization.md#4-localization-and-visible-paths) every off-line edge belongs to some finite ear. Together with the original line integrability, this proves the claim.

The argument does not force all components to be mixed. Its role is to allow ordinary physical comparisons on the event with two different rim colors, including at finite distance off both designated lines.
