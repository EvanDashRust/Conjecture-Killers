# Pass 393 — a compact unary-advance expansion halves the conditional price exponent

**28 December 2026. Written argument, independent finite arithmetic and synthetic tree controls.** This pass reduces the explicit gap-free true-price consequence of a circumference bound from the original power 76 (Mabel), and the power 58 in [Pass 392](Pass-392.md), to **37** (38 with the unmodified clock). The earlier charged-margin input would reduce it further to 36. The actual unrestricted logical circumference and vertex ceiling remain open. The central change is not another numerical constant change: retain real unary advances as independent menu terms, so an expansion need not wait until a very wide frontier develops after thousands of levels.

Inputs (pinned): Mabel's [absolute prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/absolute_prices.md), [low-advance clock](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/exceptional_price_bound.md), [least weak-singleton setup](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/bounded_gap_singleton.md), and [physical geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/general_pole_geometry.md). The prior physical decomposition, two-cap and clock facts remain written inputs; this is not a new Lean verification of them.

## 1. Setting, clock input and actual expression

Let X be an actual least ordinary body of order strictly below the one-defect minimum N failing the weak condition (W) on 2+L(X). Thus its raw menu L(X) contains no integer interval of excess >=3 (upper minus twice lower). Every proper child body in its genuine derivation passes, and all openings are rigid in this setup. Let M>=3 be the largest logical circumference over these openings and W>=1 the maximum of all qualifying weak widths on actual nonbare slots. As in the earlier width result,

  W <= 32·10^8 M^17 < 2^32 M^17.

Pass 392 proves the maximum absolute gap of any true raw body or slot menu is at most G=max(1,(M-1)W-1)<=MW. Use an integer T>=G bounding every logical route and circuit evaluated at the previously specified baseline choices. In particular the earlier clock licenses T=M²W. We also have T>=M² with this choice and with the optional refined choice of section 6 below.

The clock chooses, on a chain from a body to a specified child, actual reference advances u_i with an alternative u_i+delta_i, delta_i in {1,2}, 1<=u_i<=T. Its cap geometry gives (in the notation of the cited clock) actual cycle lengths using consecutive layers, with cap lengths a_i,b_i<=T and a_i+b_i-u_i even. In particular the clock proof establishes **a bound on starting positions**, not merely on number of steps. For F_i=sum_{k<i} u_k and P the first dyadic >=32T², no starting position reaches 2(P-4T), which is less than 128T². Hence on any finite such chain

  sum_i u_i <= 128T²+T.                                       (1)

This is exactly the earlier three-position clock argument. We do not assume that the true maximum advance on an arbitrary route is <=T.

Choose recursively a real terminal route maximizing the raw through length in each retained body. All child choices along such a route can independently be made at their true maxima, because the private slots and actual interfaces are independent on that one route. The resulting finite rooted tree retains precisely those children traversed on the chosen maximizing route (a body may have other children elsewhere). If a retained node has k retained children, denote its fixed ordinary edge count on that route by f. This includes the bare logical edges and every ordinary serial join, with an identification contributing zero. Its maximum is f plus the true maxima of those k child bodies. The contribution f plus the sum of their **designated raw weak lower endpoints** is <=T, by the baseline route property.

Call a retained node unary when k=1, branching when k>=2, and frozen when k=0. Frozen nodes have actual maximum <=M²<=T, since their maximizing route uses only bare logical edges. This does not say that the body is a path: other nonmaximizing routes can use its nonbare slots.

## 2. Keep actual advance menus instead of fixed unary prices

At a unary node with retained child Y, the true parent maximum minus the true child maximum is f. Every actual parent route traversing Y can independently take its true maximum, hence **no actual advance via that child exceeds f**. It follows in particular that

  1 <= u <= u+delta <= f <= T.

Here u,u+delta are the reference alternatives guaranteed by the earlier clock through this specified child. The last inequality follows from f plus the child's designated lower endpoint being a baseline on the chosen maximizing route. It is not a bound on arbitrary advances from branching nodes.

Replace a pending unary body menu, as a subset of its actual prices, by the independent sum of the child's **full actual** raw menu and the three-choice actual advance menu

  {u,u+delta,f}.                                              (2)

Some choices can coincide. This subset has the **same true maximum** as the original body. All advance choices use Y once, and while their outer route may differ, their open interiors are disjoint from Y's interior; they concatenate with any actual through choice in Y by the earlier physical geometry. In particular a reference route may traverse a slot outside the maximizing tree, but we do not independently vary that unused subtree again. Each choice is held as a single actual advance.

