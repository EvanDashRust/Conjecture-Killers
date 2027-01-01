# Pass 809 — almost-full terminal menu and positive signed reserve in a thin serial chain

**Status: finite additive margin and uniform weak path bounds only; #64 remains open.** Pass 808 produced a long genuinely delayed chain inside any sufficiently large near-linear ball, with a linear consecutive interval of terminal prices. We can sharpen this to an interval whose endpoints miss the true extremes by **o(chain order)** and whose signed excess is positive and linear. This recovers a particular signed-margin conclusion, for chains with a positive density of original blocks, without using the disputed ordinary multiplicative margin or its quantitative power exponents.

## 1. General theorem on a block-rich full-star chain

Use a genuine connected two-ended chain Q of original blocks (bridges included), with distinct ends, full internal degrees at least three, and no original low site in its open part. Let w=|Q|<N, where N is the one-defect minimum, and suppose Q is dyadic-free. Write k for the number of its actual original blocks and assume
\[
                           k\ge\alpha w
\]
for fixed α>0. Let d,p be the least and greatest actual simple terminal path lengths between its ends. Then, uniformly for sufficiently large w in this comparison range, there is a full integer terminal interval [a,b] with
\[
             a=d+o(w),\qquad b=p-o(w),\qquad b-2a\ge c_\alpha w.
\]
The little-o is uniform: for any fixed tolerance the constants and cutoff can be selected using the explicit finite-test bounds of Pass 806. No rate of convergence is asserted. In particular the conclusion is not an arbitrary two-terminal multiplicative-margin theorem without the block-density premise.

### Block maxima are uniformly sublinear at this scale

All nonbridge blocks of Q are actual 2-connected bodies whose only possible low sites are their two chain contacts. Every other site has its full degree in the chain, and there is no off-chain branch in this chain definition. Each block order is below N, so both contact degrees in it must be two by the smaller comparison (if either were higher, the block itself would be a witness). Consecutive bridges cannot meet internally, since their common joint would be bivalent while the internal star is full. Therefore the number k_2 of nonbridge blocks is at least (k−1)/2.

Write d_j,p_j for the true min/max passage lengths of original nonbridge block j. Let U=max(1,max_j p_j). Apply Pass 806's uniform weak path estimate in each individual nonbridge block, to one longest actual terminal path, with its original two low sites. For arbitrary fixed γ>0 this gives
\[
                     p_j+1\le\gamma |B_j|+C_\gamma(1+2+1+|B_j|/N)
                              \le\gamma w+5C_\gamma.
\]
Thus U=o(w) uniformly as w grows: choose γ arbitrarily small, then the fixed cutoff sufficiently large to absorb 5C_γ. This uses the explicit finite-test no_lines dependency and not block_path_power. A bridge has unit length, already included in the definition of U.

### A small seed interval absorbs every other block

The sum of original block orders is at most 2w. Since k_2≥(αw−1)/2, at least c_α w of the nonbridge blocks have order at most a fixed K_α, by counting blocks larger than K_α by their order (choose K_α large enough). For sufficiently large w, U≤c_α w. Select **U** of those bounded blocks, where U is a positive integer. Each supplies two consecutive actual terminal lengths by the strict-sub-N [unit-passage theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/unit_passage.md#two-terminal-consequence). The selected blocks are disjoint in their open interiors, so these independent unit choices give a consecutive seed interval of width U. Its endpoints miss each of the true seed min/max sums by at most K_α U, since each selected block has bounded order.

For every remaining nonbridge block its maximum-minus-minimum is at most U. Add just its actual shortest or actual longest terminal passage to the current available interval. The two translated intervals overlap (or are adjacent); their union is an integer interval with its lower endpoint increased by d_j and its upper endpoint by p_j. Its width never decreases. These choices lift independently across the original serial block decomposition. Bridges simply translate by their physical unit price. Thus after all additions the true terminal menu contains [a,b] with
\[
              0\le a-d,\quad 0\le p-b\le K_\alpha U,
              \qquad a-d\le K_\alpha U=o(w).
\]
This explicitly constructs the interval by actual simple passages, not by treating arbitrary overlapping length choices as independent.

### A linear signed margin from the finite additive margin alone

The [finite three-edge comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md) gives \(p_j\ge2d_j+3\) in every nonbridge block here. Every bridge contributes −1 to maximum minus twice minimum. There are at most k_2+1 bridges, because consecutive bridges are impossible internally. True extremes add across the chain. Therefore
\[
                   p-2d\ge 3k_2-(k_2+1)=2k_2-1\ge k-2 .
\]
Pay the two interval endpoint trims just once:
\[
          b-2a\ge p-2d-3K_\alpha U
                 \ge\alpha w-2-o(w)\ge\tfrac12\alpha w
\]
for sufficiently large w. This recovers a uniform positive signed excess in this block-rich class using **additive** strict-below-N margin, not ordinary_margin or physical_circumference_power.

## 2. Application to Pass 808's delayed radial chain

For a true 2-connected minimum H of order n≤2N, if R is a completed radius, the actual length-R root geodesic and Pass 806 give \(R+1\le\gamma n+5C_\gamma\) for any fixed γ>0. Hence for each fixed A, n≥4A(R+1) when R is large enough, by first selecting small γ. Consequently \(N\ge n/2\ge2A(R+1)\), and a ball of size≤A(R+1) is strictly smaller than N even in the unrestricted order-minimum comparison. This supplies the strict order slack needed for the theorem above; the radius premise is essential.

Pass 808 in such a thin ball yields a delayed genuine full-star chain Q of at least c_A R blocks inside B_b⊂B_R, and \(w\le A(R+1)\). In particular k≥α_A w, w grows with R, and w<N. The preceding theorem applies. Its terminal menu contains an interval [a,b] occupying all except o(R) of its two extrema, with
\[
                         b-2a\ge c'_A R .
\]
For any real exterior bypass of length q, all lengths in \([q+a,q+b]\) are physical simple cycle lengths. In particular a bypass with q≤b−2a would force a power of two: then the interval reaches at least twice its minimum. Thus every bypass must be longer than this positive linear signed reserve, in addition to the geometric delayed-return restriction from Pass 808.

The stronger prize is the **actual nearly-full interval with linear positive signed excess**. It can be used for a chain region whose open vertices are private in a subsequent simultaneous forest/comparison construction. It neither licenses independent bypass choices nor asserts a uniform signed bound on arbitrary regions with few blocks. The remaining issue is still aligning the delayed returns from different physical chains or proving that their aggregate signed reserve cannot be absorbed by the ambient graph.

No polynomial radial growth or universal fixed-block expansion is asserted. This argument preserves a substantial signed tool at the user's thin-growth frontier without ignoring the Pass 804 qualification. It uses a direct finite additive margin and local unit change, and the uniform weak path estimate from the separate finite-test no_lines proof. No new numerical unrestricted radius floor or global order ceiling.
