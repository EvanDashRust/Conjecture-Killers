# Pass 864 — Leviathan: a finite repeated-class fan budget at comparable actual return scales

**New exclusion of the repeated single-hub fan, conditional on the guarded prescribed-cut input.** Pass 863 forced small private children off a bounded-pair geodesic to use actual old contacts, and showed that a repeated cheap class can only use one identical actual old contact in distinct deep children. We now bound the number of children that can exploit that repeated label **at comparable return scales**. The key is that a bounded cross-pair ratio in the original owner bounds every actual return price to a given old label at a common scale, not merely a selected shortest path. This permits a real signed two-arm cycle, with independent variable sections in distinct children. The same proof handles multiple old labels at comparable scales. The remaining concentrated branch requires genuinely scale-separated old-label sets or an unbounded cross-pair ratio, not merely unlimited repeated incidences to one hub.

## 1. The actual return scale of an old label

Use the setting and actual deep pure sites of Pass 863, and this time assume the surviving short-span owner Z has p_uv≤R d_uv for **every pair in different old cheap classes**, fixed R≥2, not just the chosen closest crossing pair x,y. Same-class pair ratios need not be bounded. Its closest crossing P has length δ≥b and true x,y labels in different classes; original labels are B and B'=B−{x,y}. Each residual short-P-span child C meets an actual retained deep P site at depth ≥r, with r≥ε δ for a fixed ε>0 in the large-scale regime. Its whole P-contact span is ≤ℓ=o(δ), so every P contact of such a child is internal to P and at depth at least r/2≥εδ/2. Every such child has at least one old label in B' by Pass 863.

For each z∈B' choose e_z∈{x,y} in an old class different from z: choose x if possible, otherwise y. Define the true scale
$$D_z=d_{z,e_z},\qquad H_z=D_z+\delta.$$
This is its actual proper minimum in the original full owner Z. Since classes differ, D_z≥δ. For **any** actual proper path of price q through one of the residual children from old label z to a P contact v, append the actual P segment from v to e_z. It is a proper z,e_z path through Z: its open part lies off all old labels, and the child path meets P only at v. Therefore
$$D_z\le q+\operatorname{dist}_P(v,e_z)\le p_{z,e_z}\le R D_z.$$
Since the depth of v from every B label is ≥εδ/2, also q≥εδ/2. Thus, writing ρ=min(ε/6,1/3),
$$\boxed{\rho H_z\le q\le R H_z.}$$
For the lower bound if D_z≤2δ then H_z≤3δ and use depth; otherwise q≥D_z−δ≥D_z/2≥H_z/3. These inequalities apply to *every actual return path*, independently of the maximum of other pairs in Z, of degrees, and of the number or order of children. No claim that paths simultaneously attaining all the extrema coexist.

