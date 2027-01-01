# A top interval of cycle lengths from off-cycle returns

1 January 2027 UTC. Use an actual longest cycle. Its geometry gives the two signed injections needed in [alternating contacts](crossed_stars.md), even for arms whose prices have arbitrarily small density. We then move the interval up to within a sublinear distance of the original maximum. This last step uses a second collection of independent short moves with a **macroscopic sum of savings**. Every saving used in extending the interval is realized on a real subarc.

## 1. Result

Suppose S is a longest simple cycle of length m in a graph, \(m\to\infty\). On it take at least \(\delta m\) arms at distinct starts for a fixed \(\delta>0\), ending in \(o(m)\) labels **outside S**. Each label receives \(o(m)\) arms uniformly. The supports are disjoint off the labels and meet S only at their prescribed starts. Each arm has two positive prices differing by one, between its same actual endpoints. No other menu data are needed.

After passing to a subsequence there is a fixed \(c>0\) such that **all** integer lengths
\[
                       m-\lfloor cm\rfloor,\ldots,m-e_m,
                             \qquad  e_m=o(m),                 \tag{1}
\]
occur as simple cycles. The conclusion is available after extraction on every input sequence. In a dyadic-free graph, with P the greatest power of two at most m, this requires \(m-P< e_m\) or \(m-P> \lfloor cm\rfloor\). This is a restriction on the gap, not a claim that the interval hits a power in every instance.

