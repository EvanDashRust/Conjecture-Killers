# Pass 511 — Exponential isolation of expensive restorers in bipartite physical cores

30 December 2026 UTC. Follow [Pass 510](Pass-510.md) and return to the physical large-core obstruction. The old pair-interval packing bound charged an adjustable restoration only a linear metric ball in the original core. For an even-congruence (hence bipartite) core we can now charge **exponentially** many original core vertices to a high-surplus restoring mark, unless its ball contains many genuinely uncontrolled/defective sites. In the completely controlled case, every chosen full restoration has true maximum price O(log n), where n is the original core order, and restoration interiors cannot swallow superpolynomial host volume. There is a quantitative mixed-tail and distance-to-apex conclusion as well. This is an upper-price and physical-order result under the stated control hypothesis, not an unrestricted bound on n or N.

## 1. Actual comparison and bipartite volume input

Keep the setting of Passes 494–510: actual U+ strictly below the one-defect minimum N, dyadic-free, containing a complete connected physical two-terminal return core F with poles x,y, becoming 2-connected on adding its marker (a unit edge is allowed). The genuine common apex v is outside F. The selected full private restorations at original interior bivalent sites have disjoint interiors outside F and share only v. A direct unit restorer is allowed. Keep all actual internal core degrees and all needed full private restorations except named unresolved exceptions.

In this pass F is bipartite. This holds in particular if the true physical terminal prices agree modulo any EVEN integer (the pure-power no-arm residual), or are exactly equal. Indeed any actual odd cycle of F would admit two disjoint first-hit links from x,y to distinct cycle vertices by 2-connectivity of the cap. Such links cannot use the marker, since both original poles are occupied. The two actual cycle arcs then provide terminal routes of opposite parity, a contradiction. The path case is immediate. Thus the extra bipartiteness here requires no assumption on the size of the modulus.

We use Mabel's written [bounded physical regions with at most three bivalents](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/physical_three.md#minimum-and-odd-cycles). Its actual bipartite-volume consequence states that a dyadic-free bipartite graph X has order at most C_b times its number of degree-below-three vertices, unless it supports a one-defect witness of bounded order K_b. Enlarge C_b to an integer C>=2. If N<=K_b then the unrestricted order is already in that fixed finite range. Otherwise the bounded one-defect witness is impossible by the definition of N. Hence, for every actual induced subgraph X of F,

    |X| <= C * #{w in X : deg_X(w)<3}.                       (1)

The same inequality with an additive one would suffice after enlarging the exceptional set by one site. We do not claim a numerical evaluation of C or K_b or independent verification of Mabel's full compactness proof. This is the existing written input, applied to physical bipartite induced subgraphs; we are not applying it to an arbitrary weighted skeleton.

For each selected private restoration at a mark i, let A_i be its complete actual path-length menu to v, p_i=max A_i, and let

    E_i=max{u-2l : [l,u] is a nonempty full integer interval in A_i}.

Choose a bank G of distinct restored original marks satisfying E_i>=-C0 for a fixed integer C0>=1. Let Z contain the two poles, all old unresolved/deficient core sites not in G, and the remaining restoring marks (the ones omitted from G). Put n=|F|, b=|Z|. These sets include every core vertex of degree below three in G union Z. At first we require no positive proportional surplus on G; the price consequence will impose it separately. Z marks actual physical sites, not repeated incidences at a hub.

## 2. Disjoint clean balls cost exponential volume, not just their radii

The actual pair comparison of Pass 495 gives, for any distinct i,j in G,

    dist_F(i,j) >= E_i+E_j+3.                                (2)

For completeness, the sum of chosen full independent intervals at i,j, plus the length t of any simple i-j core path, is realized as a full interval of actual simple cycle prices through v. Its least price is >=3. Avoiding the least power at least that minimum imposes upper endpoint <=twice lower endpoint minus three, giving (2). This uses only actual private restorations and paths; even a negative E_j is a valid selected interval excess.

For each i with E_i>=C0, take its actual closed metric ball in F of integer radius

    r_i = E_i-C0.

By (2) there is no other G mark in this ball, since E_j>=-C0; and any two of these balls are disjoint, since r_i+r_j<dist_F(i,j). Put b_i=|Z intersect B_{r_i}(i)|. Distinct balls charge disjoint bad sites:

    sum_i b_i <= b.                                         (3)

Assume G contains at least two marks; the single-mark case must not be silently assigned a long geodesic. For every radius t<=r_i, there is a geodesic from i to another G mark of length greater than r_i, so the actual ball B_t has at least t+1 sites. Write V_t for its order, L_t for its outer distance layer's order. Any site at distance strictly less than t retains its full F-degree in the induced B_t. The only low sites besides L_t are i and actual Z sites. Therefore (1) gives

    V_t <= C(L_t+b_i+1).
    V_t >= t+1.                                             (4)

For t>=k_i:=2C(b_i+1), the second inequality implies V_t>=2C(b_i+1). The first then gives L_t>=V_t/(2C). Since V_t=V_(t-1)+L_t,

    V_t >= lambda V_(t-1),       lambda=2C/(2C-1)>1.

