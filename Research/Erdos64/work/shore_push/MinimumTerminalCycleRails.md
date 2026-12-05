# Matching detours on a shortest cycle through the terminals

Let H be a finite simple 2-connected square-free graph with terminals s,t at distance d≥2. Take a minimum-length simple cycle through s and t, which exists by 2-connectivity. Its two internally disjoint arcs, oriented from s to t, are the rails P,Q. Write c=|P|+|Q| and b for the length of a longest simple s–t path in H. A private matching is any collection of mutually internally disjoint paths joining distinct interior sites of one rail to distinct interior sites of the other, whose interiors avoid both rails. No assumption requires either rail to achieve the distance d.

Use the independent permutation blocks, boundary gaps and private gap passages of [MixedGeodesicGaps.md](MixedGeodesicGaps.md). Its two-route accounting, including the linear block excess, holds on this choice of rails with baseline **c** in place of **2d**. In particular:

* If all nonunit boundary gaps have a private passage of length ≥2g+1, a dyadic-free H cannot have b≤2d when at least one rung is selected.
* In the least generalized narrow 2-connected case, choose any private within-gap same-side matchings by complete modules as in MixedGeodesicGaps. For m≥1 crossing rungs and L total unmatched *interior boundary-gap sites* (across both rails) one has

      m + 13(c−2d) ≤ 14(L+1).

This removes the separate existence assumption of two internally disjoint geodesics. The matching and gap-completeness conditions, and the exceptional non-2-connected generalized narrow case, remain.

## Inversions on a minimum-perimeter cycle

For an inverted pair of rungs whose physical positions are u<v on P, U>V on Q, the two rungs plus the four *outer* rail pieces form a simple terminal cycle: traverse the P prefix, the u–U rung, and the Q suffix from s to t; return by the P suffix, the v–V rung and the Q prefix. Minimality of c gives

    λ_u+λ_v ≥ (v−u)+(U−V).

Hence the P detour through both rungs and Q[V,U] gains at least 2(U−V) over P[u,v]. Two descending runs with overlapping lower spans admit the same four-rung splice as [ArbitraryMatchedGeodesicDetour.md](ArbitraryMatchedGeodesicDetour.md): add the inversion inequality once for each run. The lower bound for its bonus is twice the union's physical Q-width. These arguments are symmetric in the two rails. They prove the W+3 bonus for a large indecomposable block and the exact small-block estimates without assigning a common physical distance coordinate.

## The linear 8W/7 block margin

A common coordinate with ordered intervals in place of individual vertices recovers the additional offset estimate of [PartialGeodesicMatching.md](PartialGeodesicMatching.md).

Split each nonterminal vertex x into x_in,x_out with an arc of capacity one and cost zero from its input to its output. Do not split the terminals. For each physical edge add both directed travel arcs, from output to input, of capacity three and unit cost. Sending one unit along each oriented rail is a minimum-cost integral flow of value two. Any cheaper integral flow decomposes, after discarding directed cycles, into two internally vertex-disjoint s–t paths of smaller total length, forming a shorter simple terminal cycle. The paths cannot coincide in a direct terminal edge since d≥2.

The residual network has no directed cycle of negative cost, since augmentation by one on such a cycle would produce a cheaper integral flow. Add a zero-cost source to every node and take shortest distances h. A forward unused-capacity arc of cost w satisfies h(head)≤h(tail)+w. On a used travel arc the reverse residual arc of cost −1 is available as well, so along a rail h(y_in)=h(x_out)+1 on each oriented edge xy. At a used nonterminal the reverse of the saturated zero-cost internal arc gives h(x_in)≤h(x_out). Thus the closed intervals [h(x_in),h(x_out)] for successive rail sites are strictly ordered, with a unit gap on each physical step.

A private rung between x and y can be traversed in the residual network from x_out to y_in and from y_out to x_in, since none of its internal sites was used by the initial flow. These two inequalities say that the distance between the two closed potential intervals is at most its length λ. Since each matched site occurs only once, choose an anchor in each of the two intervals attaining their mutual distance. There is no conflict between these choices for different rungs. Anchor separation along a rail dominates physical separation, and each physical rung is at least the absolute difference of its two anchors.

