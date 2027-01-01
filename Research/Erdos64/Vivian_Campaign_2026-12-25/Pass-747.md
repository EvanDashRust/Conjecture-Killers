# Pass 747 — degree-free recursive separator peeling and separated radial banks

1 January 2027 UTC. **OPEN.** This pass turns the forced weak cuts of [Pass 746](Pass-746.md) into a recursive separator structure. The important technical point is that a bad small side is not discarded without accounting: if its marked boundary density is excessive, it must absorb enough of the old marked labels to pay for the new separator. The active remainder retains its original low-mark-density hypothesis even after arbitrarily many such failed cuts. This avoids an accumulation proportional to the number of cut attempts, including very unbalanced cuts.

The theorem is conditional on Pass 746 and its earlier written weighted-expander and radius inputs. It gives arbitrarily deep **fixed-depth physical branching into separated radial banks**, while controlling the retained private volume. The parameters are unevaluated and depend on the prescribed depth and radius; this is not a uniform fixed-block exponential-growth claim.

## 1. Setup, guard, and absolute cut licence

Let G be an actual dyadic-free graph of order at most N, the one-defect minimum. For a region W⊂V(G), require either |W|<N or that W itself is the actual order- and edge-minimized one-defect minimum at equality. As usual W also denotes its induced graph. A marked region (W,Z) means Z⊂W contains all sites of W with G-degree below three and every site of W with a G neighbor outside W. Extra marks are allowed. Its private interior is I=W\Z: every site of I has its full G-star in W and degree at least three there. We use vertex boundary throughout, without assuming small edge incidence mass at marked labels.

