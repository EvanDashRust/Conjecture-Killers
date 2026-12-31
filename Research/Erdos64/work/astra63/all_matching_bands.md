# Excluding an arbitrary linear matching in the sparse two-track window

31 December 2026 UTC. Deduction from [unpriced rail counts](unpriced_rail_count.md) and [the bounded-rung case](affordable_bands.md). It closes the large bare-price possibility for **disjoint matchings** in that window. No claim is made for an unbounded number of contacts at one receiver.

## 1. Statement

Use the setting of [affordable bands §1](affordable_bands.md#1-conditions-and-statement). In particular the executed reference tracks P,Q have summed price at most \(H/8\), the number of distinct true linkage totals through H is \(o(H)\), and every simple logical path has summed true maxima \(O(H)\). Keep both tracks oriented from the first marker to the second. Then every vertex-disjoint family of rungs between P and Q has size \(o(H)\), **regardless of order, prices or resources**. A rung meets the two rails only at its ends. Intersections inside a rung with its own unused alternative are immaterial. The entire proof can use one fixed realized price per rung. No change of the reserve is made.

In fact a part independent of the bounded-rung result has only the following hypotheses. The rails and the indicated rungs are private as above with the same reference and affordable linkage count. Every path in their union has rung bill at most \(C_0 H\). Both tip lists have no ties. If the family is linear then a linear subfamily must have **uniformly bounded rung prices**. Thus the step involving unbounded prices is entirely graph theoretic.

## 2. Preliminary charges and a linear displacement

Argue by contradiction, using a linear matching but no linear bounded-price submatching. For each fixed price cutoff the corresponding count is \(o(H)\). Choose a diverging lower price cutoff slowly enough that discarding the smaller prices loses \(o(H)\).

At most \(O_{C_0}(1)\) of the indicated prices exceed \(H/64\). Indeed a monotone list in either of the two rail orders permits using all but at most one of its rungs on a single P-end path, by taking consecutive pairs in the list and detouring via Q. Hence any monotone sublist above that threshold has bounded size. The elementary increasing/decreasing subsequence bound gives the assertion. Omit those prices as well. Now the whole retained list has no monotone sublist of linear size, by the same detours and the lower price cutoff. All these tests use only actual rung bills and require no price restriction on the testing path itself.

Use [the displacement decomposition](ordinary_repeated_vines.md#2-deleting-inversions) on the remaining orders. Its pivot blocks have disjoint closed ranges on both rails and are ordered the same way globally. Each pivot of displacement d has d strict inversion partners on the other side, within its block. At most \(4d+1\) records are charged for the block. The terminal remnants form an increasing list. The pivots themselves form another increasing list. Their counts are thus \(o(H)\).

No displacement d can be \(\Omega(H)\), even along a subsequence. For such a block, traverse the pivot as one path and use the partner crossing problem for the other, exactly as in the displacement argument. The crossing joins the two ranges at the ends opposite those occupied by the pivot. With P always the X rail, apply [the cutoff count](unpriced_rail_count.md#6-a-cutoff-version) to the d partner rungs. Their X-end rung bill is at most \(C_0 H\). We get \(\Omega(H)\) different crossings of rung bill at most \(H/8\), all joining the required ends. Every one fits with the pivot and the fixed rail portions outside the block. The total price is at most \(H/8+H/64+H/8<H\), counting all the rail portions once, the pivot, and the crossing rungs. This contradicts the window bound.

## 3. Summing the other blocks

For each nonempty partner set, let \(K_i\) be the number of ordinary crossing lengths of its whole partner problem, \(Z_i\) the maximum rung bill between the P ends of that partner problem, and \(D_i\) the largest bill in rungs for the actual pivot-plus-crossing option, including the pivot. Let \(d_i\) count the partners. Then
\[
                 \sum_i Z_i\le C_0 H,\qquad
                 \sum_i D_i\le 2C_0 H .
\]
For the first use the P-end paths in succession on P. The Q hulls of the partner sets are mutually disjoint. For the second choose each local pivot-plus-crossing option at its own largest bill. The pairs concatenate along both rails, allowing the tracking paths to exchange sides. These are two actual simple paths, with all rung supports disjoint. No affordability test is required for either estimate.

Omit \(D_i>H/4\); there are only boundedly many such blocks and they cost \(o(H)\) records altogether by §2. Split the others into boundedly many batches of summed \(D_i\) at most \(H/2\). This is possible by greedy inclusion in order, since a completed nonfinal batch has sum at least \(H/4\). For each batch use straight rails elsewhere. Every choice within the batch now has total price at most \(H/8+H/2\), and the integer sumset estimate gives at least
\[
                            1+\sum_{\text{batch}}(K_i-1)
\]
distinct actual linkage prices. Thus the sum of these excesses over the remaining blocks is \(o(H)\). Their number is \(o(H)\), so \(\sum K_i=o(H)\), including the singleton menus.

If \(\sum d_i\) over the remaining blocks were linear, then for some fixed \(C_1\) those with \(Z_i\le C_1 d_i\) would still have linear total size, by the first budget inequality. But [the arbitrary-price linear count](unpriced_rail_count.md#1-statement) gives \(K_i\ge c(C_1)d_i\) there. This is impossible. We have paid every displacement charge and terminal remnant by \(o(H)\) records. The resulting contradiction proves §1.

In the rigid sparse-window application a divergent-price matching therefore fails just as the bounded matching does. In particular the argument makes no inference that a constant fraction of **any** matching can be put on one simple path. It uses the crossing **length set** and the auxiliary P-end **bill** in different comparisons.
