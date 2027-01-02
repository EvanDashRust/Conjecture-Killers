# Pass 840 — Broken Chain: zero-reversal inversion blocks cannot stay cheap

**Status: effective uniform growth of truncated average powered-ear prices in any large connected zero-reversal inversion block, plus an exact localization of the remaining mixed-order dense-strip obstruction.** This extends Pass 839 beyond strictly nested strips, but not yet to arbitrary mixtures of many small inversion blocks. The complete Erdős #64 solution and absolute series-class ceiling remain open.

## 1. Physical matching, and inversion components

Take two disjoint ordered rails on an actual longest terminal path, with a private positive-power ear matching covering every position in both rails. Orient the right rail in the *nesting* direction, opposite its physical traversal direction on the original Q. After translating both coordinate intervals, the matching is a permutation \(b(i)\) of \(0,\ldots,n-1\), with actual positive powered ear prices \(p_i\) (price 1 allowed for chords). Two ears at i<j and their two connecting rail segments form a genuine simple physical cycle of length
\[
                         p_i+p_j+j-i+|b_j-b_i|.
\tag{1}
\]
All these lengths are non-dyadic. Call a pair i<j an inversion if \(b_i>b_j\): it is the interleaving configuration in the original Q orientation. Assume all its reversals have zero saving, so
\[
                         j-i+b_i-b_j=p_i+p_j.                 \tag{2}
\]
This is justified on a sufficiently small top-gap endpoint window whose maximum coordinate-distance sum is less than H in Pass 837; more generally it is an explicit premise, not an assumption that all interleavings in a large receiver must be zero.

There cannot be an inversion chain i<j<k with \(b_i>b_j>b_k\), since the first-to-last saving equals the sum of the two other savings plus twice \(p_j\). Hence a record involved in an inversion is either an *upper* (earlier end of each of its inversion edges) or a *lower* (later end), never both.

Make the inversion graph on these records. Every connected component occupies consecutive source indices and consecutive target indices. For an inversion i<j and any i<k<j, either \(b_k<b_i\) or \(b_k>b_j\), so k is adjacent by an inversion to one of the extremes. Taking connected chains of these closed intervals proves the source assertion; applying the same argument to the inverse permutation proves the target assertion. Between different components there is no inversion, so their order agrees in both coordinates and the two rank intervals of each component have equal length. An isolated record is a singleton. For any nontrivial component we can translate its two intervals separately to \(0,\ldots,m-1\), so b again denotes a permutation of that interval. Equation (1) and the zero-saving premise are unchanged by the translations.

## 2. A common integer phase and a shifted permutation of signed powered jumps

For an inversion i upper, j lower, equation (2) is
\[
                          (i-b_i)+p_i=(j-b_j)-p_j .
\]
A connected nontrivial inversion component therefore has one common integer c. Every upper and every lower satisfy, respectively,
\[
            b_i=i+p_i-c,\qquad b_i=i-p_i-c .
\tag{3}
\]
An upper has \(b_i>i\): it has no earlier vertex with greater target, and at least one later vertex with smaller target. Counting distinct smaller integer targets proves the assertion. A lower has \(b_i<i\) by symmetry. In particular p_i>c at an upper, and p_i>−c at a lower.

Define \(f(i)=b_i+c\). It is a bijection from the m record indices to the shifted interval \([c,c+m-1]\), with positive jump \(+p_i\) at an upper and negative jump \(-p_i\) at a lower. This is a derived map on the indices; we do not treat its arrows as extra physical edges.

For two uppers i<j there is no inversion. Formula (1) simplifies to \(2(p_j+j-i)\), and for two lowers i<j it is \(2(p_i+j-i)\). Thus an upper j cannot have another upper at \(j-p_j\); a lower i cannot have another lower at \(i+p_i\). Both assertions follow from the actual forbidden cycle of length \(4p\) through the two respective ears.

## 3. Alternating arrows strictly decrease their prices

Call an arrow good when its source and destination are actual indices of the component, with opposite types and both powered prices at most M, a specified power of two. Because f is injective this is a directed graph with indegree and outdegree at most one.

Suppose two consecutive arrows are good, taking upper i of price p to lower j of price q, then to upper k. Here \(j=i+p,\ k=j-q\). If q>p then k<i, and the two uppers k,i have a real cycle of length
\[
                       2(p+i-k)=2q ,
\]
dyadic. If q=p, k=i and these two mutually returning records have an inversion with both prices p, and their real cycle has length \(4p\). Both are forbidden. Hence q<p.

For the other orientation start at lower i with p, go to upper j with q, then lower k. If q>p then k>i and the two lowers have cycle \(2(p+k-i)=2q\); if q=p they form the same forbidden two-ear \(4p\) cycle. Again q<p.

Consequently every pair of consecutive good arrows strictly decreases the price from its first to its second source. No directed cycle is possible, and a path of good arrows has at most \(\log_2M+1\) arrows (the last arrow need not be followed by another). These are physical cycle obstructions within the original matching; the map f is only used to specify which genuine ears to compare.

