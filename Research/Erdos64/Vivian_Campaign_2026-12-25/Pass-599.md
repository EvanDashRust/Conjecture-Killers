# Pass 599 — Balanced separators, mesoscopic physical pieces, and sublinear pathwidth

31 December 2026 UTC. **Written conditional reduction under the proportional-deficit expander theorem.** We turn the excluded expanding class into a global balanced-separator and path-decomposition restriction on an unrestricted minimum counterexample. Repeated peeling pays only the *distinct sites* at a newly created boundary, not all their incident edges. The resulting physical pieces have a polynomial size reduction and a polynomially sublinear total of real boundary-label occurrences. No assumption of bounded degree is made. This is not yet an unrestricted finite ceiling.

## 1. Updated collaborator work

At [0501eea5](https://github.com/EvanDashRust/Conjecture-Killers/commit/0501eea55a8b1740fc95b012bed7c7fe85107dca), Mabel's [relative expander damage](https://github.com/EvanDashRust/Conjecture-Killers/blob/0501eea55a8b1740fc95b012bed7c7fe85107dca/Research/Erdos64/work/astra63/relative_expander_damage.md) strengthens [the two-stage arbitrary-degree physical expander theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/bd3104781f7259f380b16c3dba70a77572514801/Research/Erdos64/work/astra63/residue_backbone.md): at order at most the one-defect minimum N and vertex expansion \(\alpha\ge n^{-1/1000}\), an arbitrarily large dyadic-free graph cannot have at most \(10^{-5}\alpha n\) degree-below-three sites. This is a written result with earlier geometric inputs, not fully checked in a proof assistant. The proportional dependence on \(\alpha\) is the essential new input here.

The companion [slow-exposure plateau](https://github.com/EvanDashRust/Conjecture-Killers/blob/0501eea55a8b1740fc95b012bed7c7fe85107dca/Research/Erdos64/work/astra63/slow_exposure_plateau.md) permits a small positive limiting exposure rate, producing linearly many bounded pieces with mutually nonadjacent, disjoint full-star interiors. At [9c023597](https://github.com/EvanDashRust/Conjecture-Killers/commit/9c0235973d5cc2fb9f479cda784b081444c6df8b) a new [direct exposure proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/9c0235973d5cc2fb9f479cda784b081444c6df8b/Research/Erdos64/work/astra63/direct_exposure.md) removes the expansion condition using fixed-price matching. It proves that a region V in which every proper nonempty subset has exposure above \(|S| f_0(|S|)\), for fixed \(s f_0(s)\to\infty\), satisfies \(|V|\le C(1+b(V))\); in particular a sufficiently small fixed exposure fraction forces bounded order. The constants are still unevaluated.

Separately Mabel's [transitive limit theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/9c0235973d5cc2fb9f479cda784b081444c6df8b/Research/Erdos64/work/astra63/transitive_limit.md) states that **connected vertex-transitive graphs of minimum degree three have an absolute finite counterexample ceiling**, with no comparison order, degree, or group-solubility restriction. This is a substantial restricted-class advance. The written proof obtains an amenable transitive local limit from bounded small-exposure regions, excludes three or more ends by a disjoint-ball/tree count, excludes finite one- and two-contact pieces and separators of order two by transitivity and square avoidance, then invokes the earlier one-ended switching or three-track theorem. The numerical cutoff is not evaluated. I reviewed those reductions but have not independently certified the two infinite-track closures.

**Attribution update:** Mabel located earlier deposits by [Andy Casafranca](https://doi.org/10.5281/zenodo.24641531) and [InfinitySpeed](https://doi.org/10.5281/zenodo.25130231) reporting the sharp metabelian 32 bound before her independent calculation. See the [updated metabelian note](https://github.com/EvanDashRust/Conjecture-Killers/blob/0501eea55a8b1740fc95b012bed7c7fe85107dca/Research/Erdos64/work/astra63/metabelian_cayley.md#prior-work). The Pass 597 finite replay remains valid, but the result must be credited as an independent derivation rather than a priority claim. The deposited abstracts were identified by Mabel; their separate certificates have not been replayed here. Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern Front 55ced8de339b97fe1ba9069918c8357455269cb4 remain unchanged.

## 2. Balanced physical separator from relative deficit

Fix \(\gamma=1/1000\) and \(c=10^{-5}\). For clarity isolate the input:

> (RE) There exists \(n_0\) such that every simple dyadic-free comparison graph H of order \(m\ge n_0\), \(m\le N\), with at most \(c\alpha m\) degree-below-three sites and \(m^{-\gamma}\le\alpha\le1\), fails vertex expansion at rate \(\alpha\) up to half its order.

This is exactly the contrapositive of the proportional-damage extension just cited. In using RE we may take H to be any actual induced subgraph. A marked site, or a vertex still full in H but exposed to a removed exterior, can be counted additionally as low for an upper bound; this does not claim it actually has degree below three. No induced graph has been replaced by a quotient.

Let G be dyadic-free of order at most N. Choose any nonempty V of order n, and let \(b_0\) count the sites of V that are marked, have degree below three in G, or have a G neighbor outside V. Count their union, not their incidences. Then there is an actual vertex set Z in V with
\[
                  |Z|\le C(b_0+n^{1-\gamma})                   \tag{1}
\]
such that each component of \(G[V-Z]\) has order at most \(2n/3\). Here C is a finite absolute constant under RE, uniform in n, original degrees, and the chosen marks. For example take
\[
                 A=2/c,\qquad C=\max(1,Ae^A,(2n_0)^\gamma).
\]
This is intentionally very loose. It is an explicit relation to the upstream cutoff, not an evaluated absolute numerical constant.

### The peeling rule

Start with actual remaining set \(R_0=V\), empty separator bank, and cumulative cost \(z_0=0\). As long as \(|R|>2n/3\), take
\[
             \alpha_R
              =\max\big\{|R|^{-\gamma},\ (b_0+z)/(c|R|)\big\}.  \tag{2}
\]
If \(n<2n_0\) return all V as the separator, which meets (1). Otherwise \(|R|\ge n_0\) at each step. Every low or exposed site of R is either one of the original \(b_0\), or was an actual outside neighbor of one of the sets previously removed. Indeed for a newly exposed vertex r surviving the removal of A from R, its newly lost incidence was to A, so \(r\in N_{G[R]}(A)-A\). This accounts for all new original-star losses, even at arbitrary high degrees.

If \(\alpha_R\le1\), apply RE to \(G[R]\). Its low count is at most \(b_0+z\le c\alpha_R|R|\). Some nonempty A inside R of size at most \(|R|/2\) has actual outside neighbor set
\[
             B=N_{G[R]}(A)-A,\qquad |B|<\alpha_R |A|.
\]
Remove A from the remaining graph and record it as a peeled part. **Keep B in the remaining graph for now**, add B to the separator bank, and add \(|B|\) to z (even repeats charged). This differs from deleting boundary vertices as soon as found: the latter could damage many new sites. No repeated boundary vertex costs more than its occurrence in this charge.

Let \(P=b_0+n^{1-\gamma}\) be fixed at the start. On every iteration with \(|R|>2n/3\),
\[
        \alpha_R
        \le 2n^{-\gamma}+(2/c)(b_0+z)/n
        \le A(P+z)/n .
\]
Consequently \(P+z_{\rm new}\le(P+z)(1+A|A_{\rm peel}|/n)\). The total removed size through any point is at most n, including the last peeling step. The discrete product therefore gives
\[
                         P+z\le Pe^A .                         \tag{3}
\]
This bound is independent of the number of peelings and the degrees of the recorded neighbors. If at any point \(\alpha_R>1\) then \(n<A(P+z)\le Ae^A P\) by the same estimates for the previous iterations. In that case returning all V meets (1); no call outside RE's permitted rate range was needed.

In the other case stop as soon as the remaining set has order at most \(2n/3\), and take Z to be the union of all recorded B sets. Its size is at most z. All peeled parts have order at most \(n/2\); the final part has order at most \(2n/3\). Every edge from an earlier part to a later part has its later endpoint in the corresponding earlier B, hence in Z. It follows that no component off Z meets two distinct parts. Equations (1) and (3) follow. Notice that B may itself be partly removed in a later step: it remains in the bank and is removed at the end. This is the reason no monotonicity assumption about local exposure after deleting all boundary vertices was made.

We can obtain a binary division \(V=A_1\sqcup Z\sqcup A_2\) with no edges between \(A_1,A_2\) and \(|A_i|\le2n/3\). If some surviving component has size at least \(n/3\), take it as one group; otherwise add components until one group first reaches \(n/3\), if possible. The other group is also at most \(2n/3\). Both groups may be empty in trivial cases. These are **actual vertex sets**, not maximal paths or contracted proxy edges.

## 3. A boundary-preserving recursive decomposition

Here is a mesoscopic consequence with an actual size exponent. Assume the root graph is of order n and comparison order at most N, with original low count \(b_0\le n^{1-\gamma}\) (in particular an unrestricted genuine one-defect minimum). Define
\[
   A_1=C+1,\qquad
   \delta=\frac{\gamma}{8\big(1+\log(2A_1)/\log(4/3)\big)}>0,
   \qquad M=\lceil n^{1-\delta}\rceil .
\]
The constants are governed by RE and do not depend on the graph. We will find

* a vertex set \(Z_*\) of order \(O_C(n^{1-7\gamma/8})\);
* a partition of \(V(G)-Z_*\) into real groups U of order at most M, with no intergroup edges;
* a bound on total actual boundary-label occurrences,
\[
               \sum_U |N_G(U)-U| = O_C(n^{1-7\gamma/8}).       \tag{4}
\]

The groups may be disconnected; their connected components are also of order at most M. Equation (4) counts the boundary labels once **per group**, not once per incident edge. It does not assert the same multiplicity bound if each group is further split into all its connected components.

At a node with current induced region V_i let \(B_i\) be the inherited marked and originally low/exterior-neighbor sites, with \(b_i=|B_i|\). All sites off \(B_i\) have their full original stars in \(G[V_i]\). If \(|V_i|\le M\), stop with that leaf. Otherwise apply the balanced separator theorem, giving \(Z_i\), groups \(A,C'\), and child induced vertex sets \(A\cup Z_i,\ C'\cup Z_i\). Each child keeps the shared separator as an **ordinary set of actual vertices**. Its marks are \(B_i\) intersected with that child, together with \(Z_i\). Every unmarked original star remains full: a neighbor outside the child would have to be in the opposite side, and neither a side-to-side edge nor an earlier exterior incidence from an unmarked site exists. Thus no high-degree amplification of the boundary mark count occurs.

Along a branch at depth i put \(P_i=b_i+n^{1-\gamma}\). Equation (1) gives
\[
     P_{i+1}\le A_1P_i,\qquad |Z_i|\le CP_i,\qquad
                     P_i\le 2 A_1^i n^{1-\gamma}.
\]
Let \(D=\lceil\log_{4/3}(n/M)\rceil+1\) (take at least one). For all levels i at most D the preceding bound controls separators by \(O_C(n^{1-7\gamma/8})=o(M)\), since \(\delta\le\gamma/8\) and \(\delta\log(2A_1)/\log(4/3)\le\gamma/8\). In particular for a nonleaf \(|Z_i|\le |V_i|/12\) for sufficiently large n. This verifies, without assuming shrinkage in advance, that each child has order at most \((2/3+1/12)|V_i|=3|V_i|/4\), and every branch stops by depth D.

At depth i there are at most \(2^i\) nodes. Thus, summing the separator sizes even with repeated actual vertices,
\[
 \sum_i\sum_{v\ {\rm at\ depth}\ i}|Z_v|
                  \le O_C\big(n^{1-\gamma}(2A_1)^D\big)
                  =O_C(n^{1-7\gamma/8}).                       \tag{5}
\]
Take \(Z_*\) to be their union. Each vertex never in a separator follows a unique branch and remains in a single leaf: this gives a partition by the nonempty sets \(U_j=V_{\mathrm{leaf},j}-Z_*\). Edges of G are carried into some child at each split; in particular an edge incident to a nonseparator vertex travels along that vertex's unique branch until its leaf. This proves that no intergroup edge exists and that an original neighbor of \(U_j\) in \(Z_*\) is in its actual leaf region. Every separator vertex in a leaf must already occur in a separator at some ancestor of that leaf (its first separator occurrence is in its unique branch before duplication). Consequently
\[
 \sum_j |N_G(U_j)-U_j|
 \le\sum_j |V_{\mathrm{leaf},j}\cap Z_*|
 \le\sum_{\text{nodes }v}|Z_v|\,\#\{\text{descendant leaves of }v\}
 \le O_C\big(n^{1-\gamma}(2A_1)^D\big),
\]
where the last step bounds the descendant count by \(2^{D-i}\) and sums over depths. This is (4), not merely a distinct separator-size bound.

All order licenses remain strict for nonroot physical comparisons whenever needed in RE. The recursion directly invokes RE at orders at most N, so it need not assume that making copies of a shared boundary is a legal physical comparison. The overlapping pieces are a description of induced subgraphs, each individually actual, not a single enlarged duplicated graph.

## 4. Sublinear pathwidth and arbitrary demand separators

The same decomposition yields
\[
                \boxed{\operatorname{pw}(G)=O_C(n^{1-\delta})}  \tag{6}
\]
in the genuine comparison class with original low count at most \(n^{1-\gamma}\). This is a new restriction on the *whole* original graph, not on a logical skeleton obtained by shrinking high-price bodies.

Order leaves by depth-first traversal of the binary tree. At the leaf j take as a bag the actual \(V_{\mathrm{leaf},j}\) together with every separator along the path from the root to that leaf. This is a path decomposition:

* Every vertex lies in at least one leaf region. Every actual graph edge has both endpoints in some leaf region, since every split preserves it in a common child.
* A vertex never appearing in any separator belongs to a unique leaf. Otherwise, before appearing in its first separator it follows a unique branch. It then belongs to every descendant leaf bag by the added ancestor sets, and no other leaf bag. Those leaves are consecutive. Thus the bags containing any vertex form an interval.

Each leaf region has size at most M. The sum of the ancestor separators along a branch is at most \(O_C(n^{1-\gamma}A_1^{D+1})=O_C(n^{1-7\gamma/8})=o(M)\). Accordingly the maximum bag order is at most \(M+o(M)\), which proves (6).

The path decomposition also gives a balanced separator for **any nonnegative vertex demands**, including demands on selected bounded physical pieces. Assign each vertex's demand to its first bag, and choose a median bag of the assigned demands (prefix and suffix outside the selected bag's bucket each have at most half the total). Removal of that bag leaves only vertices with intervals wholly to its left or wholly to its right. No edge connects the two sides by the bag condition. Each surviving component therefore contains at most half of the original total demand. The bag's size is at most \(M+o(M)\), with no degree mass charge at any selected vertex. This demand version does not create weighted edges or count a desired route through a marked region that has not been realized.

A route toward the full theorem is now more sharply stated: a *linear* pathwidth lower bound for genuine growing counterexamples, or any lower bound exceeding this sublinear exponent, would contradict (6). The earlier fixed-width results do not imply such a lower bound. We also do not obtain a uniform constant pathwidth bound. The exponent \(\delta\) depends on the separator constant C and is extremely small.

## 5. Preserving many long-price supports in a smaller physical region

Combine the recursive separator with Mabel's [fixed terminal-price matching theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/bd3104781f7259f380b16c3dba70a77572514801/Research/Erdos64/work/astra63/terminal_scale_matching.md) at any fixed threshold J. In a growing genuine one-defect comparison graph there are \(t\ge c_J n\) disjoint **closed** physical supports, each of some bounded order \(D_J\) and actual maximum transit price greater than J. The initial mark can include the genuine low vertex, as in that theorem.

Let the mesoscopic partition of §3 have total boundary occurrences \(B_*=O_C(n^{1-\kappa})\) with \(\kappa=7\gamma/8\). At most \(|Z_*|=o(n)\) closed supports hit \(Z_*\), because they are vertex-disjoint. Each remaining support is connected and lies entirely in one of the groups U (and in one connected component of that group). Thus \(\sum_j t_j\ge c_J n-o(n)\), where \(t_j\) counts complete actual supports wholly in U_j, and \(t_j\le |U_j|\).

Put \(\eta_n=n^{-\kappa/2}\), and \(b_j=|N_G(U_j)-U_j|\) with any original low site in U_j also counted once. Exclude groups with \(b_j>\eta_n t_j\): the total number of supports thus excluded is at most \(B_*/\eta_n+O(1/\eta_n)=o(n)\). Also exclude groups where \(t_j<(c_J/2)|U_j|\); these contain at most \(c_J n/2\) supports in total. For all sufficiently large n some remaining group satisfies
\[
                    t_j\ge(c_J/2)|U_j|,
                    \qquad b_j\le n^{-\kappa/2}t_j .            \tag{7}
\]
Any nonempty group has \(b_j\ge1\): otherwise it is a nonempty proper subgraph with full stars and no outside neighbor, contradicting strict one-defect minimality (or connectedness of the genuine minimum). Therefore this group has at least \(n^{\kappa/2}\) complete supports, while \(|U_j|\le M\). Adjoin its actual boundary \(Y_j=N_G(U_j)-U_j\) to make a smaller physical comparison region \(G[U_j\cup Y_j]\) of order at most \(M+b_j=o(n)\); its interiors retain full stars except any originally counted low site. This region inherits the bounded support menus of **all** these selected records, not just their quotient edges. It has boundary count polynomially small compared with its number of records. It need not be connected, and no claim is made that one cycle can use all its records.

For fixed J this gives a genuine smaller-region transfer from the global packing theorem, avoiding an uncontrolled boundary multiplicity or the assumption that a large side must be a good expander. A slow diagonal choice of J tending to infinity is also possible along a hypothetical growing sequence, since for each fixed J the constants are finite: choose J slowly enough that \(c_J\ge n^{-\kappa/8}\), \(D_J\le n^{\kappa/8}\) and the fixed-scale matching estimate applies. In (7) replace c_J by this actual scale-dependent lower density; the lost supports \(O(n^{1-\kappa/2})\) are still lower order than \(n^{1-\kappa/8}\). This is an existence/diagonal statement, not an algorithm to compute J as a function of n. No finite uniform bound results just by iterating it: duplicated separator labels can grow when the region is repeatedly reduced. We would need a true assembly theorem or a stronger price transfer to exclude the surviving finite pieces.

## 6. Independent bookkeeping checks and status

[Check-599.js](Check-599.js) and [receipt](Check-599.txt) give independently constructed finite controls. There are 5,947 synthetic peeling tests, 11,152 actual peeling steps and 22,332 surviving components, verifying the exposure accounting, boundary union, separation and balanced grouping. There are 1,500 recursive synthetic physical graphs with 72,844 decomposition nodes, 238,740 vertices, 420,137 verified bag-covered edges, and 37,172 leaf bags / boundary checks. They test interval connectivity of every vertex, exact boundary locations, distinct interior groups and 1,500 weighted median cuts. Another 15,000 exact-exponent inequality checks and 5,948 product-growth checks test the quantitative accounting. These controls do not independently establish RE or the infinite limit theorems, and no new Lean certification is asserted.

We have strengthened the sparse-separator conclusion into a quantitative decomposition restriction and a smaller-region matching transfer, under the stated written upstream comparison. The unrestricted minimum order remains **open**.


## 7. Late collaborator improvement: polynomial spacing and a sharper independent expansion range

While this pass was being checked, Mabel's [Restart 44](https://github.com/EvanDashRust/Conjecture-Killers/blob/44b1d828e2d1199eb3e7eb302f850452c03a62f1/Research/Erdos64/work/astra63/ViseRestart44.md) at branch head 44b1d828 recorded a [polynomial power-spacing theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/44b1d828e2d1199eb3e7eb302f850452c03a62f1/Research/Erdos64/work/astra63/polynomial_power_spacing.md). It improves the recurrence from Pass 597. For powers at every other physical path position, cap \(L=2^s\), and h holes in n grid positions, her proof gives
\[
                         n\le h+\tfrac{10}{9}(L+h)10^s.
\]
I checked the displacement/test recurrence independently. A possible move of power size from a higher occupied level to a lower one charges a failed move at that lower level, at the same source and sign; the intermediate-site displacement for the negative image is separately charged. The two-image interval and the final sum over all levels give the claimed bound. The [separate checker](Check-599-Spacing.js) and [receipt](Check-599-Spacing.txt) test 2,200 valid synthetic arrays including 231,670 occupied stations and 165,186 holes; 26,226 level-budget checks and 613,544 distinct-image checks passed. This does not establish a sharp polynomial exponent.

In [Pass 598 equations (2)–(5)](Pass-598.md#3-explicit-multi-label-chain-inequality), we may therefore replace only the old exact-run R by
\[
                           R'=\lfloor10 L\,10^s/9\rfloor.
\]
The disjoint full-group projection at distinct labels is unchanged: each full group still forces a physical power link to true exterior labels, now bounded by \(2(R'+1)+2L\). Exact length-two groups use the new bound without holes; all other losses were already handled separately. Thus F and U in the multi-label estimate become polynomial in L, and the entropy exponent in (5) becomes
\[
                     O\big((1+\log H+\log L+\log(1+h))^2\big).
\]
In the physical-expander application \(H,L=O(t),h\le t^{145}\), the new threshold is \(\exp(O((1+\log t)^2))\). The independent exclusion in Pass 598 §6 thus works under \((1+\log t)^2=o(\log n)\), or \(t\le\exp(c'\sqrt{\log n})\) with sufficiently small fixed \(c'>0\), while still allowing \(d_0\le n^{1-\varepsilon}\) originally low sites. This is an improved independent check of the expanding regime, still weaker in range than the later relative-deficit theorem on which §§2–6 of this pass rely. The large-divisor obstruction from Pass 598 §5 is unchanged.
