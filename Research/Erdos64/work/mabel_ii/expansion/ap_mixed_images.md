# Two populations of powers with different label budgets

2 January 2027 UTC. This is a variant of [summed caps](../../astra63/summed_cap_service.md) with two populations. The permitted labels can be on the original path, and a supplementary price pair is **not** needed at any price. The small powers are uniformly bounded. The result here is a strict deficit from one.

## 1. Setting

In a simple dyadic-free graph under strict one-defect tests below N use a physical path of m consecutive sites. Work at growing m with \(m\le N\). On some distinct positions give one arm of positive power price at each, disjoint off final labels, otherwise missing the path and all labels. No label is a served position. The two label lists may overlap.

* A set of \(m^{o(1)}\) first labels receives the arms of prices strictly above K, all through \(m^{1-\alpha}\).
* A set of at most \(m^{1-\alpha}\) second labels receives the remaining arms of prices through an **absolute constant K**.

Here \(0<\alpha<1\) is fixed. Divide the rail into disjoint consecutive intervals of \(\lfloor m^{1-\theta}\rfloor\) sites with a possible shorter last one, for fixed \(0<\theta<\alpha/4\). Assume no arm lands in its own interval. Then for the respective counts h and l of served sites,
\[
                        l\le m/2+o(m),\qquad
                        2h+l\le m+o(m).                         \tag{1}
\]
In particular \(h+l\le 3m/4+o(m)\).

## 2. Images and the possible mixed collisions

Drop intervals meeting a first label on the path. Their total length is \(o(m)\). For each remaining position i with arm cost \(p_i\) form \(i+p_i\) and \(i-p_i\). Write U for the smallest power greater than \(2m^{1-\alpha}\). The two shifts we use for opposite signs are U and a fixed power \(U_0>2K\). Drop all sites within \(3U\) of interval ends, costing \(O(m^\theta U+U)=o(m)\). Thus each equality within one sign, or across signs with the indicated positive shift, occurs between two sites in one interval. At each equality only **two** arms are used, and both final labels are off that interval.