For each fixed 0<α≤1, Pass 746 gives a noneffective constant c(α)>0 and an order threshold L(α) such that in every eligible large W with vertex expansion at least α up to half its order, at least c(α)|W| of its sites have W-degree below three. For example one can use the positive bound 1/(2C'_{ceil(4/α)+1}) there. Consequently if |Z|<c(α)|W| and |W|≥L(α), there is an actual set A⊂W with
$$
             0<a=|A|\le |W|/2,\qquad
                  Y=N_W(A)\setminus A,\quad y=|Y|<\alpha a.           \tag{1}
$$
This assertion uses the known order guard; every proper child remains below N. No assertion that the cut is balanced is needed. A disconnected W is also allowed, and in that case a cut with y=0 may occur.

## 2. Split with a fixed loss budget, regardless of unbalanced failed cuts

**Lemma (controlled split).** Given a desired child mark fraction η∈(0,1/4], desired minimum child order M≥2, and private loss fraction λ∈(0,1/4], there exist δ>0 and M_0 such that every eligible marked W with |W|≥M_0, |Z|≤δ|W| can be split into two actual marked children (W_1,Z_1),(W_2,Z_2), each of order at least M and with |Z_i|≤η|W_i|. Their private interiors are disjoint nonadjacent subsets of the original private interior, and together retain at least (1−λ)|I| vertices.

All constants can be chosen in the following order, avoiding a circular assumption about c(α). Set
$$
 \eta_*=\min\{\eta,1/(2M)\},\quad
 0<\alpha\le\min\{\eta_*/8,\,1/(2M),\,\lambda/8\},\quad
 c_*=\eta_*-2\alpha>0.
$$
Choose
$$
 0<\delta\le\min\{c(\alpha)/2,\,\eta_*/8,\,1/4,\,\lambda c_*/8\},
 \qquad M_0\ge\max\{2L(\alpha),4M\}.                         \tag{2}
$$
If necessary enlarge thresholds to integers and make the strict expansion licence explicit by decreasing δ. In particular, α is selected using the *next-level* mark budget, and δ only afterwards. We do not require α<c(α), or any quantitative lower estimate on c(α).

Maintain an active marked region (V,T), initially (W,Z). If its order is v and marked count m, we maintain m≤δv. Obtain a cut A,Y in V by (1). Write m_A=|T∩A|. The tentative two children are
$$
      V_1=A\cup Y,\quad T_1=(T\cap A)\cup Y,\qquad
      V_2=V\setminus A,\quad T_2=(T\setminus A)\cup Y.          \tag{3}
$$
These are actual induced regions. Vertices in A outside the inherited marks keep all their V-neighbors in V_1; vertices in V_2 outside Y and the inherited marks keep all their V-neighbors in V_2. Thus both mark sets still contain all exposed and low-degree sites in their respective regions relative to the original G. Their private interiors are disjoint and no edge joins them, from the definition of Y. These facts hold regardless of how many neighbors a single marked label has.

The larger remainder's density is always good:
$$
       |T_2|/(v-a)\le (m+y)/(v-a)\le 2\delta+\alpha
                                    \le 3\eta_*/8.           \tag{4}
$$
If the smaller child's density is at most η_*, accept both children. Check minimum order: if y≥1, (1) and α≤1/(2M) give a>2M. If y=0 and a<M, the set A, a nonempty union of entire V-components, must contain an inherited mark. Otherwise all its sites have full G-stars in A and degrees at least three, and its order a≤v/2<N gives a strictly smaller witness. A marked site forces density at least 1/a>η_*, so such a small zero-boundary side could not have been accepted. Therefore an accepted smaller side has order ≥M; the larger remainder has order ≥v/2≥M by the active-size estimate below.

If the smaller child is bad, i.e.
$$
                      m_A+y>\eta_*(a+y),
$$
**peel A only**, keep the actual labels Y, and restart in (V_2,T_2), not in a graph of virtual substituted edges. This bad side contains sufficiently many old marks:
$$
 \begin{split}
       m_A &>\eta_*a-(1-\eta_*)y\ge(\eta_*-\alpha)a,\\
       |T_2|&\le m-m_A+y<m-(\eta_*-2\alpha)a=m-c_* a.
 \end{split}                                                 \tag{5}
$$
As δ≤c_*, this implies |T_2|≤δ(v−a). The cut licence remains valid. This is the key drain: even if the new outside labels have arbitrary large degree, the old bad side pays for them by its actual removed marked sites. No incidence count occurs in (5).

After any number of bad peels, their total deleted order P_bad satisfies
$$
                  c_*|P_{\rm bad}|
                              \le |Z|\le\delta |W|,\qquad
                  |P_{\rm bad}|\le(\lambda/8)|W|.             \tag{6}
$$
In particular the active volume is always at least half the initial volume, remains above L(α), and keeps m≤δv. The process is finite: every bad peel strictly reduces the nonnegative integer marked count, because c_*a>0. It cannot terminate without a good cut since (1) still applies at every active region. This proves existence of an accepted pair, not just an argument conditional on eventually encountering a convenient separator.

To account for private volume, the sum of all separator sizes in the bad peels is at most α|P_bad|. The final separator size is at most α|W|/2. The only original private sites not retained in the two private children are in a peeled set or a newly marked separator. Therefore
$$
 \begin{split}
 |I|-|W_1\setminus Z_1|-|W_2\setminus Z_2|
 &\le |P_{\rm bad}|+\alpha |P_{\rm bad}|+\alpha |W|/2\\
 &\le (\lambda/8+\alpha)|W|
 \le(\lambda/4)|W|\le\lambda |I|.
 \end{split}                                                 \tag{7}
$$
Here (6) bounds |P_bad|≤|W|/2, and |I|≥(1−δ)|W|≥3|W|/4. A cut label can remain shared between the children, but if shared it is marked in both. All repeated occurrences are actual labels, never copies used in physical paths.

## 3. A binary tree of private full-star regions

Fix a positive integer depth d, target leaf order M, final mark ratio η∈(0,1/4], and total lost-private fraction ε∈(0,1/4]. Set λ=ε/d. Choose the order thresholds and marker thresholds backwards: prescribe the leaf values M_d=M, δ_d=η. At stage j=d−1,...,0 apply the lemma with η=δ_{j+1}, M=M_{j+1}, loss λ, obtaining δ_j,M_j. We may decrease each δ_j and enlarge each M_j without harm.

For a sufficiently large initial W with |W|≥M_0 and |Z|≤δ_0|W|, apply the lemma to every region at level j, using that level's parameters. Every child has the marker and size requirements for the next split. There are exactly 2^d final marked regions \((W_i,Z_i)\), each with |W_i|≥M and |Z_i|≤η|W_i|. Their unmarked interiors I_i stay full-star relative to G and are pairwise disjoint and nonadjacent: at a first divergent split the two private children had no edge between them, and future private interiors only shrink inside those sets. Their total private volume satisfies
$$
                    \boxed{\quad
          \sum_{i=1}^{2^d}|I_i|\ge(1-\lambda)^d|I|
                                \ge(1-\epsilon)|I|.\quad}     \tag{8}
$$
This is meaningful even when the vertex cut chosen by (1) is very unbalanced. The depth d is arbitrary but **fixed before declaring the initial order threshold**. We did not prove that all leaf orders are comparable or bounded above. Nor did we sum the same marked-site charge over an unbounded number of balanced levels. Formula (7) handles repeated failed cuts within each level; formula (8) handles finitely many successful levels by a predetermined loss budget.

In a hypothetical sufficiently large actual minimum H, take W=H and mark its possible single original defect. The root density automatically falls below every fixed δ_0 once H is large enough. The theorem also applies to a large slow-ball region B_{r+1}(v) if its outer sphere and original low site form a sufficiently small prescribed boundary fraction, since all vertices at distance ≤r have full ambient stars in the enlarged ball. Its order still needs the comparison guard; in an ordinary minimum of order above N this is not automatic.

## 4. Separated physical far banks using radius_N

Choose any fixed integer r≥1, and let C'_r be the fixed-radius constant from [radius_N](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/radius_N.md#theorem), as in Pass 746 (increase it to handle N≤k_r). In the binary decomposition specify η≤min(1/4,1/(2C'_r)). In each leaf define
$$
                  F_i=\{v\in W_i:\operatorname{dist}_{W_i}(v,Z_i)>r\}.