At a branching node, replace its pending raw menu by f plus the sum of the k retained child raw menus, as usual, with f fixed. At a frozen node do not expand it.

An induction on successive refinements proves the invariant:

* The expression consists of fixed ordinary price F, independent actual advance menus (2), and pending full actual raw body menus.
* **Every** simultaneous choice in it is some actual root terminal length.
* Its maximum is exactly p=max L(X). This equality holds because every replaced subset preserves the true maximum.
* A unary expansion increases the count of nonconstant-expression terms (the advance menus and pending bodies) by one, even though it does not widen the ordinary child frontier.
* A branching expansion increases that count by k-1>=1. Frozen raw menu terms stay until the end.

The count includes a term with two choices and any pending raw body; it excludes the fixed ordinary edges. The invariants use one real occurrence per term. They do not interpret a union of routes as an independent product of unchosen subtrees.

## 3. Two reserve banks for arbitrary actual menus, including signed excess losses

Here is the numerical rule needed for the compact expression. Consider an expression with fixed nonnegative integer F and independent finite menus A_j. For each term choose a present baseline t_j, and an available pair {t_j,t_j+delta_j} with delta_j=1 or 2. Let p_j be its true maximum. We require the actual menu at or above t_j to have every gap <=J, where J>=1 is an integer. Define

  D=F+sum t_j,   p=F+sum p_j.

For any bank I of J terms with at least one delta=1, the pair sums fill the full integer interval of width w_I=sum_{j in I} delta_j >=J. Indeed start with a unit pair, then add each remaining step of one or two; the translates overlap or abut. For every term outside I use all its menu entries at least t_j, not just its two extremes: their gaps are <=J, so repeated interval absorption remains contiguous. The resulting interval in the actual root menu begins at D and ends at

  D+w_I+sum_{j notin I}(p_j-t_j).

By failure of the raw interval test its excess is <=2, hence

  sum_{j notin I}(p_j-t_j) <= D+2-w_I <=D+2.                  (3)

If there are two disjoint such banks I,J', every gain p_j-t_j is outside at least one, so

  **p <= 3D+4.**                                              (4)

The bank terms need not have positive excess themselves. This differs from the earlier reserves of whole qualifying child intervals and is why unary advance pairs can serve as genuine reserve terms.

A useful version permits the two banks to share exactly one term j0 with a unit pair, with every other term outside at least one bank. Then (3) gives

  p <= 3D+4+(p_j0-t_j0).                                     (5)

We will use this only when the shared term is a frozen proper body, whose entire maximum is <=T. No unbounded omitted price is hidden as a shared reserve.

For actual pending proper bodies choose t_j as the designated raw qualifying lower endpoint; the pair with delta=1 is available. Their actual tails have gap <=G<=T. For each unary advance term choose t_j=u and its reference delta; its menu (2) has maximum <=T and hence tail gap <=T. Thus take J=T uniformly. All starts are actual prices, not inferred lower bounds. This is a finite sufficient absorption rule; it does not assert that arbitrary differences of two unrelated routes are optional independent steps.

## 4. Compact expansion: stop after O(T) refinements beyond the first branch

### A. Initial unary portion

If the root is frozen, its maximum is <=T and we are done. Otherwise follow the chosen maximizing tree through the initial unary nodes. Keep each advance menu (2) and replace the pending body by its one child. Along this initial chain the clock references are chosen with the earlier physical cap construction. By (1), the sum of their base prices u is at most 128T²+T. This remains true even if this initial unary part passes through more than T levels. We have not charged every such node its maximum f or its full provisional route cost.

Suppose first that the initial chain ends at a frozen proper body without any branching. If there are fewer than 2(T-1) unary advances, their maxima and the final leaf maximum are each <=T, giving p<=2T². Otherwise choose two disjoint banks of T-1 unary terms each, and add the same frozen raw body to both; its unit pair pays the odd/even issue. The expression's D is bounded by

  D <= 128T²+T+T <=130T²,

using (1) and the frozen base <=T. Apply (5); the shared frozen body's gain is <=T, so p<=3D+4+T<=395T². This explicitly handles the case where **every unary advance pair has difference two**. We did not imagine a second independent unit choice in that one leaf.

### B. The first branching and subsequent compact expansion

If the initial chain reaches a branching node, expand it immediately along the chosen maximizing route. Its actual fixed units plus designated child bases cost <=T. The expression now contains at least two pending proper body menus, and

  D <=128T²+2T.

