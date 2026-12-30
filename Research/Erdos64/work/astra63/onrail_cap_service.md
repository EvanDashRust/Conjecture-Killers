# On-rail labels and the image test with a bounded local modulus

30 December 2026 UTC. This extends [summed-cap service](summed_cap_service.md) to include bare chords ending on the source rail. The obstruction uses the same weighted cap, without a charge for all contacts of a repeated label.

## 1. Statement

Use the setting of [summed-cap service §1](summed_cap_service.md#1-data-and-conclusion), now permitting some labels on X. No station is a label. A station using a label on X must use a direct chord, not an edge of X, of power price one. In particular each such label has cap one, since all its stations are of this kind. Different stations have distinct edges and the same privacy requirements off X. Write
\[
         \sum_y D_y\le n^{1-\alpha},\qquad
         0<\alpha<1,\qquad \eta=\alpha/10,\qquad
         L=\lceil\log_2(2n)\rceil .
\]
Then there is a constant \(c_\alpha>0\) such that at most \((1-c_\alpha)n\) sites are served for large n.

We prove this by the price block argument of [§4 there](summed_cap_service.md#4-descending-the-price-blocks). The collision assertion there will hold after deleting \(O(n/G)\) original stations once, with G any sufficiently large fixed integer. Constants in the collision proof may depend on G. The initial \(O(n/G)\) has an absolute coefficient. Since the number J of price blocks depends only on \(\alpha\), taking G sufficiently large in terms of \(\alpha\) gives the result.

## 2. A fixed initial deletion across all scales

Use two nested grids on the integer line with bin sizes powers of two. The first has its bin starts at multiples of B. The other at size \(B=2^j\) has initial shift \((B-1)/3\) for j even and \((2B-1)/3\) for j odd. The shifts at consecutive scales agree modulo the smaller size. In particular for large B any interval of at most \(B/8\) sites lies within a bin of one of the two grids.

For each full bin on X consider the graph on that subpath and all original on-rail station chords having both ends there. No other edges are included. If any such chord exists, the subpath is a longest terminal path, and its saving against that particular chord is positive. Call a bin bad if these savings **on all simple end-to-end paths in this graph** have gcd greater than G. In a bad bin at most \(1024 B/G\) such chord stations can occur. Indeed use [the one-price divisor estimate](linear_ear_signatures.md#2-width-after-dividing-out-a-common-divisor), keeping one direction of the chords at a time so their starts are distinct. The saving gcd on the restricted system is a multiple of the original gcd. The maximum saving is at most B.

Take maximal bad bins within each grid. In one grid they are disjoint. Delete from consideration all stations of on-rail chords internal to one of these maximal bins, at most \(2048n/G\). Any full bin still containing **both ends** of a retained chord thus has original gcd at most G. The deleted chords remain available in its physical path menu. This single payment applies to all candidate sizes B.

## 3. Collision test

Fix D,E,S and the order of the prices on X as in [the collision proof](summed_cap_service.md#3-a-collision-at-its-own-scale), so \(D\ge E\) are powers, S is dyadic,
\[
                          2D\le S\le Dn^\eta,\qquad S-D-E>0.
\]
Suppose that for some fixed \(b\ge1\) there are at least \(c n/L^b\) pairs of retained stations of these prices at separation \(S-D-E\) for fixed \(c>0\) along a sequence. A coordinate is used at most once in each role. Put \(W=\lceil S n^{2\eta}\rceil\). Split into two cases, taking a case with at least half the pairs.

### 3a. Neither station has an on-rail label within W

Use disjoint macrointervals of W sites along X, discarding the remainder and pairs crossing their boundaries. This costs \(O(W+Sn/W)=o(n/L^b)\), since \(D\le n^{1-\alpha}\). Select each macrointerval independently with probability one half. Retain pairs in selected macrointervals for which both targets are outside the union of all selected macrointervals. Each remaining pair survives with probability at least one eighth since any on-rail target in this case lies outside its pair's own macrointerval. Fix a choice with that many on the retained list.

Now all used labels are exterior to the selected paths. Apply §3 of summed-cap service with these macrointervals as separate paths. For clarity these are the only changes:

* All power projections on high labels, including the paired price-\(2S\) projection through a common low label, hold over the entire family. Disjoint intervals on different paths are automatically disjoint. The argument leaves every surviving low label's collision intervals meeting pairwise, so in particular they lie in one macrointerval.
* Discarding incomplete \(B=16S\) bins costs \(O(Bn/W)=o(n/L^b)\), as does discarding incomplete groups of \(U=\lfloor n^\eta\rfloor\) designated stations when grouping **within** each macrointerval. For the latter count there are \(\Omega(n/(B L^{2b+3}))\) designated stations before grouping and only \(O(Un/W)\) lost to incomplete groups. The total baseline budget \(2n\) is still valid over all paths.
* All selected group openings have interiors off all the labels since the labels lie outside the union of the selected macrointervals. The resulting number of groups exceeds the fixed-power projection budget, as in the same proof. This gives the contradiction.

### 3b. One station has an on-rail label within W

This is impossible at \(D=1\), since there are at most \(2W+1\) coordinates per such label, costing \(O(n^{1-\alpha+3\eta})\) in total. For \(D>1\) the high station has its label off X and the low station has price \(E=1\). In particular
\[
        h=\#\{y:D_y\ge D\}\le n^{1-\alpha}/D
\]
counts high labels all off X. We will not assert that its original collision is a simple power path. The on-rail label could lie strictly between the two stations. Instead the chord itself gives local variation.

Take B the least dyadic at least \(32W\). The entire chord and the corresponding high station lie in a B-bin of at least one grid, as the three sites span at most \(W+S\). Bins crossing a rail end cost \(O(B)=o(n/L^b)\) positions. Retain one grid and its full bins for at least a fixed fraction of the pairs. Each bin with at least one such pair has original menu gcd at most G. With r pairs, its ordinary menu has at least \(c_0r\) distinct prices, using [the one-price count](power_ear_count.md#1-two-kinds-of-private-ears) on its different low stations and their chords by orientation. Its maximum is at most B. These menus are independent across disjoint bins since the whole chord, including the possibly repeated on-rail target, stays inside its one bin.

Retain bins with at least \(c_1 B/L^b\) pairs. There are \(\Omega(n/(B L^b))\) of them by the same averaging as in the exterior case. In fact \(D\gg n^{\alpha-3\eta}/L^b\), since all the counted pairs need a low label within W and there are at most \(n^{1-\alpha}\) labels. Use one residue modulo three of the bin indices, and then one common gcd \(g\le G\) of all the remaining menus, retaining a fixed fraction. The intervening gaps of whole rail are used at their original price.

Choose designated bins with \(k=\lceil L^{b+3}\rceil\) intermediate retained menus between successive ones. Fix one D-price high station in each designated bin and use these bins straight. For every interstation gap normalize the intermediate menus by g and apply [the same Lev test](summed_cap_service.md#building-the-physical-progressions). We now have baselines \(F_i\) with successive gaps at least B and total at most \(2n\), and for any designated \(i<j\), true paths between the high labels of lengths
\[
                         F_j-F_i+2D+g l,\qquad
                              0\le l\le B(j-i).
\]
Only the high labels must be avoided on the interiors. The on-rail low labels have no role as extra endpoints here. There are \(\Omega(n/(B L^{2b+3}))\) designated stations and again we use groups of size \(U=\lfloor n^\eta\rfloor\). The ratio of the number of short-span groups to \(hL\) diverges, since \(B=O(D n^{3\eta})\) and \(n^{\alpha-4\eta}/L^{2b+4}\to\infty\).

Here is the modulus check in the [angular calculation](summed_cap_service.md#the-angular-count). Choose at least \(U/g\) indices with common \(F_i\bmod g\). Work on their scaled coordinates with the same bounds except the constant factor G, using \(\epsilon=\rho/(100\log_2 N_0)\) for their own density. Use \(\lceil 2\epsilon P\rceil\) instead of \(\lceil\epsilon P\rceil\) discards per coarse cell at half-length P, to ensure enough increments even for \(g=1\). This costs at most \(9\epsilon N_0\) candidates at any round. Perform the test only at powers P for which \(BP=2D\bmod g\). Since \(D\to\infty\) is a power, the entire two-part of g divides \(2D\) and BP. The odd part requires only that the exponents agree modulo the multiplicative order of two there. This is bounded by G. Starting with the least allowed parent size above the required coordinate span costs only a fixed factor in density. After a tested round subdividing into \(2d\) parts, one can further bisect surviving cells at most G times to reach the next allowed half-length. Such further bisections lose no candidate and use no price claim. There are still \(\Omega_G(\log n/\log\log n)\) tests, and the same \(9/16\) surviving fraction in each contradicts the lower density. Thus some pair realizes the desired dyadic, as the target lies in the stated range and residue.

Projecting the groups onto the high labels gives the contradiction. This proves (2) of summed-cap service after the one initial deletion. Its last block count now proves §1.

This extension is about actual **unadjusted direct chords** on the rail and genuinely priced arms ending off it. An active arm ending on the rail should first be handled as its own two-ended crossing. The proof does not insert an artificial copy of an on-rail label.

[Arithmetic controls](check_summed_cap_service.py) and [receipt](check_summed_cap_service.txt) cover the nested grids, image identities, low-label pairing geometry, angular rounding and fixed-depth density thresholds. They do not test the structural existence arguments or assert formal verification.
