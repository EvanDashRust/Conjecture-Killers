# A necessary small odd prime at a genuine middle departure

30 December 2026 UTC. Combines [the marked-passage sweep](fixed_dyadic_middle.md), [one correction on a cycle](one_turn_correction.md), [positive power placements](folded_residues.md#the-positive-images) and [the two signed endpoint roles](station_price_gcd.md#4-the-full-record-test-in-signed-coordinates). The three-leg gcd test was also obtained independently in Vivian [Pass 563 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/51776f52/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-563.md). The proof below uses both old ends and does not assume that all of the interior positions used by the arithmetic screen of that pass admit private arms in the original record.

## 1. Result

Use [the previous matching theorem](fixed_dyadic_middle.md#1-claim), including the price-dependent index \(J(p)=1000(p+1)\). Let p be **any fixed** positive integer and write \(p=ru\), \(r=2^{\nu_2(p)}\), u odd. The same \(o(m/V_{J(p)})\) count holds unless all of the following conditions are met.

* \(r\ge8\).
* Some odd prime divisor of u is at most \(r-2\).
* If \(r=8\), then \(3\mid u\).

In particular for every fixed price limit, on choosing a sufficiently strong ratio scale for that limit, the only remaining prices with two-part eight are \(24,72,120,\ldots\). This theorem eliminates infinitely many additional fixed prices even within each higher two-part. There is no assertion of a uniform growing cutoff at one predetermined scale.

## 2. An exact region cannot extend too far

Use a record in a round of the sweep, with a recovered whole exact region from x to an interior pole at distance l along P. Retain the original suffix. At this round the tested core and its decorations have bounded order. The actual contact incidence to the folded vertex is unfolded separately for each path in the signed station calculation. The only modulus needed now is \(2p\), since the old price is available. An integer equal to \(2r\) or \(p+r\) is congruent to arbitrarily high powers of two modulo \(2p\). Indeed it vanishes modulo \(2r\), and is a power of two modulo u.

Choose a passage through the exact region with the [one-sign assignment](paired_cap_service.md#3-descending-blocks-with-only-one-full-sign) at all internal positions. This gives power costs \(c_i\) to the apex, possibly one or two, with
\[
               i+c_i\quad (1\le i<l)
\]
all distinct as integers. The two signed prices \(c_i\pm i\) are actual options modulo \(2p\) using that passage and the old suffix. Their sum is \(2c_i\), so any \(c_i\ge r\) suffices by the short station theorem. We may require all \(c_i\le r/2\).

Assume \(r\ge8\); smaller cases are already [excluded](two_bounded_ends.md#3-fewer-surviving-fixed-prices). If \(l\ge r\), take the first \(r-1\) positive images in \([2,3r/2-1]\). There are only \(r/2-1\) holes. The \(r-1\) ordered representations of \(2r\) with both entries in this interval cannot all meet a hole. This gives the forbidden signed sum.

If \(l=r-1\), there are \(r-2\) different positive images in \([2,3r/2-2]\). With no sum \(2r\), none equals r, and reflecting every image above r about r produces an injection into \([2,r-1]\). It must be onto. The numbers 2,3,4 cannot have been reflected, since the smallest reflected image is at least \(r/2+2\). In that order they force \(c_1=c_2=c_3=1\). The first and third direct edges make a square in the successful fold with the intervening segment. This proves
\[
                                l\le r-2.                       \tag{1}
\]

## 3. Four consecutive positions when \(r=8\)

Keep also a bounded exact first region from y. For the initial selection use both cuts and losses of [two bounded ends](two_bounded_ends.md). Exactness at both ends is [the clean-offer argument](forward_triples.md#1-exactness), tested in their respective bounded regions. If a later cut hits any saved open y region, discard that record. Such regions are disjoint off the prior label set, so this costs at most one record per added site. A surviving y region cannot meet a different record's new open material: its surviving connection to its own old path, up to its boundary on that path, would violate the processed-site invariant. In more detail, its open vertices off all old paths lie in components attached to its own path. No such component can be attached to a different owner's processed site. It cannot meet a foreign old path by the original selection. Old labels are still labels. We use the two regions in separate price options on one record and need no separation within the record.

In the y region use the power at the **first internal position** of an exact passage. Its cost d is in \(\{1,2,4\}\) after the high-price test, and the x-oriented signed set includes \(p+d\pm1\). Suppose \(l\ge5\) on the x side and take its first four consecutive costs \(C=(c_1,c_2,c_3,c_4)\). For any \(i<j\le4\),
\[
                         c_i+c_j+j-i
\]
is not a power. For different groups this follows by the cycle in the fold. A possible conflict pair belongs to a single unused exact parallel alternative of length \(j-i\). This length cannot be one or two by simplicity and square exclusion. At length three both power prices in the conflict are at least two, since their paths enter the unused branch before a restoration. The displayed number is then odd and greater than one.

Here is the entire remaining list using only these pair restrictions and the absence of 16 in \(S+S\), where \(S=\{c_i\pm i:1\le i\le4\}\).

| C | \(S\cap\{3,5,6,7\}\) |
|---|---|
| 1,1,4,2 | 3,6,7 |
| 1,4,4,1 | 5,6,7 |
| 2,2,2,2 | 3,5,6 |
| 2,4,1,1 | 3,5,6 |
| 4,1,4,2 | 3,5,6,7 |
| 4,2,4,2 | 3,5,6,7 |

For d equal to one, two or four respectively, the needed numbers in S are one of \(6,8\), one of \(5,7\), or one of \(3,5\). They occur in every row. With the y choice the sum is \(p+8\), impossible. Thus \(l\le4\) when \(r=8\). [The independent enumeration](check_prefix_prime.py) and [receipt](check_prefix_prime.txt) check all 81 quadruples and the opposite-end arithmetic. The price-two options in the table are only a relaxation of what is physically possible.

## 4. Inserting this into the sweep

Repeat [the marked-passage induction](fixed_dyadic_middle.md#4-processing-the-old-sites-in-order). Two uses of the dyadic p hypothesis must be replaced.

1. At large s and growing restoration order, use [the general one-turn proof §3](one_turn_correction.md#3-transfer-to-a-long-first-core). Here the old suffix in that proof is empty, and both poles are the full old tips. Its extra geometry needs an approach from r (the chosen base there) to the open part of the maximizing path at cost at most \(2s\). The recovered network again has connected open core by construction. Its other inputs use the full stars within the chosen restoration and two other neighbors at its base, exactly as in the dyadic sweep. The high crossing for the cut, the longer approach to the fixed actual label for different cells and the original x approach for the same cell are separate tests. No star is required at an unprocessed P site in this calculation. The cell exponent used is the smaller one of the one-turn proof. It is fixed throughout the finite induction, so its power losses are still negligible.
2. In the alternate tripod test at the last separating site u (now using u for a vertex), let l be the old length to u. This is the length of its recovered exact region. In the notation of that test an odd prime obstruction has to divide \(2l,2b,2c,p-(l+b)\), so in particular l and p. Thus if p has no odd prime divisor at most \(r-2\), (1) rules it out. At \(r=8\) the bound four allows only three. The proper signed arms and the detours in the heavy test are unchanged.

Both endpoint selections at the start fit the initial \(V_{50}\) allowance. During the iteration retain the intact opposite regions when needed, paying the additional bounded multiple of the cut size as in §3. Concretely, records discarded for an open-region hit have their old sites put into H. No site of a discarded old path can belong to the saved open region of another record. This causes no cascade. Thus the same finite number of index losses fits \(J(p)\), proving §1.

The case of a small common odd factor on all the indicated lengths is still open here. In particular this argument alone does not exclude an unbounded matching of returns of fixed price 24 at the selected scale. Nor is a macroscopic switch path proved in an unrestricted minimum.
