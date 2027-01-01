# Pass 706 — fresh-layer reserve law and one-sided radial growth debt

1 January 2027 UTC. **Erdős #64 remains OPEN.** This pass replaces the averaging of boundary layers in [Pass 705](Pass-705.md) by a bound on **every successive fresh layer** of a real activated region bank. It supplies a general additive expansion theorem, a direct actual BFS sphere version for activated prefixes, a finite inward-debt correction for radial slabs, and a corresponding private transverse version for the active return forest. The thresholds and rates are conditional on a genuine signed reserve, not on minimum degree alone. In particular, no absolute fixed-block multiplicative expansion theorem is claimed.

## 1. An activated reserve forces new vertices at every layer until its volume bill is paid

Let H be a finite simple dyadic-free comparison graph with order at most 2N, where N is Mabel's one-defect minimum (infinity permitted). Let z be the number of original vertices of degree below three; our true 2-connected one-defect or unrestricted host has z at most one. Use h actual positive-excess two-ended regions with the full-star, private-open-support and available-exterior-route hypotheses of [Mabel's signed Steiner theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/signed_steiner.md#1-result). Let E be the sum of their positive signed excesses, and let A be any real vertex set containing their entire regions **and one actual exterior route for each**. Routes may overlap. No activation is inferred from endpoint distance alone.

Consider any nondecreasing family of induced hosts \(U_t\) for integer \(t\ge0\) containing A, such that every vertex of \(U_t\) with an H-neighbor outside \(U_t\) lies in the new layer \(U_t\setminus U_{t-1}\), for t≥1. For clarity here \(U_t\) denotes a vertex set, and \(m_t=|U_t|\), \(s_t=m_t-m_{t-1}\). One construction is the **actual metric neighborhood** \(U_t=N_H^t(A)\): to a reached vertex before the last layer every neighbor is still reached by the triangle inequality. Another is the depth-union construction in §2 below. These hosts need not be connected. All selected regions retain their full interior stars and their actual exterior routes. Thus the signed theorem gives for **each** t≥1
$$
               E\le C\{z+s_t+\sqrt{h m_t\log(2+m_t/h)}\}.        \tag{1}
$$
The constants are absolute; take h≥1. The sum on the right is with the **current** host order, not the global order n or an enclosing ball.

Choose absolute \(a,b>0\) sufficiently small in terms of C. Suppose \(E\ge4Cz\), \(E>0\), and \(E/h\ge1\). Write
$$
             V=a\frac{E^2}{h\log(2+E/h)},\qquad b=\frac1{2C}.
$$
For example take \(a\le1/(32C^2)\) and at most one. If \(m_t<V\), then with \(y=E/h\) we have \(m_t/h\le y^2\) and \(\log(2+y^2)\le2\log(2+y)\); hence the square-root term multiplied by C is at most E/4. The original low-site term is at most E/4. Inserting in (1) proves
$$
                   \boxed{m_t<V\quad\Longrightarrow\quad
                                  s_t\ge bE.}                    \tag{2}
$$
Consequently for every t,
$$
                 \boxed{m_t\ge\min\{V,\ m_0+bEt\}.}               \tag{3}
$$
Indeed until the first crossing of V all previous steps satisfy (2); once crossed, monotonicity suffices. If V is below the original volume the conclusion is just monotonicity. When \(E/h<1\) the reserve has bounded price per region, and this particular amplification is not useful. If z is not negligible the original loss term remains in (1).

In particular at an arbitrary later time u before the crossing,
$$
                m_{u+j}\ge\min\{V,\ m_u+bEj\}\quad(j\ge0).
$$
Thus a multiplicative factor \(1+\eta\) is forced within \(\lceil\eta m_u/(bE)\rceil\) layers if the target \((1+\eta)m_u\) is at most V. This is a **radius-dependent**, not absolute bounded-layer, factor. For metric neighborhoods it is an actual fresh-distance-shell theorem around A. All counted sites are fresh; a common return path or a common neighbor cannot pay twice.

## 2. The true root-depth version: one-sided growth with a finite inward bill

