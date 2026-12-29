# Pass 436 addendum — Local reflection loss on short rails

29 December 2026 UTC. This improves the use of Mabel's [quantitative three reflections](https://github.com/EvanDashRust/Conjecture-Killers/blob/56afde914b62957be67b1075c38fa07d5a24b612/Research/Erdos64/work/astra63/no_raw_prices.md#4-local-quantitative-three-reflections) in regions **shorter than the price scale**. It refines the new label-arm charge in Pass 436. The actual price/density and physical support hypotheses remain necessary.

## 1. Local bound

Let \(p\ge4\) be dyadic. On distinct integer positions \(x_i\) in an interval of at most \(R\) consecutive integers (\(1\le R\le p\)), take positive integer price sets \(A_i\) of maxima \(r_i\in[p,2p)\). Suppose
\[
  |A_i|\ge r_i/2-\epsilon p,\qquad 0<\epsilon<1,
\]
and all actual two-position tests \(A_i+A_j+x_j-x_i\) for \(i<j\) miss dyadics \(\ge4\). Let \(E=1+\epsilon p\). First suppose the stronger suffix lower bound
\[
 |A_i\cap[r_i-t+1,r_i]|\ge t/2-2\epsilon p \qquad(1\le t\le r_i)
\tag{9}
\]
holds for each of these records. Then the number of records is
\[
                        m=O(R^{3/4}E^{1/4}).
\tag{10}
\]
The ordinary density hypothesis implies (9) on all remaining records after removing positions with prefix surplus at least \(\epsilon p\), exactly as in the cited theorem: if \(2|A_i\cap[1,u]|-u<\epsilon p\) at each u, subtract a prefix from the full cardinality bound. The removed positive-prefix records have the separately cited one-scale suffix count, at most \(O(\epsilon^{-1}\log^2(2p))\) in a position interval of length at most p, by truncating to a maximizing occupied price. We do not multiply that bound by the number of smaller windows below.

Here is the local improvement for the reflection part. If \(R\le E\) the bound is trivial. Otherwise set \(T=\lceil\sqrt{RE}\rceil\le R+1\). Bounded \(T\) is absorbed in the constants. Split records into \(r_i\le2p-T\) and \(r_i>2p-T\). In the former class use the target power \(2p\) and partition into position windows of at most \(\max(1,\lfloor T/4\rfloor)\) consecutive integers. In the latter use target power \(4p\) and the **entire** original interval, not p/4 windows. The latter separation is safe because its target is far above every pair of maxima.

In a window of \(\ell\) consecutive integer sites repeat the B,C reflection argument with \(P=p\) or \(2p\) respectively. Write \(B_i=A_i-x_i\) and \(C_j=2P-A_j-x_j\) for \(i<j\). They are disjoint by the no-dyadic test. Their ambient intervals overlap, when nonempty, in the interval with left endpoint \(2P-r_j-x_j\) and right endpoint \(r_i-x_i\). The required starting- and ending-end inequalities follow in the first case from \(2p-r_i\ge T\) and the window span at most \(T/4\), and in the second from \(4p-r_i>2p\) and span at most p. That overlap is a suffix of each operand's ambient interval, in opposite orders. By (9) at most \(4\epsilon p\) points of the overlap miss both sets.

Use \(h=1\) in the first class, \(h=T+1\) in the second. Every integer w between \(x_i+h\) and \(x_j-h\) gives a point \(P-w\) of this overlap. Fix the extreme positions in the window and color the central range by membership in its left B set. At an inner center r, the two colors at \(r-d,r+d\) are different except for \(O(h+\epsilon p)\) positive integer distances, via the three disjointness comparisons with the extreme positions, exactly as in Mabel's proof.

If \(m_0\) is the count in this window and \(m_0\le20h+20\), keep that direct bound. Otherwise take middle-half positions by rank. A coordinate interval of length \(m_0/10\) contains \(\Omega(m_0^2/\ell)\) of them, or already contains a fixed positive fraction if \(\ell\) is comparably small. For three distinct centers in this last interval their three pairwise sums minus the remaining center are in the coloring range, by the rank margins and the width bound. The three specified reflection inequalities cannot all hold with two colors. Each center has \(O(h+\epsilon p)\) exceptional distances, and each such distance is realized by at most twice the number of chosen centers in ordered pairs. The same triple count bounds the chosen count by \(O(h+E)\). Thus
\[
                       m_0=O(h+1+\sqrt{\ell(h+E)}).
\tag{11}
\]
The important change from the previous estimate is \(\ell\) instead of p under the square root.

In the lower-maximum class (11) gives total
\[
        O((R/T+1)\sqrt{TE})=O(R^{3/4}E^{1/4})
\]
because \(h=1\), \(\ell\le T\), and \(T\asymp\sqrt{RE}\). In the upper-maximum class (11) gives
\[
             O(T+\sqrt{R(T+E)})=O(R^{3/4}E^{1/4}).
\]
This proves (10). In particular this works on a price scale p with \(R\ll p\) as long as the **absolute density error** \(\epsilon p=o(R)\); the earlier p-based estimate could be larger than R in this case. At \(R=p\) the reflection portion improves the loss factor from \(O(\epsilon^{1/6})\) to \(O((\epsilon+1/p)^{1/4})\). The cited positive-prefix loss is retained separately.

## 2. Optimization of the label stabbing charge

Use the physical hypotheses of [Pass 436, Section 4](Pass-436.md#4-no-raw-reflection-with-shared-labels-for-genuinely-dense-large-access-menus). Let R be the total number of rail sites, W the number of initial windows of at most p sites. First remove the positive-prefix records. We cannot apply the cited positive-prefix no-hit count directly before dealing with real label-to-label hits, so instead first use the same actual hit-interval stabbing procedure of that section, producing at most K cut sites with \(K=2h(1+\lceil\log_2(4p+R)\rceil)\). On each of its at most W+K surviving subwindows, no hit is possible. The positive-prefix argument applies within that subwindow; each contributes \(O(\epsilon^{-1}\log^2(2p))\) removed records. On the other records apply (10) with its own length \(R_i\). The sum of these lengths is at most R (now measured in sites), so Hölder's inequality gives the complete bound
\[
 \#\text{records}\ \le\
 O\left(K+(W+K)\epsilon^{-1}\log^2(2p)
          +(W+K)^{1/4}R^{3/4}(1+\epsilon p)^{1/4}\right).
\tag{12}
\]
Unlike a charge of \(p\epsilon^{1/6}\) per subwindow, the reflection loss in (12) uses the actual total coordinate length and only the fourth root of the window count. This does not assume that a matching of overlapping rail pairs can be realized simultaneously. The only independent physical paths required simultaneously are the disjoint interval hits that justified K.

Neither (10) nor (12) handles a menu whose absolute density error is larger than the relevant rail length. It also does not provide the signed interval costs needed in V-strand and local marked tests. This is a narrower improvement at the genuinely near-half price scales. No unrestricted circumference transfer is claimed.
