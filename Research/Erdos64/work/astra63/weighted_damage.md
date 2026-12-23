# A multiplicative margin with weighted physical exits

This is a proposed consequence of [the damaged margin](damaged_margin.md) and its [larger ends](damaged_ends.md) and [interval estimates](damaged_fourport.md). It also uses **the old slope-two** estimate (10) of [weighted crossings](weighted_crossing.md) inside the proof of the larger end. There is no use of the result being proved inside that argument.

## Physical conclusion

In the hypotheses of weighted_crossing.md (9), let W be connected, X and Y its disjoint nonempty sets of exterior labels. Keep W and the incidences to the labels. Assume this graph is dyadic-free, \(|W|+2<N\), and that every proper passage between *distinct* labels of the union has price at most L, \(L\ge2\). A proper passage has nonempty interior entirely in W. Let Z count low sites in W, meaning degree below three with the incidences. Assign arbitrary nonnegative integer weights to the exterior edges and let \(w(P)\) count the two weights used by a proper X,Y passage P. There is an absolute \(\lambda>2\) such that
\[
 \max_P (|P|+\lambda w(P))
 \ \ge\ \lambda\min_P(|P|+w(P))
        -O(1+Z+\log(1+|X|+|Y|)+\log\log(2L)).                   \tag{1}
\]
In particular at a prescribed gap with \(f(x)<f(y)\) for all \(x\in X,y\in Y\), if proper crossing lengths are at least \(f(y)-f(x)-h\), then **some actual crossing** has price
\[
      p\ge \lambda(f(y)-f(x)-h)
        -O(1+Z+\log(1+|X|+|Y|)+\log\log(2L)).                    \tag{2}
\]
The analogous one-ended theorem holds for an ordinary start site and one edge weight at the exit, with \(|W|+1<N\), ignoring a possible low start in Z. Thus some prescribed last incidence, chosen after seeing W, has ordinary longest price at least \(\lambda\) times its shortest minus the same error. The two-ended conclusion of (1) does not specify both terminal incidences.

The proof uses the physical label representation. It does not assert the same rate for completely arbitrary artificial terminals without such a representation.

## One terminal and a complexity charge

In a finite simple connected F with start a and distinguished terminal t, require \(|F|<N\). Give each edge at t a nonnegative integer weight. Map its t endpoint to one of a finite set Y of exterior labels, disjoint from \(F-t\). The graph after undoing t this way must be simple and dyadic-free. Use
\[
 d=\min_P(|P|+w(P)),\qquad b=\max_P(|P|+\lambda w(P))
\]
on simple a,t paths. Let z count low sites off a,t not adjacent to t and r count low sites off a,t adjacent to t. Put
\[
 D=1+z+r+\nu,\quad \nu=\text{maximum number of dyadic cycles of F disjoint outside t}.
\]
Every dyadic must use t. Write
\[
 \phi(D)=
 \begin{cases}
  0&D=1,\\
  K(\log_2 D+\log_2(1+|Y|))&D>1 .
 \end{cases}
\]
Keep Y fixed throughout smaller tests, even if some labels become unused.

We prove for sufficiently large K and \(\lambda=2+\delta\) sufficiently near two
\[
                   b\ge\lambda d-Kz-\phi(D)-C,                  \tag{3}
\]
with C absolute independent of K. For 2-connected F and \(D>1\) we prove this with **no C**. Take \(\lambda\) strictly below the physical damaged margin slope \(\lambda_*\), say \(\lambda_*-\lambda\ge(\lambda_*-2)/2\). Ordinary unweighted chains with j low sites off the ends therefore have excess at slope \(\lambda\) at least \(-C_0(j+1)\) by that theorem and the total deficit bound.

### Base and reductions

If \(D=1\), t has degree at most two. Otherwise F is dyadic-free and all sites off a,t have degree at least three. Retain F, removing a if a leaf, to obtain a one-defect contradiction. For any eligible last edge e, exiting via a neighbor u of t, use the physical graph \(F-t\) on the component containing a,u. Its total deficit with a,u as ends is bounded by four, counting possible leaf ends and the other neighbor of t. Hence if \(d_e,B_e\) are the ordinary extrema over paths ending via e,
\[
                     B_e\ge\lambda_* d_e-C_1 .                  \tag{4}
\]
This includes the direct edge with u=a. The weights cancel for that e, proving (3). The stronger (4) is needed later.

