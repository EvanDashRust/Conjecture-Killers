# Pass 712 — unconditional polynomial local growth at most roots

1 January 2027 UTC. **Erdős #64 remains OPEN.** We now obtain an unconditional **polynomial lower bound on actual ball volume, simultaneously at every completed radius of a strategically selected root** (indeed at most roots). This meets one of the fallback objectives of the radial campaign. It does not establish a fixed-factor expansion every k steps or a new numerical global vertex bound. The main fresh ingredient from [Pass 711](Pass-711.md) gives a stronger bound on the *number* of unusually thin centers. A separate packing consequence of Mabel's all-scale theorem gives the stronger polynomial exponent, up to a logarithmic factor, for the ubiquitous-root statement. We keep these two inputs distinct.

## 1. Hypotheses and a low-mass center packing theorem

Let H be a true 2-connected dyadic-free minimum, edge-minimized at its order n, \(n\le2N\), and at most one original site of degree below three. Thus every edge has a degree≤3 endpoint: otherwise deletion of an edge with both endpoints of degree at least four preserves connectedness, all degree and defect constraints, and dyadic avoidance, contradicting edge minimality. Let \(B_r(v)\) denote the ordinary actual distance ball, and \(S_r(v)\) its sphere. Fix the absolute all-scale exponent \(0<\delta\le1/4\) used in Passes 708–711.

We first prove that a family of small-radius balls cannot be packed too densely, even if their exterior routes are shared. For sufficiently large integer r, choose q low-degree centers \(v_i\) with pairwise distances at least \(2r+3\), such that \(\operatorname{ecc}(v_i)\ge r+1\) and
$$
                    |B_r(v_i)|\le V,\qquad
                      V\le \eta r^{1+\delta},                  \tag{1}
$$
where \(\eta>0\) is a sufficiently small absolute constant. If V<r+1 there are no such centers by a completed geodesic, so assume \(V\ge r+1\).

For each center let \(h_i(b)\) be the actual number of physical edges between \(S_b(v_i)\) and \(S_{b+1}(v_i)\). Edge minimality gives
$$
                         h_i(b)\le3(|S_b(v_i)|+|S_{b+1}(v_i)|).
$$
Average this over integers \(\lceil r/2\rceil\le b<r\). There is a genuine cut level \(b_i\) in this range with
$$
            h_i=h_i(b_i)\le C V/r,\qquad b_i-1\ge c r.          \tag{2}
$$
Each radius is chosen separately; all these completed balls are disjoint and no edges join different balls, because their centers were \(2r+3\) apart and each radius is at most r. Each root-to-depth-\(b_i+1\) geodesic is real. Root incident edge cuts each have at most three edges. Let U be the union of the chosen \(B_{b_i}(v_i)\), D the union of their root and outward cut edges, \(H_c=\sum h_i\), and \(S=\sum(b_i-1)\). Then
$$
              H_c\le C qV/r,\quad |D|\le H_c+3q,\quad S\asymp qr.
$$
In particular \(|D|=o(S)\) uniformly in q and the chosen centers as r grows under (1).

Apply the separated-ball construction of Pass 711, or the following explicit check of its thin branch. In the i-th middle region, the total inactive forest length from Pass 708 is at most
$$
        C(|B_{b_i}|-1)^{1-\delta}(1+h_i+3)^\delta
                      \le C V/r^\delta \le C\eta r.
