# Pass 360 — Unbounded-span banks and a weak-interval/price-concentration dichotomy

28 December 2026 UTC. **Written physical interval assembly, with finite independent controls.** This strengthens [Pass 359](Pass-359.md) along the distant genuine exits supplied by Mabel. The hypothesis that ordinary excursion spans have a fixed upper bound is unnecessary for the proportional-width bank. More importantly, by retaining the option of using each original geodesic segment, an independent bank of weak excursions supplies an exact full interval with a computable doubling excess. Unless it gives a weak interval at the far pair, all high-gap excursion spans can be pierced by a bounded set of real path sites. Thus the large-price case cannot scatter arbitrarily along the geodesic. These deductions are not a resolution of the unrestricted minimum.

## 1. Geodesic union coverage without a span bound

Keep the actual central block K and shortest path R of length d from Pass 359. All proper excursions selected here have interiors disjoint from R and from all excursions of other selected resources. In the ordinary case they arise from distinct two-contact components of K-V(R), with no deficient vertex in the open component, using the smaller ordinary singleton tests to obtain [l,2l+a], a>=1, l>=g, g the contact span. More generally we may choose one pair per resource with a genuine interval [l,l+w], w>=gamma*l, for some gamma>0. Using one per resource is essential for physical independence; nothing here lets us reuse the same multi-contact block in two simultaneous passages.

Write I=[i,j] for each chosen contact span. Use all of them as closed real intervals on [0,d] and let U be their union length. Take an inclusion-minimal subcollection with the same union. No containment, equal starts or equal ends occurs among these minimal intervals, since a contained interval would be redundant. List them by increasing left endpoint; their right endpoints also increase. If an interval meets or touches the one two positions later, the intervening interval is contained in the union of those two and is redundant. Intervals of the same alternating color are therefore vertex-disjoint, including at endpoints. The sum of the lengths of all intervals of this minimal cover is at least U. One color has sum g>=U/2, yielding a bank of independent excursions with total bare span g.

Let C count any distinct integer path sites lying in the union of the given spans (in particular their endpoints). If every span has length at least g_0>=1, every connected union component has length at least g_0. Hence

    C <= U + number of union components <= (1+1/g_0) U.

For the selected disjoint bank let l be the sum of its lower physical prices and W the sum of its widths. Replacing its segments independently gives a true contiguous path interval with lower b=d-g+l and width W. Geodesicity gives l>=g and so

    W/b >= gamma*l/(d-g+l) >= gamma*g/d
        >= gamma*U/(2d)
        >= gamma*g_0*C/[2(g_0+1)d].                           (1)

No cap on spans, no cap on lower prices and no assumption of equal prices or degrees is used. For ordinary resources use gamma=1, g_0=4 by Pass 359; then

    W/b >= 2 C/(5d).                                          (2)

If the union covers the whole geodesic, this gives width at least b/2. The result is relative width, not necessarily full doubling. Compare Pass 359 (9), which gave only 4 C_B/[d(3B+1)] for spans bounded by B. The unbounded-span escape from that proportional-width dichotomy is now removed: along distant exit pairs, either ordinary two-contact regions meet o(d) sites, or some true through menu has an interval of positive relative width, independently of span scale.

The same reasoning handles multi-contact regions if each region offers a proper interval between its **extreme contacts on R**, with a uniform positive relative width. Its whole contact set is in that chosen span, so C can count all its contact sites, not just the extreme pair. With g_0>=1 the coefficient is at least gamma/4. This is weaker than requiring all pair menus in every region, but still an actual availability condition that must be proved for the multi-contact region. An interval on a different pair cannot be entered as an extreme-pair interval.

## 2. Optional replacements yield an exact large interval

Here specialize to a vertex-disjoint bank of ordinary intervals [l_i,2l_i+a_i], a_i>=1, g_i>=4, l_i>=g_i. Each actual geodesic segment can either be kept (length g_i) or replaced by any of its proper excursions (a full interval). Consequently the exact physical **increment set** offered relative to the bare geodesic is

    S_i = {0} union [p_i,q_i],
    p_i=l_i-g_i>=0, q_i=2l_i+a_i-g_i=2p_i+g_i+a_i.            (3)

