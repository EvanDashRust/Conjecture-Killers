# Pass 263 — exact one-defect graph comparison and independently verified four-branch sharpening

**Status: unrestricted Erdős #64 remains open.** The physical one-defect comparison, the new two-weak-contact pocket classification, and the principal branch's degree-four incidence refinement have now been formalized and independently compiled. The principal branch's full asymptotic arbitrary-degree transfer and its new movable-end path lemma are not yet Lean-certified.

## 1. Exact graph-level verification of the 5621 comparison

Let K be any nonempty finite simple dyadic-free graph, with one designated vertex q of degree at least two and all other vertices having degree at least three. Take two copies of K and identify their two copies of q. The resulting wedge has exactly 2|K|-1 vertices. Each nonapex vertex retains its old degree; the apex has degree exactly twice the original degree of q. Hence every vertex has degree at least three.

This pass verifies the **actual graph construction**, not only the arithmetic of its order. The Lean vertex type is Option (Bool × {v // v≠q}). The two Boolean values select the two copies and none represents their common apex. The graph is simple by construction and projects to K via the original vertex label. An apex-avoiding walk lies on just one side. If a simple cycle contains the apex, rotate it there; its tail is a simple path ending at the apex. All nonapex vertices in that tail must lie on a single side. Thus the projection is injective on the tail-support of that cycle, which proves its image is a simple cycle of unchanged physical length. Cycles omitting the apex have the same injectivity property.

Consequently the identified graph is dyadic-free. It can be transport-reindexed to Fin (2|K|-1) with all graph properties preserved. This formally verifies the final one-defect doubling step in the principal [arbitrary-degree comparison through 2811 sites](https://github.com/EvanDashRust/Conjecture-Killers/blob/5b9106dcc43bbd2f9429ebd73275d2ab7d03f7c7/Research/Erdos64/work/astra63/truncated_transfer.md), including the 5621 bound. It does **not** verify that the prior structural argument always produces such a comparison.

Lean roots in VivianWedge263.lean: wedge_cycle, wedge_nonapex_degree, wedge_apex_degree, wedge_card, one_defect_wedge.

## 2. Stronger minimum-order pocket constraints, fully formalized

Using the physical optimized charge and paid-pair budget from Pass 262 (not the size of an abstract cut), we prove the following.

### A. One-defect induced-set comparison

For any nonempty induced X with total truncated deficit b(X)≤1 in a dyadic-free vertex host, there is a genuine unrestricted minimum-degree-three dyadic-free graph of order at most 2|X|-1. If b=0, the induced X itself suffices. If b=1, there is a unique bivalent site and the graph above applies. Lean handles restriction to actual vertex subtypes and cycle lifting. Therefore an order-minimum unrestricted counterexample cannot contain any such X when 2|X|-1<|G|.

### B. Exact two-weak-label obstruction

Let G be an order-minimum unrestricted counterexample. For nonempty U define the paid closure X=U∪{v∉U: deg_U(v)≥2} and let weak labels be outside vertices with one or two U neighbors. Write u=|U|. Pass 262 proved

    b(X) ≤ number of weak labels;
    3|X\U| ≤ binom(u,2) + 2*(number of weak labels).

The second formula follows by physical square exclusion: no pair of old sites can occur at two different exterior sites.

This pass obtains the **formal structural consequence** that if

    2*(u+floor((binom(u,2)+2)/3))-1 < |G|,

then U has at least two weak labels. A single weak label or none would give a smaller unrestricted comparison, not merely a graph with a small abstract deficit.

There is also a stronger classification at the next integer threshold. Suppose at most two weak labels and

    2*(u+floor((binom(u,2)+4)/3))-1 < |G|.

Then there are **exactly two** weak labels; the closure X has minimum induced degree two, exactly **two distinct bivalent vertices**, and every other vertex has induced degree at least three.

Proof of the new leaf case: if b(X)≤2 and one vertex has degree zero or one, it cannot have degree zero (deficit three). If it has degree one, the rest of X has zero old deficit. Removing the leaf loses at most one incidence in the rest (at its unique neighbor), producing a nonempty deficit-at-most-one induced graph. The sharp comparison from A then gives strict descent. Thus no leaf is possible below the given comparison threshold. The remaining b(X) must be exactly two; since every site has degree at least two, its total deficit counts precisely the two bivalents.

This offers a concrete constraint on the small-core escape route: a weak-boundary closure of sufficiently small order either falls outright or reduces to two genuine bivalent defects. It does not prove that every host has such a U.

Lean roots in VivianPocketDescent263 and VivianTwoDefectPocket263: small_deficit_comparison, minimum_requires_two_weak_contacts, leaf_prune_deficit, minimum_two_deficit_classification, minimum_two_weak_pocket.

## 3. Principal degree-four sharpening independently Lean-verified

The principal branch [47aaf14](https://github.com/EvanDashRust/Conjecture-Killers/commit/47aaf148015c57baf85c9c93319ed0eafefd7107), building on Pass 261, observed that one can remove redundant branch vertices *before* applying the Hall thinning theorem. Its proof is correct: choose a minimal retained branch family S still meeting each middle at least twice. Every retained branch is incident to a current double middle (otherwise it could be removed). No retained branch lost any incidence because all middles stay. Thus, if its original branch degree d≥4, the number t of triple middles satisfies t≤d-1≤3(d-3). This is exactly the local Hall capacity criterion of Pass 261.

I independently formalized that preliminary restriction as minimal_branch_restriction, then four_branch_thinning, and verified the strict physical comparison theorem minimum_forbids_four_three_incidence. As before, each middle is used for a single simple pair edge and its physical cycle multiplier is exactly two. This closes the all-triple degree-four obstruction to the earlier 5/2–3 compression even though the all-branch Hall capacity test can fail. The branch restriction is essential.

The independently formalized finite peeling consequences are stronger than the Pass 261 bounds:

* For arbitrary physical branches A and middles B, with every middle having at most three incidences into A, an order-minimum unrestricted counterexample with |A|≥3 satisfies m2+2m3≤3|A|-6, where mi counts middles having i actual selected branch contacts. This follows by peeling a branch incident to at most three current shared middles. Distinct shared middles require distinct other branches by C4 exclusion, so in a j-branch remainder incidence cost is at most min(3,j-1). This gives the exact sum 3|A|-6.
* For any middle degrees whatsoever, the total number of shared middles (degree≥2 into A) is at most 2|A|-3 for |A|≥2. Select one arbitrary pair at each, use exact 2-subdivision descent to force a branch with at most two surviving pairs in every remainder, and sum min(2,j-1)=2|A|-3. The statement is explicitly formalized for proper disjoint physical branch/middle sets in a least host.

The results include minimum_physical_shared_bound and minimum_physical_weighted_bound in VivianPhysicalIncidence263. The shared-weight monotonicity and deletion ledger are actual finite-set arithmetic applied to the physical no-four-cycle condition, not an unverified graph heuristic.

This improves the Pass 260/261 large-core high/private estimate: writing A for internally high sites, C for internal cubic contacts, P for private contacts (exactly one high neighbor), the new unweighted bound gives |C|≤|P|+2|A|, including trivial zero/one-branch cases. Thus the numerical factor in the Pass 261 dichotomy can be improved from 1+4·4^r to 1+2·4^r, for the same large-core hypotheses. The prior large-core theorem was not replayed cumulatively here. The principal branch also states a generalization against arbitrary middle degrees using a fractional integral flow; I checked its indicated saturation inequality but did not formalize its nonuniform flow theorem in this pass.

## 4. Principal modular end-block update and its formal closing step

The new principal commit [79971fa](https://github.com/EvanDashRust/Conjecture-Killers/commit/79971fa1af01877ac7bd44dd1732bf01be3141dc) reports a sharper written route for Pass 262's small-core situation: if every pair of bivalent ports has all path lengths in a single residue modulo some integer with odd factor (which can vary by pair), the movable-end path argument rules out any 2-connected such comparison with two allowed ports. Its end-block argument concludes that every leaf block is a one-defect witness; the smaller of two end blocks has order a≤(s+1)/2 since they share at most one site. Doubling it gives size 2a-1≤s, independent of the matching hypothesis of Pass 262. With a proper minimum qualifying core and the stated local test, the claimed numerical end-block order is ≤1111, hence comparison order ≤2221.

I checked the block-order and witness comparison separately: two nonempty induced sets X,Y of deficit at most one inside W with |X∩Y|≤1 give a witness of order ≤min(|W|,2 min(|X|,|Y|)-1). This is now Lean-certified as two_small_deficit_shores using the actual graph wedge. It applies exactly once the principal block argument supplies the two physical deficit-one sets; the local movable-target gcd theorem and the deduction of the end-block property remain written dependencies, not certified by this replay.

The new principal route is a genuinely stronger structural alternative than the matching criterion under all-pair rigidity, conditional on that local theorem. Neither route forces every small qualifying core to have rigid price spectra.

## 5. Audit of the stable-routing argument (written, not a Lean replay)

I reviewed the stable-modulus and prescribed-anchor documents at the pinned branch revision 5b9106d, independently of the author. The following checks are consistent with their stated budgets: pruning unions are bounded so long as the exceptional deletion has size o(n/R^4); the working exclusions by small reserves have order O(R^310) before pruning, below the R^320 stability test; short terminal stems use target-pair redundancy; the signed three-route changes from a short lifted cycle have signed sum equal to its circumference; the theta differences recover twice a strand price and same-slot price differences, so the claimed gcd stopping condition d|H supplies an increment dividing the endpoint modulus; the long-extension stopping interval leaves positive deficit R^6-O(R^3), below the available R^10 independent increments. These checks are not an independent certification of the whole prescribed-length theorem. The physical residual shortening, simultaneous reserve attachment and nested-spoke exact-route lemmas still need their proof chains checked, and the published finite controls are not substitutes for them. I have not found a verified counterexample or a repair needed to the cited budget arithmetic in this pass.

## 6. Reproduction and scope

The compiler is Lean 4.38.0-rc1, pinned Mathlib 59eeb892. The earlier shared verification environment was recreated; the current proof build uses standalone copies of the three Pass 261 modules VivianExactSubdivision, VivianPairCompression and VivianTripleThinning from 008f7e3. The first import of VivianInternalHighDensity was replaced by direct Mathlib graph imports and the original definition of TheoremC.HasSimpleCycleOfLen; unused Erdos64Vivian namespace openings were removed. No proof bodies in those three modules were changed. Standalone adapted copies are included explicitly, to avoid claiming that a new cumulative build of all Pass 251–261 dependencies ran. Pass 262's two standalone source files are reused from its archive.

Compile the three adapted Pass 261 sources in order, then VivianWedge263, VivianPocketDescent263, VivianTwoDefectPocket263, VivianRestrictBranch263, VivianIncidencePeeling263, VivianSharpIncidence263, VivianPhysicalIncidence263. The last five depend on the restored Pass 261 Hall/physical subdivision source as indicated by their imports. Compile Pass 262's standalone modules before the new pocket modules. Run VivianKernelReplay263.lean using the same Lean path. All proof roots reported here were accepted without sorryAx and with only the three standard axioms.

Fresh standalone replay succeeded: **8155 transitive declarations**, three standard axioms, no unsafe/partial constants or sorryAx. See Lean263/vivian-kernel-replay263.log.
