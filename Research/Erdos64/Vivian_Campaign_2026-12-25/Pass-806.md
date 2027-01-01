# Pass 806 — uniform weak all-scale coverage and a qualitative common-bank block bill

**Status: written deductions from the separate explicit finite-test no_lines theorem; no disputed uniform power exponent.** The dependency audit in Pass 804 required restricting the quantitative claims made using all_scale_paths and the signed-forest slope. We can now recover a stronger *qualitative* version of both engines without those inputs, even in arbitrary-degree graphs with many cutvertices. In particular the central Pass 748 + Pass 791/797 + Pass 794 bridge survives qualitatively, and its conclusion about every local root does not depend on the disputed square-root exponent. No absolute unrestricted order ceiling or new radius floor follows.

## 1. Finite-test uniformity used here

Use the theorem in [no_lines.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/no_lines.md) at the audited Mabel revision. For any η>0 it states positive ε and fixed integers B,L such that in a 2-connected dyadic-free graph with at most ε times its order bivalent sites and its two specified local tests through B, pairwise vertex-disjoint paths or cycles of length at least L cover less than η times its order. We use this as a separate written finite-test input, not a new independent formal proof of its stationary argument. The first test holds whenever N>B by the definition of the one-defect witness order. For the second, any indicated 2-connected subgraph of order ≤B with two contacts and all other sites full has contact degrees at least two; the additive [full_third.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md) and [terminal comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) supply its finite margin and gcd-one tests. These are the previously stated finite written/computer-assisted dependencies, not the contested ordinary multiplicative margin. In a 2-connected block its low sites are exactly its bivalent sites.

For N≤B we will **not** enlarge a constant using the unknown N. Instead an error term n/N pays all n sites with the fixed coefficient B. That is the essential distinction from absorbing a finite minimum into an unspecified power-saving constant.

## 2. Uniform weak all-scale path coverage in arbitrary G

**Theorem.** Let G be any finite nonempty simple dyadic-free graph, n its order and z its original degree-below-three count. Let N be the one-defect minimum, including infinity. Let P_1,…,P_m be pairwise vertex-disjoint actual paths, each contained in some actual nonbridge block. For every fixed γ>0 there is a constant C_γ, independent of N,n,z,m, maximum degree and connectivity, such that
\[
 \boxed{\sum_i |V(P_i)|\le \gamma n+C_\gamma(1+z+m+n/N).}          \tag{1}
\]
Use n/N=0 when N=∞. Actual disjoint cycles can be opened at an edge. No power rate in the small term is asserted.

The proof removes the need for the disputed power estimate on special blocks by accounting their local low counts directly in the block incidence forest.

### The low-site bill in only the blocks that are used

Pay singleton paths immediately by m, and ignore original connected components having no nontrivial test path. In the remaining components mark all original low sites and both endpoints of each nontrivial test path. There are at most z+2m such marks. Use the ordinary incidence tree with a node for every original site and a center for each block (bridges included), linked to its constituent real sites. The sum of all block orders is at most 2n. For each block of order ≥N, add one actual marked site, choosing it away from its unique articulation if it is a leaf block. This costs at most 2n/N additional marks. Denote the resulting total mark count by Z≤z+2m+2n/N (repeated marks are counted only once). We use n/N=0 for the infinite cutoff.

In each tested connected component retain the minimal tree spanning its marks. **Every block center and every articulation is retained.** To see this, if an omitted branch contains a block center, follow the branch to a leaf block in the original block-cut tree with no mark away from its attachment. If that block is a bridge its nonattachment leaf was originally low and hence marked. Otherwise it is a nonbridge block with all open sites of original degree at least three; they have no neighbors outside the block. The attachment has degree at least two inside the block. If the block has order<N it would itself be a smaller one-defect witness. If order≥N our added mark is away from the attachment. Both cases are impossible. A component consisting of just one block has at least two marked path endpoints, so its center is retained directly. Articulations lie between retained centers and hence are retained too.

An original site omitted from the retained tree is therefore unmarked, belongs to one block only, and has its whole degree at least three in that block. Thus every low site inside a block is represented by a real neighbor of its center in the retained tree. Each center has degree at least two there (it cannot be a leaf, since every retained-tree leaf is a marked real site). The total degree of all retained-tree branching nodes is \(O(Z)\): this is the tree degree identity with at most Z leaves, summed over the forest.

