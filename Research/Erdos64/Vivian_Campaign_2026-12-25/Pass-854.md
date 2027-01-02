# Pass 854 — Operation Leviathan: exponential cutoff, pure expensive owners, and the tail limitation

**New direct answer to Phase III §VI.** Replace the non-effective cheap-body signature count in Pass 852 by Mabel's evaluated deletion-charge/ancestor-tree bound. This is stronger than just controlling a whole proper-passage maximum: a component is cheap whenever **some bipartition** of its actual labels has bounded crossing prices. A noncheap owner therefore offers a long real proper passage at *every* one of its contacts. We also derive the precise compatible-increment obstruction and quantify what the current cutoff bounds do, and do not, imply. BC-WEAK and BC-STRONG remain open.

## 1. Effective cheap-body replacement without a signature catalogue

Use the setup of [Pass 852](Pass-852.md): actual receiver arc G in true minimum H, two real labels, exterior bank with full physical interval [l,u] of actual prices, W=u-l and E=u-2l≥0. Let Q0 be a shortest real terminal path of length d. All components Z off Q0 in G have at least two distinct actual contacts (otherwise a cutvertex of H). For any distinct contacts x,y every proper passage through Z has price at least their geodesic coordinate separation. Define
$$
 \kappa_Z=\min_{\varnothing\ne A\subsetneq B_Z}
       \max\{p:\ p\text{ attained by a proper passage from }A\text{ to }B_Z-A\}.
$$
Call Z cheap at integer K≥2 if \(\kappa_Z\le K\); let b_K count distinct actual Q0 sites adjacent to an owner with \(\kappa_Z>K\). This is **stronger** than Pass 852's requirement of bounded entire proper maximum. We deliberately retain components with arbitrarily large same-side prices if their cross-price cut is cheap.

Use [Mabel radial_return §§1–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/radial_return.md). The deletion charge for every proper nonempty T is \(\sum_{v\notin T}|N(v)\cap T|/(d_H(v)-r_v+1)\ge1\), \(r_v=3\) or 2 at original q. A rooted forest on the deleted region with ancestors comparable at each edge and at most D vertices per root path yields order ≤b(4^D−1) for b distinct exterior sites. The proof is the exact minimum-order deletion charge and a factor-four recursion. Fold the two sides of a cheap label cut into two formal labels and add their edge **for the tree-depth argument only**. This auxiliary graph is 2-connected and maximum terminal path price at most K. Its ancestor tree has height at most K edges, with the terminal labels the first two vertices, so the ordinary region inherits depth ≤K−1 vertices. No cycle in the folded graph is interpreted as an actual H cycle. The resulting global bound for any actual exterior set S and all such cheap components is
$$
 |S\cup X|\le L_K|S|,\qquad L_K=4^{K-1}.
$$
It applies to any subfamily as well. This is an unconditional finite-input minimum-order theorem, not a guarded exponent claim. In particular it replaces \(1+2^K W_K\) from Pass 852 by an explicit single exponential, no bound on arities or individual physical orders needed.

Retain in Y all Q0 sites and all cheap Z, with their true edges. As in Pass 852, the real block tree of Y is precisely its s-to-t chain: every interior site off Q0 has its full H star; any cutvertex component missing Q0 would disconnect H. Every retained Z lies wholly in one nonbridge block (cutvertices of Y are on Q0). Its contacts lie on that block's actual Q0 segment. In a nonbridge block J of Y with shortest Q0 subsegment price d_J, apply Mabel's bound to S equal to this subsegment. All selected components in J are actual components of H−S (their entire contacts lie in S), and they are cheap with the same cut. Thus
$$
                  |V(J)|\le 4^{K-1}(d_J+1).
$$
This holds even when a component's contact span is arbitrarily many sites before the cut is selected. No bound on the number of repeated incidence edges has been assumed.

## 2. Stronger pure expensive exposure and explicit cutoffs

Let b_J count expensive-exposed or original q sites internally in a chain block, not its two chain ports; \(\sum b_J\le b_K+1\). Choose the separately audited weak path input of Pass 806 with \(\gamma=1/(2L_K)\); then exactly as Pass 852,
$$
 d_J\le C_K(1+b_J),\quad C_K=\lceil12C_{1/(2L_K)}+2\rceil,\qquad
 K'_K=\lceil L_K(C_K+1)\rceil.
$$
The weak-theorem \(C_\gamma\) remains an unknown uniform finite constant, but the structural dependence \(L_K\) is now explicitly \(4^{K-1}\), not an unspecified minimum signature size. A clean ordinary block has maximum ≤K'_K. Absorb its complete actual menu into the bank once W≥K'_K; other blocks and bridges stay at their exact Q0 prices. The Pass 852 algebra is unchanged with the new cheap test. Thus
$$
 \boxed{d\le(C_K+4)^2(b_K+1),\qquad E<(2C_K+3)(b_K+1).}
$$
For each one of these exposed sites and each incident noncheap owner the graph on contacts with edges given by a proper price>K is connected: otherwise its disconnected component and complement would be a cheap cut. In particular the specified exposed contact itself has such a long actual passage. This strictly strengthens the expensive-owner statement of Pass 852. A high proper maximum elsewhere in its owner is no longer sufficient to call this contact expensive.

