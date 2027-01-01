# Pass 812 — one complementary component must pay for a thin radial ball

**Status: general attachment geometry and uniform qualitative activation-volume theorem; no numerical unrestricted floor/ceiling change.** Pass 808 forced delayed full-star chains; Passes 810–811 strengthened signed return reserves. Here a small real boundary and a long block-tree route force a pair of far-apart boundary contacts joined through a **single actual exterior component**. Once that component's return activates radially, it must have supplied superlinear volume within the next original-radius-sized window. This volume is measured in the identified component alone, not in other unrelated parts of the graph. The proof of the volume bill uses only Pass 806's finite-test weak path estimate; the additional signed price statement uses Pass 811.

## 1. A physical attachment-gap lemma

Let H be a finite simple 2-connected graph, W a proper connected induced vertex region of H, and Y⊆V(W) its exposed sites (vertices with at least one neighbor outside W), with q=|Y|. Let s,t be distinct vertices of W. Suppose the route from s to t in the actual block/site incidence tree of W traverses k block centers (bridges count as blocks). Its k−1 intervening real vertices are actual distinct cutvertices of W. Every W-path between s,t visits them in order.

Project each site y∈Y onto the unique incidence-tree route from s to t: its projection is the first site or block-center node of that route encountered from y. In particular a projection is not assumed to be an original graph vertex. There are at most q distinct projection nodes. Deleting those nodes from the route leaves at most q+1 gaps; at most q of the k−1 intervening real cutvertices have themselves been deleted. Therefore there is a gap containing at least
\[
                   g=\left\lceil \frac{k-1-q}{q+1}\right\rceil
\]
intervening real cutvertices, whenever this expression is positive.

Choose such a gap and one of its cutvertices x. None of the exposed sites projects onto x. By 2-connectivity of H, every component of W−x must contain an exposed site distinct from x: otherwise that component would have no edge to the complement of W or another component of W−x, and would be separated in H−x (which also contains the nonempty complement of W). It follows that W−x has exactly two components, the ones containing s and t. Indeed any third component would have exposed sites projecting exactly onto x. The incidence-tree route is used here only to classify actual components after deleting the original articulation x.

The actual H−x graph is connected. Any simple s,t path there must at some stage pass from the s-side component of W−x to the t-side through the open exterior of W. In particular there are two real exposed sites u,v on opposite sides of x and a simple u,v path whose entire open interior belongs to one component C of H−W. Since their projections lie outside the selected gap, on opposite sides of it, the actual u,v block route in W contains **every one of the gap's g cutvertices**. Thus
\[
        \operatorname{dist}_W(u,v)\ge g+1.
\]
The path through C avoids all other vertices of W. This is a real exterior connection, not a virtual edge or the concatenation of several different exterior components. All statements in this section are exact graph geometry and do not require dyadic avoidance or any minimum-degree assumption.

## 2. The component-specific volume charge

Now H is the true 2-connected dyadic-free comparison minimum of order n≤2N and at most one original low site. Let W, C, u,v be as above and set D=dist_W(u,v). The induced graph J=H[W∪C] has at most 1+q low sites: a site of C has every H-neighbor either in C or in W, and only the exposed sites of W might lose neighbors. Take a shortest actual u,v path in W and any actual exterior u,v passage through C. Their union is a physical simple cycle in J. In particular the W-path is contained in one genuine nonbridge block of J, even if J has many cutvertices elsewhere.

Apply [Pass 806](Pass-806.md) to this one path in J. For every fixed γ>0,
\[
                D+1\le\gamma (|W|+|C|)
                          +C_\gamma(5+q) .                    \tag{2}
\]
Here |J|/N≤2, and the harmless constant covers the original low and one test path. This holds for **any** exterior component serving this particular attachment pair, not only the component initially selected. It holds equally for any other pair of far-apart exposed sites with a real single-component exterior passage.

If |W| is large, q bounded and D a fixed positive fraction of |W|, then (2) proves |C|/|W|→∞ uniformly. For any proposed fixed ratio K, choose γ sufficiently small compared to D/|W| and K, then the bounded-site error is absorbed above a fixed threshold. More generally the displayed inequality quantifies the exposure loss for variable q. There is no absolute rate of divergence claimed.

Notice the distinction from the earlier all-host path calculation: an individual thin region now forces its large returning mass to sit in **one identified complementary component**, irrespective of the size or number of the other exterior components.

## 3. Thin completed balls have far attachments in one exterior component

