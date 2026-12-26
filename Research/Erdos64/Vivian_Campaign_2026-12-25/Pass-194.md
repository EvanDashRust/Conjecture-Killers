# Pass 194 — exterior-rank constraints on high sites at a three-edge bipartizing cut

December 26, 2026 UTC. Erdős #64 remains open. This pass strengthens the parity restrictions at the **two-defect auxiliary minimum M**, using the principal incidence-packing equality ([61f0cc3](https://github.com/EvanDashRust/Conjecture-Killers/blob/61f0cc3dc01fd41b69076c52648a1cc84c64a63d/Research/Erdos64/work/astra63/incidence_packing.md)) and [Pass 193](Pass-193.md). In particular it excludes **all high-degree sites on only one side** of a maximum cut with three monochromatic edges at M. This is a different minimum from the actual one-defect minimum N. Nothing here proves that an actual graph attaining M or N has such a cut.

The principal [FiniteHandoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/e9c8a810e82907682c121c623170307b498304b1/Research/Erdos64/work/astra63/FiniteHandoff.md) now reports circumference ≥38 at the one-defect minimum (no order restriction), ordinary terminal maximum ≥23, auxiliary M≥24 and subcubic M3≥30, as well as a finite exclusion of four-deletion subcubic cuts at M3. We adjust the priority to arbitrary-degree cut equality; the resumable b20/b21 searches are retained as independent controls, not as advances over those newly reported general bounds. The principal larger searches have not all been independently executed here.

## 1. Setup and exact exterior representation of quota assignments

At a finite M choose an edge-minimal graph G, maximum cut U,V, b=3 monochromatic edges. Use the equality deductions of Pass 193:

* M has exactly two nonadjacent bivalents, high vertices independent, crossing degrees at least two. All high vertices have no monochromatic edge; their neighbors are crossing-degree-three cubic sites, and two distinct high vertices on the same side have no common neighbor.
* Write u,v for the part sizes, \(\delta=v-u\), \(d_U,d_V\) for crossing deficits below three. Then \(d_U=4-2\delta,\ d_V=4+2\delta,\ |\delta|\le2\), using M≥24 established by the independent order-bounded search of Pass 193. The same argument gives each part at least 11 sites at M≥24 (smaller size \((M-|\delta|)/2\ge11\)).
* Trim V rows to at most three incidences. For any two free columns F⊂U with no common row after this trim, there is an **odd** number of row assignments selecting one incident column per row, with quota \(d_i-2\) at every nonfree column and \(d_i\) at a free column (here \(d_i\) denotes its retained crossing degree). This follows from the principal top-coefficient equality and the independent proof in Pass 193. All retained column degrees are at least two.
* Any five columns contain a freeable pair in the trimmed square-/octagon-free graph (common-neighbor clique at most four). Every non-high untrimmed row has a clean neighbor, meaning a column of crossing degree at least three not adjacent to any high row, by the Hall argument of Pass 193.

We use the squarefree commutative exterior algebra over \(\mathbb F_2\), with \(x_i^2=0\) for each row coordinate. For a column with allowed row set A and quota q, its factor is \(\sum_{S\subset A,\ |S|=q}\prod_{i\in S}x_i\). The coefficient of the product of all row variables in the product of these column factors is the parity of exactly the assignments meeting every row and column quota. Every term uses disjoint row variable sets because squares vanish; every admissible assignment supplies exactly one term. Degree-two nonfree columns have factor 1; quota-one columns have a linear factor. This is a finite binary polynomial calculation, not an assumption that the assignment is unique or that a determinant with duplicate columns counts quotas correctly.

## 2. A rank bound at a high row using any two free columns outside its neighbors

Fix a high row h with crossing degree \(d\ge4\). Let W be its d distinct neighboring columns. They are cubic and adjacent to no other high row. Each has two other row neighbors, and these 2d rows are all distinct by square exclusion (if two W columns shared another row, they and h would form a square). Thus
\[
       2d\le v-1,\qquad |U-W|\ge u-\lfloor(v-1)/2\rfloor
                          \ge\lfloor u/2\rfloor\ge5.
\]
Fix the trims at all other high rows. Choose **any** freeable pair F outside W; existence follows from the clique lemma. It remains freeable no matter how h is trimmed, since neither free site is adjacent to h.

