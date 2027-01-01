# Moving lower half with a subtractive error is enough

1 January 2027 UTC. Main conditional theorem. The indicated interval may be arbitrarily low relative to the true maximum. There is **no assumed parity pair** on that interval. This gives the logical circumference conclusion sought in [relative interval slots §7](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices), at an actual maximizing opening. This proof uses the earlier marked and whole-price comparisons with their stated dependencies. It is a written proof with finite component checks, not an end-to-end formal verification.

## 1. Precise form

Use an ordinary physical derivation strictly below the least one-defect order N, including infinity. Let M be the maximum number of logical steps of a real marker-free simple cycle at any opening of the derivation. Fix \(c>0,\ J\ge1,\ \delta>0,\ \gamma>0\). In a rigid opening X with a real simple cycle C of at least \(cM\) steps, let \(A_e\) be the actual price menu and \(p_e=\max A_e\) at a real edge e. The completed G is simple and 3-connected. Every slot has private open support and every visit uses its two true terminals, with all actual leads and joins included. Orientations do not change menus.

Call an edge fixed if it satisfies one of the following conditions.

* It has \(p_e\le J\), or offers the actual price one.
* It has an exact integer interval \([l,u]\subseteq A_e\) with \(u-2l\ge\delta p_e\).
* It qualifies for the fixed [exact donor comparison](../astra63/relative_interval_slots.md#2-the-comparison), with its fixed donor, ratio \(\theta>2\) and lower threshold.

There are constants \(T<\infty,\epsilon>0\) and a finite upper bound on M with the following property. Exempt any edges with both ends in a set of at most \(\epsilon M\) sites. At every nonfixed, nonexempt edge require just a nominal interval
\[
 \begin{split}
       &1\le l_e\le u_e\le p_e,\quad u_e\ge T,\qquad u_e-2l_e\ge\gamma u_e,\\
       &|A_e\cap I|\ \ge\ |I|/2-\epsilon u_e
                      \qquad(I\subseteq[l_e,u_e]\text{ an integer interval}).
 \end{split}                                                       \tag{1}
\]
Then M obeys the bound. One may restrict the count test to odd cardinalities at least \(\epsilon u_e\), after decreasing \(\epsilon\). The loss on shorter intervals is trivial and deleting a single site treats the other even cardinalities. The constants have not been evaluated.

The test allows the upper end to be negligible compared with \(p_e\). Prices in the omitted part of a menu are **not** artificially capped for a whole-body comparison. No bound on terminal prices at the root, logical order, number of price scales or repeated labels is assumed. The finite threshold T is chosen at the fixed data. On all tests of [the two nominal types in the earlier ceiling](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices) one can absorb smaller scales at the end of this proof, as detailed in §7.

Suppose the conclusion fails. Choose a denial sequence with \(M\to\infty\), \(o(M)\) exceptional sites, \(h=\min_F u_e\to\infty\) and losses uniformly \(o(u_e)\) on the unpaid family F. Empty F already contradicts [marked slot loss](../astra63/marked_slot_loss.md), deleting exceptions and marking their ends. All asymptotic arguments below work on the selected sequence and its subsequences.

## 2. Arithmetic on a whole private path

On a cheap edge or a price-one choice take its minimum singleton \([l_e,u_e]\) with \(u_e\le J\). On each fixed expensive edge take its exact interval, including on a donor edge. The latter has \(u_e\ge\theta l_e\). These choices are genuine submenus of the original prices. Use donor replacement **only** for applications of the marked bound. There is a fixed \(a>0\), which we decrease below one, with
\[
                        u_e-2l_e\ge a u_e
\]
on all nonsingleton tests, taking the positive alternatives before calling an edge expensive. For a logical path Q of length q in nonexceptional edges containing at least one F edge, write
\[
        W(Q)=\sum_Q u_e,\quad L(Q)=\sum_Q l_e,\quad
        B(Q)=\sum_Q\big(A_e\cap[l_e,u_e]\big).
\]
The sumset uses the fixed logical path once. If \(q<\kappa W(Q)\) for a sufficiently small **fixed** \(\kappa>0\), then
\[
 W-2L\ge aW-(1+a)Jq\ge aW/2,\qquad
          |B(Q)\cap I|\ge |I|/2-o(W)
                                 \quad(I\subseteq[L,W]).          \tag{2}
\]
For example \(\kappa=a/(4(1+a)J)\) suffices. The fixed fraction in this length test is important.

To check the count, let \(b_e\) be the maximum number of consecutive missing sites of a summand in its nominal interval. On F it is \(o(u_e)\), and it is zero on the other terms. Thus \(B_0=\sum b_e=o(W)\). Trim the target by \(B_0\) at both ends, taking trivial loss if it is too short. An integer interval inside a sum of integer intervals is a sum of subintervals. Allocate its span first, then its left-end displacement in the remaining capacities. Expand each assigned subinterval on either side within its nominal interval by up to \(b_e\) sites. This makes it nonempty in prices, including when the assigned interval was a missing singleton. Its sum with the other enlarged intervals still lies inside the original target. Excess cardinality is superadditive for nonempty sets of integers. On each F term it supplies at least half the assigned span minus its \(o(u_e)\) loss and one rounding unit. The F count is at most \(W/h\). Other terms supply their entire assigned span. This proves (2).

If all F upper ends on Q are at most P and \(W/P\to\infty\), there is also a true arithmetic progression in \(B(Q)\), of difference one or two, with endpoints
\[
                             L+o(W),\quad W-o(W).                 \tag{3}
\]
Indeed the used minima and maxima differ from L,W in total by \(o(W)\). Ignore the fixed singletons in the width count. Split any exact interval longer than P numerically into interval increments of diameter at most P, keeping its fixed translation. Each F term of both parities has difference gcd one, since its relative count on the nominal interval is at least \(1/2-o(1)\). Each one-parity term misses just \(o(u_e)\) sites in that parity and has difference gcd two. All nonconstant terms have excess cardinality at least a fixed fraction of their diameters. The total diameter is a fixed fraction of W by (2). If the gcd-one terms carry at least half the diameter, [uneven interpolation](../astra63/uneven_sumsets.md) gives a full interval on them with endpoint losses \(O(P)\). The others add by overlap. Otherwise divide the one-parity terms by two after translation and interpolate. The resulting step-two interval has width comparable to W. If there is a gcd-one term, two opposite-parity choices in it produce an ordinary interval losing at most \(O(P)\) at either end. Add the remaining terms by overlap. Without such a term use the step-two interval directly. Numerical subdivision of an exact interval selects just one price on its old traversal after summing. These arguments prove (3) even with arbitrarily large upper ends on the **fixed** terms.

## 3. Sparse short paths, using their own assigned costs

Use a balanced bridgeless support R with no isolated vertices in X, of m edges and cycle rank \(g=O(m/P)\), for \(P\ge h\). A balanced support has one fixed actual realization whose cycles are all even, as in [the selection lemma](balanced_support.md). Its total physical realization length is \(O(m)\). It need not be connected. Suppose we have private paths from distinct support sites to other support sites or z external labels, with separate start and destination roles, no other support or label visits, and disjoint except at common destinations. No support edge is used. Each path is in nonexceptional edges through F with assigned F upper ends at most P.

If the list has \(k=\Omega(m)\) and \(z\le k/100\), then, on a subsequence, **at least \(k/2\) paths have \(q\ge\kappa W\)**. Here and throughout \(\kappa\) is the fixed number in §2, independent of the incoming support constants. To prove this suppose a sublist of at least half violates that length inequality. Use (2) on those paths. After subselection, at least half of this sublist has \(W=O(P)\) or at least half has \(W/P\to\infty\) uniformly. In the first case separate by whether \(B(Q)\) uses both parities or one parity only.

* With both parities apply [two parities §1](two_parities.md#1-statement-and-arithmetic) with nominal upper end W and lower end L. It gives at most \(z+o(m)\) starts.
* With only one parity, (2) says all but \(o(W)\) sites of that parity are present. Apply [one parity §1](one_parity.md#1-physical-lemma), first type, for the same bound.
* For \(W/P\to\infty\) use (3), taking the single parity of a step-two progression, or the even prices of a full interval. It gives the second type of [one parity](one_parity.md), again with at most \(z+o(m)\) starts.

Since \(k/8>z\) with a margin proportional to m, every case is impossible.

For the **initial** support take the real cycle C realized at true minima with no parity requirement, \(m=|E(C)|\asymp M\) and total realized length \(O(m)\) by [minimum pricing](../astra63/cardinality_prices.md#1-statement). No price cap is needed. Split the same short sublist by \(W=O(M)\) versus \(W/M\to\infty\). In the former case use the first two tests above with \(P=M\), applying [the initial-cycle clause](one_parity.md#5-the-one-initial-cycle) when necessary. For the latter, lose at most one arrival per external label to ensure another arrival there. Each remaining path can be included in a simple cycle with C portions, using a mate to the same outside label if needed. The sum of its **true** maxima is at least W. By [real clipping](../astra63/clipped_routes.md#1-scope) every such path has some whole slot of true maximum divided by M tending uniformly to infinity. Apply [the supermacroscopic test](price_passes.md#3-prices-above-the-logical-scale) to these paths. As in [all prices §2](all_prices.md#2-inputs-with-their-uniformity), it costs \(o(m)\) plus at most two losses per external label. This proves the short-path assertion also initially. All tests above used one common real support and actual physical choices in the indicated arms.

## 4. The admissible systems

Let \(C_0\ge1\) be the marked-loss constant on fixed edges including the guarded comparisons, and take
\[
                0<\sigma<10^{-7}/(1+C_0).
\]
Choose a fixed large K as in §6. In each finite example maximize the number m of support edges over the following systems.

1. R is a balanced, bridgeless, nonempty real subgraph of X without isolates, with a fixed realization of total length at most \(Km\). A domain U contained in X omits the exceptional edges. It has at most \(\sigma m\) marks Z including all present marker ends. Every nonmarked vertex of U has its original full G star. At most \(\sigma m\) vertices of R are absent from U.
2. The unpaid edges of U have \(u_e\le P\) for some \(P\ge h\). Require
   \[
                  gP\le Km,\qquad |E(R)\cap F|\le Km/h.         \tag{4}
   \]
   The realization of R need not use the nominal intervals. R may have edges outside U.
3. Also allow the special initial system from §3, consisting of C and the whole opening minus the exceptional edges with their ends and the marker ends marked. It need not satisfy the price cap, parity or (4).

The maximum exists since m is a bounded integer on each member, and \(m\ge cM\). In the ordinary type \(g=o(m)\) by (4), so \(|V(R)|\ge m-o(m)\), and \(|V(R)|\le2m\). In both types \(R\cap U\) has only \(o(m)\) F edges, using [clipping](../astra63/clipped_routes.md#1-scope) on C in the initial case. Add their ends to the marks temporarily to form \(Z_0\). Then
\[
             |Z_0|\le \sigma m+o(m),\qquad
      B=V(R)\cap(V(U)-Z_0),\quad |B|\ge (1-2\sigma)m-o(m).
\]

## 5. A single activation, at all levels

Apply [the nested linkage](nested_linkage.md) in U with marks \(Z_0\), base B, and levels on F given by **assigned upper ends** \(u_e\), grouped into increasing dyadic bands \([s,2s)\). The maximum linkage rank r there satisfies \(r\ge m/(4(1+C_0))\). Indeed a minimum separator from B to sites incident to F, including inward endpoints of edges to marks, leaves the surviving B components with only fixed edges needed at their unmarked stars. Keep these components with all incidences to the marks and separator, marking these latter sites. By [marked loss](../astra63/marked_slot_loss.md)
\[
                 |B|-r\le C_0(1+|Z_0|+r).
\]
Original connectivity supplies the three-neighbor condition, and actual donor copies if needed are used only in this marked comparison, with the original order guard.

The lemma at \(\xi=10^{-5}\) gives \(k=\Omega(m)\) private paths with distinct starts. These are either disjoint B paths or at least \(r/8\) arms to at most \(|Z_0|+\xi r\) labels. In the latter case \(z\le k/100\). The interiors miss every site of R, since any retained site there outside B is marked. No R edge can occur, since such a path would be a single F edge with both ends marked. Each path has a highest band s of its own, and the entire path belongs to an available graph \(U(s)\) with all F upper ends below \(2s\). These graphs are nested as s increases, and each needs only \(O(m)\) marks. It is this **simultaneous** statement that prevents a factor equal to the number of bands.

Apply §3. Keep the at least \(k/2\) paths with \(q\ge\kappa W\). For each label outside R put aside a path of smallest band among these retained arrivals as its mate. This loses at most z starts. Thus all proposed additions and all reserved mates satisfy \(W\le q/\kappa\). Some band s has at least
\[
                              d\ge m/\sqrt{s}                    \tag{5}
\]
remaining starts, since the sum of \(1/\sqrt{s}\) over dyadic s from \(h/2\) tends to zero. Use all d of that band. They have at least \(\kappa s\) logical steps each. Include the reserved mate at every used external label. Every added path belongs to \(U(s)\), including the mates by the nesting. There is no promise of such an inclusion for an arbitrary path chosen independently of the linkage.

## 6. Contradiction at the same constants

In the capped case \(s\le P\le Km\), so \(d\to\infty\) and \(g/d\le K\sqrt{s}/P=o(1)\). In the initial case the paths are C-ears or arms paired into C-ears at a shared label. They have at most M steps by a real cycle, so \(s\le M/\kappa\) and again \(d\to\infty,\ g=o(d)\).

Use [the balanced support selection](balanced_support.md) on R and the additions of §5. Choose fixed prices on each new slot from its restricted menu. The one possible parity change on C uses an actual price of additional cost \(O(M)\) by the last paragraph of that lemma. Let \(c_1>0\) be its absolute retained fraction. The new balanced support \(R'\) need not contain R. For its edge count \(m'\) and rank \(g'\),
\[
    m'\ge c_1\kappa ds\ge c_1\kappa m\sqrt{s},\qquad
    g'\le g+2d\le 3d,\qquad
    g'(2s)/m'\le 6/(c_1\kappa).                                 \tag{6}
\]
Each retained new path is whole and has tested price sum at most its logical length divided by \(\kappa\). Thus its realized cost has that bound too, apart from the single initial correction. All old edges together have realized cost \(O_K(m)=o(m')\). We have
\[
     \text{realized length of }R'\le m'/\kappa+o(m'),\qquad
                     |E(R')\cap F|\le m'/(\kappa h)+o(m'/h).
\]
For the second bound, each new F edge uses at least h of the assigned price sum. For old edges use (4). On the initial C use \(O(1+M/h)\) by clipping. In this growth case \(h\le2s\le2M/\kappa\), so the additive constant is absorbed.

Take the domain \(U(s)\) from §5, cap \(2s\). Its \(O(m)\) marks and all possible missing sites of old R cost \(o(m')\). New sites of \(R'\) are present in this domain. We may fix, before maximizing,
\[
                    K=100\big(1+(c_1\kappa)^{-1}\big).
\]
Then all the bounds of §4 hold again at the **same** K and \(\sigma\). Since \(m'/m\to\infty\), this contradicts maximality. This proves §1. Only one application of the growth argument was necessary. The choice of the fixed short-path threshold \(\kappa\) came from the additive margin before making any support comparison.

## 7. The original ceiling comparison

In [relative interval slots §7](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices) let the nominal scale be \(r_e=l_e\) in the donor alternative, \(r_e=p_e\) in the true-maximum alternative. The hypotheses there give respectively
\[
 \begin{array}{lll}
    u_e\ge(\theta+\Delta)l_e,&
       u_e-2l_e\ge(1-2/(\theta+\Delta))u_e,&r_e\le u_e,\\
    u_e-2l_e\ge\gamma_0p_e,&
       u_e-2l_e\ge\gamma_0u_e,&r_e\le u_e/\gamma_0 .
 \end{array}
\]
Thus choose the smaller positive margin first. A sufficiently small error in units of \(r_e\), on all odd windows of length at least that same fraction of \(r_e\), gives (1) at the required tolerance on the large terms. To handle \(u_e<T\) decrease the tolerance further so singletons are required and their loss below half is less than \(1/2\). Every price in those nominal intervals is then real. They meet the original fixed choices by their proportional margin or the exact donor comparison, including its lower threshold. The constant \(C_0\) in §4 already includes these choices, so this last decrease is not circular.

Consequently at the opening realizing M the exact half requirement in **both** nominal alternatives can be replaced by a small uniform subtractive loss. One sufficiently small window size per price band is also enough. After fixing the tolerance \(\epsilon\) of §1, take a common odd size b within each doubling class, with \(1\le b\le\epsilon u_e\) throughout that class. Test every placement of that size with loss at most \(\epsilon b/2\). Split any longer interval into consecutive b-site windows and a remainder of fewer than b sites. The total loss is at most \(\epsilon u_e/2+b/2\le\epsilon u_e\), also for shorter intervals. One can take b a fixed positive fraction of \(r_e\) on all sufficiently large bands by the displayed comparisons. At smaller sizes keep the singleton rule. This form may require a smaller chosen fraction than the original exact-intersection calculation. The new proof replaces the old downward recurrence by the simultaneous linkage and the largest-support contradiction. It proves a conditional bound on M. It gives no universal numerical threshold, no claim that (1) holds on all genuine slots, no assertion about every sparse-damage graph of order n in the cited result, and no solution of a finite first failure.

The [true-price neighborhood version](nominal.md) uses less information at a different point. It needs only a fractional neighborhood of one power at the true scale, even when the tested interval lacks positive excess. The present version lets the tested scale be arbitrarily small relative to the true maximum by using positive excess of the **nominal** ranges.
