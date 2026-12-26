# Price projections with a different short menu on every passage

Here are the quantitative versions of the counting inputs we need. Allow a separate finite menu \(p_i+T_i\), \(0=\min T_i<\max T_i\le H\), \(\gcd T_i=1\) or 2, under the same physical supports and price caps as before. At dyadic passage scale D we can take \(H\le\log^A(2D)\) with any fixed A. In the following applications even a bound \(H\le D^{o(1)}\) suffices. All statements below use the earlier physical comparisons exactly at the indicated steps. This is a written deduction.

## The grid

If k independent menus have a common gcd and these widths, adding the baseline prices gives access to every **even increment** from \(24H^2\) through \(k-24H^2\). This follows by dividing by the gcd and using [uneven sums](uneven_sumsets.md). The bound is uniform over the actual menus, with no pigeonhole on their shapes. When each has gcd two one can use the upper endpoint \(2k-24H^2\).

## Bin and point projections

The [adjustable bin projection](adjustable_projection.md) still gives average degree \(O(B^{7/9}\log^{14/3}(2B))\) for bin length and menu price cap B, width \(H\le B^{o(1)}\). The [point projection](ui_scales.md#point-projection) still gives \(O(B^4)\) average degree for simple graphs on actual point labels at the same price and width cap. Here and below double costs in a numerical argument only when a dyadic obtained in doubled units will be at least eight.

For proof retain an edge class of common gcd, losing at most a factor two. At gcd one double all prices in this projection proof. Each menu now has gcd two after translation, so a k-edge circuit with even baseline attains every even price within \(k-O(H^2)\) of the center obtained by adding **one** per edge to the baseline. The parity filter and all graph steps work as in the two cited proofs. The center and the price bound change by at most constant factors. In particular:

* In the short logarithmic range of the bin proof the number q of work edges is \(\gtrsim d^{9/7}\) at average degree d, and we retain at least \(q/4\). The center error is \(O(B\log^6(2B))\), within half that count for the stated threshold at d with sufficiently large constant. For the point version there are \(\gtrsim d/(B\log^4(2B))\) retained edges, again more than twice the error. Thus the extra \(O(H^2)\) endpoint loss is absorbed.
* In the large logarithmic range use B increased by a constant factor. The tested powers U start above a constant times \(B^2\log^3 n\) with n the order of the extracted expander. There are \(\gtrsim U/B\) changes, dominating \(H^2\). The short-return errors and coordinate pairing steps have strict slack as before. The chosen centers are integral.

In particular the off-packing [arm estimate (A)](ui_scales.md) still applies for diverging maxima with these varying menus measured against each maximum. In the comparisons at a short and a longer dyadic scale, the adjustable option on a paired return is used on one arm of that pair, so its width is subpolynomial in the **scale of that pair**. This applies also when the two arms have widely different costs. At very high multiplicity one uses the point version. Thus the bound \(2|S|+O(mR^{-2/9}\log^{17/3}(2R))\) holds in the stated packing setup at minimum maximum R. No per-scale copies of the \(2|S|\) term arise.

## The three-tip count

Use the [short-arm extension of the three-tip estimate](r1.md#a-short-arm-extension-of-the-summable-bound) with the private main passage of price in \([D,2D)\), with a menu as here below that price. The two other passages can cost \(O(D^{3/2})\) as in [source reserves](source_reserves.md#the-third-arm-may-cost-od32), and must have sum at least the main price. Their joint support, private-tip and location conditions are unchanged. For a third tip outside both small bins the count is still \(O_j(m/\log^j D)\) for each fixed j.

Use the proof there with one common gcd, keeping all the old bit restrictions at the actual baselines. The price-order tests, matching at the heavy pairs and the six-terminal forest do not use any changes. The light pairs use the bin bound just checked. The following are the only grid changes.

1. In the many-ladder adjustment, reserve a sufficiently large fixed multiple of D pairs at their short prices. The grid above has width exceeding the \(O(D)\) long jumps, at an initial offset \(O(H^2)\). As before the total starting price is \(O(q(W+D^{3/2})+D^2)\) on q turns of bin bound W, negligible against \(qkD\) at the thresholds there.
2. In the [dispersion test](many_hub_fans.md) at \(a_0=D^{-1/36}\), the number of fixed short rungs is of order \(a_0^{5/4}D\), a positive power of D. Their even grid starts within \(O(H^2)\) and has at least half that many steps up to endpoint rounding and this subpolynomial error. Successive jumps \(O(a_0^{3/2}D)\) fit. The same reserved rungs remain after changing the paired choices. The final order \(D^2\) price bound and the fixed-price opening count are unchanged.
3. For the disjoint hulls there are \(r-O(1)\) short rungs with \(r=\lceil D^{.99}\rceil\). At every extremal choice their menus can differ, but all give the same inner even grid from \(O(H^2)\) up to \(r-O(H^2+1)\) over their respective baselines. This still absorbs each jump of size at most \(D^{79/80}\), and the resulting range dominates D. The parity repair uses the original bits.

This proves the outer count. We only need this logarithmic version for variable menus. In the inner-bin case use the unchanged [smallest-scale assignment](r1.md#targets-in-one-of-the-small-rail-bins). After discarding light pairs this argument uses only actual large prices and the sum condition on the third arms.

In particular the [oriented opening count](source_reserves.md#the-third-arm-may-cost-od32) holds for these menus with \(\gtrsim\sqrt{P_0}\) as lower bound on the main price and the formal separation to the other label, for dyadic opening price \(P_0\). The exterior estimates sum first over D and then over \(P_0\), using \(j\ge5\), while the overlay charge for sites at a repeated label on the packing is still paid just once. All adjustments used here are within the specified main support. No adjustment in a neighborhood of the packing tip is required.
