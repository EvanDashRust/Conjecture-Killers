# An extremal prefix has a rigid witness at zero relative exterior cost

31 December 2026 UTC. This sharpens [the binary witness](sparse_rigid_witness.md) using the infimum of the full price to tested cutoff ratio. In particular there is **no exceptional large slot** on any sufficiently cheap terminal template at the resulting opening. The minimization is over asymptotic ordinary-raw sequences. It is not graph-order minimality.

## 1. Extremal ratio and full movement bills

Suppose there are genuine ordinary raws X of order strictly below the one-defect minimum N with maximum through price p, \(H\to\infty\),
\[
            p=\Theta(H),\qquad
       |\{a\in A_X:a\le H,\ a\equiv\sigma\bmod 2\}|=o(H) .          \tag{1}
\]
Let \(\rho\) be the infimum of the finite positive limits of \(p/H\) in all such sequences. As in the folded-apex comparison take a diagonal sequence attaining it, requiring growing cutoffs and vanishing relative errors in both limits. One has \(1<\rho<\infty\). Indeed [linear parity counts](linear_raw_parity.md) supply at least \(c_0p\) prices of the indicated parity in the whole menu. At most \(\max(0,p-H)+1\) prices could lie above H. This gives a fixed separation from one.

Fix \(0<\alpha<1/(1000\rho)\). For a raw occurrence Y inside an extremizing X, use the **entire** added-price menu from Y up to X on templates visiting Y. This is the sum of all advance menus \(U_i\) on the descent to Y. These are independent physical moves at the respective levels. Let
\[
                       F=\sum_i\min U_i,\quad D=\sum_i\max U_i .
\]
They can be zero at the root. For any fixed \(\lambda>0\), uniformly when \(F\le\alpha H\) and \(p_Y\ge\lambda H\),
\[
                 p_Y\ge\rho(H-F)-o(H),\qquad
                 D\le \rho F+o(H),\qquad
                 \sum_{i\ \mathrm{nonplain}}\max U_i=o(H).         \tag{2}
\]
A plain advance uses a single raw and two real leads at a parallel opening, so has its sole price two.

Indeed Y has a sparse parity after the single translation F, with its own threshold \(H-F\). On a subsequence violating the first inequality take a further limit of \(p_Y/(H-F)\), which is bounded above and bounded away from zero. This contradicts the infimum. Since \(D+p_Y\le p_X\) by true simultaneous choices, the second inequality follows.

