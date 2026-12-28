# Pass 397 — logarithmic exact signed banks without repeated signatures

**28 December 2026. Written arithmetic and structural arguments, independently exercised by finite controls.** The main new result replaces the earlier exact-triplet pigeonhole requirement by a logarithmic-size bank of arbitrary signed triples. In the ordered-contact setting this also gives a cost-controlled even reserve from large physical components, provided their genuine options have not escaped the initial return-width price component. Inherited marked private branches can now be charged separately per contact. The unrestricted circumference and vertex ceiling remain open.

Inputs: the actual ordered-contact paths of [Pass 396](Pass-396.md), gap-source exchange cycles of [Pass 392](Pass-392.md), contextual reserve bounds [Pass 391](Pass-391.md), and the prior [signed-three module comparisons](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/signed_three.md). The new arithmetic does not require the local comparisons to have the same boundary pair across different roles within a module. The physical application still needs the actual chosen endpoint pairs to be routable independently.

## 1. Signed generation by logarithmically many original rows

Take m integers a_i, |a_i|<=P, P>=1. There is a set I of original indices of size at most floor(log_2(mP+1)) such that every a_j with j outside I is a sum of the selected a_i with coefficients in {-1,0,1}.

To see this, start with an empty selected set. Its ordinary 0/1 subset-sum set S is {0}. Traverse the given rows. If a_j belongs to S-S, leave the row unselected: subtract the two subset representations of that value to obtain signed coefficients each in {-1,0,1}, cancelling any shared indices. If a_j is not in S-S, select it. Then S and S+a_j are disjoint, since an intersection would give that very difference in S-S. The ordinary subset-sum cardinality doubles. All represented sums lie in an integer interval of width at most sum |a_i|<=mP. The number of doublings is at most floor(log_2(mP+1)). Previously omitted rows retain their signed representations as the selected set grows.

The proof is valid for zero and negative values, repeated values, and arbitrary ordering. Constructive replay stores one subset witness per reachable sum. It is an elementary exact combinatorial result, not an efficiency claim for constructing the entire table at large P.

### Arbitrary varying local signed triples

Suppose each original row i supplies three signed integers a_i,b_i,c_i with

  a_i+b_i+c_i=2,     |a_i|,|b_i|,|c_i|<=P.

Select a generator I_a for the a-values. On the remaining rows, select a generator I_b for the b-values. These two sets are disjoint and each has cardinality at most floor(log_2(mP+1)). If m>2 floor(log_2(mP+1)), choose j outside both. By construction

  a_j = sum_{i in I_a} e_i a_i,
  b_j = sum_{i in I_b} f_i b_i,

with e_i,f_i in {-1,0,1}. Therefore

  sum_{i in I_a} e_i a_i + sum_{i in I_b} f_i b_i + c_j = 2.   (1)

Every index used in this identity contributes **at most one of its three comparison roles**, and at most once, with sign. This is the critical distinction from pretending that the three comparisons in one graph can all be made together. The choice of comparison on each physical region is made only after the generator calculation.

For an explicit bank size put

  q=8 ceil(log_2(P+2)).

Writing t=ceil(log_2(P+2))>=2, we have qP+1<=8t·2^t+1<2^(4t), since 8t+1<2^(3t) for t>=2. Thus q>2 floor(log_2(qP+1)). Partition m rows into disjoint q-row groups; in each group (1) constructs a bank needing at most 2 floor(log_2(qP+1))+1 comparisons. Reversing a comparison handles coefficient -1. We obtain floor(m/q) independent exact step-two banks **whenever their supports and the actually selected endpoint pairs are independently routable**. No repetition of the triple signatures is required.

The argument also works for signed identities with right side 1 (a unit bank), or for a fixed number of roles greater than three by selecting a disjoint generator set for every role except the last.

In the actual multiport-module application, the earlier assembly assumption must still ensure that the chosen pair in each used module can be routed with private stems. An existing route fixing a different port pair cannot be silently changed. In the ordered-contact case the alternatives below have a common global terminal pair, so the required physical liberty is explicit.

