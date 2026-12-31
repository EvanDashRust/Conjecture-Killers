# Half density on every interval above the logical scale, with no width hypothesis

31 December 2026 UTC. Proposed written theorem. The [earlier all-window theorem](uniform_windows.md) uses the price menu's own width as part of the cutoff. For proper ordinary bodies and genuine slots this note **removes that term altogether**. The two main changes are cutting at **diameters** on a maximizing tree, and testing the partial prefix on a single line of descent. At a large fork the reflecting menu can have arbitrarily larger maximum than the requested prefix.

## 1. Scale and conclusion

Use a genuine ordinary derivation or finite family of such derivations strictly below the one-defect minimum N. Use \(K\ge3\) for the maximum sum of true slot minima on one logical circuit throughout the family, so \(M\le K=O(M)\) by [minimum pricing](cardinality_prices.md). Use **proper raw occurrences** and genuine whole nonbare slots. In particular each such raw has a genuine exterior in its parent, of cost at most K at minimum. Include also genuine raws with their own numerical bound \(E\le C_0K\), as discussed in §8. No statement about an arbitrary wide raw root with no exterior or excess bound is needed.

Let A be such a menu, \(p=\max A\). For each fixed positive integer r, every interval of length at least \(C_r K\) in \([0,p]\) contains r consecutive actual prices of A. Uniformly on integer intervals \(I\subseteq[0,p]\) of length T with \(K=o(T)\),
\[
                          |A\cap I|\ge T/2-o(T).                \tag{1}
\]
Length is the difference of the endpoints. In particular if B is another such menu of maximum q and \(K=o(T),\ T=O(\min(p,q))\), then
\[
              |I\setminus(A+B)|=o(T)
                    \quad (I\subseteq[0,p+q],\ |I|=T+1).       \tag{2}
\]
This last conclusion is for a numerical sum. A closing test must still exhibit one physical path or circuit on which the choices are independent. No positive signed excess in an individual menu is assumed or deduced.

## 2. Inputs and the diameter cut

We recall the precise upstream estimates.

