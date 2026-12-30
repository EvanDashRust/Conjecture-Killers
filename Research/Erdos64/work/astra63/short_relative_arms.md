# When the number of logical steps is sublinear only in the arm's own price

30 December 2026 UTC. This removes the fixed logical arm length hypothesis from [the crossing application](crossing_switch_arms.md) and [the bare tripod application](tripod_switch_arms.md) in the price-dominated range. It uses [Vivian 545 §§1–2](https://github.com/EvanDashRust/Conjecture-Killers/blob/5da85d75/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-545.md), [minimum prices on short paths](shadow_prices.md), the different-price extension of [hub entropy](macroscopic_switch_arms.md#2-the-incidence-bound-with-different-arm-prices) and the geometric [extra-contact estimate](extra_touch_crossings.md). No rate of convergence in the price domination is needed.

## 1. Statement

In either [the unit or adjustable crossing setup](crossing_switch_arms.md#1-statement) or [the marked bare tripod setup](tripod_switch_arms.md#1-results), use the same bounded crossing prices, bounded rim-distance assignment to starts, and the same private arms from the starts to \(o(M)\) actual sites of C. Replace the bound on the logical arm lengths by
\[
            \min_i p_i\longrightarrow\infty,\qquad
            \max_i\frac{\ell_i}{\min(p_i,M)}\longrightarrow0,   \tag{1}
\]
where each arm is a proper logical path of \(\ell_i\) steps, with \(p_i\) the sum of true slot maxima. Use the whole slots on that path. Then there are still only \(o(M)\) of the specified crossings or tripods near these starts. One can also allow a mixture with the old bounded-logical-length case, by taking the two counts separately.

In a given private family with several alternative projections one may use any one projection satisfying (1). This does not infer (1) merely because an alternative of higher price exists on a different logical path. The conclusion on an **already supplied** bank with labels on the opposite arc, as in [macroscopic switch arms](macroscopic_switch_arms.md), also holds under (1).

## 2. True minima are small on the clipped scale

Put \(P_i=\min(p_i,M)\). After removing \(o(M)\) indices, the minimum \(a_i\) of the indicated arm satisfies
\[
                                a_i=o(P_i)                      \tag{2}
\]
uniformly. First, the sum of positive interval excesses of these arm menus is \(O(M)\) by the even-set charge of Vivian 545 §1. Thus one can require each excess to be at most \(o(p_i)\) by (1). The signed slot inequality added along the arm gives \(a_i=o(p_i)\) as in §2 there.

We use \(\ell_i=o(M)\) to apply [the estimate on arbitrary paths](shadow_prices.md#6-short-physical-minima) at the very largest prices. On each arm, off a bounded number J of slots, the sum of maxima is \(O(M)\) by clipping. This alone would not give \(\ell_i=o(M)\) when an exceptional slot is present. Under (1) the short-path estimate gives \(a_i=o(M)\), proving (2).

When the switch bank and installation rail coincide and the destination is on a complementary arc, the following count suffices to replace the one-label part of [macroscopic switch arms](macroscopic_switch_arms.md). For any \(\epsilon>0\) remove at most \(\epsilon M\) more contacts, so each has at most k cheap scales, for a fixed k. Use the actual minima \(a_i\) as the prices in the [different-arm incidence bound](macroscopic_switch_arms.md#2-the-incidence-bound-with-different-arm-prices). For any \(D\to\infty\) through M, every remaining contact of \(P_i\le D\) has price \(o(D)\) by (2). For each one label these contacts are covered by a bounded number of coordinate intervals of length \(o(D)\): in each phase and side class split successively into eight equal intervals while the diameter exceeds \(4\max a_i/\theta\) for the indicated contacts. Every split yields a distinct cheap witness scale, so there are at most \(8^k\) leaves. This proves a count of \(o(D)\) per label. This step uses no fresh donor and is valid without any power saving between \(\ell_i\) and \(p_i\).

## 3. Interference at one crossing or tripod

Take the bounded crossing or tripod structures in the existing proof. All uses of thinning against another record's arm still hold: point arrows **from the bounded crossing or tripod** toward any other arm it meets. Its number of logical vertices is bounded, and these arms are disjoint off their labels. Crossings and tripods touching label sites were discarded. Bounded stubs are trimmed and protected as in those proofs.

A possible extra loss occurs within one record. Read the arm from its receiver toward its original start x. If it meets its own crossing or tripod internally, use the same continuation as before at the first such hit. We claim that for all but \(o(M)\) records this can lose at most \(o(p_i)\) of the old total maximum. Suppose a fixed positive fraction of \(p_i\) was lost on a linear number of records. Split each lost suffix at all its visits to its own crossing or tripod. There are boundedly many, since this part of the record has bounded order. A portion of cost \(\Omega(p_i)\) survives, with open interior off the crossing or tripod. It has a nonbare edge by (1), since every one of its bare edges would count toward \(\ell_i=o(p_i)\). For large prices it cannot be an edge of the bounded crossing or tripod. These assertions are about logical paths and whole slots.

If the indicated portion has x as one end and an internal hit as the other, extend from that hit through the old crossing or tripod to a foot on the other rim arc. If both ends are internal hits, call the cross structure a tree, with a single edge-path for a crossing. From the unique foot on the bank side order the two hits by their tree distances to that foot. Join that foot to the nearer hit along the tree and continue from the other hit down to a foot on the complementary arc. The two extensions are disjoint since the second goes to a descendant of the farther hit, and they avoid the open interior of the selected portion. In a tie the hits are in different branches, so either order works. When the original start itself is a foot, the x-end rule can be used instead. In all cases this is a proper crossing between two disjoint logical paths, containing the expensive nonbare portion.

These crossings are mutually disjoint, by the same privacy after thinning. The [nonbare two-rail estimate](two_rail_tails.md#1-statement) contradicts their positive density at diverging maximum. This proves the claim, with a slow diagonal for the relative losses. Consequently either continuation has maximum \((1+o(1))p_i\) and minimum at most \(a_i+O(1)\). Its step count still satisfies (1), and the number of **visits to the two rim paths** is bounded by the fixed stub and crossing parameters, regardless of the length of the arm interior.

## 4. The final counts

Use the original bank and reserved-record placement unchanged. At its regular positions the incident price minima therefore satisfy (2). The Section 2 count on this bank pays for repeated-label losses using clipped maxima even when the installation is made on the other arc, as in [the tripod proof](tripod_switch_arms.md#6-why-the-sparse-arms-contradict-the-bank). The two continuations can use the same first-hit prefix; in particular their true maxima differ by at most a fixed constant.

For the isolated-contact count use the [extra-contact estimate](extra_touch_crossings.md#1-a-finite-count) on one representative per label. Here are the precise replacements for its bounded-length assumption.

* Each installation arm from a label on the first rail to the second meets the first rail only a bounded number of times and otherwise misses the second rail except at its end. Its first passage before the next first-rail hit, or the end if none, has price at least the arm maximum minus a constant. These properties suffice for the order patterns, the path between two second-rail ends, the two-interval transversal and the directed conflict bound. The latter counts visits to the first rail only. The bounded number of hits suffices as well for the membership patterns in the random bin selection. The very-high first-price case needs only these counts and the clipped path bound.
* At a growing class \([D,2D)\) below M, any arm now has \(o(D)\) logical edges uniformly. Thus the s-bin cycle from that proof has \(O(s\eta D)+o(sD)\) bare cost, using bin widths at most \(\eta D\), and \(\Omega(sD)\) in summed nonbare maxima. The latter uses the entire high initial passage at a visited first-rail bin. Every slot costs at most \(2D\). Fixing \(\eta\) sufficiently small gives exactly the same uniform circumference bound by the slot margin and uneven sumsets. This proves the \(O(1+M/D)\) label count at that scale. The same argument with one representative per occupied bin-label pair proves the [bin-label estimate](donor_forest.md#3-a-direct-access-bound-at-each-price-scale), since the extra bare cost on each arm is \(o(D)\) in that test too.

The top class \(p_i\ge M\) uses the very-high estimate at threshold \(M/2\), valid by the same proof with its clipped path count. Thus isolated contacts cost \(o(M)\) in total. The greedy installation of the other contacts on the logical arc avoiding the labels uses a single simple path irrespective of the lengths of its arms. Each chosen arm supplies its clipped price by (2) of [clipped distance](clipped_logical_distance.md). This completes the proof.

The restriction \(\ell_i=o(\min(p_i,M))\) is used for both the per-arm minimum reduction and the nonbare charge. No estimate for an arm whose logical length is comparable to its maximum is claimed.