Remove the free columns and all their incident rows, which are forced to choose the appropriate free column. These two sets of incident rows are disjoint. Remove row h for the moment as well. Every ordinary nonfree column outside W has a fixed retained quota zero or one. Every high nonfree column f outside W, of degree e, has quota e−2. It is not adjacent to a high row (high sites independent), so its original e crossing neighbors are unaffected by row trimming. Removing free rows can remove at most two of its neighbors, at most one per free column by square exclusion.

Call a nonfree high column **untouched** if it has no common row with either member of F; otherwise call it touched. Let
\[
        Q(F)=\sum_{\substack{f\ {\rm high\ column}\\
                      f\notin N[F]}}(\deg f-2),
\]
where \(N[F]\) is the closed neighborhood of the free pair in the column common-neighbor graph of the fixed trim (free columns themselves excluded too). Thus Q sums quotas of untreated high nonfree columns, not all high degrees.

A touched high column contributes a **decomposable** factor, a product of linear factors in the exterior algebra. If two of its e neighbor rows were removed, it has exactly e−2 available rows and must choose all. If one was removed, it has r=e−1 rows \(x_1,\ldots,x_r\), and its degree r−1 elementary factor equals
\[
            (x_1+x_r)(x_2+x_r)\cdots(x_{r-1}+x_r).
\]
Indeed terms with two copies of \(x_r\) vanish, and the remaining terms are exactly the r choices of omitted row. Every free high column is already removed completely.

Let \(L_1,\ldots,L_t\) be the fixed linear factors, consisting of ordinary quota-one columns and these decompositions of the touched high columns. The product P of all fixed factors also includes the untouched high-column factors. Let \(v_i\) for \(i\in W\) denote the linear form of its remaining outside-row incidences (all W columns originally cubic; some such row incidences may be removed by the free assignments). Let w_ij be the coefficient of the product of all remaining outside-row variables in \(P v_i v_j\). These are precisely the outside assignment parities of Pass 193: choose one outside row each for i,j and zero for all other W columns. Equality for each possible triple retained at h gives
\[
                         w_{ij}+w_{ik}+w_{jk}=1
\]
for all distinct i,j,k, as row h supplies one of the three columns' quotas. Thus some w_ij is nonzero and all fixed linear factors are linearly independent: if dependent, their exterior product vanishes (a repeated linear factor squares to zero). Further, addition of any span combination of the fixed linear factors to a W vector leaves every bilinear value unchanged.

Quotient the row-vector space by the span of the t fixed linear factors. Its remaining dimension is exactly
\[
                           D=2+Q(F).
\]
Indeed after removing h and the free rows, the remaining row count equals the sum of quotas of the fixed columns plus the two W choices. All touched high quotas have been expressed by the same number of linear factors. The w_ij are the values of an alternating bilinear form on this quotient, since \(v_i^2=0\). Therefore the binary matrix \(A\) with diagonal zero and entries w_ij has rank at most D.

By the triangle equations of Pass 193, \(w_{ij}=1+x_i+x_j\) for i≠j with bit labels x. Over \(\mathbb F_2\), for the whole d by d matrix,
\[
                  A=I+\mathbf1\mathbf1^T+x\mathbf1^T+\mathbf1x^T.
\]
The nonidentity part has image contained in the span of \(\mathbf1,x\), hence rank at most two. Thus rank A≥d−2. We obtain the new degree constraint
\[
                  \boxed{\quad d(h)\le 4+Q(F) .\quad}             \tag{1}
\]
It holds for **every** valid free pair outside the high row's contacts and every other trim. It can be optimized by picking a free pair that dominates many high columns in the common-neighbor graph (free columns themselves or any high columns with a shared row).

If \(Q(F)=0\), the high row has degree exactly four. In the dimension-two quotient its four W vectors must be distinct: if two were equal, their determinant/alternating value would be zero and their two values against a third vector equal, contradicting the triangle equation. Thus the four W quotient vectors are exactly all of \(\mathbb F_2^2\), including zero. This is a strong additional restriction; it does not say the original row labels of the earlier incidence quotient contain a zero label (these are different quotients and vectors).

