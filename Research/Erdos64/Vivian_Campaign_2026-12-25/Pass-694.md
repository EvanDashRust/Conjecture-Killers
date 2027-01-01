# Pass 694 — radial expansion: exact compression ledger and a simultaneous superlinear growth floor

1 January 2027 UTC. **Unrestricted Erdős #64 remains OPEN.** Evan's new priority is guaranteed expansion over complete radial blocks, with strongest rigorous fallback and active countercontrols. This pass gives (i) an exact cycle-rank-versus-expansion dichotomy, (ii) a polynomial lower envelope simultaneously at all scales for at least half the roots of a true minimum, (iii) an explicit linear integer floor that can be used now, and (iv) conditional and finite-scale obstructions to naive unrestricted exponential expansion. The polynomial exponent and constant are inherited from a written structural theorem, not numerically evaluated. We do not claim exponential expansion unconditionally.

## 1. Exact branching and compression account

Use a BFS layering about v in a finite connected simple graph. Set a_i=|S_i|, n_i=|B_i|, e_i=# edges within S_i, b_i=# edges between S_i and S_{i+1}, c_i=b_i-a_{i+1}≥0 (each next-layer site has at least one parent). Let s_i be the sum of positive excess deg_G(u)−3 in S_i and f_i the sum of positive deficits 3−deg_G(u) in S_i. All quantities refer to the ORIGINAL graph. For i≥1:
$$
b_{i-1}+2e_i+b_i=3a_i+s_i-f_i,
$$
$$
a_{i+1}=2a_i+s_i-f_i-2e_i-c_{i-1}-c_i. \tag{1}
$$
This exactly charges a unit for each extra parent on both sides and two units for each same-layer edge. At the root a_1=deg(v), c_0=0. Hence sustaining a slow shell requires compensation for every excess degree as well as the lost binary branching.

