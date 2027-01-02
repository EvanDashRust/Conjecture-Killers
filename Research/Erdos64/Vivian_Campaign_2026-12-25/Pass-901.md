# Pass 901 — Broken Chain: direct closure of the common odd-modulus strip, and an absolute bound on bounded ordinary opposite-parity bands

Pass 900 isolates the previously surviving mixed-band patterns into finitely many zones with one common odd through-linkage difference modulus. **That escape is now eliminated in the stated bounded ordinary bipartite band branch.** The decisive operation is not another bank padding: close a suitable actual contiguous substrip at its two ends. With appropriate parity closures, every new one-end cycle is odd, and every new two-end cycle has precisely the total actual through-increment price. A repeated prefix residue makes the latter divisible by an odd integer, contradicting the true minimum.

## 1. Actual strip and modular hypothesis

Let X_1,…,X_n be a literal sequence of disjoint ordinary four-boundary physical bands inside H, all original stars retained except one missing original incidence at each of four distinct labels per band. No original global bivalent is retained in these bands. Successive bands are joined by their two actual matching seam edges, with no edges skipping a band. Their interiors are disjoint from the rest of H. The retained graph of any interval of bands is bipartite with an actual consistent coloring. In particular this holds for the opposite-color side pairs of Passes 898–899: flip the coloring of each successive band if necessary so both real seam edges flip color (both pairs at either interface have opposite colors). A band may have multiple components; a valid bipartition with the asserted label colors suffices.

Let T_i be its actual menu of total prices of two genuinely vertex-disjoint cross paths, either pairing. Require it nonempty and put U_i=T_i+2 (unnormalized actual through-increment menu). Suppose for one odd integer g≥3 that each U_i is contained in a singleton residue m_i modulo g, possibly different for different bands. For the opposite-pair case of Pass 900, U_i=2M_i; since g is odd, the common difference congruence on the normalized menus is equivalent to this congruence. No bound on physical order or sizes of these menus is needed for the local impossibility theorem below.

Let S_0=0 and S_j=Σ_{i≤j}m_i modulo g. At each cut position j=0,…,n define its boundary color type ε_j, 0 if the two labels on a side have the same color and 1 if they have opposite colors. At internal positions its two side-pairs agree in type because the actual matching edges flip both colors. The extreme positions are the original strip boundaries.

## 2. Two physical closure choices with no spurious even one-end cycle

For a proper interval of bands X_{i+1},…,X_j retain all its original physical band vertices and all real internal seam links. Its four distinct end labels each lose their one exterior incidence, all other original stars stay full, and there is no original defect in the interval.

At an end of type zero (same-colored pair) add the actual direct edge between the two boundary labels. They are distinct and nonadjacent by bipartiteness. Both degrees return to at least three. Its closing price is one, and any path in the strip between those two labels has even length, so a new cycle using just that closing edge is odd.

At an end of type one (opposite-colored labels) either:
* add a new real path of length two between the actual labels, using a single new bivalent (permitted only if the other end does not already use one); or
* identify the two labels, contracting their actual edge if adjacent. Opposite colors imply no common neighbor, so identification/contraction is simple. This repairs both missing stars into one full-degree site unless the labels were adjacent and both internally bivalent. Call an opposite-colored end **good** for this fusion if it is nonadjacent or its two internal degrees sum to at least five. Its closing price is zero.

For a type-one interval with at least one good end, choose fusion there and the two-edge path at the other end. The net order is exactly the retained old order (one fusion deletion, one fresh bivalent), strictly below N. No new bivalent at the fused end because it is good. A cycle using the fused site with aligned preimage and no added path lifts to an unchanged old simple cycle. If it changes preimage, open it at the fused site; it is a genuine old path between the two opposite-color labels and is odd. This includes contraction of an adjacent edge: the old alternate path missing that edge has odd price. The added two-edge path alone closes an odd old opposite-color return and stays odd; aligned visits to the other fused site lift normally. No other new even one-end cycles occur.