* On any terminal template at a proper raw or in a slot, exposing its immediate raw children gives \(u+\sum A_i\). Here u is the number of actual unit steps. All children are proper. For an individual template,
\[
      u+\sum d_i=O(K),\qquad
         \sum_{i\ \text{outside at most J terms}}p_i=O(K)       \tag{3}
\]
  for constants independent of the template, \(d_i=\min A_i,\ p_i=\max A_i\). Use the **raw-term** applications of [clipping §§2–3](clipped_routes.md) on a terminal path or on the circuit containing the slot. There are only \(O(K)\) logical steps. Unit joins beyond these steps cost at most the number of raw terms, and each individual raw minimum is at most K. A whole slot has minimum at most K. A proper raw maximum satisfies \(p\le R=O(K\log^C(2K))\) by [near-linear prices](nearly_linear_prices.md). Also every proper raw of maximum \(p\gg K\) has at least \(p/2-o(p)\) prices by [the full half estimate](half_linear_prices.md#1-results). The notation \(\gg\) in this note means that the ratio tends to infinity.
* An individual proper raw of maximum at least \(C_r K\) has r consecutive prices at cost \(O_r(K)\). This follows from [cheap consecutive prices §3](cheap_consecutive_prices.md#3-location-on-the-common-scale) since \(M\le K\le C M\). A bounded K with arbitrarily large price is excluded by the price bound. Only a fixed r will be used. We need the statement at the low end, before taking a sum of any number of terms.
* On following one chosen raw child, use the full movement menu U of actual costs outside it over all templates using it, with the other terms independently traversed. Its maximum \(\Delta\) satisfies \(p_{\rm child}+\Delta\le p_{\rm parent}\), even for a nonmaximizing choice on the descent. A plain step has two unit leads only. A nonplain movement has \(|U|-1\ge c\Delta\) by [ordinary movement counting](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus). Either it has a unit difference or its maximum is bounded and it offers a difference of two, by [the thin case](half_linear_prices.md#2-the-total-cost-of-small-movements). The rigid transitions below always use a maximizing template. The only possibly nonmaximizing choices are parallel, where the movement consists just of the other terms and unit joins in the chosen alternative. With another raw present the unit and count statements follow by summing, and without one this is a plain step. Thus no maximizing-child requirement has been transferred to a different rigid route. Nested substitutions add the chosen movements on one actual terminal passage.

Choose a maximizing traversal tree as in [uniform windows §2](uniform_windows.md#2-a-cut-at-any-price). At a formal slot root record the joins and all actual raw terms. Use a threshold \(D\ge K\), and process only raw nodes of maximum above D, in postorder. Each antichain gives, by fixing all outside choices at maxima, the inclusion
\[
                     p-L+\sum_i (A_i-d_i)\ \subseteq A,
                      \qquad L=\sum_i(p_i-d_i).                 \tag{4}
\]
In particular no accumulated bill for the possibly numerous minima is charged. Here i runs over the current antichain.

Replacing processed large children by their parent does not decrease L, by inclusion on the maximizing template. Its increase is at most \(u+\sum_{\rm small}p_i+\sum_{\rm large}d_i=O(D)\) by (3). An empty first step obeys the same estimate. At the end we have reached at least \(p-O(D)\), also for a formal slot root left unprocessed. Consequently for every \(0\le z\le p\) one can arrange
\[
                                z-O(D)\le L\le z .              \tag{5}
\]
No bound on antichain size has been used.

For a requested run in \([a,a+t]\) use \(z=p-a\) and \(D=C_r K\) with the threshold of the cheap run input. For t a sufficiently large multiple of this D, the antichain is nonempty. Translate the low run of any one term in (4), minimizing all the other terms. This proves the first assertion of §1. In particular the maximum gap within either parity is \(O(K)\), counting endpoint losses, when the entire menu is sufficiently long. No prefix estimate from the rest of this proof enters the run argument.

## 3. Reflections when the row is much longer than the shifts

The following version of [the prefix reflection observation](width_prefix_half.md#2-an-observation-on-a-single-row) is needed. Take integers \(m\ge cT\), some fixed \(c>0\), and \(Y\subseteq[1,m]\) with
\[
             |Y|\ge m/2-o(m).
\]
Suppose every interval of length \(\epsilon T\) in its range contains r consecutive members for each fixed \(\epsilon>0,r\), eventually. Suppose \(R_0\subseteq[1,2T]\) has the following density pattern. For all sufficiently small fixed \(a>0\), each of \([aT,2aT]\) and \([32aT,64aT]\) contains \(\Omega_a(T)\) of its distances. For \(x\in Y\) count the \(r\in R_0\) for which some \(y\in Y\) makes \(x+y+2r\) dyadic. The following two conditions together are impossible:
\[
  \max_{x\in Y}\#\{r\text{ counted at }x\}=o(T),\qquad
  \sum_{x\in Y}\#\{r\text{ counted at }x\}=o(T^2).              \tag{6}
\]

For \(m=O(T)\) use the cited observation directly. Otherwise pass to \(m/T\to\infty\). Choose \(u=\Omega(m)\) such that every suffix of \([1,u]\) contains at least half its length minus \(o(m)\) points of Y. As in the original argument, maximize \(|Y\cap[1,v]|-v/2\) over \(0\le v\le m\). If the maximum is \(o(m)\) take \(u=m\), and otherwise take u at a maximum of order m after subselection.

Choose a power D with \(u-o(m)\le D\le(2-c')u\) for a fixed positive \(c'\) on a subsequence. Indeed take the least power at least u unless its ratio tends to two, in which case use the preceding power. By the sum condition in (6) keep \(\Omega(T)\) distances with \(o(T)\) collisions each, uniformly. Let \(r_0\) be their least element, put \(t=D-2r_0\), and form
\[
       C=\{2(r-r_0):r\text{ retained}\},\quad
       H=\max C,\quad k=|C|-1,\quad g=\gcd C.
\]
Thus \(H=\Theta(T)\), \(k\ge\beta T\) for fixed \(\beta>0\), and g is bounded. Put
\[
          J=[1,u]\cap(t-[1,u]),\qquad Z=J\setminus(Y\cup(t-Y)).
\]
The interval J has length \(\Omega(m)\) and is a suffix, or misses at most \(o(m)\) sites at the upper end. It is invariant under reflection about \(t/2\). Thus \(|Z|=o(m)\), since \(Y\cap(t-Y)\) on J has size \(o(T)\). The loss here may exceed T.

Take a sufficiently large constant A depending only on \(\beta\). Some subinterval I of J of length \(AT+O(1)\) has \(|I\cap Z|=o(T)\), by partition and averaging. Let \(a_0\in Y\) lie in its first T sites. Choose \(b_0\in Y\) with \(t-b_0\) in its last T sites and \(g\mid t-a_0-b_0\). These choices are available by the local run hypothesis on I and its reflection. Increase A sufficiently that
\[
             t-b_0-a_0\ge(v+2)H,\qquad
                         v=\lceil12H/k\rceil .
\]

As in [half addition §1](half_addition.md#1-the-finite-estimate), make \(\Omega(T)\) increasing C-walks from \(a_0\) to \(t-b_0\) by fixing a sum with \(k^2/(2H-1)\) or more ordered representations as two nonzero entries of C, using those two entries for the first and last steps. Use one common middle walk of the remaining length, composed of repetitions of H and at most \(2v+1\) other positive entries of C. Its existence is the integer interpolation calculation there. Here the total number of steps is bounded in terms of A and \(\beta\). First steps are different, last steps are different, and positions at each particular internal step are different across walks.

All but \(o(T)\) walks have every internal point in Y. To see this, a first exit at an internal point is either in Z or is \(t-y\) with \(y\in Y\). In the latter case for step \(c=2(r-r_0)\) from \(x\in Y\) one has \(x+y+2r=D\). For the varying first step this costs \(o(T)\) by (6) at \(a_0\). At any fixed middle step it costs \(o(T)\) by the retained-distance condition, since the starting points are distinct. The Z losses at each step cost only \(o(T)\) as well.

Finally for every walk still present the last step from \(x\in Y\) has \(x+b_0+2r=D\). Its r varies injectively across all those walks. This contradicts (6) at \(b_0\). Only the numerical walk argument repeats increments. Each forbidden equality is tested on a single pair of prices at a single distance.

## 4. One partial child and a cutoff for expensive steps

We first prove (1) for a prefix of a proper raw. Work at scales \(T\gg K\). We will use the following auxiliary assumption at the scale under test:
\[
  \text{every proper raw of maximum at least }2T
       \text{ has at least }T/2\text{ prices through }2T .       \tag{7}
\]
Section 7 removes this assumption by choosing the last bad scale. All count comparisons below use the same derivation family.

Start at a proper raw of maximum at least T, requesting prices at most T. Maintain a current target t. Fix a small constant \(\epsilon>0\). Stop immediately if \(t<\epsilon T\). In a rigid body use one maximizing terminal template. At a parallel node choose the unique alternative of maximum at least t if there is just one. If both reach t, call it a fork and toss a fair coin. In the chosen template the actual minimum cost is \(O(K)\) by (3), less than t for a continued step. Start all children at their minima and fill targets greedily in a fixed order up to their maxima until the target including the units is t exactly. This is integer capacity filling. It does not require a path at each target.

There is **at most one** partially filled child, with \(d_i<t_i<p_i\). Continue just there. For the full children use their entire menus. For the others take their minima. If no partial child is present, this is a terminal calculation. The actual template at each continued step supplies all specified choices simultaneously. For a transition define its reference charge f by paying all its other children at minimum, with all the real units. Write \(F_v\) for the sum of these charges before reaching v. Then
\[
                    0\le f\le t-t_{\rm next},\qquad
                           0\le F_v\le T .                     \tag{8}
\]

Fix any \(\delta>0\). On **every** possible ray only \(O_{\delta}(1)\) nonplain transitions have \(\Delta\ge\delta T\). We give the details because the entire movement, including other templates, is needed.

Consider such a movement. For \(\delta T\le\Delta\le C T\), take its whole menu. This has maximum \(O_C(T)\), excess cardinality \(\Omega_\delta(T)\), minimum \(O(K)\) and a unit difference by §2. Fix C sufficiently large relative to J in (3). If \(\Delta>CT\), take a template attaining \(\Delta\). Its raw children other than the continuing child must include one of maximum at least \(2T\), by (3). Set every other outside price on it to its minimum. Take this sibling's whole prefix through \(2T\), which has at least \(T/2\) entries by (7) and a cheap unit pair by §2. The resulting movement subset has the same four bounds.

Such movement subsets add independently along the ray. If there are at least h, for a sufficiently large **fixed** h, use exactly h of them. Close the starting raw at a genuine exterior of cost at most K, terminate with the last chosen child at minimum, and use the reference charges for all intervening unselected movements. Thus the cost outside the h menus is at most \(T+2K\). By [integer interpolation](uneven_sumsets.md#an-uneven-sumset-test) their sum contains every integer between its extrema except for losses of \(O_{\delta,C}(T)\) at the two ends, with constants independent of h. Indeed height is \(O_C(T)\) and total diameter divided by total excess cardinality is bounded by a constant depending only on \(\delta,C\). The sum of the h minima is \(O(hK)=o(T)\) and the total diameter is \(\Omega_{\delta,C}(hT)\). Taking h large enough makes the upper end after restoration greater than twice the lower, and at least four. This yields a real dyadic cycle. This proves the transition bound.

## 5. All remaining nonplain costs

For fixed \(\epsilon\), on the same rays,
\[
 \lim_{\delta\downarrow0}\limsup
        T^{-1}\sum_{\substack{\text{nonplain transitions}\\
                                \Delta<\delta T}}\Delta=0.      \tag{9}
\]
The inner limit is along the proposed sequence, with the supremum over realizations. Suppose otherwise, taking \(\delta\to0\) slowly along a contrary subsequence with total at least \(\lambda T\). Discard the final transition if its child target is below \(\epsilon T\). This loses at most \(\delta T\) from the sum. Fix \(0<\theta<\epsilon/100\). Group the remaining steps consecutively by their initial reference coordinates in bins of width \(\theta T\). By (8) there are boundedly many bins. In some one, the counted steps have total \(\Omega_{\epsilon,\lambda}(T)\). Use the segment from the first counted step to the last counted step in that bin. The reference cost on this segment is at most \((\theta+\delta)T\). The last child has maximum \(p'\ge\epsilon T\).

If the steps with a unit pair carry a positive fraction of T, select just enough such steps to have total maximum between \(\theta' T\) and \((\theta'+\delta)T\), with fixed \(0<\theta'\le\theta\) small enough. Apply interpolation to their full menus. The excess cardinalities are linear in the maxima, so the endpoint losses are \(O(\delta T)\). There is an interval of width \(\Omega(T)\) with both ends at most \((\theta'+\delta)T\). If instead the steps without a unit pair carry a positive fraction, their maxima are bounded and each offers a change of two. Select the same way and use the pairs to get an arithmetic progression of step two, width \(\Omega(T)\), both ends at most \((\theta'+\delta)T\).

Fix all other movements of the segment at their reference values and close its starting raw at cost at most K. Add the entire last child's menu. In the first case the interval covers the gaps of that menu. In the second it covers the gaps **in each parity** by §2. Explicitly in either case, if a is the first entry of the selected interval or progression, adding it and its successors to the child's menu covers
\[
                 [a+C_2 K,\ a+p'-C_2 K]_{\mathbb Z}
\]
for a sufficiently large constant \(C_2\). For a target in this interval take a child price at or just below the target minus a with the appropriate parity, using the pair in the preceding \(C_2 K\) units. This is valid since the available width dominates K. After paying the remaining reference and closing prices the lower endpoint is at most \((2\theta+2\delta)T+O(K)\) and the upper at least \(\epsilon T-O(K)\). This gives a genuine dyadic, proving (9).

## 6. Counting the prefix and controlling all forks

For a current raw X put \(b(X,t)=|X\cap[1,t]|-1\), using X also for its price menu. At any continued call we can add the b values of the children at their chosen targets. This is the ordinary integer sum bound, since each target at least equals a minimum. At a terminal calculation the estimate holds with no partial term. If a transition is plain and not a fork, its opposite branch has maximum below t. Its direct unit or its [power price](interrupted_alignment.md#4-application-to-actual-nested-steps) adds a different entry, since equality with a power on the continuing branch would close to twice the power and the unit is too small. This gains exactly the required lower bound of one for the two leads. At a continued plain fork charge a loss of at most one relative to the half-target estimate.

For a nonplain transition with \(\Delta<\delta T\), charge at most \(\Delta\), since the target loss is bounded by that much. At any other nonplain transition or the terminal calculation, (3) pays \(O(K)\) for all units, unfilled minima and all full terms except a bounded number. For each exceptional full raw term use the full half estimate. More explicitly for any fixed \(\nu>0\), a proper raw of maximum m has
\[
                    |X|-1\ge m/2-\nu m-C_\nu K .
\]
The total of the exceptional full targets is at most T by telescoping the target drops. For fixed \(\delta\), §4 bounds the number of such steps independently of the ray. A stop at a small target loses at most \(\epsilon T/2\). Consequently a failure of prefix half density by a fixed fraction forces \(\Omega(T)\) continued plain forks on **every** ray. Take \(\epsilon,\nu\) small relative to that fraction, then \(\delta\) small by (9), then T large.

Use [the survival argument](width_prefix_half.md#5-entropy-allowing-boundedly-many-actual-branches) on this single ray. There exists a realization with the following simultaneous property. For every visited v and every actual \(x\in F_v+X_v\), there are at most \(O(\log(2p))\) earlier forks u such that for some \(y\in F_v+X_v\)
\[
                          x+y-2F_u\text{ is dyadic}.            \tag{10}
\]
Indeed the translated whole menus are nested along the ray, since the accumulated references are actual choices. At a fork satisfying (10) the alternative not taken cannot offer x in the same frame, or that x and the realized y on the chosen branch give a dyadic cycle through the two alternatives. For each candidate x the decision that just one alternative retains x is recognizable before the coin toss. Surviving l such tests has probability at most \(2^{-l}\), and a loss of x is permanent. Sum over \(1\le x\le p\). The partial child after a choice was deterministic. Nothing requires the price x tested for survival to be below any current target.

At the \(\Omega(T)\) continued plain forks put mass \(1/T\) at \(F_u/T\). These points in \([0,1]\) have spacing at least \(2/T\). Take a weak limit of positive mass and choose an interior Lebesgue point of positive density with positive remaining mass to the right. Take v at such a fork with \(F_v/T\) tending to this point. As in [the earlier row proof](width_prefix_half.md#6-forcing-the-forbidden-dense-row), the distances \(F_v-F_u\) to earlier counted forks have the density pattern of §3 for each sufficiently small fixed a. The target at v is at least \(cT\) by the later counted steps of cost two.

Take \(Y=X_v\), of maximum \(m\ge cT\). The full half estimate gives \(|Y|\ge m/2-o(m)\). The diameter-cut calculation supplies all fixed runs on every interval of length a fixed positive fraction of T. Equation (10) gives both bounds in (6), since
\[
                 \log(2p)=o(T),\qquad
           m\log(2p)\le O(K\log^{C+1}(2K))=o(T^2).
\]
Here K tends to infinity by the near-linear ceiling. This contradicts §3 and proves the prefix conclusion under (7).

## 7. The last bad scale and all windows

If there were no constant \(C_*\) for which every proper raw through every target \(t\in[C_*K,p]\) had at least \(t/4\) prices in \([1,t]\), take a contrary sequence of finite families. In each choose the **largest integer target** T violating this quarter bound anywhere in the family. Then \(T/K\to\infty\) and (7) holds at T by maximality at \(2T\). Sections 4–6 give at least \(T/2-o(T)\) prices even at the bad target, impossible. Thus the quarter bound is uniform. It now gives (7) on every sequence with \(K=o(T)\). Repeating §§4–6 gives the full prefix half result for every proper raw at those scales. This is an asymptotic threshold argument, with no computed value for \(C_*\).

For the interval \([a,a+T]\subseteq[0,p]\) use the diameter cut with \(z=p-a\), \(D=\lceil\sqrt{KT}\rceil=o(T)\). In (4) the left endpoint \(p-L\) lies between a and \(a+O(D)\). Fill the requested remaining width \(a+T-(p-L)\) greedily in the individual diameters. Again at most one term is partial. All fully filled terms have maxima above D, so each contributes at least half its diameter minus a vanishing fraction of that diameter, uniformly by the full half estimate and \(d_i\le K\). Hence the sum of errors is \(o(T)\) even if the number of terms grows. For the partial term of filled width b, use the prefix bound at \(d_i+b\) when b is comparable with T and the minimum alone when \(b=o(T)\), passing to subsequences if needed. Summing the excess cardinalities proves (1). This argument also covers a serial slot root.

Finally use the [two-menu reflection and translation argument](uniform_windows.md#4-two-menus-through-their-whole-range) verbatim with (1) and the fixed runs in §2. That proof requires no other consequence of a width bound. It gives (2).

## 8. Qualified roots and a physical consequence

For a raw root with \(E\le C_0K\), the clipping estimate (3) applies at its opening as well. Its maximum is \(O(K\log^C(2K))\) by (3) and the bounds on proper terms. For the diameter cut and the window proof §7 only the prefix estimates on **proper** terms are needed if the cut stops below the root. When the cut would consist of the root alone, use its preceding antichain instead, decreasing L by only \(O(D)\). Thus both (1) and the fixed run result apply to this root. The same reasoning works with the genuine enclosure qualification of [clipping](clipped_routes.md#1-scope). No cycle test at a fabricated exterior of the root has been used.

For instance on **any one actual marker-free logical circuit** there are at most two individual raw terms with maximum above \(C K\), for some absolute C. If a third maximum divided by K tends to infinity, use T the smallest of those three maxima. Minimize every other term, paying \(O(K)\) including the genuine unit charges by clipping. The first two menus miss only \(o(T)\) entries of \([0,T]\) by (2). The third has linearly many entries in \([0,T/8]\) by (1). Thus all integer targets in \([T/4,T]\) are attainable in the sum of the three. Even after the fixed charge the interval includes a dyadic, a contradiction. One may likewise use three **whole slots** in place of the individual terms, minimizing the rest. By (3) this leaves only \(O(K)\) summed maximum outside the two exceptional terms or slots. More generally three independent such terms in a template paying only \(O(K)\) other cost are impossible under the same physical or signed-excess test.

The [finite checks](check_unclipped_windows.py) and [receipt](check_unclipped_windows.txt) cover the arithmetic of the diameter antichain, target filling, walks with internal collision charges, and final placement. This is a written extension subject to the cited previous results. It leaves open the linear upper price bound itself, the passage to large **signed** excess and the first obstruction.