Induct on order and then edge count. As in [the logarithmic charge proof](terminal_losses.md), trim to the a,t block chain. Every new internal low site is charged to a distinct old ordinary loss in the omitted branch. Indeed the branch has no t-neighbor since its sole attachment is internal, and otherwise would give a physical one-defect graph after retaining its junction and pruning a possible leaf. Charges are not needed for the two terminal sites. Original internal neighbors of t on the chain retain their incidences. Thus ordinary z and the sum z+r do not increase, and \(\nu\) cannot increase.

If the last block J is proper, use the physical comparison on the prefix up to its entrance and the 2-connected assertion without C on J for \(D_J>1\), or (4) for \(D_J=1\). A final bridge with its weight costs just \(\lambda-1\) in excess. The prefix internal low sites count in ordinary z, and \(D_J\le D\). This gives (3) with a fixed C, since the only recursive 2-connected application used the stronger conclusion. If F itself is 2-connected and \(D>1\), a direct edge \(at\) gives \(b-\lambda d\ge1-\lambda\), sufficient.

Suppose terminal deletion disconnects the 2-connected F. Each component with both terminals and the incident edges meets both, with each edge on a terminal path. If any such side is 2-connected, apply its stronger conclusion alone or (4) when its D is one. Its extrema only improve on passing to F. Otherwise every side is a chain of at least two blocks. No cycle in a side through t visits a, so the side packing counts \(\nu_i\) add to at most \(\nu\), despite the shared start. Thus \(\sum_i(D_i-1)\le D-1\). At least one side has \(D_i\le (D+1)/2\), giving \(\phi(D)-\phi(D_i)\ge K\log_2(4/3)\) which absorbs C in (3) on that side.

It remains to prove the stronger conclusion on a 2-connected graph with connected terminal deletion, \(D>1\). Perform arm pruning exactly as in damaged_margin.md. All t-neighbors eventually lie in t-arm interiors or at their marked ports; no t-neighbor occurs in any other open interior. Count ordinary losses only in the physical interiors. A core port of a t-arm may have degree two in the core and receives all the boundary allowances of the end proof.

### Shift the entire artificial end

Use the integer shift
\[
                        h=\lfloor\phi(D)-K/4\rfloor .
\]
On every t-arm i of weighted shortest price \(a_i\), weight-counted maximum \(b_i\), use the integer comparison value
\[
                  B_i=\lfloor b_i\rfloor+h .
\]
These are lower bounds on **shifted** prices. A terminal path has exactly one t-arm and is charged this extra amount once. Nothing is shifted inside a physical interval. The recursive graph for arm i has its mark as start, and the same label representation on Y. Its z and r off the start count just interior sites. Its own charge \(D_i\) satisfies
\[
               \sum_i(D_i-1)\le D-1
\]
by disjointness outside t of the arms including the distinct marks, and retention of their interior incidences. By (3)
\[
 B_i-\lambda a_i
 \ge -Kz_i-C_2+
  K\left(\log_2(D/D_i)-\tfrac14+
       \mathbf1_{D_i=1}\log_2(1+|Y|)\right).                 \tag{5}
\]
There is at most one index with \(D_i>(D+1)/2\). For all others the parenthesized term is positive. Hence an arm debit \(Kz_i+C_2\) suffices apart from **one possible additional debit \(K/4\)**, counted at most once in every pair of distinct arm choices.

The common marks, cutvertex of the core and absence of an interior pair have the same two-route estimates as (2) in damaged_margin.md, now for \(b+h\) and the weighted arm minima. In detail, if
\[
                2(b+h-\lambda d)<-1.5K(z+1/4)-C_3,             \tag{6}
\]
the sum of the charges on two distinct arms at either end (four arms total) is at most \(K(z+1/4)+C_4\). Thus the sum of the two core prices is strictly below \(\lambda\) times the corresponding sum of Z values. This contradicts the two common marks, the two orders at a unique common mark, or the two complementary charts, respectively. Choose the absolute constant \(C_3\) sufficiently large. The only core remaining is 2-connected, with disjoint mark sets and an interior separating pair.