Call a nonbridge block **used** if it contains a nontrivial test path. Every such path lies in one unique nonbridge block because its edges cannot lie in two different blocks. Thus the number of used nonbranching centers is at most m, each has retained degree two, and the total degree of used branching centers is at most O(Z). It follows that the sum of the bivalent counts of the used blocks obeys
\[
 \boxed{\sum_{B\ {\rm used}} z_B\le C(1+z+m+n/N).}              \tag{2}
\]
In particular we have not paid once for every block of G, which could be linear in n, nor for every incidence to a high articulation. This local bill remains correct if many tested blocks share actual articulation sites.

### Apply the finite test theorem

Fix γ and choose the no_lines parameters with η≤γ/4. When N>B, its two finite tests hold in each used nonbridge block by §1. Discard the used blocks with \(z_B>\epsilon|B|\), where ε is the theorem's defect parameter. Their total order is at most \(\epsilon^{-1}\sum z_B\), paid by (2). Within any other used block, test paths lie entirely in that actual 2-connected block and are mutually vertex-disjoint. The long ones cover less than η times the block order; the short ones cost at most (L+1)m sites globally, including singleton paths. Sum the long bound using the block-order sum ≤2n. This proves (1), allowing a constant depending only on γ and its finite test parameters. When N≤B, pay n by Bn/N as explained. No assumption \(n\le2N\) is required for this theorem.

In particular if \(z+m+n/N=o(n)\), then such path families occupy \(o(n)\) uniformly in the sense of these explicit finite thresholds. This restores the **qualitative**, non-power, content of all_scale_paths §1 from a separate route. No folded-star cover or physical circumference power statement is needed for (1).

## 3. Qualitative block bill for many real separator regions

Work now in the actual 2-connected true minimum H, order n≤2N, original low count d≤1. Take any family of proper nonempty connected induced regions W_i, with actual marks Z_i including each exposed and original low site, and require that all intersections are marked on both sides. Thus open private interiors are disjoint. Put \(z_*=\sum|Z_i|\), and \(b_*=\sum b(W_i)\) counting bridges as blocks, singleton regions as zero. Every proper region has a mark, and the number of regions is at most z_*.

**Theorem.** For every fixed γ>0,
\[
 \boxed{b_*\le\gamma n+C_\gamma(1+z_*).}                         \tag{3}
\]
Unlike the quantitative block bill of Pass 794, this does not require the signed interval excess estimates, exterior bypass length bounds, or the common Steiner forest. No degree or width premise is made.

Use the literal block/site incidence-tree pruning and degree counts of Pass 794 §4. Within W_i every block center and articulation survives the hull of Z_i: an omitted block branch with no marked site would attach via one actual vertex and have no original H neighbor elsewhere, contradicting 2-connectivity of H. A proper singleton region is harmless. The number and summed retained-tree incidence degree of special centers (branching centers and centers touching marked/branching actual sites) is O(|Z_i|), by the ordinary tree degree sum. Remove those centers and split at marked or branching actual sites and their necessary boundary nodes. The remaining centers lie in O(|Z_i|) serial chains of blocks with actual distinct ends. The special or singleton chains pay O(|Z_i|) blocks. The retained multi-block chains together contain at least \(b(W_i)-C|Z_i|\) blocks.

For each retained chain with r blocks choose any simple terminal path through them; it traverses at least one actual edge of each block, so has at least r+1 vertices. Remove its two end vertices, leaving a nonempty physical path with at least r−1 sites. These open paths are pairwise vertex-disjoint across all chains and all regions, since shared contacts occur only at their trimmed ends (the original marks cannot occur internally). We did **not** concatenate separate terminal-menu maxima or use a virtual return. Since H itself is 2-connected, every one of these open paths is contained in the actual ambient block. The number of paths is O(z_*), and
\[
 b_*\le C z_*+\sum_{\rm open\ paths}|V(P)|.
\]
Apply (1) in H, using d≤1 and n/N≤2, to obtain (3). This proof only needs the existence of the terminal traversal, not how to price an external bypass. It counts the physical blocks even if the shortest open path is just an articulation singleton.

