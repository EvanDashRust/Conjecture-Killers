# Pass 814 — exact local separator bill and all-root superlinear growth in the 3-connected minimum branch

**Status: rigorous graph separation counting plus a qualitative radial theorem for the 3-connected branch of the true minimum.** This isolates a genuine obstruction to extending Pass 813 to every ball. Large near-linear balls in a true minimum necessarily sit amid quadratically many real two-vertex cuts, with an ordered chain of actual separating sites. In the 3-connected branch there are none of these cuts, and the finite-test weak path theorem then proves all-root superlinear radial volume, without an activation-timing hypothesis. The branch with a genuine bivalent defect need not be 3-connected. No numerical unrestricted radius/vertex floor or ceiling is changed.

## 1. An exact ordinary block bill in terms of two-vertex cuts

Let H be any connected 2-connected finite simple graph, and W a nonempty proper connected induced vertex region. Mark every W-exposed site and every site of W having degree below three in H, with extra marks allowed. Let Z be this set, z=|Z|. Define P_W as the number of distinct unordered pairs of actual vertices x,y in W such that H−{x,y} has a nonempty component contained in W−Z. Such a pair is a genuine two-vertex separator of H: the nonempty complement of W lies outside that component. We count pairs, not the number of components they cut off.

For |W|≥2, 2-connectivity implies at least two exposed sites; z≥2. Let b_W count the actual blocks of W, bridges included. Then
\[
                  \boxed{b_W\le 3z-5+2P_W.}                   \tag{1}
\]
In particular if H is 3-connected, with Z just the actual exposure, q=|Z|, then \(b_W\le3q-5\). This bound does not depend on maximum degree, size, radius, or dyadic avoidance.

**Proof.** Build the ordinary actual block/site incidence tree of W (one center per block and one node per real site). Prune unmarked leaf nodes to the minimal tree T containing Z. Every original center and every actual articulation remain: an omitted branch with a block would attach to the rest at a single actual site and have no exposed open site, contradicting 2-connectivity of H. Equivalently this is the marked-hull argument of Pass 794/806; no quantitative path estimate enters it. Every T-leaf is a marked real site, and every block center has degree at least two in T. The number of branching T-nodes (degree≥3) is at most z−2.

Consider a nonbridge center B with T-degree exactly two. Its two actual neighboring sites in T are x,y. Every other real site of that block is outside the hull, and thus is unmarked, belongs to no other block and has no H-neighbor outside B. Because a nonbridge block contains at least three sites, removing x,y separates a nonempty part of B in W−Z from H−W. Its unordered contact pair contributes to P_W. Distinct such centers give distinct pairs: otherwise the incidence tree would have a four-edge circuit. Write a for the number of these degree-two nonbridge centers, so a≤P_W. All remaining nonbridge centers are branching. Their count together is at most z−2+a.

Call special nodes the marked real sites, all branching nodes, and those a degree-two nonbridge centers. Their total number is at most 2z−2+a, and all T-leaves are special. Suppress ordinary degree-two nodes to decompose T into at most 2z−3+a special-to-special segments. Every bridge center lies in a segment (a bridge center has degree two; it is not special). A segment cannot contain two bridge centers: with no intervening special center, the consecutive bridge centers would meet at an unmarked degree-two actual site. All its incident block centers remain, so it would have degree two in H, contrary to the mark rule. Thus there are at most 2z−3+a bridge blocks. Add the two block counts to obtain (1). The singleton W has b_W=0 and requires no formula.

This also applies when H itself has two-vertex cuts but a particular W contains no separated open component of the stated kind: 3-connectivity of the entire graph is not necessary for the local estimate.

## 2. A radial two-cut alternative from the finite-test path bound

