# Pass 188 — exact nested-rail menus, overlap identity, and an unbounded connected-interaction obstruction

December 26, 2026 UTC. Unrestricted Erdős #64 remains open. Building on the [full two-rail matching-parity theorem](Pass-187-Addendum.md), this pass extends the exact price reduction to a genuine family of multi-rail trees, derives a general modular overlap formula, and gives a physical counterexample to any fixed-size excursion-interaction test absent span control. Finite controls are not Lean verification.

## 1. A general rail-network price identity

Let the physical subgraph consist of vertex-disjoint simple rails \(R_v\), with private extra ears between distinct rails. The interior of each ear misses all rails and other ears, and all ear endpoints are distinct. Each rail is identified with its actual edge-distance coordinate. The two prescribed terminal ports are the ends of one root rail \(R_a\) of length \(\lambda\). All statements concern this subgraph with no other edges or attachments reintroduced.

A simple root-terminal path uses a subset \(S\) of whole ears. At every rail the number of used ear ends is even. For an even subset \(Z\) of contacts on a rail define \(W_v(Z)\) as the sum of distances in their consecutive adjacent pairing in rail order, i.e. the sum of lengths of intervals \([z_1,z_2],[z_3,z_4],\ldots\). It also equals the sum of rail edge lengths times the bit indicating odd number of contacts to the left of that edge. Write \(\sigma_a=-1\) and \(\sigma_v=1\) for other rails. Exactly as in Pass 187, the actual gain over \(\lambda\) is
\[
                G(S)=\sum_{e\in S}p_e+\sum_v\sigma_v W_v(S_v).
\]
On the root rail the omitted segments are paired consecutively; on all other rails the used segments are paired consecutively. The traversal order need not be coordinate-monotone. A zero-length prefix or suffix at a terminal contact is harmless.

Index the rail adjacency graph by unordered pairs of rails with ears between them. On each such group choose an orientation \(t\to u\) (tail to head). Assume for now one common positive modulus \(h\) such that, for all pairs of ears \(i,j\) in each group, the two-ear difference at the head rail is zero modulo \(h\):
\[
      p_i+p_j+|x_i-x_j|-|y_i-y_j|\equiv0\pmod h ,
\]
where \(x\) denotes tail coordinates and \(y\) head coordinates. No symmetry of this condition under orientation reversal is presumed. For any even subset \(F\) of a group, Pass 187 matching parity gives
\[
       R(F):=\sum_{e\in F}p_e+W_t(F_t)-W_u(F_u)\equiv0\pmod h.
\]
The same identity is exact if all the pair differences are exactly zero, by parity of integer weights rather than residues.

For an arbitrary actual root-terminal path, in each group with odd \(|S|\) choose one of its used ears to put in a backbone \(O\); in even groups choose none. The remaining subsets \(F\) of each group are even. At every rail the number of backbone contacts is even, since every residual group contributes an even number. It is important that the backbone is only a formal selection of contacts, **not asserted to be a connected physical path**.

Use the same expression \(G(O)\) with the backbone contacts. At each elementary rail edge define \(b\in\{0,1\}\) as the backbone contact parity to its left, \(i\) as the number of incoming residual groups with odd contact parity, and \(o\) as the number of outgoing residual groups with odd contact parity. If this edge has physical length \(\ell\) (or is a compressed rail segment with that exact length), then the identity is
\[
 G(S)=G(O)+\sum_F R(F)+
     \sum_{v,\mathrm{edge}}\ell\{\sigma_v[(b+i+o)\bmod2-b]+i-o\}.       \tag{1}
\]
In particular the final defect is an **even signed integer**. This follows by expanding \(G(S)-G(O)\), replacing each residual sum of ear prices by \(R(F)-W_t(F_t)+W_u(F_u)\), and using the parity interpretation of \(W_v\). The term in braces is even because \(i+o\) and \(i-o\) have equal parity. Thus (1) reduces modular terminal prices to the odd-adjacency backbone and explicit local overlap deficits. The identity itself requires no congruence hypothesis at all; the congruence only makes the \(R(F)\) terms vanish modulo \(h\). A claim about backbone connectivity or a choice of its residue is not implicit in (1).

### The tree form and the exact overlap debt

