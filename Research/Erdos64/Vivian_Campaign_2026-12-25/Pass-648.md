# Pass 648 — tower cycle payments and a wider-band regeneration bound

31 December 2026 UTC. **Unrestricted Erdős #64 remains open.** Mabel's newly checked [unrestricted rail alternative](https://github.com/EvanDashRust/Conjecture-Killers/blob/83af8ff556a4fdd52049a618da7047742a7b2b53/Research/Erdos64/work/astra63/unrestricted_rail_alternative.md) with [receiver rail towers](https://github.com/EvanDashRust/Conjecture-Killers/blob/83af8ff556a4fdd52049a618da7047742a7b2b53/Research/Erdos64/work/astra63/receiver_rail_towers.md) and [tree fan scales](https://github.com/EvanDashRust/Conjecture-Killers/blob/83af8ff556a4fdd52049a618da7047742a7b2b53/Research/Erdos64/work/astra63/tree_fan_scales.md) removes the maximum-degree hypothesis from the terminal-supply-versus-branching-rails alternative in the lowest macroscopic width failure. It does not remove the still-live branching alternative. This pass extracts from that alternative **many real internally cyclic ordinary slots, away from the earlier selected rails**, even when no terminal exits of high price at a bounded depth are available. It also independently audits the companion refinement of Pass 646 on growing-ratio scale bands.

