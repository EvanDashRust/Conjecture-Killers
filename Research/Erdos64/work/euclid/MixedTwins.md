# A reflected price test that allows one use of the merged vertex

2 January 2027 UTC. This is a **finite** argument. Both alternatives of [NarrowForks](NarrowForks.md) qualify, including the case where almost every fork is rigid or is a parallel split with **no** leads. The uniform detour, run, density and gap inputs of [TwinMenus](TwinMenus.md) are unnecessary here.

## 1. Result

Suppose the tree of measured occurrences in one type of NarrowForks contains a subdivision of a complete binary tree of depth \(\delta q\) with integral rounding, all measured maxima in \([q,(1+\epsilon)q]\), \(0<\epsilon<1/10\). Take \(q\) sufficiently large given \(\delta>0\). At an occurrence Y let A be its **measured** pole-to-pole menu and J its full pole-to-pole menu after restoring the hanging material and v in the successful strict test. For ordinary raw occurrences set \(J=A\). Thus a passage priced in J may visit v, while the designated A passage never uses v. The same v is used for the whole subtree.

There is one Y still supporting a complete subdivision of depth at least \(\delta q/3\) and two sets of distinct earlier offsets \(R_1,R_2\) such that
\[
  |R_1|,|R_2|\ge c_\delta q,\quad
  10\xi q\le\min R_1,\quad 10\max R_1<\min R_2,\quad
  \max R_2\le\epsilon q
\]
with \(\xi=\xi_\delta>0\). At every one of these offsets
\[
 \boxed{\quad
    |\{a\in A:\exists b\in J,\ a+b+2r=2^j,\ j\ge2\}|
                           \le C_\delta .\quad}                 \tag{1}
\]
One charges **every such a**, even if different b's use different nonliftable visits to v. At the corresponding ancestor forks the two measured menus with the fixed shifts below differ in at most \(C_\delta\) places. In particular no conditioning on a special collision at one selected power is involved.

Put \(p=\max A\), and \(e=\max\) successive gap in \(\{0\}\cup A\). For **every** integer interval \([a,a+w]\subset J\) with \(a\le p\),
\[
         \min(w,5q)\le C'_\delta e,\qquad
        |A|>C_\delta\ \Longrightarrow\ w\le C'_\delta e .       \tag{2}
\]
In particular (2) can detect **new** prices made available by a visit to v from an otherwise sparse apparatus. The initial gap is included in e. No claim that e is small for an arbitrary measured network is used.

## 2. Two translated menus and the exact cycle price

At a branch point choose the immediate steps toward the two required children f and g of the subdivision. Their measured true price sets are \(A_f,A_g\). Each direction refers to a single actual occurrence. A logical link outside it always has one fixed honest traversal when used below.

For a parallel split use its two separate alternatives and fix the flanks on each side of the specified child, of total costs \(t_f,t_g\). For a measured D bundle these are both zero. Set \(d=0\).