### Immediate domination consequences

If the opposite side has no high columns, all high rows have degree four. The same holds if it has exactly two highs, by freeing both (their neighbor sets are disjoint and neither touches W). If there is exactly one high column f, choose a free pair outside W as follows. If f has a column in that exterior set disjoint in row-neighborhood from it, free those two, removing f entirely. Otherwise f is adjacent to every other column outside W; any freeable pair in the exterior (exists by the clique bound and size at least five) touches f, so its factor decomposes. In either case Q=0. Therefore:

**If either side has at most two high sites, every high site of the opposite side has degree exactly four.**

More generally choose the two largest high columns as the free pair when there are at least two. They are outside W and have disjoint neighbors. Then (1) says
\[
        d(h)\le 4+\sum_{f\ {\rm high\ opposite},\ {\rm except\ two\ largest}}
                          (\deg f-2).
\]
Other dominated high sites need not be paid either; the displayed bound is conservative.

## 3. A multigroup product constraint

Let \(\mathcal S\) be a set of k distinct high rows, with their disjoint neighbor column groups \(W_h\) (disjoint by the previous incidence equality restrictions). Choose any freeable pair F outside the union of those groups. Fix all trims at high rows outside \(\mathcal S\). Remove rows in \(\mathcal S\) as well as the free rows, and make the same fixed-factor quotient as above. A high column is not adjacent to *any* high row, so it is unaffected by the removal of \(\mathcal S\); it is touched only by the free pair. All other fixed positive quotas are handled exactly as in Section 2. The remaining dimension is now
\[
                           D=2k+Q(F).
\]
Every selected high row supplies one of its three retained cubic neighbors, leaving a pair of outside choices from its own group. The groups are disjoint. For every choice of a triple \(\{a,b,c\}\subset W_h\) at each h, the sum of outside assignment parities is the coefficient of the full exterior monomial in the fixed factor product times the product over groups of
\[
        v_av_b+v_av_c+v_bv_c=(v_a+v_c)(v_b+v_c).
\]
By the odd-assignment equality this coefficient is always one. In particular, the \(2k\) quotient difference vectors from the chosen triples are linearly independent: if linearly dependent, their exterior product vanishes, contradicting the coefficient. As before all fixed linear factors must be independent, since otherwise all coefficients are zero.

Consider the map choosing one neighbor label from each group and adding its quotient vector:
\[
      (i_h:h\in\mathcal S)\ \longmapsto\
                       \sum_{h\in\mathcal S}v_{i_h}.
\]
It is **injective**, even on the actual choice of site in a group. If two choices give the same sum, in every group where their indices differ extend those two indices to a triple (possible since degree≥4); choose arbitrary triples elsewhere. In those changed groups the corresponding pair difference can be used as one of the two triple difference vectors (changing the base of a triple does not change the two-dimensional span or its nonzero exterior product in \(\mathbb F_2\)). The nonempty sum of these pair differences would vanish, contrary to independence. This proves
\[
             \boxed{\quad\prod_{h\in\mathcal S} \deg h
                           \ \le\ 2^{2k+Q(F)}.\quad}             \tag{2}
\]

When Q=0, every group has degree exactly four and these four-element label sets uniquely tile the whole \(2k\)-dimensional quotient by sum. This does not assert that each tile is a two-dimensional subspace or affine plane. For general Q, (1) and (2) give different constraints (the rank bound can be stronger for one large degree). If there are at least two opposite high columns, a free pair can be chosen from them outside *all* W groups, by high-site independence and no common neighbor. Hence (2) applies to **all high rows simultaneously** in that situation: choose two appropriate high columns to remove their quotas, with possible further reductions for touched columns if using a different freeable pair. This is a distinct product bound from the original tag count.