Keep the initial advance terms in the expression. In all subsequent refinements, pending raw menu count never decreases (unary replacement preserves it, branching replacement increases it, frozen terms are not expanded). In particular at least two proper raw bodies remain available as distinct unit-pair anchors.

Let K be the number of current expression terms excluding F. Stop as soon as K>=2T or all pending bodies are frozen. If necessary refine any nonfrozen pending body. Each refinement increases K by at least one. Therefore, **after the first branch, at most 2T further refinements are made**, independent of the depth of the maximizing tree. The last branching refinement might make K much larger than 2T, which is harmless. It is not necessary to impose a cutoff on its number of children.

The increment in D at a branching refinement is at most T, since the chosen route baseline includes all fixed ordinary units and the new designated raw child bases. At a unary refinement it is at most 2T: the new advance start u<=T and the new child's designated raw base <=T. The latter bound follows also directly from the weak-basis containing-slot baseline: the raw child base is one nonnegative summand of that slot. We used the safe separate two-term bound rather than assuming a special jointly minimal reference route. Subtraction of the previous positive raw base only reduces the increment. Therefore at either stop

  D <=128T²+2T+4T² <=134T².                                   (6)

If K>=2T, choose two disjoint T-term banks, each containing one of the two distinct pending proper body menus. All other terms to fill the banks can be unary advance pairs or further raw pairs in any order. Apply (4). This construction works even if almost every term is a parity-two advance pair. If instead all pending bodies are frozen and K<2T, every pending maximum and unary maximum is <=T, and the fixed cost F<=D. Hence p<=D+2T² directly.

The root frozen case, the shared-bank unary-only case, and the two stops after branching jointly yield

  **p=max L(X) <= 512 T².**                                   (7)

For example the largest expression used in the arithmetic above is 3·134T²+4<=406T²; the power of two 512 leaves slack. The earlier estimate of Pass 392 was 2^11 G T² M², and the prior absolute-price proof stopped by frontier size alone. Here the adjustable real unary menus themselves manufacture reserve width. It is important that we stopped counting many early refinements as fixed bare units, and equally important that we did not forget the maxima when replacing unary routes by these small actual three-choice menus.

## 5. Explicit circumference consequences

With the unconditional-in-relative-ratio baseline T=M²W, (7) and the earlier W bound give

  **p <= 2^9 M^4 W² <= 2^73 M^38.**                            (8)

This cuts the exponent 76 of the earlier gap-free price calculation to 38. All other raw body and slot maxima in the actual derivation are bounded by the root maximum using real monotone lifting, as in the earlier derivation. With an independently established integer m0 bounding the largest opened logical circumference, the earlier physical price-to-order theorem therefore gives the conditional bound

  2 · 3^[4(2^73 m0^38)^2+1].

Neither m0 nor a successful finite test is supplied by this pass. In particular this expression is not an unrestricted #64 vertex ceiling.

### A sharper mixed-price clock: unary steps are short even when caps are expensive

