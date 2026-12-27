# Restricting the actual labels to ordered closed windows

This uses the growing hypotheses of [uniform gap ears](uniform_gap_ears.md), the [matched rectangle](matched_rectangle.md) construction with an outside crossing and the rank conclusion of [rectangle rank](rectangle_rank.md). Orient both rails from their outer to their inner corners, so that the gap forbids a decrease of the **total** price of the two disjoint through paths in either matching. Choose the longer rail as A and the other as J, writing \(d=|A|\) in minimum physical prices. All lengths used on P count physical edges, and intervals are taken at logical sites.

Use the notation b for the atom exponent and \(\lambda=\chi(\min(\delta,\Xi(b/3)))\) for the rank calculation. One set of fixed choices is
\[
 \begin{split}
 \mu&=\min(\delta,b/3,3\lambda/8),\qquad
 \nu=\min(10^{-10},\mu/10),\quad \tau=\nu/10^6,\\
 \zeta&=\min(\tau,\Xi(100\tau)),\quad
 \chi_*=\chi(\min(\delta,\zeta)),\quad
 0<a<\min(\tau,\chi_*/4).
 \end{split}
\]
Choose the rectangle parameter \(\alpha\) last with \(\alpha<a/100\), meeting all earlier restrictions as well. All exponents on the right are independent of that last choice. Thus \(d\gtrsim B^{1-a/100}\). Set
\[
        k=\lfloor B^a\rfloor,\quad h=d/k,\quad
        \Delta=\lceil B^{1-1000\tau}\rceil,\quad Q=B^{1-\nu}.
\]

## Initial single-rail section

Use the graph \(F_0\) just before the final addition of the between-rail witness in [matched rectangle](matched_rectangle.md). Its damage bound already holds, it contains both rails and it is a subgraph of the original graph cleaned in W with P protected. The last assertion need not hold for every vertex of the subsequently added ear. The rank bound in the connected graph F also bounds the linkage in \(F_0\). If desired \(F_0\) can be disconnected here.


Separate A from J in \(F_0\) by a vertex cut C allowing endpoint deletions. It has size \(O(B^{1-3\lambda/8})\). Keep the components off C meeting surviving A, then restore \(C-J\) including induced edges and keep the component of A. Let the remaining sites \(Y=C\cap J\) be actual exterior labels, keeping their full logical incidences to the retained section whenever present in \(F_0\). Mark all restored sites and surviving old damage. The resulting graph \(F_A\) meets P exactly in A, and
\[
                       u+|Y|=O(B^{1-\mu}).
\]
Indeed every unmarked site outside C in the kept components retains all original H incidences, including the allowed incidences to Y. No other site of J could have remained. The same restoration convention includes consecutive A sites of C. A is geodesic for the minimum-price metric in \(F_A\), since any shorter route substitutes into P and would save less than g. Any system of independent substitutions on A also extends to P, so its total physical price is at most B by the original outside return.

## Disjoint sections and occupancy

Apply the physical-metric disjoint-cell argument in [logical gap sections](logical_gap_sections.md) to \(F_A\), using **W with all of P protected** as the original graph in the private-component tests.

* Every off-P vertex of \(F_A\) has its original fan to P in W. For a ladder between two separated subintervals of A the rest of P consists of at most three connected portions. These include J. Every such portion meets at most one distinct private component in W off the two tested rails. Thus no factor depending on the number of sites of J occurs. A short crossing in any isolated private component avoiding the rest of P saves a positive amount less than g by the spacing. The P edges and rung jumps are small enough by the nonbridge estimate of the physical-gap proof.
* The local approach bound for a new singleton or an interval in A applies in \(F_A\) by the geodesic property and the actual old Y, with the same \(u+|Y|\) bound. The physical path cap needed is the substitution bound. All logical paths have polynomial length by the original cleaning bound. For simultaneous exterior shortening, J is a single connected exterior subgraph covering Y.


Consequently there are k disjoint sections \(F_i\) intersecting P exactly in the successive A intervals \(I_i\) of physical length \((1+o(1))h\), separated by gaps of \((1+o(1))\Delta\). The total number of marks is \(O(B^{1-900\tau})\), and all other H incidences are retained counting the original labels Y only. All section edges in the cuts and restorations carry complete real slots.

