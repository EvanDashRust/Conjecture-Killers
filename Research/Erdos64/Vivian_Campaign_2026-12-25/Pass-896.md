# Pass 896 — Broken Chain: move real ordinary bank poles into seam arms to pay lower-side price debt

Pass 894 required each intermediate band's adjusted cross prices to start at the forced power D. Pass 895 removed the common-power condition for exterior repair, but did not change the local cycle spectra. Here we give a physical way to increase the local closure prices at selected bands, by **relocating actual ordinary pieces from the old bank into the boundary arms** rather than guessing a variable-length artificial join. Their internal cycles stay old. The crossing cycle may skip some relocated pieces, and the exact restoration budget accounts for every skipped piece separately. Fixed parity of a template is not assumed (ordinary unit-pair menus in fact preclude such a premise).

## 1. Actual arm templates

In the fused or side-split real-seam comparison of Pass 895, call an edge from a genuine old boundary label v to its new side hub an arm. Choose an ordinary bank subfamily R to relocate, and a disjoint subfamily J to delete completely. Assign every actual piece of R to one chosen arm, using a serial chain when several pieces are assigned to the same arm. Remove R and J from the old exterior cyclic ordering, retaining at least three original nonsingleton pieces and the actual receiver. In place of one arm edge use a chain consisting of those actual ordinary two-terminal pieces, with fresh real joins at both ends and between pieces. All their original vertices and internal edges are reused exactly once, no copies. Their bivalent ordinary ports acquire one real incidence; all old boundary degrees and new full hub degrees stay exact. For a chain with actual charged menus X_i=1+L_i, its proper arm prices are
$$1+A,\qquad A\in\sum_{i\text{ in arm}}X_i.$$
An empty arm has just price one (charged sum zero). All old internal piece cycles are retained, and any cycle not confined to a template either uses its arm entirely by a true terminal passage or avoids that arm. Contracting those selected arm passages to their original single edges yields a genuine simple cycle in the unpadded seam skeleton. This exact serial-chain projection does not assume the price of an unvisited arm is zero when restoring the original graph.

Let ρ∈[q,2q] be the number of new vertices contributed by the original fused/side-split core. Relocation preserves the total original order of the pieces of R. Completely deleting J pays the strict order change N'−N=ρ−w_J. With ρ<w_J the graph is a strictly smaller admissible graph, still with at most the original bivalent.

## 2. Local cycle signatures with padding

For a particular actual band's left or right side let Y_{m side} be the sum of actual charged menus of all templates placed on its two boundary arms; an empty side has {0}. A same-side loop using an actual return path of price r now has price
$$r+2+y,\qquad y\in Y_{\rm side}.$$
The choices are independent of the return because the template interiors are private. Thus its exact safety requirement is that this return-price sumset avoid every dyadic. A two-hub local cycle containing two genuinely vertex-disjoint actual cross paths of prices p_1,p_2 uses all four arms and gains a price y from the true sum Y_i of all templates assigned to that band. Its price is
$$p_1+p_2+4+y.$$
Both formulas are exact, including the common boundary label guard of Pass 892; the added serial pieces cannot be entered twice by a simple cycle. The wrap band is treated by the same exact tests. Cycles confined inside any old template are already old, as are cycles entirely inside old bands.

Now suppose an intermediate band meets the actual parity/distance guards of Pass 893 (opposite-color side pairs), and its adjusted true cross prices all lie in
$$[D_i-\lambda_i,D_i+g_i],\qquad D_i/2<D_i-\lambda_i\le D_i+g_i<2D_i,$$
where D_i is dyadic and λ_i,g_i≥0. The exact prescribed-label power theorem aligns each canonical path price D_i−ε. This permits a lower-side excursion, unlike Pass 894. In a local two-path cycle the two ε indicators agree, so before padding its possible prices lie between 2D_i+2−2λ_i and 2D_i+4+2g_i. Consequently the **entire** two-path local obstruction is excluded by the actual total arm-menu extrema a_i^R,b_i^R if
$$\boxed{a_i^R\ge2\lambda_i,\qquad b_i^R+2g_i+4<2D_i.}$$
All such cycles now lie strictly between 2D_i and 4D_i. Thus a lower-side annulus failure can be paid by moving real ordinary pieces into its own arms, without adding an arbitrary new high-order receiver graph. No parity restriction on template prices is needed for this two-path inequality.

But the one-side safety in the earlier formula is **separate and essential**. Even when the unpadded old same-side paths are all odd, an ordinary template with a genuine unit pair does not have constant charged parity and can create an even loop. We do not claim the padding is safe merely because its minimum is large enough. One-side actual return menus must be checked against the full arm charged sums. If wrap-band opposite-side linkage is impossible by an actual exterior bridge, only its one-side tests are needed.

## 3. Physical paid repair of the exterior crossing, including skipped template pieces

