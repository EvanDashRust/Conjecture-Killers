# Pass 524 — Wide physical turn windows from near-return banks

30 December 2026 UTC. This joins the near-return arithmetic of [Pass 523](Pass-523.md#3-two-step-as-well-as-unit-near-returns-finite-phase-confinement) to Mabel's [variable turn](https://github.com/EvanDashRust/Conjecture-Killers/blob/7980e995514f5097e698eb61a73390ab089d8b99/Research/Erdos64/work/astra63/turn_models.md) and [mixed rows](https://github.com/EvanDashRust/Conjecture-Killers/blob/950d2341da7b7906cd5253a0217cb396cc18aa2e/Research/Erdos64/work/astra63/mixed_four_rows.md) descents. Many local switches on an old physical cycle provide a **common interval of true turn prices** between distinct ports in a suitably selected sector, without needing a fixed incidence toll. This turns near-rich parents into genuinely wide cells. The resulting density obstruction is formulated at the actual seam price, not at an artificial logical price. No unrestricted ceiling is claimed.

## 1. Hypotheses on actual near switches

Let the finite simple dyadic-free graph G have order at most the one-defect minimum N. Let X be protected sites including the deficiencies, and W a maximum-cardinality packing of physical cycles of length at least \(L\ge4\) in \(G-X\), with maximum total perimeter among such packings. We use the unrestricted upper-length packing, so the [parent-rank test](Pass-520.md#4-vanishing-density-for-independently-tipped-far-switches) is licensed for exchanges avoiding every other parent and X.

On a selected parent C of length n, take a bank of actual near-return switches as in Pass 523. Each switch connects two distinct rim tips, with private open supports avoiding X, all packing parents except its own tips, and the other switches. Its shorter rim arc has length \(d_i<L\). The shorter arcs of the selected switches are pairwise vertex-disjoint. The two true replacement lengths on it are \(p_i,p_i+\delta_i\), with \(\delta_i=1\) or 2. Maximum total packing perimeter implies \(p_i+\delta_i\le d_i\), by joining the replacement to the longer parent arc. Thus
\[
                b_i=d_i-p_i,\quad \delta_i\le b_i<L,
                \quad\text{shortening menu }\{0,b_i-\delta_i,b_i\}.
\]
All replacements are real, independent options. The maximum shortening budget is \(T_C=\sum_i b_i\le n\). We call this bank rich in near returns if \(T_C\ge\rho n\), for some \(0<\rho\le1\). This is a hypothesis about actual disjoint supports, not a claim of universal supply from a large packing.

## 2. Common wide turn window on any one small sector

Take \(r\) near-rich parents, of comparable lengths
\[
            P\le n_C\le (1+\rho/16)P,\qquad
                      P\ge 128(L^2+L+1)/\rho.                 \tag{1}
\]
Here P is a real reference length, taken integral if convenient. Partition each circle into consecutive vertex sectors of at most
\[
                              w=\lfloor\rho P/16\rfloor
\]
sites, using a fixed seam to order the circle. There are at most \(40/\rho\) sectors per parent.

For one chosen sector I, discard all near switches whose short arcs meet any site of I. The total lost shortening is at most \(w+2L\): the short arcs are disjoint, have length below L, and those touching I lie in the arc obtained by adding at most L edges at both ends. Each actual shortening \(b_i\) is at most its own arc length. Therefore the exterior-sector bank has total shortening
\[
                         T'\ge\rho n_C-w-2L .                 \tag{2}
\]
By (1) it contains at least \(2L\) switches, since each contributes less than L. Every short arc of this retained bank is disjoint from I, and its alternative support avoids **all** parent sites except its own endpoints. It is harmless if an original return edge was discarded at this stage; it is not used in the new cell.

Put \(a_0=L^2+L\), an even integer. The [near-return reserve](Pass-523.md#3-two-step-as-well-as-unit-near-returns-finite-phase-confinement) gives one of two genuine simultaneous shortening supplies:

* If any retained menu has an odd shortening, every integer in \([a_0,T'-L]\) is available. This includes the case of at least L unit switches. The interval sits within the proven one- or two-step reserve range.
* Otherwise all retained steps and reductions are even, and every even integer of \([a_0,T'-L]\) is available.

Condition (1) makes these intervals nonempty and wide. In the second case keep only contacts of one coordinate parity in I. They can be assigned by numbering its sites consecutively, even on an odd-length parent; we use only the path coordinate in I.

Let x,y be **distinct** contacts in I with the required parity in the second case. Use the complementary long arc of the parent to the subpath of I between x and y. Its true length is \(n_C-d\), with \(1\le d\le w\). It contains every retained short arc of the exterior-sector bank. Any independent choice of those shortenings gives an actual simple x,y path: replacing the disjoint arcs cannot repeat a rim or an open support vertex. All contacts in I hence have a common turn menu containing
\[
               J=\big[\lceil(1-3\rho/4)P\rceil,\
                         \lfloor(1-\rho/4)P\rfloor\big].       \tag{3}
\]
In the first case this means all integers in J; in the even-only case it means all integers of J of parity \(n_C\bmod2\), since d is even.

To verify (3), the realized lower endpoint is at most
\[
 n_C-d-T'+L\le (1-\rho)n_C+w+3L
              \le (1-7\rho/8)P+3L < (1-3\rho/4)P.
\]
The realized upper endpoint is at least
\[
                      n_C-w-a_0\ge (1-\rho/16)P-a_0
                                           > (1-\rho/4)P.
\]
The deliberate margins in (1) cover integer rounding. In the even case interpret the endpoints with the appropriate parity. This proves a common actual price window of width about \(\rho P/2\), for **every pair of the retained distinct tips**, irrespective of their relative order in the sector.

Define the new cell to consist of its whole parent circle and the retained private switch supports. Different such cells are physically disjoint when the original selected switch banks are disjoint. This is a concrete supply of wide turn cells **conditional only on a rich disjoint near-return bank**, not a new assumption that a parent cycle itself offered all intermediate path lengths.

## 3. Uniformly compensated seams: an exact lift

Suppose a further private bank of connector paths joins distinct parents of the above size band. Its tips are distinct over the bank. Each open connector interior avoids every original packing parent, X and the *entire supports of the near-return switches of every selected parent*. This last exclusion matters: avoiding the old rims alone would not guarantee separation of the new wide cells. One sufficient setting is one switch per clean exterior component, with the near and far subbanks using disjoint components. There can also be interval menus for a seam, provided all selected realizations meet the same support conditions.

Write \(J=[j_-,j_+]\) as in (3). For a fixed dyadic \(D\ge4\), call a seam calibrated when it has a genuine price s satisfying
\[
                             D-s\in[j_-+2,j_+-2].              \tag{4}
\]
Choose one such actual path per calibrated seam. This choice is made independently for each seam, not replaced by a fictitious edge of length D. We only use one dyadic calibration at a time.

After sectors and contact parities are chosen, form a **simple** quotient of selected cells and retained seams. Each fixed seam has a parity. Mark each cell by \(n_C\bmod2\), even when it has a full integer turn window. Subdivide the seam family into four edge types, according to the parity of s and the exclusive-or of the two cell marks. In any one type, **every quotient dyadic cycle lifts to a physical cycle of length \(Dk\)** for quotient length \(k=2^j\ge4\).

Indeed the target sum of turn prices is \(\sum_e(D-s_e)\). By (4) it lies strictly inside the sum of the common turn windows at the visited cells, even after rounding each even-only window to its parity (each extreme moves by at most one). If any cell in the circuit has a full integer interval, the sum is a full integer interval: its width is at least one, so translates by step-two intervals overlap, and ordinary interval addition causes no holes. If all visited cells are even-only, the sum is a step-two interval. When the chosen edge type connects equal marks, those marks are constant on the circuit, so their sum is even. When it connects opposite marks, precisely \(k/2\) cells have odd mark; this is even because k is divisible by four. The seam parity is also common, so the target sum is even. It therefore belongs to the actual attainable step-two interval. Every cell is visited once; summing seam and turn choices gives a **simple physical cycle**, not a walk that may reuse a switch arc.

The smaller simple quotient must consequently be 2-degenerate, by the one-defect order comparison. We do not assert exclusion of parallel pairs at opposite parity with k=2 by this argument; the quotient is made simple below by the physical packing rank test instead. This is why the four-edge minimum in the dyadic-cycle definition matters.

### Quantitative calibrated-edge bound, independent of host order

Let \(m_D\) be the number of seams calibrated to the same D before sector selection. Thin by circular separation L, at factor at most \(4L-3\), as in [Pass 520 §4](Pass-520.md#4-vanishing-density-for-independently-tipped-far-switches); every seam here joins **different** parents, so no same-edge near-return issue arises. In the original parent-plus-seam subgraph every physical cycle has length at least L. Maximum cardinality of the unrestricted packing therefore bounds the multiplicity between any two parents by 31, by the physical subcubic rank estimate. Keep just one per pair to make the quotient simple. This argument uses the original rim cycles and seam paths, so the new cell turn choices are not needed for the rank estimate.

Choose one sector independently and uniformly per parent, and one of its two coordinate parities uniformly (even if the resulting outside-switch bank will have full integer turn intervals; it does no harm to filter all cells). A given edge survives both ends with probability at least \((\rho/80)^2\). There is a choice retaining at least that fraction. Finally retain the largest of the four edge types in §3. Its simple quotient is 2-degenerate, with at most \(2r\) edges. Consequently
\[
                      m_D\le C L\rho^{-2}r .                 \tag{5}
\]
All constants are absolute. The price and topology of the remaining parents (even very large ones) do not enter. The only density requirement is the source of near-rich cells and a bank of seam paths independent of the cell material.

If the chosen seam prices are bounded above by F, only \(O(\log_2(2(F+P)))\) powers D can satisfy (4). The number of edges having any available price at most F in any of these dyadic-calibration windows is thus at most
\[
              C L\rho^{-2}r\log_2(2(F+P)).                   \tag{6}
\]
For each D use an independently chosen witness per edge and the same support hypothesis; counting the union only overestimates. Equations (5)–(6) are a new joint restriction on *near-rich* parents and far independent routes. They identify an actual spectral obstruction: a sufficiently dense seam bank on such parents must predominantly avoid the explicit price windows \(D-J\) (with the two-unit margins), rather than merely fail a fixed incidence-price fit.

## 4. Interval-valued row certification (complement to Mabel's row models)

There is also a useful direct extension of [mixed four rows](https://github.com/EvanDashRust/Conjecture-Killers/blob/950d2341da7b7906cd5253a0217cb396cc18aa2e/Research/Erdos64/work/astra63/mixed_four_rows.md). It lets one use local path pricing for whole leads, not only fixed lead lengths, and count some failed row-pair comparisons rather than abandon an entire candidate family.

Take physically disjoint cells and disjoint subcubic tree rows off the cells, with row degree plus its ordinary lead-incidence count at a site at most three. The cells have at least three candidate incidences each; actual tips may repeat when the turn between coincident tips is the empty route. Every lead i is private outside its named cell and row contact and offers all physical prices in an integer interval \([\ell_i,u_i]\), with the same endpoints. The length interval may be a singleton. Different leads have disjoint interiors for **all** retained choices, including when outer contacts coincide. A direct edge between two cell tips can be treated as a formal row with one fixed connector price. There is no hidden connector sharing at a cell beyond the two actual tips used on a single quotient cycle.

For cell incidence pair i,j let \([a_{ij},b_{ij}]\) be a genuine integer turn interval. For a pair on a row let \(d_{ij}\) be its true tree distance between contacts; the connector prices then include the interval
\[
                    [\ell_i+\ell_j+d_{ij},u_i+u_j+d_{ij}].
\]
For a formal direct row take its actual fixed price as both endpoints. Fix a power \(D\ge4\) and real incidence weights \(x_i,y_i\). Require
\[
 \begin{array}{ll}
 a_{ij}\le x_i+x_j,\quad b_{ij}\ge y_i+y_j & \text{at cells},\\[2pt]
 x_i+x_j+\ell_i+\ell_j+d_{ij}\le D,\quad
 y_i+y_j+u_i+u_j+d_{ij}\ge D & \text{at certified row pairs}.
 \end{array}                                                    \tag{7}
\]
For example, if all selected cell pairs have a route of length at most U and all row distances are at most V, and every ordinary lead offers a common interval \([a,b]\), take \(x_i=U/2,y_i=0\). A sufficient condition (when no formal rows require a different check) is \(2a+U+V\le D\le2b\). No incidence weight need be an actual length.

Select an even subset at every row. In a tree use each edge exactly when one of its two sides has an odd number of selected lead incidences. Counting the selected leads, every used site has even degree at most three and hence degree two. The result is a collection of vertex-disjoint row connectors, with zero tree distance allowed at a shared contact, as in Mabel's parity pairing. If each paired incidence is certified, every simple quotient circuit lifts to exactly D times its number of edges: sum the lower and upper inequalities in (7) over its visited cells and actual row paths, then add the independent physical integer intervals. Multiple visits to one row use disjoint paths, so the result is simple. Loops and parallel pairs are impossible because they would lift to D or 2D respectively. This is a genuine extension to interval-valued leads, even when the row has other admissible pairings that need not be used.

**Sparse failed row comparisons.** Let f be the number of unordered row-incidence pairs for which certification in (7) is unavailable. Retain all cell inequalities. The even-row binary space has dimension \(e-r_0\) (e incidences, \(r_0\) nonempty rows including formal rows). For each uncertified pair impose a factor \(1+z_i z_j\) on selection bits, conservatively forbidding both being chosen at once, even if they might have been paired differently. At every cell other than one free cell, impose Mabel's factor \(1+\sum z_i+\sum_{i<j}z_i z_j\). At any nonzero-degree chosen cell that factor permits only degree at least three. Row factors ensure that every actual pairing chosen by tree parity is among the certified ones. If the number \(k\) of cells is strictly below N and
\[
                             e-r_0>2k-2+2f,                 \tag{8}
\]
the product over the even-row space has degree smaller than its dimension. Its binary sum is zero, and its zero input has value one, hence another selection has value one. Its physically certified quotient is simple and nonempty (a lone selected cell would have a forbidden loop); after omitting inactive cells and pruning a possible single leaf at the free cell, the rest has at most one bivalent. This contradicts N. Thus in a dyadic-free host satisfying the physical support and size hypotheses,
\[
                             e-r_0\le2k-2+2f .               \tag{9}
\]
A row-specific polynomial of smaller degree can replace the pair factors, whenever its support consists only of even selections whose actual connector pairings are certified, and its value at zero is one. In particular for a three-incidence row with at least one certified pair but not all pairs, one may keep zero and that pair (a linear condition on its two free bits) instead of paying each individual failure. This is an explicit robustness bound for incomplete local price certificates; it is not a claim that arbitrary bad pairs are physically usable. It complements the common-turn construction of §§2–3 and the actual interval menus available from local pricing. No guarantee is made on the dimensions or price-compatible lead supply in an unrestricted counterexample.

## 5. Status and current integration

Mabel's new [six-type elimination](https://github.com/EvanDashRust/Conjecture-Killers/blob/c8ff47b523e3f839248fa04646f9813f1e51c90c/Research/Erdos64/work/astra63/six_types.md) specifically closes the two single-exception mixed-menu cases left in Pass 523, for assemblies of the six nonisolated-triangle overlap types with at most two missing ports. It exploits Hall/matching choices and explicit physical detours across double seams, and supplies a smaller defect-bounded comparison. This is a broad conditional exclusion, not a theorem that isolated triangles or uncovered structures cannot occur. Mabel also classifies [fixed turn tables of a single cycle](https://github.com/EvanDashRust/Conjecture-Killers/blob/c8ff47b523e3f839248fa04646f9813f1e51c90c/Research/Erdos64/work/astra63/cycle_cell.md): at most four distinct ports for an additive fixed-toll representation, with a particular antipodal geometry for four. Our wide cells instead use cycle-dependent turns and additional true switch supports; they do not assert that long raw cycles have such fixed additive prices.

The principal new link is that a near-rich bank actually yields **one common wide physical turn interval for many candidate tips**, even if all its switches have step two. The parity filtering is needed in that case and is not silently ignored. Combined with calibrated seams it forces an exact dyadic when the cell graph is dense enough, or imposes the explicit price holes (6). The additional row test permits interval leads and a bounded number of local certification failures. The remaining problem is to obtain the near-rich/compatible seam combination or a different exhaustive supply theorem from global short-parent access. No absolute ceiling, counterexample, or unrestricted Lean closure is claimed.