Each cell has more than \(B^{1-500\tau}\) approaches from different \(I_i\) sites to Y with interiors in the section off its spine, disjoint apart from possible equal targets. Otherwise cut to the neighbors of Y, restoring the cut with induced edges but omitting label incidences. The remaining component of \(I_i\) retains its minimum physical distance \((1+o(1))h\) and has damage \(O(B^{1-500\tau})\). Its genuine outside return uses both remaining P tails, the original outside return and only edges off the section. Apply [logical arbitrary return](logical_arbitrary_return.md) at \(100\tau\), then [dyadic sweep](dyadic_sweep.md) to the shortest logical route. Its total maximum is at most \(B^{1-\chi_*}=o(h)\), a contradiction. The ambient graph is X throughout. Neither a short return in the terminal-price graph nor new geodesicity after restoring a label is being assumed.

Apply simultaneous shortening in \(F_A\) to the union of the approaches over cells. Equation (3) in [logical gap sections](logical_gap_sections.md) loses
\[
                  O((B^{6\nu}+B^{1-\mu+\nu})\log(2B))
\]
arms. Discard also surviving shortened arms that visit any section mark before their last label edge, at most the total mark bill by simultaneous disjointness. A remaining arm starting in \(I_i\) cannot leave \(F_i\) until it reaches Y, by the star condition. The discard total is \(o(B^{1-500\tau})\). Thus every cell has a short arm to J, where short means total maximum price at most Q.


## All short targets and the extra cut

For each cell take the leftmost and rightmost actual J targets \(\ell_i,r_i\) among **all** short approaches within that cell. These choices can be separate. Define \(D_i=[\ell_i,r_i]\) on J, including endpoints. Then
\[
                   r_i\le\ell_{i+1}.
\]
Otherwise use those two short approaches as crossed rungs. They are disjoint including contacts because the cells are disjoint and the two labels are different. They yield a saving at least \((1+o(1))\Delta-2Q>0\) by switching the two tails. This contradicts minimality of the total through price. The arms are in F and the unchanged J realization is available. Equivalently insert the changed pair in the original P.

In each section take a maximum packing of approaches from its spine to \(Y-D_i\), again disjoint except at targets. Combine the packings in \(F_A\). The same simultaneous bound applies, preserving the starts and prescribed targets. Every surviving short approach that misses all section marks before its label edge must stay within its own section until that edge. This contradicts the definition of the two extrema. Hence the **sum** of the packing numbers is
\[
   O((B^{6\nu}+B^{1-\mu+\nu})\log(2B)+B^{1-900\tau})
                                =O(B^{1-900\tau}).
\]
No per-cell union of target sets was counted here.

Separate each \(I_i\) from the sites in its section adjacent to \(Y-D_i\). Menger gives the preceding total order by trimming to last spine contacts and appending the actual label incidences. Keep components off the cut meeting the surviving spine, restore the cut with induced edges, mark all restored sites and retain the component of the entire spine. Drop the forbidden label incidences. All unmarked remaining sites have their full stars counting only \(Y\cap D_i\). If desired, restore the two extreme short arms to their labels in each cell. Mark all restored arm sites other than the final labels. The total additional cost is \(O(kQ)=o(B^{1-900\tau})\). Arms in one cell may overlap as alternatives. They need never be used simultaneously.


## Compatibility

For a positive-width \(D_i\) use an actual through pair on \(I_i,D_i\) and the retained section, with one terminal at each indicated end. For a singleton \(D_i=\{y\}\), use only a simple \(I_i\) traversal avoiding y and a trivial point at y on J. Through choices concatenate in either matching. When two consecutive positive windows have a common endpoint, one path enters it and one leaves it, so it is an ordinary joining site. Collapse chains of trivial J steps at a repeated label before gluing. No two sections can meet away from J and the interiors of the positive J windows are disjoint.

Take two guard cells, one earlier and one later, and one actual short approach in each. For any intermediate cells concatenate choices on the A and J segments between the guard contacts, straight elsewhere. The intervening J windows lie inside the guard-target segment, even if one or both end labels agree with a window boundary. At unequal guard targets the two concatenated paths with the guard approaches make one simple cycle in either matching. At equal guard targets all intermediate J steps are trivial at the same point, giving one A path closed by the two guards. No positive-window choice uses this exceptional interpretation.

For a fixed segment with unequal guard targets the sum of prices of **both** paths plus both guard prices is a single physical cycle length and hence at most B. Each chosen option can use its full actual slot prices only when compatible with the other member of the same pair. One cannot replace either member by an unrestricted maximum that revisits the other. In particular the guards themselves are excluded from the varying cells.
