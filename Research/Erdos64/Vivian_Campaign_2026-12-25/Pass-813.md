# Pass 813 — fixed-window expansion at actual cycle activation, charged at the full delay scale

**Status: a fixed additive-layer growth criterion and an activation theorem; still not uniform all-root fixed-block expansion.** The earlier Pass 812 charged the W-side geodesic at its original radius R and allowed another R layers after the exterior return activates. We can instead charge the entire real cycle, including the return path's climb to its actual activation depth. This gives a stronger volume bill proportional to the activation depth itself, even when that depth is arbitrarily greater than the original R. The additional window can be a fixed number of layers for any specified growth factor. The only analytic input is Pass 806's uniform weak block-path theorem with the explicit finite-test dependency; no disputed quantitative power estimates or signed-distance slope are used.

## 1. A general fixed-window physical path-bank criterion

Let H be the actual 2-connected dyadic-free comparison minimum, of order n≤2N and at most one original low site. Fix any root o and radius r. Set W=B_r(o) and w=|W|. Suppose W contains m mutually vertex-disjoint actual paths, each contained in one actual nonbridge block of W, of total vertex order S. (Disjoint actual cycles can be opened at an edge.) Then for **every** integer K≥0 and every fixed γ>0,
\[
      S \le \gamma V+C_\gamma\left(4+m+\frac{V}{K+1}\right),
           \qquad V=|B_{r+K}(o)|.                                \tag{1}
\]
To prove this, choose a cut j∈[r,r+K] whose actual last sphere has size at most V/(K+1), by averaging. Every original nonbridge block of W is a 2-connected subgraph of B_j and is consequently contained in some actual nonbridge block of B_j. In particular the original paths remain a disjoint bank in actual nonbridge blocks. The actual low count of B_j is at most 1+|S_j(o)|, since all other sites retain their H-stars. The comparison-order term |B_j|/N≤2; apply [Pass 806](Pass-806.md). If j exceeds the eccentricity, the shell is empty and B_j is simply H, which causes no exception.

**Corollary.** For any fixed α>0 and M≥1 there are absolute positive δ and K,w_0 (depending on α,M and the finite tests; independent of H,N,r) with the following property. If w≥w_0, S≥αw and m≤δw, then
\[
                              |B_{r+K}(o)|>Mw.                  \tag{2}
\]
Indeed, on denying it, choose γ<α/(4M), then δ sufficiently small and K sufficiently large that C_γδ and C_γM/(K+1) are each less than α/4, and finally w_0 large enough for the constant error. Equation (1) becomes impossible. This is an unconditional **structural fixed-window expansion criterion** at any root: a macroscopic disjoint bank supported on relatively few actual nonbridge paths triggers arbitrary fixed-factor growth in a fixed additive number of layers.

No claim is made that every ball has such a bank. For example a long serial bridge/block route contains a long geodesic but that geodesic is not one block-contained path; splitting at the actual articulations can make m large. That is exactly the remaining obstruction.

## 2. A localized version for an arbitrary actual long cycle

One can use the same estimate for a cycle already present in a connected larger host assembled from a base region W and a single exterior component C. Assume H is as above, W is any connected proper induced region with q H-exposed sites, and C is a component of H−W. Let Z be an **actual** simple cycle in W∪C whose W-side path and C-side passage intersect only at their end contacts. Let σ be the maximum H-distance from root o of any vertex of C∩Z; assume W is already included in the host regardless of its distances. Fix any integer K≥0 and put
\[
                    V=|C\cap B_{\sigma+K}(o)|.
\]
For every j≥σ the actual induced J_j=H[W∪(C∩B_j(o))] contains the entire Z. The low count of J_j is at most 1+q+|C∩S_j(o)|: lost neighbors of W occur only at its exposed sites, and C has no neighbors outside W∪C; only the last C-sphere can lose adjacencies. Choose j∈[σ,σ+K] with that sphere size ≤V/(K+1). Open Z at any one edge to get a physical path of vertex order |Z| in a single actual nonbridge block of J_j. Applying Pass 806 gives the exact form
\[
         \boxed{|Z|\le\gamma(|W|+V)
                      +C_\gamma\left(5+q+\frac{V}{K+1}\right)}
                       \qquad(\gamma>0\text{ fixed}).           \tag{3}
\]
This uses the **whole cycle** including the exterior passage, not merely the W-contained part. No upper bound on the passage length is required. The exterior part of the volume is counted only inside C.

## 3. At the first real return activation, the delay itself is charged

