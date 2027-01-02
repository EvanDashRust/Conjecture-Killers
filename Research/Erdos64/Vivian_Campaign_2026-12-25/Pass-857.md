# Pass 857 — Leviathan: simultaneous pure high-owner exposure on a shortest receiver passage

**New physical exclusion.** Expensive exposure cannot be supplied by cheap-cut owners, by globally bounded-ratio owners of *arbitrary* arity and price, or by bounded-arity owners with bounded individual pair ratios, even by mixing all three categories around the same geodesic. The original full bank is used once, against a single retained physical carrier. The result is conditional on the guarded incidence and signed/exterior inputs already used in Passes 851, 853 and 856. No unrestricted series-class ceiling is claimed.

## 1. The proper maximum is a metric on actual contact labels

Let Z be a connected ordinary open region, with distinct genuine exterior labels x,y,z, each having a neighbor in Z. Let p_xy be the largest simple proper price between x,y, with ordinary interior in Z, and set p_xx=0. Besides symmetry and positivity,
$$p_{xy}\le p_{xz}+p_{zy}.$$
Take an actual maximum x-y path T. Starting at z, use a path through Z to the first hit w of the ordinary interior of T. Its length c≥1. The two portions of T, each followed by the z approach, are separate legitimate proper paths between distinct labels; their lengths add to p_xy+2c. In fact p_xy+2≤p_xz+p_zy when all labels are distinct. There is no simultaneous-installation claim: these are two upper bounds on individual prices. This strengthens the numerical comparison in Pass 856: on a label MST with weights d_xy (proper minima), if each pair has p_xy≤R d_xy, then p_xy≤R times the sum of the minimum weights on its tree route. In particular the factor R² in Pass 856's k−1 bottleneck bound can be reduced to R.

There is also a physical foot bound. For two ordinary neighbors a,b of label x, use a shortest ordinary a-b path and append a path from y to its first hit. The longer portion of the a-b path, followed by the edge to x, supplies a proper y-x path of price at least dist_Z(a,b)/2+2. Thus
$$\operatorname{diam}_Z(N_Z(x))\le 2p_{xy}-4.$$
For fixed representative ordinary foot v_x at each label, if all same-pair ratios are ≤R, the actual ordinary metric satisfies
$$d_{xy}-2\le \operatorname{dist}_Z(v_x,v_y)\le (4R+1)d_{xy}-2.$$
The lower bound holds by taking that ordinary shortest path with the two label edges. The upper follows by moving within the two foot sets at cost ≤2R d_xy each and using the ordinary portion of a shortest proper route. No folded metric or invented paths are required. These inequalities help distinguish the high-arity mixed-price case from the genuinely high same-pair ratio case, but do not bound the diameter of a whole owner in terms of geodesic span.

## 2. One simultaneous carrier, not separate exposure tests

Use the bounded-ratio comparison bank arc and true complementary receiver G of Pass 851. Let Q be an actual shortest terminal passage of length d, with d and the bank minimum sufficiently large. For each genuine connected component Z of G−V(Q), write k_Z for distinct Q labels, D_Z, P_Z for all-pair proper extrema, and κ_Z for the minimum over its nontrivial contact bipartitions of the largest proper cross price, as in Pass 854. Fix independently K≥2, R≥2, J≥2. Mark an owner admissible to retain if **at least one** of the following holds:

1. κ_Z≤K (cheap cut, not a maximum-price restriction).
2. P_Z≤R D_Z (all-pair bounded ratio, *without* an arity cap).
3. k_Z≤J and p_xy≤R d_xy for every distinct contact pair (same-pair bounded ratio, with bounded arity).

Keep Q and the whole ordinary interior of every such owner, with all actual incidences to Q. Denote this induced carrier Y. Its ordinary interior is connected since all owner labels lie on Q; more precisely each owner has at least two distinct labels, and any owner touching only s,t is not necessarily connected to the open component of Q. In that case discard every open component not containing the open Q and restore both labels with their true incidences. This discards no owner adjacent to an **internal** Q site, and does not damage an ordinary star in any retained owner. This convention also covers a shortest route of length two; the eventual price comparisons are for growing d. The receiver is strict-sub-N and each ordinary vertex not on Q keeps its original star, with the sole possible original defect.

Every actual proper terminal passage in the retained open component has price at most C(d+1), uniformly in the orders of the retained owners, where C depends only on K,R,J and the named inputs. Indeed split the actual simple passage at its Q visits; each ordinary excursion lies in one owner. Each Q site can account for at most two excursion ends. Assign overlaps in the three eligibility lists to their first applicable category.