## 2. Ordered tripods on disjoint spine intervals

The local ordered-contact lemma of Pass 396 produces a tripod with middle unit arm and three proper excursion gains

  A_i>=0, B_i>=0, C_i>=0,     A_i+B_i-C_i=2

on a geodesic spine P. The three physical options have different replaced subspans of P, but every option extends by unchanged spine to the same whole-path endpoints. Their open supports need not be disjoint within one tripod; we choose at most one option in each component. When the whole footprint intervals and open physical patches of different tripods are disjoint, they supply the actual local menu

  {0,A_i,B_i,C_i}

of gains relative to the unchanged span. Apply (1) to rows (A_i,B_i,-C_i). To implement a positive A_i or B_i term, place its physical excursion in the longer configuration and the unchanged span in the shorter configuration; reverse the roles for a negative term. For the third role -C_j, reverse the corresponding ac comparison. The two configurations have exact difference two, irrespective of how large or different the local values are.

In particular a positive number of independent actual tripods with path prices bounded by any polynomial in the ambient M now suffice in O(log M)-sized groups rather than requiring a frequently repeated exact signature. The bound is logarithmic in the largest actual **gain**; it is not a theorem that the price of the smaller configuration is bounded. Control of that price is the next section's subject.

## 3. A compatible outside return pays all affordable local menus

Let P be an actual physical geodesic of d edges in a dyadic-free host. Let [alpha,beta] be a real independently compatible outside return at its two ends, with w=beta-alpha>=0 and signed cost sigma=2alpha-beta. Choose a family of entire off-P component patches with private open supports and pairwise disjoint spine intervals; every actual contact of each component belongs to that patch's interval. A patch consists of the full component with all those contact incidences and the spine subsegment between its extremes. Use true physical paths inside this patch between the two spine extremes, not the fictitious sum of every route. Its **actual gain menu** Q_i consists of those lengths minus the subsegment length. Geodesicity gives Q_i>=0 and 0 is present by the unchanged spine.

Let Q_i^0 be its initial connected component using gaps <=w+1: start at zero and retain through the first larger consecutive gap, if any. Denote h_i=max Q_i^0. Adding every Q_i^0 to the outside interval preserves contiguity, since all their successive gaps are at most the already available width plus one. The resulting cycle interval is exactly bounded by

  [d+alpha, d+beta+sum_i h_i].

It consists entirely of real cycles, by patch independence and the compatible outside return. Thus its excess must be <=-3, and

  **sum_i h_i <= d+sigma-3.**                                (2)

If the right side is negative the initial unchanged interval is already impossible. This bound does not impose a cap on actual full maxima after a first escaped gap. It does not need a relative-gap ratio or charged margin.

Every genuine clean component with at least two contacts supplies a unit comparison or ordered tripod (Pass 396). The same holds for marked components with sufficiently many contacts by section 5 below. Call such a patch affordable if it has a unit comparison whose two gains lie in Q_i^0, or an ordered tripod all three of whose gains lie there. For affordable tripods, the bound P=max(1,floor(d+sigma-3)) controls *all* chosen gains; it is not necessary to invoke the earlier polynomial global true-price bound. If the exterior has sigma=O(d), then this P is O(d).

If a patch has a valid local witness but none of its witnesses is affordable, an actual menu gain lies past the initial component. Its full actual patch-menu has a first consecutive gap g>=w+2. Applying the exchange lemma of Pass 392 to the **physical unit graph of that patch**, the new low/high route classes on that gap have a minimal crossing exchange cycle, chordless in the patch and isometric outside its shared flanks. Its length is at least g+2>=w+4 by the g<=M-2 unit-edge crossing bound. These are actual chordless cycles, and when the patches are disjoint they occupy disjoint physical patches. No conclusion about a gap in an arbitrary discarded subset of the menu is used.