Suppose the rail adjacency graph is a rooted tree, oriented from child to parent. Every adjacency group uses an even number of ears, because deleting that tree edge partitions the rails and the actual path starts and ends on the root side. Hence \(O\) is empty. For each rail edge let \(k\) count odd child-group parities. At a nonroot rail let \(j\) be its single parent-group parity. The final term of (1) becomes
\[
  2\sum_{\mathrm{root\ edges}}\ell\lfloor k/2\rfloor
   +2\sum_{\mathrm{nonroot\ edges}}\ell\lfloor(k+1-j)/2\rfloor.       \tag{2}
\]
It is nonnegative. Thus even when every pair of ears in each adjacency is individually neutral modulo \(h\), arbitrary overlapping paths can have different residues, entirely accounted for by (2). The root case with two interlaced excursions \(a_1<b_1<a_2<b_2\) gives \(2(a_2-b_1)\). If nested instead, using both may create a detached cycle; one cannot just add formal prices and call the result a path.

## 2. Exact arbitrary-depth nested tree theorem

Impose the following **physical footprint conditions** on a rooted rail tree with at least two ears on every adjacency.

* On each rail, the entire footprint (smallest rail interval containing all its contacts) of each child group is disjoint from the footprints of the other child groups.
* At a nonroot rail every child footprint lies strictly between two consecutive contacts of its parent group. In particular it has no parent contact inside and is straddled by contacts of that group, including when some parent ears are unused.

Let \(D\) be the gcd of the actual two-ear detour differences over all oriented adjacency groups (zero allowed). Then the gcd of the full root-terminal price differences is **exactly \(D\)**, without any bound on tree depth, order, branch count or ear price. Moreover any one local menu at a child-group footprint, at its parent rail's two original ends, can be lifted to a translated menu at the root ends of the same diameter and gcd (using fixed ancestor access paths).

Proof of divisibility. In (2), \(k\le1\) everywhere because child footprints are distinct. At a nonroot rail, on an active child footprint the parent parity \(j\) is constant. If \(j=0\) and any ear of that child is used, the physical path cannot be connected to the root: the two rail edges bounding its footprint have no used child group crossing either boundary and have parent parity zero, so neither is used. There is no parent contact or other child contact in the footprint, and the entire subtree of this child has no further way back into the rest of the rail tree. The used component in the footprint/subtree is separated from both root ports. (Even if footprints are consecutive, the edge between footprints has zero contribution from either child.) Thus every active child footprint must have \(j=1\). Both sums in (2) vanish exactly. The group residuals vanish modulo \(D\) by the previous theorem; if \(D=0\), every residual vanishes exactly by the integer-weight parity identity. This proves all root-terminal prices are congruent to the baseline, modulo \(D\), or identical when \(D=0\).

Proof of reverse divisibility and the actual menu lift. Pick a two-ear detour at any adjacency \(v\leftarrow w\). If \(v\ne a\), choose the two contacts from the parent group of \(v\) on either side of the entire footprint of \(w\). Their two actual ears determine an enclosing section of the parent rail; the entire group for \(v\) is itself in a child footprint there, which in turn is straddled by parent-group contacts (unless already the root). Continue up to the root. This gives two fixed physical entrance and exit stems, disjoint from the interior of the target footprint and from all the descendant alternatives. On each ancestor rail the two exterior segments are disjoint, and all inter-rail ears are private. Use the bare local section on \(v\) in one path, and the actual two-ear detour via \(w\) in the other. Both are simple root-terminal paths, differing precisely by the specified local difference. The same chosen stems enclose the entire footprint, so all local alternatives may use them without adjustment. This proves reverse divisibility, and preserves the price range of a menu. No estimate is given on the absolute stem length, nor on the relative positions of these ports on a prescribed packing path.

This is an exact multi-rail case of Pass 187, stronger than a mere residue bound. It needs the complete isolation of the nested tree subgraph and a specific arrangement of footprints, not just a quotient adjacency tree. In the true minimum host extra incidences at the rails and at the ear interiors need explicit handling. The theorem explains one setting in which many local short-price menus can be transported to fixed original source ports without altering their increments.

The independent `RailTreeOverlapControl.js` enumerates literal simple terminal paths on weighted subdivisions (private segment interiors, exact compression). Totals: 700 arbitrary networks, including 350 nonnested trees; 31,102 literal paths across these and 1,208 nested systems, including 8 entirely neutral chains. All prices agree with (1); 6,176 paths have a nonempty odd backbone, 8,118 have nonzero overlap; 982 of the 2,337 nonnested tree paths have positive overlap. All 16,562 nested paths have zero overlap; every nested full gcd agrees with the pair gcd, including 539 with gcd>2 and the 8 with gcd zero. For all 5,603 local two-ear differences in the randomized nested systems a difference of exactly that size occurs between two actual complete root paths.

## 3. No fixed-size connected interaction test without span control