* For category 1, [Mabel's exact cheap-cut body theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/radial_return.md#3-all-cheap-components-at-once) bounds their *total* ordinary volume by (4^(K−1)−1)(d+1). They are genuine H−V(Q) components because the full receiver arc has no exterior incidence other than s,t. The bank may be a further component, but omitting it can only help the bound. The path's excursions in these owners use physically distinct ordinary vertices; the number of additional joining edges above their ordinary vertex count is at most d+1, by Q endpoint counting.
* Category 2 costs O_R(d+1) altogether on any such actual passage, by the simultaneous [Pass 853](Pass-853.md#2-actual-path-families-and-a-uniform-cost-of-moderate-children) exterior estimate. This includes arbitrarily many labels, arbitrarily large minima and arbitrary different scales.
* Category 3 costs O_{R,J}(d+1) by [Pass 856](Pass-856.md#2-port-arity-or-same-pair-divergence-is-compulsory-in-the-long-detour), and the improvement in §1 here only helps.
* Edges entirely on Q number at most d+1 on the passage.

The estimate is for the maximum of *all actual paths* in this one retained graph, not the sum of possibly incompatible hypothetical maximum paths. Its minimum is exactly d, since Q is retained and shortest in G. Its ordinary low sites lie only on Q and the possible original q.

For d large enough that C(d+1)≤2Cd, apply the incidence-cycle comparison of [Pass 851 §1](Pass-851.md#1-the-incidence-comparison-charges-missing-physical-stars) with fixed ratio cap ρ=max(2C,R_bank). The carrier must have more than σ_ρ d genuinely below-three open sites. Except for original q, each such site is an internal ordinary Q site. The geodesic has no nonconsecutive Q chord; every internal site already has its two Q edges. Therefore all its further ordinary neighbors lie in **omitted** owner components. These sites are genuine pure contacts, not just sites with at least one expensive incidence.

Writing U for the set of full internal Q sites with no retained owner neighbor, we have
$$\boxed{|U|>\sigma_\rho d-1.}$$
At every site counted in U, every owner supplying any non-Q incidence simultaneously satisfies
$$\kappa_Z>K,\qquad P_Z>R D_Z,\qquad (k_Z>J\ \text{or}\ \exists x,y:p_{xy}>R d_{xy}).$$
Original q contributes at most one exception. The owner contact graph on pairs of proper maximum >K is connected by the exact definition of κ, so every actual contact of each such owner has a genuine proper passage >K. This is a stronger simultaneous obstruction than separate high-price exposure and longest-route migration. In particular, regardless of how numerous or remote globally moderate owners become, and regardless of how much volume they contain, they cannot provide the needed pure exposure.

## 3. Adaptive additions and single-owner consequence

For any additional disjoint collection of omitted owners, let L_Z be the largest total edge length of a family of simple proper passages in Z whose ordinary interiors are disjoint and whose endpoint incidence at each Q label is at most two. This is a finite physical optimization (not necessarily computationally cheap), and L_Z≤k_Z P_Z. Every actual terminal path pays at most L_Z inside Z. If an arbitrary collection of these owners satisfies Σ L_Z≤A d for fixed A, add the whole collection to the above carrier. The same argument with ρ increased by A proves a positive pure exposure lower bound σ_{ρ+A}d−1 entirely outside this collection. In particular the collection need not consist of cheap or ratio-moderate pieces; it can be chosen adaptively from actual physical owners, and no upper bound on its volume is needed.

As a consequence, in the case where just one remaining exceptional owner supplies the non-Q contacts on the pure sites, it must touch more than σ_ρ d−1 distinct geodesic sites. Its coordinate span is then at least |U|−1, and its proper minimum for the two extreme actual contacts is at least that span, by geodesicity. This does not require distinct expensive owners or disjoint complete detours; those are still not established. In the dispersed regime the sum of distinct incidences to the jointly exceptional owners is at least |U|, not an independent-owner count.

The ratio-dependent constants in this argument are fixed **after** choosing K,R,J,A and before sending d to infinity. Nothing establishes a uniform σ as those cutoffs grow. No global order, maximum degree or remote volume enters the truncation contradiction. The surviving structure must provide pure incidence at a positive density even after retaining all three moderate families and any additional bounded-total-compatible-price collection. It can still hide the required contacts in high-arity mixed-price or genuinely high-same-pair-ratio owners, whose completion supports need not be mutually compatible. The new maximum metric and foot diameter facts are unconditional but do not eliminate that configuration.

**BC-WEAK: open. BC-STRONG: open.** The strongest established graph-independent series-class bound remains the guarded Pass 850 two-arc bounded-ratio ceiling. Pass 857 excludes the mixed moderate-carrier mechanism under the named incidence and signed-price inputs, not the giant receiver itself. The remaining task is to force an economical carrier or physically compatible absorbable passage adjustments from its genuinely exceptional owners.

[Finite controls](check_pass857.js) and [receipt](check_pass857.txt) check the proper-maximum triangle, foot diameter and actual retained-carrier endpoint accounting on explicit graphs. They do not verify the guarded incidence theorem or constitute a complete graph census.
