# Pass 859 — Leviathan: Mabel's growing cutoff, simultaneous pure exposure and genuinely independent short-span gain saturation

**New joint attack on the dispersed receiver.** Mabel II has supplied the growing cutoff that was missing in Pass 854. We strengthen its application to the actual pure sites of Pass 857, exclude all globally moderate owners of arbitrary arity and bounded-arity pair-moderate owners at essentially no loss in the asymptotic positive density, then derive an exact physical saturation test for independent complete detours. It rules out a positive-density dispersed population of short-span owners with usable intermediate adjustments. What remains must carry actual long coordinate spans or genuine local absent gain bands. No universal series-class ceiling yet.

## 1. Mabel's new cutoff, pure-site strengthening and dependency audit

Mabel II commit [ddc24dcfaa6f20d138a17367a126c1d50d98b70b](https://github.com/EvanDashRust/Conjecture-Killers/commit/ddc24dcfaa6f20d138a17367a126c1d50d98b70b), [leviathan_exposure](https://github.com/EvanDashRust/Conjecture-Killers/blob/ddc24dcfaa6f20d138a17367a126c1d50d98b70b/Research/Erdos64/work/mabel_ii/expansion/leviathan_exposure.md), supplies absolute c₀,c₁>0 and the cutoff
$$K_* = \left\lfloor c_0 d/\ln(2d)\right\rfloor.$$
Her direct proof can use just the strict local damaged margin (1), ordinary terminal cardinality, unit-pair and uneven-sumset inputs in §3, not the guarded global path-packing exponent. They retain their own listed local and finite computational dependencies. We do not treat these as independently Lean-verified or silently dispense with Pass 804.

Here d is the actual shortest receiver price, Q its attained geodesic, G the complementary actual receiver, and the original disjoint ordinary bank contains its full integer passage interval [l,u] with E_B=u−2l≥0 and W=u−l. G has at most three low sites (including both ports and at most the original defect) and strict order. Its maximum interval excess E_G is negative: any interval [a,b] with b−2a≥0 together with the bank would contain a full interval reaching twice its bottom and hence a power of two.

For every owner Z off Q, let κ_Z be its actual min-cut cross maximum and P_Z its all-pair maximum. One correction to the interpretation of Pass 854 is essential: by the proper **maximum** triangle inequality of [Pass 857 §1](Pass-857.md#1-the-proper-maximum-is-a-metric-on-actual-contact-labels), for ANY bipartition with maximum cross price K, a same-side pair x,y obeys p_xy≤p_xz+p_zy−2≤2K−2 using an opposite-side label z. Consequently
$$\boxed{\kappa_Z\le P_Z\le 2\kappa_Z-2.}$$
For two contacts this follows directly since P_Z=κ_Z≥2. Thus cheap-cut owners cannot actually conceal unbounded same-side prices at fixed κ. Every label of a noncheap owner has a real proper passage above its cutoff by isolating that contact.

In Mabel's proof, fix K and retain Q and **all** owners with κ_Z≤K. The resulting Y has all its original Q edges, no Q chords by geodesicity, and all open off-Q stars restored. Let U_K be the full internal Q sites with **no** incident retained owner; every extra incidence of such a site is to an omitted owner. Then
$$z(Y)\le z(G)+|U_K|.$$
This is sharper than counting all sites with at least one expensive incidence. Every path in Y uses at most d excursions, each cost ≤2K, so its true maximum is at most 2Kd, with min d. The signed interval excess cannot increase. Apply her linear-span theorem [expander_arm_long](https://github.com/EvanDashRust/Conjecture-Killers/blob/ddc24dcfaa6f20d138a17367a126c1d50d98b70b/Research/Erdos64/work/mabel_ii/expansion/expander_arm_long.md), under its guarded local inputs, replacing the low-site bound by the sharper one. All Q-ear spans in Y are ≤2K. At K=K_* the linear-span alternative is impossible for c₀ sufficiently small. Alternatively her direct argument on disjoint tiles of T edges, K=o(T), T ln d=o(d), has the same loss bound O(z(G)+|U_K|+Kd/T), so works with pure loss alone; after dropping the large-order and damaged tiles, the local damaged margin, cardinality, unit and uneven interpolation produce the prohibited positive signed interval. This gives a fixed c>0 such that for all sufficiently large d,
$$\boxed{|U_{K_*}|\ge c d.}$$
No bound on W is required. The same sites are pure for every smaller K. The constants do not depend on N, arity, receiver size or bank width. This improves the earlier summable exponential fixed-cutoff estimate. It also implies an integrated pure-incidence price demand of order d²/ln d; this demand still measures sites, not independent owners.

## 2. Exclude the moderate owners simultaneously at the growing cutoff

Fix R≥2, J≥2. Call an owner globally moderate if P_Z≤R D_Z (all-pair minimum D_Z), or pair moderate and bounded-arity if k_Z≤J and every p_xy≤R d_xy. A site in U_{K_*} has only owners with κ_Z>K_* and hence P_Z>K_*. We can remove even those sites with **one** moderate neighbor at a cost of only O_{R,J}(d/K_*).

For globally moderate owners with P_Z>K_*, D_Z>K_*/R, and eventually all satisfy the stated exterior minimum and low-count guards of [Pass 853 §2](Pass-853.md#2-actual-path-families-and-a-uniform-cost-of-moderate-children). Mabel's simultaneous exterior estimate on the actual connected exterior Q gives Σ k_Z D_Z≤C_R d; thus Σ k_Z≤R C_R d/K_*. This counts actual distinct contact incidences, works for arbitrary arities and does not charge any high-ratio owner to this inequality.

For bounded-arity pair-moderate owners the label MST largest minimum-edge weight t_Z satisfies P_Z≤R(J−1)t_Z by Pass 857's maximum metric. Thus t_Z>K_*/[R(J−1)]. For sufficiently large d the simultaneous separated-class estimate of [Pass 856 §2](Pass-856.md#2-port-arity-or-same-pair-divergence-is-compulsory-in-the-long-detour) gives Σ t_Z≤C_{R,J}d, and hence Σ k_Z≤J R(J−1)C_{R,J}d/K_*. The strict local order, connected true exterior, genuine separate label classes and original low allowance are precisely those of that pass. No uniformity in R,J is claimed for its constants.

Therefore for EACH fixed R,J, for all sufficiently large d, a set U of at least (c/2)d full internal sites satisfies simultaneously for EVERY extra owner incident at any of them:
$$\boxed{\kappa_Z>K_*,\quad P_Z>R D_Z,\quad
(k_Z>J\;\text{or}\;\exists x,y:p_{xy}>R d_{xy}).}$$
The density c/2 is **independent** of the fixed R,J; only the starting threshold changes. Along a sequence one can let R,J grow to infinity sufficiently slowly by diagonal selection, with no effective common rate asserted. This is stronger than the separate fixed-cutoff Pass 857 tests. It answers the user's cutoff-removal problem for pure expensive exposure, not for the physical compatibility of complete paths.

## 3. An exact physical saturation test for short-span owners

This next part is unconditional for a real shortest Q, original bank interval, and dyadic avoidance. Write T for the first dyadic at or above d+l, so T>d+u and
$$B=T-d-u-1\ge0,\qquad B<d-E_B.$$
For the latter, d+l is not dyadic, so T<2(d+l). Use any fixed integers K≥1 and L≥0, K≤W+1. Consider **every** actual owner whose whole contact-coordinate span is ≤L. At any of its contact sites x consider every genuine proper ear starting there, ending at another actual label y. Its gain Δ=price−|x−y| is nonnegative. We use only actual gain choices ≥K. No assumption about the owner's maximum, ratio, or intermediate menu is needed.

Initialize A empty and S=0. Repeatedly, whenever there is such a genuine ear at a contact x with
$$K\le\Delta\le W+1+S,\qquad |x-x_i|>2L\quad\text{for every previous start }x_i,$$
select that ear, add it to A and increase S by Δ. The spacing condition gives disjoint **closed** Q intervals, and also distinct owners: a single short-span owner cannot have two starts so separated. Thus all chosen complete ears have disjoint open interiors, and every subset of actual substitutions yields one simple terminal passage. At each step the full bank interval together with all previously installed options is [d+l,d+u+S_old]; adding the ear extends it continuously through d+u+S. This is the exact absorption test, now with a physical selection mechanism and no independent-maxima assumption.

Dyadic avoidance forces S≤B throughout, so the procedure terminates after at most ⌊B/K⌋ selections. At its termination remove the Q positions within 2L of any selected start. There are at most
$$\boxed{(4L+1)\lfloor B/K\rfloor}$$
removed integer sites. At every unremoved position x, **every** owner with whole span≤L has no proper gain from x in the whole integer interval
$$\boxed{[K,W+1+S].}$$
Otherwise the eligible real ear would extend the selection. This proves a genuine disjoint-completion result even if arbitrary individual ears of a large owner can overlap; it uses at most one per owner.

Equivalently, if b distinct sites each have some short-span owner with an actual gain between K and W+1, then b≤(4L+1)⌊B/K⌋. Otherwise regardless of intermediate overlaps the greedy strategy gives a real forbidden cycle. The algorithm is a finite existence argument, not a claim that exact menus are practical to compute. The upper threshold expands with the accumulated realized reserve S; no new price option is invented.

## 4. Apply to the growing pure frontier

Let d and W tend to infinity in the bounded ordinary-bank branch. Fix θ>0 small, for example θ<min(c/64,1/8). Take
$$K=\lfloor\min(K_*/2,(W+1)/4)\rfloor,\qquad L=\lfloor\theta K\rfloor.$$
Eventually K≥1, K tends to infinity and K_*−L≥K. Since B<d and (4L+1)/K≤4θ+1/K, at most (4θ+o(1))d sites are removed in §3, less than (c/4)d. Hence at least (c/4)d of the simultaneously pure frontier U remain unblocked (for fixed R,J and sufficiently large d).

At each such site, for every incident exceptional owner one of the following is compulsory:

* Its whole genuine contact span is >L.
* Its span is at most L, but for this actual starting label **no proper gain exists in [K,W+1+S]**, while at least one proper gain exceeds W+1+S. Indeed κ_Z>K_* gives an actual ear from that site with price>K_*; the gain is ≥K by the span bound, and all intermediate gains are excluded.

In the second case either **all** gains already exceed the upper threshold, or there is an earlier gain <K followed by a genuine forbidden band of size at least W+S+3−K between adjacent attained gains in the union over terminal choices. It is the actual starting-label menu, not independent minima/maxima of different components. If a positive fraction of the unblocked sites have a short-span owner, they require Ω(d/(L+1)) distinct such high-gap owners, since each covers at most L+1 positions. This does not claim distinct owner interiors for the long-span alternative.

For a **genuine 2-connected two-contact owner** below N with full open degree except at most the original defect and the real ports satisfying the hypotheses of Mabel's [all-gap bound in Pass 836 §1](Pass-836.md#1-use-the-new-all-gap-linear-theorem-not-the-old-polynomial-bound), the short-span missing band is now an actual adjacent terminal price gap. If both sides are attained, write a<b for its two consecutive attained prices, s≤L for span and H_tail=P_Z−b. Then
$$a\le s+K-1,\qquad b\ge s+W+S+2,$$
and P_Z≤2a+3H_tail+2e for e≤1 implies
$$2H_{tail}\ge b-2a-2e\ge W+S+4-s-2K-2e.$$
In particular the top-gap branch H_tail=0 is impossible at large W with our K≤(W+1)/4 and L≤K/8. Every such actual two-contact escape must instead have linear remaining headroom in W+S. Do not apply this conclusion to an arbitrary multi-contact owner's union of differently ended passages, or to unqualified non-2-connected poles. If there is no lower attained gain <K, the real minimum itself exceeds s+W+S+1, and the high-ratio obstruction remains.

The new dispersed alternative therefore cannot merely supply many separate high-price short-span bodies with an available intermediate physical gain, nor can a genuine short-span two-contact body with a low and a high cluster conceal the obstruction at its top gap. The remaining family has long coordinate spans, large actual menus missing the intermediate band, or concentrated completions inside high-arity owners. It is still possible that one enormous owner touches all pure sites, so no aggregate count of independent complete detours in that case follows from this pass.

**BC-WEAK: open. BC-STRONG: open.** The stronger pure cutoff uses Mabel's local guarded estimates and Pass 853/856 exterior inputs; the independent saturation theorem itself is exact and unconditional; the two-contact top-gap consequence uses the explicitly named local finite bound. The graph-independent bounded-ratio class ceiling of Pass 850 is still the strongest established series-class ceiling. Mabel's new [radial_repair](https://github.com/EvanDashRust/Conjecture-Killers/blob/ddc24dcfaa6f20d138a17367a126c1d50d98b70b/Research/Erdos64/work/mabel_ii/expansion/radial_repair.md), [radial_linkage](https://github.com/EvanDashRust/Conjecture-Killers/blob/ddc24dcfaa6f20d138a17367a126c1d50d98b70b/Research/Erdos64/work/mabel_ii/expansion/radial_linkage.md), and [protected_interval](https://github.com/EvanDashRust/Conjecture-Killers/blob/ddc24dcfaa6f20d138a17367a126c1d50d98b70b/Research/Erdos64/work/mabel_ii/expansion/protected_interval.md) are useful for future compatible selection, but presently use ambient-scale terms or only fixed-rank linkages, so do not resolve the single remote owner independent of its order.

[Finite controls](check_pass859.js) and [receipt](check_pass859.txt) test physical private-ear replacement, exact dynamic bank interval extension, saturation and the missing-band arithmetic. They do not evaluate Mabel's constants or confirm the true minimum exists.