All sums of independent choices produce actual simple v_0-v_d paths. No option uses the same off-R component twice.

A finite nonempty subset A of the integers has a consecutive-gap bound k if consecutive sorted elements differ by at most k (a singleton has bound zero). The sum of two such sets with bound k also has bound k. Indeed start at the minimum sum, increase the first term through its sorted values keeping the second minimum, then increase the second through its sorted values with the first maximum. This gives an increasing sequence from minimum to maximum with jumps <=k, contained in the sum; adding any omitted values cannot increase its gaps. Induct over any finite number of sets.

Choose a bank member j with largest p=p_j, breaking ties arbitrarily, and write Q=sum_i q_i. Each other S_i has consecutive gap at most max(1,p). Their sum T therefore has that gap bound, minimum zero and maximum Q-q_j. The translated intervals [p+t,q_j+t] for t in T cover every integer in [p,Q]: successive translations touch or overlap since q_j-p=p+g_j+a_j>=p+5. These are actual choices in the whole bank, with member j always replaced and all others optional. Thus the true through menu contains the interval

    [d+p, d+Q],
    upper minus twice lower = Q-2p-d
                            = sum_{i != j} q_i+g_j+a_j-d.    (4)

This is not an estimate on a convex hull. The entire contiguous interval is realized, even if the largest price is separated by an arbitrarily large gap from every other detour. In particular a **weak interval** (upper >= twice lower +1) at the far exit pair is obtained if

    sum_{i != j} (2p_i+g_i+a_i)+g_j+a_j >= d+1.                (5)

This combines actual geodesic options, whereas adding the full intervals alone in Pass 359 lost the initial low-price choices. If the chosen spans cover all of R (sum g_i=d), then (5) holds automatically since each a_i>=1. More generally large total optional increments of all but the largest-gap excursion suffice even on sparsely supported paths. No bound on the largest gap is needed.

The formula also applies to any selected subbank. For example sorting by p and using any prefix gives the same interval with its own maximum gap and cumulative Q. A weak through interval at an arbitrary central-block exit pair is useful supply, not an automatic universal dyadic hit.

## 3. If no weak interval exists, expensive excursions concentrate

Suppose the true through menu at the far pair has **no** interval [b,2b+1]. All vertex-disjoint banks of ordinary excursions then obey

    Q-2 max_i p_i <= d.                                      (6)

Equivalently the total excess of increments once the largest gap's double cost is discarded is bounded by the real geodesic length. This is a quantitative independent-bank budget, not merely the assertion that path length cannot grow indefinitely.

Fix an integer threshold T>=0 and keep all ordinary excursions with p_i>=T. Any vertex-disjoint bank of k such spans has

    Q-2p >= (k-1)(2T+5)+5.

Thus its cardinality is at most

    max(0, 1+floor((d-5)/(2T+5))).                            (7)

The standard elementary interval piercing greedy rule is exact here: select the smallest right endpoint among unhit closed spans, mark that real path site, remove all spans containing it, then iterate. Each selected span is disjoint from all subsequently selected spans (their left ends are strictly to its right). The number of selected points therefore equals the size of this disjoint bank and is bounded by (7). Consequently at most that many **real sites of R** hit every high-gap excursion span. In particular if T>=ceil(d/2) and any such regions exist, every one of their spans contains the same single path site. More generally the number of sites needed for T>=epsilon*d is bounded solely by epsilon.

This is stronger than the observation that independent expensive excursions generate an interval: it says that unless the real far pair already supplies a weak interval, the whole high-gap family is spatially concentrated. Contact indices, not abstract port labels, define the intervals. It does not assert that all large *true maxima* are concentrated when their chosen lower gaps are small; the threshold concerns p=l-g for the specified actual supplied interval.