`ExteriorQuotaRankControl.js` tests 18 exact decompositions for touched factors, 2,447 synthetic exterior systems and their rank bounds, 2,183 comparisons to literal quota assignments, and 65,528 triangle-label matrices (rank lower bound); all pass. In dimension two checks all 256 ordered four-vector lists, all-triangle condition exactly when four vectors distinct. `MultiRowQuotaControl.js` checks 1,700 systems including 200 explicit invertibly transformed affine-plane tilings; 254 satisfy every triple condition, all sum maps injective (17,243 total sum choices). These are algebra controls for (1) and (2), not tests of actual extremal graphs.

## 4. One-sided high vertices at b=3 are impossible at M

Let \(\Xi_U=\sum_{\text{high in U}}(\deg-3)\), and \(\Xi_V\) similarly. All high sites have no monochromatic edges. Equality in crossing degree sums gives
\[
       3u-d_U+\Xi_U=3v-d_V+\Xi_V,
       \qquad \delta=v-u=\Xi_V-\Xi_U.                             \tag{3}
\]
In particular both original defects lie on the same side of any such maximum cut: each side's deficit d_U or d_V is even; it equals the number of original defects in that part plus twice its monochromatic-edge count (no crossing leaf, high site has no monochromatic incidence). The three monochromatic edges constitute a matching on cubic sites: a cubic site meeting two of them would have crossing degree one; a defect meeting one would too. No high site can meet one.

Suppose first there are no high sites in U (by symmetry this covers both one-sided cases). By (1) all high rows V have degree four. Let h be their number. From (3) \(\delta=h\), so h≤2 by \( |\delta|\le2\); \(u_2=d_U=4-2h\), \(v_2=d_V=4+2h\). Use the principal incidence packing inequality (3) of incidence_packing.md in the orientation columns U, rows V. The numerator is \(4^u\); row basic factors are 2 at degree two and 4 at degrees three and four, so the ratio is
\[
         2^{2u-2v+v_2}=16.
\]
Column unused-vector sum is u_2. The row exceptional/basic ratio equals one on degree two/three, \(7/4\) on degree four. Therefore
\[
              16\ge 1+(4-2h)+v+3h/4 .
\]
For h=0 this gives M≤22 (known subcubic b=3 exclusion); for h=1, v≤12 and M=2v−1≤23, impossible from M≥24. For h=2, v≤13 and M=2v−2≤24, hence M=24 exactly, u=11,v=13. In this case u_2=0, all 11 columns cubic crossing-degree-three. The two high rows of degree four have eight distinct neighbor columns, leaving just three clean columns. The 11 ordinary rows of V need a clean neighbor each, by the Hall argument of Pass 193. But those three cubic columns have at most nine total incidences. Contradiction. We conclude:

\[
 \boxed{\text{If an auxiliary minimum has bipartizing cut size three,
 every maximum cut has high vertices on both sides.}}
\]

It applies at M≥24, independently proved in Pass 193. The statement is about extremal b=3, not all high-degree graphs.

Additional finite numerical restrictions follow. If each side has one or two high sites, Section 2 forces every high degree to be four. Write counts h_U,h_V∈{1,2}, so \(\delta=h_V-h_U\), deficits as before. The orientation U columns has ratio \(16\cdot2^{h_U}\) in the packing inequality and RHS \(1+d_U+3h_U+v+3h_V/4\); reflect for the other. Therefore M≤46 when counts are (1,1), M≤47 for (1,2) or (2,1), and M≤102 for (2,2). These are finite candidate ranges, not searches excluding them. If M>102 at b=3, at least one side has three or more high sites.

If U has just one high site of degree e while V has k high sites, Section 2 forces all V highs degree four. Equation (3) gives \(k=e-3+\delta\). Their distinct cubic neighbors occupy exactly 4k columns of U; U has \(d_U=4-2\delta\) low columns. Its clean columns include that sole high site and otherwise cubic ones. Clean incidence demand at the \(v-k\) ordinary rows gives
\[
3(u-4k-d_U-1)+e\ge v-k
             \quad\Longrightarrow\quad v\ge5e+4\delta-9 .
\]
Put \(K=K(e)\), the least power of two ≥e+1. The U-oriented packing ratio is \(4K\), and its RHS is \(d_U+K-e+v+3k/4\). Combining the two inequalities yields the concrete bucket restriction
\[
                         19e+11\delta-29\le12K.                  \tag{4}
\]
Thus a single high site cannot have arbitrary placement near the upper end of its dyadic degree bucket in this extremal case. This is not a complete classification of the remaining both-sided arrangements.

