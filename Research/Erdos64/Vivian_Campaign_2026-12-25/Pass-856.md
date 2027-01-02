# Pass 856 — Leviathan: same-pair detour migration and the simultaneous receiver ledger

**New direct high-arity alternative.** Pass 853 tracked unbounded *all-pair* detour ratio into smaller owners. We now show that an owner cannot evade this simply by having one tiny proper minimum and a huge proper maximum on a different pair, if its arity and every individual same-pair ratio are bounded. The new local metric comparison is exact and does not presume a triangle inequality for proper minima.

## 1. The ordinary path triangle with one maximum

In any connected open region Z with true distinct exterior labels x,y,z, write d_xy and p_xy for its actual proper minimum and maximum. Then
$$
               \boxed{d_{xy}\le d_{xz}+p_{zy}.}                 \tag{1}
$$
Take shortest proper x-z and y-z paths of lengths a,b. If they meet inside Z, initial portions joined at a first suitable intersection give a simple proper x-y path of length at most a+b. Otherwise choose a connecting path inside connected Z meeting these two open portions only at its ends; let its length be c and its feet have prefix lengths A from x, B from y. The proper y-z path using B, the connector and the suffix of the x-z path has length \(B+c+a-A\le p_{zy}\). The proper x-y path using both prefixes and connector has length \(A+B+c\le p_{zy}-a+2A\le p_{zy}+a\). All paths use the labels only at their two indicated ends. The argument also allows a shared ordinary foot in the first case. No metric or high-degree hypothesis enters.

Thus along any chain of distinct labels \(x_0,\ldots,x_j\) whose successive pairs satisfy \(p\le R d\), induction gives \(d_{x_0x_j}\le R\sum d_{\text{chain edges}}\). If every pair in a k-label owner has ratio ≤R, let t be the largest edge weight in an MST of the complete numerical graph on actual labels, weighted by their proper minima. Then its all-pair maximum obeys
$$
                       P_Z\le R^2(k-1)t.
$$
These tree edges designate actual possible passages separately, not simultaneously installed paths.

## 2. Port arity or same-pair divergence is compulsory in the long detour

Use the true receiver shortest spine or connected skeleton F of Pass 853, with s_F edges. Child owners Z are connected, strictly sub-N including the labels, full stars except at most original q, and all labels on connected real F. Fix R,K>=2. Consider those children with k≤K and **every individual pair's** actual p_xy/d_xy≤R. For each set \(t_i\) as above. If \(t_i\) is sufficiently large depending on K,R, split its labels by the components of the graph of proper min edges of weight <t_i. The MST property gives at least two classes. Between different classes proper minimum≥t_i, while all proper maximum prices are ≤\(R^2(K-1)t_i\). Label count ≤K is polynomial in t_i; actual open losses≤1. Thus [Mabel's separated-class exterior theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/radial_label_clusters.md#1-statement), under its named guarded signed-price inputs, applies simultaneously to these owners at their individual scales. The connected exterior cost is ≤s_F. It bounds the sum of those t_i by \(O_{R,K}(s_F)\), hence the sum of their actual P_i likewise.

For all other such bounded-arity pair-moderate owners, t_i below the finite threshold implies bounded P_i by (1). As in Pass 853 an inherited simple path family uses at most |V(F)| actual excursions in total, and at most k_i≤K per owner. Their total length in bounded-arity pair-moderate owners, plus its length on F, is consequently \(O_{R,K}(s_F+1)\).

In particular on the giant receiver shortest spine (length d) and true longest terminal route (length P), if P/d tends to infinity, for every fixed R,K all but \(O_{R,K}(d+1)\) of the long route must lie in owners with **either more than K actual distinct contacts or an actual pair with p_xy/d_xy>R**. This is stronger than the earlier all-pair extrema migration. It does not say that the same-pair ratio always diverges independently of arity; the high-arity branch remains live. Nor has a globally smaller admissible graph been obtained.

## 3. Additional direct loss tax for a distant pair