The obstruction (2) is real even with a single root rail and pairwise private one-excursion satellite pieces. For every \(k\ge3\), construct \(2k\) distinct attachment sites on the root at coordinates
\[
       x_i=d i,\quad 0\le i<2k,\qquad x_{2k-2}=d(2k-2)+1
\]
with integer \(d\ge3\). Put the following \(k\) private excursions off the root (all interiors disjoint):
* long spanning chord \(U=(1,2k-1)\), physical price \(2d\);
* \(A_i=(2i,2i+3)\) for \(0\le i\le k-3\), physical price \(d\);
* final chord \(A_{k-2}=(2k-4,2k-2)\), physical price 1.

The price-one final chord is a legitimate direct extra edge between nonadjacent sites. The excursion prices are bounded by \(2d\) independently of \(k\); the long chord is a shortcut over a long root span, so the root is **not geodesic**. All individual detour gains are multiples of \(2d\): the ordinary and final chords gain \(-2d\), and \(U\) gains \(-2d(k-2)\).

A selected subset of chords physically yields one root-terminal path using them all iff their offrail edges together with the alternating root intervals (prefix, suffix, internal pairs of consecutive selected contacts numbered second-third, fourth-fifth, etc.) form a single terminal component, with no detached cycles. This is the precise connectedness criterion; it follows from the same parity rule defining \(W\).

For any selected subset write \(Q\) for half the root overlap term, i.e.
\[
        Q=(\sum_{\text{selected chords}}(x_r-x_l)-W_{\mathrm{root}}(S))/2.
\]
As a linear form in the selected endpoint coordinates, its coefficient on a right endpoint is \(+1\) when that endpoint is in an odd position in the selected ordered list (numbered starting at one), else zero. Its coefficient on a left endpoint is \(-1\) in an even position, else zero. This is direct subtraction of the adjacent-pair sum. Every coordinate other than \(x_{2k-2}\) is a multiple of \(d\). The exceptional site is a right endpoint of the last chord, and has coefficient \(+1\) exactly when both \(U\) and the last chord are selected (then it is penultimate, in an odd position, because the list has even size).

If \(U\) and the last chord are selected but any intermediate chain chord is missing, the selection is disconnected. Take the last consecutive run of chain chords ending with the last chord. Its index starts at \(j\ge1\), after a missing chord. The footprint of this run is disjoint from every earlier selected chain chord (only successive chain chords overlap), and is strictly inside the spanning \(U\). In the two gaps just before and after this footprint the only selected chord crossing is \(U\); along the root both gap sections are omitted as their contact parity is odd. The selected run and its offrail excursions therefore form a component disconnected from the root-terminal path. Hence every **proper connected** subset has coefficient zero at the exceptional site, so \(Q\equiv0\bmod d\). Its gain is the sum of single differences plus \(2Q\), divisible by \(2d\).

By contrast the full selection is connected. The ordinary chain chord \(A_i\) leads from its right end to the left end of \(A_{i+2}\) via the next used rail segment whenever \(i+2\le k-2\). There are two parity chains beginning at \(A_0\) and \(A_1\); their far ends join through the final chord and its neighboring last ordinary chord. The first starts at the root prefix, the second ends at the left end of \(U\) via \(x_2\) and \(x_1\), and \(U\) reaches the root suffix. Every selected chord is used exactly once. The exceptional coordinate and the left endpoint of \(U\) are the only nonzero coefficients in \(Q\), so \(Q=x_{2k-2}-x_1=d(2k-3)+1\). Adding the individual differences gives exactly **gain 2**. A single ordinary excursion gives gain \(-2d\), so the proper-subset spectrum has gcd \(2d\), whereas the full spectrum has gcd two.

Thus a good two-unit menu may require arbitrarily many simultaneous excursions even when each individual excursion's price has the same absolute bound. All proper connected subfamilies miss it. For a version with ordinary satellite rails rather than a price-one direct edge, change the last price to \(2d+1\); every chord can now be represented as two one-edge ears and a distinct satellite rail of length \(p-2\). The conclusion becomes full gain \(2d+2\), still exact gcd two and proper gcd \(2d\).

For a **dyadic-free bare control**, subdivide *every* physical edge into an odd length \(q>1\), e.g. five. All cycles then have lengths divisible by \(q\), so no dyadic cycle exists. The proper gcd becomes \(2dq\), full gcd \(2q\), and the full interaction breaks modulus \(2dq\) while all proper connected interactions preserve it. All individual prices remain bounded by \(q(2d+1)\) independent of \(k\). This has bivalent sites and is not a minimum-degree-three counterexample. The unscaled gcd-two version is not asserted dyadic-free. Neither version contradicts a bounded-span/geodesic interaction theorem: the long shortcut spans order \(k d\) in the root. In particular, the principal branch's geodesic hypotheses cannot simply be dropped and replaced by bounded ear prices.

