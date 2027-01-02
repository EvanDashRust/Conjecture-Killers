# At the physical circumference scale, bare edges or an interrupted row

2 January 2027 UTC. This combines [rigid transfer](rigid_transfer.md) and [the bare deficit bound](bare_deficit.md). The reduction to a row no longer requires a superlinear ratio of physical to logical prices. It applies also when the global maximum of the logical circumferences is comparable with the physical circumference, provided the local bare alternative fails.

## 1. Precise alternative

Use the bivalent branch of the one-defect minimum N and let C be its physical circumference. Take the full written inputs of the two notes above, and the additional movement and row estimates below. Fix \(0<\zeta<1/10\) and \(\eta=\min(\gamma/8,\zeta/2)\) from [rigid transfer §1](rigid_transfer.md#1-statement-and-inputs). At rigid raws y with true maximum q, signed excess \(E_y<\eta q/2\) and \(R(y)<(1+\eta)q\), let B be the **largest** b(y) in the genuine block derivations, using zero if there is none. Here b(y) is the fewest bare edges among maximizing routes at y.

On any proposed growing sequence with \(B=o(C)\), there is a segment of one real maximizing descent with the following properties.

* It has \(l=\Theta(C)\) plain parallel moves. Each parent and continuing child has true maximum comparable with C. The total maximum advance of all intervening nonplain steps is \(o(C)\).
* All but \(o(l)\) of the true opposing maxima are \(o(l)\) uniformly. Thus this is the actual setting of [the parity restriction](../../astra63/plain_parity_images.md#1-data-and-claims) and [the uninterrupted run theorem](../../astra63/square_root_runs.md#1-setting-and-conclusions).
* In particular there are unboundedly many forced odd interruptions, while all but \(o(l)\) plain sites belong to uninterrupted runs of sizes \(h_i\) with \(h_i/\sqrt C\to\infty\). A single genuine simple free path has length \(\omega(C^{3/2})\), meaning its length divided by \(C^{3/2}\) tends to infinity.

Equivalently, for every fixed K, on graphs with longest free path at most \(KC^{3/2}\), a sufficiently large minimum in this branch forces \(B\ge c_{\eta,K} C\) for a fixed positive coefficient. The same holds if the number of forced odd interruptions per descent is bounded by K. Otherwise a sequence with \(B/C\to0\) would contradict the assertions. The latter condition concerns actual movements, with the [bipartite four-port obstruction](../../astra63/half_linear_prices.md#6-the-only-possible-parity-change) retained. A positive linear B gives one rigid opening of comparable terminal price with the whole-slot restrictions, having a positive linear bare count on every maximizing route.

## 2. Expand through the rigid steps with small bare cost

By [the ring test](spread_obstruction.md#4-at-the-scale-of-the-actual-physical-circumference) and the spread selection at \(\epsilon=\theta=\eta/8\), take an occurrence v with \(p\asymp C,\ R(v)<(1+\epsilon)p,\ E_v<\epsilon p/2\). Suppose \(B=o(C)\). Expand on maximizing routes as follows.

* Stop at every raw below \(\theta p\). At or above that cutoff stop only at rigid raws with \(R\ge(1+\eta)\) times their own maximum.
* At every other rigid raw choose a maximizing route with the fewest bare edges. The E guard holds here, at v by selection and elsewhere by the [uniform proper exterior](serial_pressure.md#3-uniform-physical-application), since all expanded maxima are at least \(\theta p\). Thus each such route uses at most B bare edges. At a parallel node choose any maximizing alternative. In both cases retain all immediate raw terms on the chosen template as children.

Let m count expanded nodes, a and b the small and large leaves, A and F the respective summed maxima, and U the sum of bare edges at the expanded rigid nodes. The large leaves are at most \(1/\theta\) in number. Each expansion uses at least one child, since a purely bare maximizing route would have at least \(\theta p>B\) edges and a parallel alternative of price one cannot maximize. With j the total units,
\[
             p=A+F+j,\qquad j\le U+2(m+a+b-1).
\]
Every nonbare slot of k terms pays at most \(2k\) units. As in [the parallel-tree charge](rigid_transfer.md#3-a-parallel-selection-would-force-a-long-descent), insert the witnessing lists of all the large stops and use the small leaf menus themselves on the same template. Since \(A\ge2a\) and \(\gamma\ge 2\eta\),
\[
 \begin{aligned}
 (1+\epsilon)p>R(v)&\ge (1+\eta)F+(1+\gamma)A+2a-\theta p\\
   &\ge (1+\eta-\theta)p-(1+\eta)(U+2m+2b).
 \end{aligned}                                                     \tag{1}
\]
In particular \(U+2m=\Omega(p)\).

## 3. Nonplain charges on the whole truncated tree

The expanded nodes alone form a tree with at most \(1/\theta\) leaves because their terminal maxima are simultaneously used on the maximizing template. Hence they are covered by boundedly many root-to-leaf paths. On each path consider steps between expanded nodes. The maxima decrease and the sum of their successive drops is at most p. A step of drop \(\Delta\) has this maximum true movement, and the selected parent's bare count is at most \(\Delta\).

**Except for boundedly many steps on such a path, the sum of the nonplain maximum advances is \(o(p)\).** Here are the details including the parity exception.

1. Nonplain moves without a unit change have total advance \(o(p)\) by [the thin-step estimate](../../astra63/half_linear_prices.md#2-the-total-cost-of-small-movements). Its [clock inequality (5)](../../astra63/no_raw_prices.md#the-clock-for-selected-positions) uses the bounded advances and bounded connector prices at just those steps, with total drop at most p. Skip the first step to work only at proper raws.
2. Split the prices in \([\theta p,p]\) into a bounded number of bands of length at most \(\theta p/16\), omitting crossing steps. In any one remaining contiguous segment, the sum of the movements with a unit change has width \(o(p)\). Indeed freeze the other movements and use a genuine exterior of the first parent of length \(o(p)\). All the movement costs together are at most \(\theta p/16\). Subtract these choices and that exterior from a power in \([\theta p/4,\theta p/2]\). A full interval of width proportional to p leaves a reflected interval inside the range of the final child, which meets its menu by the [gap theorem](../../astra63/vanishing_gaps.md#theorem). This would close one simple cycle by the original nested substitutions.
3. Each nonplain unit-change movement has linear excess cardinality in its maximum by [movement counting](../../astra63/ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus). Apply the [independent list bound](../../astra63/width_rank_budget.md#1-bounded-rank-along-a-descent) with the width of the sum in step 2. Outside boundedly many moves the summed maxima are \(o(p)\), as asserted.

The omitted steps and the last expanded node on each path contribute \(o(p)\) to U, since each rigid node used at most B. On all remaining steps the bare count is paid by nonplain movement. Thus \(U=o(p)\), and also only \(o(p)\) expanded nodes are rigid. By (1) some path contains \(\Omega(p)\) plain steps. Removing the boundedly many exceptional steps of the preceding proof leaves a contiguous segment with \(l=\Omega(p)\) plain steps and total nonplain maximum \(o(p)\). Trim both ends to plain steps.

## 4. Either expensive opponents or actual interruptions

At every plain site let \(A_i\) be the menu of the entire opposite branch. Write \(x_i\) for the preceding total advance with one permissible choice fixed per step. At two such sites \(i<j\) the lengths
\[
                        A_i+A_j+x_j-x_i
\]
are all genuine simple cycles. The same holds for every choice of intervening movements. At i close by the opposition and pay both leads into the chosen child. Use the nested movements inside it and take the actual opposite passage at j. In particular no parity of the intervening advances has been imposed.

For any fixed \(a_0>0\), each opposition of maximum at least \(a_0p\) has width \(o(p)\). Indeed the immediate continuing child at this plain step has maximum at least the opposing maximum minus two. Add its whole menu and the two leads to the opposing interval as in [the individual width test](rigid_transfer.md#4-the-cost-of-the-opposing-alternatives). The small child minimum and gaps are uniform at this scale.

The local quantity (1) of [the bare deficit theorem](bare_deficit.md#1-local-quantity-and-inequality) for every such opposition is at most B, since only descendants in the same physical derivation are counted. Consequently these menus have at least half their maxima minus \(o(p)\) prices. The [one-count estimate (2)](../count_fan.md#1-a-finite-local-estimate) on the bounded number of dyadic price bands in \([a_0p,p]\) gives only \(o(p)\) such sites, using position diameter \(O(p)\) and taking the uniform loss at least \(p^{3/4}\). Decrease \(a_0\) slowly. This gives the second property of §1. In particular the proof did not require the global logical scale to be \(o(p)\).

Use any even movement available and the larger of an available pair differing by two at forced odd steps. A bounded number of forced odd steps would leave a segment with a positive fraction of the plain sites and only even advances between them. Divide the positions there by two after a translation. All skipped locations and all sites with opposing maxima above the slow cutoff together cost \(o(p)\) holes. A power just above this cutoff contradicts [the aligned U/E bound](../../astra63/mixed_aligned.md#counting-lemma). Here each opposition supplies a unit or a power by the ordinary comparison. For use of the [square-root run theorem](../../astra63/square_root_runs.md#1-setting-and-conclusions), each nonunit also offers an odd price one above a power of at least two by [the terminal edge comparison](../../astra63/interrupted_alignment.md#4-application-to-actual-nested-steps). All interruptions permit a change by one or two and the pair construction above permits these changes independently. Thus its hypotheses are met.

Finally, in each sufficiently long uninterrupted run of h plain steps take a power in \([h/64,h/32]\). The aligned bound gives \(\Omega(h)\) opposite maxima at least \(h/64\), exactly as in [the parallel row](rigid_transfer.md#4-the-cost-of-the-opposing-alternatives). These prices can be traversed on **one free path** across the different runs. Fix actual tracks to the chosen child at every step, including at rigid interruptions. Concatenating the two exterior portions of nested simple terminal paths gives two disjoint rails, possibly with a stationary contact at an intervening identification. At every selected plain site both rails have real leads advancing to the next child. The selected tips therefore increase strictly on each rail and every opposite passage misses the rails internally. Cross at the selected sites in increasing order, using the intervening rail segments on alternating sides. This is the [alternating-path construction](fork_corridor.md#two-distinct-rails-for-the-free-path), with no third crossing on a cycle.

On the runs guaranteed by the square-root theorem the sum of h is \(\Theta(C)\) and the minimum retained \(h/\sqrt C\) tends to infinity. This one path thus has length \(\Omega(\sum h^2)=\omega(C^{3/2})\). The known quadratic path allowance is still larger. The interrupted alternative and the rigid large-bare alternative are both open.

[Checks](bare_or_row_check.py) and [receipt](bare_or_row_check.txt) test the tree inequality, the placement of a reflected interval and the lower charge per run. The parity and square-root estimates are cited inputs.

## 5. A sharper trade with the actual odd interruptions

On this segment let F be one plus the number of forced odd interruptions. Write \(L_I\) for the integer span plus one of a parity block I of plain sites between those interruptions, in the parity frame of §4. Then with \(P_{\rm free}\) the length of the longest simple path,
\[
                 \boxed{\qquad P_{\rm free}F/C^2\to\infty .\qquad} \tag{2}
\]
In fact the same conclusion holds using only the number of parity blocks needed to cover any fixed positive fraction of the plain sites. This pays for concentration of the interruptions as well as their number.

Write \(b_i=\max A_i\) here. For all but \(o(l)\) sites,
\[
                              b_i/L_I\to\infty
\]
uniformly by diagonal selection. Indeed [the parity images](../../astra63/plain_parity_images.md#1-data-and-claims) give \(b_i\to\infty\), a price \(Q_i+1=o(L_I)\), and vanishing odd density on every prefix through \(L_I/3\), with uniformity over those prefixes. Suppose a positive proportion have \(b_i\le K L_I\) at fixed \(K\ge1\). If \(b_i\le L_I/3\), use the entire menu. A single raw with its leads has linearly many odd prices by [fixed-fraction parity](../../astra63/fixed_fraction_parity.md#1-theorem-and-reduction) using both parities before translation. With at least two terms reserve a unit pair on the smallest. All other terms together have linear excess cardinality in \(b_i\) by raw counting, ordinary addition and the join bound. Each of these prices can be shifted to odd by the reserved pair, giving at least half as many different odd prices. Both cases contradict vanishing odd density.

In the remaining range \(L_I/3<b_i\le K L_I\), the minimum is \(o(b_i)\) by the indicated odd price. Use [consecutive pairs in a fixed prefix](../prefix_runs.md#1-claim) for the serial slot, with fraction \(1/(4K)\). This again contradicts the odd density bound. This argument never sends the tested prefix fraction to zero within a fixed K.

Take any g parity blocks covering a fixed positive fraction of the row. Keep only good sites there, with counts \(k_I\) per block and total \(\Omega(C)\). Their actual opposing maxima add on the same alternating free path of §4. With a common factor \(a_C\to\infty\) we have
\[
         P_{\rm free}\ge a_C\sum_I k_I L_I
             \ge a_C\sum_I k_I^2\ge a_C(\sum_I k_I)^2/g .
\]
This proves (2) and the covering form. In particular a fixed upper bound on this product ratio would force the positive linear bare alternative. No such upper bound for the unrestricted graph is asserted.

## 6. An actual cut with matching half counts on both sides

Cut just before any plain site having at least \(l/3\) plain sites before it and at least \(l/3\) from it onwards. Use a common frame of actual advances. Let A be **all** terminal prices of the raw at the cut and V the actual exterior prices obtained by closing back at any earlier plain opposition, allowing the intervening movements. Every member of \(A+V\) is a simple cycle length. Neither of the two menus is an artificial completion.

Take a power \(l/4\le Q\le l/2\). Suppose all but b plain oppositions have maximum at most H and the total nonplain advance is at most J in the chosen frame. For either \(Y=A,V\), every integer interval I in \([0,Q]\) satisfies
\[
              \big||Y\cap I|-|I|/2\big|\le b+H+J+4.             \tag{3}
\]
In particular the error is \(o(C)\) simultaneously over these cuts and intervals on taking the slow cutoff of §4.

Indeed put the cut at zero. To the right use distances to the later plain origins, including zero. To the left use backward distances to the earlier origins, including the first plain advance at the earlier end of each test. Each list has spacings two plus intervening nonplain advances and reaches at least \(2(l/3-1)\). On either side the number of origins in any integer interval of \([0,Q]\) is at least half its size minus \(J+3\), by inserting the missing length between successive origins and paying for the initial offset. For large l there is no terminal overrun. Shorten I at the right by H and omit the b exceptions. At every remaining origin add an actual opposing unit or dyadic. The right images belong to A, the left images to V. Each list is injective because a collision would give twice the larger power in the actual two-site cycle, and different distances preclude two equal units. This proves both lower bounds. For the upper bounds use disjointness of A and \(Q-V\), reflecting I inside \([0,Q]\). Thus one physical cut has two opposing half counts even if the maximum logical circumference elsewhere is comparable with C. The error is still too large to imply an integer intersection.

## 7. A local budget for the actual third adjustment

Take two cuts as in §6 at most \(l/16\) plain steps apart. Let V use the earlier cut, A the later one and U the sum of **all movement menus between the cuts**, including the fixed two-unit moves. Then every price in \(V+U+A\) is a simple cycle length. There is no restriction to one adjustable step. Put \(D_0=\sum_{\rm middle,\ nonplain}\Delta\), where each \(\Delta\) is the whole movement maximum. Write \(t=Q-\min U\), with Q as in §6. We have \(t\ge l/8-o(l)\) and \(D_0=o(l)\).

Use the two outer coordinate lists of §6, right from the later cut and left from the earlier one. At every origin take the cheapest available unit or dyadic on its opposition. For each list separately count the origins at distances \(s\le t\) for which this price exceeds \(t-s\). Let e be the **sum of these two counts**. Let J now be just the total nonplain advances in the two exterior parts used to form those lists, **excluding the whole middle**. Then
\[
                            D_0\le C_*(1+e+J).                   \tag{4}
\]
Thus even if the middle has sublinear size, its true variation must be paid for on the two other portions. A direct bound on e is the number of exterior oppositions over H plus \(2H+2\), for any H, by counting origins near the two target ends. Neither the middle's own advance nor the number of its plain steps is included in e or J.

Indeed the separate injections before trimming in §6 give
\[
               t+1-|A\cap[0,t]|-|V\cap[0,t]|\le 7+J+e.
\]
There is no repeated charge for a nonplain advance on the other side. The useful case has \(D_0>0\). For \(U'=U-\min U\) put \(d=\max U'\) and \(k=|U'|-1\). The movement count and ordinary independent addition give \(c'D_0\le k\le d\le D_0\) for some \(0<c'\le1\). The gcd of \(U'\) is at most two by the change of one or two in every nonplain movement. The menu V has a price \(o(l)\) using the nearest nonexceptional earlier opposition, since only \(o(l)\) plain origins are exceptional and total interruptions cost \(o(l)\). A offers a price of each parity at cost \(o(l)\) by [the fixed-fraction theorem](../../astra63/fixed_fraction_parity.md#1-theorem-and-reduction) on this actual raw of price comparable with l. Thus the congruence and distance hypotheses of [the third-menu inequality](../../astra63/half_addition.md#1-the-finite-estimate) both hold, since \(u=\lceil12d/k\rceil\le\lceil12/c'\rceil\).

A hit at t would give Q. Its absence forces \(7+J+e\ge k^2/((2d-1)(2u+2))\), proving (4), for example with \(C_*=28(\lceil12/c'\rceil+1)/(c')^2\). This comparison is at the specified target and makes no statement that the two exterior parts themselves have negligible combined error relative to the middle. That strict inequality remains missing.