In the second outcome of [the growing price test](shared_large_arms.md#1-conclusion), if a positive fraction of m arms end off S, take those arms here. Indeed every label receiving at least two such arms has total summed maximum at most \(m/2\) by §2, so its multiplicity is \(o(m)\) at the growing minimum of the arm maxima. The remaining case may have many labels on S. In that case closing a turn by the complementary arc could revisit its label, so this proof does **not** apply to those turns.

## 2. Signed injections and the local price cap

Discard singleton labels, losing \(o(m)\) starts. Open the cycle at one edge and use consecutive rail coordinates. Discarding a constant number of further starts at endpoints, if needed, has no effect. Keep any two consecutive prices per arm, writing \(p_i\) for the larger price at i. If useful one may take the actual maximum in the following geometric comparisons.

For positions i,j with the same label, the two arms give a simple return through that label. Closing by either arc preserves simplicity. Therefore
\[
                p_i+p_j\le\min(|i-j|,m-|i-j|).                 \tag{2}
\]
Summing around the cyclic order of starts at that label gives \(2\sum p_i\le m\). For a pair of starts the same inequality is counted around the two gaps. In particular at every fixed \(\epsilon>0\), only \(o(m)\) starts in total have \(p_i>\epsilon m\).

For any choice of prices \(a_i\) both maps \(i\mapsto i\pm a_i\) are injective at a given label by (2). Thus in any proper subinterval with s starts and h used labels its end-to-end rail routes have at least K different prices with
\[
                                s\ll K+h .                    \tag{3}
\]
This is [the signed one-rail count](../../astra63/signed_star_count.md#1-statement) directly. Further, **every** such simple end-to-end route using the interval and whole arms costs at most the original interval length. Indeed the complementary S path avoiding the interval interior supplies a fixed closure, disjoint from all the arms. This also applies after restricting the arm list arbitrarily. We use intervals with nontrivial complementary paths.

## 3. An interval on any fixed positive fraction carrying positive density

Take a rail segment of length at most L with \(\Omega(L)\) designated starts, where \(L\asymp m\). Then its through prices contain an integer interval of width \(\Omega(L)\). Here L can be any fixed positive fraction of m for which the count holds. We detail all changes to the [Fourier argument](crossed_stars.md).

For the vanishing-frequency test at a bounded wavelength \(\lambda\ge2\), use the independent adjacent pairs of §3 of that argument. There are arbitrarily many disjoint turns with distinct labels, by taking one pair in each of any fixed number of quantile intervals after erasing already selected labels. Thus a law on through prices has vanishing phase mean. Next let \(\lambda\to\infty,\ \lambda=o(L)\). Do **not** require small arm maxima compared with this wavelength.

Use the middle-occurrence test of [§4 there](crossed_stars.md#4-alternating-turns-among-middle-occurrences), in bins of length at most \(\lambda/100\), and \(\eta>0\) as small as in that proof. For two middle starts j and k at least \(\eta\lambda\) apart with different labels, the exact identity
\[
                              s_A+s_B-s_{AB}=2(k-j)
\]
holds independently of the four arm costs. Since \(k-j\le\lambda/100\), at least one of the three genuine savings has distance at least \(\eta\lambda/2\) to \(\lambda\mathbb Z\). For equal labels use the direct turn only when \(p_j,p_k\le\eta\lambda/4\). Its saving lies between \(\eta\lambda/2\) and \(\lambda/100\). Thus every selected comparison gives the required damping.

If neither comparison is available in a bin, the middle-start count in that bin is at most
\[
                         2\eta\lambda+O_\eta(1).
\]
Indeed if the span reaches \(2\eta\lambda\), the extreme middle starts have the same label and every other middle start has that label as well, by comparison with a distant extreme. For this one label starts with \(p_j>\eta\lambda/4\) number \(O_\eta(1)\) by (2), and all others have span below \(\eta\lambda\). This is the only new loss in the middle test.

Now use the independent comparisons or the disjoint nonmiddle bins of [§5 there](crossed_stars.md#5-either-many-such-turns-or-disjoint-systems-in-small-bins), decreasing \(\eta\) by two to absorb the changed bound. Specifically, if the maximum number of disjoint comparison spans with separate labels stays bounded, cut into a large fixed number of equal segments. In each segment in order erase previously spent labels and choose a comparison when possible. Only \(o(L)\) starts are erased and the bounded number of occupied segments cost an arbitrarily small fraction of L by the choice of the fixed number. The bound above on all remaining middle starts leaves \(\Omega(L)\) nonmiddle starts. In one such segment each of their labels occurs in at most two bins among these starts. Assign it to the better bin. Thus \(\Omega(L/\lambda)\) bins have \(\Omega(\lambda)\) starts with \(o(\lambda)\) labels each, since the total label count is \(o(L)\). By (3) each gives \(\Omega(\lambda)\) different prices. All its prices are at most \(\lambda/100\) by the local cap. A separated pair therefore gives uniform phase damping, with independent choices between the bins. No cardinality of a single arm was used.

With (3), this vanishing-phase property and the cap L, the [four-part inversion proof](crossed_stars.md#6-an-integer-interval) is unchanged. In particular allocating labels randomly among four quantile pieces retains a positive density on each piece since maximum label occupancy is \(o(L)\). The first three pieces give the bounded Fourier cost by (3), and the last gives separate damping systems for the finitely many divergent frequencies. This proves the interval assertion on the real segment.

## 4. Small moves with a large total

Here is the placement fact needed to raise the interval. In any separate segment with a fixed positive fraction of m starts and with all its labels reserved for that segment, after subselection there is \(b>0\) with the following property. For every fixed \(\epsilon>0\), eventually there are independent substitutions on disjoint closed subintervals, using disjoint label sets between substitutions, each with one specified saving between zero and \(\epsilon m\), and these savings total at least \(bm\). Each substitution may be omitted independently.

Use dyadic bins on the full coordinate range \([0,m)\), intersected with the segment. Assign sites on a common boundary to just one bin. Take \(s\gtrsim m\) retained starts. For a used label y let \(n_y\) be its count and \(n_{jy}(I)\) its count in bin I at level j. Pass to a subsequence where for each fixed j the following ratios converge:
\[
                    Z_j=\frac1s\sum_y
                          \frac{\sum_I n_{jy}(I)^2}{n_y}.
\]
These are nonincreasing in j. We distinguish the limit of their limiting values as \(j\to\infty\).

**Positive limit.** For any fixed j allocate each label to its most occupied bin. The number retained is at least \(s Z_j\), a fixed positive fraction of m independently of j. In each bin use its minimum permitted through price, or the rail if empty. By (3), the total savings are at least a fixed multiple of this count minus \(O(2^j+\#\text{labels})\). Indeed K different integral prices at most the bin span give maximum saving at least \(K-1\). For fixed j the subtracted cost is \(o(m)\). Each saving is at most \(m/2^j\), proving the claim by choosing j sufficiently large.

**Zero limit.** For a fixed coarse level j set \(a=2^{-j}/8\). At most \(s/8\) starts lie in coarse bins carrying less than \(a n_y\) of their own label y, by summing over bins per label. Take a much finer fixed level k so that eventually \(Z_k<a/100\), and write \(d=m/2^k\). Keep initially the starts with \(p_i\le d/8\), losing \(o(m)\) by (2). For each coarse bin and label consider these remaining starts. The total in classes with fewer than \(a n_y\) remaining starts is again at most \(s/8\). If the remaining class has span at most \(2d\), it occupies at most four fine bins. Its contribution to \(s Z_k\) is at least its remaining count times \(a/4\) when its count is at least \(a n_y\), by Cauchy–Schwarz. These estimates add because fine bins refine coarse bins. Thus \(\Omega(m)\) remaining starts, with a lower fraction independent of j, belong to classes of span above \(2d\). Each has a mate of the same label in the same coarse bin at distance greater than d.

List one such pair per start. Greedily take a longest available pair span and erase all spans touching it or using its label. A chosen span of length l erases by intersection at most \(3l+3\) starts, all within distance l of that interval. There are at most \(2^k\) selected spans since lengths exceed d. The additional single-label losses are therefore \(o(m)\) at fixed k. The disjoint selected spans have total length \(\Omega(m)\), with a constant independent of k and j. Each chosen pair saves at least \(3/4\) of its length by the two price caps \(d/8\). All spans lie in their coarse bins, so each saving is at most \(m/2^j\). This proves the placement fact in both cases.

## 5. Move the top endpoint

Split the starts into two consecutive quantile segments. Allocate every label to one of them by independent fair coins. Each retains a fixed positive density for some allocation because the variance of each count is \(o(m^2)\). In the second segment fix the subsequence and b of §4. In the first, for any fixed small \(\alpha>0\), partition into \(O(1/\alpha)\) intervals of length at most \(\alpha m\). Some interval has \(\Omega_\alpha(m)\) starts. By §3 it supplies a seed interval of savings of width at least \(c_\alpha m\) with \(c_\alpha>0\), all between zero and \(\alpha m\).

Take the moves from §4 with \(\epsilon<c_\alpha/2\). Each is on a separate portion avoiding the entire seed and all its labels. The current interval and its translate by that saving overlap, so including the optional move extends the upper end of the interval of savings by exactly its saving and retains the bottom. The total physical savings therefore include every integer from \(\lceil\alpha m\rceil\) to \(\lfloor bm\rfloor\). Close with the original S edges outside the used portions. These are simple cycles including when a substituted turn reverses a rail segment. Let \(\alpha\) decrease slowly, taking \(c<\min(b,1/2)\) for the final bound. This proves (1).

[Finite controls](shared_longest_check.py) and [receipt](shared_longest_check.txt) check 1,344 physical rail routes, the reversed-middle price identities, cluster payments, disjoint pair selection, interval extension and the decrease of the distance cutoff. They do not certify the compactness or Fourier arguments.

## 6. A different restriction at a label on the cycle

Put one actual label q **on** S at coordinates \(0,m\). Take private arms from distinct positions \(1\le i<m\) to q with open parts off S, sharing only q and using no S edge. Suppose the host is dyadic-free. Call a price a at i certified when the same arm has another price \(a'\), possibly equal, with \(a+a'\) a dyadic. The total number of certified (position, price) pairs is at most \(m-1\). In fact \(i-a\) and \(i+a\) both lie in \([1,m-1]\) by maximality and by closing the complementary price \(a'\) in case of equality. Each signed map is injective, since at a collision the larger price can be replaced by its complement and joined to the smaller price along the S segment avoiding q. These two arms are disjoint off q. This is the [certified-pair rule](../../astra63/complementary_hub_contacts.md) with a bounded coordinate range.

For power prices \(a\ge2\) alone let t count the entries, allowing several at one position. Then
\[
              \frac{(2t-m+3)_+^2}{8}-\frac12
                    \ \le\ \sum a\ \le\ t(m-1-t)/2 .
\]
The left side is the [power tail estimate](../../astra63/power_extras.md#tail-recursion) at \(n=m-1,L=1\), with no exceptional pairs. Its condition at distinct positions uses the same physical segment avoiding q. The right side subtracts the least t possible lower images from the greatest t possible upper images and divides by two. In particular \(t/m\le(1+1/\sqrt2)/2+o(1)\). This applies only when the **entire** arm has the indicated price from its start on S. A power on a remote portion preceded by a nonzero approach is not such a price. A linear occupancy smaller than this bound remains possible under the inequality.