Use N for the usual one-defect minimum. All assertions for ordinary derivations of order strictly below N remain conditional on the stated written comparison theorems. The separate finite [marked leaf search through 28](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0827e0f58cc28ad915a2c27621f38035843b412/Research/Erdos64/work/astra63/marked_leaf_search.md#8-complete-spare-first-row-at-28-and-a-vertex-packing-consequence) and its [apex band](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0827e0f58cc28ad915a2c27621f38035843b412/Research/Erdos64/work/astra63/apex_one_defect_band.md) provide an additional finite-input cycle-transversal statement used in §4. No independent exhaustive replay of those 300-million-visit ledgers is claimed.

## 1. NEW: a marked-boundary charge for many high-margin failures

Consider an actual logical region U of an ordinary opening with n open logical sites, containing all its original real internal slots and all its original slots to a boundary label set C. Here \(|C|=c\), with all those real labels restored, and the external labels' other edges need not be present. Allow a set A of a additional marked logical sites of U where original stars might be missing. All other internal stars are full in the original sense; every open physical slot is genuine and full away from its poles. Require the three-neighbor property for unmarked subsets furnished by the simple 3-connected original marker completion, as in [marked slot loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/83af8ff556a4fdd52049a618da7047742a7b2b53/Research/Erdos64/work/astra63/marked_slot_loss.md#1-fixed-interval-data-on-a-partial-logical-region). In particular a set of unmarked logical sites with at least three logical sites in its complement in the retained graph has at least three distinct outside neighbors: all the original incidences from the set are retained. Do not delete a label and then count its old incidences as present.

For fixed \(J\ge1,\delta>0\), call a real slot bad when \(p_e>J\) at its true maximum and there is NO full integer interval \([l,u]\) in its actual menu with \(u-2l\ge\delta p_e\). Denote the number of these slots by \(k_{J,\delta}\). Delete every bad whole physical slot and mark both logical poles. All remaining slots have the fixed-data property, every remaining unmarked star is intact, and the comparison is still simple, dyadic-free and below N. The three-neighbor assertion continues to hold for unmarked sets since the only newly lost incidences are at marked ends. Pad to three marks if necessary with no physical addition. The cited marked slot theorem now gives
\[
       n+c\ \le B(J,\delta)\big(4+c+a+2k_{J,\delta}\big),
                                                               \tag{1}
\]
with \(B(J,\delta)<\infty\) unevaluated. In particular the number of bad slots pays at least
\[
             k_{J,\delta}\ge \tfrac12\big(n/B(J,\delta)
                                                -c-a-4\big).    \tag{2}
\]
There is no hypothesis on the degree of a boundary label. The stars retained inside the region are the essential condition. This is a count of **distinct actual slots**, not of their price sum.

Now suppose there is any array of such regions with a scale m tending uniformly to infinity, for which
\[
                       c+a=O(m),\qquad n/m\to\infty             \tag{3}
\]
uniformly. For every fixed J,\(\delta>0\), the right side of (2) is \(\omega(m)\). By a slow diagonal choice there are common \(J_i\to\infty,\ \delta_i\downarrow0\) (the subscript here can denote the sequence level, uniformly on its array), for which the bad slot count is still \(\omega(m)\) uniformly. The quantifier order matters: B is finite for each fixed pair, **not** claimed bounded or evaluated as J grows. One can prescribe a count factor k at stage k, increase the fixed J and decrease the fixed \(\delta\), then take the next level only when (2) supplies that factor throughout. If an additional \(O(m)\) original slots must be discarded, for instance all those on the distinguished rail, the conclusion still holds. More generally one may mark an extra \(o(n)\) real set provided that its cost is paid in choosing the same slow diagonal; no uniform fixed-rate bound is supplied by this.

This is an actual many-bad-slot consequence of a large logical order relative to its restored boundary. It is not a mere consequence of having many different physical vertices inside one expensive slot.

### Each charged bad slot has its own long cycle

Use the genuine arm version of [linear omission](https://github.com/EvanDashRust/Conjecture-Killers/blob/83af8ff556a4fdd52049a618da7047742a7b2b53/Research/Erdos64/work/astra63/linear_omission.md#1-statement). Write \(g_e\) for the greatest physical circumference in this slot after deleting its two outer poles. That theorem applies to the full two-terminal serial body (internal stars full), including its actual joins, and gives absolute constants
\[
                  E_e\ge c_0 p_e-C_0(g_e+1),
 \qquad E_e=\max_{[l,u]\ {\rm in\ menu}}(u-2l).
\]
Choose the diagonal \(\delta_i<c_0/2\). Since \(E_e<\delta_i p_e\) for each selected bad slot and \(p_e\to\infty\) uniformly,
\[
                      g_e\ge c_1 p_e\longrightarrow\infty      \tag{4}
\]
for an absolute \(c_1>0\), eventually. The cycles achieving these sizes are genuine, miss both poles, and hence are private in different real slots regardless of how often the same boundary vertex is reused. A fold or newly added edge is not on any of them. In particular (3) forces \(\omega(m)\) pairwise vertex-disjoint actual physical cycles of uniformly diverging lengths, in distinct nonbare slot supports, even after the distinguished rail slots are excluded. This conclusion is stronger than simply having a linear relation between physical volume and high-degree incidence.

Each such cycle lies in one constituent ordinary raw of the actual slot. Choose that constituent. Write \(D'_e\) for its maximum opened logical circumference and \(M'_e=D'_e\) with the usual minimum of three, and \(V'_e\) for its physical order. Use [near-linear circuit pricing](https://github.com/EvanDashRust/Conjecture-Killers/blob/83af8ff556a4fdd52049a618da7047742a7b2b53/Research/Erdos64/work/astra63/nearly_linear_prices.md#parameters-and-conclusion), which controls **all** opened circuits in that raw derivation. The actual cycle of size \(g_e\) projects to a circuit at some such opening. Thus
\[
                  c_1 p_e\ \le\ g_e
                        \ \le\ C_1 M'_e\log^{C_1}(2M'_e)
\]
and \(M'_e\to\infty\) uniformly. We also have \(M'_e\le2 p_e+O(1)\) by two disjoint approaches from a body's poles to a logical cycle and the independent actual slot lengths. At the stopping applications each parent slot has true maximum \(o(M)\), by the corresponding component-access theorem, so \(M'_e=o(M)\) there. These are **actual original constituents**, not comparison arms created by a global fold. Their open physical supports are disjoint across charged slots (two pole allowances per slot suffice).

Here is an order-ratio consequence that does *not* require their widths to be small. If V denotes the physical order of the parent region including its boundary, then \(\sum_e V'_e=O(V)\), since the slots are private off their two poles, and every selected slot with diverging price has a nonempty open support. Since the number of selected slots is \(\omega(m)\) and their \(M'_e\) tend uniformly to infinity,
\[
              \min_e\frac{V'_e}{M'_e}
                 \ \le\ \frac{\sum_e V'_e}{\sum_e M'_e}
                 \ =o(V/m).                                   \tag{5}
\]
This produces an ordinary smaller-scale body with a strict order-per-scale improvement along the sequence. It need not preserve the width-failure property. In fact failure of a **relative excess** test at the whole serial slot does not imply \(w'_e=o(M'_e)\) for the raw containing the selected cycle. If among this array one can select \(w'_e/M'_e\to0\) then it gives genuine regenerated width failures by the earlier theorem; otherwise these arrays contain broad raw menus behind failed slot-margin tests. We explicitly leave that alternative, rather than promoting (5) to a uniform descent through width failures.

## 2. Apply the charge inside the branching rails, not just at terminal fans

