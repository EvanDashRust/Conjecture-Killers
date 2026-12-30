# Half density above linear prices and the parity condition on a long chain

30 December 2026 UTC. Written consequence of [linear cardinality](linear_terminal_unbounded.md), [ordinary movement lengths](ordinary_two_tracks.md), [route clipping](clipped_routes.md) and the earlier maximizing-chain arguments below. All thresholds are absolute and unevaluated. This result removes several qualifications on the final alignment problem. It does not bound M.

## 1. Results

Use any actual ordinary derivation strictly below the one-defect comparison N. Use \(D\le M\le K\le CD\) from [minimum pricing](cardinality_prices.md) with true slot minima. Use R for the maximum sum of **maxima** on a single logical circuit, also increased to three. Call a raw occurrence proper if it has a parent slot. For every proper raw body of terminal maximum p,
\[
                      p/K\longrightarrow\infty
       \quad\Longrightarrow\quad |A|\ge p/2-o(p)                \tag{1}
\]
on its true terminal menu A. The statement also holds for nonbare slots.

Suppose \(R/K\to\infty\). After restriction there exists a segment of a maximizing chain with the following properties.

* It has \(n\to\infty\) plain steps, each having advance exactly two. All other steps **together** have summed maximum advance \(o(n)\).
* All but \(o(n)\) plain steps have true opposing maximum \(o(n)\), uniformly.
* At any two plain steps in order the sum of their opposing prices and the intervening advances, including the first advance but excluding the second, is a genuine simple cycle length. All the choices inside this particular sum are independent.

The segment may also be required to have minimum parent maximum at least a fixed positive fraction of R. The n asserted here need not be that large. In particular, **if every nonplain step has an even advance then \(R=O(K)\)**. No cap on the number of plain steps needs to be imposed separately. The only possible cause of a forced odd advance is specified in §6.

## 2. The total cost of small movements

