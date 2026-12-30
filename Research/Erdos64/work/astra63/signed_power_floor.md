# Lower bounds on signed station powers

30 December 2026 UTC. A refinement of the bounded first-region application of [one-turn correction](one_turn_correction.md#3-transfer-to-a-long-first-core) and [the station test](station_price_gcd.md#1-statement). It excludes price eight and all fixed crossing prices congruent to four modulo eight at the matching count of that application. No conclusion is asserted at every price divisible by eight.

## 1. Signed powers at either end

Fix a bounded proper bare crossing of price p between x,y. Use the bounded successful first regions at both ends and the exclusion of the first unit or two-unit change. This uses [the two cuts](far_prefixes.md#3-selecting-both-ends), first retaining the old bounded options on regions disjoint from the added cut. Take the total label set after both rounds. Proper crossings and arms on different records have the required joint privacy, and the options on a single record can overlap.

A power Q in the x role means an actual arm from x of price Q, or one from y of price congruent to \(p+Q\bmod 2p\). Use the reversed definition at y. The same-role test on one option repeated has residue \(2Q\bmod 2p\). The opposite-role test on Q and R has residue \(p+Q+R\bmod 2p\). These formulas follow by using the **actual** two starts to decide whether the extra p is included. As in the station test the two options are never used on the same record.

Each role has such a power at least two. Moreover the only needed option of value two is an actual arm of price two from the named end.

Indeed the [first-inner comparison](first_bare_rung.md#3-a-unit-change-a-power-or-the-first-single-edge-to-a-label) gives the required actual power except possibly at one physical incidence to the folded apex, where the bare final edge gives two directly. For a nonbare direct slot from the first internal w to the label, prune its terminal leaves. There are \(e\in\{1,2\}\) unit leads, since the final edge is unique, and the remaining poles are distinct of degree at least two with full interior. Write A for a passage of this pruned body. The original crossing reaches w at cost one from x and \(p-1\) from y.

* At \(e=1\) add a two-edge closer through one fresh vertex. This is at most one-defect, hence gives a dyadic Q using that closer, so \(A=Q-2\). The actual x price is \(1+1+A=Q\).
* At \(e=2\), adjacent raw poles give \(A=1\), so x has price four. Otherwise add the direct closer to obtain \(A=Q-1\) for a dyadic Q. The y price is \((p-1)+2+A=p+Q\), as required.

These are bounded-order comparisons below the one-defect minimum in the growing regime. The closers are used only in comparison graphs. The y access to w uses the actual suffix of the old crossing, and the final slot has no other contact there. The case of a single incidence thus always gives signed value at least four when that slot is nonbare.

## 2. Two residual prices

Suppose \(p\equiv4\bmod8\). A signed power at least four has its double divisible by eight, and that double is itself a power of two modulo the odd part of \(2p\). If both roles give two, use the opposite test. Now \(p+4\) is divisible by eight and is four modulo the odd part. Both tests give recurrent dyadic residues.

Suppose \(p=8\). If one power is at least eight, its double works. If both are four, the sum with p is sixteen. A signed two is an actual two, say \(x,w,h\) with h a label. Use the [price-four construction](power_prefix_bounds.md#5-price-four) with eight in place of four. The first edge lies on a simple x-to-forward-pole passage, since its interior side is connected to that pole off x. Appending the old suffix gives a proper crossing of bounded price \(p'\) beginning with \(x,w\). From y follow it backwards to w and finish by wh, obtaining a true arm of price \(p'\). Use the crossing menu \(\{8,p'\}\) and repeat this y option. Its doubled price is divisible by \(\gcd(16,p'-8)\), a power of two. This last argument for an actual two works for every p a power of two.

All doubling periods here are bounded for each fixed p. The bounds on first regions and the two-round losses suffice for finitely many prices at the selected \(m/V_{74}\) count. This is a written deduction using the earlier asymptotic estimates.

The [arithmetic control](check_signed_power_floor.py) and [receipt](check_signed_power_floor.txt) check the signed substitutions, residues and actual-two case on bounded parameter ranges. They do not verify any structural or asymptotic claim.
