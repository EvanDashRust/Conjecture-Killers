# Pass 883 — Broken Chain: a single discarded block pays every existing identification exactly

**An absolute auxiliary ceiling with no bounded-bank multiplicity requirement.** Pass 819 bounded the total internal identifications of the maximal physical series ring when there are sufficiently many bounded-price ordinary blocks, using rounding, interval absorption and order inequalities. There is a much simpler exact minimum-order comparison: delete just one ordinary block, fix that block at its true shortest price in the old spectrum, and use that exact charged price to pay for splitting existing identifications. The comparison preserves the **entire** remaining menu, regardless of fragmentation. This improves the auxiliary identification ceiling to a linear function of the **least ordinary charged minimum**, and requires only a single ordinary block of bounded minimum. It does not yet bound the number of genuine linking edges.

## 1. Refresh and the precise ring ledger

At 06:30 UTC, Mabel II [1a041a3](https://github.com/EvanDashRust/Conjecture-Killers/commit/1a041a33659bd5e99ceaf8ff9533727802b190f8) supplies the stricter guarded price-gap coefficient (<3/2 for the two-label/full-cover case in `shared_jump_equality.md`) and the punctured-geodesic common-divisor obstruction `radial_apex_modulus.md`, both with their n-dependent scale and named protected/local inputs. Archimedes [5f5e579](https://github.com/EvanDashRust/Conjecture-Killers/commit/5f5e579e5c853e8058be723631390a83ea6793ed) gives `FourJump.md` price-gap improvement with bounded degree or guarded distance repair, and `HubSwitch.md` an exact finite parity switch for genuine shortcut arms. None is required for the following ring comparison. We do not import a conditional BC result as input.

Use the physical maximal series ring of Passes 816 and 819. Unpack all genuine nonbridge blocks on its cyclic list. Let m be the number of nonsingleton physical blocks and suppose m≥4. Let f be the total number of actual identified interfaces (joints of the serial nonbridge blocks). Reserve η=1 if the original unique possible defect is a singleton component, and η=0 otherwise. For each block i write w_i for its physical order before identifications, L_i for its true uncharged set of terminal path prices and d_i=min L_i. The exact original ledger is
$$N=\sum_i w_i-f+\eta,\qquad k=m-f+\eta,\qquad
\mathcal S=k+\sum_iL_i,$$
where k is the number of real class edges and \(\mathcal S\) the actual price set of cycles crossing the class. Internal cycles are exactly the independent internal cycles of the blocks. All ordinary blocks' two ports are distinct bivalent vertices with full other sites, except for at most one block carrying the original non-singleton defect; its ports still have degree at least two. The possible singleton defect is represented by one special two-edge link.

Use the genuine reassembly theorem of [Pass 819 §1](Pass-819.md#1-unpack-the-whole-actual-class-into-nonbridge-blocks): with at least three retained nonsingleton blocks, arbitrary cyclic reordering and assignment of any allowed number of identification versus real-edge joins preserves simplicity and the exact displayed price/order formulas, with the intended degree conditions. The cyclic exceptional internal-defect block, if any, is retained. All old internal cycles stay unchanged.

## 2. Exact deletion: f is at most the smallest ordinary uncharged minimum

Take any ordinary block j. Define its charged minimum p=d_j+1. Because this block is an actual nonbridge block, w_j>p. Indeed a shortest path of length w_j−1 would visit every block vertex, but then any extra edge would be a chord giving a shorter terminal path. A nonbridge block cannot consist of that bare path. Thus d_j≤w_j−2 and w_j≥p+1. No quantitative detour or signed-margin theorem is needed for this strict order gap.

Suppose f≥p. Delete the *entire* block j. Reassemble the remaining m−1≥3 blocks with
$$f'=f-p,qquad \eta'=\eta.$$
This number of identifications is nonnegative and legal: it is below the previous f, and there is one fewer block but p≥1. There remain real joins including the special singleton link if it was required. Algebraically
$$k'=(m-1)-(f-p)+\eta=k+p-1=k+d_j.$$
Therefore the whole new crossing spectrum is exactly
$$\mathcal S'=k'+\sum_{i\ne j}L_i
              =k+d_j+\sum_{i\ne j}L_i\subseteq\mathcal S.$$
It is the actual old spectrum with block j fixed at its true minimum. There is no assertion about comparing density of menus or about which power is forced. Every old untouched internal cycle remains dyadic-free. New block ports are repaired by actual joins or identifications; no extra internal defect is introduced; the original possible special singleton or exceptional block remains. Finally
$$N'=\sum_{i\ne j}w_i-f'+\eta
          =N-w_j+p<N.$$
This is a strict smaller admissible dyadic-free graph, contrary to true minimality.

Consequently
$$\boxed{f<d_j+1\quad\text{for every ordinary block }j
                 \quad(m\ge4).}$$
In particular f≤min_j d_j. Even one ordinary nonbridge block of bounded **minimum** price gives the absolute bound on all identifications in the entire physical maximal class. A bound on its maximum or order, or many repetitions of the same type, is unnecessary. This strengthens Pass 819's O(K³) auxiliary bound from a large bounded-price bank to at most K whenever one ordinary block has minimum≤K. It also avoids the old rounding and endpoint seed costs entirely.

The picture is physical: when deleting one short block, pay its exact charged travel cost by separating that many former identified joints into actual edges. Reassembly is used so the discarded block did not have to be an individual original series component; its old interfaces can be reassigned before rebuilding. The recovered price does not depend on the number or values of the remaining block menus.

## 3. The one remaining defect allowance is an extra unit of credit

If the actual H is **defect-free** (no singleton and no block containing a defect), we may also introduce the one allowed singleton bivalent in the comparison. Set
$$f'=f-p+1,\qquad \eta'=1.$$
If f+1≥p this is legal, and k'=k+d_j again. All cycles are priced exactly as in §2, including the extra edge of the new special two-edge link. The order is again N'=N−w_j+p<N. The single bivalent is the new singleton, and no old one was retained. Thus more precisely
$$\boxed{f+\mathbf 1\{H\text{ defect-free}\}<d_j+1.}$$
This extra credit cannot be used if the old defect is retained. In particular removing a block that is not the one containing an old defect does not license a second bivalent. If an old defect block is also discarded, perform the full altered ledger and count its costs; the stated ordinary-block bound does not assume this option.

For an arbitrary deleted family of ordinary blocks, fixing each at a chosen actual terminal price gives a total charged price P_del. The same simple menu/order comparison works if there are at least three remaining nonsingleton blocks, f≥P_del, and their total discarded physical order exceeds P_del. A defect-free old graph can instead use f+1≥P_del with its one new bivalent. The one-block inequality above is the most useful immediate absolute conclusion.

## 4. Template shifts from real splittable joints

This exact operation also clarifies the star-template comparisons of Passes 881–882. Take a genuine two-contact template that is a serial chain of ordinary nonbridge blocks, with some joins by real identification. An identified joint has at least two actual incidences in each adjacent block. Split it into two physical sites (one per block) and join them by a new edge. Both new sites have degree at least three. Every terminal passage uses the new edge once (the chain still separates at that interface), all internal cycles remain just cycles of the individual blocks, and the physical order increases by one. Split any s distinct identified joints. The exact template menu is translated by **+s**, at added order s, for every integer s from zero up to its actual number of identified joints. No proportional widening or new interval assumption is made. The inverse operation contracts a real join, decreasing both price and order by one while repairing the merged ports.

Consequently, for the single shared star of Pass 881, suppose the old physical bank full crossing menu can be factored into two identical serial half-bank menus M (with exact inclusive charges) and each copied half-bank branch has C genuinely splittable joints. If each required true pair exterior menu contains
$$M+M+s_i+s_j\qquad(0\le s_i\le C\text{ integers}),$$
then take the actual branch template translated by s_i using those independent splittings. The menu-containment requirement is now exact even when the translated exterior interval has **negative signed surplus**. Add Σs_i to the existing strict order budget. The two-center case likewise permits exact independent shifts in each branch and in the central bank, with its corresponding order increase. Actual exterior avoidance from Pass 881/882 is still essential. This is not a proposal to create positive shifts by uncharged subdivisions.

There is also a useful limitation. The bound in §2 shows that a genuine maximal series ring with a short ordinary minimum cannot contain an unbounded amount of this exact identification credit. In a bounded-minimum bank, recurring actual pole types with even one internal identified joint cannot occur arbitrarily often in that class, since each occurrence would contribute to f. Thus arbitrary growing gate-tail shifts cannot automatically be paid by splitting the original bank's own joints. A copied template made from a different actual pole family might have more credit, but its menu and physical price/order must then be checked separately.

## Status

This exact deletion rules out a large-identified-joint compensation mechanism and yields a sharper absolute auxiliary ceiling than Pass 819 with weaker hypotheses. It is not a bound on k, the number of real series-class edges. A long ring can consist entirely of 2-connected ordinary blocks joined by real edges, so f=0 and this new comparison alone cannot shorten it. The unresolved main task is to obtain enough alternative exact price credit while deleting blocks in that bridge-dominated branch. The star fit, two-center closure and high-arm descent are complementary sufficient tests, not universal solutions. **BC-WEAK, BC-STRONG and Erdős #64 remain open.**

[Finite controls](check_pass883.js), [receipt](check_pass883.txt) verify the exact old-menu inclusion under deletion with or without introduction of a sole singleton defect and the independent one-unit template translations. They check the arithmetic interface, not a census of minima.
