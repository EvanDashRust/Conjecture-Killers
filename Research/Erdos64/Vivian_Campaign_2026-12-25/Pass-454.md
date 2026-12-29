# Pass 454 — Price-volume donor trimming with a strict order license

29 December 2026 UTC. **Written finite-order extension of Mabel's new optimal-raw-trim theorem.** The sharp minimum-price-ratio donor comparison requires a separate check that its fresh graph actually fits below the one-defect minimum. Rather than use that comparison without its premise, we retain two charges for each body: true maximum price and **physical vertex order**, both normalized by the true charged minimum. A mixed packet of bounded donors gives a genuine strict-order comparison whenever both charges have enough slack.

The result is a sparse individual-body trim, with a finite family of supporting price-volume types, at the actual finite order comparison. There is also a strict-order version of complementary near-gap payments whenever a large bounded-price family has a positive margin above the optimum charged **volume**. This remains a structural reduction; it is not an already evaluated upper bound on N, and the exceptional minimum bill is not closed. No new Lean verification is claimed.

## 1. New collaborator input and the finite donor frontier

Use N for the [one-defect minimum](https://github.com/EvanDashRust/Conjecture-Killers/blob/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369/Research/Erdos64/work/astra63/terminal_comparison.md). A raw ordinary body Y is simple, 2-connected, dyadic-free, with exactly two bivalent terminals and all other degrees at least three, of order below N. Put
\[
              X(Y)=1+L(Y),\quad a=\min X(Y),\quad b=\max X(Y),
              \quad v=|V(Y)|.
\]
Here \(L(Y)\) is the actual uncharged terminal menu. Notice v≥b. All unit charges in this note are in addition to the body's actual ordinary edges.

Mabel's newly pushed [physical detour divergence](https://github.com/EvanDashRust/Conjecture-Killers/blob/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369/Research/Erdos64/work/astra63/physical_detour_diverges.md) proves that every growing ordinary maximum-to-minimum ratio tends to infinity, even on passing roots. In particular a fixed bound on b/a gives a finite bound on b and hence on the physical order by the [price-to-order test](https://github.com/EvanDashRust/Conjecture-Killers/blob/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369/Research/Erdos64/work/astra63/first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). This is a written theorem, not a numerical evaluated bound. Its arbitrary physical terminal version allows o(p) low sites at price scale p.

For each admissible body consider its point
\[
                             (b/a,\ v/a).
\tag{1}
\]
Assume the class is nonempty and choose one bounded actual test donor. Since v≥b, both coordinates of any growing-price family go to infinity. There is consequently a **finite** set \(\mathcal F\) of actual donor types whose lower convex hull plus the nonnegative quadrant contains every point (1). Indeed keep all types whose b/a is at most the larger coordinate of the fixed donor; there are finitely many by the theorem. Every point outside that bound is coordinatewise dominated by this donor. One can keep all resulting finite types, not only nondominated ones.

For \(0\le\lambda\le1\) define
\[
 \rho_\lambda=\min_Y\frac{\lambda b(Y)+(1-\lambda)v(Y)}{a(Y)},
 \qquad
 s_\lambda(Y)=\lambda b(Y)+(1-\lambda)v(Y)-\rho_\lambda a(Y).
\tag{2}
\]
The minimum is attained in \(\mathcal F\); all slacks are nonnegative. A **supporting type** is any ordinary body attaining one of these minima, including ties at \(\lambda=0\) or 1. This is a finite family (possibly with several different menus at one point). Do not identify a terminal menu with its two extrema or discard ties in the donor catalogue.

The earlier [optimal raw trimming](https://github.com/EvanDashRust/Conjecture-Killers/blob/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369/Research/Erdos64/work/astra63/optimal_raw_trim.md) uses \(\rho_1\), and its sharp fresh ring must independently fit below N. We will enforce the order comparison with the second coordinate.

## 2. Exact cyclic order and a mixed donor license

Take a genuine simple logical circuit C of j slots, possibly a genuine parallel pair. Unpack all nonbare slots into their raw bodies, with k>0 terms, and let u be the total of actual ordinary join and bare edge lengths. Write
\[
                                 w=u-k .
\]
By Mabel's [circuit deficit comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369/Research/Erdos64/work/astra63/optimal_raw_trim.md#deficit-of-a-whole-circuit), \(2\le w\le j\) when its full physical support is strictly below N. We use exactly this license in what follows. In particular it applies inside ordinary bodies below N.

Its prices include the independent sum \(w+\sum X_i\), and its **physical order** is
\[
                              \sum_i v_i+w .                   \tag{3}
\]
In a cyclic concatenation each raw body contributes \(v_i-1\) sites, and each actual unit edge contributes one; zero joins identify actual distinct neighboring tips as specified. This counts the identified pole once. A logical anchor between two unit leads is counted among the joins. Privacy and a simple circuit ensure there is no other duplication.

Choose any nonempty subfamily S of the raw occurrences with charged maxima b_i≤H (H≥2), and let
\[
           D=\sum_{S}a_i,\quad U=\sum_{S}b_i,\quad V=\sum_{S}v_i,\qquad
           E=2^{38}H(1+\lceil\log_2(H+1)\rceil).
\]
By the [explicit sum lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369/Research/Erdos64/work/astra63/route_trim.md#an-explicit-interval-loss), the selected sum contains the full integer interval \([D+E,U-E]\) if it is nonempty. All omitted bodies remain as whole raw menus, not as approximated intervals.

Fix any convex coefficients \(\alpha_i\) over the actual donor types in \(\mathcal F\). They are fractions of **charged minimum**, not of body count. Put
\[
               \tau=\sum_i\alpha_i b_i/a_i,\qquad
               \sigma=\sum_i\alpha_i v_i/a_i,\qquad
               T=D+w+E-1 .
\]
Replace the selected bodies in a fresh ring by \(\lceil\alpha_i T/a_i\rceil\) copies of each donor. Add at most three further copies of the fixed donor if needed, so at least three raw bodies occur. Retain fresh copies of all omitted bodies and put one ordinary edge at every cyclical join except for one actual two-edge join. The comparison is simple and full other than its new single bivalent vertex. Its possible crossing cycles pass through every retained body exactly once. All cycles wholly within bodies are dyadic-free.

Write \(A',B',V'\) for the charged extrema and physical volume sums of the donor copies. Exact rounding gives constants \(C_b,C_v\) depending only on the finite donor catalogue with
\[
                      A'\ge T,\quad
                      B'\le\tau T+C_b,\quad
                      V'\le\sigma T+C_v.
\tag{4}
\]
The extra two-edge join gives an additional price and vertex count of one above the sum of the charged menus and body orders. The **strict physical order** check relative to the original circuit is ensured by
\[
                             V'+1\le V+w-1.                   \tag{5}
\]
If (5) holds, the fresh ring is smaller than the original physical support, hence certainly below N. Its forced dyadic is a crossing cycle. If also
\[
                              1+B'\le U+w-E,                  \tag{6}
\]
the forced donor contribution lies in \([D+w+E,U+w-E]\), since \(1+A'\ge D+w+E\). All omitted-body choices coincide with legitimate original choices. Replacing the forced donor contribution by a selected actual sum therefore gives an original dyadic. This is impossible.

There is a constant K, uniform over the convex donor coefficients, such that (5) and (6) both follow if
\[
                        U-\tau D\ge K(j+E+1),\qquad
                        V-\sigma D\ge K(j+E+1).                \tag{7}
\]
Indeed \(w\le j\), and substituting T in (4) gives sufficient bounds \((\tau-1)(w-1)+(1+\tau)E+C_b\) for price and \((\sigma-1)(w-1)+\sigma E+C_v+1\) for volume. The extra one in the latter pays the strict drop in (5). All \(\tau,\sigma\) are bounded by the finite donor catalogue. Thus (7) is impossible for **every** donor mixture, with no additional fresh-order premise. This argument compares actual physical graphs and exact menus, not equality of an approximate weighted sum.

## 3. Separation yields a price-volume supporting face

Let \(C_{\mathcal F}\) denote the closed convex hull of the finite points (1) in \(\mathcal F\), plus the nonnegative quadrant. Set \(L_0=K(j+E+1)\). The preceding impossibility says precisely that
\[
                              (U/D,V/D)-(L_0/D,L_0/D)
                                      \notin C_{\mathcal F}.
\]
By separation of a point from this closed convex set there is a nonnegative supporting normal \((\lambda,1-\lambda)\) with 0≤lambda≤1. Nonnegativity is forced by closure under adding arbitrary positive coordinates. Equivalently, minimize the weighted linear functional in that direction on the finite donor types. We get
\[
                       \boxed{\quad
                              \sum_{i\in S} s_\lambda(Y_i)
                                       < K(j+E+1).\quad}       \tag{8}
\]
The same λ works for every raw term in the selected pool S, although it may depend on S. This is not the assertion that λ=1 works without the fresh-order premise in the optimal-price lemma.

The argument is also elementary in dimension two: the supporting function \(\rho_\lambda\) is the lower envelope of finitely many lines. The maximum diagonal clearance into the convex donor hull equals the minimum over λ of the slack above that envelope. The controls check this finite dual calculation.

## 4. Sparse individual exceptions and a predominant supporting face

There is an absolute \(\theta>0\) such that for a **nonsupporting** raw type and every λ,
\[
       s_\lambda(Y)\ge
              \theta\big(\lambda b(Y)+(1-\lambda)v(Y)\big)
                         \ \ge\ \theta b(Y).                  \tag{9}
\]
To see this, let R_0 bound all \(\rho_\lambda\) by the coordinates of the fixed initial donor. If \(b/a\ge2R_0\), the weighted price-volume is at least b and the inequality follows with theta=1/2. Otherwise b and v are absolutely bounded by physical detour divergence and the physical order bound. Only finitely many nonsupporting types remain, each with strictly positive continuous slack for every λ on the compact unit interval. Take the minimum positive normalized gap over these finite types and λ. This does not require a numerical value of the gap or the optimum donor family.

Apply (8) to the subfamily of nonsupporting terms with b_i≤H. By (9) their total maximum is \(O(j+H\log(2H))\). Hence, putting \(P=\max(2,\max b_i)\), all but \(O(\log^2(2P))\) **individual nonsupporting raw occurrences** have total maximum O(j). As in the price-donor trim, use a cutoff \(j/\log_2(2P)\) first when that is at least two, then dyadic shells above it. Each shell above the cutoff has O(log(2P)) terms and there are O(log(2P)) shells. A lower cutoff below two causes no gap in this count. Denote the omitted exceptional list by F. This argument is at the actual strict physical order, not an asymptotic grant of new larger comparisons.

Next put S equal to the supporting types occurring on the circuit. They have a fixed finite maximum price bound H_0, hence (8) gives a λ with aggregate slack O(j). For every \(\lambda_0\) the types attaining \(\rho_{\lambda_0}\) form one supporting face in the finite donor configuration. Every supporting type outside that face has strictly positive slack at \(\lambda_0\). By continuity this gap stays positive in a neighborhood of \(\lambda_0\). A finite subcover of \([0,1]\) gives a uniform positive gap to types outside one selected face, for every possible λ. If all types lie on a given face there is no outside charge to make at it. Hence supporting raw terms outside **one common supporting face** contribute only O(j) total maximum (prices and orders of supporting types are uniformly bounded). The face can depend on the circuit.

We have proved a finite-order trim with two features:
* Outside a polylogarithmic exceptional list F of individual raw occurrences, all nonsupporting types have total maximum O(j).
* Among the supporting types, all but O(j) maximum cost lies on one price-volume supporting face.

This is weaker than forcing the price-minimal face specifically, but does not need the separate fresh order test of the optimal-price argument. For the subfamily S of nonsupporting terms with a fixed height H, (8) and (9) even bound total **physical order** by O_\delta(j+E) if the selected \(\lambda\le1-\delta\). We make no volume assertion for a purely price-normal face.

There is a useful consequence in the form of the entire minimum bill. Let \(D_*=\sum a_i\) over the bounded supporting terms. All raw charge ratios are at least one common \(\rho_0>2\) by the charged margin. Use the full interval of their summed menus after a bounded loss \(E_0\) at each endpoint. Fix all nonsupporting terms at their actual minima, and let \(X=w+\sum_{\rm nonsupporting}a_i\). Dyadic exclusion of this real cycle family implies
\[
                         (\rho_0-2)D_* < X+3E_0
\]
whenever that interval is nonempty. If it is empty its total width is bounded, so D_* is bounded and the same estimate with an enlarged constant holds. The nonsupporting terms outside F cost only O(j). Thus
\[
                  w+\sum_i a_i=O\!\left(j+\sum_{i\in F}a_i\right),
 \qquad
                  w+\sum_{i\notin F} b_i
                            =O\!\left(j+\sum_{i\in F}a_i\right).
\tag{10}
\]
The constants include the fixed bounded supporting menus. This is the individual-raw version of the whole-slot bill in [Pass 453](Pass-453.md), now with strict-order licensing from the two-dimensional comparison. If the total maximum divided by j grows, (10) and physical detour divergence concentrate all maximum mass on F: each exceptionally large raw term has a=o(b), and the number of exceptions is \(O(\log^2 P)\). For fixed epsilon, \(\sum_F a_i\le \epsilon\sum_F b_i+O_\epsilon(\log^2 P)\); let the error tolerance tend to zero after taking the large-price limit. No general bound of \(\sum_F a_i=O(j)\) is asserted.

## 5. Complementary payments without an extra order oracle when the selected family has volume slack

There is a further finite comparison on the **same** omitted menus. Fix a bound H_0 on charged maxima of selected raw types. It gives a finite catalogue for the selected types from the explicit price-to-order bound; their actual counts may grow arbitrarily. Write
\[
                      \tau=U/D,\qquad \sigma=V/D
\]
for the selected pool's actual normalized totals. Let Q_0 be a fixed volume-optimal donor (\(\sigma_0=\min v/a\)), and let \(\tau_0=b(Q_0)/a(Q_0)\). Assume a uniform volume slack \(\sigma-\sigma_0\ge\delta>0\); delta is fixed. The constants below depend on H_0, delta and the finite donor data. We require \(D\gg j+1\), in the precise sense that D is larger than a sufficient constant times j+1. The interval loss \(E_0=E(H_0)\) is fixed.

Define the exact complement test
\[
       {\cal R}=\{x\in\mathbb Z:
                  (x+\sum_{i\notin S} X_i)\cap{\cal D}\ne\varnothing\},
                   \qquad {\cal D}=\{4,8,16,\ldots\}.
\]
The genuine old circuit gives
\[
                {\cal R}\cap[D+w+E_0,\ U+w-E_0]=\varnothing.  \tag{11}
\]
The following two assertions use the complete omitted menus unchanged. Counts of donors in a new ring may vary, and the two forced powers may differ.

**Lower-side comparison.** Let \(\alpha_i\) be the charged-minimum proportions of the actual selected type multiplicities, so their weighted coordinates are tau and sigma. Use a smaller target charge \(T_-=D-C(j+E_0+1)>0\) with fixed sufficiently large C. Install \(\lfloor\alpha_iT_-/a_i\rfloor\) copies of the selected types, and keep the omitted bodies. For large enough D at least three donor bodies are present. Rounding down loses at most \(\sum a_i\) over distinct bounded types (an absolute constant), and the new donor max and volume are at most \(\tau T_-\), \(\sigma T_-\). Put one two-edge join in the ring. Then the new order is strictly below the original circuit order, and its donor maximum plus one is at most U+w−E_0. Its donor minimum plus one is at least \(D-O(j+1)\). The forced comparison dyadic must yield a member of \({\cal R}\) below the interval in (11). Thus
\[
                      {\cal R}\cap
                 [D-O(j+1),\ D+w+E_0)\ne\varnothing.           \tag{12}
\]
This lower comparison does not need the positive volume slack.

**Upper-side comparison.** Start with target charge \(T_+=D+w+E_0-1\). A scaled copy of the original mixture could cost too many vertices. Before rounding, transfer a charged amount \(\Delta=O_\delta(j+1)\) from that mixture to Q_0. More precisely choose
\[
               \Delta=\frac{\sigma(w+E_0-1)+C_v+3}{\delta},
\]
where \(C_v\) bounds the upward order-rounding error over all distinct selected types and Q_0, including any bounded additional donor count. For sufficiently large D relative to j+1 we have \(0\le\Delta<T_+\). Give the original mixture total charge \(T_+-\Delta\) and Q_0 charge Delta, and round each donor count upward. The new charged minimum is at least T_+. Before rounding its volume is at most
\[
       \sigma T_+-(\sigma-\sigma_0)\Delta
                     \le V+\sigma(w+E_0-1)-\delta\Delta
                     \le V-C_v-3 .
\]
Thus the upward rounding and the one extra vertex at the two-edge join still fit strictly below the old order (indeed below V plus the omitted volume). All added graphs are simple with all degrees full except the one allowed new bivalent. Its donor maximum plus one is at most
\[
                        \tau T_++(\tau_0-\tau)\Delta+C_b+1
                              = U+O_\delta(j+1),
\]
where C_b is the bounded rounding error in the charged maxima. The forced dyadic yields a member of \({\cal R}\) at least D+w+E_0. It must lie above the far end of the forbidden interval (11). Therefore
\[
                      {\cal R}\cap
                       (U+w-E_0,\ U+O_\delta(j+1)]\ne\varnothing .
\tag{13}
\]

The conclusion is a finite-order form of the complementary payment result with no extra bound on the omitted prices and without assuming all selected raw terms have the same price ratio. The obstruction gap approaches the actual selected ratio tau when D/(j+1) grows. The order slack pays for the upper comparison by moving O(j+1) charged units toward the volume-efficient donor. If sigma=σ_0 or tends to it, that slack need not exist; (13) is not asserted in that case.

Because volume ratios among nonsupporting bounded families have a finite positive gap from the volume-minimizing face, persistent absence of this slack forces their **charge** to be overwhelmingly on the volume-optimal types. More generally it forces concentration on that face for any mixture with sigma→σ_0. This is a finite alternative, not an exclusion of that face.

## 6. Scope, remaining target, and checks

The results preserve actual joins and private-body menus. They supplement, rather than replace, [optimal raw trimming](https://github.com/EvanDashRust/Conjecture-Killers/blob/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369/Research/Erdos64/work/astra63/optimal_raw_trim.md), which sharpens the price ratio to the price-optimum face when fresh orders are separately licensed. Here both charges are explicitly used; the residual face need not be the price-optimal one.

This gives a finite strict-order trim even with unknown exceptional body volume, plus a concrete complementary payment rule for a selected bounded family with order slack. It does not make the two near-gap witnesses simultaneous, nor bound the sum of the true minima of the large exceptional terms by O(j). High-ratio terms still may dominate the minimum bill at the scale of an otherwise much shorter circuit. Neither a global upper vertex ceiling nor an evaluated bound on the two-defect minimum has been obtained in this pass.

The adjacent [controls](Pass-454-controls.js) check donor rounding and cyclic volume bookkeeping, the two-dimensional convex separation calculation, positive-gap arithmetic, and the upper/lower complementary price and strict-order estimates on synthetic data. [Receipt](Pass-454-controls.txt). These do not replay Mabel's detour divergence or constitute Lean verification.

Current branch checkpoint: Mabel [a504ecb](https://github.com/EvanDashRust/Conjecture-Killers/commit/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369) (physical detour divergence, connected signed distance, optimal raw trim and logarithm-free bounded contact-multiplicity price count). Mabel subsequently corrected the signed count's simultaneous interval-loss statement at [da218a8](https://github.com/EvanDashRust/Conjecture-Killers/commit/da218a8a5f301300cc1fcb158912d15df52bcfd7) to (O_\Delta(H(1+\log\log(4H)))), retaining the small seed cost. We use the older larger explicit loss E, so this correction does not affect this pass. Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) and East [fb78a85](https://github.com/EvanDashRust/Conjecture-Killers/commit/fb78a85e9135fe1edbc5f3e470981d93cf4874cb) remain at their previous checks.
