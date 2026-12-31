# Shared crossings with unrestricted contact counts

31 December 2026 UTC. This removes the restriction on total fan length in the **mixed** argument of [the truncated test](fan_distant_truncation.md) and [the cut-label payment](shared_height_local.md). There is no degree bound. The route through the piece can use restored cut sites, always with their actual labels.

## 1. Data

Use the same minimum-total three-fan and scales as [the truncated test §1](fan_distant_truncation.md#1-data). Assume additionally that the distance in G from v to C is at least a fixed positive multiple of n, with \(|C|=o(n)\). We recall
\[
 \begin{gathered}
   n\to\infty,\quad 0<\epsilon<1/4,\quad L\le n^{2-\epsilon},
       \quad\log(2+B)=n^{o(1)},\qquad
   w\log^2(2n)\log(2+nLB)=o(n),\\
   T_0=\lceil n^{1-\epsilon/8}\rceil,\quad
   H=\lceil\max(n^{1-\epsilon/32},w)\rceil,\quad
   R_*=H\log^2(2H),\quad T=\lceil 1000R_*\rceil .
 \end{gathered}
\]
Here the ratio \(T/R_*\) is fixed up to rounding. It suffices for every separation below, and \(T\log(2+nLB)=o(n)\). Take any \(O(T_0)\) further sites S off the fan and C. For a component W off the fan, C and S, restore all its contact incidence slots but no edges between contacts, giving \(B_W\). **There is no bound on its number of contacts.**

As before, take n assignments of ordinary X sites x to neighboring components W, the x sites all having different integer heights f, at least \(cn\) from every C and v height for fixed \(c>0\). The same f is 1-Lipschitz on G. Require the assigned heights in any one W to lie in an interval of length at most T. The final section gives cuts for this condition.

For an assignment use \(g=\operatorname{dist}_{B_W}(x,\cdot)\), or \(g=\operatorname{dist}_{B_W\cup X}(x,\cdot)\) as in [the one-axis calculation](x_only_pressure.md). The latter adds X for **distance only**. Keep all of W with the contact sites at \(g\le T\), including all their incidence slots from W. The retained S sites are internal sites, counting each once as damaged. Other retained contacts A are ordinary on the three arms. Write \(W^+\) for this graph and p for its maximum proper price between two different A contacts. Suppose each assignment is mixed, meaning A meets X and at least one other arm. There is no restriction on the cost of a proper crossing.

Then **these n assignments cannot occur**. Equivalently under the displayed asymptotics, allowing a constant multiple of n assignments instead, the number of mixed ones is \(o(n)\). All estimates below permit keeping any positive fraction while retaining the original n in the scale definitions.

## 2. The first clipping

As in [the large-mode exclusion](fan_distant_truncation.md#3-mixed-pressure-and-an-interval-in-each-comparison) we claim that \(p\ge8R_*\) on only \(o(n)\) of the mixed assignments.

First there is a proper passage of price at least \(R_*\) between two different arms, with its starting end at g-height at most \(T/4\). Indeed choose a retained contact y on another arm. If \(g(y)\ge T/4\), every proper x,y passage has at least \(T/4\) logical steps and one exists. Otherwise take a longest proper witness and reach it at the first open hit from x, taking the longer half. If the resulting two contacts are on X, do this again from y. This gives at least \(p/4\), with starting end x or y.

Use [mixed pressure §6](mixed_distant_pressure.md#6-arbitrarily-many-distant-contacts-on-rails) with scale H, exponent \(\epsilon/8\) and height g. All dropped contacts have g-height greater than T. The sites not on the rails, C or v count \(O(T_0)\le H^{1-\epsilon/24}\), and there are only \(O(T_0)=o(H)\) reinstated S sites. The arbitrary number of other dropped contacts is permitted. Indeed the arms, v and C minus the marker give a bounded path cover missing the interior of the tested proper path. All contact edges have their genuine full slots. We obtain the signed density of order four uniformly on the corner menus, with arbitrary translations per mode.

Suppose a linear list qualifies. Select disjoint height intervals of radius \(3T\) and order boxes as in [the dual placement](fan_distant_truncation.md#4-selecting-disjoint-real-supports). This uses the **original** f rather than g. Every retained contact and reinstated site in a box has f-height within T of its assignment. Distinct selected boxes are therefore on different W and have disjoint reinstated supports. These facts do not require disjointness of their original discarded incidence edges.

For the second option in g, include in the dual placement all X positions met on chosen shortest paths from x to the retained contacts. Each is at f-distance at most T from the assignment. Between successive arm visits of a chosen shortest path there is either a proper off-arm portion, or a single X step. The dual intervals of the two successive ends in either case have separation at most the portion length by [the residual potential](fan_height_dual.md#2-the-dual-intervals). Every intermediate arm contact was itself retained, and no C site or v can be used at such small g-height.

For either choice, enlarge each used dual interval on each axis by T in both directions. Their union in one box is connected by the preceding path argument. Intervals on the same axis from different boxes are disjoint since the f-height separation between their sites exceeds \(4T\), hence so does their original logical separation. Thus the connected unions overlap at most threefold. Coloring and fixing the participating axes leaves \(\Omega(n/T)\) boxes with their contact hulls disjoint and ordered on each participating axis.

Use the [core reserve §§2,4](fan_core_reserve.md#2-bringing-the-reserve-to-the-arms) on the A-through cores, with every proper A choice available. These cores meet the contact condition by the definition of a proper passage in the open graph off all arms. In particular this does **not** require proving a run in one truncated box by counting the contact sites. The reserve and guards preserve a positive fraction of the working boxes and add just the allowed mode-dependent translations. The [high-frequency step](fan_distant_truncation.md#5-guarded-interpolation) on these choices now gives
\[
         \text{width}\ \gtrsim H\sqrt{\frac{n/T}{\log(2+nLB)}}
                               =\omega(H).
\]
The separate reserve fills the bounded step. Since \(w\le H\), this proves the claim.

## 3. Cover the omitted labels instead of counting them

Suppose p tends to infinity uniformly on a linear sublist, keeping \(p<8R_*\le T/125\). Apply [the cut-label proof](shared_height_local.md). In its §2 let J be the through core on A. Every site there has g-height at most p. If b is any missing fan or C contact, then \(g(b)>T\) and one of its internal neighbors lies in a part D off J attached at one joint u, with \(g(u)\le p\). Every exterior site of D except u is an omitted contact or is accounted for by a damaged internal site in S.

Choose the actual approaches from the marker ends to u,b given in [§2 there](shared_height_local.md#2-every-fan-contact-is-retained). Keep D together with u and all the original incidence slots of D into the omitted contacts. Include both approaches and the arm and C paths **after removing u,b**, omitting e. Use only edges strictly inside the added paths and those already present in the approaches or at D. Thus no new edge at u or b is supplied for a shortcut. Retain the connected component containing D. As the exterior for [thinness §8](fan_thinness.md#uncharged-losses-at-exterior-sites) take the approaches without u,b together with the retained portions of the arms and C without u,b. This is a union of boundedly many paths. Every omitted fan contact reached from D is now an exterior site except b itself. Hence the charged damage in the test is at most \(O(1+|S|)=o(H)\), including the internal losses at reinstated S sites.

A shortest u,b path avoiding the exterior exists through D. It extends to the marker by the approaches. It sees height g near \(T/2\) using only the original D and contact incidences, since b has height above T. Every path from that height to the exterior or the two ends first hits u or one of the omitted contacts, so the distance in the test is \(\gtrsim T\). Added path edges outside D cannot help before such a hit. This contradicts thinness. Consequently **all the original rail contacts of that W are retained** and none lies on C or at v.

The proof in [shared height localization §§3–7](shared_height_local.md#3-a-disjoint-list-with-large-total-price) applies with g in place of \(f_x\). The smaller fixed margin still gives \(p_i+o(H)<T\), which is the only large-radius comparison there. Indeed all its retained contact bounds now follow from actual proper prices p and same-arm geodesicity, and its remaining folds count only the off-arm labels S. The only properties of the local distance used in those payments are that it is at most the length of any path from x in \(B_W\), and that an original edge at a site of height \(\le p\) cannot go to a site of height above T. These still hold with X added for distance. This excludes the diverging p sublist.

It follows by diagonalization that a positive fraction has p bounded by a fixed constant. Choose one of the other participating arms in common. Each assignment has an actual bounded passage from x to that arm by the definition of p. Take a linear sublist by spacing the distinct initial heights by more than twice that bound. These passages are disjoint even among assignments to the same component, since every visited site is within the given height distance of the assigned site. This contradicts [the single-pair exclusion](fan_core_reserve.md#3-no-linear-short-rung-list-on-even-one-pair).

## 4. A sparse cut for assigned heights alone

Let all assignments start at the first sites along X attaining their respective levels of f, with the common levels forming a consecutive integer interval of n values between the heights at the start and end of X. Reverse the sign if needed so X proceeds from lower to higher boundary height. These sites occur in increasing order of their levels. Divide their list into consecutive **ranks** of \(T_0\) sites, allowing a shorter last block. For each pair of nonadjacent blocks cut all passages between their designated sites with interior missing all arms and C. Each costs at least \(T_0\) logically by the f-height gaps.

The closed X hulls of the two tested rank blocks are disjoint. A disjoint packing of r such passages fits the [two-order traversal](almost_linear_rungs.md) on these hulls, so
\[
                    r=O(n^{1-\epsilon/2})
\]
by the lower price and the bound on L. Use vertex Menger on the graph off C and the arms with the designated starts and their incidents restored, allowing tips in the cut. A path can be trimmed at its last and first successive visits to the two sets. The union over all pairs of cuts has \(O(n^{1-\epsilon/4})\) sites. Drop designated starts in that union and take as S only its off-fan sites. In each resulting component the remaining designated contacts occupy at most two adjacent rank blocks, so their height diameter is below T. This works with no bound on the numbers of other X sites in the blocks or on the lengths of any arms.

This proof rules out a linear supply of mixed assignments. The remaining case concerns a third incidence leading into a component where every other arm contact has been dropped at the g cutoff, or where the contacts were confined to X from the outset.

The [finite controls](check_shared_height.py) and [receipt](check_shared_height.txt) check the three-contact exterior lemma, all five variable endpoint roles for signed pressure and 3,000 synthetic lists for the repeated-site charge. The script reuses the path routines of [the local test](check_geodesic_activation.py). It does not establish the limiting estimates.