## 4. Shifted endpoint packing bounds the number of good paths

Let h of the m records have prices exceeding M. Keep the remaining records and give each two integer endpoints:
\[
 l_i=(i+b_i-p_i+c)/2,\qquad r_i=(i+b_i+p_i+c)/2.
\]
They equal (i,f(i)) for an upper and (f(i),i) for a lower. The left endpoint set has size \(m-h-\alpha\), where alpha counts good lower-to-upper arrows, and the right one has size \(m-h-\beta\), where beta counts good upper-to-lower arrows. Indeed the terms within either source type are injective, so the only multiplicity loss is the coincidence of a lower image with an upper index or conversely. In particular the total good-arrow count is \(\alpha+\beta\).

The left set and the right set shifted by \(-2M\) are disjoint. To see this, suppose \(r_j-l_i=2M\). As the difference is j-i plus nonnegative offsets totaling at most \(p_i+p_j\le2M\), it has j>i (equality of indices gives just p_i≤M). If i,j are an inversion, i upper and j lower, the two endpoint terms are simply i,j; hence j-i=2M, contradicting (2) since \(b_i>b_j\). Otherwise they are nested and the genuine cycle (1) is \(2(r_j-l_i)=4M\), impossible.

Both sets are contained, before shifting, in the union of the original interval and its translate by c. Their shifted union therefore has at most \(m+|c|+2M\) integer sites. Endpoint packing gives
\[
    2(m-h)-\alpha-\beta\le m+|c|+2M,\quad
    \alpha+\beta\ge m-2h-|c|-2M.
\]
At most \(2h+|c|+2M\) records fail to have an outgoing good arrow. Each of the good directed paths terminates at such a record, and has at most \(\log_2 M+2\) vertices. All records partition into these paths, including singleton vertices with no good edge. Thus
\[
 \boxed{\displaystyle
 m\le(2h+|c|+2M)(\log_2 M+2).}                              \tag{4}
\]
For bounded powers \(p_i\le M\), h=0, and \(|c|\le M\) since both upper and lower types occur. In particular every such connected inversion block has order in records at most \(3M(\log_2M+2)\). This bound requires no enumeration.

## 5. Uniform truncated average divergence for arbitrary prices

Fix any real A≥1. Choose a power T≥4A and a power M≥T so large that
\[
               M\ge4AT,\qquad M\ge4A(\log_2M+2).
\]
For example choose the smallest power satisfying both, an effective finite choice. Put \(K_A=6M(\log_2M+2)\). Suppose S≥M and a connected inversion component satisfies \(\sum_i\min(p_i,S)\le A m\). We prove \(m\le K_A\).

If \(|c|\le M\), then \(h\le A m/M\). From (4) and the second condition on M,
\[
 m\le \tfrac12 m+3M(\log_2 M+2),
\]
as claimed.

If c>M, every upper label exceeds M by (3), so the number u of uppers is at most A m/M. Consider a maximal consecutive run of lowers in the original local index order. Any lower i of price at most T must be within the last T sites of its run. Otherwise i+p_i is another lower in that run, and the nested pair formula gives the forbidden \(4p_i\). There are at most u+1 such runs. All other records, including all uppers, have price exceeding T; their count is at most A m/T. Thus
\[
 m\le A m/T+T(A m/M+1)\le m/2+T,
\]
giving \(m\le2T\le K_A\). If c<−M use the symmetric argument on runs of uppers, with the first T sites instead of the last.

We have proved the uniform finite theorem
\[
       \boxed{\ m>K_A,\ S\ge M\ \Longrightarrow\
                     m^{-1}\sum_i\min(p_i,S)>A.\ }          \tag{5}
\]
In particular the rare enormously expensive ear does not hide a large cheap inversion component. Unlike Pass 839, (5) covers genuinely interleaving paths, not only strictly nested dense strips. Its domain is a **connected zero-reversal inversion component in a complete two-rail matching**. No assertion is made about components containing a positive large reversal, or matched subsequences with holes unless the exact hypotheses are re-established.

For instance A=2 allows T=8, M=64 and K_A=3072, far smaller than the explicit general nested-strip cutoff. The argument is independent of the minimum-order parameter N.

## 6. The dense zero-reversal case now forces a linear bank of small real inversion blocks

Combine (5) with Pass 839. Suppose a full powered matching between two actual rails contains m records, all inversions are zero-reversal, and its total truncated price at a sufficiently high fixed S is at most A m. Split the matching into its actual inversion components; group maximal runs of singleton components into dense nested strips (they have consecutive endpoints on both rails, since both rank partitions agree). Use the two uniform bounds with averaging bound 2A. Write K=K_{2A}, and n_* for the threshold of Pass 839 at 2A. Thus nontrivial components larger than K and singleton strips of length at least n_* together carry at most m/2 records: each such group costs more than 2A per record.