Use Pass 812: fixed A≥1, large completed R with |B_R(o)|≤A(R+1); pick sparse cut r∈[R/4,R/2], W=B_r(o), |W|≤A(R+1), q≤32A, boundary contacts u,v and one component C of H−W so that D=dist_W(u,v)≥c_A R. The complement supplies an actual u,v path avoiding all other W vertices. Let σ be its minimum achievable maximum H-depth among all such paths through C, and take a path P attaining it. Both ends have depth exactly r since they are exposed sites of a true ball. At some vertex P reaches depth σ. Distance is 1-Lipschitz along every actual path, so
\[
                              |E(P)|\ge 2(\sigma-r).
\]
This is valid without treating P as a shortest path or equating its length to its activation depth. Join P to a fixed shortest actual u,v path in W. The resulting physical simple cycle Z satisfies
\[
             |Z|=D+|E(P)|\ge c_A R+2(\sigma-r)
                         \ge c_A^*(R+\sigma+1)                 \tag{4}
\]
for some fixed c_A^*>0, decreasing it if necessary. Indeed if σ≥R then 2(σ-r)≥σ, and if σ<R then D≥c_A R is already comparable to R+σ+1. This is the key improvement over charging only the old W geodesic when σ≫R.

Fix any desired factor M≥1. Write Q=R+σ+1. Combining (3)–(4), assuming for contradiction V≤MQ, and using |W|≤AQ and q≤32A gives
\[
    c_A^* Q\le\gamma(A+M)Q+
                               C_\gamma\left(5+32A+\frac{MQ}{K+1}\right).
\]
Choose γ<c_A^*/(4(A+M)), then K sufficiently large (a fixed integer depending only on A,M and the finite tests) so that C_γM/(K+1)<c_A^*/4. For all R large enough, the constant term is also less than c_A^*Q/4, since Q≥R. Contradiction. Thus we have proved the following uniform event-triggered growth theorem:

> For each fixed A,M there exist absolute K=K(A,M) and R_0=R_0(A,M), such that for every completed near-linear R-ball with R≥R_0, the single selected exterior component and its first actual activation depth σ satisfy
> \[
>                    |C\cap B_{\sigma+K}(o)|> M(R+\sigma+1).      \tag{5}
> \]
> The component and σ are chosen once, from the attachment geometry of Pass 812, independent of the desired factor M.

In particular one may diagonalize M to select increasing K_M and R_M. Within any prescribed window that itself tends to infinity with R (for example the original R-layer window of Pass 812), the reached component volume divided by R+σ+1 tends uniformly to infinity. This strengthens Pass 812 both in the denominator (full delay scale σ) and, for fixed target factor, in the window length (constant K rather than R).

## 4. What it means for sustained slow radial growth

If, at first activation, the actual root ball also obeys a fixed near-linear bound |B_σ(o)|≤A'(σ+1), (5) with M>2A' implies
\[
                    |B_{\sigma+K}(o)|>2|B_\sigma(o)|.
\]
More generally use any fixed desired multiplier in place of 2. Thus a fixed number of layers at the **activation event** must contain a doubling or larger growth; postponing activation merely increases the volume owed, rather than lowering the growth bill. If σ+K passes the eccentricity, the result is read with the actual saturated final ball: growth must have occurred no later than K layers. It does not imply growth beyond the eccentricity.

There is also a direct diagnostic via (1): in any completed ball that grows only by a fixed bounded factor over K layers, every large disjoint bank of block-contained paths must pay a linear number of separate path components, once K is chosen sufficiently large in terms of the desired bank fraction and volume multiplier. In particular, a long actual cycle of length comparable to the original ball order cannot quietly arrive while that ball continues near-linear growth over the next fixed window.

The caveat is important: we have not proved that every near-linear ball's return activates **within** a fixed number of further layers, nor that every ball contains a macroscopic small-component path bank. The possibility of many successive delayed connections, or a remote dense receiver, still prevents a uniform all-root fixed-k,ε theorem. No new numerical vertex/radius bound or unrestricted ceiling follows. The present gain is that the full delay carries an arbitrarily large proportional bill whenever it finally resolves, at that very radial scale and within a fixed additive window.

## Reproducibility

[Deterministic actual-geometry controls](check_pass813.js) extend the Pass 812 fixtures: compute the minimum attainable maximum depth of a genuine exterior passage in the selected component, verify its physical altitude bill, lift the real cycle, and check the exact cutoff-layer exposure terms. [Receipt](check_pass813.txt). Synthetic fixtures are not claimed dyadic-free or representative of genuine counterexamples; these checks test the physical geometry independently of the finite-test path dependency.
