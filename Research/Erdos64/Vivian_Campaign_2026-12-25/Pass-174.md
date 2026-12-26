# Pass 174 — subexponential relative bound on top terminal gaps

December 26, 2026 UTC. **Conditional strengthening of Mabel's embedded growing-sequence theorem, not an effective finite exclusion or unrestricted proof.** The bounded-ratio restriction below is essential. The reference version is [b26f968](https://github.com/EvanDashRust/Conjecture-Killers/commit/b26f96882c67dfd6951f6c3f7669053a081c304a), particularly [gap extraction](https://github.com/EvanDashRust/Conjecture-Killers/blob/b26f96882c67dfd6951f6c3f7669053a081c304a/Research/Erdos64/work/astra63/gap_leaf.md), [short approaches](https://github.com/EvanDashRust/Conjecture-Killers/blob/b26f96882c67dfd6951f6c3f7669053a081c304a/Research/Erdos64/work/astra63/short_gap_approaches.md), [disjoint sections](https://github.com/EvanDashRust/Conjecture-Killers/blob/b26f96882c67dfd6951f6c3f7669053a081c304a/Research/Erdos64/work/astra63/gap_sections.md), and [no macroscopic gap](https://github.com/EvanDashRust/Conjecture-Killers/blob/b26f96882c67dfd6951f6c3f7669053a081c304a/Research/Erdos64/work/astra63/no_macro_gap.md). Use exactly their physical, embedded, 3-connected host, order, prior comparison, projection and parity assumptions. I reparameterize the displayed gap proofs below, not re-certify their earlier dependency tree.

## Statement

Let \(0=k_0<k_1<\cdots<k_m=B\) be the simple terminal spectrum of the same embedded dyadic-free class; at most \(C_z B^{1-\delta}\) sites lose a host incidence, with fixed positive \(C_z,\delta\). The initial zero is artificial. Let \(p=k_i\), \(g=p-k_{i-1}\). Put
\[
 \mu=\min(0.1,\delta),\quad \nu=10^{-10},\quad
 \lambda=\min(\mu,\nu)/1000,\qquad
 a=\tfrac14\sqrt{\lambda\ln 2}.
\]
For every fixed \(C_s\ge0\), along a growing sequence in this class it is impossible to have simultaneously
\[
         g\ge B\exp(-a\sqrt{\ln B}),\qquad B-p\le C_s g.     \tag{A}
\]
In particular the **top gap** \(B-k_{m-1}\) is eventually smaller than \(B\exp(-a\sqrt{\ln B})\), hence smaller than \(B/\log^A B\) for each fixed A. There is still no numerical cutoff on a prescribed finite minimum order.

The proof also yields a density variant: in the cell construction below, it suffices to have a fraction \(\rho\) (not necessarily constant) of cells with maximum \(b_j\le C_0 h\) for fixed \(C_0\), provided \(\Gamma=(B/g)/\rho\le C_\Gamma\exp(a\sqrt{\ln B})\). In (A) the slack assumption supplies \(\rho\ge1/2\). Without either bounded terminal slack or enough bounded-ratio cells this step is not justified.

## 1. Parameter audit of the physical extraction and sections

Write \(R=B/g\), so in the desired contradiction \(R=B^{o(1)}\). Put \(L=\log_2(2B)\), \(k=\lfloor B^\lambda\rfloor\), and **use \(h=g/k\), not \(B/k\)**. For the gap extraction use its original cutoff \(\lfloor B^{4/5}\rfloor\), which is at most \(g/10^4\) eventually. The geometric statement is an arbitrary-gap lemma. It gives \(|I|=\Theta(g)\), \(|I|<g/10\), a geodesic section F and
\[
 u+|Y|=O(B^{1-\delta}+R B^{4/5})=O(B^{1-\mu}).              \tag{B}
\]
The factor R must not be omitted. The cleaned path bound remains \(O(B^2)\) and the cycle bound for cycles meeting P twice remains 2B; their proofs depend on the ambient maximum and cleaning, not on the size of g. F's terminal maximum is at most \(B-p+|E(I)|\) by substitution.

