# Nested marked returns at every affordable length

2 January 2027 UTC. The [two-cost balance](ear_volume_balance.md) pays for rebuilding a whole ladder before using its marks. Here we only rebuild small parts of geodesics, using the [compact bypass payment](radial_private_bypass.md) and [geodesic mark activation](radial_geodesic_marks.md). A direct rank argument gives the requisite distance without controlling the actual size of a ladder. It is related to [the physical movement test](shared_anchor_rank.md), with the difference that all the short logical paths here are capped solely from above. Large savings are allowed.

## 1. Rank on any nested matching

Let T be an unweighted graph with marker edge e. Let P be a path in \(T-e\) between the ends of e, of length m. Mark some other links, and suppose every terminal path in \(T-e\) of length at most U has fewer than k marks. Take a matching of l marked P ears of length at most t with disjoint interiors and mutually distinct tips. Require
\[
                           2m+(2k+1)t\le U.
\]
Suppose the tips have order
\[
              a_1<a_2<\cdots<a_l<b_l<\cdots<b_2<b_1,
\]
and ear i joins \(a_i,b_i\). At each P site x count \(r(x)=\#\{i:a_i<x<b_i\}\). Then
\[
                   \boxed{|r(x)-r(y)|\le(2k+2)d_T(x,y)}          \tag{1}
\]
even when e is allowed in the distance. There are no exceptional vertices. In particular if this is a genuine [rigid occurrence](radial_affordable_rigid.md#5-transferring-the-rank-and-the-short-route-charge), the same inequality holds with \(d_X\) on the right, since T distances at unit weights can only be shorter by projection.

To prove (1), the P edges change rank by at most one and e has rank change zero. Consider any ordinary P ear W of length w, which may itself have no mark. Length above m is immediate, since l is at most m. Orient P with the earlier W tip x and the later y, reversing the P order and the ear coordinates together if needed so \(r(y)>r(x)\). There are at least \(r(y)-r(x)\) marked ears with \(x\le a_i<y<b_i\). Drop the one possible equality at x and all that meet the open part of W, at most \(w-1\) further losses by disjointness.

If \(2k\) are left, take that many, in order **from innermost to outermost**. Follow P to x, W to y, then follow P forward to the first selected right tip. Traverse that ear to its left tip, follow P backward to the next selected left tip, cross to its right tip and continue alternating. At the last right tip continue forward to the terminal end. The left joins are disjoint inside \((x,y)\) and the right joins disjoint after y, including the approach and exit. All open parts miss the other used routes. This gives a single simple terminal path, of length at most \(m+w+2kt\le U\), with at least \(2k\) marks. This is impossible. Thus \(r(y)-r(x)\le w+2k\). Split any shortest path at successive P visits to deduce (1).

## 2. All disjoint marked ears

For a packing of N vertex-disjoint marked P ears through price t, the closed tip intervals have a disjoint subfamily of size less than k. Indeed k disjoint substitutions would give too many marks on P at cost at most \(m+kt\). Hence fewer than k P sites hit these intervals by the earliest-ending rule. If \(N\ge4k^2\), some hit has at least \(N/k-1\) intervals crossing it strictly, since at most one ear has this hit as tip.

In the order of increasing first tips there is no subsequence of \(2k+1\) increasing last tips. Such ears would give a direct zigzag terminal path, starting at the first left tip, joining the first two right tips, then the next two left tips and continuing to exit at the last right tip. The joining intervals and flanks are disjoint by monotonicity, and the cost is at most \(m+(2k+1)t\). Group by the longest increasing length ending at each record. Some strictly decreasing sublist has length at least \(N/(4k^2)\). Its rank in §1 reaches at least that number at the hit and is zero at the ends.

Now use the hypotheses of [the geodesic estimate](radial_geodesic_marks.md#1-statement), including \(m\le U/20\). Let v be the physical order of this rigid occurrence, taking \(m\ge n^c\) at some fixed \(c>0\). Use \(D\ge n^a,\ U=D^{1-o(1)},\ k=n^{o(1)}\), and \(\chi=q^2/(2q-1)\). From the diameter bound with [the occurrence order](radial_geodesic_marks.md#5-the-price-is-paid-inside-the-occurrence) we get
\[
               \boxed{N\le D^{o(1)}\big(1+vD^{-\chi}\big)}       \tag{2}
\]
at **every** t with \(2m+(2k+1)t\le U\). This conclusion has no power loss in t. The physical supports of the lifted matching could be large even when the rank is large. They were used for the logical path count only.

## 3. Returning to the denial at one real arm

Use the assumptions of [the balanced test](ear_volume_balance.md#1-statement), with all the corresponding compact repair and metric inputs above. In particular the initial true two-contact opening has a terminal maximum at least \(D\ge n^a\), yet has no consecutive interval of width \(k=n^{o(1)}\) through D. For every sufficiently small fixed \(\epsilon>0\), one obtains a descendant at \(d\ge D^{1-\epsilon}\) with a logical terminal path of length \(m\ge d^{1-\epsilon}\), and one of the following.

* **Local order.** The actual physical order of the occurrence there satisfies
\[
                              v\ge m\,d^{\chi-\epsilon}.        \tag{3}
\]
* **Private arms.** The [private-arm conclusion](radial_affordable_descent.md#1-result) holds on \(\Omega(m)\) starts, with the changes below. The number of labels is \(O(m d^{-\rho+o(1)})\) with \(\rho=\epsilon/4\). All arms are genuine, each having a unit pair, fewer than k nonbare links, and all its prices individually extend with common flanks below d. There are \(O(k\ln(2k))\) complementary prices on each and \(O(1)\) with both terms through \(d^{\rho/2}\). The simultaneous arithmetic lists of that proof retain all the options on the individual arms.

Here is the deduction. Use the descent parameters J, \(\eta,\lambda\) of [the prior proof §2](ear_volume_balance.md#2-the-two-costs) unchanged. Replace its t by
\[
                      t=\lfloor d^\theta\rfloor,\qquad
                             \theta=\frac{q}{2q-1}.
\]
In particular \(\theta<2/3\). At the current call \(m\asymp d^{1-\lambda}\) and \(U=d^{1-o(1)}\), so (1)–(2) apply with the current d. If the packing in that proof has \(N\ge m d^{-\rho}\), (2) implies (3) for all large d.

Otherwise [the residual cover](ear_residual_cover.md#6-interaction-with-the-bare-approach-and-first-deletion-test) applies exactly with this t, giving \(O(m d^{-\rho+o(1)})\) labels. In the case of a linear number of private single-site tests use the [connected moving bound](radial_moving_hubs.md#1-the-count), rebuilding the physical occurrence with its true shortest bypass as in [the localization](radial_geodesic_marks.md#5-the-price-is-paid-inside-the-occurrence). The same projection into T bounds the distance from below in the new host. Its low count is subpower and the tests have diameter \(d^{o(1)}\) before deletion. Thus
\[
                   v\ge m\,d^{q\theta-o(1)}
                           =m\,d^{\chi-o(1)} .
\]
This gives (3) again. In the remaining arm case use [the same true-price extension](ear_volume_balance.md#3-the-arm-price-at-the-larger-logical-cutoff), costing only \(o(d)\) in the frozen flanks even at the new t. If the expensive links do not give the next private descent, the surviving arms have total maximum at most
\[
                         t+k d^{1-\eta}=o(m).
\]
Thus the whole menu and the two stated price counts transfer there without a further change. The descent still lasts fewer than J transitions.

For \(b_0\) initial tests with disjoint open interiors, if a fixed positive fraction exhibit (3), summing on the true interiors gives
\[
                       n\ge b_0 D^{1+\chi-O_q(\epsilon)} .
\]
At the [single-turn family](radial_apex_arms.md#1-statement-at-a-growing-turn), under that same fraction hypothesis, this becomes \(n\ge D_{\rm turn}^{2+\chi-O_q(\epsilon)}\), by choosing D a sufficiently small fixed positive multiple of the turn. The order bound is an alternative. It does not eliminate the private-arm outcome.

[The nested matching controls](radial_nested_check.py) and their [receipt](radial_nested_check.txt) test the simple zigzags after deleting all ears meeting the auxiliary crossing, and the marker-preserving edge extension, separately on finite graph fixtures.