For second positions alone use shift \(U_0\). Each same-sign coincidence gives length twice the larger arm price, and every opposite-sign coincidence gives length \(U_0\), on the arms and intervening rail. The coordinate order is forced by the shift being strictly greater than the sum of arm prices. Equal labels would close a simple dyadic cycle. At each power take disjoint spans separately along the retained intervals. A label on a *different* interval might interfere. To handle this, first take any matching of pairs of entries in the same buckets. Each position supplies at most two entries. Retain intervals independently with probability \(1/2\), keeping a pair when its interval is retained and both its target intervals, if any, are not. This keeps at least one eighth of the pairs in expectation. Now every label in use misses all retained intervals. At each fixed price the maximal disjoint-span family costs \(O(m^{1-\alpha})\) by [the power projection](../../astra63/arm_complements.md#removing-the-conflicts-once), and its spans have bounded length. This proves \(2l\le m+o(m)\).

Next use **all** unshifted minus images shifted by U and the first population's plus images, i.e. count \(i-p_i+U\) on both populations and \(i+p_i\) at first labels. This uses \(m+O(U)\) buckets. After pairing within buckets, second-second equalities still cost \(o(m)\) since both are minus images. A first-first equality uses a price at most U. The projection on the first labels costs at most \(m^{o(1)}\) disjoint spans per power and the total loss over powers is \(O(U m^{o(1)})=o(m)\). There is no same-site pair in any bucket. A mixed pair whose second label also occurs as a first label has the same last projection bound. It remains to exclude \(\Omega(m)\) mixed pairs with the second label outside the first list.

## 3. A mixed list

Suppose there are that many mixed pairs. Fix the two arm prices D and E, the coincidence type and the order, retaining \(\gtrsim m/\ln(2m)\) pairs. Now \(D>K\ge E\), and each pair has the same positive separation \(S-D-E\), where S is either \(2D\) or U. In particular \(2E\mid 2D\). Retain intervals at random as before, paying a fixed factor to have all the used labels off all retained intervals.

We use [the mixed collision argument](../../astra63/summed_cap_service.md#3-a-collision-at-its-own-scale) with the following checks, since S need not be close to D in exponent. A pair provides a path of price S between a first and a second label. Choose greedily two disjoint spans at one second label, using a new such label at each selection and spans disjoint across the whole selection. Concatenation through that label gives a \(2S\) connection between **first** labels, or a forbidden cycle if they agree. Hence there are at most \(m^{o(1)}\) selections. Delete all pairs overlapping some selected span, and further pairs at any of the selected second labels. The former deletion costs \(O(S m^{o(1)})\). For the latter use the price-S projection after adjoining the selected second labels to the first list. Each coordinate participates in a bounded number of pairs and these estimates are \(o(m/\ln(2m))\). Consequently all remaining spans at a given second label intersect pairwise and lie in one interval of length at most \(2S\). This implies \(S\gtrsim m^\alpha/\ln(2m)\) by the count of second labels.

Cut each retained interval into bins of \(B=16S\) sites with a common random offset. There is a choice keeping \(\gtrsim m/\ln(2m)\) pairs, each remaining second label confined to one bin. Indeed a label's entire span list is captured with probability at least \(1-2S/B\), apart from incomplete end bins costing \(O(B m^\theta)\) sites. Drop every second label used fewer than \(100K\) times. There are \(O(m^{1-\alpha})\) such labels. These losses are negligible. Write \(L=\lceil\ln(2m)\rceil\). There are \(\gtrsim m/(B L)\) bins carrying \(\gtrsim B/L\) pairs apiece by averaging.

In each such bin use the **second** stations only, with one arm per position at price E. A turn via two stations of one label costs \(2E\). Their ordinary bin-end path prices have excess \(\gtrsim B/L\) by [the signed star count](../../astra63/signed_star_count.md#1-statement): the signed images at fixed price E are injective at each label and the number of labels is at most the number of starts divided by \(100K\). To absorb the absolute constant in that count one can and does increase the threshold \(100K\) everywhere to \(C K\) for a sufficiently large fixed C. Each label is used at most once per path so the maximum is below \(2B\). Their difference gcd divides \(2E\), by taking three stations at one label and adding the changes at the two successive pairs then subtracting the change at the extreme pair. This is the only variation-property requirement on the low arms. No extra arm price was used.

## 4. Correcting between the first labels

Use a common gcd d for a fixed positive fraction of the good bins, \(d\mid 2E\), and a common bin index modulo three within each interval, retaining a third. We can suppose K rounded up to a power of two. In each retained interval use every \((k_0+1)\)-st such bin as a station bin, with \(k_0=\lceil L^5\rceil\). Select one first station of price D there. Keep station bins straight. We obtain
\[
                            \gtrsim m/(B L^6)
\]
stations in total. The rounding cost of \(O(m^\theta)\) stations is negligible since \(B=O(m^{1-\alpha})\). Between every two successive stations in the same interval the intervening \(k_0\) bins give a progression of common step d with at least \(2B+1\) terms. Indeed after translating and dividing by d, each diameter is through \(2B\), with gcd one and excess at least \(c_K B/L\). In [uneven filling](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) the total excess dominates \(B L^3\), so the middle has at least \(2B+1\) integers. In particular every gap has a baseline with all corrections \(d[0,2B]_{\mathbb Z}\). Baseline increments are at least B by the straight spaces and sum to at most \(2m\) over all intervals. Bins use disjoint low labels, all different from the high ones.

Group these stations consecutively in groups of \(t=\lfloor m^{\alpha/4}\rfloor\) within each interval, losing at most \(O(t m^\theta)\) stations. There are \(\gtrsim m/(t B L^6)\) full groups of baseline span through \(t B L^8\), by the baseline sum. In one such group write \(F_i\) for cumulative baselines from its first station. For any \(i<j\) the real paths between the two first labels include the prices
\[
                       F_j-F_i+2D+d[0,2B(j-i)]_{\mathbb Z}.
\]
If the labels agree these are real cycle prices. Choose at least \(t/(2d)\) stations with \(F_i\) constant modulo \(2d\). The signed budget just obtained gives the [angular comparison](../../astra63/summed_cap_service.md#the-angular-count) on this sublist. For precision, the coordinates \(\lfloor F_i/B\rfloor\) are distinct inside a dyadic interval of size \(O(tL^8)\), hence of inverse-polylogarithmic density. Use the comparison with the doubled coarse-cell discard \(\lceil2\epsilon P\rceil\) of [the variable-step proof](../../astra63/onrail_cap_service.md#3b-one-station-has-an-on-rail-label-within-w) at a tested half-length P. Every such P is allowed because \(d\mid B\) and \(d\mid 2D\). The resulting pair has
\[
          (1-\epsilon)P\le\lfloor F_j/B\rfloor-\lfloor F_i/B\rfloor
                              \le (1-\epsilon/2)P,\quad
                        j-i\ge\epsilon P,\quad \epsilon P\ge32 .
\]
Here \(\epsilon\) is the local density tolerance of that comparison. Thus \(BP-(F_j-F_i+2D)\) is nonnegative, divisible by d, and at most \(2B(j-i)\). A power is attained by one actual choice. Groups use disjoint spans and disjoint low-label sets. At each power, at most twice the number of first labels can be projected. There are \(O(L)\) powers by the price bound, so the number of groups is at most \(m^{o(1)}\), contradicting its polynomial lower bound.

There are therefore only \(o(m)\) mixed pairings. Counting all entries against \(m+O(U)\) buckets gives (1). No positive density is needed separately at each population. The high-collision estimates were by contradiction.

[Controls](ap_half_exits_check.py) and [receipt](ap_half_exits_check.txt) include the two populations and step divisibility.
