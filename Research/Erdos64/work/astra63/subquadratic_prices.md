# Subquadratic true circuit prices and clearing the large bridges

29 December 2026 UTC. Written result using [polynomial pricing](polynomial_logical_prices.md), [scale-sensitive movement counts](scale_movement.md), [narrow pricing](narrow_prices.md) and [open logical paths](unrestricted_paths.md). The earlier one-defect comparisons, including computer-assisted inputs, are unchanged.

## Statement

In a genuine ordinary derivation below the one-defect minimum N let M be the largest opened logical circumference increased to at least three. Let R be the largest sum of true slot maxima on any simple circuit in any opened atom, including the two-branch circuit at a parallel node. Then
\[
                R\le M^{\,2-1/40}\ 2^{O((\log_2\log_2(4M))^2)}.          \tag{1}
\]
In particular \(R=O(M^{2-1/50})\). No predicate on any raw menu is imposed. This is a bound on **all actual physical cycles** because a cycle through a slot either traverses it between its two ends or is contained in it. In the latter case descend into its one block containing the cycle. No analogous bound on *arbitrary paths* by the same R is implicit.

At a proper rigid opening, on any simple logical cycle, it now costs only \(O(M^{1-1/100})\) deleted sites to remove **every** slot with maximum at least \(\lceil M^{1-1/100}\rceil\) from the remaining return core, including all the possible bridges on the original cycle. The threshold here is intentionally high. No conclusion that the remaining slots are uniformly bounded is asserted.

We give the exponent in terms of an interval estimate so the proof can use any further improvement in two-track length growth.

## 1. Quantitative setup

Use an integer \(B=O(M\log^2(2M))\), at least M, bounding the number of logical steps on every simple terminal route in a **proper** opening. The root when not proper is never opened on a terminal route in this proof. We start its price test at a genuine circuit, which uses at most M slots. The bound B uses [proper path control](unrestricted_paths.md) with the already established polynomial price theorem. Thus there is no dependence on the new exponent.

Use base-two logarithms. Take a polynomial price bound \(P_*\ge B\) on physical paths and cycles and set \(L=\lceil\log(8P_*)\rceil\), so \(L\asymp\log(2M)\). Numerical sums below need only have charged maximum at most \(4P_*\), using proper raw terms. This covers every binary split of a relevant sum. The maximizing children of even a newly reached body have total charged maximum at most twice their parent's raw maximum, since each has positive raw minimum. Thus passing from numerical sums to one body and then descending into its actual children keeps all required inequalities in range.