This gives a precise split: either the disjoint components provide affordable ordered-switch options or their escapes provide actual large exchange cycles. Both are structural statements about genuine physical patches.

### Select cheap banks without bounded signatures

Suppose m affordable patches are given. Each has a unit comparison or an ordered tripod in its initial component. At least m/2 share a type. In the tripod type partition them into q-row groups as in section 1; in the unit type two independent unit comparisons give the even step and may instead be chosen within each equally sized group. If m>=4q there are at least m/(4q) candidate groups. Let g_i be the length of the entire patch footprint on P, so its two local configurations have gain at most h_i. For cost accounting put

  t_i=g_i+h_i.

The total of these weights over all patches is at most 2d+sigma-3 by disjointness of the spans and (2). Among the candidate groups take h with the smallest weight sums. If h<=floor((m/2)/q), or more simply h<=m/(4q), then the total weight of the chosen groups is at most

  **4 h q (2d+sigma)/m.**                                   (3)

The lower baseline gain of their actual combined step-two reserve is nonnegative and at most this budget, as is the sum of footprint spans touched. Only at most hq patches are used. In particular if sigma=O(d), m/log(d+2) tends to infinity, and h is fixed or grows sufficiently slowly that h log(d+2)/m tends to zero, this buys an interval of even-step width 2h with total baseline and support-span cost o(d), even when every selected signature is different and the underlying components are unbounded in size.

If w>=1, add the **whole** outside return interval to this even-step reserve. Consecutive translates shifted by two overlap or abut, making a contiguous integer interval of width w+2h. The lower choice pays at most the cost in (3), and the outside signed cost is retained rather than replaced by a convenient single parity. If w=0, the unit or odd-toggle/even-baseline licenses of Pass 396 remain necessary; one cannot assume an odd progression contains a power of two.

For a local tile assembly, removing all tiles that intersect a chosen footprint loses at most its total span plus 2k per used patch for a fixed tile length k. The support and baseline charges above are therefore also o(d) on the stated bank condition. This can replace the bounded-signature/unit-reserve hypothesis of the previous cheap-return argument whenever the other actual tile margin and bounded-absorption conditions hold. It does not prove that those tiles cover the host, nor that all local tripods are affordable.

## 4. Why mere arithmetic escape must be treated geometrically

If many disjoint patches have escaped gain menus, the preceding theorem provides a family of large chordless exchange cycles rather than a cheap reserve. Their size threshold is dictated by the **actual outside return width**. In a source with alpha much larger than d while sigma=O(d), that interval width is large (w=alpha-sigma), and these cycles must be correspondingly long. If the return is small, the threshold may be small; no hidden size bound is claimed. The target geometry on such an escaped patch is the low/high route separation and extremal-ear gain restriction of Passes 392–393.

This split is important because repeated large isolated gains can create congruence obstructions even in many independent numeric menus. Generating a signed step of two via (1) does not by itself put an even progression near any given dyadic. Equation (2) is what turns the affordable groups into a reserve whose baseline cost is paid. For escaped options we do not charge their full price to that equation or pretend that a truncated menu remains the whole physical body.

## 5. Marked ordered-contact lemma: failures have disjoint private charges

In the off-spine component setting of Pass 396 allow a marked set Z of internal degree-loss sites (all non-full internal stars are in Z). Let t>=3 be the number of distinct actual contacts on P. For each nonextreme contact b, choose an actual neighbor v inside the component Y. Try the same ordered two-color fan from v to one contact to the left of b and one to the right, using no other P vertices. If it exists, vb is the unit middle arm and gives the signed-tripod identity with those contacts. This fan test ignores degrees.

If it fails, its one-site separator w lies in Y, not at a color sink. The component U_b of Y-w containing v has no neighbor among any other actual contact. When U_b contains no internal defect, the physical private b,w branch is precisely the clean full-interior case of Pass 396. A real nonbridge ordinary block exists, and its two-lead interval/unit comparison supplies a true unit difference, extendible to a proper excursion toward another contact. The marked separator, if present, is only a terminal of this comparison and does not count as an unlicensed full internal star.