Use the [actual maximizing choices](no_raw_prices.md#1-actual-menus-and-maximizing-steps) from parent to any one selected child, always starting at proper occurrences. Write U for the entire menu of advances outside that child, \(\Delta=\max U=p-p'>0\). A plain step occurs exactly at a parallel opening with a single raw term in its continuing branch. At a nonplain step call it variable here if U contains a unit change. Otherwise call it thin. Thus every thin step is rigid with just one nonbare slot, containing just the one raw term, by the compatible-slot, three-edge-cut and parallel tests. Deleting the marker and that slot gives a bare graph with at most four marked sites. [Bare loss](embedded_loss.md) bounds its order by an absolute constant. At a thin step both the advance and a connector price are absolutely bounded, and a change of two is available.

For a chain with initial raw maximum m, the sum over all thin steps is \(o(m)\) uniformly as \(m\to\infty\). In [the clock inequality (5)](no_raw_prices.md#the-clock-for-selected-positions) use the two absolute bounds just obtained. A connector can be taken in the bounded bare graph by that construction. For the thin step count k the inequality gives \(k=O(m2^{-c\sqrt{\log m}})\), allowing bounded k separately.

For any \(T\ge1\) the variable steps with \(\Delta\le T\) satisfy
\[
   \sum_{\text{these steps}}\Delta\le
     C_1(K+T)\log_2(2+m/(K+T)).                                 \tag{2}
\]
Indeed by [ordinary movements](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus) the sum of the excess cardinalities of these menus is at least a positive constant times the corresponding summed maxima. Their diameters have at least the same lower bound. On any segment, when that mass in maxima exceeds \(C_2(K+T)\), the [uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test) therefore gives an interval of width at least K. All remaining movements in the segment may be fixed at their maxima.

Write \(\gamma>0\) for the uniform raw margin \(p-2d\ge1+\gamma p\) from [the physical decomposition](general_pole_geometry.md). Within a band of parent maxima \([L,2L)\) for \(L>C_3(K+T)\), split that range into a bounded number of half-open intervals of length at most \(\gamma L/8\). Steps whose child maximum falls outside its parent's interval number at most one per interval. Charge at most T for each counted crossing. For each internal segment the entire price drop is at most \(\gamma L/8\). If the interval from the preceding paragraph were present, it would absorb the **last child's full menu**, by the gap bound K. The combined excess of upper endpoint over twice the lower is at least \(\gamma L-\gamma L/8\) since the movement interval's lower end costs at most the drop. Close by the actual exterior of the first parent at minimum. This costs at most K because that body lies on a parent circuit in its own slot. This gives a forbidden physical cycle interval of positive excess. Thus only \(O(K+T)\) can be counted per band. Use doubling bands and charge the entire bottom part by its initial maximum, proving (2). No linkage choices from alternative descents have been combined.

Consequently the summed maximum of all nonplain steps with \(\Delta\le T\) is \(o(m)\) whenever \(K+T=o(m)\).

## 3. Ascent for unshifted sums

Work with charged proper menus \(X=1+A\), and with arbitrary nonempty unshifted arithmetic sums of such menus. Use \(m=\max X,\ f=|X|-1,\ d=\operatorname{diam} X\) in this section. The basic bounds
\[
                        f\ge\beta_0m,\qquad 2d-m\ge\gamma_0m
\]
hold with absolute positive constants. On an individual term use linear cardinality with two low sites and the ever-present unit pair, and use the raw margin for the charge. Both bounds add. Every such sum has a unit pair.

Set \(F_\alpha=f-\alpha m\). Suppose \(F_\beta\ge-E\) on all these objects with \(E=C_\beta K\). Aim for \(\alpha=\min(3\beta/2,1/2)\). For \(c=\min(\beta,\gamma_0)/8\), every split \(Y+Z\) above a total threshold \(C_4 K\) gives
\[
              F_\alpha(Y+Z)\ge F_\alpha(W)+c\,m(W')
                                                               \tag{3}
\]
for some ordering \(W,W'\) of the two operands. To check, take \(d(Y)\ge d(Z)\). The [binary sum test](no_raw_prices.md#3-quantitative-ascent-to-near-half-density) gives the minimum of
\[
 F_\alpha(Z)+(\gamma_0/2)m(Y),\qquad
 F_\alpha(Y)+(2\beta-\alpha)m(Z)-2E-1 .
\]
This suffices when \(m(Z)\ge10(E+1)/c\). Otherwise a fixed number k of arithmetic copies of Z, translated to minimum zero, covers every residue modulo \(d(Z)\). Indeed the uneven estimate at height \(d(Z)\) gives total endpoint losses at most \(24d(Z)/\beta_0+2\), so one fixed k works. Take \(C_4\) sufficiently large so \(|Y|>2k d(Z)\). Then the [full additive gain lemma](no_raw_prices.md#2-full-additive-gain-above-a-nearly-linear-threshold) gives gain at least \(d(Z)\), proving (3) also in this case. The copies are numerical only.

For an individual parent of negative \(F_\alpha\) below \(-C_5 K\), expand a maximizing route. The [enclosed length bound](clipped_routes.md) applies because this is a proper occurrence. The parent's charged maximum is the sum of selected child charged maxima plus a translation at most \(C_6 K\), since the unit cost on any slot is at most one more than its child count. The corresponding translated sum is contained in the parent.

Apply (3) recursively. For \(C_5\) sufficiently large the descent through the arithmetic sum cannot stop at a small sum or an empty route, since \(F_\alpha\ge-m/2\). It reaches a selected actual child with
\[
              F_\alpha(X)\ge F_\alpha(X')+c\Delta-C_6K ,
\]
as \(\alpha+c\le1\), and any negative translation helps. Thus there is no loss when \(\Delta>T=C_6 K/c\). A plain step also has no loss since cardinality increases by at least one as recalled in [the plain-step test](no_raw_prices.md#1-actual-menus-and-maximizing-steps). At other steps the loss is at most \(\Delta\), since the child is available with a fixed translation.

From any numerical sum start with (3), then descend just one actual chain while below \(-C_5 K\). The maxima decrease strictly between actual bodies. From an initial maximum m with \(m/K\to\infty\), all losses together are \(o(m)\) by §2. This also holds if the first actual body has much smaller maximum, by using m itself in the estimates there. Thus \(F_\alpha\ge-o(m)\). Unless \(\alpha=1/2\), this gives \(F_{5\beta/4}\ge-C_7K\) uniformly by enlarging the fixed ratio threshold. Start at \(\beta_0\), decreased if necessary, and iterate only an absolute number of times. This proves (1). For slots the positive translation above the corresponding sum of charged menus is at most one and the unshifted maximum is at most twice the true maximum.

## 4. A chain with many plain steps

Start on a true maximizing circuit of price R. Expand every raw body of maximum above \(\tau R\) by its maximizing route, for a fixed small \(\tau>0\). Regard the circuit itself as the initial node. All expanded raw terms are proper. The expanded tree has \(O(1/\tau)\) leaves, branching vertices, maximal unary chains and children of branching vertices altogether **when only expanded children are counted**. This follows because distinct leaf maxima are simultaneously included in R, counting each occurrence separately.

Let U be the summed actual unit costs now exposed, f the number of unexpanded frontier terms, A the sum of their maxima, so \(R=U+A\). All have a unit change and linear cardinality, with maxima \(\le\tau R\). The uneven sumset estimate now gives
\[
                  U-f\ge\gamma A-C_8\tau R.                    \tag{4}
\]
Indeed use the interval after losing \(O(\tau R)\) at each end. Every choice gives a physical simple cycle, so its upper endpoint is below twice its lower. Add the raw margins from §2. If the trimmed interval is empty the same bound follows by comparing its two endpoints directly, including the case of no terms. Since \(R\le(U-f)+2A\), for sufficiently small fixed \(\tau\) we have \(U-f=\Omega(R)\).

Charge each expanded node its true unit cost minus its number of unexpanded children. The initial node and all nonunary nodes together contribute at most \(O_\tau(K)\), by the route length bound and one extra unit per expanded child. For each unary step use the advance toward the unique expanded child. The same net charge at one such step is at most \(C_9 K\), and it is also at most \(\Delta\). Steps with \(\Delta>\sqrt{KR}\) thus have total charge at most \(O(\sqrt{KR})\), since the advances total at most R. Use §2 on each of the bounded number of chains for all other nonplain steps. Thus some unary chain contains \(\Omega(R)\) plain steps.

On this chain at most \(o(R)\) plain steps have opposing maximum at least \(\epsilon R\), for every fixed \(\epsilon>0\). Indeed for a nonunit opposition (1) holds, and all such maxima are at most R. On the cumulative axis of maximum advances the pair test of §1 holds by [nested physical substitution](no_raw_prices.md#the-clock-for-selected-positions). Apply [the three-reflection argument](no_raw_prices.md#4-local-quantitative-three-reflections) on the bounded number of dyadic ranges of maxima and position intervals per range.

Here is the rate check. On a dyadic range \([p,2p)\) its proof works with any sufficiently small **fixed** loss fraction \(\eta\), with an absolute bound \(C_{10}p\eta^{1/6}+o_\eta(p)\). The high-prefix part costs \(O_\eta(\log^2(2p))\), and the window and triple parts are identical with that fixed tolerance in place of the varying one there. First use (1) for sufficiently large R at fixed \(\epsilon,\eta\), then let \(\eta\) decrease. This asserts no power rate in \(R/K\).

## 5. A single nearly uninterrupted segment

Choose \(H\ge\max(8,K)\) with \(H=o(R)\) sufficiently slowly relative to R so just \(b=o(R)\) plain sites on the chain have opposing maximum above H. Cut at all steps with \(\Delta>T=\sqrt{HR}\), omitting those steps. The remaining segments together pay
\[
    \sum_{\rm segments}\left(
       H + \#\{\text{plain sites of maximum above H}\}
                 +\sum_{\text{nonplain}}\Delta\right)
       \ \le\ H(1+R/T)+b+o(R)=o(R)
\]
by §2. No plain step was cut. By averaging with the number of plain sites as weight obtain a segment for which the bill is \(o(n)\). Trim the ends to start and end at plain sites. This proves the asserted reduction, with \(H=o(n)\).

If every interruption has an even choice, fix it. On the resulting even coordinate lattice fill each skipped position by an unserved site. This costs \(o(n)\) gaps, so there is an aligned list of length \(n+o(n)\), with \(o(n)\) unserved sites including the high caps. Other plain sites offer either a unit or an even power at least four through the true leads, as in [the plain comparison](interrupted_alignment.md#4-application-to-actual-nested-steps). Take S the first power strictly above H. The [aligned counting lemma](mixed_aligned.md#counting-lemma) gives \(n\le o(n)+O(S)\), a contradiction.

## 6. The only possible parity change

If no even advance is available, the step is thin by §2. If the two marks e and g share a site v, remove v. The residual graph is 2-connected and the advancing part uses an arbitrary path between the two other ends. There are at most three low sites, all of degree at least two, since v is a marker end of degree three in the skeleton. Thus the graph cannot be bipartite by [weighted capacity](capacity_rainbow.md) in both directions. On a 2-connected graph an odd cycle gives both path parities between the stated ends, by two disjoint links and the two arcs, a contradiction.

For disjoint marks use the [signed two-edge criterion](short_signed_routes.md#a-signed-criterion) on the simple 3-connected skeleton, labeling every other edge one. If both totals are not available modulo two, \(W=F-\{e,g\}\) is bipartite, writing F for the skeleton and deleting edges only. It is an actual dyadic-free bare subgraph strictly below N with minimum degree two. The capacity inequality gives exactly four bivalents. Both orientations are tight and the split of these four sites is \((2,2),(0,4)\) or \((4,0)\) by [the shore calculation](capacity_shores.md). In particular **every** disjoint linkage between the mark pairs has even total, by adding the endpoint colors. To change to odd one must use exactly **one real unit lead and one identification** on g.

Neither side of W can have all degrees at most three, by [the rainbow reduction](capacity_rainbow.md). The comparison there applies because a smaller unrestricted witness would already be a smaller member of the one-defect class. Even after repeatedly removing edges with both ends high inside W until no such edge remains, the same capacity conclusion holds on the resulting graph. The bivalents and the order do not change. No claim that the trimmed graph is 3-connected is used.

Consequently \(R=O(D)\) throughout any class without this configuration, for instance if all outside interfaces of each one-child slot are paid, or in subcubic physical bodies. In a subcubic body the identified end of g would have its two remaining bare incidences and both child incidences, impossible. More generally a uniformly bounded number of these odd steps per chain suffices by splitting §5 into boundedly many subsegments. At unrestricted degree W itself has bounded order by the bare bound, but that does not by itself bound its repetition.

See [the further arithmetic restrictions](plain_parity_images.md) and [checks](check_plain_parity_images.py) with [receipt](check_plain_parity_images.txt). These tests are finite checks of auxiliary identities. They do not certify the structural inputs or a resolution of the unrestricted problem.