This core-degree check is made **before applying any shifts to a comparison with a smaller graph**. At a side with at least three marks each remaining mark has core degree two. Indeed deletion of an arm at higher core degree preserves 2-connectivity and does not increase the low counts, including ordinary z, or \(\nu\). At a t-mark losing its t incidence the remaining degree is at least three. It cannot increase the maximum or decrease the minimum in the weighted problem. Use the stronger inductive assertion **before shifting**, since this preserves the original violation \(b<\lambda d-Kz-\phi(D)\), with (4) sufficient if D decreases to one.

### The damaged-end proof with arbitrary edge weights

At the weighted end count the ordinary low sites plus \(1/4\) as the quantity \(z_e\) available in (c) of damaged_ends.md; count the possible extra \(1/4\) on the unique exceptional arm when using its pair bounds. Use the ordinary proof at a. Both conclusions of (3) in damaged_margin.md then hold, in the shifted prices. Here are the details of the additional check.

At two marks use the arm values alone, and at two shared exits do likewise. At one shared exit the two-fan bounds and convex combination there use only the physical unweighted contact to the opposite exit and two **distinct** arms. The two arm losses in total count \(K/4\) only once, and the larger coefficient 1.1 still fits the 1.2 allowance. All these comparisons permit real minima, with integer lower witnesses for F,U.

With neither exit shared, define the clean and unrestricted maxima by combining the integer values \(B_i\) with the actual lengths of the indicated core routes. Use the shortest weighted arm minima for the two f values. In the notation of the disjoint larger end, \(F_x\) does not have to be a true maximum, but every allowed core route can be extended by its arm's recorded value, and every maximum so computed has a realizing shifted witness of at least that value. In particular the bounds (e),(f) there use these records without change. Apply the same contradiction argument for
\[
 T=1+|Z|+|P|+\max_i|r_i|+Kz_e
\]
as in that file (Z,P there denote two translated prices, unrelated to the physical conclusion here). The count \(z_e\) includes \(1/4\) even if no exceptional arm is present. Its role in the scaled proof is precisely that any pair of normalized arm losses has total at most \(Kz_e/T+o(1)\), and every unmarked component or leg has at most \(z_e=o(T)\) low sites. Here “unmarked” refers to the core outside the terminal arms and their ports. Every actual neighbor of t belongs to one of those arms or is its core mark. The excluded contacts in the trimmed leaf argument therefore satisfy the same physical comparisons. The proof through **all marks are rigid** gives
\[
 \frac{Kz_e}{T}\to0,\qquad B_i-\lambda a_i=o(T)
\]
uniformly in the marks. Also \(K=o(T)\), the normalized short prices at the two exits agree at a positive common value Z, and every route from the minimizing exit x to any mark in the core with the other exit w removed has length \(Z+o(1)\) in scaled units. The normalization algebra does not require the translated-off common arm length R to be bounded relative to T.

**Recovering honest labels at this point is essential.** By (5)
\[
       \log_2(D/D_i)+\mathbf1_{D_i=1}\log_2(1+|Y|)=o(T)
                                                               \tag{7}
\]
uniformly. The number of arms with \(D_i>1\) is \(\exp(o(T))\), regardless of \(|Y|\): their sum of \(D_i\)'s is at most \(2D\), while their minimum is at least \(D\exp(-o(T))\). Give each such mark its own distinct protected leaf by a fresh edge, omitting that arm for just the local geometric test. This restores degree at the mark since it had core degree at least two. These new leaves create no cycles.

If any arm has \(D_i=1\), then (7) also gives \(|Y|=\exp(o(T))\). For **all** these remaining arms, undo t only to the genuine exterior labels in Y and retain their actual incidences. Every physical route in one of these arms from the mark to a terminal label that avoids the other labels internally has length \(o(T)\), uniformly. Indeed at each eligible terminal edge e of weight w,
\[
 B_e+\lambda w\le b_i\le B_i+1,\qquad d_e+w\ge a_i .
\]
Consequently \(B_e-\lambda d_e\le B_i+1-\lambda a_i=o(T)\), and the strictly larger slope of (4) gives \(d_e=o(T)\), then \(B_e=o(T)\). Here \(B_e,d_e\) concern just the arm terminating at e. The arms with \(D_i=1\) introduce no interior degree losses since neither z nor r occurs in them. After undoing t, the true labels may repeat, but their edges remain simple and the retained graph is dyadic-free by hypothesis: outside the new leaves it is a subgraph of the graph of actual labels before t was identified. Treat the genuine labels themselves as protected. No genuine label is identified with any new leaf or any other label.