For two different nonextreme contacts b,b' with fan failures, their private U_b,U_b' are **vertex-disjoint**. Indeed write U,V for components of Y-u,Y-v respectively. If u=v, components coincide or are disjoint, and coincidence contradicts the distinct actual contact neighbor of each private side. Otherwise, if U intersects V and v is not in U, connectivity of U avoiding v gives U contained in V, contradicting the neighbor of contact b in U. Analogously u must lie in V. Thus v is in U and u in V. Any edge from U to its complement ends at u in V, and any edge from V to its complement ends at v in U. Connectedness of Y forces U union V=Y. A third actual contact, different from b,b', has a neighbor in this union, impossible because U and V each have only their own contact. This proves the disjointness without assuming independent choices of all the successful fans.

Therefore each bad private branch (one containing a defect in Z) can be charged to a distinct marked vertex. We obtain at least

  **t-2-|Z|**

nonextreme contact sites with either a real ordered unit-middle tripod or a real same-pair unit comparison in a private branch. This is a local count with arbitrary degree and physical size. It does not claim that the witnesses for different contact sites in the same Y are mutually private, or have short prices. In the disjoint-patch application of sections 2–3 it suffices that a component has t>|Z|+2, giving at least one available local witness. To obtain many independent bounded-radius witnesses *within* a large component, an additional disjoint-support argument is needed.

## 6. A short-direction count before tree depth cuts

There is also a simple useful combinatorial correction to the loss accounting of Pass 394. Let T be a finite tree with t real leaves and all internal degrees at least three (no formal leaves for this statement). In an oriented edge direction u to v, define its nearest-leaf distance to be the minimum distance from u to a leaf in the component of T-uv containing v. Call it r-dark if this distance exceeds an integer r>=2. Then the number of r-dark directed edge incidences is at most

  **12 t / 2^r.**                                            (4)

Root the tree at a real leaf. For a downward direction u to v which is r-dark, there are at least 2^(r-1) distinct descendants at distance exactly r from u: none can be a leaf before completing those levels; each internal vertex has at least two children. The counted vertex sets for different downward directions are disjoint, since any counted vertex has a unique ancestor at distance r and lies in just one child direction of it. Thus downward dark count <=n/2^(r-1), n=|V(T)|.

For an upward direction from a child of a parent w, being r-dark implies every other child direction of w is (r-1)-dark. The root leaf cannot be such a parent; all other internal parents have at least two children. At any parent, if there is only one eligible upward direction charge it to any of its dark siblings. If there are two or more eligible directions, every child is a dark downward direction, and injectively charge the eligible directions to those children. Hence upward dark count is at most the downward dark count at radius r-1, itself <=n/2^(r-2) (the same proof at r-1>=1). Since n<=2t-2, the sum proves (4).

This controls directions to a *near real leaf* before paying for arbitrary large-depth deletions. For level-zero real contact branching trees, after the usual proper suppression of ordinary two-port chains, a non-dark direction has a short branching-tree route to a real base contact. Retain physical prices of all its genuine chains and center turns. A bound on number of turns is then available, but those turns may still have enormous physical length: do not confuse branching-tree distance with true price. Real central block nodes of >=3 directions are not suppressed. If formal or inherited low directions are present, their suppression and charging need a separate test; treating them as real leaves would not give the stated real-leaf bound.

A conditional weighted consequence illustrates how this may help with the inherited-mark problem. Suppose a collection of such real branching trees has total leaves T_tot, and a subset of genuine far centers has total arity B with T_tot<=C B (as in the earlier far-exit mass comparison, **when its physical licenses apply to these trees**). For r with 12 C/2^r<=eta, the number of r-dark far incidences is at most eta B. If a class of those far centers has total arity at least theta B and each has arity <=A0 times its chosen geodesic length d, within that class some center has at most (eta A0/theta)d dark directions, simply by weighted averaging. In the bounded arity case one obtains a center with no dark directions at all by taking eta sufficiently small in relation to that bound.