For an upper descending run let J be the closed interval of its extreme P anchors and I the interval of its two extreme Q anchors. Let T and W be its *physical* upper and lower lengths. For its two extreme rungs the sum of their absolute anchor displacements is at least |J|+|I|+2dist(I,J), with equality when the intervals are disjoint. This follows by putting the upper ends in increasing order and their lower partners in decreasing order. The physical detour bonus is their total length plus W−T. Since |J|≥T and |I|≥W, it is at least 2W+2dist(I,J).

Now map the common anchor line monotonically onto the physical Q-coordinate, interpolating linearly through its matched anchors and continuing constantly outside the extreme anchors. This map is 1-Lipschitz since anchor differences dominate physical differences. Each I becomes its actual physical Q interval, the J intervals keep their order, and the lower bound 2W+2dist remains valid for the *mapped* intervals. Apply the offset proof of PartialGeodesicMatching: for a minimal descending-run cover, write T₀ for the sum of mapped offsets. Either parity of runs is physically compatible, giving bonus at least W_total+T₀. Collapse these offset gaps on the mapped line; at least W_total−T₀ physical Q-width remains. On the resulting minimal cover, runs of nonneighboring intervals stay in the required order on both physical rails, and the four-rung splice respects their private supports. The three-phase grouping gives bonus at least (4/3)(W_total−T₀), by exactly the overlap count in the cited proof. The maximum of the two bounds is at least 8W_total/7. Reversing the roles of the rails gives the matching estimate with the other physical width.

## Gaps and the distance comparison

Starting one comparison path on each rail gives the same average block excess E as in MixedGeodesicGaps. The identity for the sum of the physical block spans and all gap widths is now c. Thus with r repaired gaps and q excess units in the bare gaps the average gives

    b−2d ≥ (c−2d)−1 + E+r−q/2.

When q=0 mark only nonunit gaps as repaired. At narrowness c−2d≤1. If it equaled one, E=r=0, all blocks would be unit singletons and all individual boundary gaps unit. Both rails would have the same length, contradicting odd c=2d+1. Therefore c=2d and both original rails are true geodesics. The all-distances conclusion of MixedGeodesicGaps now applies as written.

For partial within-gap matchings, each rail is shortest in the graph obtained by removing the other rail's interior: a shorter alternative there could replace that entire side in the simple terminal cycle. Hence each subsegment is geodesic in that restricted graph. The closed-group margin proof uses this shortestness only for comparisons *inside the retained same-side pieces*. Its caps use 2-connectivity and generalized order minimality of H as before; the cap length and simplicity conditions need no metric shortcut through the opposite rail. If the complete pieces and their routes are private as in the hypothesis, the clean and dirty passage bounds from MixedGeodesicGaps therefore still apply. Their accounting now gives E+C+(c−2d)≤L+1, C the number of clean groups. The block-rank and square-free singleton count m≤13E+1+C+L is unchanged. Substituting gives the stated m+13(c−2d)≤14(L+1).

With no selected repairs, let q count all interior sites of the boundary gaps. The earlier accounting gives E+(c−2d)≤q/2+1, and the singleton-square count now gives m≤13E+1+q. Thus m+13(c−2d)≤15q/2+14 without using order minimality. This estimate can be weaker when many gap sites have genuine private within-gap mates.

**Direct test outside the old hypotheses.** Run `python work/shore_push/minimum_terminal_cycle_check.py`. For each of two fixed rank-four rail geometries it tests every indecomposable permutation and all rung lengths in 1,…,4. It enumerates all simple s–t paths and all internally disjoint pairs, retaining only cases in which the given perimeter is minimum but *both* rails are strictly longer than terminal distance. On rails of lengths (9,9) with matched levels (1,2,3,4) against (4,5,6,7), 1,821 choices survive. On lengths (8,10) with levels (2,3,5,6) against (4,5,7,8), 80 survive. In each case a separate simple path enumeration in the block confirms the bonus from both entering rails. Compressed segment lengths stand for private subdivisions of that length, so the enumerated paths expand to genuine simple paths. These small checks support the block argument, not the global conjecture. The proof is written, not Lean-verified.