Now H is the true dyadic-free 2-connected minimum of order n≤2N with at most one original low site. For any proper connected induced W and distinct s,t in W let d=dist_W(s,t); w=|W|. Mark actual exposure and the original low site if present, so the W-low count is at most z. Use the local splitting form of Pass 806/808 on a shortest physical s,t path: for any fixed γ>0,
\[
                  d+1\le\gamma w+C_\gamma(2+z+b_W).
\]
Substitute (1) and absorb fixed coefficients:
\[
             \boxed{d+1\le\gamma w+C'_\gamma(1+z+P_W).}          \tag{2}
\]
All constants come from the separate finite-test weak path result, not the disputed uniform power estimates or signed margin. Thus any sparse-exposure near-linear region (d comparable to w) must contain linearly many actual two-vertex cut pairs of the specified kind. Conversely the absence of such cuts gives a stronger distance bill than an unqualified block-spanning path estimate alone.

## 3. A quadratic count on a real ordered separator gap in any thin ball

Fix A≥1 and suppose a completed integer radius R of root o is sufficiently large with |B_R(o)|≤A(R+1). Select r∈[R/4,R/2] with last sphere size ≤32A, let W=B_r(o), and mark all exposed sites and the original low site if in W. Then z≤32A+1. Choose t∈S_r(o). The actual incidence-tree route between o,t runs through k blocks. As in Pass 811/812, trim the individual physical block passages on a shortest path and use the weak path theorem: \(r\le\gamma |W|+C_\gamma(4+z+k)\). Choose γ sufficiently small in terms of A, then R large, to get k≥κ_A R.

Project all z marked sites onto the o,t incidence route exactly as in Pass 812. Removing the distinct projections leaves at most z+1 gaps, one containing
\[
             g\ge\left\lceil\frac{k-1-z}{z+1}\right\rceil
                       \ge c_A R
\]
actual internal cutvertices of W in their unique path order. Name them x_1,...,x_g. No marked site projects into this open gap.

For **every** i,j with j≥i+2, delete the two actual vertices x_i,x_j and consider the W-component containing x_{i+1}. It is nonempty, and is confined to the middle branch of the original incidence route. Every real site in that component has its route projection between x_i and x_j: a W-path to a site whose projection is outside would have to traverse one of the two deleted articulations. Thus none of its sites is marked. In particular it has no H-neighbor outside W and contains no original low site. It is an actual component of H−{x_i,x_j}; the nonempty exterior of W is not in it. Consequently **every one of these distinct pairs is a genuine H-separator counted by P_W**, and cuts off an actual component avoiding the possible global bivalent defect. We get the stronger thin-ball conclusion
\[
                  \boxed{P_W\ge \frac{(g-1)(g-2)}{2}
                               =\Omega_A(R^2).}                \tag{3}
\]
This is not merely a count of abstract cut labels or repeated appearances of one articulation. The g underlying sites occur in a single physical block route, so all the pairs are genuine ordered two-cut obstructions. For small g the statement is read as the corresponding empty family (we use sufficiently large R). This isolates a concrete global series-type structure forced at any root of a large near-linear ball. It makes no cubic or maximum-degree assumption.

Subchains between disjoint cut pairs cut off pairwise disjoint open middle components. By 2-connectivity each such component meets both of its actual ends; since its middle contains an articulation on the W-route, a path between its ends avoiding that articulation must run outside its open part. This supplies genuine two-ended private regions and real exterior bypasses for further use in the simultaneous reserve theorem of Pass 810. It does not guarantee that the bypasses avoid all other subchain interiors, so the stronger Hall allocation is not automatic.

## 4. Every root is superlinear in a 3-connected comparison minimum

If H is 3-connected then P_W=0 for all W, so (2) gives
\[
                         d+1\le\gamma w+C'_\gamma(1+z).
\]
Alternatively (3) immediately contradicts 3-connectivity when there is a sufficiently large near-linear completed ball. For clarity, use the direct distance argument: for each fixed A, take the sparse cut r and W of §3. Then r+1≥(R+1)/4, w≤A(R+1), and z≤32A. Choose γ<1/(8A); the fixed boundary error cannot accommodate the remaining distance for all sufficiently large R. Therefore, for each A≥1 there is an absolute R_A (from the finite tests, no dependence on H,N or root) such that
\[
               |B_R(o)|>A(R+1)
                    \quad\text{at every completed }R\ge R_A
                    \text{ and at every root }o.
\]
Diagonalizing fixed increasing choices of A gives a uniform graph-independent F(R)→∞ with
\[
                          |B_R(o)|\ge(R+1)F(R)
                   \quad\text{for all roots and completed }R.  \tag{4}
\]
This is genuinely all-root superlinear growth in the 3-connected class, without a condition on the timing of delayed activation. No numerical exponent for F is proved.

It applies in particular to the **no-defect branch of the actual lexicographically least one-defect minimum**, which is cubic and 3-connected by Mabel's [serial reassembly, first section](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/serial_reassembly.md#the-branch-without-a-bivalent-vertex). That argument uses the actual tie-break preferring a bivalent vertex after minimizing order and size; we do not assert 3-connectivity of every arbitrary cubic dyadic-free graph. The genuine-defect branch remains distinct and may contain the ordered two-cuts of (3). The same local argument works in any class of rooted regions in which the count P_W of such cut pairs is bounded by a fixed multiple of the exposure; that is a conditional path to extending (4).

The unrestricted question now has a sharper structural formulation: at any root whose growth stays near-linear to a large scale, there must be a long ordered two-cut corridor with quadratically many separators avoiding the sole defect. If the genuine-defect structure can bound or eliminate these chains, all-root superlinear radial growth follows as well. This is not yet the universal fixed-block doubling law or a finite unrestricted counterexample ceiling.

## Reproducibility

[Deterministic geometry controls](check_pass814.js) extend Pass 812 using a projection-marked simulated defect and test each pair of separated actual cut sites in a gap by connected-component search after deleting the two sites. They additionally construct actual 3-connected graphs from K4 by adding a new site with at least three earlier neighbors, independently confirm 3-connectivity, sample connected proper induced regions and count actual Tarjan blocks. [Receipt](check_pass814.txt). Test graphs are synthetic and are not claimed to avoid dyadic cycles; this checks the separator geometry and exact block bill, not the finite-test path dependency.
