# A bounded number of physical paths carrying a full interval of prices

2 January 2027 UTC. The [difference seed](price_difference_seed.md) gives a large sum of bounded sets. For use against a second physical route it matters how many **vertices** one must reserve before seeing that route. We compress the sum to one pair of prices per independent packet, with the same power and logarithms. The full [aggregate interval theorem](aggregate_intervals.md) then holds with each successful interval contained in the union of a bounded number of ordinary terminal paths.

## 1. A two-point selection

Let \(A_1,\ldots,A_s\) be finite sets in \([0,m]_{\mathbb Z}\), for integers \(m\ge2,\ 2\le k\le m+1\). Each set contains zero, at least k prices, and a pair of consecutive prices. Put
\[
             D=\lceil m/k\rceil+\lceil\log_2(2m)\rceil,\qquad
             W=\sum_i \max A_i.
\]
If \(s\ge50D\), some **two-element subsets** \(B_i\subseteq A_i\) satisfy
\[
      \boxed{\displaystyle
             [22mD,W-22mD]_{\mathbb Z}
                        \ \subseteq\ B_1+\cdots+B_s .}           \tag{1}
\]
The choices need not contain zero. All but at most \(22D\) of them use exactly the two extremes.

For powers of two \(1\le t<m\), let \(f_i(t)\) be the largest difference in \([1,t]\) available inside \(A_i\). This is defined since there is a unit pair. Write \(b_i(t)\) for the number of consecutive gaps **larger than** t in the ordered set. Then, with \(L=\lceil\log_2(2m)\rceil\),
\[
             \sum_t\frac{t}{f_i(t)}
                    \le 2L+8m/k .                              \tag{2}
\]
Indeed \(f_i(t)\ge t/2\) costs at most two. Otherwise each run after breaking at the large gaps has diameter at most \(f_i(t)\). In that run every step is at most \(f_i(t)\), so a first prefix exceeding this bound would give a difference at most \(2f_i(t)<t\), impossible. Consequently
\[
            k\le(1+b_i(t))(1+f_i(t)),\qquad
            t/f_i(t)\le2t(1+b_i(t))/k.
\]
Now \(\sum_t t<2m\) and an individual consecutive gap g contributes less than \(2g\) to \(\sum_t t b_i(t)\). The total of all g in one list is at most m. This proves (2).

Let \(a_t\) be a median of the s numbers \(t/f_i(t)\). At least half the lists satisfy \(f_i(t)\ge t/a_t\), and the other median inequality implies
\[
                       \sum_t a_t\le4L+16m/k .
\]
Take a unit pair at one list to start a whole interval of width one. At each successive t, starting at one, take \(\lceil a_t\rceil\) fresh lists with \(f_i(t)\ge t/a_t\), selecting one pair realizing this difference in each. There are enough unused eligible lists. The number of all lists requested, including the first, is at most \(1+5L+16m/k\le22D<s/2\). If the current interval has width at least t, adding a pair at distance at most t preserves a whole interval and increases the width by exactly that distance. Thus each stage finishes at width at least \(2t\). After the last one the width is at least m.

On the remaining lists take zero and the maximum. Again there is no gap. Only the first \(22D\) exceptional lists could have moved either endpoint inwards, by at most m per list. This proves (1).

The logarithm in D causes no loss of order when \(k\le m^\alpha\) with any fixed \(\alpha<1\). In contrast, arbitrary lists of size comparable to m can require order \(\log m\) pairs, by counting the choices. No assumption is made here on overlaps between the two price witnesses **within** a list.

## 2. Linear support for the protected test