Let B count the nontrivial inversion components. All remaining short nontrivial components together have at most KB records. There are at most B+1 singleton strips, so the short strips contribute at most \((n_*-1)(B+1)\) records. Therefore
\[
           B\ge \frac{m/2-(n_*-1)}{K+n_*-1}.               \tag{6}
\]
For fixed A and sufficiently large m, there are linearly many genuine nontrivial inversion components. Furthermore by the total record count and the truncated price budget, linearly many of these components have both bounded size and bounded maximum price, after fixing a larger cutoff if needed. More explicitly if B≥cm, discard components with size>D or containing a price>D (S≥D). These cost at most \(m/D+Am/D\) components; choose fixed D>2(A+1)/c. No open parts of such separate blocks are shared. Hence we isolate a bank of many bounded local blocks, not an arbitrary unstructured mixed-order matching.

When all anchors are at depth margin S in a completed thin radial ball, Pass 839's actual prefix count bounds the truncated price sum by \(|B_R|+m\), so this conclusion applies if the matching count is linear in R. That still does not prove the original Pass 815 corridor provides such a complete zero-reversal matching. Positive large reversals, missing sites, and reused/multi-contact bodies remain outside this result.

## 7. A second exact local structure: complete inversion components supply real turn intervals

For a nontrivial component whose inversion graph is complete bipartite, let a,b be its upper and lower counts. All uppers precede all lowers in source order, and all lowers precede all uppers in target order. Their respective constant powered prices p,q satisfy \(p=b+c,\ q=a-c\), so \(p+q=a+b\). If a>p, two consecutive-rank upper records at source distance p give the prohibited \(4p\) cycle (their targets also differ by p); therefore a≤p. Likewise b≤q. Equality of sums forces a=p, b=q. They are distinct powers because any inversion between equal powered records is forbidden. Thus the size of this complete inversion block is exactly p+q.

On each of the two *same-end* terminal pairs (both rail starts, or both rail ends), its actual turn paths include every price
\[
                          n,\ n+2,\ \ldots,\ 3n-2,\qquad n=p+q.
\tag{7}
\]
Here is the left-start proof. The one-ear turns give \(n+2i\) for i=0 through max(p,q)−1 (use the appropriate group). If p≥q, then p≥2; choose two uppers i<k and a lower j. Enter the ear at i from the left rail, go forward on the right rail to the ear at k, return to the left rail and go forward to j, then take that lower ear back to the right rail and turn towards its start. Because the two upper targets exceed every lower target, the two visited segments on each rail are disjoint. The three-ear actual price is the one-ear lower turn at j plus 2p, supplying \(n+2p,\ldots,n+2(n-1)\). If q>p, choose one upper and two lowers j<k; use the upper ear, go on the right rail backward to the later lower k, go on the left rail backward to the earlier lower j and then take its ear towards the right start. This supplies the upper turn costs plus 2q instead. Reversing both rail orders interchanges the roles and proves the right-start analogue. These are single genuine paths, not sums of competing paths within a block.

For two such nontrivial blocks with sizes n_1,n_2 and intervening t actual matched positions, (7) gives all cycle lengths of their common parity in
\[
 [\,n_1+n_2+2t+2,\quad3(n_1+n_2)+2t-2\,].
\tag{8}
\]
The same formula permits a singleton of price 1 and size 1. In particular adjacent same-parity complete blocks cannot coexist: if same parity the interval is even, and for sum of sizes≥6 its upper endpoint is at least double its lower; the small odd pairs (1,1),(1,3) also contain a power directly. This gives a real multi-ear comparison for repeated gadgets. It is not enough yet to rule out an arbitrary mix of parity types and singleton prices.

The finite pair-constraint screen finds only complete inversion blocks among all connected zero-reversal permutations through length 12 with powered labels at most 64. This is interesting evidence, **not** a proven classification at arbitrary size. Do not use complete-block turn intervals for other block types until independently justified.

## 8. Reproducibility and coordination

[Controls](check_pass840.js), [receipt](check_pass840.txt). Exhaustive connected order patterns through 12, exact pair spectra, signed jump phase, endpoint packing and good-arrow descent checks. Also 12 complete power-pair block types with actual simple turn path enumeration and 180 turn-progressions, plus integer explicit cutoff checks. All are local arithmetic or finite graph fixtures, not a minimum-graph census or unrestricted proof.

[Mabel II b7e14cfe3e55edcac35d57645da9352011ce1d06](https://github.com/EvanDashRust/Conjecture-Killers/tree/b7e14cfe3e55edcac35d57645da9352011ce1d06/Research/Erdos64/work/mabel_ii/expansion) advanced the free-label comparison in radial_same_pair.md (same fixed pair \(p_{xy}\ge2d_{xy}-8-3z\) with finite inputs). radial_release.md applies a fixed-pair comparison to show that a large gap can require every through-path site and edge to be present in the union of low paths, under its explicit gap/loss hypothesis. radial_rigid_fans.md makes a further rigid-opening reduction; the stronger strict margin and expansion transfers have their separate uniformity assumptions. The present proof is independent of them. Next, combine the finite blocks in (6) via actual multi-ear and turn-price cycles, and test whether the repeated low-path coverage from the Mabel comparison permits the needed full zero-reversal strip extraction. The complete problem remains open.