In the rigid case the marker and those two links form a cut of three as in [ForkVolume §3](ForkVolume.md#3-a-paid-fork-on-a-single-descending-line). On each shore take a tree joining the marker, f and g contacts, minimal by inclusion. Such a tree exists since that shore is connected. A singleton is allowed. Lift the tree using fixed whole traversals. Its three arms meet at a single branching site, possibly one of the three sites themselves. Define d as the sum on the two shores of the arms to the marker contacts. Define \(t_f,t_g\) by the corresponding sums for f and g, including any flanks to the indicated ordinary raws **inside** their slots. This is the same positional idea as [Mabel fork_corridor §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/6361e0ed2798a09ce183a41ce8253220bcdab257/Research/Erdos64/work/mabel_ii/expansion/fork_corridor.md#3-coordinates-that-do-not-charge-an-extra-approach), with a common stem allowed on both sides.

Then the following are measured subsets of the parent's menu.
\[
                  B=d+t_f+A_f,\qquad C=d+t_g+A_g .
\]
Each choice from B and one from C close at price
\[
                              x+y-2d .                           \tag{3}
\]
Indeed omit both shared stems and use the remaining two connecting paths between the f and g contacts with the two transits, with the contacts identified at a singleton. These form a single simple cycle. Both edge sets are distinct even when both connecting paths have zero cost. The case of two direct simultaneous parallel edges cannot occur in a simple physical graph. The same construction works with **one** of the two chosen transits replaced by a J transit. The restored attachments stay off the measured shores and the opposite open side, and only this one traversal is allowed the shared vertex. A common pole can only be a joining site. The new cycle belongs to the single successful test, which is itself dyadic-free. We have not lifted a cycle through an identification back into the original graph.

Moving down a selected direction incurs the true cost \(u=d+t_f\) or \(d+t_g\). Each cost is at most the measured drop by testing its maximum. For a nonbranching move use any genuine reference template to that child, with the same drop bound. Such costs are positive except possibly at D bundles, which are never consecutive. A J transit lower down always substitutes into the chosen reference, because everything else in it is measured and nested replacements keep the open supports private.

## 3. Choose the line only once

At each required branch take the smaller of \(|B|,|C|\), fixing ties arbitrarily. In particular the tree used at §2 can be fixed before this choice. Intervening steps toward the next required node are prescribed. The cardinality drop from measured parent to selected measured child pays at least \(|B\triangle C|/2\), since the union is present in the parent. At other steps the drop is nonnegative. This gives
\[
                \sum |B\triangle C|\le 2(1+\epsilon)q .
\]
Of the first half of the required forks all but at most \(2.2q/C_\delta\) have discrepancy at most \(C_\delta=\lceil100/\delta\rceil\).

Let F denote the cumulative cost from the start, measured just before the step in question. The corrected coordinate \(x_i=F_i+d_i\) lies in \([F_i,F_{i+1}]\). The latter intervals are successive with disjoint interiors and at most one consecutive zero length, so each integer occurs as a corrected coordinate at most three times. Thin to one occurrence per coordinate. The total advance is at most \(\epsilon q\).

For any subsequent Y write \(r=F_Y-x_i\). An a in (1) shows up as \(F_Y-F_i+a\) in the **selected** measured alternative. If it were available in the opposite measured alternative too, take that opposite price together with \(F_Y-F_i+b\) in the selected full alternative. Formula (3) gives precisely \(a+b+2r\). Hence the translated a belongs to the measured symmetric difference. This injection proves the count simultaneously at every earlier low-discrepancy step. We make no claim that b belongs to the measured union.

For clarity about the selection of Y when some d are positive, let k be the size of the thinned list, \(\Omega_\delta(q)\). Use the first quarter as far indices. Some interval of length \(k/100\) contains \(\Omega_\delta(q)\) coordinates of the last quarter by partitioning \([0,q]\). Take its **last fork** as Y and the first third in this group as near indices. Here \(F_Y\le x_Y\) but \(F_Y\) is at least the preceding corrected coordinate. Thus near distances are at most \(k/100\) and at least a positive multiple of q, while far distances are at least \(k/3\) for large q. This proves the asserted separation. Every distance uses the pre-fork coordinate at Y. Using its corrected coordinate instead could count part of the same passage twice.

## 4. What is forced even with an irregular measured menu

Decrease \(\xi<1/100\) as needed for §1. For any integer a from zero to p, one of the two whole lists gives a power D in \([a+2r+\xi q,a+2r+p-\xi q]\) for every r, by [TwinMenus §4](TwinMenus.md#4-two-separated-ranges-of-ancestor-positions). For \(w_0=\lfloor\min(w,\xi q/2)\rfloor\), the reflected window \([D-2r-a-w_0,D-2r-a]\) lies within \([1,p]\). Every measured price there has a partner in J. By (1) there are at most \(C_\delta\) such prices, giving \(w_0\le(C_\delta+1)e\).

There is a qualification in the case of an arbitrarily large J. If \(w\ge\xi q/2\) the implication so far is just \(e\gtrsim_\delta q\), since \(w\) might have no upper bound in terms of q. However choose a single r among the listed ones. If \(w\ge 5q\), for **every** \(z\in A\) the interval
\[
                 [z+a+2r,z+a+w+2r]
\]
contains a dyadic, since the left endpoint is at most \(2.4q\). So \(|A|\le C_\delta\). This proves the uncapped assertion under the cardinality qualification in (2). At Y there remain \(\Omega_\delta(q)\) branching nodes. Purely topological series and parallel networks can have only one length. This gives precisely
\[
      \min(w,5q)\le C'_\delta e,\qquad
      |A|>C_\delta\quad\Longrightarrow\quad w\le C'_\delta e.     \tag{4}
\]
For intervals inside \([1,p]\) the cap is automatic. When \(e=o(q)\), the second assertion applies. The only consequence for an unbounded interval with \(a>p\) would need another test. Neither two full menus on separate measured branches nor a path visiting v twice is used.