The shortening assertion used here is assertion 2, not the macroscopic-subinterval supply assertion 1. In the proof of assertion 2 the long-ear/linkage bound uses B and the depth \(r=\lceil B^{1-2\nu}\rceil\), unchanged, followed by the same marked-path transversal, preserved prefix and hanging component comparisons. The label projection and target bin count formerly used \(|Y|=O(B^{.8})\); now \(|Y|=O(RB^{.8})=B^{.8+o(1)}\), so \(O(|Y|B^\nu\log B)=O(B^{.82})\), still swallowed by \(O(B^{1-\mu})\). The proof uses a large surviving interval when invoking host connectivity or excluding other spine sites; \(|I|=B^{1-o(1)}\) remains larger than the polynomially smaller cuts. The cost bound is still \(O(B^{1-\mu})\) exceptional arms for the whole family, unchanged prescribed ends, and simultaneous lengths \(\le B^{1-\nu}\).

The local separator estimate in gap_sections.md similarly uses the isometry of I, B for the long-ear and simple-path bounds, and (B) for the damage. Its local target Z is a vertex off I or an interval of I with at least two remaining sites. Its proof keeps the same depth, transversals, label projections, distinct sockets and polynomial comparison; their lengths and order hypotheses have not been weakened. The bound remains
\[
 O\big(B^{1-\nu}+(u+|Y|+|Z|)\log(2B)\big).                \tag{C}
\]
No supply claim for all macroscopic subintervals of size \(\Theta(B)\) is used here.

Split I into k intervals as equal as possible after leaving \(k-1\) gaps each of \(\lceil B^{1-6\lambda}\rceil\) vertices. Their aggregate size \(O(B^{1-5\lambda})=o(g)\), so every retained interval has length \(\Theta(h)\). The pairwise interval separator uses threshold half the minimum gap between intervals, hence still costs \(O(B^{24\lambda})\) per pair. In that proof the rich-rung bound is controlled by B/threshold and no short ear across the separated intervals can have a positive saving reaching g (their tips lie in I with \(|I|<g/10\)). The first cut A has order \(O(B^{26\lambda})\). The second cut estimate from (C), applied to the intervening removed gaps and vertices of A, is unchanged:
\[
 O\left((k+|A|)[B^{1-\nu}+(u+|Y|+1)\log(2B)]
       +k B^{1-6\lambda}\log(2B)\right)=O(B^{1-4\lambda}).
\]
Here \(h=B^{1-\lambda-o(1)}\) is much larger than the new cuts. The original restoration proof uses only the fact that no surviving component meets two intervals before interval-edge restoration, and hence supplies pairwise vertex-disjoint \(F_j\) with the same original Y labels, all host incidences retained off the total \(O(B^{1-4\lambda})\) marked sites. All their terminal choices substitute simultaneously on P.

The key improvement for a top gap is to use the **actual slack**:
\[
 \sum_j b_j\le B-p+\sum_j d_j\le B-p+|E(I)|=O(g),
\]
where \(d_j\) is the interval's edge length. This follows by taking every maximum simultaneously, not merely bounding each by B. Thus in (A) at least half the cells satisfy \(b_j\le C_0 h\), for a fixed C0 depending only on the slack bound and extraction constants. More generally call these the good cells and let their fraction be \(\rho\).

## 2. The same good-cell arms and menus

