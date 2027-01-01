# Pass 703 — near-quadratic local amplification by single-articulation activation

1 January 2027 UTC. **Erdős #64 remains OPEN.** The new point is a substantial strengthening of [Pass 696's conditional radial amplification](Pass-696.md). To activate an actual clean two-ended multi-block region, it suffices to delete **one internal articulation**, not the whole open region. This improves the general amplification from the conditional exponent \(8/7\) to at least \(8/5\) for the original thinness range, and to a **near-quadratic local volume penalty** under a slightly stricter absolute thinness threshold, even with unbounded degree. It also supplies a genuine activation curve for the separating vertices of any actual BFS geodesic. This is not a uniform unconditional fixed-layer growth theorem.

## 1. Inputs and the exact comparison setting

Let H be a 2-connected order minimum in either the one-defect class or the full class, of order \(n\le2N\), with at most one original site of degree below three, where N is the enlarged minimum order. For the full minimum with a cutvertex use its two actual one-defect limbs, as in Passes 694–696; statements below are inside the chosen 2-connected graph, not across a virtual reduction.

Use the following written inputs, none numerically evaluated here.

* Mabel's [thin-ball construction](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/thin_balls.md). A thin ball of radius r and order \(m\le K r^{1+\epsilon_0}\), with absolute \(0<\epsilon_0<1/4\) small enough as there, contains an induced j-ball, \(r/2\le j<r\), with thin sphere \(O_K(m/r)\). Its clean multi-block chains \(A_i\) have full original interior stars, meet only at ends, and have genuine ambient exterior return paths. Number of chains \(h=O_K(1+m/r)\). Their positive consecutive-interval signed excesses \(E_i=(\max (b-2a))_+\) and numerical traversal weights \(w_i\le1\) satisfy
$$
                            \sum_i w_i E_i\ge c r.                \tag{1}