Consequently

    |B_{r_i}(i)| >= lambda^max(0,r_i-2C(b_i+1)).
    sum_{i:E_i>=C0} lambda^max(0,E_i-C0-2C(b_i+1)) <= n.     (5)

The exponential cost is a physically counted ORIGINAL CORE volume, not the order of the restoration itself. Neither the cardinality of a ball nor its expansion is inferred from bounded maximum degree. This replaces the linear-radius charge in Pass 495 by a stronger one where bipartite volume is available. In particular, a large adjusted mark with a relatively small physical ball is compelled to have a substantial bank of distinct bad marks/old defects in that ball. Those charges cannot be reused at other high-surplus balls.

## 3. General mixed exponential tail, and the all-controlled logarithmic cap

Now fix 0<delta<=1. Suppose all marks selected in G satisfy the controlled menu condition

    E_i >= delta p_i-C0.                                   (6)

This is precisely the control convention used in Passes 496–499, not a conclusion from a high ratio of extrema alone. Other restorers stay in Z and may have arbitrary prices or orders.

For a threshold T take an integer r=floor(delta T-2C0)>=8C. Every G mark with p_i>=T has E_i>=C0 and r_i>=r. Call its disjoint ball dirty when b_i+1>r/(4C). Then b_i>=r/(8C), using r>=8C, so (3) charges at most 8Cb/r dirty balls. All others pay at least lambda^(r/2) in (5) (one could allow a harmless factor lambda for integer rounding). We therefore have the mixed bound

    # {i in G : p_i>=T} <= 1 + 8 C b/r + n lambda^(1-r/2).  (7)

The added one covers |G|<=1; no claim about the sole group's price is made in that case. The result is meaningful when r grows while the threshold constants are fixed. In particular with b=o(n), for any fixed sufficiently large T the limiting fraction of controlled marks of price >=T is exponentially small in T, uniformly in modulus, core maximum price, and maximum degree. This is stronger than the O(n/T) count from the linear ball estimates. If a large controlled mark fails the exponential cost, it must locally pay linearly many actual exceptional labels in its own private ball; one high hub cannot account for a remote unbounded collection.

In the completely controlled case Z consists just of the poles and a fixed number of old exceptions, so b is fixed. Assume at least two restored marks. Then b_i<=b for every mark. Use (5), and E_i-C0>=delta p_i-2C0. For high E_i the term lambda^(delta p_i-2C0-2C(b+1)) is at most its counted ball contribution. For the lower E_i<C0 we have delta p_i<2C0, so each contributes at most lambda^(2C0) to the following sum. Thus

    sum_{i in G} lambda^(delta p_i) <= A n,
    A=2 lambda^(2C0+2C(b+1)).                              (8)

In particular

    max p_i <= log_lambda(A n)/delta.                      (9)

This is a logarithmic upper bound in the ORIGINAL physical core order on the true entire maxima of every controlled restoration, not just a chosen power arm. It does not assume P=O(log n), bounded decoration order, bounded SPQR depth, or exactness. It is distinct from the local O(P) bound of Pass 499. It is also a useful exponential moment estimate, not merely a maximum: by Markov,

    # {i : p_i>=T} <= A n lambda^(-delta T).                (10)

Since the entire bipartite core in (1) has its deficient vertices only among G union Z, n<=C(|G|+b). When b is fixed and the core grows, (8) also bounds the exponential moment per selected mark, rather than only per original core vertex. All fixed moments of controlled through maxima are uniformly bounded in that distribution.