`ConnectedExcursionChain.js` checks the physical single-component criterion and exact gains for every subset in 156 systems, \(k=3,\ldots,15\), \(d=3,4,7\), scales \(q=1,5\), both versions. 786,336 subsets, including 394,416 connected proper ones and all 156 full ones; all gcds and claimed differences exact. The 78 scaled systems are dyadic-free by subdivision, not by a claimed exhaustive host search.

## 4. Exact bounded-frontier computation for a rail with private chords

A separate exact algorithm avoids enumerating all connected subfamilies of a rail/chord system. Sweep along the rail vertices. A private excursion is one weighted chord edge, valid because its subdivision interiors have no other incidences in the subgraph. Track selected edges crossing the sweep cut, paired according to the processed partial path components, with a distinguished source symbol paired to the still-open source component. Each processed nonterminal has chosen degree zero or two; the root endpoints have degree one. Reject a joining operation that closes a component before the target (would create a detached cycle).

At a vertex with zero incoming selections, choose zero or two outgoing selections (start a new component). With one choose one outgoing selection (extend). With two choose zero outgoing and join their two partners (reject if already paired). At the source begin with one outgoing paired to the source symbol; at the sink require the only remaining component to end there, paired to the source symbol. By degree and connectivity, accepted complete subgraphs are exactly physical simple terminal paths.

For each connectivity state store a representative price \(b\) and a gcd \(g\) of differences of its total price set; also store min/max if desired. Translating the price set by a chosen outgoing edge cost translates \(b,\min,\max\) and leaves \(g\) unchanged. On union of two price sets the gcd becomes
\[
                  \gcd(g_1,g_2,|b_1-b_2|).
\]
Keep any representative of the union; no price is fabricated. This follows by subtracting within parts and between representatives, and computes the exact affine gcd of all terminal prices at closure. Connectivity labels constrain only choices, not prices, hence it is legitimate to discard individual price values for this exact gcd calculation. It does **not** identify which short menu attains the gcd or compute the entire spectrum.

With at most \(w\) excursion edges crossing a rail cut, the boundary has at most \(w+1\) real edges (plus source symbol), and the state count is a function of \(w\) alone. In particular a bound \(P\) on the physical span of every excursion gives \(w\le P\) by distinct endpoints and integer edge coordinates. Geodesic rails with bounded ear prices have such a span bound. This yields a finite state computation linear in rail order for fixed \(w\); not a proof that the resulting gcd is always small.

`ChordFrontierGcd.js` verifies every matching of 2,4,...,12 sites with reproducible positive random edge/rail weights (avoid an actual parallel unit edge): 11,464 systems and 408,941 literal paths, all gcd, minimum and maximum prices agree. Maximum 64 states. On the long-chain family with \(k=10,100,1000,5000\) (unscaled short-last price), each exact gcd is two with peak ten states; the 5,000-chord case takes 94,971 transitions.

A provisional finite exploratory span scan tested connected-matching coefficient generation over the fields of size 2, 3 and 5. For each full connected matching, compare its linear overlap form with the span of corresponding forms of connected subfamilies of increasing size. At coordinate **rank span** \(B=3,4,5,6,7\), observed maximal sufficient subfamily sizes 2,3,3,4,4 respectively in the completed prefixes through \(k=8\) and partial \(k=9\) (rank spans 3–6, not 7). Archive `ChordSpanFieldControl.js` and receipt. This is not a proof of a bounded-span generation theorem, and field membership is not integral-lattice membership or a universal modular guarantee. The family (3) reaches size \(k\) with rank span \(2k-2\). A rigorous general bound, or exact modular certificates for bounded rank span, remains a useful direction.

## 5. Cubic carving-width-six frontier

With the 4,973 verified retirement maps from Pass 187, continued the exact count-batch search for targets 4,8,16,32: 24,982 → 25,030 (cursor 3,601→3,813, 48 new, 104,447 literal batch audits), then 25,030 → 25,416 (cursor 3,813→3,974, 386 new, 69,054 literal batch audits). No mismatches, no empty completion; time caps, not closure. General width-six bank unchanged at 53,221. Restore the previous checkpoint chain through 24,982 and append the two new deltas in order, replacing stats in each. Continue retaining retired witnesses for literal reconstruction. Unrestricted conjecture remains open.