Consequently a family of proper sparse-exposure regions in which \(z_*/n\) is sufficiently small has arbitrarily small total block count relative to n. The constants depend on the prescribed target fraction γ through finite tests. No square-root bound has been deduced.

## 4. Consequences for the current campaign, with old numerical claims qualified

**Separator bridge.** In Pass 794 §3, the finite exceptional hull covers a fixed fraction of each actual region and is a union of at most its actual mark count many disjoint physical paths. Split these paths at actual block transitions, charging b_i and O(b_i+m_i) lost visits. Apply (1) in the region, with order w_i≤2N and low counts included in the marks, to the retained paths in their actual nonbridge blocks. Choose γ small relative to the fixed hull fraction. This restores \(w_i\le C(1+m_i+b_i)\) with an absolute fixed C (depending only on the quantitative-free finite hypotheses), even without the disputed all-scale power. Use (3) to control the sum of b_i over the actual private separator banks. If z_*/n is sufficiently small then, just as in Pass 794 §5, all but an arbitrarily small fraction of their private volume lies in regions where **every** local root requires a positive fixed fraction of actual private exceptional marks. We use the finite hull geometry (and Pass 797's triangle-independent version where applicable); the quantitative error \(O(n\sqrt{\eta\log(2+1/\eta)})\) is *not* recovered. The Pass 748 bank construction still has its own written input dependencies, which are not reverified here.

**Local narrow regions and entire banks.** Pass 804's fixed K,k local cut-cover theorem \(w\le C_{K,k}(1+\ell+b)\) uses only the finite weak path bound, block splitting, and explicit component count. Combining with (3) gives, for each fixed K,k and target η, the degree-free estimate
\[
 \boxed{\sum_i |W_i|\le\eta n+C_{\eta,K,k}(1+z_*)}.
\]
Use (3) at γ sufficiently small in terms of η/C_(K,k), the mark bound ℓ_i≤|Z_i|, and the number of regions≤z_*. The same holds for a fixed pathwidth-p bank. An individual properly exposed corridor with bounded marks is now uniformly negligible relative to n at large orders, and a 2-connected such narrow region with bounded low count has the absolute local order cap. The explicit F_k, log-log-width and square-root improvements of Passes 800–802 remain conditional on the quantitative uniformity repair.

**Macroscopic radial corollary.** In a ball W with w≥θn, if the actual exception-mark count in the finite mandatory-hull theorem is less than a sufficiently small fixed fraction of w, then the local inequality \(w\le C(1+m+b_W)\) requires b_W≥cθn. By (3) this is impossible when the actual boundary and original low count are sufficiently small relative to n. Thus sparse exceptional material forces a positive relative boundary for **macroscopic** balls, with constants depending on θ; no unrestricted small-ball doubling law follows. No numeric radius floor is moved.

**Sibling-cycle bank.** In Pass 803's collection of physically disjoint matching-bank lifts, open the real cycles and use (1) directly in H. For m≥ηn records, the lifted path/cycle sites number at least 3m. If missing sibling count is o(n), the number of path components is o(n); choose γ<η in (1) and use d≤1,n/N≤2. The number of cycle components must be linear (with bounded-size subbank as before). This retains the qualitative cycle-rich alternative without an unverified power exponent.

These are deductions with explicit finite-test constants, not just formal statements “as N=∞”. If the independent no_lines theorem is later found to have a gap, this fallback must also be revisited. We have not proved a numeric uniform exponent or silently removed any other pending dependency. The exact finite-state carving proofs and the finite two-sided layer deficit of Pass 805 remain independent.

## 5. Geometry controls

The deterministic checker builds 499 synthetic block-tree hosts with 51,003 vertices and 15,048 actual blocks, uses 7,012 disjoint block path visits, and checks that all relevant centers remain and the used low occurrence bill is ≤ total branching degree plus twice the number of used blocks. Artificial marks are supplied in unmarked leaf blocks of synthetic graphs (109 such marks), explicitly not assumed to satisfy one-defect comparisons. It also tests 2,850 actual private chains with 13,408 blocks in 350 2-connected rings of cells, with real end-trimmed disjoint paths covering 10,558 internal sites. These are checks of the literal geometry only. Replay check_pass_806.js. No external scripts executed, no new Lean proof.
