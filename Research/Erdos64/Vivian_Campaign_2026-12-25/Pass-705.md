# Pass 705 — fresh radial activation payment and private active-return halos

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 704](Pass-704.md) supplied actual thin radial-block signed regions and a simultaneous ambient-order floor. This pass localizes their payment to an actual union of expanded radial slabs, and separately to private halos of the active portions of their minimum connecting forest. If distant stalls reuse one closure, the forest must pay for the actual longitudinal gaps; otherwise substantial volume payments can be localized to different stalls. The active-halo observation was independently suggested and has now been extended to varying widths and separate closure components. All closure paths are actual physical ones; there is no assumption that an arbitrary quotient cycle has its numerical length in H.

## 1. A union of genuine activated radial slabs, rather than the enclosing prefix

Use true 2-connected H, \(n\le2N\), at most one original low site, and an actual root v. Let \(I_i\) be disjoint completed radial blocks of integer depths, of widths \(k_i\) and actual volume increments \(v_i\), satisfying Pass 704's thin threshold (with fixed constants small enough) \(v_i\le c_* k_i^{1+\alpha}\). Restrict to the sufficiently large blocks so the established positive supply applies. Every such slab contains an actual geodesic tube with real full-star two-ended zones, all contained in that slab, disjoint open supports, and signed excess sum at least \(c k_i\), with number at most \(C v_i/k_i\). Each retained region has an internal articulation of ambient degree at most \(C k_i\), and ends on the longitudinal root geodesic at actual distance at most \(Ck_i\). Here and below \(v_i\) is a volume, not a root or a vertex label. Put
$$
                          S=\sum_i k_i,\qquad H_0=\sum_i v_i/k_i.