We now have \(\exp(o(T))\) terminal labels, each linked to its originating marks by physical passages of length \(o(T)\), counting the new leaves among the labels. Apply the far-third contradiction in damaged_ends.md on the fixed x,d,w,c traversal, with all these labels protected in place of the single terminal s there. After deleting the labels, each retained arm hangs only at its own mark. Thus no competing path on the x,d leg L is added. The untouched-interval proof counts only *unprotected* components in its gap tests and sees no extra labels. Every graph used in its physical comparisons, and every later component W plus two further sites, has the required order bound since the protected labels are absent. The new leaves and actual exterior labels need not all fit under that bound together.

Here are the crossing details with these labels. Work in units of T. On every eligible off-leg component W use coordinates L indices, zero at w and Z at every other protected label. The number of labels contributes \(o(T)\) to the error in the **slope-two** weighted_crossing.md (10). A terminal label directly adjacent to L in the chosen strip would be on a mark of scaled distance strictly below Z from x, impossible. The same holds for a retained arm at a mark in the strip. For a proper passage from an L site y to a terminal label, the last piece is an edge to a new leaf or a true last passage through its originating arm. Before this piece it is a core route to the corresponding mark. Hence it has scaled cost \(Z-y\), by prefixing in L and using the rigid core bound. A proper w-to-label passage costs at least Z and at most \(O(1)\) in scaled units, by the same truncation and the short and long bounds at its actual arm. The usual w,L and L,L estimates are unchanged. Any proper route between different terminal labels is also \(O(1)\) in scaled units: approach it from a chosen L foot through W to its first internal hit and use both continuations, each a proper L-to-label passage. Proper routes using just one occurrence of a repeated exterior label satisfy the very same tests.

Thus the crossing over a missing bin must either be a long w,L passage or a long w-to-label passage. The former works unchanged by appending the shifted arm value at c. In the latter case the core part alone costs at least \(2Z\), since the last piece is negligible. After x,d,w use this core part to its actual mark i, then use the shifted witness at i in the original comparison. Its translated price is zero in the limit. The resulting unrestricted price is at least \(4Z\), contradicting \(3Z\). This is a simple passage because W was chosen disjoint from the retained chart legs and the new arm is private. Neither a projected cycle nor a sum of independent witnesses is used here.

This proves the larger-end estimate, including the bound on the auxiliary potential cost. In (3) of damaged_margin.md the right-hand interface can carry the shifted integer costs and use the weighted clean minima from t. Ordinary metric labels may use the weights on the original terminal edges, giving a 1-Lipschitz function on every physical interval. At a final join the two simple path estimates are bounded by \(b+h\) apiece. A route with a repeated terminal would not be legitimate, but each use is a single arm at that end, meeting the remaining core only at its mark.

### Closing the one-end induction

Apply (4) and the final join of damaged_margin.md. The estimates with the chosen constants give
\[
        2(b+h-\lambda d)\ge-1.5K(z+1/4)-C_5 .
\]
All costs at ordinary interval interiors and at the ordinary opposite end satisfy the required estimates by the independent physical damaged margin; only the t-arms used induction. The same inequality holds in the early exits by the negation of (6). Since \(h\le\phi(D)-K/4\), this implies
\[
        2(b-\lambda d)\ge -2\phi(D)-1.5Kz+K/8-C_5
                         \ \ge\ -2\phi(D)-2Kz
\]
for sufficiently large K, as required. The constant C in the connected version of (3) was fixed in the base and block-chain argument before selecting K. The proof therefore does not accumulate a loss per level. The fixed label term need not fall at any recursive step except the change to \(D_i=1\).

## Two artificial ends