Fix a real root v, let \(d(x)=d_H(v,x)\), and choose a nonempty union K of integer depth intervals (clipped to the actual range [0,ecc(v)]), such that \(U_0=\{x:d(x)\in K\}\) already contains the regions and their exterior paths. Let \(J\) be the number of connected integer intervals comprising K. Set
$$
                U_t=\{x:\operatorname{dist}_{\mathbb Z}(d(x),K)\le t\}.
$$
Depth-distance to K is 1-Lipschitz on every actual edge. The lost-star set at positive t is contained in the fresh shell
$$
                U_t\setminus U_{t-1}
                    =\{x:\operatorname{dist}_{\mathbb Z}(d(x),K)=t\}.
$$
Every such shell consists of at most \(2J\) actual root depths: in each original complementary gap there are at most two fronts, and outside the extreme intervals at most one on each side. Coalescence of intervals cannot increase this count. Thus (2) implies that at least one of these depths contains at least \(bE/(2J)\) actual vertices, at **every** t before the threshold crossing. Distinct t charge disjoint depths and hence disjoint actual vertices. For a thin equal-width slab bank of Pass 705 with q slabs, width k, mean layer mass \(\rho=H_0/q\), \(E\ge c qk\), \(h\le C q\rho\), take a reduced threshold
$$
          V_0=c'\frac{q k^2}{\rho\log(2+k/\rho)}
$$
by monotonicity in E and h (or bound the square-root term in (1) directly by \(C\sqrt{q\rho\,m\log(2+m/(q\rho))}\)). The sufficiently-large thin regime makes \(k/\rho\) large. Since \(J\le q\), each t below \(V_0\) has a genuine new root depth of mass at least \(c''k\), and total fresh mass at least \(c''qk\). This is a layer-by-layer radial version of the earlier averaged union bill, not merely an eventual large-volume estimate. If activation had already paid V_0, this extra growth is not asserted.

There is an explicit one-sided refinement. Put \(R=\max K\), \(Q=|B_R(v)\setminus U_0|\), and
$$
 I_t=|(U_t\setminus U_0)\cap B_R(v)|,\quad
 O_t=|B_{R+t}(v)\setminus B_R(v)|.
$$
Because R itself belongs to K, every reachable depth beyond R belongs to \(U_t\) exactly when it is at most R+t. Thus \(m_t=m_0+I_t+O_t\) and \(I_t\le Q\). Equation (3) yields, if \(m_0<V\),
$$
 \boxed{O_t\ge
       \max\{0,\min(V-m_0,bEt)-Q\}.}                            \tag{4}
$$
Before the threshold crossing the exact per-layer form is
$$
    |S_{R+t}(v)|+(I_t-I_{t-1})\ge bE.
$$
Consequently among all t with \(m_t<V\), at most \(2Q/(bE)\) have \(|S_{R+t}(v)|<bE/2\). This follows by charging each such slow outward step to at least bE/2 distinct newly filled inward-hole sites. For a consecutive block of L steps ending below V, its outward volume increment is at least \(bEL-(Q-I_{u})\), where u is the time immediately before that block. If K is an activated prefix [0,R], Q=0. Then every ordinary next BFS sphere has size at least bE until the growing ball reaches V; and \(|B_{R+t}|\ge\min(V,|B_R|+bEt)\) directly. These formulas also handle truncation at eccentricity: a terminal zero shell below V is impossible under the hypotheses.

It matters that K already contains actual exterior paths. Picking a radial stall and moving its hypothetical closure inside K without a real witness would invalidate (1). Conversely it is unnecessary to include all ultimately activated regions from the beginning. Given a fixed private bank in the ambient H, let \(E(r)\) and \(h(r)\) be the excess sum and count of only those regions whose full actual support and some exterior route have appeared by r. Then, for every actual r≥1 with \(h(r)>0\),
$$
       E(r)\le C\{z+|S_r(v)|+
                    \sqrt{h(r)|B_r(v)|\log(2+|B_r(v)|/h(r))}\}.    \tag{5}
$$
Here activation is monotone; a new activation contributes its own real excess, but no earlier reserve is charged twice. Formula (5) permits partial-bank progress rather than waiting for the last delayed return. A thin BFS sphere must therefore either be accompanied by a currently small reserve, or by enough accumulated ball volume to pay the currently activated reserve's bill. This is the central distinction from assuming an activation radius independent of the graph.

## 3. Reserve clusters and the no-double-counting rule