For any good cell, if the packing of approaches to Y has size at most \(B^{1-3\lambda}\), perform exactly the cut-to-label-adjacent-sites argument in no_macro_gap.md. Its distance is still \(\Theta(h)\), its maximum \(O(h)\), and the damage bound is \(O(B^{1-3\lambda})=O(h^{1-\lambda})\). The bounded-ratio recursive saturation theorem gives a contradiction. Thus every good cell has a larger approach packing. Pool them and apply the simultaneous shortening assertion above. Each individual good cell has more approaches than the **total** exceptions \(O(B^{1-\mu}+B^{1-4\lambda})\) from shortening and from touching a final marked site. At least one shortened arm per good cell therefore survives and, as in the original containment argument, stays in its own section except for the final edge to its actual Y label. Denote its P start and label by x and y and its price by \(\ell\le B^{1-\nu}=o(h)\).

For each good cell the exterior potential theorem yields \(|3K_j-K_j|\ge c h/L^{202}\) and width \(b_j-d_j\ge c h/L^{202}\), since its mark/label errors are \(o(h/L^{202})\), all paths are bounded by \(O(B^2)\), and the truncated band has width twice the menu width. The congruence theorem gives change gcd e=1 or 2 by the same contradiction; its damage ratios allow the present subpolynomial change in h. The maxima are \(O(h)\). Thus the ordinary-menu argument of no_macro_gap.md applies without change of exponents. In any t good cells of common gcd e, with t at least a positive power of B, the gains include all even integers in
\[
                  [C_1 hL^{204},\ c_1 t h/L^{202}].          \tag{D}
\]
The block argument uses distinct physical cells, exact ordinary sums and the same Plünnecke--Ruzsa and uneven sumset inputs; no repeated copies of one cell are used.

## 3. The lost density is paid by below-dyadic occupancy

Keep a parity of the cell index, one tail, a common bin of length at most g/4 on that tail, a common gcd and the bit \(x-y+\ell\bmod2\). The number of label bins is now \(O(R)\), **not constant**. There remain at least \(c\rho k/R=c k/\Gamma\) indices. This is where the density loss matters. Distinct starts are separated by \(\Omega(h)\). As before, equal-tail labels must be nonincreasing in start order, or the two-arm reversal saves a positive amount less than g. Put \(z_i=x_i-y_i\), an increasing sequence with spacing \(\Omega(h)\). Since x ranges over I and y over the chosen bin, its total range is \(O(g)\), not merely O(B).

Scan greedily, retaining i only if every later j in this common class obeys
\[
                       z_j-z_i\le C_2h\Gamma(j-i).          \tag{E}
\]
At a violation skip through j−1. The disjoint increments of z charge at most \(O(g/(C_2h\Gamma))=O(k/(C_2\Gamma))\) skipped indices. With sufficiently large fixed C2 a positive fraction of the chosen class remains. Indices in (E) refer to the original common class, not the filtered sequence.

Take n to be the least power of two at least \(\Gamma L^{206}\). Enclose the retained positions in a dyadic interval of length \(\Theta(g)\). At any occupied cell of length 2D with \(D\ge D_{\min}=B^{1-\lambda/2}\), subdivide into n half-open equal subcells. Occupied subcells whose indices differ by n/2−3 supply two positions of difference S with
\[
                     4D/n\le D-S\le8D/n.                   \tag{F}
\]
If absent, the first n/2−3 subcells pair with the next n/2−3; at most n/2+3 children can be occupied. Iterate over all occupied cells while \(D\ge D_{\min}\).

Under \(\Gamma\le C_\Gamma e^{a\sqrt{\ln B}}\), the number r of subdivisions if no hit is at least
\[
 r\ \ge\frac{(\lambda/2)\ln B-\ln R-O(1)}{\ln n}-O(1)
       \ \ge\left(\frac{\lambda}{2a}-o(1)\right)\sqrt{\ln B}.
\]
The final occupied length is therefore at most
\[
 O(g)(1/2+3/n)^r
 \le O(g)\exp\left[-\left(\frac{\lambda\ln2}{2a}-o(1)\right)\sqrt{\ln B}\right]
 =o(g/\Gamma),
\]
since \(a^2=\lambda\ln2/16<\lambda\ln2/2\). Final cells have length at least \(2D_{\min}/n\gg h\): this ratio is at least a positive power \(B^{\lambda/2-o(1)}\). Spacing \(\Omega(h)\) then bounds the number of retained positions by \(o(g/(h\Gamma))=o(k/\Gamma)\), contradiction. Thus (F) occurs. This quantitative density argument, rather than a constant-fraction o(B) argument, is the new step. It does not yield a polynomial gap bound: if \(\Gamma\) is a fixed power of B, n is too large and the number of subdivision levels need not grow.