**Guarded quantitative variant.** If Mabel's separately guarded power-path input of radial_uniform_all is used with exponent \(0<\delta\le1/4,\ \beta=(1-\delta)/\delta\), the block-path count yields
$$
 d_J+1\le C_\delta [L_K(d_J+1)]^{1-\delta}(1+b_J+2)^\delta,
 \quad C_K=O_\delta(L_K^\beta),\quad K'_K=O_\delta(L_K^{1/\delta}).
$$
These estimates are conditional on the actual uniform power theorem, not an attempt to absorb N as a constant. One obtains at once \(b_K+1\gtrsim_\delta d\,4^{-2\beta(K-1)}\).

There is also a factor-two improvement in this exponent using the guarded connected signed-distance input [label_detour §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/label_detour.md#1-statement-and-price-input). For ordinary strict-sub-N blocks with both terminal degrees two, its interval excess estimate implies an absolute \(\xi>0\) with \(p-2d\ge2+\xi d\). Indeed when p≥3d the gap is at least d, while when p<3d choose signed tolerance γ/6 and use low count 2 to give p−2d≥γd/2−C. For all sufficiently large d this pays \(2+\xi d\), and the finite additive ordinary margin ≥3 covers the remaining bounded d after decreasing ξ. Constants depend only on the guarded input, not N or the block.

Writing g for clean block count, \(D_g=\sum_{\rm good}d_J\) and c for fixed damaged and bridge cost, Pass 852 gives \(c\le g+(2C_K+2)(b_K+1)+1\). The refined margin and actual signed interval yield
$$
 E+g+\xi D_g<(2C_K+3)(b_K+1),
 \qquad
 d=D_g+c\le O_\xi(C_K)(b_K+1).
$$
Therefore with **both** the guarded power and proportional signed inputs, for W≥\(K'_K\),
$$
                  \boxed{b_K+1\gtrsim_{\delta,\xi}d\,4^{-\beta(K-1)}.}
$$
For instance if bank width W grows polynomially in d, choose \(K=\lfloor c\ln d\rfloor\) with c strictly below both the price-threshold and exposure exponents as appropriate. Then a polynomial number of actual shortest-path sites each possess a proper passage longer than this growing logarithmic cutoff. This condition on W is explicit; W need not grow as any specified power of d in the surviving remote receiver. Even if this polynomial relation fails, one may take K growing sufficiently slowly with W,d.

## 3. The exact compatible increment test

Because Q0 is geodesic, an actual proper ear between distinct positions i<j at price p gives a nonnegative increment \(\Delta=p-(j-i)\). Take a list of physically private ears on pairwise disjoint closed geodesic intervals with open interiors off Q0 and one another. Every sublist can be installed simultaneously on one actual terminal path by ordinary substitution. The fixed exterior bank is private. If positive increments can be reordered to obey
$$
             \Delta_i\le W+1+\sum_{j<i}\Delta_j,
$$
then the integer intervals obtained by taking or not taking each successive increment overlap or abut. They contain **every** cycle length in
$$
                     [d+l,d+u+\sum_i\Delta_i].
$$
In particular let T be the least power of two at least d+l (at least four; all these actual cycles have at least three edges). Original dyadic avoidance gives T>d+u and the strict inequality
$$
                     \boxed{\sum_i\Delta_i<T-d-u\le d-E.}
$$
The final inequality follows T<2(d+l), unless d+l itself is dyadic which was already impossible. Integer endpoints imply the sharper strict upper bound when appropriate. This proves the user's exact absorption test with no extra independence assumption. The upper bound concerns **only a genuine compatible family with the stated absorbability**, not the sum of extrema of every off-path owner. The pure expensive-contact result guarantees a long proper passage starting at each charged site; it does not guarantee absorbability or independent open interiors across those passages. Those missing assertions remain serious.

## 4. Why the improved tail still cannot settle the ring

Even with the strongest conditional cutoff result here, the guaranteed tail fraction decays exponentially in K. A finite mean price is fully consistent with such a lower bound at every fixed cutoff: for example a geometric integer distribution with a suitable fixed decay has a positive fraction above each K and finite mean. Summing these lower bounds by a discrete layer-cake identity gives at most a finite coefficient of d. It does **not** diverge and cannot contradict an exterior O_R(d) bound with unknown coefficient. Moreover Mabel's weighted exterior estimate concerns only components with bounded all-pair ratio and sufficiently large proper minimum, whereas the pure exposure may be supplied by tiny-minimum, high-ratio or many-contact owners; even the currencies are not the same until an appropriate partition/charging theorem is proved.

Thus the new evaluated exponential structural bound removes one non-effective source of cutoff dependence, and the guarded work gives an explicit exponential price/exposure law, but no integrated contradiction follows from those inequalities alone. To get one, need different geometric input: e.g. independent compatible increments across genuine geodesic intervals with charge ≥d−E, or one huge owner's internal shortcuts giving a strict replacement or actual descent preserving the exterior reserve.

BC-WEAK: **open**. BC-STRONG: **open**. Strongest class ceiling remains Pass 850's absolute bound conditional on bounded detour ratio. Actual removed escape: cheap local bodies (even if they have huge same-class prices) cannot explain most of the shortest receiver path. Additional effectivity and sharper exponent are conditional as marked. No absolute-series claim, uniform degree assumption, or macroscopic gap assumption is made.

[Controls](check_pass854.js) and [receipt](check_pass854.txt) verify the high-price connected-contact graph test, finite budget and sharpened conditional exposure algebra. These are finite identity checks, not proof of the imported guarded estimates.