Use the unrestricted rail alternative's no-fixed-depth-terminal-supply case. Each real node in [receiver rail towers §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/83af8ff556a4fdd52049a618da7047742a7b2b53/Research/Erdos64/work/astra63/receiver_rail_towers.md#2-the-data-carried-from-one-rail-to-the-next) is a connected open logical region with restored actual contacts x,u,F,T, a longest proper x,u rail of physical length m, and \(o(m)\) actual earlier damaged sites **on that rail**. The full open slot stars are preserved off those marks. The tagged price sum
\[
                           |A_{xu}|+\sum_{v\in F}|A_{xv}|=o(m)
\]
in particular implies \(|F|=o(m)\), since each retained real adjacent label is reachable from x in the open connected region. T is bounded. Hence the entire boundary plus earlier damage is \(o(m)\) as a count of sites. The fact that incidences into T might number much more than m is harmless: all those slots are restored and T is counted as real marked boundary, not deleted. This is exactly the boundary hypothesis of §1, including the original three-neighbor property at unmarked sites, because the tower construction confines its missing logical stars to the paid sites and retains the complete slots elsewhere. If one ever uses a node with further unnamed degree losses, those must be separately marked, not silently left full.

The branching alternative gives at least \(c m\) children of every nonfinal node, with a fixed positive c in the selected forest. Their own rail lengths \(m_j\) tend uniformly to infinity. They are disjoint from each other off their distinct initial parent sites and from all earlier rails. Their physical rail price is almost all bare: the sum of true maxima of nonbare slots on each is \(o(m_j)\) by the tagged hypothesis there. Truncating its last contact slot loses \(o(m_j)+O(1)\) steps and leaves \((1-o(1))m_j\) actual different logical internal sites. In particular if \(r=\min_{\rm selected\ nodes}m_j\to\infty\), every nonfinal node contains at least
\[
                  n\ \ge\ (1-o(1))\sum_{\rm children}m_j
                               \ \gtrsim\ m r                  \tag{6}
\]
different logical sites in the restored region, charging only actual open child rail sites. This lower bound does not use the physical volume of expensive slots as a proxy for logical sites.

Apply (1)–(4) with m the parent rail length to each such nonfinal node. The conclusion is uniform on its real array because boundary damage is \(o(m)\) and (6) gives \(n/m\to\infty\). Thus even in the **branch-only** case, without a high-exit terminal supply at that depth, every such node contains \(\omega(m)\) original bad slots of diverging maxima and \(\omega(m)\) disjoint actual pole-avoiding growing cycles in their interiors. All slots on the node's chosen rail cost only \(O(m)\) in NUMBER and may be excluded; in fact its nonbare paths cost \(o(m)\) in summed maxima. The surviving cycle charge is wholly off that rail's edges and poles. Since a node is in the open part left off all earlier rails, these cycles also miss those real earlier path interiors. Across distinct selected nodes of one depth their interiors and slot supports are private, even if some labels of T or earlier rail contacts coincide. We can therefore sum the actual cycle count on **one selected level**. We do not sum the charges on overlapping ancestor and descendant regions as if they were private.

In the unrestricted rail alternative both the initial submacroscopic stop and the new reference inside a macroscopic component lead to this same node data at the subsequent levels. There is no extra upper bound on \(\Delta(R)\) in (1) or (6). The latter new-reference construction orders a true path inside one successful comparison W and gives sparse bins; its children thereafter retain the actual original logical slots and paid contacts in the statement of receiver_rail_towers. Our argument restores T as different labels before the marked comparison. If the chosen comparison is initially inside a successful folded W, the argument uses the **original unmerged node** with its stated outside labels and damaged sites. A folded edge is not counted as a real slot, and a comparison that has lost additional unmarked original incidences is not licensed by this proof.

So the branching case is not just a large abstract tree of rail lengths with a large degree at T: it incurs many original ordinary interval-margin failures in **actual distinct slots off those rails**, with large cycles in their own physical interiors.

## 3. Application directly to the repeated-incidence residual, without waiting for deep branching