Use exactly the X, guarded induced domains and slope \(\lambda>2\) of [aggregate intervals §1](aggregate_intervals.md#1-statement-with-a-reusable-input), using the [difference seed](price_difference_seed.md#3-iteration-consequence) at any fixed \(2<Q<3\) with its log hypotheses. In particular X is simple, 2-connected, dyadic-free, \(n=|X|\le2N\), and z counts its sites of degree below three. The numerical comparison uses orders strictly below N. For each \(J_i\) the two designated poles are at intrinsic distance \(d_i\ge d\ge2\), and any missing X star is at intrinsic distance at least \(d_i-1\) from one pole.

There are constants F and H depending only on the fixed inputs, including Q and the interval tolerance, for the following strengthening. Declare success only if there are at most F simple terminal paths in \(J_i\), of price at most \(H d_i\) each, whose **union of edges contains** simple terminal paths realizing every integer in
\[
                    [(1+\epsilon)d_i,(2+\mu)d_i],
                 \qquad \mu=(\lambda-2)/10^5 .
\]
Require all supporting paths to have every open vertex strictly inside both intrinsic \(d_i\)-balls. One geodesic of one's choice can be included. For pairwise vertex-disjoint domains the strengthened failures still satisfy
\[
               \sum_{i\ {\rm failing}} d_i
                  \ll 1+z+n d^{1-Q}L_d^B                         \tag{3}
\]
with the log conventions of the cited result. Thus a successful price interval can be reserved in \(O(d_i)\) ordinary vertices, even when n is much larger.

First restrict to the component of the open-ball intersection with the ends restored that contains a geodesic. The two guards persist, as in the original test. Now use [the simultaneous seed calculation](aggregate_intervals.md#2-summed-cost-of-the-initial-intervals) with the packet input of [the difference argument](price_difference_seed.md#2-from-differences-to-simultaneous-prices). To specify the changed part, denote the root scale there by r. At seed exponent \(0<\alpha<1/2\) one takes \(r=\lfloor c d^{1/(2-\alpha)}\rfloor\), c sufficiently small and fixed. Apart from domains paid for in its failure count, a domain of distance \(d_i\) has a list of \(s\gtrsim d_i/r\) disjoint packets of a fixed number of independent sections. Each packet supplies a set of price **increments** over its original length. All increments are nonnegative by geodesicity. Each set contains zero, a consecutive pair, at least \(k=\lfloor r^\alpha\rfloor\) members and a price at least \(c_1 r\), with every price at most \(m=\lceil C_1 r\rceil\). The constant \(C_1\) includes the packet size. These are precisely the three simultaneous requirements used before summation. In the case of a bounded r one may increase the coefficient in (3) by disjointness, so take all scales sufficiently large.

Here \(D=O(r^{1-\alpha})\) in §1, so \(mD=O(r^{2-\alpha})\). With c sufficiently small we have \(s\ge50D\), \(22mD\le\xi d_i/2\) for any one prescribed seed tolerance \(\xi>0\), and \(W\gtrsim d_i\). Formula (1) supplies the initial seed interval with a fixed positive gain and this tolerance. This only changes fixed constants in the simultaneous rank estimate. For each packet keep a single actual tuple of paths for each of the two selected increments. Using the lower tuple everywhere gives one physical terminal path. Using the upper tuples gives a second. Both have length at most \(d_i+s m=O(d_i)\). Their union carries every intermediate combination we used. Even if the sections making up one packet are not consecutive, the unselected gaps remain fixed. Independence follows from the original disjoint section construction, not a claim about arbitrary reassembly of paths.

For the remaining stages of [the simultaneous proof](aggregate_intervals.md#4-propagation), keep the old supporting paths and adjoin supporting paths for the new interval. In the [three-child step](expander_sphere_middle.md#4-three-independent-children) extend the lists in the two or three trimmed children by their prescribed frozen ends. Every choice in each list is confined to its own part as in that proof. Align the lists by repeating their first entry where necessary, and concatenate the entries at each common index, taking the fixed crossing when prescribed. Each concatenation is simple. Their union contains all the child edges and the fixed pieces used by the price sums. In [the strict step](expander_sphere_strict.md#4-the-price-interval-on-that-side) align the tile lists in the same way. The two-ball condition in the children ensures disjointness for **all** chosen supports since it was included in their success definition. No new interference is introduced.

Thus one step from a common bound F takes at most \(2F\) supporting paths including the preceding ones. A common price bound \(H d_i\) can be increased, for example, to \(10(H+1)d_i\), by the child distances and the crossing and frozen lengths. Only a fixed finite number of steps is used. Add the originally prescribed geodesic if needed. A failure under these increased constants still pays for a failed old test, the current crossing, or a failed child with these stronger successes. Choosing one such failure per disjoint domain is exactly the propagation of (3). All uses of the numerical comparison, rank and low-site count remain at the original orders.

For geometry using just this common support, see [integral route separators](expander_integral_routes.md). The [finite checks](expander_route_checks.py) test (2) on 7,581 small lists and the full median schedule on 32 collections. [Receipt](expander_route_checks.txt).
