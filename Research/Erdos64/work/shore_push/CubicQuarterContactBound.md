# A cubic shore has strictly fewer than one contact per four spine edges

Let P be a longest simple path between two distinct fixed terminals in a finite simple dyadic-free graph H of maximum degree three. Assume every internal site of P has degree three in H and at most one component of H−P has just one distinct neighbor on P. For any one component A of H−P, let m≥1 be its number of distinct feet on P, and let b be the number of edges of P. Then

    b ≥ (4 + 1/40000)(m−1) − 4.

This applies separately to either distinct-ended shore in a cubic globally least counterexample. The one-foot condition there follows by taking P and the entire opposite shore as backbone in [the cap comparison](LongestSpineNestedEars.md). The proof works directly with the displayed path and components. It uses bounded degree at the feet, at their exterior neighbors, and at the sites that receive paths from the three-edge gaps.

## The two budgets for a link

Write the feet in order x₀,…,xₘ₋₁, choose one exterior neighbor uᵢ∈A of each, and call the physical distances between consecutive feet their widths. Every width is at least three. A path through A between consecutive feet would lengthen an interval of width one; at width two it would either lengthen it or form a square. Let Nq count gaps of width q and let T be the total length of the two terminal tails. Components A with at most two vertices have at most four feet and already satisfy the claim by b≥3(m−1). Assume |A|≥3.

If a<b<c<d are sites on P in that order and there are disjoint exterior links a→c and b→d, their combined length S is at most the sum L of the spine distances a→b and c→d. Otherwise using the first link, the reversed middle spine and the second link lengthens P. These two links and the two outer spine intervals also give a single simple cycle of length L+S. A direct chord counts as a link. Hence S≥3 requires L≥3, and S≥4 requires L≥5, since equality at four produces a square-doubled cycle of length eight.

Consider an inner site y in a three-edge source gap with offset a∈{1,2} from its left foot. Its third incidence is a chord or enters a component B≠A. A component touching two distinct inner sites of the same three-edge gap would yield a longer path across their unit edge. Two such sites in different three-edge gaps cannot share B: bracketing both sites on the left and then both on the right gives two outer budgets summing to six, whereas each must be at least five for the B-route and the A-route. Apart from at most one one-foot component, choose a route through B to another foot when needed. The different chosen B routes thus have distinct components. Chords have unit length. Regular interior A feet are full, having two P edges and an A edge. The tail vertices and spare incidences at the two terminals can receive at most T+2 of the chosen sites altogether: each ordinary tail vertex contributes one, and each terminal can contribute one beyond its allowance as tail vertex or A foot.

For a destination in a different gap of width q at offset c, the left and right bracketing tests now have budgets

    L=a+c,      R=(3−a)+(q−c).

Each budget must be at least five unless the chosen route is a chord and the two corresponding A-neighbor labels coincide. At a matched side that chord and the two spokes give S=3, so even that budget is at least three. A three-edge source gap with distinct labels has a single physical edge between them by longestness: a longer exterior path would lengthen P. Its labels cannot both occur at other indices, since two spokes at each leave room only for their common edge in A, contrary to |A|≥3. If the source is a stay (its two labels agree), the same label already has two spokes; another entire gap with both labels equal to it would give a third spoke and no internal neighbor in A. In particular a distinct target gap cannot match both labels of the source. A destination of width at most four is therefore impossible, as its budgets sum to at most seven. This argument also covers links between two three-edge sources, which consequently never discharge each other.

For q≥5 the first two possible destinations c=1,2 have L≤4. A chord to either must match the left label. There is at most one other occurrence of that label, so the eligible source gap is unique. Two chords from its two adjacent inner sites to the adjacent destinations would form a C4. Thus at most one of c=1,2 receives a link. At most one of the last two positions receives one by the same argument. The two pairs of positions are disjoint, so the total capacity is at most q−3. Each other individual site can receive at most one link by its degree. The target-side count gives

    2N₃ ≤ T + 3 + Σ(q−3)Nq,       q≥5 in the sum.