$$
Each dyadic weight class is an antichain of mass at most one. This is a geographic supply of actual serial regions; numerical weights need not be realized by disjoint simultaneous paths.
* The [signed Steiner forest theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/signed_steiner.md) and Pass 696's antichain localization: for any subcollection whose actual exterior paths exist within the enclosing induced ball of order M' and z low sites, the weighted sum of their positive excesses is at most \(C(z+\sqrt{M'\log(2+M')})\). No hypothesis of simultaneously usable exterior routes is needed.
* [Excursion cover §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/excursion_cover.md#1-statement): after deleting a vertices and b edges from an actual connected host of order \(\le2N\), z low sites, in a component of order w,
$$
              d_{\rm remaining}(s,t)\le
                   C(d_{\rm host}(s,t)+z+b+(a+b)^{1/3}w^{2/3}).
$$
For an actual connected subgraph F with measured low sites \(z_F\), [Pass 674, §1](Pass-674.md#1-excursion-transfer-without-a-degree-assumption) separately gives
$$
                  d_F(s,t)\le C\{d_G(s,t)+z_F+
                                     \sqrt{k w\log(2+w)}\},      \tag{2}
$$
where k is the number of excursions of an original simple shortest path outside F, with distinct consecutive-visit endpoints. For the component of a host after deleting just one vertex, \(k\le1\). This estimate counts the actual low sites of F; it is not a claim that deleting a high-degree vertex costs just one low site.
* The [all-scale disjoint path theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md) with absolute \(0<\delta<1\). In a local graph of order m', z low sites, a bank of k disjoint paths each in an actual nonbridge block has aggregate site count at most \(C m'((1+z+k)/m'+1/N)^\delta\). We may decrease δ at will. Use also the absolute linear edge bound from [Pass 693, §1](Pass-693.md#1-input-and-minimum-licenses) for dyadic-free physical graphs.

All assertions use actual undirected paths in H or its induced graphs. No product construction, change of minimum class, or unproved degree bound is introduced.

## 2. One articulation is enough to activate a genuine serial region

Let A be one of Mabel's actual multi-block chain regions, with real ends s,t, all open sites retaining their full ambient stars inside A, and a genuine internal joint x separating s from t *inside A*. Thus x is a physical vertex, not the center of a block-tree gadget. Suppose an induced ambient ball contains all of A.

**Exact exterior-path lemma.** Any simple s–t path in this ball avoiding x is an exterior path with no open vertex of A and no edge of A.

Proof: a path beginning at s and entering the open region can leave it only through s or t, since all open stars are retained. A simple s–t path cannot return to s; it would have to reach t within A, which is impossible without x. If it begins in the exterior, it cannot later enter the open region before reaching t, because its only entrances into the region are s and t. There is no direct s–t edge of A in a genuine multi-block chain. The claimed equivalence follows. Conversely an exterior path trivially avoids x. This applies to every internal articulation of the chain, without a degree condition at that articulation. \(\square\)

Consequently in the activation analysis we can remove **one vertex x**, of our choosing among the real internal chain joints, and use the intrinsic excursion inequality in the actual remaining component. We need not remove all of A's open vertices as in Pass 696 §3. The lemma is specific to a full two-ended chain with an internal separator; it is not true for an arbitrary 2-connected two-pole block or a region with uncontrolled extra contacts.

## 3. Activation curves: degree-free and cheap-joint estimates

As in Pass 696, for the positive regions of a thin r-ball let \(U_i\ge r\) be the first integer scale at which an actual exterior s_i–t_i path is wholly available in the enclosing ball, and let \(U=\max_i U_i\). Such scales exist by ambient 2-connectivity. We may restrict to any subcollection retaining a fixed positive fraction of (1). Put
$$
                      T=\min(2U,\mathrm{ecc}(v)),
                \qquad M=|B_T(v)|.
$$
Pick a thin enclosing sphere between U and 2U if the entire interval is completed, or take the whole host at eccentricity otherwise. Call the resulting ball \(B_u\), with \(u\ge U\), order at most M and low count \(z_u\le1+M/U\). The signed antichain localization from Pass 696 yields
$$
 r\le C(M/U+1+\sqrt{M\log(2+M)}),
              \qquad M\ge c\,r^2/\log(2+r).                     \tag{3}
$$
This argument is valid for the selected subcollection because each antichain's mass and count only decrease.

Assume \(U>r\) and choose one region first activated at U. Choose an actual internal joint x in it. In \(B_u\) the two ends have mutual distance at most \(2r\), and after deleting x are still in one component by the verified exterior bypass already in \(B_U\). Apply the degree-independent excursion theorem with a=1, b=0. It gives a genuine path avoiding x of length at most
$$
                    C(2r+1+M/U+M^{2/3}).
$$
By §2 this is a true exterior path. Its vertices have original depth at most r plus the length of the path. First activation thus gives the new self-consistency inequality
$$
                        U\le C_1(r+M^{2/3}).                   \tag{4}
$$
Here and below we may absorb \(M/U\): if \(U\le M^{2/3}\) this conclusion is already true, otherwise \(M/U<M^{1/3}\). The case U=r is immediate. In particular if U is more than a sufficiently large multiple of r, \(M\ge c U^{3/2}\). If U is comparable with r, (3) is stronger. Since \(U\le T\le2U\), this alone upgrades Pass 696's exponent to a **conditional \(3/2\)** on the actual final activation scale for every originally allowed epsilon. It is not based on choosing a particular bounded-degree joint.

There is a second estimate that uses the actual degree \(d_H(x)\) of the one deleted joint. In \(B_u-x\), the relevant component has at most \(z_u+d_H(x)\) sites of degree below three: removing the vertex can lower degrees only at its actual neighbors, and other residual components have no edges into this component. A shortest path of \(B_u\) between the ends uses x at most once; thus the excursion count k in (2) is at most one. Consequently an actual path avoiding x has length at most
$$
                 C(2r+1+M/U+d_H(x)+\sqrt{M\log(2+M)}).
$$
Again it is a true exterior path by §2. This gives, with the analogous elementary absorption of \(M/U\),
$$
           \boxed{U\le C_2(r+d_H(x)+\sqrt{M\log(2+M)}).}        \tag{5}
$$
We may choose **any** internal articulation of the last region. Every such joint is an open, full-star vertex inside the initial j-ball. In particular \(d_H(x)\le m\). It follows from (3) and (5) that for all the positive regions of the original thin ball, with the originally allowed epsilon in \((0,\epsilon_0]\),
$$
                 \boxed{M\ge c_K\,
                   \frac{T^{\,2/(1+\epsilon)}}{\log(2+T)}.}    \tag{6}
$$
Indeed if \(U\le C_3(r+m)\le C_K r^{1+\epsilon}\), (3) supplies this bound, using \(T\ge r\). Otherwise the square-root term in (5) must pay a fixed fraction of U, which gives \(M\ge c U^2/\log(2+U)\) and is stronger. Inverting the square-root term is elementary: if \(M\ge U^2\) the bound is automatic; otherwise \(\log(2+M)\le2\log(2+U)\). In particular, since \(\epsilon\le1/4\), the explicit exponent is at least **\(8/5\)** instead of Pass 696's \(8/7\).

If H is cubic, or has a fixed maximum degree, every last joint already has small degree, so (5) and (3) give the stronger near-quadratic estimate
$$
                          M\ge c_K T^2/\log(2+T).                \tag{7}
$$
The same proof works if the retained regions merely have at least one internal joint of degree at most \(C_0 r\) each, without bounding other degrees. The next section obtains this property automatically for most of the weighted signed reserve of a sufficiently thin ball.

## 4. Discard expensive pivots without losing significant signed reserve

This is the degree-independent near-quadratic amplification. We may take the allowed absolute thinness exponent sufficiently small, exactly as in the original aggregate block estimate of Mabel's thin-ball construction. For an explicit sufficient choice using the all-scale exponent take \(\epsilon_* =\min(\epsilon_0,\delta/2)\) and \(0<\epsilon\le\epsilon_*\); the alternate aggregate proof below may use the same exponent chosen in the original thin-ball argument. Set \(D_0=r\).

Call a multi-block chain expensive if **every** one of its genuine internal articulations has ambient degree greater than \(D_0\). All these articulation sites are distinct across chain open interiors and retain every original incidence inside the initial j-ball. The absolute dyadic-free edge bound there gives a total degree budget \(O(m)\). Thus the expensive chains contain at most \(O(m/r)\) internal articulation sites. A chain with q blocks has exactly q−1 internal real joints; hence the number of expensive-chain blocks in total is \(O(m/r+h)=O_K(1+m/r)\).

These are genuine disjoint block visits, not whole long serial regions. Choose a maximum physical path between the indicated consecutive contacts in each nonbridge block of an expensive chain and drop its two endpoints; its open path is disjoint from all other open visits. This is because the clean multi-block chains have disjoint interiors and each of their consecutive blocks meets its neighbors only at the two indicated ends; there are no additional retained branching contacts in the open block. A bridge visit costs one; the removed ends and bridge/singleton omissions cost at most \(O(1+m/r)\). The j-ball has \(O_K(1+m/r)\) low sites. Applying the local all-scale path estimate to these \(O_K(1+m/r)\) disjoint block paths gives directly
$$
 \sum_{i\ {\rm expensive}}p_i\le
 C_K m^{1-\delta}(1+m/r+m/N)^\delta+O_K(1+m/r)
                 =O_K(m r^{-\delta})=o(r),                     \tag{8}
$$
where \(p_i\) is the true terminal maximum of the chain, equal to the sum of its block maxima (they concatenate independently). Here \(m/N\le2\), \(m\ge r+1\), and the last step uses \(\epsilon<\delta\).

There is an alternate route using exactly Mabel's original [aggregate block-length bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/block_path_power.md#3-local-and-aggregated-savings). The total block order is O(m), and summed internal low counts are \(O_K(1+m/r)\) because within each clean physical nonbridge block only its two chain contacts and a possible original defect can be low. The expensive block count and this sum are both \(O_K(m^{1/2})\) for \(\epsilon\le1/4\). This is the same regime as the aggregate list of individual blocks in the original thin-ball proof. Its fixed power saving \(O_K(m^{1-\alpha})\) is \(o(r)\) when \((1+\epsilon)(1-\alpha)<1\), which one can impose when fixing the original allowed thin exponent. It is not necessary to assume that the individual chains have many blocks, small internal degrees, or disjoint maximizing routes across shared endpoints.

Each \(E_i\le p_i\) and \(w_i\le1\). Consequently
$$
                     \sum_{i\ {\rm expensive}}w_i E_i=o(r),     \tag{9}
$$
even without assuming those chains have small traversal probability. This proves that discarding chains with no degree-at-most-r internal pivot loses a negligible part of the actual signed reserve.

Keep the cheap chains, each with a chosen real open articulation \(x_i\) of degree at most \(D_0=r\). For sufficiently large r, their weighted reserve still exceeds \(c r/2\) by (1),(9), and their antichain/private-support properties are unchanged. Define U now as the last actual activation scale of these **retained positive chains**, not the last time every original chain activates. Their common weighted activation cost is still (3). Apply (5) to the last of them with its chosen \(x_i\), so the entire degree cost is absorbed by r. We have proved
$$
 \boxed{\displaystyle
    U\le C(r+\sqrt{M\log(2+M)}),\qquad
    |B_T(v)|=M\ge c_K\,{T^2\over\log(2+T)},\quad
    T=\min(2U,\operatorname{ecc}(v)).}                            \tag{10}
$$
This holds for true minima including arbitrarily high degrees. If U is comparable with r, the lower bound follows from (3); otherwise invert the square-root term as before. It retains a substantial original signed obligation, not merely an isolated cheap region with vanishing weight. There is no assertion that the discarded high-degree-joint regions must themselves activate at U.

The radius of this event is also bounded in terms of the total order independently of the volume profile. In the full ambient H delete each chosen \(x_i\) separately. The two ends have original distance at most \(2r\); after deleting \(x_i\) they have an exterior return by 2-connectivity. Equation (2) in the actual residual component, with z≤\(1+D_0\) and k≤1, bounds the length of a true exterior path by \(O(r+\sqrt{n\log(2+n)})\). Thus
$$
                   U\le C\{r+\sqrt{n\log(2+n)}\}               \tag{11}
$$
clipped at eccentricity. The same upper range holds for T up to a factor two. The earlier universal all-positive-chain bound is \(O(r+n^{2/3})\) from (4) in the whole graph; the cheap retained subset improves that range to a square root up to log.

In particular a sufficiently thin initial r-ball cannot keep a single volume envelope \(|B_t|\le K' t^{1+\eta}\) with *any fixed* \(\eta<1\) through this retained activation scale for all sufficiently large r, because (10) would contradict it. This substantially sharpens the prior \(8/7\) conditional amplification. It does not assert a uniform lower consecutive volume ratio, that the event lies within a fixed additive number of layers, or the same quadratic lower bound at the original r. If the initial ball is already thick, the thin construction is not licensed.

## 5. Separate general application: separating joints on any actual radial geodesic

Here no patch-supply, degree or thinness premise is needed. Let
\(P=(v=p_0,p_1,\ldots,p_r)\) be any actual radius-r BFS geodesic of H. For u≥r, define \(c_u(P)\) to be the number of its **internal** vertices \(p_j\), \(1\le j<r\), whose deletion from \(B_u(v)\) disconnects \(p_0\) from \(p_r\). This is monotone nonincreasing with u. Do not count an unrelated pendant cut at a P site whose deletion does not separate the endpoints. An internal \(p_j\) ceases to separate them precisely when its two adjacent sites \(p_{j-1},p_{j+1}\) are connected in the ball after deletion of \(p_j\): concatenate the original prefix/suffix, and conversely the prefix and suffix remain connected to the endpoints.

Split P at these separating joints. Every resulting segment belongs to a single actual block of \(B_u\), as follows from the block-incidence tree path between the two endpoints (a simple path cannot wander into an off-path block and return to its sole joint). After deleting the separating sites, the remaining paths are vertex-disjoint. Bridge-only visits and singleton endpoints not in a nonbridge block cost at most \(O(c_u+1)\) sites. If \(m_u=|B_u|\) and \(z_u\) counts its actual low sites, the local all-scale theorem gives
$$
 r+1\le O(c_u+1)+C m_u^{1-\delta}
                            (1+z_u+c_u+m_u/N)^\delta .
$$
Since \(c_u+1\le m_u\), the first term is absorbed. Hence
$$
                \boxed{1+z_u+c_u(P)\ge
                         c\,r^{1/\delta}/m_u^{(1-\delta)/\delta}.} \tag{12}
$$
This counts **still-unactivated actual joints** of the chosen geodesic, not all cuts anywhere in the ball. For example if a larger thin-sphere host \(B_u\) has order at most \(K r^{1+\eta}\) with \(u\ge r\), and its sphere/low count is at most \(C K r^\eta\), then the number of remaining separators is at least \(c_K r^{1-\eta(1-\delta)/\delta}-O(Kr^\eta+1)\). This is substantial for sufficiently small eta; it does not prescribe that every internal vertex was initially a separator.

Let \(U\ge r\) be the first radius where none of P's interior joints separates its ends. Since H is 2-connected it exists. At that radius the entire geodesic lies in a single actual nonbridge block if r≥2. Take \(T=\min(2U,\operatorname{ecc}(v))\) and \(M=|B_T|\), choose enclosing thin sphere/full host as before. By (12) with c_u=0 and \(z_u\le1+M/U\), using \(M\ge U+1\) and \(M/N\le2\), we get
$$
                             M\ge c\,r U^\delta.                \tag{13}
$$
If \(U>r\), a last separating vertex \(p_j\) is removable in the actual larger host while its two adjacent sites are connected. Their original distance in that host is at most two. By the degree-free excursion theorem for one deletion a real path avoiding \(p_j\) costs at most \(C(1+M/U+M^{2/3})\). It starts at a site of depth at most r. Joining the unchanged prefix/suffix gives a bypass, so first activation of that joint again proves \(U\le C(r+M^{2/3})\). Combining with (13), taking \(\delta\le1/2\), gives the **general actual later-scale volume guarantee**
$$
                   \boxed{|B_T(v)|\ge c\,T^{1+\delta}.}         \tag{14}
$$
If \(U\le C r\), use (13); if U is larger, the one-vertex estimate gives \(M\ge c U^{3/2}\). There is always such a later ball for any completed geodesic of length r, and using the full ambient graph for each one-vertex bypass gives \(U\le C(r+n^{2/3})\). If the last pivot's degree is bounded by Δ, the square-root variant gives \(U\le C(r+\Delta+\sqrt{M\log(2+M)})\); in a fixed bounded-degree host all joins activate by \(C(r+\sqrt{n\log(2+n)})\), clipped at eccentricity. Unlike (10), the exponent in (14) is the small unknown all-scale exponent; no initial thinness is assumed. When T is much bigger than r the \(3/2\) penalty applies, or near-quadratic in the bounded-degree case.

This makes the delayed-reconnection obstruction more precise: the chain of separating vertices on a physical geodesic can be counted at every scale, and all must ultimately lie in one block with the actual endpoints. No fictitious shortcuts across a sequence of small separators are used. Radius amplification at some later T is not a bound on *all* smaller balls.

## 6. Batch activation ranges for several radial stalls

For k private thin completed balls retained in a common enclosing actual ball \(B_R(v)\), with radii \(r_j\) satisfying the smaller \(\epsilon_*\) threshold, keep the cheap chains of §4 in each. For sufficiently large radii their positive weighted reserve remains at least \(c\sum_j r_j\). Numerical weight classes retain the same mass/antichain limits as in Pass 696. Let U≥R be the common first scale when all of those retained positive regions have exterior routes relative to the enclosing root; all their ends start within distance R, and their cheap pivot degrees are at most \(r_j\le2R\) (centers and completed witness paths are inside the enclosing ball). Use the full host in (2), separately on each one-vertex deletion, to obtain
$$
                         U\le C(R+\sqrt{n\log(2+n)}).            \tag{15}
$$
With \(S=\sum_j r_j\) and \(M=|B_{\min(2U,\mathrm{ecc}(v))}(v)|\), the local antichain sum and argument of Pass 696 §4b still gives
$$
                      M\ge c\,{S^2\over k\log(2+S/k)},         \tag{16}
$$
since only a fixed small fraction of each initial reserve was discarded. For bounded radii the asymptotic construction can be omitted; the displayed batch assertion is for balls with the large-radii supply or their weighted subfamily. In addition, if U is much larger than R, the *last* retained region has a cheap actual pivot and (5) with R replacing r gives \(M\ge c U^2/\log(2+U)\). Thus increasingly late joint activation of many private thin stalls must pay both the collective volume bill and a near-quadratic delay bill. No requirement that different exterior bypasses coexist on one cycle is made.

## 7. Reproducibility and remaining objective

[Geometry and arithmetic controls](check_pass_703.js), [receipt](check_pass_703.txt) check the one-joint avoidance/exterior equivalence in actual serial regions, monotone geodesic separating joints and block path splitting, the cheap-joint degree and block-length charges, and the amplification exponents with a range of thinness parameters. Synthetic controls may contain dyadic cycles; the finite tests check these interfaces and not the analytic all-scale, Steiner or excursion results. No fully formal Lean or exhaustive proof is claimed.

Mabel's latest observed head [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9) still has five open radius-six joint arrangements. Clarence and Eastern unchanged. The numerical floor stays radius six. The next target is to turn the activation curve into a bound *before* activation: many delayed joints force an actual arrangement of nested separator sides; use the improved exterior excursion bound together with the physical unit-banks of Passes 701–702 rather than reusing inherited central volume. The current result forces near-quadratic local amplification after a sufficiently thin start, but an unrestricted fixed-k expansion rate and #64 itself remain open.