The last inequality is stronger than the ordinary price-drop comparison. Take a [cheap adjacent pair](cheap_consecutive_prices.md#4-unqualified-roots-at-their-own-price) in **Y** at cost \(o(H)\). By the second inequality, **every** exterior sum is affordable with either choice. Selecting the prescribed parity for each sum loses at most a factor two in cardinality. Therefore
\[
                   1+\sum_i(|U_i|-1)\le|\textstyle\sum_i U_i|=o(H).
\]
The [arbitrary-child movement count](logical_mark_pass.md#a-bounded-number-of-compatible-expensive-encounters-on-any-short-descent) gives the last inequality of (2). No single large nonplain exception remains. In particular every such path to a large raw has \(F=2j+o(H)\) and \(D=2j+o(H)\) with j its count of plain steps. Neither a maximum descent nor a specific choice at an intervening binary fork is required.

## 2. A rigid occurrence without macroscopic exterior cost

Use a fixed \(\lambda<\alpha/100\), decreasing it below \(10^{-5}\) if necessary. Call a raw live when \(p_Y\ge\lambda H\). Construct a tree from X. At current live nodes with \(F\le\alpha H/2\) use these rules.

* At a rigid node choose a physical terminal traversal of cost in \([\lambda H/4,\lambda H/3]\) using [vanishing gaps](vanishing_gaps.md). If no raw term on the chosen template is live, stop. Otherwise keep one live term.
* At a parallel node keep one live term from each alternative containing one. At least one alternative qualifies.

As in [rigid witness §2](sparse_rigid_witness.md#2-steps-that-cost-little-at-the-chosen-reference), on a template of cost at most \(H/64\) the nonlive terms have summed maxima \(o(H)\). Otherwise stop at a small positive fraction of H with overshoot at most \(\lambda H\). A dominant term supplies a linear count of either parity, and otherwise use one unit change and integer addition on all other terms. These choices are under H including F. Both branches of any live parallel node have minimum \(o(H)\) by the signed estimate on either branch closed with the minimum of the other as in that proof. Thus a branch without live terms has maximum \(o(H)\) including its joins. At least one branch must have a live term.

Each chosen move increases the cumulative minimum by at most \(\lambda H/3+o(H)\). Hence **including** any first breach of \(\alpha H/2\) the child still satisfies (2). Along each such ray the total maximum of nonplain steps is \(o(H)\). Use two as the plain reference and the lower of a change of one or two on each nonplain step. The reference sum through every visited prefix is at most \(2j+o(H)\) as well. A budget breach needs at least \(\alpha H/5\) steps for large H.

Some actual rigid stop occurs at depth \(o(H)\). Otherwise restrict to a subsequence where all rays can be continued to a common depth \(\lceil\gamma H\rceil\) for fixed \(0<\gamma<\alpha/10\). Every descent strictly lowers order, so earlier termination without the designated stop or breach cannot occur. Use [binary midpoints](binary_midpoints.md) at scale H on this truncated tree. Every ray has nonplain total \(o(H)\) and the required changes. Every unary plain position is opposed by a unit or by a branch of maximum \(o(H)\) with an even power available.

On a ray the prices formed by taking the reference advances to such a position and then that opposition power (or one at a unit) are distinct. A coincidence gives a physical cycle of twice the earlier power on the two opposing branches with the intermediate moves. That earlier power is larger than one. These images all lie below H, so apart from \(o(H)\) of them they have the same parity, opposite \(\sigma\). This is the required unilateral condition on **every** ray, uniformly because all images are tested against the same root count. Binary choices are on two genuine alternatives at the same fork. The midpoint contradiction proves the assertion.

Take such a stopping raw Y. It satisfies
\[
               F\le D=o(H),\qquad p_Y=(\rho+o(1))H .             \tag{3}
\]
Its stop template, minimized, has \(\Theta(H)\) bare steps in this very opening, since all nonbare terms together and their unit joins cost \(o(H)\). Its true minimum cost is at most \(\lambda H/3\). By [the independent-section test](sparse_ordinary_flank.md#2-any-division-into-many-short-independent-pieces-incurs-linear-damage), the marker-free circumference of the opening is \(\Theta(H)\). That proof needs only the stated price and bare length, the fixed small translation, the sparse parity and the \(O(H)\) maximum. The whole derivation rooted at Y thus has logical scale \(\Theta(H)\) by the two terminal approaches to each lifted circuit. In particular Y is qualified at its own scale.

This is another extremal instance after replacing the cutoff by \(H-F\) and adjusting the parity. No assumption about the relative order of Y and an unrelated first interval failure is made.

## 3. No exceptional slot on any sufficiently cheap template

Uniformly over **all** logical terminal templates in Y whose cost at true minima is at most \(\alpha H/2\),
\[
                   \sum_{\rm nonbare\ slots} p_{\rm slot}=o(H).
                                                                  \tag{4}
\]
If a template contains a live term in a slot g, the exterior cost to that child in X at minima is at most \(\alpha H\) by (3). By (2) every rigid step along that descent has movement maximum \(o(H)\), including the one in Y. But at **any** nonbare g of a rigid opening with the stated circumference, [the movement lower bound](mixed_run_windows.md#2-a-lower-bound-on-movement-at-any-large-slot-of-a-large-rigid-opening) gives an outside maximum of \(\Omega(H)\). The flanks inside g only add nonnegative costs. This contradiction excludes all live terms. The nonlive term count at the start of §2 then proves (4), since the true unit joins inside nonbare slots cost at most twice the number of terms there.

In particular a short proper ear on the stop traversal has **entire** maximum \(o(H)\), simultaneously over all choices of an ear with \(o(H)\) logical steps. Indeed it costs \(o(H)\) at minima by [short prices](shadow_prices.md#6-short-physical-minima), so the replacement is a template of (4). Its bare steps are already \(o(H)\). There is no need to omit the earlier marked giant slots. One can insert a reserve, divide into two tracks and apply the [whole local comparison](sparse_opening_volume.md), now with translation \(o(H)\) and with the same uniform prohibition for all sufficiently short further alterations. In using the parity reserve it is still necessary to avoid the two exterior options.

## 4. Range of the conclusion

In fact (4) holds at **every fixed cutoff \(\tau H\) with \(\tau<1/\rho\)** on the same Y. For a descendant of maximum at least any fixed positive fraction of H and \(F\le\tau' H\), \(\tau<\tau'<1/\rho\), (2) still holds. Its first two estimates use just \(H-F=\Omega(H)\), and the last one needs \(\rho\tau'<1\) to use the cheap adjacent child pair. Thus the movement contradiction in §3 rules out every macroscopic term on the specified templates. If the summed maxima of their raw terms had positive density, use a sublist of total maximum reaching a sufficiently small fixed fraction of \((1-\tau)H\). Each overshoot is \(o(H)\). The count at the start of §2, plus (3), still fits below H and contradicts (1).

Conversely let g be **any nonbare slot** occurring on one of these templates. Its maximum is \(o(H)\) by (4), and it offers a unit change. Write t for the maximum movement outside g and V for the whole movement menu. Then \(|V|\ge c t\) by [the ordinary movement comparison](mixed_run_windows.md#2-a-lower-bound-on-movement-at-any-large-slot-of-a-large-rigid-opening), and \(t=\Omega(H)\). Only \(o(H)\) entries of V can be below \(H-o(H)\), where the specified subtracted amount is F of (3) plus the higher chosen unit cost on g. This follows by translating every such movement with one of the two unit costs. Since t is the largest entry, \(t\ge H+c t-o(H)\). In particular \(t\ge(1+c')H\) for some fixed \(c'>0\). Both the cheap and expensive choices occur for the **same** prescribed slot.

This reduction is existential under (1). It need not apply to a particular given raw at a larger ratio, or to a sequence on which \(p/H\to\infty\). Its use is to test whether any finite positive ratio can survive.