In the metric version \(N_H^t(A)\), one can take A to be the union of each region and its chosen actual exterior path. Each is connected and remains wholly in one component of the reached host at every t. Assign its reserve to that component. Apply (1) separately to each component containing reserve, with that component's own h, E, order and actual low count. A vertex of the component with any missing H-neighbor is at true distance t from A; otherwise that neighbor is reached and belongs to the very same component. Thus (2) holds per component whenever its small-low and high-reserve-per-region hypotheses hold. Summing the fresh-shell inequalities over those still below their respective thresholds is valid since the components are disjoint. In particular spatially separated banks can grow simultaneously and pay from disjoint fresh vertex sets.

When two fronts meet, from then on their combined reserve is still present in the merged induced component. It is legitimate to use their summed E and h there; do not assume that the sum of their former nonlinear thresholds is still the threshold of the merged component (different reserve efficiencies can dilute one another). To keep the stronger bill for a chosen subbank, use only that subbank with its actual seed neighborhood. No inference of two logically independent copies of a shared vertex is involved. This makes a concrete growth-versus-merger rule without a separate independence assumption for their exterior paths.

## 4. Fixed guards: every transverse layer of the actual return forest has a bill

Use the optimizing forest, split nodes, active forest segments and nonbridge closure components C of [Pass 705 §3–4](Pass-705.md#3-localize-the-common-return-forest-itself). Write \(k_C\) for active segment count, \(L_C\) for actual active physical length, \(E_C\) for positive regional excess, and \(\Lambda_C=E_C+c_0L_C\). The hypotheses, true exterior and private open region interiors are unchanged.

Fix integer guards \(R_C\ge10\) once and for all, one per component. On each long segment f, of true length \(l>8R_C\), retain the fixed central interval \([2R_C,l-2R_C]\), and explore off the **whole original minimum forest** from the fixed source interval \([3R_C,l-3R_C]\). Only the exploration depth t varies. For integer \(0\le t\le\lfloor R_C/2\rfloor-1\) let \(W_C(t)\) be the union of the central intervals and the off-forest vertices reached from their respective sources through depth t by actual paths meeting T only at their starts. Put \(m_C(t)=|W_C(t)|\), \(s_C(t)=m_C(t)-m_C(t-1)\) for t≥1. Fixed short segments supply no halo. These are nested **private** sets; the unequal-guard disjointness proof of Pass 705 applies simultaneously at all maximal widths and therefore at every smaller depth as well.

Let \(z_C\) count original low vertices in \(W_C(\lfloor R_C/2\rfloor-1)\). For each long segment, induce K on its central interval and reached sites through level t. A source vertex has every F-neighbor in K for t≥1, except that original losses are possible; if its neighbor is another forest site, minimum-tree replacement confines the return to the same central interval. A reached off-forest vertex at distance <t has all off-forest neighbors present; a forest neighbor is reached by an exterior return of cost at most t≤R_C from a source and thus lies inside the fixed interval. No terminal occurs in any of these sets. The only lost-star locations not charged by original low sites are the two fixed end collars of total length \(O(R_C)\) per segment, and the exact fresh off-forest shell at t. In particular
$$
                    \sum_K z(K)\le
                    z_C+C(k_C R_C+s_C(t)).                      \tag{6}
$$
This statement counts vertices of degree below three, not their missing edges, and needs no bound on high degrees. The fixed measured distance remains \(l-4R_C\) by minimal-tree comparison for every t, including t=1. Longer exploration cannot shorten it. The unchanged end portions are charged once and short segments have length ≤8R_C.

Use the local signed-distance estimate and independent circuit lifts exactly as in Pass 705, but at this fixed t, rather than at the minimal cutoff in a range of levels. The same componentwise even-space parity average gives
$$
 \boxed{\Lambda_C\le C_1\{z_C+k_C R_C+s_C(t)
                         +\sqrt{k_C m_C(t)\log(2+m_C(t)/k_C)}\}.}   \tag{7}
$$
The sum over K uses their real sizes and log-concavity as before, and includes the unchanged end portions and short segments. This holds for **every** t in the stated range, and simultaneously across components even with different t. Unlike the average-cutoff estimate, there is no \(m_C/R_C\) boundary term. Optionally retain the sharper sum from the actual terms of [true_nested §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison): if the local path menus have maximum consecutive interval widths \(u_K\) and exact terminal distances \(d_K=l-4R_C\), the square-root-log charge can instead be bounded by
$$
                   \sqrt{m_C(t)\sum_K \log(2+u_K/d_K)} .
$$
In a subcase with all these ratios bounded by an absolute constant this removes the log loss. No uniform such menu bound is assumed.

Choose \(R_C=\lfloor\eta\Lambda_C/k_C\rfloor\) for fixed \(\eta\le1/(8C_1)\), and keep components with sufficiently large \(\Lambda_C/k_C\) so that \(R_C\ge10\). Set aside those with \(z_C>\Lambda_C/(8C_1)\). All set-aside reserves sum to \(O(\sum k_C+z_H)\) since the maximal halos are private. Absorb the fixed guard and original-low terms in (7). Taking \(a_1\le1/(32C_1^2)\) and \(b_1=1/(2C_1)\) as above gives the stronger transverse law
$$
 \boxed{
  m_C(t)\ge
      \min\left\{a_1\frac{\Lambda_C^2}
                    {k_C\log(2+\Lambda_C/k_C)},\
               m_C(0)+b_1\Lambda_C t\right\}.}                  \tag{8}
$$
Indeed, while below the displayed threshold every **actual fresh transverse shell** costs at least \(b_1\Lambda_C\) sites. The square-root absorption is the calculation from §1. The required threshold is reached within
$$
                O\left(\frac{\Lambda_C}
                             {k_C\log(2+\Lambda_C/k_C)}\right)
$$
integer layers, or is paid at depth zero. For a sufficiently large reserve ratio this depth is inside \(\lfloor R_C/2\rfloor-1\), since the guard is a fixed positive fraction of \(\Lambda_C/k_C\); bounded ratios can be absorbed into the original \(O(k_C)\) charge. Explicitly use the ceiling of the positive threshold deficit divided by \(b_1\Lambda_C\). The log-narrower depth refers to **exploration off the forest from the fixed sources**, not to the guard collars or the entire distance from the original radial slab. The latter still includes the actual active travel + fixed enclosing geometry.

This improves Pass 705's private payment by requiring it at incremental depths, not merely at one favorable cutoff. The same method sums (7) over the pure moderate-count slabs of Pass 705 §7 with a common chosen guard \(R_i=\lfloor\eta k/K_i\rfloor\) per slab. Their excess≥ck permits a threshold \(c'k^2/[K_i\log(2+k/K_i)]\) and at least \(c''k\) fresh vertices per transverse layer below it, reached after \(O(k/[K_i\log(2+k/K_i)])\) off-forest steps. These private growth bills coexist across different slabs. Their longitudinal return travel remains at most D in the pure short-travel case; the enclosing depth pad \(D+R_i\) is still valid.