The three includes both spare terminal incidences and the one exceptional component. This inequality already implies the four-edge bound. For q=5, every eligible link has exactly one matched side and budget exactly three on that side (the other budget is at least five). At most one link from a given source can use a specified matched side of this target, either by the adjacent-sites argument or directly from a+c=3 and its reflected version.

## What would make the bound nearly tight

Put X=b−4(m−1)+4. The span identity and the last count give X≥1 and

    T + Σ(q−5)Nq ≤ 2X,       q≥5.

In particular U=T+Σ(qNq : q≥6)≤12X. Call a three-edge gap productive if both its inner sites supply links to gaps of width five. At most M≤U+3≤15X gaps of width three fail this condition. Tails, terminal spares, larger gaps and the one exceptional component account for every failure.

A productive gap must be a stay. Otherwise at most one end has a repeated label. Matching that end determines a single target gap and that gap can take at most one link from that side. For a stay, the two occurrences exhaust the exterior label's possible spokes. Its left match therefore leads to the immediately following width-five gap, and its right match to the immediately preceding one. Both neighbors of every productive gap have width five. Write r=N₃−M for the number of productive gaps (take M to be the actual number of failures). Then r≤N₅ and N₅−r≤X+M by the span identity.

A five-edge gap with productive gaps on both sides joins two distinct exterior leaves. Their distance inside A is at most three by longestness across the five edges. It cannot be one since |A|≥3. If it is three, use the outer spine feet of the two three-edge stays. Their spine distance is 3+5+3=11, while the tree-side route has three interior edges and two spokes. These give a physical C16. Thus the leaves have distance two and share their unique neighbor. A consecutive chain of these five-edge links must share the very same neighbor throughout. Cubic degree bounds the number of leaves in any chain by three. Every productive gap uses a different leaf. The chains lie in a linear order and have at most two links per three productive gaps. Since at most 2(N₅−r) five-edge gaps lack two productive neighbors, counting the others yields N₅≤6(N₅−r)≤96X and N₃≤N₅+M≤111X. The total width W of the tails and all gaps of width other than four is consequently at most 825X.

## The remaining four-edge gaps

Across a four-edge gap, distinct exterior labels must be adjacent by an edge. A two-edge exterior path makes C8 with the spokes and spine, and a longer one lengthens P. Suppose a label u occurs twice. It is a leaf of A, and its one neighbor v has at least two neighbors in A since |A|≥3, leaving room for at most one spine contact at v. If both u occurrences were interior with width four on both sides, each of the neighboring temporal positions other than the u occurrences would have label v. Even when the two occurrences are consecutive there are at least two distinct such positions. This is impossible. Each repeated label therefore occurs at an endpoint or next to a non-four gap. The total number of contact sites whose labels repeat is at most 4W+4.

Discard four-edge gaps incident to these sites, at most 8W+8 gaps. For every surviving four-edge gap take its middle site. Its two other inner sites are adjacent to it on P. They cannot be targets of an extra chord, nor of a route in a different component by longestness. A route to an inner site of a different surviving four-edge gap is also impossible: both bracketing tests need budgets at least five since the labels are unique, and the two budgets sum to eight. In particular two chosen middle sites cannot share a component B. Each chosen site therefore requires a separate incidence in a tail, non-four gap or discarded four-edge gap, allowing also the two terminals and the one-foot component as before. This bounds the number of surviving gaps by W+4(8W+8)+3=33W+35. The total number of gaps is at most 42W+43≤40000X, giving the stated bound.

**Finite check.** `python work/shore_push/cubic_contact_capacity.py` enumerates the local matched-side placements with the physical C4 and budget restrictions. For q from 3 through 12 the verified upper bounds are `0, 0, 2, 3, 4, 5, 6, 7, 8, 9`. The finite check concerns those necessary local conditions. The all-width inequality and strict improvement are written arguments; there is no Lean kernel replay for them.