This is an alternative control on unavailable real directions, not a proof of small inherited damage relative to an arbitrary geodesic. In particular high arity relative to d, and a previously marked site inside a physical center, remain separate. We do not infer T_tot<=CB on a modified tree by carrying the old count across arbitrary deletions.

## 7. In the odd-singleton residual, even an omitted short odd excursion pays the parity repair

An independent background review gives the following useful extension of the bounded-component closure of [Pass 396](Pass-396.md). Retain that theorem's cheap-return setup, selected bounded clean components, positive linear tile surplus, and linear disjoint supply of step-two reserve resources. Suppose its only obstruction is that the compatible outside return is a singleton, the original spine plus that return is odd, and every *selected* component is parity-consistent with the spine.

Allow **one actual proper excursion through an omitted off-spine component**, without assuming that component clean, small, or ordinary. Let its length be ell, spine span s, and gain eta=ell-s be odd. Assume it is compatible with the outside return; it is automatically private from the selected components when the return is exterior to the whole host. Fix that odd alternative in the final cycle, rather than trying to make a full interval from its own menu.

Discard from the tile comparison every tile meeting its span. If k is the fixed tile length and H0 a fixed cap on a selected tile's maximum, this loses at most O(H0(s/k+1)) in the guaranteed gain (one can charge each dropped tile's maximum and the bounded number of boundary intersections). Fixing the new excursion rather than the old bare segment adds at most eta to the loss in excess. Because the spine is geodesic, s<=ell, so the total is O(ell+1) with constants fixed by the tiling. The new excursion meets no other spine sites in its interior and uses an omitted component, hence causes no hidden support conflict. From the disjoint bounded-span reserve supply omit those meeting this span. At most s+O(1) pairwise disjoint nonempty integer span intervals can meet it, so a fixed reserve still exists for ell=o(d), or ell<=epsilon*d with sufficiently small fixed epsilon compared with the bank density and tile constants.

All remaining selected menus are parity-consistent, hence their extrema and step-two shifts preserve the spine parity. The fixed odd gain flips the formerly odd cycle family to an **even** arithmetic progression. The positive linear excess of the Pass 396 tiles absorbs the O(ell+1) loss; the width reserve absorbs every even tile difference, and the outside singleton is unchanged. The resulting even progression reaches at least twice its lower endpoint and hence contains a dyadic, a contradiction.

Thus in the parity-rigid selected bounded-component residual, **any compatible parity-breaking proper excursion anywhere in the omitted parts must have macroscopic length** (or be absent). A short odd detour need not belong to a clean selected component to repair the parity. This does not establish that such a detour exists, or exclude the case in which all proper excursions preserve parity or the available odd excursions have length comparable to d. A parity inconsistency involving an outside path that meets the chosen supports is not automatically usable.

## 8. Controls and scope

Run `node Pass397Control.js` and compare `Pass397Control.json`. The independent tests exercise exact signed-subset representations from arbitrary varying signed triples, disjoint selection of roles, physical ordered-choice arithmetic with nonnegative gains, cost-controlled banks, private cut-component disjointness and marked charges, downward/upward nearest-real-leaf bounds, and initial-menu absorption/even-period arithmetic. Synthetic prices and trees do not certify a physical obstruction or a Lean theorem.

The new arithmetic removes the polynomial signature-matching loss and the new affordable-prefix test separates cheap exact reservoirs from genuine large exchange cycles. The remaining question is still structural: force enough **independent actual patches** on the relevant geodesic/rim, with compatible return, or exploit its large induced exchange cycles to close the unbounded circumference branch. Marked tripod availability alone does not give disjointness, and real direction counts alone do not imply small defect per vertex. No unrestricted vertex bound or counterexample is claimed.
