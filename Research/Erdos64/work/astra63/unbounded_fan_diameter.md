# Diameter with arbitrary logical degrees

31 December 2026 UTC. This removes the hypotheses on assignments, cut contacts, and relative arm lengths in the [one-axis analysis](fan_height_supply.md). We keep the true physical terminal width w, even if the selected logical fan is much longer than the diameter and contains unboundedly many contacts at repeated heights.

## 1. Result and scales

Use a rigid opening \(G=R-e\) in a genuine ordinary derivation strictly below the one-defect minimum N. Let M be the maximum marker-free logical circumference throughout the derivation, raised to at least three, and w the longest consecutive interval width in the starting physical terminal menu, raised to at least one. Then for every fixed \(\eta>0\),
\[
            \operatorname{diam}(G)
              =O_\eta\big(M^{1/2+\eta}+w\log^3(2+M)\big).         \tag{1}
\]
This is a logical diameter assertion, not an upper bound on the logical circumference in terms of width.

Suppose otherwise. We can take \(0<\eta<1/2\). Use the same fan setup as in [the bounded degree proof](shared_fan_diameter.md#1-statement) **before** any neighborhood count. In detail, the marker ends have distance \(O_\eta(w+M^{1/2+\eta})\) by [near-quadratic distance](distance_nearly_quadratic.md#1-theorem). Choose v at distance comparable with the diameter from both. Let C be e and a shortest route in G between its ends. Use minimum-total logical arms X,Y,Z from distinct C sites to v, disjoint except at v and off C after their starts. Write \(f(a)=d_G(a,C)\) and \(n=\lfloor f(v)/4\rfloor\). The Lipschitz constant of f is at most one. In particular \(n\to\infty\), \(|C|=o(n)\) and n is comparable with the diameter. With L bounding logical simple path lengths and B the individual slot maxima, we have for some \(0<\epsilon<1/4\)
\[
 L\le n^{2-\epsilon},\qquad
 \log(2+nLB)=O(\log n),\qquad w\log^3(2+n)=o(n).
\]
Here use [the logical path bound](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw), [circuit pricing](nearly_linear_prices.md), and \(n/M^{1/2+\eta}\to\infty\).

Set
\[
  T_0=\lceil n^{1-\epsilon/8}\rceil,\quad
  H=\lceil\max(w,n^{1-\epsilon/32})\rceil,\quad
  R_*=H\log^2(2H),\quad T=\lceil1000R_*\rceil .
\]
In particular \(T_0=o(H)\), \(T\log(2+nLB)=o(n)\). In this note we use the cut-comparison arguments at **constant** ratio \(T/R_*\) instead of a growing ratio. All uses of the margin are specified below.

## 2. Cutting just the chosen X sites

Select the first X site at each of the successive levels \(n+1,\ldots,2n\). They are in that order regardless of other X visits to those or any other levels. Partition the selected list, not the whole arm, into consecutive blocks of \(T_0\) sites except possibly the last. For every two nonadjacent blocks cut all paths between them internally outside the arms and C, allowing terminal sites in the cut. Use Menger with just the indicated contacts and the graph off the arms and C. A packing of r paths in this test can be trimmed to r such proper paths. Each has logical length at least \(T_0\) by f. The two subpaths of X spanning the two lists of tips are disjoint by the first-hit order. Hence [the two-order traversal](almost_linear_rungs.md#1-statement) gives \(r=O(n^{1-\epsilon/2})\).

The combined cost is \(O((n/T_0)^2n^{1-\epsilon/2})=O(n^{1-\epsilon/4})\). Keep the off-fan cut sites as S and omit the cut selected sites as demands. Each open component W off the fan, C and S sees surviving selected sites in at most two adjacent blocks. Their f-span and number are at most \(2T_0\), with **no bound on any of its other contacts**.


Any matching of bounded logical length between two open arms is \(o(n)\) by [the core reserve and the short-pair test](fan_core_reserve.md#3-no-linear-short-rung-list-on-even-one-pair). Therefore there are \(o(n)\) direct edges from the selected sites to a second arm, counting at most one per start. Otherwise retain a common arm and space the integral heights to obtain a linear matching. There is no direct edge to C or v by f, and no X chord by relative geodesicity. A site of S can be adjacent to at most three X sites by that geodesicity. By minimum logical degree we can assign every remaining selected site x to a W via one real incidence. We have \(n-o(n)\) assignments.

In each W let \(B_W\) keep all contacts and all their incidences to W, no edges between contacts. For an assignment x let
\[
                    g(a)=\operatorname{dist}_{B_W\cup X}(x,a).
\]
Add all edges of X **only** for this height calculation. Clip at T exactly as in [the one-axis test](x_only_pressure.md#1-setup): retain the original open W, all nearby S contacts as damaged internal sites and all nearby fan contacts as terminals A, retaining their actual incidences. Nearby means \(g\le T\). Write \(W^+\) for the comparison and p for its greatest proper physical A-to-A price, zero at a singleton. Every nearby site is within T of \(f(x)\) in actual f height, so A meets neither C nor v. In particular x is an ordinary member of A. We do not restore any other edge at an internal S site.

## 3. Large prices when at least two axes participate

The [global mixed comparison](shared_height_global.md) applies with this second choice of g. We recall the checks here. On this type of assignment \(p<8R_*\) except for \(o(n)\) assignments. Here are the exact inputs to [the mixed test with arbitrarily many omitted rail labels](mixed_distant_pressure.md#6-arbitrarily-many-distant-contacts-on-rails).

If there is a contact y on another axis at \(g(y)\le T/4\), use the first-hit construction of [the assignment argument §3](fan_height_supply.md#3-no-large-clipped-prices) to get a mixed proper passage of price at least \(p/4\) starting at x or y. The approach from y, when needed, can go through the original open W even when a near g-path to y used X edges or other contacts. If all such y are farther, any proper x,y passage has price above \(T/4\) by g. Thus a mixed passage starts at height at most \(T/4\) and costs at least \(2R_*\). The omitted contacts are at g-distance at least \(3T/4\) from that start. Use the mixed test at scale H with its exponent \(\epsilon/8\). Its off-rail missing labels and internal losses are bounded by \(O(T_0)\). All other missing labels lie on the fan or C, off the open part of the measured longest proper passage. The result is a density \(\gtrsim H\) in a translated H-window of the fourfold signed differences of the ordinary mode union, **for arbitrary fixed cost translations per mode**.

On a linear list of these assignments restrict to a common set of axes. Select \(\Omega(n/T)\) assignments with their f-windows of radius \(3T\) disjoint. Their W are different by §2. The internal restored S labels are disjoint by f. For the simultaneous order use [the augmented access details](fan_height_supply.md#3-no-large-clipped-prices) in [the dual-interval calculation](fan_height_dual.md#2-the-dual-intervals). Namely include X sites along shortest g-accesses to A when forming each enlarged dual interval union. A rail step has dual gap one and a proper passage costs at least the dual gap of its terminal intervals. No distance estimate across a toll is needed. These additional X sites are within T of the center in f, so the unions have overlap depth at most three. A fixed fraction are ordered with all actual contact hulls disjoint on each occupied rail.


Use just the core on A of each selected comparison. Every proper passage is available there. The open part is connected: the remaining parts of \(W^+\) hang at single joints and removing them cannot disconnect the open core. These are disjoint actual supports. Apply [the external reserve placement](fan_core_reserve.md#4-installing-a-long-list-of-mixed-choices). In ordered triples the guards permit every mode with fixed translations. Thus with \(\Omega(n/T)\) active menus, [high-frequency interpolation](high_frequency_reserve.md#1-statement) gives a bounded-step progression of width at least
\[
                   c' H\sqrt{\frac{n/T}{\log(2+nLB)}}
                          =\omega(H).
\]
The total diameter used in that estimate is \(O(nLB)\) since each true option occurs inside a physical terminal path. The independent run fills the step. This proves the large-price exclusion without asking for an individual reserve in a component with many labels.

## 4. Restoring the fan contacts when p is small

This section applies on either one or several participating axes whenever \(p<8R_*\). It will also apply at a smaller fixed multiple of H with a new cut in §6. We have \(p<T/100\). Form the core J of \(W^+\) on A, the union of all proper passages, taking just x at a singleton. Every core site has \(g\le p\) by the first-hit observation in [shared localization](shared_height_local.md#2-every-fan-contact-is-retained).

In fact A contains every original fan contact of W. Suppose b is omitted. Its neighbor belongs to a part D off J with only one joint u of J, possibly \(u=x\). Restore D with its true incidences to u and all the omitted labels, keeping any internal S sites as damaged. Use a fixed approach from x to u in J without another contact. A passage from u through D to b gives a marker route by precisely the [exterior approaches](shared_height_local.md#2-every-fan-contact-is-retained) there. This works also at \(b\in C\) or \(b=v\).

There is no need to charge every omitted fan label as damage. Keep, in addition to the indicated comparison and the exterior approaches, all edges of the arms and C except e. Take as exterior F the approaches, all the arm sites and C sites, leaving u and b out. This is a bounded union of paths. A u,b path through D off F exists. A shortest u,b path off F in this graph uses only the restored graph of D. Indeed the only possible new direct u,b edge would require u to be x on an arm and b a neighbor on it, impossible by g and the location of x. The shortest path therefore crosses g-height \(T/2\). To leave the graph of D one first reaches u or an omitted contact at height above T. Thus this middle site is at logical distance \(\gtrsim T\) from F and the two ends. The remaining damage **outside F and the ends** costs only \(O(T_0)\), at S. By [thinness with uncharged exterior](fan_thinness.md#uncharged-losses-at-exterior-sites) this is impossible. All edges of the tested graph are actual, so its terminal width is bounded by w.

With all fan contacts restored, the only other missing neighbors are in S. Apply [shared localization §§3–7](shared_height_local.md#3-a-disjoint-list-with-large-total-price) on any linear list using two or three axes. For precision, no short original crossing is used after the large-price and full-restoration steps. The proper A passages in J have price at most p, and g never exceeds the length of an approach from x. All assigned sites of this W thus lie in the ambient f-window of radius p. This gives the same ordered disjoint weighted selection. The two-label tests after folding use only S and actual private supports. The estimate \(p+o(H)<T\) suffices to put their two labels into \(W^+\). The price cutoff is \(O(R_*)=o(n/\log n)\), as required for the mode and tree calculations. This proves that a linear mixed list gives linearly many bounded p. Each such assignment supplies a genuine proper crossing from x of bounded logical cost to another axis via W. At a common axis and by thinning the different starting heights these are a linear matching, impossible by §2.


## 5. One-axis assignments with few nearby contacts

The rest of the proof rules out the remaining linear list, in which A lies only on X. First suppose \(|A|=o(R_*)\) uniformly there. We state the argument so it can also be used **without distinct f-heights** in §6. It needs the following conditions only.

* There are \(\Omega(n)\) distinct assigned X sites whose heights are separated by \(\gtrsim n\) from C and v. All assignments to a common W have **X span at most T**, or have f-span at most T with all assignment heights different. In either case it suffices for the indicated property to hold on the current list.
* The off-fan cut has size \(O(T_0)\). The scale H may be changed by a fixed positive factor, with \(R_*=H\log^2(2H)\) and \(T=\lceil1000R_*\rceil\) recomputed. For this use \(w=O(H)\) suffices.

If a linear list has \(p\ge8R_*\), trim sites within \(2T\) X steps of a rail slot above w, losing \(o(n)\) by the [width list bound](width_rank_budget.md#1-bounded-rank-along-a-descent). The relevant X uplifts are then \(O(w)=O(H)\). Apply [one-arm pressure](x_only_pressure.md) on each record. Select \(\Omega(n/T)\) different W with X centers separated by more than \(6T\). Under the f-span condition, choose separated f-centers, which also gives the X spacing. Under the X-span condition, choose by X directly. Their X hulls are disjoint since g agrees with X distance on the retained X contacts. No reinstated S site can be common. Indeed a common one could be reached from the two X sites in \(2T\) logical steps in total, using no other arms, v or C by the one-axis and height conditions. This would shorten X. Keep in each record just the core on A and its X hull for the actual choices. All measured paths between the X extremes of its comparison use only those edges.



One box supplies a separate diverging run by [the one-arm internal reserve](x_only_pressure.md#5-an-internal-reserve-even-for-arbitrarily-many-omitted-rail-contacts). Use all other disjoint X substitutions with one other arm held. High-frequency interpolation as in §3 gives the same contradiction. We may thus take \(p<8R_*\) throughout, so every fan contact is retained by §4.

At this point use [the singleton and damaged core argument](fan_height_supply.md#5-singleton-or-damaged-cores) and [the signed X menus](fan_height_supply.md#6-the-signed-x-menus). We give the details needed for the broader setting.

* At a singleton there is just one assignment in W. Every other exterior neighbor is in S. The successful one-label merger after \(O(|S|\log(2+LB))=o(n)\) losses gives the two-label comparisons. For repeated labels use the greedy actual X returns of §5 there. Their arms are private off the common label and have total individual logical radii \(o(H)\) by the single-turn test. The starts now need only be distinct on X. This excludes linear singleton mass.
* Each remaining W retains all its fan contacts, which are on X. At one chosen assignment in each W let \(p_i\) denote its positive clipped maximum. Relative geodesicity bounds the X distance to every other assigned contact in that W by \(p_i\). Choose disjoint intervals in **X coordinates** of radius \(10p_i\) about the starts, greedily in decreasing \(p_i\). They carry \(\Omega(n)\) summed \(p_i\) by the distinct stations. The whole cores are disjoint: any common open site would give a proper X return of logical length at most \(p_i+p_j\) by the short approaches inside the two cores. Thus the comparison on each X hull has a private core.
* In the two-label loss count of [shared localization §§4–5](shared_height_local.md#4-reducing-the-damaged-joints-to-two-label-comparisons), replace disjoint f-windows by the selected disjoint X intervals. For two occurrences of one label reachable by short approaches, common cost at most \(5p_i\) from the respective center i, relative geodesicity bounds the X gap by \(5(p_i+p_j)\), impossible. This covers the charges for lifted S core sites, their neighbors and short one-joint approaches. For the remaining radii the old greedy charge was by X intervals already. An interval containing their centers within \(8r\) has the corresponding disjoint \(10p_j\) intervals within \(11r\) since \(4p_j<r_j\le r\). Thus the same sum-of-weights bound holds, with no ambient f monotonicity. The short bounded-radius losses at bounded prices use only distinct starts as in the singleton case.
* We obtain \(\sum p_i=\Omega(n)\), \(\max p_i=o(n/\log n)\), \(z_i=o(p_i)\) for damaged interior sites of these cores and rail uplift \(o(p_i)\), after thinning. The signed X menu proof just cited is unchanged: the bivalent estimate and the full maximum give the dense cases, the tree proof gives the other case. A common bounded change works on X at uniformly bounded prices. The last reserve construction in [§7 there](fan_height_supply.md#7-a-separate-actual-run-for-the-one-axis-groups) uses only the X order, spacing and separation from C and v. Indeed each gap of weight \(\Omega(n)\) now has X length \(\Omega(n)\) by disjointness of the selected X intervals. Thinness on X gives its short pivots, and the selected cores have short approaches to all internal sites so are disjoint from the separated pivots. In this reserve application \(|C|=o(n)\) is still available.

This rules out the one-arm list with \(|A|=o(R_*)\). In particular all uses of assignment proximity in this section are valid for the X-span option, in which actual heights may repeat.


## 6. Many nearby contacts become new assignments

Suppose finally that on a linear sublist of one-axis assignments there are at least \(\delta R_*\) members of A, with some fixed \(0<\delta<1\). This is the alternative to §5 by subselection. Since A contains only X sites and every g-path of length at most T from x avoids all other arms and C, these contacts are within T in logical X coordinate. Moreover at least \(\delta R_*/2\) are within \(T-\delta R_*/8\) there. Indeed at most \(2(\delta R_*/8+1)\) different X positions can be lost at the two outer margins.

Take \(\Theta(n/T)\) of these assignments with f-centers separated by more than \(10T\). They exist by greedy selection since the original heights were distinct. The corresponding W's are different by §2. Their X neighborhoods of radius T are disjoint. Use **all** the indicated interior contacts as new sources in each of these selected W's. They are different sites of X with f-gap \(\gtrsim n\) to C and v, although the new heights need not differ. Their number is \(\Omega(n)\) since \(T=\lceil1000R_*\rceil\). Their X intervals are identified before any further cuts.

Inside each selected W cut between every pair of nonadjacent logical X blocks of length \(T_0\) within its radius-T neighborhood. In the cutting graph take just W and the relevant incidences to X, with the terminals in those blocks. Every crossing in the packing test has logical length at least \(T_0\) by minimum fan length. Hence the same cut bound as in §2 applies per pair of blocks. Over **all** these cuts the cost is
\[
     O\left(\frac nT (1+T/T_0)^2 n^{1-\epsilon/2}\right)
                          =O(n^{1-\epsilon/4})
\]
since \(T\le n\). Omit selected X sites in the cuts. Add the off-X parts of these cuts to S to obtain \(S'\), of size \(O(T_0)\). At most three X neighbors are lost per removed open site, so \(\Omega(n)\) assignments still have an actual incidence to an open component \(W'\) after these cuts. Choose one per assigned X site. Components \(W'\) from different original W's are different since the cut was only enlarged.

Take \(H'=\lceil\delta H/10^6\rceil\), \(R_*'=H'\log^2(2H')\), \(T'=\lceil1000R_*'\rceil\). Thus \(T'<\delta R_*/16\) eventually. For any new assignment \(x'\) use \(B_{W'}\cup X\) from \(x'\) and clip at \(T'\). All these paths of length at most \(T'\) are available in the **original** \(B_W\cup X\). Indeed every new off-axis contact either was an old contact or was deleted from W itself, and only original incidences are used. Prepend the X interval from x to \(x'\). Its length is at most \(T-\delta R_*/8\). Hence every nearby fan contact for this new test was in the old A, so is on X. In particular the local metric agrees with X distances for short X accesses, and all new nearby contacts are in the original radius-T neighborhood.

The noncut X contacts of a given \(W'\) in that neighborhood meet at most two adjacent blocks by the new cuts. Counting also **all** their cut X contacts costs \(O(T_0)\) in total. Thus the new nearby sets satisfy \(|A'|=O(T_0)=o(R_*')\), and all the new assignments in any one \(W'\) have X span at most \(2T_0<T'\). The X-span version of §5 now applies, with \(w=O(H')\). Its contradiction finishes (1).

This argument uses no number of physical vertices in place of the logical simple path bound, and no maximum degree bound on the rails or the cut. The transfer from logical diameter to unrestricted circumference is not established here.


[Finite controls](check_unbounded_fan_diameter.py) and [receipt](check_unbounded_fan_diameter.txt) check the damaged-owner discard on 110,185 sampled incidences, 22,897 two-sided compulsory-visit layouts, and 900 first-hit windows with 49,814 reassigned sites. These are tests of local inequalities and combinatorial choices, not formal verification of (1).
