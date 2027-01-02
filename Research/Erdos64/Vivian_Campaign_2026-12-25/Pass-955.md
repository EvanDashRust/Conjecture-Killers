# Pass 955 — Leviathan: exact phase geometry and simultaneous contractions on the locking strings

Pass954 forces every actual high owner to have a private locking foot with only two remaining neighbors. In the common original two-pole hull of Pass953, these feet lie on actual degree-two strings. Their phases are not arbitrary: the entire string is reached at one exact old price, and all joint access costs vary by fixed affine formulas along it. This gives a new one-excursion normal form in a class much larger than the relative-gap case, together with legal contractions of arbitrary subsets of consecutive string edges.

## 1. Actual strings and constant age

Use the original two-terminal receiver C, poles s,t, interval bank [l,u], low hull F=F_a and first outside-visiting price m of Pass953. Write D0=m-a>0. Define an ordinary string to be a maximal connected component of ordinary vertices of degree exactly two **in F**, including all its internal actual edges. It has two actual exterior endpoints z0,z_h in F. Write its sites in order z0,z1,...,z_h, where z1,...,z_(h-1) are its ordinary interior. All ordinary locks of Pass954 belong to such strings (the string can also have other ordinary degree-two-in-F vertices).

A component of these ordinary degree-two vertices cannot form a cycle, since every one is on a true s,t witness in F and neither pole is interior to the component. For the same reason the two outer endpoints cannot coincide: a simple s,t path through an internal vertex would then revisit that endpoint. Every actual low witness using any interior vertex uses the whole string, entering and leaving at different ends. In particular its entire interior has one common age

    r = mu(z1) = ... = mu(z_(h-1)) <= a.

Every proper old s,t path of length at most a through a lock pays this same string cost. If some sites are not locks, no private owner assertion is made for them.

## 2. Exact least joint access along and between strings

Keep the true joint access τ_xy in F of Pass953: least summed length of two disjoint approaches to opposite original poles, in either orientation. For two interior positions i<j on the same string,

    tau_(z_i,z_j) = r - (j-i).                                  (1)

The upper bound uses the two outer tails of an attaining low witness for the string. Conversely any two disjoint approaches must leave its interior at opposite ends (otherwise they share an endpoint or meet inside). The two approaches plus the intervening string segment give an actual simple s,t path through the string of length tau+j-i. Its length is at least r by the definition of age. No assumption of geodesicity of the entire low path is necessary.

For an actual site d outside this string's ordinary interior, let F0 be F with those interior sites deleted. Set alpha_d=tau^(F0)_(z0,d), beta_d=tau^(F0)_(z_h,d), using infinity when the two starts coincide or disjoint approaches do not exist. Then

    tau_(z_i,d) = min(i+alpha_d, h-i+beta_d).                    (2)

Any joint approach from z_i must leave the string along exactly one end. The approach starting at d cannot pass through the string interior: it would have to traverse the whole string (its final pole is not interior), hence would hit z_i. After the first approach leaves the string it cannot enter that interior again without revisiting an earlier vertex or hitting z_i. Thus the remaining arms are in F0, with disjointness there exactly the condition defining the constants. Conversely either finite pair of arms realizes the corresponding price by prepending the actual string piece. This proves the formula even when d is one of its outer endpoints.

For interiors z_i and y_j on two different strings of lengths h,k, delete both interiors from F. For each choice of one outer endpoint of each string, compute the constant joint access in that remaining actual graph (coincident starts have infinite cost). The exact access tau is the minimum of the four sums of that constant with i or h-i and j or k-j, respectively. Each approach misses the other's entire ordinary string interior since otherwise it would visit the other start, and the preceding converse applies. These are genuine disjoint route costs in one original graph, not arbitrary independent endpoint shifts.

Thus, for every proper owner excursion of length q between z_i,z_j on one string,

    q - |i-j| >= m-r =: Delta_r >0.                            (3)

The exact adjusted single-excursion old price is q+r-|i-j|. For an excursion from a string site to an exterior contact, (2) gives a corresponding two-affine lower envelope for its proper price q (subtract the access from the actual outside minimum m). Distinct original labels need not be folded. This is stronger at a same-string pair than the late-lock bill of Pass954.

## 3. The first outside-visiting route cannot use several purely intra-string excursions

Call an excursion intra-string if both its actual contacts are interior to the same one of the strings in §1. Make no claim that the owner as a whole contacts only that string. Let an actual s,t path visit outside F and suppose **all** of its excursions are intra-string.

Any string visited by this path is used in one continuous block of the path, from one outer endpoint to the other, allowing actual outside excursions with both ends on that string intervening. Indeed the only possible transition between the string and the rest of F is via one of these two endpoints. Each excursion by hypothesis stays between internal sites of its own string, and so returns to the same string. As the path is simple, and neither original pole is internal, no reentry through an already used endpoint is permitted. If it uses k_0 excursions on this string, their actual lengths are q_i and spans h_i. Its traversed rail length plus sum h_i is at least h by coordinate variation, even when visits are not monotone. Its total price for this block is consequently at least

    h + sum_i (q_i-h_i) >= h+k_0 Delta_r.