Now let F have distinct nonadjacent terminals s,t. They are represented by disjoint exterior label sets X,Y as above, with both identifications undone giving a simple dyadic-free graph. Still require \(|F|<N\). Use any nonnegative integer weights on terminal edges and count both terminal weights as in (1). Write z for ordinary low sites adjacent to neither terminal, r for other low sites off s,t, and \(\nu_i\) for the dyadic packing count outside i in F with the other terminal deleted, \(i=s,t\). Define
\[
              D=1+z+r+\nu_s+\nu_t,\qquad l=1+|X|+|Y|.
\]
We obtain
\[
                    b-\lambda d\ge -O(1+z+\log D+\log l).       \tag{8}
\]
No sharp coefficient is required in (8); there is **no recursive use** of (8).

As in weighted_crossing.md (7), trim to the terminal chain. Newly low internal sites can be charged to original ordinary low sites and all packing counts can only decrease. If the end blocks differ use (3) on each with the other junction as start, allowing a weighted bridge directly, and the physical margin on the intervening chain. This gives (8). For a single nonbridge block with disconnected terminal deletion take just one component with both terminals and all its incidences. Its choices suffice and its open interiors retain their degrees. Every edge lies on a terminal path. Apply the distinct-block argument if it has distinct end blocks and otherwise the remaining case of connected terminal deletion.

With connected deletion do the same arm pruning. One can assume there is no deletion of a high-degree core mark's arm in the 2-connected disjoint-mark case with at least three marks on that side. Perform such deletions before any shifts, repeating the reduction if necessary. Each retains 2-connectivity, and the core and all other arms still meet the conditions, including connected terminal deletion. The surviving mark degrees are unchanged, no new low site arises at the omitted mark, and no \(\nu_i\) increases. The other terminal's incident edges are unchanged. Thus a lower bound for the smaller test suffices.

Each arm at either artificial end uses only one artificial terminal, so apply (3) to it with that terminal's genuine label set. Its count \(D_i\) is at most D and \(\sum_i(D_i-1)\le D-1\) separately at each end. Indeed any low interior of an arm is an original low site. Any site in its interior with an edge to the opposite terminal would have had to keep an arm to that opposite terminal. Thus the arm's ordinary \(z_i\) count excludes all terminal neighbors. Shift *each* end by
\[
                  h=\lfloor K(1+\log_2 D+\log_2 l)\rfloor .
\]
The shifted lower estimates for each arm are stronger than (5), with \(\log_2 l\) in the indicator term and no exceptional arm necessary. The physical label checks at each end work as before, omitting the opposite end entirely. The order test for W inside a protected strip still holds since at least two other sites of the original F are absent. Include \(1/4\) of artificial debit at either end if needed for the estimates. Use the same early-exit and chain comparison, yielding
\[
                 2(b+2h-\lambda d)\ge -1.5K(z+1/2)-C .
\]
For the short labels g in the physical intervals use distances in F with each terminal edge priced at one plus its weight and other edges at one. Every short triangle inequality at a join is true for this metric. All unrestricted-prefix and clean-prefix extensions still use physical lengths on the intermediate cells, keeping the added weight at the one end already used. This proves (8).

## Undoing the identifications

In the setting of (1) retain one exterior edge at each W site into each of X,Y that it sees. Collapse each label set to a single terminal to get F. Its simple terminal paths lift to the retained proper passages with their weights, so passing to all original passages only improves the bounds. The low count away from both terminals is at most Z. The remaining low count is at most \(Z+O(|X|+|Y|)\) by the price-two projection. At each fixed dyadic price, cycles through one terminal avoiding the other and disjoint outside that terminal open into disjoint-interior passages on the corresponding actual labels. Their ends are distinct by physical exclusion. Equal prices forbid parallel edges and lift every dyadic of the pair graph, so the hereditary linear edge count gives \(O(|X|+|Y|)\) at that price, exactly as in weighted_crossing.md. Thus \(\nu_s+\nu_t=O((|X|+|Y|)\log(2L))\). This proves (1) by (8). The same projection at one terminal proves the one-ended assertion using (3).

Finally (2) uses the nonnegative weights \(f(x)-\min f,\ \max f-f(y)\) with integer rounding as in the original gap argument. For a one-ended passage, prescribing weights \(M-d_e\) for every possible last edge e with ordinary minimum \(d_e\), using \(M=\max_e d_e\), gives the claimed choice of one incidence. There is no requirement of an individual bound at *every* prescribed incidence.