At a unary node the chosen maximizing route has one nonbare slot with exactly one child. Its ordinary edge contribution satisfies f <= (M²-1)+2=M²+1, because every logical route has at most M² edges and the selected slot has at most two ordinary interfaces. Set S=M²+1. If there is any unary or branching node, W>=2 and hence T>=S (also for the optional T' below). The entirely bare selected root is already handled. On the **initial unary chain only**, every reference u<=f<=S, even if cap prices still require the full T.

The earlier three-position parity clock can use P the first power >=32 S T rather than >=32 T². If there is a starting position F_i>=2(P-4T), select the first starting positions at 0, P-4T, 2(P-4T); overshoots are <S<=T. Two have equal parity of F_i+a_i. With r=1 or 2 denoting the separation of their targets, the base even cycle length is within 3T of r(P-4T) by the unchanged cap bounds. Its positive even difference to the dyadic rP is at most 11T. The number of intervening layers is at least (P-5T)/S-1 >=27T-1, since each advance is <=S. Pair the available ones and use the twos singly; the even subsums include the required difference. This contradicts dyadic avoidance by the same actual nested-cycle lift. Thus the stronger unary position bound is

  sum of initial unary references <= 128 S T + S.              (10)

This does not replace the maximum actual cap price T by S; it only uses a smaller bound on the advance of an actual unary step.

Now use J0=max(G,S)<=T as the reserve size in section 3. Every advance menu (including those created after branching) has max <=S, so its tail gaps <=S; raw menus still have gaps <=G. The entire compact expansion argument works with two J0-term banks, or two J0-1 unary banks sharing the frozen leaf. After the first branching it makes fewer than 2J0 further refinements with baseline increase at most 2T each. Equation (10) gives initial D<=128 S T+S+T, so final D<=134 J0 T. The frozen and shared-leaf cases have the identical estimates with J0 T instead of T² (the frozen maximum itself may still be T). Consequently

  **p <= 512 J0 T,    J0=max(G,M²+1).**                         (11)

In particular J0 <= MW+M²+1 <= 2^33 M^18 and T=M²W <=2^32 M^19, so

  **p <= 2^74 M^37.**                                         (12)

This improves (8) by another power of M, without treating cap prices as if they were unary advances. Its conditional physical order consequence for an independent M<=m0 is 2 · 3^[4(2^74 m0^37)^2+1]. Either (8) or (12) can be used, taking the smaller available bound at small M.

## 6. Optional smaller baseline with the prior absolute charged margin

As in section 5 of [Pass 392](Pass-392.md), if the [earlier ordinary charged-margin theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/ordinary_margin.md) and its written and computer-assisted dependencies license a fixed absolute gamma in (0,1], then one may take

  j0=M²+M+2W+3,
  T'=min(M²W, G+W+2+ceil(((1+gamma)j0+2)/gamma)).

This is an integer >=G and >=M², bounds the relevant baseline on every root route/circuit and every proper route closed in its parent, and T'<=2^34 gamma^(-1) M^18. The additive two accounts for raw sibling width under both possible identification joins. Use this T consistently in the clock and reserve calculations. There is no need for a fixed relative gap ratio; no new numerical gamma is claimed. The optional consequence using (7) is

  **p <= 2^77 gamma^(-2) M^36.**                              (9)

Using the mixed clock (11) instead, since T'>=S and J0<=2^33 M^18, this strengthens to **p <= 2^76 gamma^(-1) M^36**.

This is not needed for the primary bound (8).

## 7. New local extremal-ear conditions at a genuine absolute gap

These do not feed into (7), but target its remaining structural dependency M. At the deepest actual source of a gap x<y with g=y-x larger than the child absolute gap cap, every logical s–t route is entirely low or high as in Pass 392. Choose a low route with true maximum x and a high route with true minimum y. A free ear E replacing a nonempty arc A of either route has common flanks F; write d,p for additive true minima and maxima.

For the chosen low extremal route, if

  d(E) < g+p(A)+p(F)-d(F),

then d(F)+d(E)<y, so the new route must be low, and maximality of x implies p(E)<=p(A). In particular every free ear with true minimum <=g, including any chord of the opened logical path when g is above the global weak width, is dominated in its **full true maximum** by the old segment it could replace. This applies to individually free ears, not an assertion that overlapping detours can be used simultaneously. When the replaced segments of a collection of such ears are edge-disjoint, the sum of their true maxima is <=x, regardless of overlap among the ears.

For the chosen high minimum route, any genuine cheaper free ear saves S=d(A)-d(E)>0. The new route must be low, so

  S >= g + (p(F)-d(F)) + (p(E)-d(E)).                         (10)

Thus no positive saving less than g is possible. In particular an arc of true-minimum cost <=g admits no cheaper free ear (all nonempty ears have positive cost). More generally that arc is isometric for true-minimum weights after deleting internal vertices of the route outside the arc: split any alternative path at its successive hits on the arc and apply the free-ear bound to each subsegment. This does not assert isometry in the unmodified host. Equation (10) pays the *entire actual price flexibility of both common flanks and the new low ear* before any saving can cross the gap. The low-side inequality is a local true-maximum optimality rule even when an exterior menu's tail is enormous. These are potential new input to the return-core/long-rim arguments; neither excludes every gap source.

## 8. Reproducibility and scope

Run `node Pass393Control.js` and compare `Pass393Control.json`. It checks paired and shared unit banks, exact integer interval absorption using full actual finite synthetic menus, retained maxima and containment in synthetic maximizing trees, early frozen leaves, delayed first branch and branch-rich fixtures, the arithmetic constants including the mixed cap/advance clock, and the new extremal-ear and flexibility conditions on sampled synthetic menu graphs. Arithmetic controls are not assertions of physical graph realizability or a Lean proof.

The remaining unrestricted obstruction is a growing maximum logical circumference, with independent persistent high-degree access and the actual large-gap return cores from the previous passes. The compressed expression gives a much sharper polynomial true-price consequence if that circumference is independently controlled. It uses the earlier actual clock and weak-slot width theorem rather than replacing them with arbitrary numerical menus. No proof of (W) in all bodies, finite unrestricted vertex bound, or verified counterexample to #64 is claimed.
