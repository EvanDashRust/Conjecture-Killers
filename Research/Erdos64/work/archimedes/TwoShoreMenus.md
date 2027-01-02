# Two genuine menus at a saturated pair

## 1. Which arithmetic is physical

Use one fixed pair x,y and two **fixed disjoint open supports**. They may be the components at a minimal subcut in [SaturatedPairGeometry](SaturatedPairGeometry.md), or the marked union and its exterior from [PairAllocation](PairAllocation.md). Let A and B now denote the finite sets of lengths of actual simple x,y paths in the respective supports, both edges to the contacts included. A single actual edge xy may be an option on just one side. In this note \(d_A=\min A,\ P_A=\max A\) and similarly for B. Write \(D^+(s)\) for the first dyadic at least s, beginning at four. For every choice the two passages form a single simple physical cycle. Thus
\[
                 (A+B)\cap\{4,8,\ldots\}=\varnothing .                   \tag{1}
\]
This is a condition on all cross sums even when choices on one side have common interiors. With extra separator visits require the tested passages on one side to miss the **whole** opposite open support used in the comparison. A list of pairs of compatible passages can be used row by row. It cannot automatically be squared.

The following are finite consequences. They make no assumption on the existence of a full ordinary bank, or on growth of its signed surplus. If \([a,a+w]\subset A\), split B at every consecutive gap **greater** than \(w+1\). A cluster from l through u then satisfies
\[
                 [a+l,a+w+u]\subset A+B,\quad
                  a+w+u < D^+(a+l).                                   \tag{2}
\]
The first inclusion follows by successively overlapping or touching the translates. In particular \(w-a+u-2l<0\) since \(a+l\ge3\). Any number of other intervals in A can be tested against their own partitions of B. The same assertions hold with A and B interchanged. This costs no simultaneous traversal of alternative passages on one shore. If A and B both have a full interval, use (2) at the actual phase. The weaker test that the upper sum reaches twice the lower is sufficient.

For a union of **alternative** intervals on one shore, sort by lower end and merge whenever the next lower end is at most one above the current maximum. Retain the larger upper end at each merge. For **independent changes installed together on a single passage**, start with a full interval of width W. A further binary gain \(\Delta\) extends the interval from its bottom continuously provided
\[
                 0\le\Delta\le W+1+\sum_{\text{already added}}\Delta_i.
\]
If all the gains are sorted and the initial interval and these gains are the only possibilities, the first failure leaves a genuine gap in this model. Other true passages may fill it. This distinction applies in particular to the absorptions of V854 and V859. The k binary unit changes on a marker give width k. Repeated service through it does not multiply that width. Visiting j disjoint private supports on **one** passage, with their required variants installed, gives width kj. The lengths of the fixed connectors and of each cheaper installed choice still count at the lower end.

## 2. A two-way phase restriction

Let \(g_A\) be the largest adjacent difference of A (zero for a singleton), likewise \(g_B\). Suppose each side has **some** interval spanning the gaps on the other, at possibly very different heights:
\[
 \begin{array}{ll}
       [a,a+w_A]\subset A, & w_A+1\ge g_B,\\
       [b,b+w_B]\subset B, & w_B+1\ge g_A .
 \end{array}                                                         \tag{3}
\]
Put \(r_A=P_A-a-w_A,\ r_B=P_B-b-w_B,\ d=d_A+d_B,\ M=P_A+P_B\). Then
\[
 \boxed{\qquad r_A+r_B+2(w_A+w_B)\le2d-6,\quad
        |P_A-P_B|< 2\max(d_A,d_B).\qquad}                            \tag{4}
\]
Indeed \(D^+(s)\le2s-2\) for integer \(s\ge3\). By (2)
\[
 P_B-P_A+r_A+2w_A\le 2d_B-3,\qquad
 P_A-P_B+r_B+2w_B\le 2d_A-3.
\]
Adding gives the first bound of (4). Each such A interval must be wholly near the upper end whenever the *two minima* are small relative to the maxima. In the high-ratio regime simultaneous absorption by both sides therefore costs more than small relative gaps. One interval spanning the opposite gaps well below the required height already wins.