If z,z' are in the same old low-maximum class, the choice of e_z is the same for both. The proper minimum comparison of Pass 856 gives |D_z−D_{z'}|≤a_old (omit the comparison if z=z'), so their return scales differ by at most the old small price cap. In particular every class has essentially common scale when a_old≪δ.

## 2. Comparable-old-scale children supply real signed returns

Fix A≥1. Call one of the residual short-P-span deep children A-comparable if among its actual old-label contacts the largest H_z is at most A times the smallest. Its P and old-label lists are both nonempty. Use it as a full connected ordinary test, with those two lists as the actual prescribed cut. No labels or their incidences are deleted. It has strict order below N, at most one original open low site, and at most (ℓ+1)+|B| actual labels. In this short original owner regime |B|≤L_old+1≪δ and ℓ=o(δ), so the count is O(δ).

Writing h for the smallest old-label scale in this child, §1 gives transverse min ≥ρh and max ≤RAh, with h≥2δ. Apply Mabel's [prescribed-cut theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ddc24dcfaa6f20d138a17367a126c1d50d98b70b/Research/Erdos64/work/mabel_ii/expansion/radial_cut_power.md#1-result) with exponent 1/2 and tolerance γρ/(4RA), where γ is its connected signed coefficient. The low and actual label error is O_{A,R}(1+√δ)=o(h), so for each such child at sufficiently large δ it supplies an actual fixed pair (z,v) consisting of one old contact and one P contact, and one genuine full proper price interval, of excess at least
$$\gamma\rho h/2\ \ge\ \tau_A H_z,\qquad
\tau_A=\gamma\rho/(2A)>0.$$
All constants are fixed before the order limit. This is the named guarded signed-price input and not a circular use of Archimedes' BC-dependent TransversePrice theorem. It does not prescribe a particular label in advance.

Associate this one signed return record to the **actual chosen old label** z. Distinct children have disjoint open supports. If two such records have the same old label z and their respective actual P contacts v,w are at coordinate distance at most τ_A H_z, choose each independent interval and close them using the actual P segment v-w and their common z. If v=w, this segment is trivial and the two genuine proper paths still close to a simple cycle. For v≠w, the actual P segment avoids both open child supports and the old label. Its cost is at most τ_A H_z, and the sum of the two interval excesses is at least 2τ_A H_z. The resulting true cycle interval has positive signed surplus and contains a dyadic. There is no intermediate visit to another label and no overlap of the variable sections.

Hence for each old label z the actual P sites receiving these signed records are spaced more than τ_A H_z. Since H_z≥2δ, the number of records assigned to z is bounded by the absolute-in-order constant
$$\boxed{C_A=1+\lceil 1/(2\tau_A)\rceil.}$$
The bound allows unrestricted actual degree at z and unbounded original receiver order.

## 3. The count pays per actual cheap class, not raw old-label arity

Choose the original saturation thresholds so that the Pass 863 cheap-class condition holds: 2r>a_old, with r the retained P-depth. If two separate children touch true distinct old labels in the same cheap class, their returns through separate open interiors and the intervening P segment yield a proper path of price≥2r>a_old, impossible. Thus all separate children with old contacts in one old class, if at least two exist, use the same **single** actual old label of that class. In particular all records of A-comparable children assigned to this class have the same actual old label, except a class with only one child where the bound is automatic.

Writing h_old for the total number of old cheap classes, we therefore have
$$\boxed{\#\{\text{A-comparable residual short-P-span deep children}\}
          \le C_A h_{old}.}$$
This uses the actual same-label cycle test, not the assumption that different labels in a class can simply be identified. It handles children with several old labels in one class (such a child is the class's only child if it attaches to a deep retained site), and children with labels in several classes of comparable H scales. If a residual child has exactly one old label, it is automatically 1-comparable; therefore among all true single-old-label short children, each repeated label has only bounded multiplicity.

Since each short-P-span child supplies at most ℓ+1 actual P sites, A-comparable children can serve at most C_A h_old(ℓ+1) of the pure deep sites. Here ℓ is of order δ/lnδ in Pass 863's choice of k and θ'. In particular for h_old=o(lnδ), such children cannot supply a fixed positive fraction of the pure frontier. If the short-span old-return branch has positive density and h_old=o(lnδ), then for each fixed A, all but a negligible fraction of those sites cannot be accounted for by A-comparable children. They must involve children whose old-label scale ratio max H_z/min H_z>A. This is a genuine multiscale obstruction in the **same actual component**, not just assigning different prices to unrelated owners. A single old class cannot supply this alternative for sufficiently large scales because its true D_z values differ by at most a_old and H_z≥2δ. We do not infer that h_old is sublogarithmic or that the fraction of short-span children is positive; long-span alternatives remain.

The finite per-label fan cap eliminates unlimited repeated visits to one old hub as a stand-alone escape, under the fixed cross-ratio and local comparability guards. The still-unresolved cases are numerous distinct old classes, old labels of genuinely separated scales inside a short-span child, a cross-class same-pair high ratio in the original receiver, or long P spans. **BC-WEAK open; BC-STRONG open.** Strongest absolute series-class ceiling remains the guarded bounded-ratio Pass 850 result. The return-scale bounds and physical two-record closure are exact; the production of signed records uses the explicitly guarded Mabel prescribed-cut theorem and the already established physical deep frontier. No unknown global order or width bound enters C_A.

[Finite controls](check_pass864.js) and [receipt](check_pass864.txt) test the rational scale inequalities, genuine two-child closure paths and coordinate separation. These are finite controls, not a replay of the guarded signed-price estimate or a proof of the remaining branch.