$$
The terminal tree physically spans at least \(b_i-1\ge c r\), so choosing eta small makes its active length at least \(c' r\). The local signed-distance estimate on its actual active menus, using optimized minimum cutoffs, has total negative error at most
$$
         C\{1+\sqrt{V(1+h_i+3)\log(2+V/(1+h_i+3))}\}
                   \le C\{1+ V\sqrt{\log(2+r)/r}\}=o(r).
$$
Monotonicity of \(x\log(2+V/x)\) for positive x and (2) justify the upper bound even when the actual cut has fewer edges. This is small since \(\delta\le1/4\). Consequently the middle signed reserve in each chosen ball is at least \(c'' r\), with simultaneous available path menus. Sum over balls; even after the entire actual cut count \(|D|\) is charged at signed price −1 per edge, the net reserve is at least \(c q r\). Singleton roots have no forest price to pay. Every remaining actual active segment lies in the receiver graph outside U, with total number of active segments at most \(C H_c\), regardless of how the exterior components are shared. Exact receiver halos from Pass 711 give at least
$$
               c\frac{S^2}{H_c\log(2+S/H_c)}
                  \ge c'\frac{q r^3}{V\log(2+r)}
$$
distinct vertices **outside the entire union U**. To obtain the second inequality use \(S\asymp qr,\ H_c\le CqV/r\), monotonicity of the denominator in H_c, and \(V\ge r+1\) so \(\log(2+C r^2/V)\le C'\log(2+r)\). This does not add individual ambient volume bounds or treat shared returns as independent. It is their simultaneous signed-reserve bound.

Since all these vertices are in H, we have the new packing estimate
$$
 \boxed{\displaystyle
 q\le C\,\frac{n V\log(2+r)}{r^3}
  \quad\text{for separated low-degree centers satisfying (1).}}   \tag{3}
$$
For \(V=O(r^{1+\epsilon})\), \(0\le\epsilon\le\delta\) in the thin criterion, this gives \(q\le C n\log(2+r)/r^{2-\epsilon}\). The exponent is stronger than the ambient all-scale path packing exponent \(1/(1-\delta)\) for these particularly thin centers. The statement concerns their packing, not the maximum possible number of arbitrary roots. It also remains valid when the selected cut radii differ from center to center; this avoids requiring all centers have a favorable layer at the same radius.

## 2. Thin large balls occur at only a small fraction of vertices

Consider the following set of low-degree vertices at a fixed scale r:
$$
      \mathcal A(r,V)=\{u:\deg_H(u)\le3,\
        \operatorname{ecc}(u)\ge r+1,\ |B_{4r}(u)|\le V\}.
$$
Choose a maximal subset having mutual distances at least \(2r+3\). Its q members satisfy (1) whenever \(V\le\eta r^{1+\delta}\) and r is large. By maximality every vertex in \(\mathcal A\) is within \(2r+2\le4r\) of a selected center, so the q enlarged balls cover \(\mathcal A\). Each selected center's actual \(4r\)-ball has order at most V. Thus \(|\mathcal A|\le qV\). Combine with (3):
$$
                    |\mathcal A(r,V)|
                    \le C n\frac{V^2\log(2+r)}{r^3}.           \tag{4}
$$
This is a count of vertices, not a packing count. No bound on the order of other enlarged balls is assumed.

For an arbitrary vertex w of degree≥4, choose one degree≤3 neighbor u; such a neighbor exists by true edge minimality. For a low-degree w choose u=w. The mapping has at most four preimages per chosen u (itself and at most three actual neighbors). We have
$$
 B_{4r}(u)\subseteq B_{4r+1}(w),\quad
               \operatorname{ecc}(u)\ge\operatorname{ecc}(w)-1.
$$
Hence a vertex w with \(\operatorname{ecc}(w)\ge r+2\) and \(|B_{4r+1}(w)|\le V\) maps into \(\mathcal A(r,V)\). It follows that for **all vertices**, for large r and \(V\le\eta r^{1+\delta}\),
$$
 \boxed{\displaystyle
   |\{w:\operatorname{ecc}(w)\ge r+2,\ |B_{4r+1}(w)|\le V\}|
                       \le C n\frac{V^2\log(2+r)}{r^3}.}        \tag{5}
$$
With \(V=\eta r^{1+\delta}\) this fraction is \(O(r^{-(1-2\delta)}\log(2+r))\), tending to zero with a fixed positive power. With \(V=O(r)\) it is \(O(\log r/r)\). These are actual local growth obstructions for nearly every root, rather than a global order estimate. No assumption on a maximum ambient degree, independently reroutable exterior, or density floor beyond the true degree minimum was introduced. The one possible defect is among the allowed low-degree vertices.

Eligibility is important: we count only centers with enough actual available distance. A ball already containing the whole graph when the prescribed root eccentricity is too small cannot be used to generate a through-path at that scale.

## 3. An independent all-scale packing consequence

For the stronger exponent in the ubiquitous-root statement, there is also a simpler packing argument from [Mabel's all-scale physical path theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md#1-the-result). It is useful to make this older input explicit rather than attribute it to the new two-cut mechanism.

Let q arbitrary real roots have mutual distance at least \(2r+3\) and eccentricity at least r. Pick one actual geodesic of length r from each. The r-balls are disjoint, so these q paths are pairwise vertex-disjoint, and H itself is a 2-connected block. The all-scale theorem in H, with at most one original low vertex, gives
$$
             q(r+1)\le C n\left(\frac{1+z+q}{n}
                                                 +\frac1N\right)^\delta
                        \le C' n^{1-\delta}q^\delta.
$$
The last step uses q≥1, \(z\le1,\ n/N\le2\). Writing
$$
                    p=\frac1{1-\delta}>1,
$$
we obtain the generic packing bound \(q\le C n/r^p\). This is weaker than (3) for very thin centers, but requires no upper volume condition. Apply it to a maximal separated subset of **all** vertices having eccentricity≥r and actual \(B_{4r}\) order at most V, and cover that set by its enlarged balls as before. We get the complementary bound
$$
 \boxed{\displaystyle
 |\{w:\operatorname{ecc}(w)\ge r,\ |B_{4r}(w)|\le V\}|
                          \le C n V/r^p}                       \tag{6}
$$
for any V≥0 and r≥1 (adjust constants for small r). This part needs true 2-connectivity but not edge minimization or low-degree root selection. Combine (5) and (6) when both apply; for small V the new bound (5) has a considerably better power of r than (6). For larger target volumes the generic packing estimate supplies the useful exponent p.

## 4. Most roots grow polynomially at every completed radius

Fix any desired exceptional fraction \(0<\lambda<1\). Take dyadic integers \(r=2^j\) with \(j\ge j_0\), where \(j_0\) is a sufficiently large **absolute** constant depending on \(\lambda\) and the proven all-scale constants, not on H's order. Use threshold
$$
                         V(r)=\frac{r^p}{\log^2(2+r)}.
$$
By (6), at most \(C n/\log^2(2+r)\) vertices with eccentricity≥r fail the volume threshold for \(B_{4r}\). Since \(\log(2+2^j)\ge c j\), the sum of these fractions over j≥j0 is at most \(C'/j_0\), which we make at most \(\lambda\). There is no assumption of independence across scales: use the union bound on the actual set of vertices. Scales above the actual eccentricities have empty failure sets. Thus at least \((1-\lambda)n\) vertices are good **simultaneously** at all selected dyadic scales for which their eccentricity is at least r.

Take any one of these good vertices w and any integer \(0\le t\le\operatorname{ecc}(w)\). For sufficiently large t choose a dyadic integer r with \(4r\le t<8r\) and \(r\ge2^{j_0}\). The scale is eligible because \(t\le\operatorname{ecc}(w)\) and r≤t. By ordinary ball containment,
$$
              |B_t(w)|\ge |B_{4r}(w)|
                     > \frac{r^p}{\log^2(2+r)}
                     \ge c_\lambda \frac{(t+1)^p}{\log^2(2+t)}.
$$
The small completed radii not covered by these dyadic choices satisfy \(|B_t(w)|\ge t+1\) by a genuine geodesic. Decrease \(c_\lambda>0\) by a fixed factor depending only on the absolute cutoff to cover that entire finite range, including t=0. We have therefore proved
$$
 \boxed{\displaystyle
 \text{at least }(1-\lambda)n\text{ roots }w\text{ satisfy }
  |B_t(w)|\ge c_\lambda\frac{(t+1)^p}{\log^2(2+t)}
       \quad\text{for every integer }0\le t\le\operatorname{ecc}(w).}   \tag{7}
$$
In particular for any \(1<\sigma<p\) there is an absolute \(c_{\lambda,\sigma}>0\) such that the same roots have \(|B_t(w)|\ge c_{\lambda,\sigma}(t+1)^\sigma\) at every completed radius. This follows from the fact that the polynomial \(x^{p-\sigma}\) dominates \(\log^2(2+x)\), with a positive minimum of their ratio on x≥1. The exponent and constants are written but unevaluated because the all-scale theorem's constants are unevaluated.

If we specifically want a degree≤3 root for the ordinary two-layer law of Pass 710, select \(\lambda<1/4\). In the edge-minimum host at least n/4 vertices have degree≤3, because each high vertex can be assigned to an adjacent low vertex and every low vertex has at most three neighbors. Thus a good degree≤3 root exists. It satisfies the uniform polynomial bound through **its own eccentricity**, not just the minimum radius of H. The ordinary defect root may or may not belong to the good set; we have not claimed it does.

There is a second, stronger-in-frequency statement at the thinner threshold. Taking \(V(r)=\eta r^{1+\delta}\) in (5), and the same dyadic union bound for \(B_{4r+1}\) instead of \(B_{4r}\), the exceptional fraction is at most
$$
                C\sum_{j\ge j_0}(j+1)2^{-j(1-2\delta)}
                    \le C' (j_0+1)2^{-j_0(1-2\delta)}.          \tag{8}
$$
At each completed t≥\(4\cdot2^{j_0}+1\), take the largest dyadic r with \(4r+1\le t\); then r≥\((t-1)/8\), eccentricity≥r+2, and the failure test applies. Hence all roots outside that exponentially small-in-j0 exceptional fraction have \(|B_t|\ge c(t+1)^{1+\delta}\) uniformly at these scales, with the small-radius range handled by a constant adjustment if desired. Result (7) gives the stronger exponent (up to logarithms), whereas (5), (8) quantify much more sharply how rare the extremely thin centers are. They are distinct uses of the two packing inputs.

## 5. What has and has not been achieved

Equation (7) is an **unconditional general local polynomial lower-volume theorem**, within the true 2-connected minimum hypotheses, at strategically selected roots and in fact for almost all roots. It does not merely say that the *whole host's* order increases with its radius. Every completed ball along the selected root must already contain at least a fixed polynomial number of vertices. Numerically this cannot yet be evaluated because \(\delta\) and the comparison constants have no explicit values. The older global all-scale bound already gives \(n\ge c R^p\) for the radius R of H, so we do not claim that (7) improves that global order-versus-radius relation, or a numerical vertex floor. The local simultaneously-in-radius content is the new synthesis; the generic packing argument of §3 is a direct consequence of that older theorem. The genuinely new thin-center rarity bound in (5) uses the separated signed-cut reserve, which cannot be obtained at its stronger exponent from the generic packing argument alone.

A lower volume polynomial is not an increment law: individual layers may still be thin or stall even when a ball is above this threshold. Indeed a ball could pay a large amount early and then grow slowly. The next target is to force renewed reserve on successive relative scales, or to control the collective exterior escapes that thin balls use. The earlier ordinary two-layer inequality remains useful alongside (7). This is progress on the user's explicit fallback objective, not a fixed-block exponential theorem.

### Controls and status

[Deterministic controls](check_pass_712.js), [receipt](check_pass_712.txt) check actual maximal packing covers, low-degree cut averaging, disjoint adaptive ball choices, the high-to-low map and its eccentricity and multiplicity constraints, the packing inversion and dyadic-scale conversion. They are generic graph geometry and arithmetic controls, not a dyadic-free census or an end-to-end Lean verification of the underlying theorems. The local theorem is written and conditional only on the true 2-connected minimum hypotheses and existing signed/all-scale proof inputs. No counterexample, unrestricted vertex ceiling, or numerical radius floor beyond ordinary radius≥6 is claimed. 