Use the subquadratic stopping comparison and a bounded T with \(d=d_T(x)\to\infty,\ j_T(W)/d\to\infty\) on a linear list of distinct W, the first live alternative of receiver_price_rank. By [Pass 647](Pass-647.md) the original distinct low contacts, coding all contacts outside T other than x, number at most \((2+o(1))d\) outside negligible records (apply its variable cutoff result at r=d). This is a distinct-boundary bound, not an incidence bound. Restore x, every such low label and every T end that is incident to W. Now **all** original open logical and physical stars in W are full; the restored outside labels are the only marks. We need no bound on the degree damage that would occur if they were deleted. Their number is \(O(d)\). Since the skeleton is simple and T bounded,
\[
                      |V_{\rm log}(W)|\ge j_T(W)/|T|
                                                 =\omega(d).
\]
Thus §1 applies with scale \(m=d\), even if no next tower node has yet been selected. The bad-slot count is \(\omega(d)\) in each of a linear list of private W. A longest proper x-to-low path of price d uses at most d slots (positive edge prices), so again the charges may be required off its slots. If the new branch count individual W contains far non-T labels of high multiplicity, this argument is unaffected because those labels were restored and only counted as marks. It gives actual growing-scale cycle volume in the original high-incidence interiors without any need to fold all their low labels or use a small-damage comparison. It does not locate the bad slots at the repeated receiver T; they may occur elsewhere within W, and no pairwise fan comparison on arbitrary such slots is inferred.

In the one macroscopic W setting of unrestricted_rail_alternative, the total original boundary universe is \(O(M)\) from the two finite-length tracks and the sparse cut. If the branching forest in that W starts at \(\Omega(M)\) different reference stations and already has the divergent child-volume payment, the full W's logical order is \(\omega(M)\). The same marked-boundary argument applies with scale M and restores all its original boundary labels. This gives the analogous many-slot burden before interior tower nodes are tested. It does not eliminate the remaining separate quadratic-degree possibilities by assuming every node satisfies the stopping hypothesis.

## 4. Independent bounded-cycle packing at the same boundary

There is a complementary application of the newly available band starting at 29. The vertex-transversal result (under the published finite row and the stated marked-limit inputs) says that fixed finite K,C exist with \(|V(G)|\le C |Z|\) for every finite dyadic-free G when Z includes every deficient site and hits every cycle of lengths in \([29,K]\). We do **not** need to identify K or assume all physical cycles lie in that band.

Use the full physical expansion G of any region in §1, with all its actual boundary labels and paid damaged logical sites included in the marked set. Mark also every physical site of its chosen rail if there is one of length O(m); all these marks cost O(m). The true physical order is at least its logical order n, so under (3) it is \(\omega(m)\). Take a maximal vertex-disjoint packing of cycles in the band \([29,K]\) missing all these marks. Every other band cycle either already meets the marks or meets the packing's vertex set. The latter contributes at most K vertices per selected cycle. Thus there are at least
\[
                        \frac{|V(G)|/C-O(m)}{K}
                                      =\Omega(|V(G)|)           \tag{7}
\]
pairwise disjoint band cycles avoiding the actual boundary and the whole marked rail. They lie in the genuine physical interior. This is a **fixed bounded band** packing, whereas (4) provides growing-size cycles in distinct ordinary slots. The two packings are separate; we do not add their cardinalities unless their supports are independently verified disjoint.

At a single positive level of a branching tower, sum (7) over its selected private node interiors. Or at the root of a tower mark all ancestor rails through any selected earlier level whose total length is o of the subsequent actual descendant volume; the same logic produces cycles missing those marks. This reinforces that the branch-only case cannot be imitated by a bare tree with many deficient internal vertices or by merely summing formal path lengths. There must be substantial genuine bounded-cycle structure as well as genuinely expensive low-excess slots. Neither packing gives a long *compatible terminal traversal* by itself; that is an additional graph-theoretic problem.

## 5. NEW: broaden the relative access condition of Pass 646

Independently audited companion calculation. In [Pass 646 §§1–4](Pass-646.md) use the same selected folded-arm array, its actual core connectors and the genuine high-scale different-label projections. Recall that \(F=w+D\) and Mabel's serial estimate
\[
             h_{\rm gap}=o(F),\qquad
             w\ge(1+\gamma)a-o(F)
\]
is uniform on growing F. Retain first \(D\ge\delta t_{ij}\) at a linear fraction of each tested rail, so the least F in this array tends uniformly to infinity. For each fixed broad-width threshold \(\epsilon>0\), choose a common number \(\rho\to0\) bounding both \(h_{\rm gap}/F\) and the relative error in the second estimate. Choose a band ratio \(Q\to\infty\) sufficiently slowly that \(\rho Q\le\epsilon/2\) (e.g. the minimum of a slowly growing bound and \(\rho^{-1/2}\), with the latter omitted if \(\rho=0\)). All these choices are per fixed \(\epsilon\), made before the final slow \(\epsilon\)-diagonal.