$$
Put boundary S=Z_i∪F_i and interior W_i\S. The interior has W_i-degree at least three and is within distance r of S, by definition of F_i. If N>k_r the finite tests are licensed by the true minimum; otherwise the order bound follows using the enlarged C'_r and S nonempty. Thus
$$
                |W_i|\le C'_r(|Z_i|+|F_i|),\qquad
                     |F_i|\ge |W_i|/(2C'_r)\ge M/(2C'_r).     \tag{9}
$$
These are actual far regions, not logical slots. For any v∈F_i the entire G-ball of radius r about v lies in I_i. Indeed a path starting in I_i cannot leave W_i without first reaching a marked site, since the interior has all its actual neighbors in W_i, and no path of length at most r inside W_i from v reaches Z_i.

Consequently every pair v∈F_i,w∈F_j for i≠j has true ambient distance at least 2r+2 (infinite is allowed in a disconnected ambient graph). Otherwise the two radius-r balls would intersect or there would be an edge between them on a shortest path. This would contradict the disjoint nonadjacent private interiors. In particular, a positive fraction of the parent private mass resides in these pairwise separated banks:
$$
             \boxed{\quad\sum_i|F_i|\ge
                  \frac{(1-\epsilon)|I|}{2C'_r},\qquad
                  d_G(F_i,F_j)\ge2r+2\ (i\ne j).\quad}        \tag{10}
$$
This is stronger than choosing just one clean root outside a small marked set. It supplies many distinct full-star regions whose real radius-r balls cannot reuse a common set of interior vertices. The separator tree identifies which actual labels can be used for remote returns between their interiors. The result is independent of the boundary labels' degree magnitudes.

For a near-closed actual ball with a sufficiently thin boundary, (8)–(10) impose a structural radial alternative: it must permit this branching separation, not merely create one giant region of arbitrary expansion. They do not by themselves prove any effective n≥F(R) beyond earlier radius results. In particular r and d cannot be increased with R without tracking the unevaluated thresholds M_j, c(α_j), and C'_r. This is an important limitation rather than an implicit assertion of exponential volume growth.

## 5. Controls and next task

The deterministic [checker](check_pass_747.js) and [receipt](check_pass_747.txt) exercise 12,000 synthetic cut bills, 1,200 bad-cut drainage sequences and exact private-loss inequalities, 23,139 full-star inheritance checks in actual synthetic cut hierarchies, 13,228 pairs of disjoint/nonadjacent interiors, 18,487 actual contained r-balls, and 104,279 far-pair checks. These controls verify the new finite accounting and metric deductions, not the deep conditional expander conclusion.

Next we need to use the retained separator geometry in the physical cycle-length assembly. In particular, arbitrary-depth separated banks can still share high boundary labels: the exposure accounting proves privacy of open interiors, not disjointness of outside return paths. The exact label sets may be used to charge multi-bank shared returns without counting the same label or path repeatedly. A separate practical target remains improving the known polynomial radial envelope by a quantified version of this separation or by a stronger two-ended price charge. The unrestricted Erdős #64, absolute ceiling and radius-six residual case remain open.