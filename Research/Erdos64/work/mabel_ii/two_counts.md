# Two integer counts at one arbitrary price scale

1 January 2027 UTC. An alternative to [moving lower windows](low_windows.md), allowing the tested price to be negligible even relative to a single true slot maximum. No run or gap test applies to the prices below the chosen cutoff. A single count suffices if the cutoff is selected at a specified location between powers of two.

## 1. Conditional ceiling

Use the ordinary setting strictly below N, a real cycle C of length at least \(cM\) in one rigid opening X, the fixed alternatives and the full stars of [low windows §1](low_windows.md#1-precise-form). In particular fixed choices can include the exact guarded donor alternative. Fix a real irrational \(\rho\) with \(0<\rho<1\), for example \(1/\sqrt2\). At each remaining edge e choose an integer nominal height \(b=b_e\le\max A_e\) above a fixed threshold H. Require
\[
 \begin{split}
    &\min A_e\le\epsilon b,\\
    &|A_e\cap[1,r]|\ge r/2-\epsilon b
              \quad\text{at }r=b,\ \lfloor\rho b\rfloor.                  \tag{1}
 \end{split}
\]
There is a second allowed test with just \(r=b\) in (1), still requiring the cheap price, in which
\[
                   b=\left\lfloor (4/3)\,2^j\right\rfloor                 \tag{2}
\]
for some integer \(j\ge0\). Test (2) can use any other fixed positive nondyadic number in place of \(4/3\). Either test may be used independently per slot. The rounding at (1) for the example ratio can be implemented as \(\lfloor\sqrt{\lfloor b^2/2\rfloor}\rfloor\).

For sufficiently large fixed H and small fixed \(\epsilon>0\), **M is bounded**. Neither the degree nor the logical order of X is restricted. No exterior price qualification is imposed on X itself. One can omit edges supported on \(o(M)\) designated sites in the denial formulation, or a sufficiently small fixed fraction in the finite assertion. In fact it is enough that the maximum number of disjoint accesses from C to endpoints of failed edges be at most a small fixed fraction of the length of C as in [width credit](credit.md#replacing-exceptional-sites-by-a-linkage). These conclusions use the same order and written comparison inputs as the previous ceilings. No computable threshold is claimed.

Suppose otherwise. Pass to a sequence with \(M\to\infty\), \(h=\min b_e\to\infty\) over tested edges F, and tolerances going to zero. We can take a dimensionless parameter \(K\to\infty\) so slowly that \(K^{20}\le h\) and all tolerances in (1) are \(\le K^{-2}\). This K is separate from the enclosing circuit-minimum parameter. The rank normalization and every price level below use **b**, with no cap on the full maximum of a slot. If just the access version is used, apply the initial cut of [width credit §1](credit.md#replacing-exceptional-sites-by-a-linkage) to obtain a domain with at most the mark and missing-site allowances below. Otherwise the initial domain is X with the omitted edges removed and their endpoints marked. The empty-F case contradicts the marked loss argument in §2.

## 2. Systems and linkages

Use the [balanced support construction](balanced_support.md) and [maximizing systems of low windows](low_windows.md#4-the-admissible-systems) with the following parameters. Keep the same small fixed \(\sigma\) depending only on the fixed-edge marked loss coefficient. The initial system may be C of either parity, at true minima, with no cap. On other systems the real support R has m edges, is balanced at a particular fixed physical realization, bridgeless and without isolates. Require
\[
    \text{realized length}\le C_0m,\qquad
         gP\le Km,\qquad |E(R)\cap F|\le C_0 Km/h                         \tag{3}
\]
for rank g and some upper bound \(P\ge h\) on all \(b_e\) in F available in its domain U. Here \(C_0\) is fixed and large, chosen in §6. The domain has at most \(\sigma m\) marks, including the marker ends when present, full stars off the marks and at most \(\sigma m\) missing sites of R. All added edges must be available where prescribed. No physical price at the marker is used.

Maximize m in one instance. Then \(m\gtrsim M\) and \(g=o(m)\). On C only \(O(1+M/h)\) F edges occur by [real clipping](../astra63/clipped_routes.md#1-scope), since their true maxima are at least h. In (3) their count is \(o(m)\) as well. Add the ends of available support F edges to the marks for activation. Apply [low windows §5](low_windows.md#5-a-single-activation-at-all-levels) using levels \(s_e=2^{\lfloor\log_2 b_e\rfloor}\). The identical marked-loss argument gives linear rank to the endpoints of available F. The [nested linkage](nested_linkage.md) yields \(k=\Omega(m)\) private paths Q touching R only at their starts and possible final sites, disjoint start and destination roles, and at most \(z\le k/100\) exterior labels. They are disjoint except at common ends. No R edge occurs. Each path contains F, and at its own highest level s lies wholly in an available domain \(U(s)\) with no F height at least \(2s\), \(O(m)\) marks and full stars elsewhere. These domains are nested.

Use the following notation on a path Q. Its logical length is q. At cheap edges or units use minimum only, at most J, and at every other fixed edge choose its exact interval of upper end u with excess at least \(a u\), a fixed \(a>0\). This includes the guarded exact choice. Put
\[
       B=\sum_{e\in Q\cap F} b_e,\qquad
       V=\sum_{\text{fixed expensive on }Q} u_e,\qquad
       s\le\max_{Q\cap F} b_e<2s .
\]
Thus \(B\ge s\ge h/2\), in fact \(B\ge h\). When varying F on Q take its indicated prefixes, including the true minimum. Fix all other terms at their chosen low endpoints.

## 3. Short paths and their actual price sets

The best consecutive interval excess of each entire arm satisfies
\[
                       E(Q)\ge aV-Jq-B/K^2.                                \tag{4}
\]
Discard the paths with \(E(Q)>B/K\), at cost at most \(z+o(m)\). To check the disconnected case, contract the old connected components and keep the exterior labels as vertices, with the positive paths as edges. At most \(g+z\) of these edges are bridges since every old component has positive rank. Every other positive path is cyclic together with the old support and positive paths, also for loops and parallel pairs after contraction. A uniform even subset of this union charges half of each cyclic interval excess against at most the old realized length, by decomposing into real simple cycles. The number of cyclic charges above \(h/K\) is \(O(Km/h)=o(m)\). This uses actual intervals, including the known physical choices on all other terms on each arm. For the remaining paths
\[
                         V=O(q+B/K).                                        \tag{5}
\]

Fix \(A_0=10^6\). We will show we can keep at least \(k/2\) paths with
\[
                              q\ge A_0 B/K.                                 \tag{6}
\]
On a contrary linear list violating (6), freeze the fixed edges as specified. By (5) their total cost v is \(O(B/K)\). The genuine menu
\[
                  Y=v+\sum_{e\in Q\cap F}(A_e\cap[1,b_e])
\]
has minimum \(O(B/K)\), nominal height \(b'=B+v\), and cardinality at least \(b'/2-O(B/K)\), by adding cardinalities minus one and using \(|Q\cap F|\le B/h\). Its actual maximum is between \(B/3\) and \(2B\) for large K. If it contains both parities it has difference gcd one, since no residue modulo three or higher has this density. Otherwise it misses only \(O(B/K)\) integers of its parity through \(b'\).

If \(B/s\to\infty\) we have a progression in Y of difference one or two, with endpoints \(o(B)\) and at least \(B/3\), uniformly. Each summand has diameter at least \(b_e/3\), linear excess cardinality and difference gcd one or two for the same reason. Its maximum need not be \(b_e-o(b_e)\). Use [uneven interpolation](../astra63/uneven_sumsets.md#an-uneven-sumset-test) on the gcd-one terms or on the gcd-two terms after division, whichever accounts for at least half of the total diameter. This gives endpoint losses \(O(s)=o(B)\). All other terms can be added by overlap on the correct grid. In the step-two case the first gcd-one term, if present, supplies opposite parities, losing at most \(O(s)\) to obtain unit spacing. Equivalently stop at the first long progression and fix every other term at minimum, using \(B/8\) instead of \(B/3\) for a weaker upper guarantee. This is genuine independent addition, so we can use the upper bound \(2B\) throughout. With the full addition the summed maxima are at least \(B/2-o(B)\).

## 4. Counting the short lists below and above the rail length

In a capped system put \(W=\lfloor P/K\rfloor\), so \(g=O(m/W)\) and \(W\to\infty\). In the initial system use \(W=M\).

For \(B=O(W)\), the single-parity case above costs at most \(z+o(m)\) by [one parity](one_parity.md), including its initial-cycle clause, since the nominal endpoints through \(b'\) are approached to \(o(B)\). The two-parity case costs at most \(z+o(m)\) as well. Here are the exact inputs for this latter statement.

* Use [rail systems §§1–4](rail_system.md#1-a-physical-statement) with price parameter the actual maximum of Y, \(p'\asymp B\). In the one-label and ordered tests use the count (1) **for the whole path at \(b'\)**, by [count fan §3](count_fan.md#3-one-count-at-each-independent-radius). Use its ordered-label version if a stem is reserved, at the stem's minimum, \(o(p')\), choosing a mate of smallest B at each label. At the common label omit both stem copies. No estimate on translated interior windows is necessary.
* The differences from [the one-count verification](one_count.md#3-at-or-below-the-average-rail-length) are that the height is nominal and a unit pair need not occur. All non-reflection arguments use actual maximum, minimum \(o(p')\), linear cardinality and gcd one. The [gcd replacement](two_parities.md#2-two-changes-to-the-smoothing-proof) covers the frequency, local interval, signed-star and interpolation tests. For the comparable-span contraction use [the small-minimum proof](chords.md#3-summing-all-distances-without-losing-a-logarithm) with the local count from [two rails](two_rails.md) by subdivision. The parent is used at its minimum, so **no mesh condition** is needed. For smaller prices relative to span use the same [private interval and price sweep](shortcuts.md#3-ensuring-an-interval-near-a-long-shortcut) with gcd one. The sums of disjoint replacements, inversion cycle and bin projection are paid by interpolation on the actual maxima as there. The premises to which the single-prefix test is applied involve \(b'=O(p')\), including on the shorter subintervals in that proof. There is a single omitted mate per external label.

Initially \(B/M\to\infty\) costs at most \(2z+o(m)\) by [low windows §3](low_windows.md#3-sparse-short-paths-using-their-own-assigned-costs), since true maxima sum to at least B. In a capped system with \(B/W\to\infty\), if \(B/s\to\infty\), apply [the long-progression case of one parity](one_parity.md#1-physical-lemma) at parameter W, at cost \(z+o(m)\). Take either complete parity when the step is one. The upper guarantee dominates W and the lower endpoint is negligible. The remaining case has
\[
                          B\asymp s,\qquad s/W\to\infty .                     \tag{7}
\]
Here too the one-parity sublist costs \(z+o(m)\). Indeed on the arms through their indicated heights \(b'\asymp s\), the error \(O(B/K)\) is \(o(s)\). Use [the signed bin argument](one_parity.md#3-a-signed-bin-count-with-parallel-links) with the actual bins of diameter at most W in the realized support, cutting at all junctions. Reserve a mate of least B there for each exterior label. Its single parity is almost full to the same relative precision. If it is much smaller, its absolute loss is still \(o(s)\). A simple projected cycle of zero bit sum, including a parallel pair, would give a dyadic because \(W=o(s)\). Thus inter-bin links cost \(O(m/W)\) per band. For intra-bin spans the parity of an actual substitution relative to its old span can be either bit. Use the count in the next paragraph to handle all intra-bin spans, avoiding any need to pay a single cost s by the length of one sampled cycle.

For intra-bin spans in this single-parity type, when a bin contains at least four disjoint closed spans of the band, choose two with equal parity change relative to the old spans. Each substitution includes any needed reserved stem joining to the anchor. Only distinct anchors are used. The resulting chains have the original endpoint parity and are cyclic. Simultaneously install the selected substitutions in all such bins on their degree-two portions. Take a uniform even subset and decompose. Whenever a changed chain occurs the two substitutions belong to the same simple cycle by degree two. The cycle is even. Use the almost full progression calculation on those two, then add all other such substitutions by overlap, paying the other rail lengths. Thus the number of bins with at least four disjoint spans is \(O(m/s)\) by expectation. All their starts cost \(O(mW/s)\) at that band. Other bins have spans stabbed by at most three vertices, and can be treated by the inter-bin bit proof after cutting there into disjoint subintervals and singleton stabbing sites. This pays all those starts by \(O(m/W)\) per band. Summation costs \(o(m)\), as there are \(O(\log(2K))\) high bands, \(W\ge P/(2K)\), \(K^{20}\le P\) and the sum of \(W/s\) from any diverging ratio tends to zero. This proves the single-parity assertion in (7).

## 5. High two-parity arms and the reason for the two counts

Use (7) on the two-parity list. Reserve a smallest-B mate among the list at every external label, at cost at most z. Its minimum is \(O(s/K)\) for every route using it. At tied labels omit the two traversals of this segment. Use the bins of [one count §§4–5](one_count.md#4-a-summable-local-estimate-above-w). We verify the two bounds used there.

First, a real simple cycle using j whole indicated arms in band s, with its other physical length l at any fixed choices, satisfies
\[
                      \beta s j\le l\qquad (j\ge j_0)                       \tag{8}
\]
for fixed \(\beta>0,j_0\). Indeed these Y's have actual maxima comparable to s, minimum \(O(s/K)\), linear counts and gcd one. Interpolate with endpoint loss \(O(s)\) independent of j. A failure of (8) for sufficiently small \(\beta\) and large \(j_0\) gives positive interval excess on this actual cycle. Stems at minimum charge \(O(js/K)\), and so can be absorbed. This proves the bounded-traversal test in a pair of W-bins, since the disjoint turns cost at most \(2W\) there. It bounds the circumference of a simple projection on bins, because each turn there costs at most W. And in the disjoint replacement count of [one count §5](one_count.md#5-paying-all-high-bands-on-the-same-support) it pays \(O(m/s)\) bins with at least \(j_0\) disjoint spans. In this last calculation the **physical** length of all unchanged portions is at most \(C_0m\), so (8) can replace the logical length bound in the expectation. No comparison with the nominal p of another price band is involved.

Second, consider a single-label or ordered list between any two of the short intervals. Use x positions on the first interval or the sum of the first and oriented second coordinates. The position span is at most \(2W\). At different labels the nominal height is \(B+O(s/K)\) after adding the last segment at minimum. It has count of half up to \(O(s/K)\). At a tied label use the unshifted nominal height and count. Thus [the quantitative count (3)](count_fan.md#2-ordered-lists-with-tied-labels) bounds the load by
\[
            O\left((s/K+(1+K)^2\log^4(2P))\log^5(2+P/s)\right).
\]
For \(s<P/A\) the sum over bands divided by W is \(O((1+\log A)^5/A)+o(1)\), exactly as in [one count §4](one_count.md#4-a-summable-local-estimate-above-w).

For \(s\ge P/A\) at each fixed A we need a little-oh estimate at the **shorter** scale W. Suppose a list has \(\Omega(W)\) starts. At each arm choose f with \(b_f\in[s,2s)\) and restrict to one of the two tests (1) or (2) on f at linear cost. Fix f at minimum, leaving the other F choices unchanged. This gives the first menu of [the dyadic support test](dyadic_support.md#4-two-ways-of-contradicting-the-conclusion) at nominal height \(B-b_f+O(s/K)\). Use the full tested choice on f to give another at \(B+O(s/K)\). In (1) also give f its smaller prefix to get the intermediate height. The errors in all the half counts are \(O(s/K)\) by the same addition as in §3. These heights are measured at fixed low costs of the fixed terms, including any applicable stem. At one label the tests are unshifted. Now take the power s for the scale in that theorem and \(n=2W\). We have \(s/K=O(W)\), \(W=o(s)\), \(\log^4(2s)=o(W)\). In (1) two nonzero differences of limiting normalized heights would have irrational ratio. In (2) their nonzero difference would be a power-of-two multiple of \(4/3\). Both contradict [dyadic support](dyadic_support.md#1-a-simultaneous-conclusion). The first height is allowed to be negligible. This requires no early run estimate on f.

Hence the per-pair charges sum to \(o(W)\) by first holding A fixed and then increasing it. Apply the [guard and inversion ordering](one_count.md#4-a-summable-local-estimate-above-w) with (8), then the simple projection and stabbing calculation just verified. The two-parity arms in (7) cost \(z+o(m)\).

The constants in (7) can be fixed on any contrary linear list by first splitting into bounded ratio or uniformly diverging ratio. For clarity, if at least \(k/2\) paths remained short or were lost to positive excess, at least \(k/2-z-o(m)\) would remain short after the positive charge. Split by \(B/W\), then in the bounded case by parity or in the unbounded case by \(B/s\), then by parity. Keeping at least a third at each split is sufficient. After three such splits the kept list has at least \((k/2-z-o(m))/27\) paths, exceeding \(z+o(m)\) by a fixed linear margin. Such splits follow by taking limits of the ratios on the compactified half-line and trimming at an appropriate fixed constant, or thinning to uniform divergence. For the initial supermacroscopic test only the first split is needed. This proves (6) for the required number of paths.

## 6. The same allowance after growth

Among the paths satisfying (5) and (6) reserve at each used exterior label one of least s. On the remainder some level s contains \(d\ge m/\sqrt{s}\) paths by dyadic summation. These and all required mates lie in \(U(s)\). Every new path has at least \(A_0s/K\) edges if its own level is s. For all selected paths and mates,
\[
             B\le Kq/A_0,\qquad V\le C_1 q,\qquad
           \text{cost at the indicated minima}\le C_2 q                  \tag{9}
\]
by (4)–(6), with fixed coefficients. Also the number of F edges on each is at most \(Kq/(A_0h)\). In a capped system \(s\le P\le Km\). Initially each arm, with a mate when necessary, is on a real logical cycle with C portions, so \(A_0s/K\le M\) and \(s=O(Km)\) too. As \(K^{20}\le2s\), in both cases \(d\to\infty,\ g=o(d)\).

Apply [balanced selection](balanced_support.md#1-selection) with these minima. It retains at least \(c_1d,\ c_1=1/2000\), of the d paths, always as whole traversals. The exceptional parity payment of \(O(M)\) on the initial system uses the true unit pair on an F slot by the clipping argument there, even if that pair is unavailable on its tested prefix. The new support has
\[
       m'\ge c_1d A_0s/K,\quad m'/m\to\infty,\quad
       g'\le3d,\qquad g'(2s)/m'\le 6K/(c_1 A_0)<K.
\]
By (9) its realized length is at most \(C_2m'+o(m')\) since the old support can be paid in full. The new F count is at most \(Km'/(A_0h)\) plus the old count in (3), negligible relative to \(Km'/h\). Initially the old count is \(O(1+M/h)\), also negligible since \(h\le2s=O(Km)\). Take \(C_0\) in advance larger than \(2+C_2\) and the initial minimum bound. The \(O(m)\) marks in \(U(s)\) and all old sites omitted there cost \(o(m')\). Thus (3) and every other condition hold at cap \(2s\), a contradiction to maximality.

This proves the conditional M ceiling. The arithmetic and rank estimates concern actual paths and one physical circuit per prohibited equality. The conclusion does not require an exact integer intersection in odd windows. It still needs a fixed cheap threshold, the stated small price, and the prefix counts on the remaining tested edges. It gives no bound for an independent finite first failure.