Fix A≥1. Suppose v is any root of H and R is a sufficiently large completed integer radius with
\[
                         |B_R(v)|\le A(R+1).
\]
By averaging choose an integer r∈[R/4,R/2] with |S_r(v)|≤32A. Let W=B_r(v); its H-exposure q is at most 32A. Its size is between r+1 and A(R+1), and its local low count is at most q+1. It is proper and connected. Choose t∈S_r(v); dist_W(v,t)=r. The block-route argument of [Pass 811, §3](Pass-811.md), or directly the trimmed weak path estimate, gives
\[
                   r\le\gamma |W|+C_\gamma(4+q+k),
\]
where k is the number of actual blocks on the v,t block route. Choose a fixed γ sufficiently small in terms of A. Since r≥R/4 and q bounded, k≥κ_A R for all sufficiently large R. The attachment-gap lemma gives exposed u,v' and one actual component C of H−W with a real exterior passage and
\[
                          D=\operatorname{dist}_W(u,v')\ge c_A R
\]
for some fixed c_A>0. The notation v' here is a boundary contact, not the original root v.

By (2), for every fixed M there is a threshold R_0(A,M) such that |C|≥M(R+1) for R≥R_0(A,M). Equivalently there is a graph-independent function F_A(R)→∞ with |C|≥(R+1)F_A(R), for the component just selected. One can define it by diagonalizing fixed integer M and increasing thresholds. This is a **single-component superlinear obstruction** at an arbitrary root's near-linear ball.

By Pass 811 applied to W and the actual pair u,v', the W-menu also contains a full integer interval almost reaching both true extrema and having signed excess at least c'_A R. (Its hypotheses use |W|≤A(R+1), D≥c_A R, and local low count O(A).) Every exterior u,v' path avoiding the rest of W therefore has length greater than c'_A R, or the sum cycle interval would reach twice its minimum price and contain a power of two. This holds for each C supporting that pair, even though paths through different exterior components need not be mutually disjoint.

## 4. Superlinear radial volume paid at the actual activation depth

The volume bill can be localized to just the part of C reached when its return first becomes available. Let
\[
       \sigma=\min_{P}\ \max_{x\in V(P)}\operatorname{dist}_H(v,x),
\]
where P ranges over actual simple u,v' paths with open interior in the selected C, and v is the original root. This is finite, attained, and at least r+1. Fix one attaining P. It may have a long physical length; we do not equate that length with depth.

For any integer j≥σ, define the actual induced host
\[
                         J_j=H[W\cup(C\cap B_j(v))].
\]
It contains the simple physical cycle consisting of the chosen exterior passage and the fixed shortest W-path between u,v'. Each low site of J_j is either originally low in H, a W-exposed site, or an actual site in C∩S_j(v): every C-neighbor of an interior retained C-site at depth<j is retained, and all non-C neighbors belong to W. This uses only the one-Lipschitz property of graph distance and the literal components of H−W. For j beyond the eccentricity, the last sphere is empty and the host is already W∪C.

Set V=|C∩B_{σ+R}(v)|. Among the R+1 candidate integers j∈[σ,σ+R] some last C-sphere has size at most V/(R+1). Apply Pass 806 in that actual J_j to the one fixed W-path, known to be contained in an actual nonbridge block due to the cycle present. Then for every fixed γ>0,
\[
      \boxed{\quad D+1\le\gamma(|W|+V)
               +C_\gamma\left(5+q+\frac{V}{R+1}\right).\quad}    \tag{3}
\]
This charges **only the reached part of C**, not the entire ambient ball. In our near-linear-ball situation, D≥c_A R, |W|≤A(R+1), q≤32A. If V≤M(R+1) for any fixed M, choose γ sufficiently small in terms of A,M,c_A; the right side of (3) is then less than c_A R for all sufficiently large R. Hence there is a uniform graph-independent G_A(R)→∞ with
\[
                    |C\cap B_{\sigma+R}(v)|
                         \ge (R+1)G_A(R).
\]
In particular the earlier all-component statement follows without needing to examine C's entirety. This remains true if activation occurs so late that σ+R exceeds the eccentricity; then the bound concerns the full actual C.

## 5. The radial growth-versus-delay dichotomy

The region W, pair and component above are chosen once from the original thin ball, without reference to any proposed later growth factor. For any fixed T≥2 and M≥1, if the actual ball of radius TR at the same root still has size at most M(R+1), at large enough R the selected return **cannot** have activated by (T−1)R. Otherwise (3) would force superlinear volume within radius TR in the selected component alone. Conversely if σ≤(T−1)R then the ball of radius TR must exceed M(R+1), for every fixed M and sufficiently large R. Integer radii can be rounded down, with the same fixed constants.

We therefore obtain a uniform alternative beyond the first delay from Pass 808:
- If return activation is within a fixed dilation of the original thin radius, that dilation plus R contains superlinear volume.
- If radial growth remains near-linear through arbitrarily large fixed dilations, the **same actual single-component return** must be delayed by all of those dilations.

A small exterior component with a convenient connection cannot pay off the thin ball's obligation. Large or very remote exterior components are still lawful alternatives; we do not assert a fixed upper bound on σ/R. That is the next structural obstacle, especially when many thin balls must share one exterior component. The qualitative thresholds in (2)–(3) use the separate finite-test path theorem and are not numerical polynomial rates. This is not a proof of uniform fixed-block expansion, a new numerical radius floor, or an unrestricted order ceiling.

## Reproducibility

[Deterministic actual attachment geometry checks](check_pass812.js) construct synthetic 2-connected hosts, actual block-tree regions with both branching and serial shape, and literal exterior components. They test arbitrary terminal routes, projection-gap size, true separating contacts, real exterior segments and cycle lifts, and the exact low-site exposure account of truncated activation hosts. [Receipt](check_pass812.txt). The hosts are not claimed dyadic-free, and the controls do not certify the finite-test dependency.
