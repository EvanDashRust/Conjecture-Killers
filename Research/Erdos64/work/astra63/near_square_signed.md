# Signed distances at every fixed order exponent above a square root

31 December 2026 UTC. A written proof subject to the cited mathematical inputs. The ingredients are the [strong matching at one apex](strong_apex_matching.md), [changing one end of a traversal](apex_end_banks.md) and [joining grids at different locations](apex_grid_join.md). At an interior location we never ask for the changing end and the ordinary passage together. We use successful folds only in local comparisons and restore the separate true labels in the final projections.

## 1. Result

Use the [aggregate setting](aggregated_signed_distances.md#1-result). In a finite simple dyadic-free graph of order \(n\le2N\) delete h sites Y, with N the least one-defect order, allowing infinity. Take m different components of the remainder with one pair of distinct connected sites per component. Count z sites of degree below three in these components **before** deletion. Let \(d_i\) be their actual distances after deletion and \(E_i\) their signed excesses, the largest \(b-2a\) of a consecutive integer interval in the true terminal prices. For each fixed \(0<\epsilon<1/2\) we claim
\[
    \sum_i(c d_i-E_i)_+
           \ll_\epsilon z+n^{1/2+\epsilon}(1+h+m)^{1/2-\epsilon} .
                                                                    \tag{1}
\]
Here \(c>0\) is absolute. There is no upper degree restriction, and the actual labels can have many incidences to many tested components.

It suffices to prove this for \(0<\epsilon<1/10\). Indeed \(1+h+m\le n+1\), and reducing the exponent \(\epsilon\) gives the other estimates. Put
\[
   r=1+h+m,\qquad X=n/r,\qquad D=\sum_i d_i .
\]
Prove first that under
\[
                      z+r X^{1/2+\epsilon}=o(D)                  \tag{2}
\]
we have \(\sum_i E_i\ge\gamma D\) eventually, with \(\gamma>0\) absolute. Then restricting to positive losses at \(c<\gamma\) proves (1) by contradiction, since \(E_i\ge-d_i\) and the error bound in (1) is monotone in the number of components.

## 2. The good bins

Under (2) we have \(X\to\infty\). Put
\[
              H=\lceil X^{1/2-\epsilon/2}\rceil,\quad
              L=\log_2(4+H),\quad \eta=\epsilon/20,\quad
              M=\lfloor H^\epsilon\rfloor .
\]
In particular
\[
              nH^\eta=o(DH),\qquad r M L^{1000}=o(D/H).
                                                                    \tag{3}
\]
Use the separate geodesics and their disjoint bins of H consecutive distance levels from [the aggregate calculation §2](aggregated_signed_distances.md#2-geodesic-bins). The full bins account for \(D-o(D)\) geodesic edges. Charge the prior low sites, the boundary levels and the two ends per bin. Averaging the shifts costs \(O(z+n/H)=o(D)\) marks, including terminals. Restore incidences to Y off each bin by folding the external ends to one temporary vertex. Orders sum to \(O(n)\) counting one temporary vertex per bin. Require the order V of each retained bin, including this vertex, to satisfy
\[
                  V\le (H-1)^{2-\eta},\qquad V<N .
\]
This loses \(o(D/H)\) bins by (3) and \(n\le2N\). If there are no external contacts we may include one isolated dummy vertex in that individual test. Require also \(o(H)\) marks with a uniform tolerance tending slowly to zero.

Discard failed folds. As in [the same calculation](aggregated_signed_distances.md#2-geodesic-bins) they give power paths between distinct sites of Y, including two for a duplicate. Open parts are disjoint, and prices at most \(H^2+1\) cost \(O(hL)=o(D/H)\) such bins. Indeed at each common power the projected graph is simple by doubling and dyadic-free by lifting. Its order \(h=o(n)\) is below N, so it has at most \(2h\) edges.

Use only good bins that survived. In each let A be its terminal spectrum avoiding its folded vertex, \(a=H-1\) the minimum, b its maximum and \(g=\gcd(A-A)\). The [spread and gcd proof of apex tiles §3](apex_tiles.md#3-width-modulus-and-a-compatible-station-in-a-good-bin) gives
\[
                    b-a\ge c_0 b,\qquad 1\le g<2000              \tag{4}
\]
with \(c_0>0\) absolute. These facts need only \(V=o(H^2)\), the minimum \(H-1\), and \(o(H)\) marks. Call the bin sparse when \(|3A-A|-1\le b^{1-\eta}\). In every sparse bin apply [the end-access result](apex_end_banks.md#1-data-and-conclusions), since all its hypotheses hold in this successful fold and \(V\le b^{2-\eta}\). The common logarithm L may be used there since \(H\le V\le H^2\). There is an actual label wherever an end access was found, since all edges to the temporary vertex are authentic incidences. The count is asymptotic, and all uses are uniform by (3)–(4) and the uniform mark tolerance.

## 3. Sparse bins yield real openings

Suppose a positive fraction of the \(D/H\) bins are sparse. For each fix the two end accesses of [the end-access result](apex_end_banks.md#1-data-and-conclusions) and its orientation. Keep a direction accounting for at least half, reading the geodesics in reverse if necessary. This means the additional increments use the approach from the left on these selected geodesics. A single bin may use a nonmaximal reference traversal to locate its station.

Take a largest class with the following common data.

* Use \(B\le b<2B\) for one dyadic B, the same dyadic S of the end-access result, and the same g.
* Take one value \(2p\bmod g\) for the station power p. It occurs at arbitrarily high powers since \(2^{\nu_2(g)}\mid 2p\).

There are \(O(L^2)\) classes in all. Hence this class has at least \(D/(H L^3)\) starts eventually. On each individual geodesic group the full bins in blocks of M consecutive bins, including unselected bins. The loss at the partial ends is at most \(mM\), negligible by (3). Thus at least a constant times \(D/(H M L^3)\) full blocks have at least \(M/L^4\) chosen starts.

In one such block take a physical baseline along the geodesic, replacing each chosen bin by its longest path. All other bins stay at their original minima. Use all the actual connecting geodesic edges. The starting positions \(F_i\) of the chosen bins, in physical length, have spacing at least B and range at most \(4BM\), since \(H-1\le b<2B\) and there are M bins. Let \(l_i,r_i\) be the prices of the two accesses to the label, the prefix and suffix of the station traversal plus the arm price. Then \(l_i,r_i\le 4B\) and \(l_i+r_i-b_i\equiv2p_i\bmod g\). Keep a largest class of \(F_i+l_i\bmod g\), leaving at least \(M/L^{100}\) positions for large H. The omitted positions retain their **already chosen** baseline. These data satisfy [the ordered grid join §1](apex_grid_join.md#1-ordered-setup), with \(H^{\epsilon/2}\le M\le H^3\).

Here is the physical meaning of its price (1). Begin at the actual label of the earlier chosen end i, take its arm and the suffix of its station traversal to the departing terminal. Follow the true connecting geodesic and selected intervening passages until the entrance to j. At j use its prefix with the internal changes in the end-access result, then its actual arm. The baseline for the intervening sites was their maximum. Families of negative shifts there are all genuine through choices. At the very end the extra detours are made only along that prefix, on otherwise unused parts of that same bin. Thus no conflict across bins is possible. Each access hits its own label only at its extreme end. The temporary merged labels are not shared in this pricing. The actual prices in the grid join are simple paths between distinct labels, or simple cycles for equal labels.

Consequently each such full block yields a dyadic opening. If the labels agree we already have a forbidden cycle. The other openings have private interiors on the separate geodesic blocks, also across the different components. All prices are at most \(O(MH^2)\) since each bin has order at most \(H^2\). The same projection at each of \(O(L)\) prices gives only \(O(hL)\) openings. This contradicts (3). Thus the sparse count is \(o(D/H)\).

## 4. The bins of greater signed cardinality

Use only nonsparse good bins. Their terminal variation has (4) and
\[
                          |3A-A|-1>b^{1-\eta}.                 \tag{5}
\]
We give the remaining steps to specify what arithmetic is used for (5).

**Interpolation.** On any list of u such bins with one common g and one dyadic class \(B\le b<2B\), their individual increments from the minima have a sum containing every multiple of g between \(C_0 B J_0\) and the summed diameters less \(C_0 B J_0\), where
\[
                              J_0=H^{3\eta}.                    \tag{6}
\]
In fact normalize each list member \(A'\) by subtracting its minimum and dividing by g. Each generates the integers. Modulo any \(2\le h'\le 2B\), its \(3(A'-A')\) occupies at least \(c h'/H^{2\eta}\) residues by (5) and the number possible in one residue in an interval of length \(12B\). Here the signed set contains \(3A'-A'\) since \(0\in A'\). By [positive growth with a single mode](mode_reserve.md#2-common-modulus-reduction), until reaching more than half the residues the current positive sum grows at each step by at least an absolute constant times the lesser of its current size and \(h'/H^{2\eta}\). Thus \(O(\log(2B)+H^{2\eta})\) additions suffice to exceed half, simultaneously for all such moduli. Two such lists give all residues.

Reserve that many terms covering all residues on each of two sides. On either side subsequent additions increase cardinality by at least their widths, by translating highest representatives of each residue modulo the width. Each side therefore misses \(O(BJ_0)\) positions in its hull. Distribute remaining terms to the shorter side to make the widths differ by at most \(2B\), possible at sufficiently large \(u/J_0\) by (4) and bounded g. Every target in the middle then has more representations in the two full hulls than the number of holes. Undoing normalization proves (6), with \(C_0\) large enough to give an empty assertion for shorter lists. The same proof works with \(H-1\le b\le K_0H\) at scale H for any fixed \(K_0\), with constants depending on \(K_0\).

**Arm qualification.** Use the terminal core as in [apex tiles §3](apex_tiles.md#3-width-modulus-and-a-compatible-station-in-a-good-bin). Only \(o(H)\) internal bivalents can lack a private decoration to the folded vertex after charging the original losses and the joints of hanging parts containing marks. Omit any chosen decoration larger than H in open order, marking its base. These losses are still \(o(H)\) by the volume bound and disjointness. If any decorated bivalent remains, call the bin armed. By [bounded-modulus service](damaged_gcd_service.md#bounded-modulus), some terminal traversal has a private off-route power arm p satisfying \(2^{\nu_2(g)}\mid2p\), since the \(O(1+\text{marks})\) distance alternative fails.

As in [the residue shortening argument](four_sevenths_deletion.md#3-a-short-arm-or-a-full-signed-margin), one can use an arm of price \(c=O(b)\) in this same residue. For a nonempty bare prefix from its station x to a decorating base in an off-route component, keep just that component, x and a temporary sink joined at all its other contacts to the route. This is a through network since the component lies in the original terminal core. Every x,sink price is at most b by substitution into the route. The [short prefix lemma](residue_prefix.md#a-through-network) gives a prefix in the same residue modulo g within \(4gb\), avoiding the sink. Use that prefix followed by the same final decoration of length at most \(H+1\). Thus \(2c\bmod g\) recurs among arbitrarily high powers. No temporary edge was used on the approach.

Otherwise the terminal core has only \(o(H)\) internal bivalents. Its maximum and minimum are b and a. By the [core unit change](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) and the [damaged margin](damaged_margin.md),
\[
                       g=1,\qquad b-2a\ge\lambda b                \tag{7}
\]
for an absolute \(\lambda>0\). We use only these conclusions in the unarmed case.

### The number of armed bins

Suppose these armed nonsparse bins account for a fixed positive fraction of \(D/H\). Use the original geodesic as reference, at cost a in every bin. Keep a positive fraction with common g and common residues for \(F_i+l_i\) and \(2c_i\) modulo g, taking the chosen two accesses from the arm qualification. There are at least \(\rho D/H\) such starts with fixed \(\rho>0\). The numerical price in the absence of intermediate changes between endpoints i,j is
\[
                          F_j-F_i+r_i-a+l_j .
\]
Its residue is \(2c_i\bmod g\), since the station traversal costs a modulo g. It differs from the position difference by \(O(B)\) if both maxima are at most \(2B\). Its orientation is as in §3. Use only positive changes from the minima in between.

For a class \(B\le b<2B\), group successive selected starts within each component into groups of \(q_0=\lceil H^{4\eta}\rceil\), apart from a remainder. For small enough fixed \(\delta>0\) at most \(D/(\delta q_0B)\) groups at this scale have span more than \(\delta q_0B\). In every other full group use its first and last starts and the \(q_0-2\) internal class members. By (4), (6) and \(J_0=o(q_0)\), every required-residue price from \(3\delta q_0 B\) to \(c_0q_0 B/2\) is attained. With \(\delta\) chosen small relative to \(c_0\) and the fixed ratio between successive eligible powers this contains one and the same dyadic in every such group. Hence there are at most \(2h\) such groups by projection. No simultaneous use of distinct price classes is needed.

Summing over dyadic \(B\ge K_1 H\), with \(K_1\) a large fixed number, the count of starts there is
\[
                            O(r q_0 L + D/(K_1 H)).
\]
By (3) and \(4\eta<\epsilon\), and taking \(K_1\) large relative to \(\rho\), at least \(\rho D/(2H)\) starts therefore have \(b\le 2K_1 H\). Use blocks of M full bins as in §3. A positive fraction of \(D/(HM)\) blocks have a fixed positive density of these starts within them. On each apply the [common-label spacing argument](apex_tiles.md#5-payment-by-a-dyadic-at-the-common-vertex) at extent \(MH\). Its assumptions hold: the starts have spacing H, and a fixed fraction of M intermediate bins gives increments covering the required residue from within \(O_{K_1}(H J_0)=o(MH)\) of zero to at least a fixed multiple of \(MH\), by (4) and (6). The endpoint cost error is \(O_{K_1}(H)\).

In detail, on a translated enclosing dyadic interval of length comparable to \(MH\), use a sufficiently large fixed power of two K' and find a cell of length \(4P\asymp MH\), P of the recurring dyadic residue, having positive density in every one of its K' equal parts. Otherwise at each eligible scale discard one deficient part per cell. Use a sufficiently small fixed density threshold. The disjoint discarded lengths cost at most half the marks, whereas the surviving length shrinks by the factor \(1-1/K'\) per round. Use a fixed large number of rounds at descending eligible scales of ratios at least K' but bounded in terms of K' and g. Even the smallest part then has length comparable to \(MH\), giving the contradiction by spacing. Take starts in parts 0 and \(K'/4-2\), numbering from zero. Their difference lies between \(P-3w\) and \(P-w\) for \(w=4P/K'\). There are \(\gtrsim P/H\) strictly intermediate choices, with the implied constant independent of K' at the fixed density threshold. For K' large enough (6) covers the difference to P. This supplies a dyadic opening in each such block. Again \(O(hL)\) blocks contradict (3).

## 5. Returning to the individual terminal intervals

All but \(o(D/H)\) good bins are now unarmed and nonsparse. Their geodesic length totals \(D-o(D)\). In each component separately take dyadic maximum classes of these bins. In a class with at least \(q_0\) members use (6) at \(g=1\). By (7), since \(J_0=o(q_0)\), the resulting interval has signed excess at least \((\lambda/2)\sum b\) in that class. Individual bin choices are independent even when classes interleave. Smaller classes over all components cost \(O(m q_0 H L)=o(D)\) geodesic edges by (3). Keep the latter and all remaining omitted lengths at their actual minima.

Adding the real intervals within each component loses just the fixed travel there in signed excess. Summing over components proves the claimed consequence of (2), hence (1). All results concern actual path counts or actual tests with their stated endpoints and labels. This gives no absolute order bound, and no simultaneous supply of a single price that may be prescribed arbitrarily.

[Finite controls](check_near_square.py) and [receipt](check_near_square.txt) check the cover and reversal identities, genuine entry paths, residue coupling and extension on synthetic data. They neither implement the external dense multiset theorem nor formally verify the graph-theoretic dependencies.