$$
In particular the sum of signed excesses is at least \(cS\), h (the number of retained positive zones) satisfies \(h\le C H_0\), and \(H_0\ge\#\{i\}\).

Let \(t_i\ge0\) be the minimum integer padding around the true depth interval \(I_i\) such that every retained zone of this slab has an actual exterior return wholly inside the expanded slab. All trials use real ambient root depths; clip ranges at zero and eccentricity. The padding exists by ambient 2-connectivity, and the entire region is contained in the original slab. In particular different zones can use the same exterior edges; we will charge their common host once, not sum their individual bypass costs. Define the actual integer depth set
$$
                K=\bigcup_i (I_i+[-t_i,t_i]) .
$$
Every retained region and its verified exterior path lies in the induced graph of \(K\). For an integer \(l\ge1\) expand the **union**, not each host separately for accounting, and write
$$
             U_l=\{x:\operatorname{dist}_{\mathbb Z}(d_H(v,x),K)
                                               \le l\}.
$$
The function \(x\mapsto\operatorname{dist}_{\mathbb Z}(d_H(v,x),K)\) is 1-Lipschitz on real edges. Thus any site with a missing star in \(H[U_l]\) is at level exactly l, apart from the possible original low site. Distinct integers have disjoint such new shell sets, even when some padded components join others. This is why a separate accounting for each slab and an assumption of disjoint expanded slabs are unnecessary.

Set \(L=\max(1,\lceil S/H_0\rceil)\) and \(M=|U_{2L}|\). Choose \(l\in[L,2L]\) with at most \(M/L\) sites at this level by averaging. The actual induced comparison graph \(H[U_l]\) has all retained regions and their verified exterior routes and at most \(1+M/L\) low sites. It may have several components, but Mabel's [signed Steiner forest bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/signed_steiner.md#1-result) works componentwise (or on the whole graph as stated). Thus
$$
          S\le C\{1+M/L+\sqrt{M H_0\log(2+M/H_0)}\}.
$$
If the boundary term pays a fixed part of S, \(M\ge c S L\). Otherwise use the square-root term and monotonicity in the number of regions. Inverting as in Pass 704 gives
$$
          \boxed{|U_{2L}|\ge c\,\frac{S^2}
                        {H_0\log(2+S/H_0)}.}                    \tag{1}
$$
The estimate is used for the sufficiently large supply range; bounded S is harmless from the initial actual volume. This is a **private radial volume payment** in the union of the slabs where the actual zones activate, plus their common padding L. Central volume at depths not near this union does not count. For equal width k and mean initial volume per depth \(\rho\), the same formula reads \(M\ge c q k^2/[\rho\log(2+k/\rho)]\), even if their activation slabs overlap. It improves the interpretation of the ambient budget in Pass 704; no automatic expansion at unactivated depths is asserted.

## 2. How large do those enclosing radial slabs need to be?

A last exterior activation in slab i can be certified by deleting just one true cheap articulation of the relevant multi-block region, as in [Pass 703](Pass-703.md#2-one-articulation-is-enough-to-activate-a-genuine-serial-region). The chosen pivot has ambient degree at most \(Ck_i\), and the two ends are on the true geodesic with physical distance at most \(Ck_i\). In the full host, after removing that one vertex, the component containing the ends has low count at most \(1+Ck_i\). A shortest original path makes at most one excursion outside it. By [Pass 674's edge/low-loss excursion estimate](Pass-674.md#1-excursion-transfer-without-a-degree-assumption), an actual exterior path has length at most \(C(k_i+\sqrt{n\log(2+n)})\). Every vertex on that return has true depth-distance from \(I_i\) at most half the path's length (use its two actual ends in \(I_i\)). Thus
$$
                     t_i\le C(k_i+\sqrt{n\log(2+n)}).            \tag{2}
$$
Since \(S/H_0\le\max_i k_i\), (1) pays its volume inside the union of initial slabs padded by \(O(\max_i k_i+\sqrt{n\log(2+n)})\), clipped at the depth range. This controls the enclosing set even when the original slabs are widely separated.

There is a local self-consistency version. In the preceding chosen host \(H[U_l]\) the original P-subpath between the ends of any selected zone is present. Deleting its cheap real articulation gives a component containing the ends by the already verified exterior path. Low count increases by at most the pivot degree. Consequently the same square-root excursion gives, for the largest actual padding \(t_*=\max t_i\),
$$
            t_*\le C(k_{\max}+M/L+\sqrt{M\log(2+M)}).
                                                                    \tag{3}
$$
There was no inference that the ends connect inside a host before their true activation. Choose alternatively \(L'=\max\{L,t_*\}\) in the union-dilation proof. The signed volume bound (1) still holds with \(M'=|U_{2L'}|\) since \(L'\ge L\). In (3) replace L,M by \(L',M'\). If \(t_*\gg k_{\max}\), absorbing \(M'/L'\le M'/t_*\) as in Pass 703 then yields
$$
                          M'\ge c t_*^2/\log(2+t_*).             \tag{4}
$$
This pays both the combined signed volume and a substantial genuine delayed-padding cost in the *same* union of radial slabs. It does not condition on a thin enclosing full prefix, and it never counts a region twice.

## 3. Localize the common return forest itself

There is a second, complementary localization, to the actual closure network instead of all radial depths in its vicinity. Work in any physical comparison host G of order \(m_G\le2N\) satisfying the signed forest hypotheses for h real positive-excess regions \(A_i\). Define \(E_i>0\) as their true interval excess. Remove their open interiors and edges, keep all their ends, obtaining the actual graph F. In each component of F containing terminals, choose exactly the minimum-edge connecting tree T of [Mabel's proof, §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/signed_steiner.md#2-isolation-inside-the-connecting-forest). A single terminal uses just itself. Split T at its real terminals and branching sites. Each forest segment is a genuine physical path. Form the closure multigraph on the split sites, one edge for each actual region and each forest segment.

Every region edge is a nonbridge because an actual exterior path exists (project its traversals of other whole regions and replace outside terminal connections by tree routes). Call **active** those forest segments whose edges are nonbridges in the closure multigraph. Removing its bridges leaves components of the nonbridge-edge subgraph; we refer to each nontrivial such component as C (these are edge, not necessarily vertex, biconnected pieces). Let \(k_C\) count its active forest segments, \(L_C\) sum their actual lengths and \(E_C\) sum its positive region excesses. A component containing only forest edges would be acyclic, which is impossible for a nontrivial active component. Also \(E_C>0\) and \(k_C>0\): a cycle made entirely of positive region edges gives independent full length intervals of total excess \(>0\), contradicting dyadic avoidance. Every positive region belongs to such a component. Define
$$
                       \Lambda_C=E_C+c_0L_C
$$
where \(c_0>0\) is the absolute coefficient of the physical signed-distance estimate in Mabel's proof.

The independent return-halo observation is to charge only neighborhoods of the active segments. The following strengthened construction allows **different** halo widths for different components, and still uses disjoint real interiors.

## 4. Different private halo widths are compatible

Assign each active component C an integer halo width \(r_C\ge10\). For an active segment f belonging to C, with true length l, make the following local test if \(l>8r_C\). On its true edge coordinates retain \([2r_C,l-2r_C]\), and from the source interval \([3r_C,l-3r_C]\) explore off the *entire* forest T to depth \(\lfloor r_C/2\rfloor\) in F, by paths meeting T only at their starting sites. All radii here are actual path distances. Include the full explored off-forest neighborhood and the retained central interval in a private halo \(W_f\). For a short segment of length≤\(8r_C\) choose no halo and fix its original path price. Let \(W_C=\bigcup_{f\in C}W_f\) over long segments, \(m_C=|W_C|\), and \(z_C\) the number of sites low in the ORIGINAL comparison host G on this private halo.

**Variable-width disjointness.** Different long-segment halos are vertex-disjoint, even when their chosen widths differ. Central intervals are internal to distinct physical segments and have no common split sites. Off-forest neighborhoods cannot meet T. If two such neighborhoods meet, the two approaches give a genuine path between the source intervals with open part off the entire forest and price at most \(r_f/2+r_g/2\le\max(r_f,r_g)\). The two source sites lie in the same component of F (otherwise no such path exists), and hence in its same minimum connecting tree. From the site on the larger-radius segment to any other segment, the tree route uses a subpath of length at least \(3\max(r_f,r_g)\) with only nonterminal degree-two interior sites on that segment. By minimum-tree replacement, an exterior path must cost at least the length of every such subpath: add the exterior path, remove that subpath and its nonrequired open sites, and retain a connecting tree. This contradicts the exhibited smaller price. The argument needs neither equal radii nor bounded degree. It also keeps all inactive branches of the original optimizing tree, so no unlicensed pruning changes the minimization.

In each off-forest neighborhood choose a minimum positive cutoff level among the first \(\lfloor r_C/2\rfloor-1\) levels. The sum of chosen level sizes within component C is \(O(m_C/r_C)\) by disjointness. Keep the actual induced local graph on the reached sites through this cutoff and the central interval. As in the original Steiner proof, tree minimality implies that an off-forest return of cost at most \(r_C\) from a source site lands on the same segment at displacement at most its cost; that return is within the retained interval. Thus every neighbor of a site strictly inside the measured source interval, or strictly before its off-forest cutoff, is still present in the local test except for original losses. The end collars and cutoff cost \(O(k_Cr_C+m_C/r_C)\) sites. Neither central intervals nor off-forest sites contain terminals, so removing the original \(A_i\) regions contributes **no** additional low-site bill here: all extra missing F incidences were at terminals. The true local low-site sum is bounded by
$$
                            O(z_C+k_Cr_C+m_C/r_C).
$$
The measured distance between the two ends of each retained central interval is exactly its original segment length minus \(4r_C\), by the minimum-tree replacement comparison. These are real local subgraphs of F.

Apply the local signed-distance estimate from [true_nested, §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison) to each measured central passage, keeping the unchanged end portions of its forest segment. The sum of the errors in its best consecutive excess is bounded, by Cauchy and concavity of the log term, by
$$
                    C\{z_C+k_Cr_C+m_C/r_C+
                           \sqrt{k_Cm_C\log(2+m_C/k_C)}\}.
$$
Fixed short segments are paid by \(O(k_Cr_C)\). All changed forest routes retain the same real split ends, with pairwise disjoint open supports and no terminal interior. Thus any simple closure circuit lifts independently as before, including a parallel pair that uses distinct actual routes. The sum of chosen interval excesses is negative on each such circuit (otherwise an actual cycle-length interval spans the next power of two).

Take a uniform even edge set **separately on each nonbridge component C**. All its edges are on circuits (no original bridge remains and all original circuits remain), so each edge has marginal one half. Sum the circuit inequalities and average. The resulting halo-local inequality is
$$
 \boxed{\displaystyle
 \Lambda_C=E_C+c_0 L_C
   \ \le\ C_1\{z_C+k_Cr_C+m_C/r_C+
                       \sqrt{k_Cm_C\log(2+m_C/k_C)}\}.}          \tag{5}
$$
It holds for every chosen component width \(r_C\ge10\), with all private halos simultaneously disjoint. This pays the actual active exterior length **on the left**; inactive branches do not increase the measured volume of the tests. There is no claim that different simple circuits can be used simultaneously as one physical cycle.

## 5. Adaptive quadratic private bills and the location of each one

Choose \(r_C=\lfloor \eta\Lambda_C/k_C\rfloor\) for a small absolute coefficient eta when the ratio \(\Lambda_C/k_C\) is sufficiently large for this to exceed 10. Other components can be set aside with their entire \(\Lambda_C=O(k_C)\). If the actual \(z_C\) in the resulting halo is a substantial fraction of \(\Lambda_C\), pay that component by \(O(z_C)\) instead. This classification is made after the halos are chosen. In the remaining components absorb the \(k_Cr_C\) and low terms in (5). Either \(m_C/r_C\) pays the deficit, giving the quadratic order bill, or the square-root term does. Thus
$$
              \boxed{m_C\ge c\,\frac{\Lambda_C^2}
                {k_C\log(2+\Lambda_C/k_C)}.}                    \tag{6}
$$
The inversion is identical to §1; if \(m_C\ge \Lambda_C^2/k_C\) it is immediate. Since the variable-radius halos are private, we may sum these bills across all retained components:
$$
 \sum_{C\ {\rm retained}}\frac{\Lambda_C^2}
             {k_C\log(2+\Lambda_C/k_C)}\le C\,m_G,\qquad
 \sum_{C\ {\rm set\ aside}}\Lambda_C\le C(k_{\rm total}+z_G).   \tag{7}
$$
In an ambient true minimum \(z_G\le1\); in an induced union host the original low count is the true boundary charge, not a high-degree surrogate. This is a componentwise accounting, stronger than applying the same global n to every component independently. For a finite local bank with \(\Lambda_C/k_C\) bounded, the unamplified cost is already accounted for by \(O(k_C)\), and no quadratic claim is made.

There is also a concrete location statement. Every component of the forest **using active segments only** that contains a segment of closure component C has a terminal of some region edge of C. Otherwise it would be a disconnected tree in the closure component (there is no incident region edge), and its edges could not be active. Thus every actual site of an active segment is within F-distance at most \(L_C\) along active forest paths of a true terminal of C. Every measured halo site is then within H-distance at most \(L_C+r_C\) of some actual terminal. This includes both central intervals and the off-forest neighborhoods, without needing to bring in distant inactive branches.

## 6. Remote reuse between separated radial blocks has a real longitudinal price

Return to q initial disjoint thin blocks of the same width k, separated in true radial depth by gaps of size at least g≥k (distance between consecutive integer intervals). Their supply has total excess at least \(cqk\), at least \(ck\) per block, all real ends in their actual block, region count \(h\le C H_0\), where \(H_0=\sum_i v_i/k\). Form the one common active closure network in the full H. A closure component touches slab i when some of its positive region edges comes from that slab.

If C touches \(b_C\ge2\) distinct slabs (number of labels of origin, not number of edges), then
$$
                               L_C\ge (b_C-1)g .                \tag{8}
$$
To see this map each **real split vertex** to its actual root depth in H. Assign each closure edge the real interval between the depths of its ends. Because the closure component is connected the union covers the range from its least to its greatest terminal depth. Each region edge's interval is contained entirely in its own slab. The open gaps between successive touched slabs are therefore covered by intervals of active forest segments, and their combined measure is at least \((b_C-1)g\). Each such segment's interval length is at most its actual edge length by the root-distance triangle inequality. This proves (8) without pretending a region traverses its depth interval consecutively or without repetitions.

In particular if at least a fourth of the q slabs participate in multi-slab closure components, sum (8) to get \(L_{\rm total}\ge qg/8\): each multi-slab component's \(b_C-1\) is at least \(b_C/2\), and multiplicities can only increase the sum. Apply the original global signed Steiner bound with its positive active-length term, or sum (5) at uniform \(r=10+\lceil\sqrt{n/h}\rceil\). Since \(k_{\rm total}=O(h)\), G=H has at most one low site, and \(h\le C H_0\), it gives
$$
                  n\ge c\,{q^2 g^2\over
                           H_0\log(2+qg/H_0)}                   \tag{9}
$$
for the large supply regime (when \(qg/H_0\) is large; it is automatic for fixed thin constants and growing k since \(H_0=O(q k^\alpha)\)). To invert use monotonicity of the square-root-log expression and the usual split \(n/H_0\ge(qg/H_0)^2\) or not. This is stronger than simply counting the signed excess \(qk\) when the slabs are widely separated. Connecting many distant stalls cannot be made free by using the same actual outside tree.

## 7. Either large-scale reuse or many private *local* slab bills

There is a complementary statement if most closures do not cross slabs. Fix a length threshold D≥k and suppose each slab has the established thin-volume bound \(v_i\le c_* k^{1+\alpha}\), where \(0<\alpha<1\) is as in Pass 704.

Call a slab pure if every closure component touching it touches no other slab. For a pure slab i, let \(L_i\) be the total actual active forest length of all its components and \(K_i\) their total active segment count. Thus its total regional excess is at least \(ck\). Do not assert that \(K_i=O(h_i)\) for each separately: some original marked split sites can be junctions of inactive branches toward other slabs. What is known is \(\sum K_i\le C H_0\), since the entire minimum forest has \(O(h)\) segments.

If ≥q/4 slabs participate in a multi-slab component, (9) applies. Otherwise >3q/4 are pure. If at least q/4 of the pure slabs have \(L_i>D\), the global active-length charge is at least qD/4. The same bound gives \(n\ge c q^2D^2/[H_0\log(2+qD/H_0)]\). In both cases we have the common size alternative
$$
        \boxed{n\ge c\,{q^2\min(g,D)^2\over
                          H_0\log(2+q\min(g,D)/H_0)}.}           \tag{10}
$$

Otherwise at least q/2 pure slabs have \(L_i\le D\). Since total \(K_i\le C H_0\), all but at most q/4 slabs have \(K_i\le C' H_0/q\). Hence at least q/4 slabs are pure, have short total active travel \(L_i\le D\), and moderate active segment count. For large k this last bound also ensures \(k/K_i\) is large, since \(H_0/q=O(k^\alpha)\).

Apply the variable-width private halo construction §4 to the components of these good slabs, with uniform width \(r_i=\lfloor\eta k/K_i\rfloor\) **within each slab**, small absolute eta. Sum (5) over the components of that slab; Cauchy and the concavity of log bound the summed square-root terms by \(C\sqrt{K_i m_i\log(2+m_i/K_i)}\), where \(m_i\) is the total volume of its private halos. Their original low count is at most one. With k large absorb \(K_i r_i\) against the slab's excess \(ck\). The same inversion as before gives
$$
 \boxed{\displaystyle m_i\ge c\,\frac{k^2}{K_i\log(2+k/K_i)}
                   \ge c'\frac{q k^2}{H_0\log(2+k)}.}          \tag{11}
$$
These **private physical vertex sets are disjoint across all chosen good slabs**, not just within a selected slab. By the location statement of §5 each lies inside the actual root-depth slab \(I_i\) padded by \(D+r_i\le D+Ck\). The forest path from any halo site to a real terminal in its own pure closure gives this radial containment by the 1-Lipschitz property. No assumption about disjointness of the larger padded slabs is needed; the counted private sites themselves are disjoint.

Equations (10)–(11) therefore give a real **local payment or remote reuse** dichotomy for sufficiently separated completed thin blocks. Either collecting closures across gaps or sending many pure returns a long way forces a larger ambient order, or at least a fixed fraction of slabs have their own distinct private volume bills in bounded-depth enlargements. For comparable volumes \(v_i\le K k^{1+\epsilon}\), each good bill is at least \(c_K k^{2-\epsilon}/\log k\). This is a fresh local order gain, not a repeat of the original central-ball count. It does not establish a fixed number of layers for the enlargements, and the thin-block premises remain important.

For example when the true longitudinal gaps satisfy \(g\ge8k\), choose \(D=g/4\) (round down if needed). Taking eta sufficiently small in the private radii ensures \(r_i\le k\). Each good private bill is now inside its own padded slab of width at most \(D+k\le3g/8\) on either side, so even these enclosing slabs are pairwise disjoint (not merely the actual halo site sets). Thus either (10) pays a large ambient order in the square of the gap, or a fixed fraction of separated thin slabs enlarge to disjoint neighborhoods each satisfying (11). For mean initial volume \(O(k^{1+\epsilon})\), their summed final volume exceeds the summed initial volume by a factor at least a constant times \(k^{1-2\epsilon}/\log(2+k)\). This is still conditional but makes the spatial non-reuse explicit.

## 8. Verification and next target

[Geometry and arithmetic controls](check_pass_705.js), [receipt](check_pass_705.txt) check actual depth-union averaging, interval gap charges, different-width central-neighborhood separation on minimum connecting trees, separate closure parity, and the local volume inversion. Synthetic fixtures can contain dyadic cycles; we use these to check geometric and algebraic interfaces, not to claim a search result. The signed-distance, omission, all-scale and minimum-forest inputs are previously written results and no end-to-end Lean proof is supplied.

Mabel's observed head [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9) still has five joint radius-six arrangements open. Clarence and Eastern unchanged. No new numerical radius floor, absolute unrestricted vertex ceiling or fixed-layer exponential theorem.

Next use (8)–(11) to make distant radial stalls increasingly expensive. The pure case already has private physical halos; try to prove that their transverse enlargement contains new independent radial supplies without reusing the same sites, or that when the halo moves far, the active tree itself is a long thin region requiring further signed reserve. The thick-block alternative from Pass 704 remains separate; do not claim all radial blocks are thin.