For two broad arms with \(B\le F_i,F_j<QB\), both widths are at least \(\epsilon B\), while both gaps are at most \(\rho Q B\le\epsilon B/2\). Also
\[
                w_i-a_i\ge
                    \frac{\gamma w_i-\rho F_i}{1+\gamma}
                       \ \ge c_\epsilon F_i
\]
for sufficiently late arrays, and similarly at j, since \(w_i\ge\epsilon F_i\). The arithmetic inequality (2) of Pass 646 then implies a dyadic sum if a real connector costs at most a fixed \(c'_\epsilon B\). This proof does not require the arms' maxima p to lie in the same scale. Within one W, where the fold is genuinely safe, broad arms on its one rail of physical length \(O(t_{ij})\) are therefore \(c'_\epsilon B\)-separated over an entire band \([B,QB)\), not just in one dyadic subband.

Start such bands at \(\delta t_{ij}/2\) and use them only for the **lower** scales of 646 up to \(C_\epsilon(1+d_i)\). The lower endpoints are at least a fixed fraction of \(t_{ij}\), so each band costs \(O_{\epsilon,\delta}(1)\) arms on the rail. Let
\[
       L_i=\sum_j (1+\log(2+d_i/t_{ij})),\quad s_i=\sum_j t_{ij},
             \quad r_i=\#\{j\}
\]
as there. The count of lower-scale broad arms now improves to
\[
                O_{\epsilon,\delta}\big(r_i+L_i/\log Q\big).
                                                               \tag{8}
\]
Keep the original **dyadic** higher-scale projection bound of 646 unchanged. In those high scales different folded W are compared by actual T-to-T witnesses, not by identifying the whole host at once. Splitting at the lower cutoff even when a wide band straddles it is valid; apply the wider-band test only to that band's lower members and the original dyadic test to the rest (adjust the fixed cutoff constant to include the old boundary factor two).

As \(\min t_{ij}\to\infty\), \(r_i=o(s_i)\). Thus instead of requiring \(L_i=o(s_i)\), it suffices uniformly that
\[
                  \boxed{ L_i=O(s_i)}
\]
or more generally \(L_i=o(s_i\log Q)\) with the same uniform Q for that fixed \(\epsilon\). Both make (8) \(o(s_i)\). The high-scale total is still \(O_\epsilon(M)\) for bounded T, and \(\min s_i\to\infty\), so all but \(o(M)\) W retain a linear proportion of narrow high arms by the same slow diagonal. All the smaller raw comparisons, actual private volume charge and relative order improvement of 646 follow with the relaxed assumption.

In particular in the served forest of [Pass 645](Pass-645.md), the structural budget of 646 (10) can be weakened to
\[
                   \boxed{
                (u+\lambda+m_b+1)\log(2+d)=O(s).}              \tag{9}
\]
Indeed \(d\to\infty\) implies the unlogged quantity is still \(o(s)\), so removal of atypical vertices and short runs costs \(o(s)\), and run lengths tend uniformly to infinity after choosing their minimum slowly. The number of retained runs is \(O(u+\lambda+m_b+1)\) and each contributes at most \(O(\log(2+d))\) to L_i. Thus \(L_i=O(s_i)\) with \(s_i=(1-o(1))s\). On each long run the actual folded fan theorem supplies a fixed positive fraction of high arms. The regenerated smaller width-failure conclusion now includes this borderline logged-charge case. It does not assert (9) in the whole obstruction, nor replace the separate metric-volume option (4a) of 646. The companion supplied the insight that the uniformly vanishing menu gap permits multiplicatively growing scale bands; the above independently verifies the two opposite-gap conditions, the width surplus and the separation cutoff, and keeps the higher-scale actual-label argument unchanged.

## 6. Controls and remaining task

The independent [TowerCharge648.js](TowerCharge648.js) and [receipt](TowerCharge648-results.txt) cover 15,000 synthetic child-volume and slot-mark charges, 20,000 relative-order averages, and 25,000 finite separation/geometric-band count cases. They are arithmetic controls, not a replay of marked_slot_loss, fan theorems or the finite search. The proof of the growing-band improvement is written above, not inferred from these controls.

The unrestricted tower alternative now yields a real many-slot and disjoint-cycle obstruction even when there is no terminal high-arm supply at fixed depth. In the high-arm case the folded hanging and borderline structural budgets have genuine regeneration. The outstanding step is to turn the abundance of internally cyclic margin-failing slots in the branch-only case into unavoidable **small width at their own scale**, or prohibit the original repeated-degree/volume pattern by another graph-theoretic argument. Relative order improvement does not prove such widths, nor make a prescribed absolute finite threshold invariant under a descent. The unrestricted ceiling and first finite comparison remain open.