For a type-zero interval close both ends with direct edges. Both orders remain unchanged from the retained strip and both stars are full. One-end cycles odd as above. In either construction, unaffected cycles are actual old cycles. Thus any new dyadic must be a two-end cycle: it uses both added closures in the type-zero case, or the two-edge closure and a distinct-preimage fused visit in the type-one case. Opening both closures gives two genuinely vertex-disjoint paths between the left and right boundary pairs through the retained strip. They must each cross every actual internal two-edge seam exactly once (two true crossing edges total, each path odd side-change parity). Their restriction to each actual band is one real through linkage; no independent arbitrary path selections are made within a band. The two closure prices sum exactly two in both constructions. Hence the new cycle length is
$$\sum_{k=i+1}^{j}T_k+2(j-i-1)+2=\sum_{k=i+1}^{j}U_k$$
for actual attained choices of the through-linkage prices in that very cycle. If S_j=S_i then every such length is divisible by g. A positive binary power cannot be divisible by an odd g>1. All possible cycles of the strictly smaller admissible graph are now dyadic-free, contradiction.

**Conclusion:** two cut positions of equal type and equal prefix residue cannot bound such a proper interval if their type is zero, or if their type is one and at least one of the actual selected end sides is good. This closure comparison does not add a bank, assume a common powered path, or require simultaneous realizability of separately chosen through menus.

## 3. Absolute count of a common odd-modulus zone

There are at most g type-zero cut positions: two with the same prefix residue already contradict §2.

Among type-one positions, mark a position good-left when the left side of the band immediately to its right is a good fusion (and this next band exists). Such a position must be the **last** occurrence of its type-residue pair: any later cut of type one with the same residue would form the forbidden interval. Hence at most g good-left positions. Similarly a type-one position good-right (right side of the band immediately to its left is a good fusion) must be the **first** occurrence of that type-residue pair, so there are at most g good-right positions.

At every actual interior seam of type one at least one of its two sides is good. Indeed if both same-side pairs are adjacent, those two genuine old adjacency edges plus the original two matching edges form an actual square. At least one side is therefore nonadjacent, automatically good. It follows that there are at most 2g interior type-one positions, without requiring the degree-sum guard on all bands or deleting their bivalent boundary vertices. The two extreme positions, if type one, may be bad. All cut positions are consequently bounded by g+2g+2.

Thus for a proper actual bipartite ordinary matching-seam strip with a common odd modulus of its through menus,
$$\boxed{n\le3g+1}$$
regardless of its physical band orders or terminal prices. In the all-opposite-pair case (no type-zero positions) the stronger bound is
$$\boxed{n\le2g+1.}$$
The adjacent-bivalent fusion exception is handled at *either end* by the repeated-residue counting, without changing any through prices by trimming. This theorem applies to trimmed or untrimmed bands **as actually given**, not by treating a virtual trim as the original cut labels.

## 4. Close the entire bounded-order ordinary opposite-parity strip

Apply Pass 900 to the actual ordered band family of Passes 898–899 with physical order at most K, including its actual spacing/fusion or trim transfer guards for the powered input. That pass supplies Q=Q(K), at most Z=8K+7 contiguous zones, and at most
$$E=(8K+7)2^K(Q-1)+(8K+6)$$
exceptional bands, such that all nonexceptional menus in each zone share a common odd modulus g≤K. Remove the exceptional **indices for the purpose of counting**, not as a graph surgery. Each surviving contiguous run of original nonexceptional bands within a zone is a genuine unmodified substrip, with the same matching seams and ordinary opposite parity; it has common modulus g, so §3 bounds its length by 2K+1. There are at most E+Z such runs. Therefore
$$\boxed{n\le E+(E+Z)(2K+1).}$$
This is an absolute finite bound for the specified ordinary opposite-parity **bounded-order** band strip, even with arbitrary mixing, not only homogeneous or unit-difference types. It eliminates the mixed common-odd-modulus numerical escape of Pass 898 on this physical branch. The alternating mod-5 numerical pattern there had no old spanning powers according to its tickets, but cannot be realized by an arbitrarily long actual ordinary matched bipartite strip: the two-end closure on a repeated residue would be a smaller dyadic-free graph regardless of those local tickets.

The conclusion is distinct from earlier qualitative order compression. It does not depend on the mean size of bands relative to the giant receiver, any ambient N-dependent rate, or the exterior bank's width. The **physical** comparison, parity, residue and matching-seam hypotheses are essential. We have not proved that an arbitrary giant receiver has a long bounded-order opposite-parity band strip, nor handled large bands, nonbipartite or differently connected regions, arbitrary defect distribution or all even-modulus branches. In particular this is not BC-WEAK or BC-STRONG and does not yet give an unrestricted bound on the genuine original series-class length. Erdős #64 remains open.

[Controls](check_pass901.js), [receipt](check_pass901.txt) test actual bipartite strip closures, verify one-end parity and exact two-end price, and test the repeated-residue good-end counting. These are physical surgery and finite counting controls, not a minimum census.