In a strict open owner with connected true exterior F of cost s_F, fix an actual pair x,y with d=d_xy and p_xy≤R d. Delete all other labels, retaining the whole ordinary connected region Z and its incidences to x,y. If b counts ordinary sites adjacent to any omitted label (distinct sites, not edge incidences), the new low count is at most z+b+2 including the two ports. Its path extrema are exactly d,p. Use the guarded signed bound of Mabel [label_detour §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/label_detour.md#1-statement-and-price-input) with tolerance γ/(2R). A full terminal interval has excess at least γd/2−C_R(3+z+b). Closing each option by a fixed genuine exterior x-y path of length at most s_F forces that excess to be less than s_F. Therefore
$$
                     b>{\gamma d/2-s_F\over C_R}-3-z .
$$
A pair-moderate large-price owner with d≫s_F must have linearly many distinct ordinary sites exposed by the other labels, not merely many repeated incidences. This remains conditional on the guarded signed estimate; it gives no uniform degree bound or placement of those damaged sites along the chosen passage.

## 4. Operation Leviathan simultaneous ledger (03:27 UTC)

Use H the true minimum, Q a maximal series class, and in the bounded-bank branch G the actual complementary arc, d,P its extrema, D=P/d, M its order, R its original thin-ball radius. Exterior bank prices l,u are actual complementary passage lengths between G's two labels (include the remaining join exactly once for a charged component), W=u-l and E=u-2l. Q0 is a shortest G passage. For each owner Z off Q0 preserve distinct contacts B_Z, k_Z, order M_Z, proper extrema D_Z=min over all pairs and P_Z=max, each pair d_xy,p_xy, span ℓ_Z, low count z_Z and actual distance from the original ball. No multiplicities are equated with k_Z. Only original q can be low in these full-star tests.

The simultaneous constraints in the bounded-bank branch, with their existing guards, are:
* Bank widening: W,E grow linearly with the bounded ordinary bank size; shortest-path avoidance d>E (with charged convention corrected as above). Receiver has a consecutive missing gap of width >W+1 after selective absorption. Use the Pass 834 normalized separate a,b,g,T=P-b headroom system; T is **not** bank W.
* 850 (guarded incidence): a two-arc bounded-ratio partition at large minima impossible; single growing-bank receiver D diverges. 851 (guarded joint cut): any retained proper terminal test with max≤ρd requires >σ_ρ d damaged open sites. Tube F_L around any actual terminal passage exceeds Ad for fixed A; when d≳R an exterior completion pays linear outside-site bill.
* 852/854: \(\kappa_Z=\min_{\text{contact cuts}}\max p_{\rm cross}\); geodesic implies every proper x-y price≥coordinate separation. At fixed K let b_K count distinct Q0 sites touching κ_Z>K, and L_K=4^(K−1). For W≥K'_K, d≤(C_K+4)^2(b_K+1) and E<(2C_K+3)(b_K+1). Cheap groups effective cardinality at most L_K times their actual supporting labels; guarded power+signed variant gives b_K+1≳d 4^(-β(K−1)), explicitly insufficient by layer cake to force unbounded mean. C_K from weak inputs, not unknown N.
* 855: genuine K-long private prefixes from k starts with (K+1)k+4≥c_K d; guarded log-cutoff variant as stated there. Completion detours may reuse hubs. Compatible nonnegative Δ_i on disjoint Q intervals with Δ_i≤W+1+preceding sum must obey ΣΔ_i<nextPower(d+l)−d−u≤d−E (854).
* 853: moderate all-pair ratio owner passages cost at most O_R(d+1) on longest path; all other path length migrates to strict child regions. Recursive connector sum must pay the actual passage. This pass further excludes bounded arity, bounded same-pair ratio as a hiding place for most of P. Large arity, arbitrarily high individual ratio, actual low-site loss tax, and later-path congestion remain.
* 849/850 eliminate sparse bounded/sublinear-radius compression inside thin balls with depth margin, and saturated powered covers under their stated local hypotheses. The actual G may be remote and M can grow arbitrarily; these are not volume ceilings. All cut labels above are physical. Archimedes refresh 1991b611356cda00dd77d4ecfc91b4cd3a0376ad: DetourBridge and RadialConsequences invoke BC-STRONG or BC-RADIAL for connected detour/strong local path bound; those cannot be imported here. SeparatorClosure/CutAccounting/MabelIntegration supply independent geometric transfers, but no new unconditional ceiling.

BC-WEAK **open**; BC-STRONG **open**. The strongest absolute bound is still the Pass 850 bounded-ratio conditional class bound. The new remaining arity alternative requires genuine physical label geometry or a stricter replacement, not a numerical increase in M. [Controls](check_pass856.js) and [receipt](check_pass856.txt) test the path-length and guarded tax algebra only.