## 5. What this does and does not buy the radius campaign

The result gives a **guaranteed minimum increment** for every complete layer of a witnessed activated reserve before the explicit volume threshold. The prefix version is an actual one-root BFS statement, the return-halo version is an actual different metric on private physical vertices. It is not legitimate to identify transverse layers with consecutive original-root layers. Equations (3)–(5) avoid that error by measuring genuine BFS depths separately.

To prove an absolute k-step factor we still need a mechanism generating reserve comparable to the *current* volume, with enough price per region to put its threshold above that volume. Alternatively we need to control activation sufficiently cheaply and show fresh paid volume regenerates new independent positive regions. Neither follows just by feeding the same bank into (1) after its threshold is paid. This pass does not assert a new unrestricted radius or vertex ceiling, nor a numerical radius floor beyond the ordinary minimum radius≥6. Mabel's radius-six p5 five joint arrangements remain open at the checked head [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9); Clarence and Eastern heads unchanged.

[Deterministic geometry/arithmetic controls](check_pass_706.js), [receipt](check_pass_706.txt) check exact lost-star shell containment, actual depth-front counts, one-front BFS increments, variable-guard private halo isolation, exact measured physical distance, and the threshold absorption. Their deliberately generic synthetic fixtures do not certify dyadic avoidance or instantiate a genuine counterexample; the signed theorem and other published written dependencies are not end-to-end Lean verified.