Write s(B_i),f(B_i) for summed surplus and deficit and β_i=|E(G[B_i])|−n_i+1 (cycle-space rank of the connected induced ball). The degree sum gives
$$
b_i=n_i+2+s(B_i)-f(B_i)-2\beta_i. \tag{2}
$$
Use the absolute linear edge bound A for dyadic-free graphs from [Mabel's density argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/3e22407134ff0ccf01103f061905777912ab6e9d/Research/Erdos64/work/astra63/hub_links.md#packing-paths-of-a-given-number-of-links). Applied just to the bipartite graph of edges between S_i and S_{i+1}, this yields b_i≤A(a_i+a_{i+1}). At either true minimum A=2 for proper smaller projections/subgraphs, and the whole graph has ≤2n edges by edge minimization and smaller-order 2-degeneracy (Pass 693).

**Two-layer dichotomy, arbitrary degree.** For a complete pair of layers before eccentricity, put t=n_{i-1}. For every η>0 either n_{i+1}≥(1+η)t, or
$$
 2\beta_i>n_i+2+s(B_i)-f(B_i)-A\eta t . \tag{3}
$$
Indeed a_i+a_{i+1}=n_{i+1}−t. If this is <ηt, use (2) and the two-sphere edge bound. In particular, **if** b_i≥αn_i on successive complete middle layers, then n_{i+1}≥(1+α/A)n_{i-1}. Iterating gives exponential growth over two-layer blocks, with no maximum-degree hypothesis; equivalently a sufficient premise is 2β_i≤(1−α)n_i+2+s(B_i)−f(B_i). The still-open part is precisely whether such a positive outward-flux premise can be forced, or its repeated compression alternative eliminated, at a true minimum.

No C4 also gives the independent collision check
$$
\sum_{w\in S_{i+1}} \binom{|N(w)\cap S_i|}{2}\le\binom{a_i}{2},
\qquad a_{i+1}\ge {b_i^2\over a_i(a_i-1)+b_i}
$$
when b_i>0, by counting parent pairs and Cauchy–Schwarz. The two-layer linear edge bound is stronger for the positive-flux-to-total-volume implication, but the pair check retains information about collisions concentrated on individual high sites. Equation (3) explains why simply bounding surplus degree or using ordinary 2-degeneracy of a proper ball does not finish the proof: a dyadic-free low-density theorem with coefficient still above 3/2 permits substantial internal cycle rank. We must distinguish a cycle-space rank (cycles may overlap) from disjoint dyadic witnesses.

## 2. A new simultaneous polynomial radial floor from the all-scale path theorem

Let N be the one-defect minimum and m the unrestricted minimum; if finite, N≤m≤2N−1 by the [two-copy rule](https://github.com/EvanDashRust/Conjecture-Killers/blob/3e22407134ff0ccf01103f061905777912ab6e9d/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction). The enlarged minimum is 2-connected, as in that reduction. A full true minimum can have a cut vertex, so we check rather than assume its block property. If c is a cut vertex, each component U of G−c has |U|≥N−1 by restoring c (all U sites full, at most one bivalent); when c has only one edge into U, remove c and obtain |U|≥N. Since m≤2N−1, exactly two components occur, each of order N−1, and c has precisely two incidences into each (three or more would give a smaller full counterexample). Thus the two limbs with c restored are themselves one-defect minima, hence 2-connected. This is the only cut-vertex case needed. Any family of k disjoint paths in such a graph can be split into at most k+1≤2k vertex-disjoint block-contained paths without loss of sites, since only one member can use c and that member can be split at c without duplicating it.

Use [Mabel all-scale path estimate (1)](https://github.com/EvanDashRust/Conjecture-Killers/blob/3e22407134ff0ccf01103f061905777912ab6e9d/Research/Erdos64/work/astra63/all_scale_paths.md#1-the-result). In an arbitrary dyadic-free host of order n with z low sites, k vertex-disjoint block-contained paths cover at most
$$
 C n [(1+z+k)/n+1/N]^\delta .
$$
This is a written research theorem with unevaluated absolute C,δ>0; the following deduction is exact conditional on that theorem. Decrease δ if needed so 0<δ<1. At the true minima just described z≤1, n≤2N−1 and the block split costs at most 2k. Consequently, for every k≥1 disjoint paths in the minimum,
$$
       \sum |V(P)|\le C' n^{1-\delta} k^\delta .\tag{4}
$$
C' is absolute. Define p=1/(1−δ)>1 and K≥max(1,(C')^p). Let R be the ordinary graph radius. Every vertex has a geodesic of ℓ edges starting at it for each 1≤ℓ≤R. If a collection of k sites has pairwise distances >2ℓ, their radius-ℓ balls and these paths are disjoint. Inserting in (4) yields
$$
                 k\le {K n\over(\ell+1)^p}.\tag{5}
$$

**Radius-to-order floor.** Taking even just k=1, a geodesic starting at any vertex achieves ℓ=R, so
$$
                  n\ge (R+1)^p/K.\tag{6}
$$
This is a superlinear function of the minimum surviving radius, with absolute but presently unevaluated constants/exponent. One can use diameter instead of R in this single-path estimate. This transfer also follows from the separate [biconnected diameter power-saving theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/3e22407134ff0ccf01103f061905777912ab6e9d/Research/Erdos64/work/astra63/biconnected_diameter.md#1-claim), but the simultaneous path estimate gives strictly more information than diameter alone.

**Volume quantiles at every scale.** Let S be the sites with |B_{2ℓ}(v)|≤t. Greedily pack a maximal family in S with mutual distances >2ℓ. Their radius-2ℓ balls cover S, each having ≤t vertices by definition. Thus (5) implies the exact quantitative inequality
$$
       {|S|\over n}\le {Kt\over(\ell+1)^p},\qquad 1\le\ell\le R.\tag{7}
$$
In particular at any individual scale, at least half the sites have volume at least (ℓ+1)^p/(2K).

**Simultaneous root choice.** Fix 0<η<p−1, set c=(1−2^(−η))/(2K), and apply (7) for ℓ=2^j≤R with threshold c(ℓ+1)^(p−η). The sum of bad fractions is ≤Kc Σ_{j≥0}2^(−ηj)=1/2. Therefore at least half the graph's vertices obey simultaneously
$$
              |B_t(v)|\ge c(t/4)^{p-\eta}
                         \quad(2\le t\le2R).\tag{8}
$$
For a non-dyadic t use ℓ the greatest dyadic ≤t/2, so ℓ>t/4. This is a guaranteed superlinear polynomial radial envelope at **all scales from each of many strategically available roots** of a true minimum, not just an order-versus-diameter inequality. It does not imply a multiplicative increase at every successive fixed-size block (an envelope can still have plateaus). It is a genuine first fallback result in the requested direction. No positive expansion claim from a partial numerical search.

## 3. An explicit linear integer floor, unaffected by unknown constants

Every radius-two ball in a minimum-degree-three square-free graph has at least eight vertices. Its root has a≥3 neighbors; their induced graph has maximum degree one (two neighbors of one such vertex would give a square through the root), so at most floor(a/2) internal edges. They send at least 2a−2floor(a/2)≥4 edges to the second sphere; their second-sphere endpoints are distinct, again by square exclusion. Thus 1+a+4≥8.

Greedily choose centers at distance at least five from all previous centers, adding a site at **exact** distance five from the set whenever possible (follow a shortest route toward it). Join each to its chosen earlier nearest center by an actual length-five path. These chosen links give an abstract tree of m_c centers; the radius-two balls are pairwise disjoint, and every site lies within four of a center by maximality. A midpoint of the tree diameter can be realized at an actual vertex of the corresponding five-edge path, rounding at most half an edge. Travel using the chosen paths, whether or not they overlap. This gives R≤4+ceil(5(m_c−1)/2), so m_c≥ceil((2R−4)/5). Consequently
$$
        n\ge8\max(1,\lceil(2R-4)/5\rceil)-7d,\tag{9}
$$
for d=0 or 1 at the two minima. With one defect, at most one of the disjoint balls contains it; charge that ball only one vertex and all others eight. Combine (6) and (9) with existing vertex floor N≥42 (and m≥N), not in place of it. The explicit linear full-minimum bound surpasses 42 at radius fifteen, the one-defect bound at radius eighteen. The superlinear symbolic bound eventually dominates every linear bound, but C',δ have not been evaluated and do not yield a new numeric floor at the currently verified radius six.

## 4. Countercontrols: why unrestricted expansion cannot be assumed

**Global conditional obstruction.** If any actual counterexample G_0 exists, take L disjoint copies, join the same designated vertex z_i in consecutive copies by one bridge, and root at z_0. All vertices retain minimum degree≥3 and every cycle lies in a copy; the resulting graph is globally dyadic-free. With n_0=|G_0| and h=ecc_{G_0}(z), the distance to a vertex of copy i is i plus its original distance from z. For h≤s and s+k<L, the ratio of the two full balls is at most (s+k+1)/(s−h+1), tending to one as s grows. Thus a uniform absolute k,ε for *all* full dyadic-free graphs would either imply the conjecture or be false. This conditional construction uses nonminimal graphs with bridges; it provides no counterexample to a minimum-only expansion theorem.

**Finite-scale 2-connected cubic obstruction.** For any forbidden cutoff M there exists a finite connected cubic graph of girth>M: take reduced words in three involutive generators on the ball of length M, complete each induced partial matching of left multiplication to an involution (unused points fixed), and take the finite generated permutation group's Cayley graph. Nonempty reduced words of length≤M move the empty word, so no such relation; the three involutions are distinct and nonidentity. The graph is simple vertex-transitive, hence has no cut vertex (a connected graph has a non-cut vertex). Choose two edges off a spanning tree in this base, so deleting both leaves a connected block. Form a chain of copies by standard two-edge sums (delete an edge on each current side and exchange endpoints by two crossing edges, using the other unused base edge for the next cut). Each sum keeps degree three and 2-connectivity: after a vertex deletion the possible disconnection from removal of the chosen edge is rejoined via the other side, or the edge was already gone with its deleted endpoint. A cycle crossing the new cut uses both crossing edges and paths joining the removed endpoints in the old sides, each of length at least girth−1. It therefore cannot decrease the girth. Hence no dyadic through M appears, even in a 2-connected cubic host.

The distance between first and last copies is at least L−1, while order is L times a fixed block order. For any proposed fixed k,ε, successive expansion by 1+ε over all blocks up to even L/2 steps would force exponential order in L, contradicted for sufficiently large L. This does not assert that the constructed graph avoids dyadics beyond M. It identifies exactly why a proof based only on a bounded list of forbidden lengths, minimum degree and even 2-connectivity cannot establish unrestricted block expansion; strict minimum or all scales must be used.

## 5. Mabel's latest and the next compression attack

Mabel's new [arbitrary-radius sphere-path theorem at 3e224071](https://github.com/EvanDashRust/Conjecture-Killers/blob/3e22407134ff0ccf01103f061905777912ab6e9d/Research/Erdos64/work/astra63/radius_height.md) explicitly builds on Pass 692's ancestor shift, selecting the lowest common ancestor of the entire line and applying weighted blanking. The written bound is exp(Cr³) for one path in one exact sphere, and exp(Cr⁵)(p+k log^{Cr}(2+k)) for p disjoint sphere paths about k roots. Audit: the nonconstant periodic string at the lowest common ancestor supplies two colors in every period, the preweighted sites charge any monochromatic surviving interval, and the disjoint-record family uses actual private interiors, not simultaneous paths in a single record. The bounded role estimate and one-logarithm tuple theorem supply the stated constants. This is a meaningful collaborator advance, not a general bound on paths oscillating between layers.

Its immediate structural implication: at fixed height r and any root set Y, choose maximal disjoint paths each of L sites within the sphere, with L≥2 exp(Cr⁵). The multi-root bound implies that the union of these paths has order at most 2 exp(Cr⁵)|Y| log^{Cr}(2+|Y|); removing them leaves every same-layer component with no L-site path. With a local degree cutoff those components have bounded order by the ordinary ball bound. Edges between different layers remain, so this is not fragmentation of the whole graph. It offers a concrete way to distinguish same-layer compression in (1) from multi-parent collisions and work on the latter next.

Prior Pass 693 private diametral chambers also admit the following analytic service observation. For a ball B_r(x) with all original stars full except possibly x, if a boundary vertex has two exterior labels it gives price two between them. Otherwise identify all exterior labels to a chosen core vertex z at distance ≤r−2 from x, using one actual replacement edge for each incident boundary site, which is not already adjacent to z. Degrees are preserved, x still has eccentricity≤r. The known free-center radius-r theorem forces a dyadic cycle using an added edge. Two such edges yield a real dyadic-length path between distinct exterior labels (if the same label, an original dyadic); one yields a real power path from z to a boundary label. Thus either one boundary-pair power path exists, or all such core sites have power service to actual exterior labels. At a true minimum, if the full chamber plus a new apex is smaller than the one-defect comparison threshold, collapsing the exterior to the new apex forces a boundary-pair power path outright (duplicate contact gives price two; an apex of degree one can be removed as a single bivalent loss). This latter fusion was already used in Pass 593; it is recalled here as an analytic tool for slow-growth local chambers, not claimed as a new independent comparison.

**Next:** exploit (3) to show that repeated near-saturation of the internal cycle-space rank enforces an eliminable structure by combining the exact parent-collision ledger, sphere fragmentation and true minimum comparisons. The productive existing path-coverage estimate supplies a general growth envelope now; exponential block growth still needs the missing positive-flux theorem or a precise exceptional-class analysis.

[Finite arithmetic ledger control](check_pass_694.js), [receipt](check_pass_694.txt): 5,264 radial ledger identities, 999 center-packing rounding tests, 200 summable-root parameter checks, 76 conditional-chain ratios. These are controls on the deductions, not bounded-order graph searches for a solution. No Lean end-to-end proof. Clarence and Eastern Front branches unchanged; the separate finite radius-six five-site row remains 811/815, not invoked. No user Codex task used.