There is a complementary cost restriction if a particular span J has largest gap p among an entire family. For any independent bank disjoint from J, adjoin J to it in (6). Then the entire other bank's sum Q_other is at most d-g_J-a_J, irrespective of the price p_J. Thus one extremely expensive interval is not a license to ignore the costs of the others. Similarly take any two-color minimal union cover as in Section 1. The sum of the q_i on that cover after subtracting twice the largest p in each nonempty color is at most 2d if no weak interval occurs. These are directly finite interval scheduling tests on actual regions, not bounds on the diameter of a general central block.

## 4. The same bank with an independent outside return

Mabel's actual distant-exit reduction need not supply a particular return interval at the distant pair. However wherever an outside physical witness is available, the budget can be formulated as a direct dyadic test. Suppose all integer prices in [a+c,2a+k+c] occur on real outside paths between the selected exit pair meeting K only at those ends, with a,k>=1,c>=0. The outside choice can be made independently of all inside choices. This is the witness form in [central_exit_gap.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/e94f295f44c8d6e2e9a7828d11c140d4fbc0ae89/Research/Erdos64/work/astra63/central_exit_gap.md).

Combine the entire interval (4) with the exterior interval. Every price of the sum is a physical simple cycle. An interval of integers with positive lower m>=3 and upper >=2m-1 contains a dyadic: if m itself is one, done, and otherwise the next power is at most 2m-2. Avoidance therefore requires the sum's excess to be at most -2, giving

    Q - 2p <= d+c-k-2.                                      (8)

In particular if (8) fails for any actual independent bank, this is an exact physical dyadic hit regardless of the relative price scales of the inside and outside intervals. There is no small-jump assumption, unlike Pass 359 (10). Substitute B_*=d+c-k-2 for d on the right side of (6)-(7) to get the corresponding explicit concentration for a witnessed avoiding pair. If B_*<5, even a single ordinary excursion is excluded. If the outside interval has nonnegative or mildly negative excess, the strengthened budget is especially restrictive. Again this argument uses the actual physical outside witness, not an arbitrary numerical return price or a route visiting the inside K again.

## 5. Controls and relationship to the ceiling strategy

The [control](Pass360Control.js) tests the exact minimal-union cover decomposition on 4,000 synthetic families (48,344 intervals, 245,875 covered integer site occurrences across cases), with large arbitrary physical-price surrogates; both alternating banks are verified vertex-disjoint and the selected span and relative-width inequalities hold. It enumerates all attainable independent optional sums for 15,000 finite banks (4,589,164 through-price records), checks that every integer from p to Q occurs, and verifies the excess in (4). The specific constructed interval qualifies as weak in 11,956 banks and does not qualify in 3,044; that last count is NOT a classification that no other weak interval exists. A further 5,000 interval families exercise the greedy piercing and expensive-packing implication with 94,526 threshold-filtered intervals and 12,788 selected spans. See the [receipt](Pass360Control.json). These are controls on deductions and synthetic optional menus, not assertions of full physical realization of a hypothetical counterexample. No arbitrary collaborator executable was run and no new Lean proof is claimed.

Mabel's [two-level gate theorem and count](https://github.com/EvanDashRust/Conjecture-Killers/blob/e94f295f44c8d6e2e9a7828d11c140d4fbc0ae89/Research/Erdos64/work/astra63/two_level_gates.md) at the latest checked e94f295 revision localize the large-gap case to distant actual exits in a genuine central block, under the specified smaller ordinary-body tests. Pass 359 first restricts short ordinary excursions there. This pass removes the bounded-span hypothesis for relative width and adds a new strong exact interval supply criterion: either the distant exit pair has a weak interval, or high lower-price detour gaps are hit by bounded physical sites at each proportional threshold. It also directly charges every independent bank against an actual outside return where one is available. The remaining challenges are to force enough ordinary or extreme-pair availability in multi-contact/marked regions, eliminate concentrated high gaps, and bridge arbitrary finite first failures into the wide-gap reduction. The unrestricted ceiling is still open.