There is also a **joint** phase condition. Take \(M\ge4\) and let D be the greatest dyadic at most M. Equality is forbidden since M is attained. If
\[
                         M-D\ge\max(r_A,r_B)
\]
then both intervals in (2) end at or above D. They must both start above D. Adding their two lower endpoints gives
\[
      \boxed{\quad 2D-M\le d-r_A-r_B-w_A-w_B-2 .\quad}             \tag{5}
\]
Otherwise \(0<M-D<\max(r_A,r_B)\le2d-6\). In particular, if \(d=o(M)\) and (3) holds, M must be within \(O(d)\) of a power of two. At two top intervals reaching both maxima only (5) can occur. All bounds use the same contacts and retain the actual headrooms. No endpoint expansion estimate is involved.

For a single A interval chosen at a known price \(a\le R_0\) with \(w_A\ge k\), one has the following alternative with **no upper bound on** \(P_B\):
\[
        P_B\le R_0+2d_B-k-3
          \quad\text{or}\quad g_B\ge k+2.                            \tag{6}
\]
The latter conclusion is made precise by (2). Only the *first cluster* from \(d_B\) can reach at most \(a+2d_B-w_A-3\); the next cluster, if needed, starts at distance at least \(w_A+2\) above that cluster's maximum. The derivation uses \(w_A\ge k\) for this **particular** interval, including its actual connector prices. With two short equipped passages, (6) applies in both directions. It does not assert a gap at the very top.

## 3. What an unavoidable collision would have to pay

At one pair with both marker lists as in [PairAllocation §2](PairAllocation.md#2-rerouting-when-the-b-chamber-is-avoided), each marker supplies its own true interval \([a_i,a_i+k]\) or \([b_j,b_j+k]\) for a fixed k. Every sum interval is real. Fix any dyadic D. An A price cannot occur in
\[
                 \bigcup_j[D-b_j-k,D-b_j].
\]
If m of the B lower prices have mutual distances at least \(k+1\) and all reflected intervals lie in a tested range I, the missing A cardinality there is at least \(m(k+1)\). More generally for any reflected window I use the exact signed count
\[
                |A\cap I|+|B\cap(D-I)|\le |I| .                     \tag{7}
\]
The right hand side counts integers. On overlapping windows pay the union of prohibited integers once. In (7) one may replace either side by any certified union of its intervals. Neither m nor the number of distinct lower prices can in general be substituted by the number of different supports. A common interval can serve all the requests.

For a genuine gap \(a'<b'\) of a proper two-terminal menu with maximum P, the finite headroom comparison used in V836 reads \(P\le2a'+3(P-b')+2e\) in its stated two-connected test with e interior low sites. Thus \(P-b'\ge(b'-2a'-2e)/2\). Use it at the cut in (6) **only if** the graph has that actual terminal menu and all the comparison hypotheses. A union of menus from different components is not one such test. V836's comparable triple exclusion needs its distinct independently placed clusters. V837 gap inheritance requires the exact independent sum or its private-body condition. V838–841 require actual powered rails and the indicated matching, coverage, ordering and zero-reversal conditions. No one of those follows from the mere two-port lists of (1). [ConvergenceObstructions](ConvergenceObstructions.md) tests a joint numerical escape.

## 4. Controlled amplification of a genuine bank

Let J be the interval currently certified in A. A subset of the B menu may have holes, but if the cluster adjacent to \(d_B\) in (2) reaches \(D^+(\min J+d_B)-\max J\), a physical forbidden cycle follows. Conversely every unbroken initial cluster pays the exact (2) threshold. An analogous test holds starting at any B value. This makes one interval of width **the relevant maximum gap minus one** sufficient, without demanding a full menu on either shore. If the interval alone has excess \(E_A=\max J-2\min J\), then every interval in B has excess strictly below \(-E_A\). The lower bound \(\max J-\min J\ge k\) does not control the sign of \(E_A\). The tests in [HighRatioDescent](HighRatioDescent.md) distinguish retaining that same bank from substituting a different, cheaper exterior path.
