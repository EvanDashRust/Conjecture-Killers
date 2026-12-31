# Linear power-ear count on an arbitrary path

31 December 2026 UTC. This removes longestness from [power matching](power_matching.md). Every feasible local replacement, including a nonmonotone one, is paid by the diameter of the local menu. No upper bound on traversal lengths is needed for the full count.

## 1. Setting

Take a finite simple dyadic-free graph, an arbitrary simple path P and n proper ears whose open paths are private and whose \(2n\) tips are all distinct. Each is priced at a genuine positive power of two, including one and two. Let K be the savings of either sign from P achieved by simple end-to-end paths in the union, including zero. Put
\[
              q=|K|-1,\qquad M=\max K-\min K,\qquad g=\gcd K .
\]
Use the gcd only when n is positive. Each individual saving \(s_i=y_i-x_i-p_i\) on P coordinates \(x_i<y_i\) with price \(p_i\) is nonzero. Otherwise closing on P gives a dyadic or duplicates a unit edge.

**Theorem.** \(n=O(q)\), with an absolute constant.

## 2. Charging local replacements of both signs

For every closed interval I of P use the local paths between its ends made from that portion of P and the ears with both tips in I. Let \(d(I)\) be the diameter of their price set divided by g. Define the cumulative measure through a site as the maximum sum of \(d(I)\) over disjoint closed intervals in the prefix through that site, starting at zero before P. This is nondecreasing. The resulting nonnegative measure satisfies
\[
          \mu(P)\le M/g,\qquad
          |\text{any local saving on }I|\le g\mu(I).             \tag{1}
\]
Indeed local choices on disjoint intervals are simultaneous and their diameters add. The optimum strictly before I accepts I in addition. The local prices include the original P price. In particular one can pay for the **entire** crossing or chain change computed on its support interval.

## 3. Changes to the rank calculation

Use [power matching §§2–4](power_matching.md#2-laminar-and-modular-reductions). The noncrossing argument there is unchanged: a single ear price is absent from the entire menu of its strictly contained noncrossing children, since equality closes a dyadic. A unit ear cannot be replaced by one different single edge. Integer addition on disjoint spans works for either sign. Thus a noncrossing family has at most q ears and the cited five-color result gives at most \(5q\) in a triangle-free crossing graph.

The reversal on \(x_i<x_j<y_i<y_j\) still gives
\[
                        s_i+s_j-2(y_i-x_j)\in K.                 \tag{2}
\]
Thus \(y_i\equiv x_j\bmod g_0\), \(g_0=g/\gcd(g,2)\). As in that proof the middle ear of a crossing triangle has price divisible by \(g_0\). Remove the at most \(5q\) ears not satisfying this divisibility and then those at the extreme tips of each remaining crossing component, at most \(2q\) more ears. The remaining \(2t\) tips have global spacing at least \(g_0\ge g/2\) by exactly the component-hull argument, using only the congruences and the fact that each remaining tip has original component tips on either side.

Keep their list B, writing \(r(I)=|I\cap B|\), and use \(\epsilon=10^{-6},D_0=2^{18}\). At most \(2M/(g\epsilon)\) tips fail \(\mu(I)\le\epsilon r(I)\) on every interval I containing them, by taking a minimal cover by witness intervals, of depth at most two. On each ear with both tips good let \(r_i=r([x_i,y_i])\), with D its dyadic floor. Then
\[
                        1\le |s_i|/g\le\epsilon r_i,
\]
so \(D\ge D_0\).

For a fixed scale D, suppose two good left tips \(x_i<x_j\) lie in one bin of \(D/256\) consecutive B ranks. Their spans overlap with at least \(D-D/256\) listed sites and their combined hull has fewer than \(4D\). If they interlace then (2) is a **local** price difference on that hull, so
\[
          2(y_i-x_j)\le |s_i|+|s_j|+4\epsilon Dg
                             \le 8\epsilon Dg ,
\]
impossible by the lower bound on the number of sites in their overlap. Thus \(y_i>y_j\).

They cannot be in the same connected component of the union of earlier good spans of scale at most \(D/64\). Otherwise take the shortest joining chain of those spans as in [the sweep](power_matching.md#3-endpoints-covered-by-shorter-spans). Its hull contains fewer than D listed sites, since each span has fewer than \(D/32\) and the chain need extend past the two left tips only by its outer members. In particular its last right end is before \(y_j\). The chain has depth at most two. Its savings have summed absolute value at most \(2\epsilon Dg\), by (1) and the good tip in its hull. The [nested-return switch](tripod_normalization.md#a-chain-through-two-nested-returns) is the same physical path in this setting. Its saving is
\[
                  s_i+s_j+\sum_{\rm chain}s_e-2(y_j-x_i).
\]
This is supported inside the hull of the chain and the two tested spans, of fewer than \(5D\) sites of B. Thus (1) bounds the absolute value of the display by \(5\epsilon Dg\). It follows that \(2(y_j-x_i)\le11\epsilon Dg\), again impossible by spacing.

The six sweeps of the cited proof now work unchanged. For each residue class of \(\log_2D\bmod6\), in increasing order, insert every shorter eligible good span up through scale \(D/64\) before inspecting the left tips of scale D covered by that union. In each bin the inspected tips are in different components. Inserting the scale-D spans merges every gap between these components within that bin since the earliest inspected span covers the bin's inspected tips. These gaps are distinct across bins. The total number of mergers is at most the number of births, at most \(2t/D_0\) per sweep. The total number of bins over all scales is at most \(1040t/D_0\) (sum \(512t/D+1\) over dyadic D up through \(2t\)). Thus at most \(1100t/D_0\) covered left tips are lost. Reflect for right tips.

Any remaining crossing is between scales of ratio less than 64. A crossing triangle is impossible: for
\[
                 x_i<x_j<x_k<y_i<y_j<y_k
\]
the union of the first two spans, and likewise of the last two, has rank size at most \(130r_j\). Thus by (1) and (2) twice the sum of the two consecutive overlaps is at most \(520\epsilon g r_j\). But those overlaps sum to at least \(y_j-x_j\), and \(2(y_j-x_j)\ge(r_j-1)g\). Consequently at most \(5q\) more ears remain.

The losses give \(n\le12q+2M/(g\epsilon)+2200n/D_0\), so \(n=O(M/g)\), as \(q\le M/g\). This holds in every subfamily. Every cut also has crossing count \(O(q+1)\) by [unequal-power rails](power_rail_count.md). Apply [the median and residue induction](power_ear_count.md#the-two-halves), translating each local set of savings to minimum zero before the addition test. Its diameter is unchanged, and its gcd after translation is unchanged since the original set contains zero. These translations are for counting only. This proves §1.
