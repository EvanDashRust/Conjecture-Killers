# Pass 298 — A left-hand density gap for true rigid torsos without a degree cap

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** Passes 296–297 bounded the right-hand edge density of the actual-minimum second quotient at fixed slot cost. This pass supplies a complementary **left-hand** restriction on the same logical structures: near-cubic large torsos are impossible at fixed child bound, even if a few of their vertices have arbitrarily high degree. The argument replaces the global maximum-degree assumption in a principal controlled-skeleton result by a bound on the degree of a retained low-degree region, using a purely topological bounded-degree completion. Consequently the total excess degree above three must grow linearly with the logical order in every growing fixed-child family. This is a conditional statement on the rigid skeleton and second quotient, not an improvement of the unrestricted density floor 3/2 and not a universal ceiling.

The constants in the inherited bounded-degree geometric theorem are unevaluated. The finite graph construction and the degree accounting here are independent of its numerical strength.

## 1. A bounded-degree topological host completion

Let X be any finite simple logical subgraph of a simple 3-connected host R, marking every retained vertex with a lost incidence from R. The host can include a virtual edge, but only the retained edges of X have physical prices. Suppose the actual retained logical maximum degree is at most D0, even though R itself may have unbounded degree. Let Z be the marked sites, padded to at least three when |X|>=3. In particular for every nonempty S off Z with at least three other sites in X, the exterior neighbor set of S in X has at least three vertices: all its original R incidences are restored within X and the original R is 3-connected.

**Construction.** With z=|Z|>=3, take a disjoint prism on two cycles of length 3z, with the matching between them. It is a simple cubic 3-connected graph. Use the 3z distinct vertices of its first cycle in groups of three, one group per marked vertex of X, and join that marked vertex to all its three assigned vertices. Call the resulting entirely topological graph R'.

The prism's 3-connectivity follows directly from its two rails: after removing both sites on one rail the other remains connected and each remaining portion of the first rail has a matching link; after one deletion on each rail both rails remain paths connected by at least one surviving matching edge. Removing fewer sites is immediate.

Now remove arbitrary at most two vertices from R'. The auxiliary frame remains connected. Every surviving marked vertex still has a frame neighbor. Every component of the remaining X contains a surviving mark: if a surviving component S were mark-free then the three padded marks are outside it, and all its original host neighbors lie in X. Its only possible exterior neighbors in X would be the at most two deleted sites, contradiction. Hence every such component connects to the frame. R' is 3-connected.

The maximum logical degree of R' is at most max(D0+3,4). The frame contributes 6z vertices; no artificial frame vertices are counted as retained original anchors. One may designate an unused frame edge as a virtual marker if the connectivity formulation calls for a marker. All frame edges and attachment edges are omitted from X. They have **no physical slot, price or cycle length**. The real degree-five or degree-ten anchors at the boundary of X are not being physically replaced by a prism. This construction supplies only a bounded-degree graph for testing topology and damaged stars.

If X has fewer than three sites it already has bounded order.

## 2. Scope of the controlled-skeleton implication

Use Mabel's [bounded logical degree at fixed circuit cost](https://github.com/EvanDashRust/Conjecture-Killers/blob/1cc8bfd84c148580b5cca92994951980aa24d618/Research/Erdos64/work/astra63/controlled_skeleton.md). Its proof states that a retained logical region of a bounded-degree 3-connected skeleton, with d lost sites and fixed circuit inequality

    sum_(f in C) (eta M_f+z_f) <= |C|+K                 (1)

on simple logical circuits, has order at most C_(Delta,eta,K)(1+d). Here M_f is the sum of charged child maxima and z_f counts its zero joins. All retained slots are real physical expansions in an original dyadic-free body below the one-defect minimum. The constants are not evaluated.

There is a host-only version of this deduction: the underlying 3-connected graph, including all omitted edges, is used for connectivity and for controlling damaged sites, not for prices of omitted edges. Under the same written geometric inputs, one may use the bounded-degree R' just constructed, retaining only X and its original real slots, provided those slots are in the original actual body with the same legitimate finite comparisons. In particular a fixed bound D0 on the *retained* logical degree suffices, even if the actual original R degrees at omitted sites and marked anchors are arbitrarily high. Here is why the proof does not need any physical realization of the new frame.