A useful consequence for any actual path R in the core is independent of total n: (2) and (6) give at most 1+|R|/(2delta T-2C0+3) controlled marks of maximum >=T on R, whenever the denominator is positive. Subtract them from the marked positions; use bounded-cost power-arm placements on the remainder. The Mabel [two-image placement bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/armed_slots.md#two-placement-bounds) at a power >=T shows that the density of original controlled bivalent marks on any growing sequence of paths has limsup at most one half (first take paths large at fixed T, then T large). This counts ONLY directly restored original sites on the path, with genuinely private arms. It is not an analogous density bound on arbitrary conflicting spare-arm assignments, which require their own ledger.

## 4. Restoration interiors cannot carry superpolynomial volume in the controlled case

Use the sharper prescribed-terminal treedepth transfer of [Pass 510](Pass-510.md#1-use-the-prescribed-terminal-treedepth-lemma). Each complete full private restoration support R_i has its own two real poles and all other degree at least three; its pole completion is 2-connected. As before a hypothetical off-terminal-core branch at a joint would alone provide a smaller one-defect comparison (prune the joint if necessary), so the selected whole terminal-support geometry is licensed. A direct unit restorer has two endpoint sites and no interior. For actual terminal maximum p_i, the physical component count and the prescribed-terminal elimination forest give

    |R_i| <= 2 * 3^(p_i-1).                                  (11)

This counts genuine physical group sites and is valid even if its poles are leaves. The needed boundary count applies to its interiors, not to any artificially filled deficient terminal. The group order is below N.

Combine (8) with (11). Write

    theta=delta log(lambda)/log(3) in (0,1).

Then |R_i|^theta <= 2^theta lambda^(delta p_i), and hence

    sum_i |R_i|^theta <= 2^theta A n.                        (12)

The sum is over the selected distinct actual private groups. Their interiors are disjoint and only the apex is shared. For 0<theta<=1 and nonnegative reals, the inequality (sum x_i)^theta<=sum x_i^theta gives the full retained decorated support bound

    |F^+| <= n+1+(2^theta A n)^(1/theta)
           = O_(delta,C0,C,b)( n^(1/theta) ).              (13)

The n+1 term pays the original core and v; counting both endpoints in every group only enlarges the upper bound. This says the total order of a completely controlled restoration region is at most polynomial in its **actual original core order**. There is no requirement that the group order already be bounded, nor any requirement on its minimum-to-maximum ratio other than the stated affine surplus condition. This can be much smaller than the exponential-in-P full-support bound from Pass 510 when a core order estimate is available.

For the global small-core issue this has a precise conditional consequence: if such a completely controlled decorated region occupies at least a fixed positive fraction of the order N of a putative minimum host (or of another genuinely growing actual comparison), then its original bipartite return core has size at least a fixed positive multiple of N^theta. It cannot remain bounded or even subpolynomial while hiding almost all the host inside controlled restorations. The theorem does NOT say that every minimum can be covered by one such controlled region, or that uncontrolled high-ratio/low-surplus sides meet this price bound. The latter remain the genuine escape. In any fixed-core finite search with verified all-controlled menus, (9) and (11) now permit a finite physical price/order bound in terms of the actual core order. The constant C from (1) is unevaluated, so this bound is not yet a practical evaluated enumeration threshold.

## 5. Exponential tail for distance from actual core sites to inexpensive restorers

There is another useful consequence of the same bipartite-volume theorem that needs no degree-tail assumption. Let G_T={i in G:p_i<=T} be the cheap selected marks. In the original F put

    X_r={w : dist_F(w,G_T)>r},        b_T=|Z|+#(G-G_T).

If G_T is empty, distance is infinity; the inequality below still holds and only has content when the cheap bank is nonempty. In the induced graph on X_r, a vertex losing any original F-neighbor to the complement has distance exactly r+1 from G_T, so lies in X_r minus X_(r+1). Every other low vertex is an original low site in Z or an omitted expensive mark. By (1),

    |X_r| <= C(b_T + |X_r-X_(r+1)|).
    |X_(r+1)| <= (1-1/C)|X_r|+b_T.

Iterating from |X_0|<=n gives

    |X_r| <= n(1-1/C)^r+C b_T.                              (14)

This is an actual-geodesic result, with no bound on how many vertices are adjacent to a hub. Every physical core site outside X_r can reach a real cheap restorer along at most r original core edges, then the real apex through a path of at most T edges; the two portions are disjoint except at their attachment. In particular its distance in the fully restored graph to v is <=r+T. Using the all-controlled tail (10) with T=r=m, we obtain

    #{w in F: dist_(F^+)(w,v)>2m}
       <= n(1-1/C)^m + C A n lambda^(-delta m) + Cb.        (15)

This is an exponential distance tail for **original core vertices**, not a bound on the volume of a metric neighborhood of a high-degree apex. With o(n) uncontrolled/exception sites, (7) and (14) similarly give tight distance-to-a-bounded-cost-restorer laws: choose T large at fixed control constants first, then r large, and take the large n limit. Neither (14) nor (15) requires uniform integrability of the degree distribution. The physical private restorers are used only at the end of the real path.

These estimates may aid the local-limit/large-core argument, because high prices on a small set of marks cannot dominate the uniform-original-core vertex law, and large fractions are close to genuinely bounded-price restoration supports. A tight distance law is NOT the fixed deterministic radius hypothesis of Mabel's radius_N theorem; we do not substitute one for the other or assume its constants allow a simultaneous choice of thresholds. Arbitrarily large private sides outside the controlled bank remain to be handled.

## 6. Verification and remaining obstacle

The [control](Pass-511-controls.js) and [receipt](Pass-511-controls.txt) independently test the integer clean-ball growth recurrence, the local bad-site charges in the mixed tail inequality, and the fractional-moment-to-polynomial-volume inequality. The volume theorem from physical_three and the true comparison dependencies are kept explicit; these arithmetic checks do not evaluate C or give a full Lean proof.

The new restriction is qualitatively stronger than bounding each group by O(P) or merely paying a linear metric radius: controlled restoring groups have an exponentially decaying maximum-price tail and can account for at most polynomial host volume relative to the original bipartite core. High-surplus balls with many lost labels are charged disjointly. The unrestricted ceiling still requires either removing the uncontrolled-restorer escape, forcing a large minimum qualifying core, or obtaining an absolute true-price/modulus bound. No counterexample or completed proof is asserted.
