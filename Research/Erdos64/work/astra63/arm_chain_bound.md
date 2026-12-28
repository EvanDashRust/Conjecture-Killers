# A fixed omission count and bounded prices on paths with many exits

This note separates a fixed omission bound on **chosen prices** from the logarithmic bound on **actual maxima**. It also gives a price bound with **no omissions** along a sufficiently long path with a short private arm at every station. An arm only needs bounded signed cost and can end at a common apex. Different arms can have very different prices.

## The fixed omission count

Take j independent positive integer price menus as in [marked loss](gap_marked_loss.md#statement-and-comparison-licenses). Thus a menu is bare of price one or offers an interval \([l,2l+1]\). Use \(d,p\) for its true extrema. The successive gap bound is \(x'-x\le Rx\) and the uniform margin is \(p-2d\ge\gamma p-(1+\gamma)\), for fixed \(R\ge1\) and \(0<\gamma\le1\). Write \(u=2l+1\) on a nonbare term and \(u=l=1\) on a bare one. In addition allow two independent end intervals of positive costs of signed cost (twice lower minus upper) at most t each, \(t\ge1\). Assume all the sums miss powers of two at least four, with minimum sum at least three. A circuit with no end intervals is also allowed.

Put
\[
 E=1+\left\lceil\log_{1+1/(4R)}(4R)\right\rceil,\quad
 C=\left\lceil 2/\gamma + 2E+4+16R\right\rceil,\qquad n=j+2t+3.
\]
Then after omitting at most E of the j terms,
\[
                             \sum u\ \le C n .                    \tag{1}
\]
The end intervals never enter the sum. In particular the omission count depends only on R. One can omit the E largest u's or as many as there are. A nonbare term can have a much greater true maximum than u.

To prove it, if everything is bare there is nothing to check. Otherwise reserve a nonbare term of greatest width \(w_0=l+1\), and add the end intervals first if present. Use the [absorption procedure](bounded_gap_singleton.md#only-logarithmically-many-unabsorbed-true-maxima-on-a-route). At width w, a menu with every gap at most \(w+1\) adds its entire span. Otherwise at the first bigger gap with lower end x, \(x>w/R\). When \(d\le w/(4R)\), use the prefix through x, paying width above \(3w/(4R)\) and gaining excess \(x-2d>w/(2R)\). When \(d>w/(4R)\), use its chosen interval. Each exception after the first increases width by a factor at least \(1+1/(4R)\), and all exceptions contribute positive excess. At \(w\ge 4R\max(w_0,n)\) a further exception would alone gain more excess than the other j terms and end costs could absorb, since \(d\le w_0\). Any interval of excess at least zero in the sum already hits a dyadic.

The sum of p over the nonexceptional terms is at most \(((1+\gamma)j+2t)/\gamma\le2n/\gamma\) by the margin. There are at most
\[
             1+\left\lceil \log_{1+1/(4R)}
                           (4R\max(1,n/w_0))\right\rceil
\]
exceptions. If \(w_0>n\), discard these at most E terms. Otherwise all exceptional u's together cost at most
\[
       2w_0\{E+1+8R\log(n/w_0)\}\le(2E+2+16R)n,
\]
using the natural logarithm. This proves (1). It also proves a stronger statement when \(w_0>n\), provided one omits the exceptions **selected by absorption**. Discarding the largest chosen uppers instead is justified for (1) alone. See [the countermodel and arithmetic review](arm_chain_review.md).

The same reasoning applies to finite tests in a limit where a menu may be unbounded, interpreted through all its finite prefixes. It suffices to have the chosen interval, the gap bound, and the margin on **finite** menus. Indeed on an infinite menu end the prefix past the chosen interval at any available p with \(p\ge4d\). One may lower the common margin to \(\min(\gamma,1/2)\) first. The required cycle avoidances then concern only finite prices.

## A numerical path lemma

Fix integers \(F\ge0,\ A\ge1,\ t\ge1\). A string has stations \(0,\ldots,k\), positive integers \(a_i\) at stations and positive integer lengths \(b_i\) on steps \(i\to i+1\). Write
\[
 B_{ij}=\sum_{s=i}^{j-1} b_s,\qquad L_{ij}=a_i+B_{ij}+a_j .
\]
Assume the following two requirements.

1. On every subinterval of r successive steps, after omitting at most F step lengths the sum of the rest is at most Ar.
2. For every \(i<j\) there is a power of two \(D_{ij}\ge2\) with
   \[
     1\le e_{ij}=L_{ij}-D_{ij}
         < t+\tfrac12\sum_{s=i}^{j-1}\min(t,b_s).                 \tag{2}
   \]

There are integers \(k_*,Q\), depending only on these data, such that whenever \(k\ge k_*\), **every** \(a_i,b_i\) is at most Q. These integers are computable given \(F,A,t\). Both the uniform distance to the next station and the control of the sum after a fixed number of omissions matter here.

The following explicit choices work:
\[
 w=16(F+4A+2t+8),\qquad W=(F+1)w,\qquad Z=16(A+t)W,
\]
\[
 r_j=Z\,[16(t+1)]^j,\qquad K=r_{F+1},\qquad
 k_*=2K+2,\qquad Q=16(A+t)K.                                   \tag{3}
\]

First, in **every** window of W steps some station has \(a_i\le Z\). Partition it into \(F+1\) disjoint step intervals of length w. Apply the first requirement to the entire window. One interval contains no omitted step and therefore has total cost at most \(AW\). Within that interval apply the requirement again, now on its own w steps. At most \(F+w/4\) steps cost more than \(4A\). Take the leftmost and rightmost of the other steps. Their endpoints in order will be denoted locally by \(1,2,3,4\), their lengths by \(a,b\) and the intervening length by g. Then \(g\ge 3w/4-F-2>2t+4A\).

If all four station prices exceeded Z, write
\[
              Y=D_{13}+D_{24}-D_{12}-D_{34}
               =2g-e_{13}-e_{24}+e_{12}+e_{34}.
\]
This is positive because \(e_{13}+e_{24}<2t+g+(a+b)/2\). Also \(Y\le 2AW+2t+4A\). But each power exceeds \(Z-t-tW/2>2AW+2t+4A\), and their minimum divides Y. This contradiction proves the window claim.

Suppose some entry exceeds Q. Start there and orient toward a side with at least K steps, including the offending step itself when it is a step. This is possible by the length threshold. Restrict to the first K steps from this start, now numbered from zero. Every \(L_{0j}\), \(j>0\), exceeds Q. Omit a set of at most F steps paying for this prefix under the first requirement. Among the \(F+1\) disjoint step intervals with endpoints \(r_\nu,r_{\nu+1}\) one contains none of the omissions. Write \(r=r_\nu\). In its first and last W steps choose stations i,j, respectively, with \(a_i,a_j\le Z\). Then
\[
              i\le2r,\qquad (16(t+1)-3)r\le B_{ij}\le AK.
\]
The two totals at these stations from zero differ in absolute value by at most \(AK+Z\). Each residual is below \(t+tK/2\). The powers \(D_{0i},D_{0j}\) therefore coincide, since both exceed \(Q-t-tK/2\) and distinct powers are separated by at least the smaller one. Consequently
\[
       B_{ij}+1-Z\le L_{0j}-L_{0i}=e_{0j}-e_{0i}
                 <t+\tfrac12 ti+\tfrac12 B_{ij}.
\]
This is impossible by the last bounds, since \(Z\le r\). This proves (3).

## Graph consequence

Take a path with successive stations joined by nonempty segments of at most t logical edges each, carrying the menus of (1). At each station offer a private arm to a common apex with a positive integer interval of signed cost at most t, with no initial bound on its lower endpoint. Require only that each pair of distinct stations, the intervening path, and their two arms give independent price sums missing all dyadics. The supports for two arms must allow the indicated simple passage. Different pairs need not be used simultaneously.

Use the arm lows for \(a_i\) and the sums of chosen edge lows for \(b_i\). In an interval of r steps, omit the steps containing one of the at most E exceptions of (1). The remaining sum is at most \(C(tr+2t+3)\le6Ctr\). Thus \(F=E,\ A=\lceil6Ct\rceil\) suffice. The independent interval between stations i and j has low \(L_{ij}\) and signed cost at most
\[
                      2t+\sum_{s=i}^{j-1}\min(t,b_s).
\]
Indeed the signed cost of each step is at most its number of logical edges and at most its own lower price. Its preceding power satisfies (2). Hence (3) bounds every arm low and each individual chosen lower on the path. This only bounds the choices tested. It would be incorrect to promote it to a bound on every true maximum.

## Logical distance between marks

One useful infinite-graph form has a locally finite logical graph F with marked sites, each carrying a separate edge to a common apex outside F. Use bare or genuine weak intervals on all edges, with the margin and relative gap condition on edges of F, including the finite-prefix convention above. Assume independent paths between distinct marks closed at the apex miss every dyadic. Suppose for each fixed B the graph on the marks joining two when their access lows and their chosen-lower distance in F are all at most B has only finite components. Then for every fixed r the graph on the marks joining sites at **logical** distance at most r in F has only finite components. This implication is deterministic.

Otherwise choose a geodesic ray \(u_0,u_1,\ldots\) in an infinite component of the last graph. Use shortest logical paths \(P_i\) from \(u_i\) to \(u_{i+1}\) of length at most r. In a countable component choose the paths consistently, breaking ties by the sum of distinct binary edge weights so that common subpaths are unique. For instance number the edges and use distinct powers of two for the secondary cost. Two shortest paths that meet twice must coincide between the two meetings.

Nonconsecutive \(P_i,P_j\) do not meet. Otherwise the distances from \(u_i\) to \(u_j\) and from \(u_{i+1}\) to \(u_{j+1}\) sum to at most \(2r\) through a common site. One is then a shortcut in the mark graph. Adjacent paths share a possibly trivial initial portion viewed from their common mark. Trim that portion off each, using it as the private arm to that mark followed by its apex edge. The remaining middle portions concatenate to a simple ray. Each interior station step has positive length, since otherwise the adjacent overlaps would touch and two nonconsecutive paths would meet. Ignoring the first path's free end suffices.

Take \(t=r+1\). Every arm has signed cost at most t, with all pair tests valid. Apply (3) to arbitrarily long finite portions of this ray. Thus the costs of the entire arms and all intervening steps at the chosen lows are bounded by Q. The original consecutive marks have access lows at most Q and chosen-lower distance at most \(3Q\), contrary to the premise.

In particular this closes the logical-distance transfer in the small-gcd case of [the one-ended mark argument](one_end_marks.md#removing-the-extension-requirement-at-small-gcd) whenever the stated weighted premises hold. It does not by itself put power arms at all bivalents, certify arbitrary folds, or bound the degree of an atom.

## A finite use with different actual labels

In a physically realized graph below N take h labels and all proper simple paths between labels of logical length between two and k, with no internal label. Here a proper path has different endpoint labels. Each logical edge has the full menu assumptions above. A circuit returning to one label is tested directly. There is a set of
\[
                         O(kh\log(2k))
\]
nonlabel sites after whose exclusion every remaining such path of at least three edges satisfies (1) on its terms **even though it need not close to a circuit**. The same exclusion gives (2) for the chosen intervals of any short pair test on these paths, with signed cost bounded as in that test.

Indeed take a maximal family with disjoint logical interiors of paths whose menu sum contains an interval of signed cost at most k containing a power, including two. The [signed connector count](signed_connector_packing.md#interval-connectors) bounds the family by \(O(h\log(2k))\). Open interiors include all nonlabel sites of these paths. Across the chosen paths whole physical slots are private because no one-step path was admitted. Exclude all the interiors. On every remaining path the sum of the chosen intervals has signed cost at most k and misses the powers, giving (2) when its low is at least three. The proof of (1) would, in the event of failure, give an interval of excess at least zero in the true sum and hence containing a power. That is also forbidden by maximality. For terminals represented by short arms to the labels themselves, count their actual logical edges in k and use their chosen sums for the arm test. In applying (1) to the steps alone one may use the actual two exterior arm intervals as fixed end intervals.

In particular a long chain as above with arms of at most t logical edges leading to actual labels, with the spine disjoint from the labels and all arms disjoint off their labels and tips, can be tested in windows of \(k_*+1\) stations. Use \(k=t(k_*+2)\) in the exclusion. All pair tests in a window are short enough, even if the whole chain is much longer. A chain avoiding the excluded sites has the bound (3), for fixed t, on all its designated lows. This argument needs no factor depending on a largest physical price. A power on its own outside all the indicated intervals is a different obstruction and is not covered by this count.