Suppose \(1\le\nu\le2\) and in (2) of [movement by scale](scale_movement.md#3-adjusting-a-group-of-comparable-advances) one may take
\[
                         E\le C d^\nu L^a                     \tag{2}
\]
with fixed nonnegative a, using the available parity in each group. We only need this for \(d\le8B\). For larger d retain the stronger sibling calculation (3) there. The proven value here is \(\nu=2-1/40,\ a=0\). We show
\[
                          R\le B^\nu W^6,\qquad
               W=2^{C_0\log^2(2L)}                            \tag{3}
\]
for a large enough absolute \(C_0\) depending only on the input constants. We work with growing M, increasing \(C_0\) to handle bounded M by polynomial pricing.

Here is the uniform version of (5) of the movement calculation. Write \(F=B^\nu\). On a maximizing chain with total advance at most m, select nonplain steps with \(\Delta_i\le T\) whose connectors on the maximizing references cost at most H. If
\[
                F W\le m\le4P_*,
               \qquad (F+T+H)W^{1/2}\le m ,
\]
then
\[
                       \sum_{\rm selected}\Delta_i
                                    \le m L^{-2000}.             \tag{4}
\]
Indeed the error A of the repeated-position metric test is at most \(C(F L^a+T L+H+1)\) by (2) and the sibling estimate. Hence \(\log(m/A)\ge (C_0/3)\log^2(2L)\) eventually. By [the estimate before absorption](scale_movement.md#4-an-advance-bound), with \(l\le L+2\), one may force \(r\ge2010\log(2L)\) on each group by choosing \(C_0\) large. Singleton counts are harmless since the position count on each group is at least a constant times its summed advance. Sum over \(O(L)\) groups.

## 2. Density above the new threshold

For a charged proper raw menu or one of its unshifted sums X write \(m=m(X)=\max X,\ f=|X|-1\). We claim
\[
           m\ge F W^2\quad\Longrightarrow\quad
                         |X|\ge m/2-mL^{-1000}.                 \tag{5}
\]
The inverse logarithm error can be obtained at this threshold without any explicit information about the earlier density constants.

First obtain \(f\ge\beta m-O(F W L)\) with a fixed \(\beta>0\). At raw maximum \(m_0\ge F W\) repeat [the fixed coefficient argument](narrow_prices.md#3-a-fixed-positive-density-above-the-new-threshold) at the same cutoff \(D=\lfloor m_0/\log^2(2m_0)\rfloor\). The leaves and branching nodes cost \(O(B\log^2(2m_0))=o(m_0)\) beyond the retained raw terms. There are \(O(L^2)\) chains. On each the nonplain steps of \(\Delta_i\le8B\) without an incompatible nonbare slot are paid by (4) at \(m=m_0,\ T=8B,\ H=128B\) by [the short connector bound](scale_movement.md#2-the-prices-of-connecting-paths). In all, these cost \(o(m_0)\). If the plain count is \(o(m_0)\), the remaining independent raw and shore menus therefore have summed diameter \(\Omega(m_0)\). Their endpoint loss is \(O(D\log(2D))=o(m_0)\), as in the cited argument. Otherwise the plain gains suffice. Formally a sequence with \(f/m_0\to0\) would force the first alternative by the plain gain, then contradict its interval. This proves the fixed coefficient on large bodies. Pool all smaller terms in a sum at their common cutoff by [explicit endpoint loss](route_trim.md#an-explicit-interval-loss). This gives the stated initial estimate for all X since charged diameters are at least half the charged maxima.

For an increase from fixed coefficient \(\beta\) with error \(E_0=O(F W L^b)\) aim for \(\lambda=\min(3\beta/2,1/2)\). We check the thresholds in [the original ascent](no_raw_prices.md#3-quantitative-ascent-to-near-half-density). Use \(c=\min(\beta,\gamma)/8\),
\[
       T=\lceil4(B+2)/c\rceil,\quad
       A=\lceil 10(E_0+B+2)/c\rceil,\quad
       Q=\lceil C_\beta A L\rceil ,
\]
enlarging \(E_0\) to at least \(FW\) throughout. The improvement in Q is legitimate because we now have a **fixed** starting density coefficient. In detail, for a binary split into Y,Z in decreasing diameter order with \(m(Z)\ge A\), the two alternatives of the cited binary inequality pay at least c times the omitted maximum upon retaining a summand. When \(m(Z)<A,\ m(Y)>Q\), then
\[
                |Y|\ge\beta m(Y)-E_0>2C' A\log(2A)
\]
for \(C_\beta\) sufficiently large. Thus [additive gain](no_raw_prices.md#2-full-additive-gain-above-a-nearly-linear-threshold) pays the full diameter of Z, also enough. Accordingly a descent through binary splits above \(2Q\) has no loss in \(f-\lambda m\).

From any body below \(-4Q\) in \(f-\lambda m\), the maximizing child list has translation at most \(B+1\), giving a descent to an actual child as in [the step estimate](narrow_prices.md#4-half-density). A stop in a sum of maximum at most \(2Q\) would already contradict this deficit. There is no loss for \(\Delta>T\), for a plain step, or at a nonplain step of \(\Delta\le T\) with an incompatible nonbare alternative. In the last case, to check the strict gain hypothesis, the child deficit still exceeds \(3Q\) in magnitude. Its cardinality by the current coefficient and its hole count by the charged margin are each greater than \(2C'T\log(2T)\). Hence the gain is at least the diameter of the advance plus one, at least \(\Delta/2\) by [the cut formula (2)](no_raw_prices.md#1-actual-menus-and-maximizing-steps).

The remaining steps lose at most their actual \(\Delta\) each. On the resulting chain, (4) at \(H=16T\) applies when the initial m is at least \(FW\), with this same m covering the whole chain. Thus
\[
                          f-\lambda m\ge -4Q-m L^{-2000}.
\]
When \(\lambda<1/2\) keep \(5\beta/4\) as the new coefficient with error \(O(F W L^{b+1})\), using the trivial estimate below the starting threshold. After a fixed number of increases the final estimate gives (5), since \(W/L^b\) dominates any fixed power of L. This also gives (5) with the loss \(m L^{-990}\) on actual slot menus of maximum \(m\ge F W^2\), by the same translation of at most one upward and the unshifted maximum at most twice m as in narrow pricing. If the unshifted maximum is one below the cutoff, use the bound just proved with additive \(4Q\) instead.

## 3. Interruption estimates above the new threshold

Suppose \(R>F W^6\). Put
\[
                  S=FW^3,\qquad T=FW^4,\qquad H=FW^5 .
\]
Take the maximizing forest at R of [narrow pricing §§5–7](narrow_prices.md#5-counting-interruptions-by-total-advance), retaining the same cutoff \(\lfloor R/\log^2(2R)\rfloor\). In particular there are \(O(L^2)\) chains to price. On each we prove
\[
    \sum_{\substack{\rm nonplain\\\Delta_i\le T}}\Delta_i
                                             = O(R L^{-900}).   \tag{6}
\]
For steps without an incompatible nonbare slot, and those where its maximum is at most H, the cap bound gives a connector costing at most \(2H\). Apply (4) with \(2H\) as the connector limit and with \(m=R\).

On all remaining steps use [the rounded checkpoint calculation](narrow_prices.md#5-counting-interruptions-by-total-advance) separately on each dyadic floor d of advance. These steps have a genuine incompatible nonbare slot of maximum above H. Their advance menus are full sums of ordinary and one-spare terms plus units. Among the steps of this group take checkpoints starting with the first and then at stride \(\lceil C_8\log(2d)\rceil+1\). The intermediate group steps supply independent radius \(4d\) corrections, by the explicit loss and diameter at least \(d/4\) per step. For \(C_8\) sufficiently large the full sum has width at least \(10d\). Thus rounding positions down and prices up in units d never introduces a dyadic in a pair test. All other movements between consecutive checkpoints are held fixed at actual prices. No change in the referenced proof is needed here.

For clarity, we spell out why the **relative** density error still suffices even on the rounded axes. Every checkpoint cap uses the full large menu, translated by at most \(2\Delta_i\le 2T\), which is at most \(2/W\) times the original maximum. The ceiling operation merges at most d prices into one. The new maximum x lies between \(H/T=W\) and \(O(R/d)\). By (5) the new menu contains at least \(x/2-xL^{-980}\) prices. At a given dyadic floor b of x take windows of b consecutive rounded integer sites. Apply [the localized reflection estimate (1)](local_minimum_prices.md#1-a-finite-test-for-arbitrary-sets) with upper price \(2b\), threshold b, and absolute twice-cardinality error \(F'=\lceil 4bL^{-980}\rceil\). The count per window is
\[
                  O(L^2+bL/F'+F'L^4)=O(b L^{-970}).
\]
Here \(b\ge W/2\) dominates every power of L, so even the middle term is absorbed. There are \(O(R/(db))\) windows at this floor. Summing over \(O(L)\) price floors, multiplying by \(O(dL)\) for advances and stride, and summing over \(O(L)\) advance floors proves (6).

The same count on the original axis with no rounding and no translation bounds the number of plain steps on a chain with opposing maximum at least S by \(O(R L^{-960})\). We use this estimate on the uncut chains.

## 4. Conclusion

The net charge calculation in [narrow pricing §6](narrow_prices.md#6-many-plain-steps-remain) needs only (6), \(BL^2=o(R)\), and \(B/T=o(1)\). Indeed the total exposed units minus the number of frontier raw occurrences is \(\Omega(R)\) by the charged margin and explicit loss. The leaves and branching pay \(O(BL^2)\) of that net cost, the initial circuit at most \(M+O(L^2)\), and the unary steps of advance above T at most \((B+1)R/T\). Summing (6) over the chains forces \(\Omega(R)\) plain steps.

Cut at the steps above T, leaving \(O(L^2+R/T)\) runs, and mark the high opposing positions just counted unserved. Apply [interrupted alignment](interrupted_alignment.md#1-data-and-conclusion) on each run with cap cutoff S. This bounds all plain steps together by
\[
              O(L^2)\big(S(L^2+R/T)+O(R L^{-890})\big)=o(R).
\]
This is impossible and proves (3), hence (1) at the stated \(\nu\).

Finally put \(J=\lceil M^{1-1/100}\rceil\) on a proper rigid opening with an actual logical circuit. Use [the return-price cut](return_price_bridges.md) with its L of order \(\log(2M)\). The initial marks cost \(O((ML^3/J+L^2+1)^2)\). Each remaining edge of price at least J is on the original circuit. There are at most \(R/J=O(M^{1-1/100})\) such edges by the weaker exponent in the statement. Delete one endpoint of each. By monotonicity of the return core, no new heavy edges can appear. This proves the claimed removal. It need not preserve all incidences to the removed sites and does not give an absolute circumference bound.

[The finite checks](check_scale_movement.py) and [receipt](check_scale_movement.txt) include arithmetic threshold checks. They do not verify the graph inputs, the unevaluated constants or the limiting arguments.