Use the exact endpoint-fixed route-menu T_ef and extrema/gap error bounds E_L,E_U,H from Pass 895 for the old unpadded interior bands. Fix an arbitrary modified full ring crossing. Project it to the unpadded seam skeleton; keep its actual old wrap path and contact choices. The intermediate band prices sum to p in the switched route. The crossing uses either one arm on each side of a seam, or the corresponding chosen fused passage; the set R_used of actual relocated pieces traversed is thus a subset of R. For each used piece its chosen actual charged price x_i contributes to the new cycle. All other pieces of R are skipped. The new cycle's increment relative to an old unswitched retained route with sum t is exactly
$$\rho+p-t+\sum_{i\in R_{\rm used}}x_i.$$
To restore the original whole ring, reinsert every relocated piece and every completely omitted piece. For R_used take exactly its actual price used in the new crossing. For R_unused fix each at its actual minimum a_i. Their sum a_unused can range from zero to A_R=Σ_{i∈R}a_i. If J's true deleted charged menu contains [l,u], the correction that J must supply is
$$\rho+p-t-a_{\rm unused}.$$

Therefore **every** switched crossing has an actual old equal-price counterpart under the sufficient guard
$$\boxed{u-l\ge H-1,\quad
\max(q,l+E_L+A_R)\le\rho\le\min(2q,u-E_U,w_J-1).}$$
Indeed for any actual p and a_unused the interval [ρ+p−a_unused−u,ρ+p−a_unused−l] has width u−l; its endpoints straddle the genuine attainable hull as in Pass 895, so it contains a true t∈T_ef. This simultaneously accommodates the actual selected template prices without needing them to be common or fixed, and pays for all real skipped pieces. The wrap price is fixed during repair. No inserted physical order is paid twice: all template vertices are original R, the only net added vertices are the seam core count ρ, and J alone pays w_J.

If the bands meet the prescribed-power alignment hypothesis above, another sufficient repair guard is available without estimating T_ef gaps. Let Λ=Σ λ_i and G=Σ g_i over the intermediate bands. The canonical lane construction of Pass 893 repairs the indicator count within one, so the difference ρ+p−t lies in [ρ−Λ−1,ρ+G+1]. It is enough that
$$[\rho-\Lambda-1-A_R,\rho+G+1]\subseteq[l,u],\qquad q\le\rho\le2q,\quad\rho<w_J.$$
When the local predicates from §2, and either of these full crossing repair tests, hold, true minimality is contradicted. Thus the earlier anchored-band exclusion extends to explicit physical lower-side padding with all template choices and unused charges accounted for.

## 4. Finite padding allocation and its necessary one-side restriction

A pool of actual ordinary real-joined pieces of maximum charged price K has positive minimum charged prices. To supply a band with a requested minimum increment t_i=2λ_i>0, assign consecutive actual pieces until the sum of their charged minima first reaches t_i. The overshoot is less than K (the last actual minimum is at most K), and the true maximum arm addition is the sum of their actual maxima. Distinct bands use disjoint real pieces. This is an exact finite allocation if enough pieces are available, but the maximum and every local safety condition must still be checked; matching a minimum alone is insufficient.

There is a sharp necessary *opposing* test when too much padding is placed on one side. If that side's relocated actual arm sum-menu contains [l_s,u_s] and its same-side real return has price r, then it produces the entire actual local cycle interval [r+2+l_s,r+2+u_s]. If
$$u_s-2l_s\ge r+2,$$
that interval contains a dyadic. Hence safe padding must fail this inequality for **every** genuine return price r on that side. For a large bounded ordinary subbank the actual seed signed surplus is at least 2h_s−3K², where h_s counts its pieces (the ordinary additive margin and the constant seed losses). Thus such padding cannot be assumed safe at a short side return. This precise local guard prevents a spurious proof by moving an arbitrarily large template bank into a short-loop side. In particular parity-constant template menus may not be manufactured from the ordinary unit-pair input.

## Status

The new contradiction criterion pays lower-side price debt with genuine old pieces, while preserving exact local and exterior spectra and a nonadditive switch repair. It identifies the genuine additional obstacles: allocation cost A_R, upper annulus, actual same-side return menus, endpoint-state error and local gap. We do not assert any of those are universally controlled, or that the giant receiver must have such bands. No absolute class-length ceiling, BC-WEAK, BC-STRONG or solution of Erdős #64 yet. No disputed uniform slope or BC-dependent input.

[Controls](check_pass896.js), [receipt](check_pass896.txt) enumerate actual cyclic bands with fused/split hubs and real nonbridge template poles inserted into selected arm edges; all old-cycle projections and exact template charges are checked, along with unused-piece payment, padded annulus bounds and the side-interval obstruction. These are physical and finite-arithmetic controls, not a census of minimum graphs.