The main open incidence question is to rule out both-sided high configurations (or b=3 altogether) using the quotient tiling or further graph constraints. The rank/product conditions operate on actual column quotas and do not assume subcubic graphs. All of this is at the auxiliary minimum M, not at a possibly larger actual one-defect minimum N.

## 5. Search continuation and larger auxiliary-order probes

### Larger order bound for M, under the extended ordinary-link prerequisite

The new principal [extended ordinary-link theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/e9c8a810e82907682c121c623170307b498304b1/Research/Erdos64/work/astra63/extended_terminals.md) reports maximum terminal price at least 23 in every ordinary link avoiding 4-,8-,16-cycles, with no order/degree bound. As proved in Pass 193, a least M graph has roots the two nonadjacent bivalents and cap 3-connected; all nonroot degrees≥3, pole degrees exactly two, high independent and root-high forbidden. In particular its underlying physical graph is an ordinary link. **If M≤25**, the maximum price b is in {23,24} by the extended input. Use exactly the bounded-order search of Pass 193 with 25 in place of 23, and pair mask length cap min(b,26−n) in place of min(b,24−n).

Both necessary rows now closed:
* b=24: 32,085 calls, 17,405 closed leaves, 32,084 chords, no tripods (initial path already has 25 vertices), 380 degree rejections and 38 frozen-cut rejections; 27,915 literal budget-mask comparisons.
* b=23: 64,613 calls, 39,413 closed leaves, 50,881 chords, 13,731 tripods, 525 degree rejections and 54 frozen-cut rejections; 59,129 literal budget-mask comparisons. Resumed from the saved 35,008-call/85-pending prefix.

No candidate, no pending states, count identities hold, max order 25. Therefore, **conditional only on the new principal ordinary-link lower bound 23 (not independently replayed through 22 here), M≥26**. Our preceding independent M≥24 is unchanged as an independent result. This is a genuine extension of the reported auxiliary bound with that input, not an unrestricted Erdős solution. The optional b22 larger-order row, not needed if the ordinary-link prerequisite is used, is in progress at 45,056 calls with 481 pending; no closure claimed. An independent bound to 26 without the general ordinary-link prerequisite would require the remaining order-25 rows, or an independent verification of the requisite ordinary rows.

`TwoDefectOrder25Search.js` is the exact size-25 variant and resumes its literal pending stack. Results and the b23 prefix, b22 checkpoint are saved. The first cases with no order bound remain outside this finite proof.

### Ordinary and carving-width continuations

The cubic ordinary b21 row now **closed**, 209,086 calls, 170,915 leaves, 64,689 chords, 144,396 tripods, max stored order 40, depth 8, zero pending, no candidate. Together with the earlier complete rows through 20 this gives an independent cubic (pole degree≤2) ordinary-link maximum≥22. The principal general ordinary lower≥23, if used, is stronger; our previous proof of the cubic subclass reduction remains valid and the new complete row is an independent finite check. In particular the subclass 2-cut consequence upgrades to circumference≤43 for cubic dyadic-free 2-connected graphs (two ordinary shores each supply length≥22), without needing the larger general ordinary theorem. It is not a new full-circumference exclusion.

The general ordinary b20 independent audit is still incomplete: 105,472→139,520 calls, 105,211 leaves, 1,767 pending, time cap. The latest literal checkpoint is archived. The old source that generated it is unchanged. As the principal ordinary theorem already reports b≤22 closed, these general continuations should be understood as independent audits rather than frontier extensions.

Width-six cubic carving 26,449→26,615 states, cursor4,919→5,065, 166 new, 85,223 exact literal count audits, no mismatch, no empty state. Same 5,058 retirements and exact physical reconstruction, stopped at time cap. General width-six stays 53,221. Unrestricted conjecture remains open.