If the old path uses excursions on two or more strings, replace the full block on one of those strings with its actual unchanged rail. This strictly shortens the old path and retains an outside excursion on another string. The result stays simple, since all previously visited sites of that string were in the replaced block. If the path uses at least two excursions on just one string, choose one of those actual excursions, orient it consistently from the entering towards the exiting string endpoint, and use the two ordinary complementary rail flanks instead of the full block. This has price exactly h+(q_i-h_i), strictly less than the old block. Its real excursion is from the original path; it cannot hit the new rail internally and no other excursion is installed. The resulting path is again simple and outside-visiting.

Therefore any first outside-visiting path of price m that has only intra-string excursions has exactly **one** excursion, regardless of m/a or W/a. More generally if every string visited in such a localized path has Delta_r>=D>0, a path with at least two excursions costs at least m+D, since the described replacement saves at least D while retaining an outside visit. In particular the assertion holds throughout the localized window [m,m+D0-1]. This extends Pass953's one-excursion transport: when the relative-gap condition fails, a truly minimal outside path needing several excursions must involve a passage with a contact outside these string interiors or a cross-string transition. We do not claim all paths lie in the localized class.

## 4. Exact compatible two-excursion identities on one string

Let two actual proper excursions have four distinct string contacts with spans [i,k] and [j,l], and respective gains delta1=q1-(k-i), delta2=q2-(l-j). Require disjoint open supports; this is automatic for different actual owners. For i<k<j<l, the two forward substitutions on an attaining low witness through the string give one actual price r+delta1+delta2. For i<j<k<l, take the first excursion, traverse the rail from k backwards to j, then take the second excursion and remaining rail. This gives exact actual price

    r + delta1 + delta2 + 2(k-j).

For nested i<j<l<k, the outer and inner excursions with the two disjoint string segments joining their near-side ends form an actual internal cycle of length delta1+delta2+2(k-i). In the interlacing case the two disjoint outside rail segments similarly form a cycle of length delta1+delta2+2(l-i). Hence in either nested or interlacing case the total span of the union, H_s, forbids

    delta1+delta2+2H_s = power of two.

All path gains here are charged through the same exact r, and their bank intervals really contain [r+gain+l,r+gain+u]. At any power T, including the next scale after the first-high window, the interlacing overlap 2(k-j) must avoid [T-r-u-delta1-delta2, T-r-l-delta1-delta2]. These finite geometric restrictions can be applied to a family of actual near-high arcs; no pair of independently possible paths in the same owner is assumed disjoint. The reversal identity is consistent with Euclid's new OpenFan proof, but serves here on the genuine latest-age locking strings with exact phase.

## 5. Legal all-subset contraction of ordinary lock edges

Assume D0>2 (as in the real bank window), so every actual vertex outside F has at most one neighbor in F. Work with the true minimum H, not a damaged test. Choose arbitrary internal edges joining consecutive ordinary lock vertices in the strings. Every nonempty subset A of these edges can be contracted simultaneously, including adjacent chosen edges (this need not be a matching). The contracted blocks are actual consecutive strings of locks. No outside vertex of F has two incidences to one such block, by degree two in F and distinct true string endpoints. No outside vertex off F has two F incidences, by Pass953. Two blocks inside F have at most one joining edge. Thus all external incidences are retained without parallels. A block of v vertices has degree after contraction at least 3v-2(v-1)=v+2, since locks were not original defects. Other degrees and the at-most-one-bivalent allowance are preserved. Every contraction strictly reduces original order.

Every new simple cycle lifts by inserting the unique original segment between its two incident edges at each visited block (trivial if at the same original site). The lift is simple and its price is the quotient price plus exactly the number of contracted edges it uses. Conversely an original cycle projects to a simple cycle precisely if its sites in any one contracted block form at most one consecutive run on that cycle (and projected length is at least three). This removes the earlier geodesic matching restriction of Pass858 in this specific physical geometry.

For a T-crossing witness in the guaranteed bank interval [l,u], let its original lifted receiver price be p and j the number of contracted edges in this lifted path. Then the new path price is p-j and for some actual bank price b in [l,u], T=p-j+b. Dyadic avoidance demands j>=1; also p avoids [T-u,T-l]. Consequently

    T-l+1 <= p <= T-l+|A|.

If the old hull is closed to high paths (for example under the wide-gap guard with the sharpened Euclid SharpHull threshold), the lifted route visits outside; moreover if m>T-l+|A| then no such T-crossing witness using the guaranteed bank can exist. For a singleton contraction it must use an exact first post-window price T-l+1 and actually traverse that selected edge. If this first post-window class consists of localized one-excursion routes, their traversal inside any affected string is whole or a prefix/suffix complement of one missing interval. A selected edge omitted by every such route forces any comparison's dyadic witness into a different class (internal cycle, other dyadic or bank fringe outside the guaranteed interval, or a nonlocalized path if available). This is an exact physical hitting restriction. We do not exclude those other classes merely by selecting such an edge.

## 6. Scope

The exact access formulas, localized minimality of the first outside-visiting route, physical pair identities, and legal string contractions are finite deductions; only the last uses the true global minimum explicitly. These results restrict which real owner transitions remain possible, without an unrestricted bound on the number or lengths of strings. BC-WEAK, BC-STRONG and Erdős #64 remain open. [Controls](check_pass955.js) verify the formulas, physical gain bound, minimum-localized visit count, contraction simplicity and actual path lifts on deterministic artificial graphs; [receipt](check_pass955.txt). No artificial graph is asserted to be a true minimum.