* In [weighted patch extraction](https://github.com/EvanDashRust/Conjecture-Killers/blob/1cc8bfd84c148580b5cca92994951980aa24d618/Research/Erdos64/work/astra63/weighted_patch.md), logical 2-degeneracy follows from actual subgraphs of the retained physical body of order below N. The bridge count and the three exits away from damaged sites use the topological host. All extracted patches use real slots from X, with the same child comparisons and circuit budget.
* In the packing and remote-return proof of controlled_skeleton, every cycle, path, fan, and replacement is in X or a further subgraph of X. The separator only needs three exits of an undamaged set and control of neighborhoods by bounded logical degree. A deleted slot is not an eligible physical connection. The same R' topology provides the required 3-connected completion for these exit statements.
* Localization uses the bounded degree for every deletion's incidence count, neighborhoods, and the outside vertex boundary **in the retained physical graph**. The omitted frame is not part of that ambient physical graph. All nonmarked retained anchors keep their original full stars. At marked anchors there is no requirement to charge the number of actual originally discarded slots; those slots are absent before forming the retained sample. The actual child-based order and price bounds on the remaining slots are unchanged.
* In the final transfer from a bounded finite set behind two vertices in the unmarked line law, the original proof explicitly restores omitted skeleton edges and marker for connectivity only. Use R' for its three disjoint paths from an original retained anchor to three distinct exterior retained anchors. Each first exit from the alleged finite set must traverse a real retained slot: an artificial or omitted incidence would have to start in that set at a marked anchor, which is forbidden by the transferred full stars. Paths can be lifted and trimmed at those first exits without using any later part of the frame. This is exactly the original transfer, not a physical assertion about the rest of the topological paths.

Thus the existing proof with its actual-slot comparisons and stated dependencies yields, for |Z|>=3, a constant C=C_(max(D0+3,4),eta,K) with

    |V(X)| <= C(1+|Z|).

For a general initial mark set, the padding costs at most three, so use C(4+|Z_initial|). This is a written host-completion extension of that proof, not a new independent proof of its analytic/limit inputs. It does not say that an arbitrary abstract graph R' with assigned weights has a dyadic, nor that the artificial frame can be used for a physical cycle test.

For fixed ordinary child order h, (1) holds with explicit eta,K. Recall lambda_e=t_e-l_e=1-z_e. Pass 295 proved on each actual simple cycle

    sum_e (2l_e-lambda_e) < 3h².

Therefore sum(2l_e+z_e)<|C|+3h². Each charged child maximum is at most h, so M_e<=h l_e. We may choose eta=min(1,2/h), K=3h². This uses true child menus and prices and no bound on the number of children on a slot. More generally one can keep any valid fixed eta,K from the principal route criterion.

## 3. High excess degree must be linear in the opened logical region

Consider any region X of a true opened rigid skeleton (not an artificial folded graph without its comparison license). It has x original anchors and d marked sites covering every missing incidence, including at the virtual marker where relevant. Define its retained excess degree

    s_X = sum_(v in X) (d_X(v)-3)_+.

Delete all H_X={v:d_X(v)>=4}, so at most s_X original anchors are removed. Their total retained degree is at most 4s_X, since at degree d>=4 we have d<=4(d-3). Mark every surviving neighbor of a deleted site, in addition to the original surviving d marks. The retained degree is at most three, and the new mark count is at most d+4s_X. Every other retained site still has all of its original R incidences. All retained source slots are the original real slots, and their cycles still satisfy (1). Apply the frame result with maximum completed degree six. With C_6=C_(6,eta,K), this gives

    x <= (1+4C_6)s_X + C_6(d+4).                      (2)

The formula includes trivial regions after enlarging C_6>=1. Consequently any growing sequence of regions with d=o(x) at fixed eta,K must have s_X=Omega(x). In particular one cannot escape the old bounded-degree theorem by putting a few vertices of arbitrarily high degree in an otherwise nearly cubic region, unless their total degree excess is linear in the region's order.

This deduction applies locally and uses the **retained** degree excess, not the sum of degrees in the unseen exterior. There is no requirement that original high sites be independent for this step. Its upper-order content is direct: bounded retained excess and bounded lost site count imply bounded original logical region order, with an unevaluated constant from the geometric theorem. It excludes the entire o(x)-excess growing regime at sparse damage.

At the full opened true rigid node G=R-st, only the two marker endpoints lose incidences. Thus d=2 and

    a <= (1+4C_6) s_G + 6C_6,
    e(G) = (3a-2+s_G)/2.

Equivalently the original logical density is at least

    e(G)/a >= 3/2 + 1/[2(1+4C_6)]
                   - [1+3C_6/(1+4C_6)]/a.           (3)

Here s_G is the excess above degree three of all nonmarker original anchors, as both marker anchors are bivalent. This is a genuine positive conditional density gap above cubic density for sufficiently large true rigid nodes. It is not a lower density bound for an arbitrary physical graph assembled from these nodes.

## 4. The same left-hand gap for the actual second quotient

Use the stronger true-node star structure of [Mabel's weighted second quotient](https://github.com/EvanDashRust/Conjecture-Killers/blob/378cd241a4243f41d98b0cb676c89acd430789a8/Research/Erdos64/work/astra63/weighted_second_quotient.md). Write J for the nontrivial simple quotient with n sites and e_J edges, and define

    s_J = sum_(v in J)(d_J(v)-3)_+.

Every nonmarker cubic J site has at most seven original anchors in its group, the group has three external singles, and a marker group has at most three anchors and two external singles. Therefore any original anchor in those groups has original opened logical degree at most nine (for a cubic group, at most six other internal anchors and three external single incidences). The marker groups obey an even smaller bound. This is a logical degree bound; a retained slot may contain arbitrarily many child pieces.

Discard all high J groups, not merely their central anchors. There are at most s_J groups removed, and their total incident single count is at most 4s_J. Group order <=3d_J gives a total of at most 12s_J original anchors removed. The remainder contains the two marker groups and all other low groups. Keep every real slot between retained original anchors; mark the original sites losing any incidence, at most 4s_J+2 (only the deleted external singles and the marker). Frame completion now has maximum degree twelve. Let C_12=C_(12,eta,K)>=1.

Every remaining group has at least one original anchor. Applying §2 and then accounting for the removed groups gives

    n <= (1+4C_12)s_J + 6C_12.                         (4)

For the original anchor count one similarly has

    a <= (12+4C_12)s_J + 6C_12.

Because 2e_J=3n-2+s_J, inequality (4) gives

    e_J/n >= 3/2 + 1/[2(1+4C_12)]
                   - [1+3C_12/(1+4C_12)]/n.          (5)

This is the left-side analogue of [Pass 296](Pass-296.md)'s right-side gap below 2 in the same contracted class. At fixed child order h and hereditary sparsity, with the earlier finite forest constant C(A), the two logical jaws are therefore

    3/2 + 1/[2(1+4C_12)] - O(1/n)
       <= e_J/n <= 2 - 1/[3C(A)] + O(1/n).

The constants do not currently force these jaws to intersect. The left coefficient is unevaluated, as are the expensive constants in the earlier controlled geometric implication. It does show a growing nearly cubic J cannot be saved by a sparse set of extraordinarily high hubs of sublinear total excess degree. Conversely, a growing J at fixed h must have a linear aggregate excess degree, although the high groups themselves might be much less numerous.

## 5. Local two-sided restrictions

Take any nonempty U subset V(J) avoiding the two markers, with u=|U|, Y=N_J(U)-U, y=|Y|, and b=|E_J(U,Y)|. Use the full original logical degrees in J to define

    sigma = sum_(v in U)(d_J(v)-3)_+.

There are at most sigma high groups in U; remove them. The remaining groups again have original logical degree at most nine. Their damage count is at most b+4sigma: losses to the true exterior Y and to the removed high groups in U. There is no marked terminal group in U, so the actual virtual marker need not be counted in that damage bill. Use the same topological frame with padding at most three, and charge the removed high groups. We obtain

    u <= (1+4C_12)sigma + C_12(b+4).                  (6)

All comparisons use only the selected actual region of the true body. Since every J site of U has degree at least three,

    sigma = 2e(J[U])+b-3u.

Substitution in (6) gives the local left bound (write D=1+4C_12)

    e(J[U]) >= (3/2+1/(2D))u
               -(1/2+C_12/(2D))b -2C_12/D.           (7)

The previous [hereditary right bound](Pass-297.md) for m*=e(J[U])+b is

    m* <= (2-1/(3K))u+141y.

Thus for a region with sublinear boundary **incidences** b, and hence sublinear distinct label count y, its internal density is bounded strictly above 3/2 and strictly below 2 in the growing fixed-h class. This is a local two-dimensional restriction: a sparse-boundary region cannot be an almost-cubic logical graph, and cannot be nearly saturated either. It still allows a large cyclic region with degree excess and edge deficit both proportional to order. No inference of a small separator with small incidence degree has been made from a small separator size alone.

The explicit upper bound (2) remains usable for regions where the number of damaged sites is known but their exterior degree is not: one counts retained degree excess there. In particular the logical host completion eliminates the previous need to bound the degrees of excluded sites. This is useful in applying small-damage comparisons inside the two-rail or repeated-label setting.

## 6. Collaborator advances and exact scope

The new principal [eb24e45](https://github.com/EvanDashRust/Conjecture-Killers/commit/eb24e45ba62e5534a2cda34bd20862f3e4b52413) checkpoint obtains an actual pair of rails associated with a large physical price gap. The [matched rectangle](https://github.com/EvanDashRust/Conjecture-Killers/blob/eb24e45ba62e5534a2cda34bd20862f3e4b52413/Research/Erdos64/work/astra63/matched_rectangle.md) preserves compatible corner transits under a sparse logical damage bill; [rectangle rank](https://github.com/EvanDashRust/Conjecture-Killers/blob/eb24e45ba62e5534a2cda34bd20862f3e4b52413/Research/Erdos64/work/astra63/rectangle_rank.md) bounds the disjoint cross-rail linkage by a sublinear power, with a precise caveat that a single repeated target may still attract many arrivals. These are genuine return and linkage constraints; they do not remove arbitrary large price gaps at a finite minimum. The retained degree-excess result above is a way to exploit small damage in such regions without requiring a degree cap on the exterior. To apply it one still needs the fixed signed circuit inequality, the requisite order-comparison license, and a lower bound for the region's actual logical size.

The independent Eastern Front advanced from 32/17 to **15/8** at [28be416](https://github.com/EvanDashRust/Conjecture-Killers/commit/28be416d30dc517c3e61151ba038cd7bfcbf144d). Its [whole-component count](https://github.com/EvanDashRust/Conjecture-Killers/blob/28be416d30dc517c3e61151ba038cd7bfcbf144d/Research/Erdos64/work/eastern_front/WholeComponents.md) proves 15n-8e>=2rho for the unrestricted least-order, least-edge counterexample, with rho the cycle rank of its induced cubic subgraph. The stronger projection budget follows by allowing a single deficient terminal in the binary count, then using two copies at its one bivalent if necessary: 2|R|-1<n since high independence and L3 exclusion give h<=n/3. This is a written argument, with narrower Lean checks, not a full formal proof. It is not the same graph as our one-defect logical quotient. On the original unrestricted density scale the committed bound is 15/8=1.8750, down by 1/136 from 32/17, closing 6.2500 percent of the interval from 3/2 to 19/10. The subsequent Eastern [c127e09](https://github.com/EvanDashRust/Conjecture-Killers/commit/c127e09d1b25344c935040fd9d41bda0b0d9da32) improves this further in [Counting positive remainders twice](https://github.com/EvanDashRust/Conjecture-Killers/blob/c127e09d1b25344c935040fd9d41bda0b0d9da32/Research/Erdos64/work/eastern_front/StrictGap.md): 88n-47e>=11rho+88epsilon, with epsilon indicating a free high vertex. This is a new committed written unrestricted upper ratio **88/47=1.8723**, down 1/376 from 15/8; 6.9149 percent of the original interval eliminated. The seven-site routes and reverse remainder count are separate uniform-length projections, not mixed cycle lifts. The original density floor remains 3/2. Clarence's head is unchanged at [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). The unrestricted vertex floor remains at least 40 by the circumference search through 39; unrestricted ceiling open.

The principal obstruction persists: we do not know how to bound the permissible child size/rank or remove the remaining growing logical regions with both degree excess and density deficit linear in their order. None of the two logical density gaps is claimed as a new unrestricted density jaw, and no estimate of a physical cycle's length uses invented frame edges.

## 7. Finite host controls

The independent [control](Pass298Control.js) and [receipt](Pass298Control.log) exercise 104 small marked topological graphs satisfying the required escape property, with explicit prism construction and all two-vertex deletions; 1,795 small 3-connected original graphs with 3,589 representative vertex-deletion/marking cases (sampled frame replays); and exact integer algebra at 1,343,250 parameter combinations. These support the purely finite host-completion and degree accounting steps. They are not a Lean certification or a replay of the inherited weighted patch/line-law theorem. No collaborator scripts were run.