## 4. Exact closure at the actual labels

Take the two retained positions i,j satisfying (F). By (E) there are
\[
                        t=j-i-1=\Omega(D/(h\Gamma))
\]
intervening cells of the original common class. In particular t≥\(B^{\lambda/2-o(1)}\). Their good-cell spectra are independent and their gcd class is common. The required gain \(D-S-\ell_i-\ell_j\) is even by the chosen bit and lies between 3D/n and 8D/n, since the short-arm price bound \(B^{1-\nu}=o(D/n)\). It fits (D), because
\[
       hL^{204}=o(D/n),\qquad
       D/n=o(th/L^{202}).
\]
The first inequality uses \(h\le B^{1-\lambda}\), D≥\(B^{1-\lambda/2}\), n=B^{o(1)}. The second uses n≥\(\Gamma L^{206}\) and the lower bound for t. Substitute only in the intervening cells. As in the original proof, travel between the actual x tips, along one short arm to its original tail label, along that tail, and back on the other arm. The end sections and all substituted interior sections are physically disjoint; the tail avoids I. If labels repeat, use the single common vertex once. The result is a simple cycle of length exactly D in X, not in an invented quotient or folded graph. Contradiction. This proves (A) and the stated density variant, under the same comparison inputs.

## Consequences and limits

For any fixed C_s the inequality \(g\le\theta+(B-p)/C_s\) eventually holds for every gap (with the natural separate interpretation at C_s=0), where \(\theta=B e^{-a\sqrt{\ln B}}\): if the gap exceeds theta then it must have slack greater than C_s times itself. For a fixed c>0, the last \(\lfloor c\sqrt{\ln B}\rfloor\) gaps have aggregate length at most \(C_s\theta( (1+1/C_s)^{\lfloor c\sqrt{\ln B}\rfloor}-1)\). Choose \(C_s\ge4c/a\). The aggregate is \(O(B e^{-3a\sqrt{\ln B}/4})\); if the spectrum had fewer gaps that aggregate would be B, impossible. Hence arbitrarily fixed multiples of \(\sqrt{\ln B}\) near-top prices lie in a subexponentially small relative window. This is an asymptotic consequence, not a numerical threshold or dyadic-hit theorem.

In a general large-but-sublinear gap, if the slack B−p dwarfs g, total maxima can be much greater than g and the required bounded-ratio good cells need not be numerous. The recursive saturation input cannot be applied merely with a polylogarithmic terminal maximum/distance ratio. The density variant isolates the necessary physical supply: if \(B/g\) and the inverse fraction of bounded-ratio cells together are at most exp(a sqrt(log B)), the same proof works. Otherwise the present argument stops. Even the sharper top-gap estimate does not force membership of a specified dyadic. A spectrum omitting one power can satisfy very small relative gaps. The finite least-order and unrestricted host obstructions are separate.

## Independent finite arithmetic controls

[GapDensityOccupancyControl.js](GapDensityOccupancyControl.js) checks every occupancy pattern for n=8 and n=16, 2,000 irregular slope-scan cases with skipped-index charging, 1,000 dyadic subdivision examples (989 hits, 11 finite misses checked against occupied-volume bound), and the explicit positive exponent margin for four lambda values. [Results](GapDensityOccupancyResults.json). No numerical graph threshold is estimated. The asymptotic proof above is symbolic; these controls concern only the density, slope and interval arithmetic. No unrestricted, finite-cutoff or Lean-certified solution claimed.
