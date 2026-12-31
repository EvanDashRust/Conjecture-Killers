# The order and short-packing costs grow faster than the quadratic payment

31 December 2026 UTC. This is an asymptotic sharpening of [the arbitrary-degree volume estimate](adjacent_volume.md) and [Vivian 625](https://github.com/EvanDashRust/Conjecture-Killers/blob/a8653177/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-625.md). It records the long physical paths **inside** the high-degree costs and uses the path-packing exclusion on one actual block. The cutoff for short members may be enlarged by a fixed amount depending on L.

## 1. Statement

Let G be the through core for an arbitrary pair of distinct connected sites of a finite simple dyadic-free graph of order strictly below N. Let p be their maximum price, j the number of adjacent starts in their entire menu, z the number of low sites of the original graph, \(J=1+j+z\). Suppose \(J=o(p)\). Then a single nonbridge block B of G has a packing of \(O(p)\) vertex-disjoint paths **simultaneously covering**
\[
                              \Omega(p^2/J)                    \tag{1}
\]
physical sites, and may be required to have \(\Omega(p)\) paths of length at least \(c p/J\). Consequently
\[
                       |G|\ge |B|=\omega(p^2/J).               \tag{2}
\]

For fixed \(L\ge4\) take any maximum-cardinality packing of cycles of length at least L in G, avoiding all sites of G of degree below three and the two prescribed ends. In fact one may protect any \(O(p^2/J)\) sites. For a sufficiently large fixed \(R_L\), there are
\[
                            \omega_L(p^2/J)                    \tag{3}
\]
members of this same packing of lengths in \([L,R_L]\) wholly inside B. This concerns each optimum separately, without a bound on how many large cycles any one vertex meets. The constants and the little-order rates have not been evaluated.

## 2. Local long paths at one common end

Use exactly [the common-end movement](adjacent_volume.md#2-a-single-damaged-common-end-estimate) with maximum t, count minus one f, and h marked sites outside the open chosen slot. Put \(a=1+f+h\). Whenever \(t/a\) is sufficiently large there are at least \(c_1t\) vertex-disjoint paths of length at least \(c_1 t/a\) in the parent **away from the open slot**, with absolute \(c_1>0\). One can avoid the two contacts of the slot as well as the two contacts of the parent, and keep the paths strictly in the open parts of other components or other slots.

To check this, take \(T=\lfloor\epsilon t/a\rfloor\) with a sufficiently small fixed \(\epsilon>0\) in the active-foot argument. In the blocking count replace "records with at least T internal sites" by "records with a proper passage of length greater than T". This is legitimate since every use of small order there was just to bound the length of a chosen proper passage. Thus when counting **only the active records with every passage of length at most T**, their distinct feet cost \(O(T(f+1))\). A chord costs the same way. If the total active feet are above a sufficiently small fixed fraction of t, choose \(\epsilon\) sufficiently small that a linear number still remain on the other records. The ordinary tree bound gives a linear number of different such records. Take a long proper passage in each, omitting its two contacts. These remaining paths are disjoint off the measured terminal path. The constants can absorb the two removed edges.

Otherwise the exact through graph has few enough marks including the active feet to use [narrow service](narrow_decorations.md#1-the-statement), since \(h=o(t)\) is only needed there up to a small fixed fraction. This gives a linear number of different arms, each of maximum at least a fixed fraction of t. Take one attaining path in each and drop both ends. These private interiors avoid the measured path and the common site. Removing any paths meeting one of the four specified contacts loses only a bounded number. This proves the assertion.

## 3. Keeping the witnesses simultaneously

Choose B as the first nonbridge block with a unit pair used at the [start of the descent](damaged_adjacent.md#4-a-final-maximizing-traversal). Such a block exists since otherwise \(p=O(J)\). By (4) there the initial series cost is \(O(J)\), so B contains a terminal passage of length \(p-O(J)\).

On the remaining descent keep the common-end movement at each paying rigid step, meaning one with \(f_i+h_i>0\) in the step notation of [the summation](adjacent_volume.md#4-summing-the-costs-without-a-depth-loss). Include at most one further common-end movement in the last body. If a unit slot on its held maximizing route is used for the count, take its movement if the marks meet. If unit slots all miss the held traversal and all are incident to a marker end, take the one giving the **largest** outside maximum. No terminal charge is needed in the other cases, since the last-body contributions at disjoint marks or without any unit slot cost \(O(J)\) by the degree-independent cases of that proof.

Write \(t_i,a_i\) for the local parameters of §2 on this list. Then
\[
           \sum a_i=O(J),\qquad
           c_2 p\le\sum t_i\le 2p .                             \tag{4}
\]
Indeed for paying steps the movement count minus one is at most the excess cardinality of the whole advance, and their h counts are disjoint losses. The count of paying steps and their total flank costs are \(O(J)\). The same upper bound for the last additional \(a_i\) follows from its fixed unit pair and the original low count. The terminal body costs \(O(J+t_i)\) in that case by [the access to all held positions](adjacent_volume.md#3-the-last-body-with-arbitrary-terminal-degrees). All singleton and direct steps together cost \(O(J)\) by §4 of that proof. Thus (4) follows by summing the actual maximizing drops, noting that the one extra \(t_i\) is at most the last body's maximum.

Retain only the terms with \(t_i/a_i\ge\delta p/J\) for a sufficiently small fixed \(\delta>0\). Equation (4) still leaves \(\Omega(p)\) in their summed t values. Apply §2 at each retained term and keep a fixed linear count there. The supports at earlier steps avoid the open child and its contacts, while the later tests are entirely inside that child. All the resulting paths are therefore disjoint **in B**. This proves (1). We do not plan to join them in a particular order.

The number of sites of degree below three inside B is at most \(z+2\). Indeed only its two chain contacts can have lost further incidences inside the core. Use [chain density](chain_density.md#the-limit-must-be-a-chain) on B, with no cutvertices. If \(|B|=O(p^2/J)\) on a subsequence then the path coverage in (1) has positive density and the number of paths and low sites are both \(o(p^2/J)\). This contradicts the path-packing exclusion. It proves (2).

## 4. One prescribed global optimum

For a fixed lower endpoint L let A be the finite, unevaluated coefficient in [effective band packing](effective_band_test.md#1-statement). We have \(|B|<N\le N_3\) with exactly the first-order license needed there. Forbid the protected sites and both chain contacts in B. These are \(o(|B|)\) by (2). A maximal disjoint packing of \([L,A]\) cycles avoiding them has at least \(|B|/(2A^2)\) members eventually, by adding the forbidden sites to the union of the packed cycles to hit the band.

Every physical cycle of G lies wholly in one of its blocks. A cycle outside B can touch B only at its chain contacts. Replace the members wholly in B by the preceding disjoint list. Optimality shows that at least \(|B|/(2A^2)\) original members lie in B. At most \(|B|/(4A^2)\) can have length greater than \(4A^2\). This proves (3), with \(R_L\) at least \(4A^2\). The argument still holds with a loss of \(o(|B|)\) in cardinality from a global optimum, and with any protected set of size \(o(|B|)\).

The choice of B came from the descent before the packing was chosen. A large physical path bank can still be paid by a very large physical block. These statements give no upper bound on the total volume. [Finite checks](check_inside_block_pressure.py) and [receipt](check_inside_block_pressure.txt) cover the threshold allocation and restriction of optima at articulation sites.
