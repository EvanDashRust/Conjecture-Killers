# The distinct high targets can be required at bounded rim distance

30 December 2026 UTC. Written strengthening of [mixed rim access](mixed_rim_access.md). It uses the same actual mixed-score maximizing rim and no lower bound on volume exposed per site in the physical expansion. The conclusion allows arbitrary-length approaches only in the sparse repeated-label alternative.

## 1. Statement

Use all the hypotheses and notation of [mixed rim access §1](mixed_rim_access.md#1-the-escape), in particular the actual logical opening G without the incoming marker, a maximizing rim C with \(A=V(C)\), \(m=|A|=\Theta(M)\), and \(Y_D=\{v:\deg_G(v)>D\}\). Let \(\mu_r(A,L)\) denote the same access count as \(\mu(A,L)\), with at most r logical edges on each path. Reuse is allowed only at final sites in L, and trivial paths at intersections are allowed.

Along a proposed sequence with \(M\to\infty\) at least one of the following occurs on a subsequence.

1. There are \(\Omega(m)\) paths from distinct A sites to a set L of \(o(m)\) sites, disjoint except at their final sites. The targets may be required to have uniformly diverging multiplicities. One can retain all the targets on C or all off C. All open interiors miss C and L. No original C edge is needed on any path.
2. For some **fixed finite** r there are \(\Omega(m)\) vertex-disjoint paths of at most r logical edges, each from a site of A to a **different** site of uniformly diverging original degree. Open interiors miss C. This includes trivial access at high sites of A.

In the absence of 1, an equivalent formulation of the second alternative is that the maximum original degree in some fixed-radius ball at a uniform site of C is not tight. The private linkage formulation prevents counting many approaches through a single narrow gate.

In denying both alternatives we have
\[
\begin{split}
 |L_i|=o(m_i)&\ \Longrightarrow\ \mu(A_i,L_i)=o(m_i),\\
 \lim_{D\to\infty}\limsup_i\mu_r(A_i,Y_D)/m_i&=0
                                      \quad\text{for every fixed }r.    \tag{1}
\end{split}
\]
Indeed for the first implication trim at first hits on L and at the last prior visit to A, keeping trivial paths separately. Only \(O(|L|)\) trivial paths or individual C edges are involved. If a positive fraction remains, discard targets of small multiplicity using a sufficiently slowly diverging threshold and keep one on-rim status. For the second assertion, a denial yields a linear access at fixed r to sites of uniformly diverging degree. Under the first implication the number of targets used must be linear. Keep one per target. These operations preserve actual privacy.

We will use two consequences. First, (1) also gives
\[
       |L|\le\alpha m\quad\Longrightarrow\quad
          \mu(A,L)\le \beta(\alpha)m+o(m),\qquad
                         \beta(\alpha)\longrightarrow0,             \tag{2}
\]
by diagonalization. Second, all fixed-radius balls at uniform rim sites have tight original degrees by [the induction in the earlier proof](mixed_rim_access.md#3-consequences-of-failure). At radius zero use the trivial paths. After bounding all earlier degrees by K except at a small fraction, each remaining candidate approaching a site above \(D>K\) in at most \(r+1\) steps has bounded congestion up to its last site. Greedy thinning uses only a fixed factor depending on \(r,K\). Apply the second line of (1) at \(r+1\).

## 2. Adjustable paths and the cut order

Let \(a(d)\) be the largest packing of fully vertex-disjoint C-ears of at least d logical edges each containing at least one nonbare slot. Under the **first** line of (1) alone,
\[
                           \lim_{d\to\infty}\limsup_i a(d)/m_i=0.       \tag{3}
\]
This is the first paragraph of [the long-ear argument](mixed_rim_access.md#4-tight-logical-lengths-of-all-disjoint-ears). Along any contrary growing d the score ladders and middle test leave a positive fraction in separate off-rim components after deleting \(o(m)\) sites S. Each component touches S. Use a path from one matched tip through the component to its first S hit, independently in each component. These are simultaneous approaches to S, contrary to (1).

We give a replacement for the degree and common-prefix steps of that argument. Fix an arbitrarily small \(\alpha>0\).

* Choose d large but **fixed** so that \(a(d)\le\alpha m\) eventually. Next choose D sufficiently large to have \(\mu_d(A,Y_D)\le\alpha m/(d+1)\) eventually. The order of choices matters.
* Take a maximal family counted by this last access and put **all** its sites in X, together with both marker ends. Then \(|X|\le\alpha m+2\). In \(F_0=G-X\) put \(A_0=A-X\). Every site at intrinsic distance at most d from \(A_0\) in \(F_0\) has original degree at most D. Otherwise a new path, possibly trivial, of at most d edges avoids the whole chosen family, contradicting maximality. Consequently this neighborhood P has \(O_{d,D}(m)\) sites. No estimate is asserted on the degrees of X or the deeper sites.
* In \(F_0\) subdivide once each nonbare logical edge whose **both** ends are at distance at least d from \(A_0\), and mark its added site. This is a topological operation only. Every simple marked \(A_0\)-path between distinct terminal sites with no further \(A_0\) visit gives a proper original C-ear with a nonbare slot and at least d logical edges. It cannot use a C edge since both ends of any surviving C edge are terminals, and a marked path is not an isolated C edge. Its length lower bound uses the original distances before subdivision. Thus by [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3) one can hit all such paths at cost at most \(2a(d)\) sites. Replace a cut subdivision site by either actual end, retaining a set S in \(F_0\) with \(|S|\le2\alpha m\).

Put \(L=X\cup S\). In \(G-L\) take the induced [return core](r2.md#the-return-core-and-a-separator-lemma) Q of \(A-L\), including isolated terminals. Every edge of Q lies on some simple path between different surviving terminals. Split such a path at successive terminal visits. Any marked edge on it would give an unhit tested passage. Hence **every nonbare edge in Q has both endpoints in P**. Indeed at least one end has distance strictly below d in \(F_0\), and the other is adjacent to it there.

## 3. Retain the second cut, with its edges

Use this step for **any** deletion L containing the marker ends and with many surviving C sites. In the surviving return core Q let Z consist of both

* every joint of a component off Q in \(G-L\), and
* every Q site with a neighbor in L.

Every hanging component has just one joint. It touches L, else the original 3-connected completion would separate it by its joint alone, since the two ends of the omitted marker are in L. A linkage in Q to distinct Z sites extends to L by actual separate arms. Use a direct step when possible or one path through a hanging component to its first L visit. Different hanging components have their own joint, so the extensions are private except at the final L sites. The initial linkage starts at different surviving A sites. This proves
\[
                         \lambda_Q(A-L,Z)\le\mu(A,L),
\]
with ordinary vertex linkage on the left, allowing trivial paths. Take a vertex cut \(W\subset Q\) of size at most \(\mu(A,L)\) by Menger, allowing endpoint deletions. Take U equal to the union of the components of \(Q-W\) meeting \(A-L-W\).

Every U vertex has every original neighbor in \(U\cup W\), since it is not in Z. Any original C-ear avoiding \(L\cup W\) is wholly in U, because it is an actual surviving terminal path. Thus the price of protecting all those ears is measured in **cut sites**, not their degrees. In particular we can include only \(W'=W\cap\partial_G U\) alongside U. Here \(\partial_G U\) is the set of outside vertices, so \(W'=\partial_G U\).

Return to L from §2. In the induced graph on \(U\cup W'\) mark all of \(W'\) and all sites of P present there. All remaining vertices have their entire original stars in Q. Remove every nonbare edge. By the conclusion of §2, only marked sites can lose an incidence. Thus this is an actual bare subgraph with the required three-neighbor test off the marks, using the original completion with its marker. Apply [bare loss](embedded_loss.md), padding by at most three marks if necessary. We obtain
\[
                    |U|\le C(1+|W|+|P|)=O_{\alpha,d,D}(m).       \tag{4}
\]
The hypotheses concern the neighborhood of *every* unmarked subset. Each original neighbor is indeed retained whenever an unmarked site is involved. No deletion of slots with just one unmarked end was needed. Marking all of W has no cost proportional to its degree.

For a matching of C-ears each of length at least R, at most
\[
                  |L|+|W|+\frac{|U|}{R}
\]
members are possible. Disjointness includes the tips. At this fixed \(\alpha\), the first two terms divided by m sum to at most \(3\alpha+\beta(4\alpha)+o(1)\). Take the upper limit in the sequence then let R grow, using (4). Send \(\alpha\) to zero. This proves
\[
        \lim_{R\to\infty}\limsup_i
        \frac{\text{largest matching size for logical lengths at least }R}{m_i}=0. \tag{5}
\]
The bounded-order constant in (4) has no required dependence on the two tolerances other than finiteness after fixing the first one.

## 4. A fresh region for conditional fragmentation

The region of §3 was only used to count ears. Its deep vertices need not have bounded degree. Make a new choice after (5).

Choose any small \(\alpha>0\). Fix R large so that matchings of C-ears of length at least R have size at most \(\alpha m\) eventually. By the fixed-ball tightness following (1), choose D so the set B of rim sites with some degree above D in their original \((R+1)\)-ball has at most \(\alpha m\) sites eventually.

In \(G-B\) take **intrinsic distances from \(A-B\)** and use as T a [marked-path transversal](https://arxiv.org/pdf/2009.12230v2#page=3) for the distance-at-least-R test with terminals \(A-B\). Every tested terminal path is an original C-ear of at least R logical edges, because a deleted rim site cannot be visited. Its packing number is at most \(\alpha m\), giving \(|T|\le2\alpha m\). Take
\[
                         L=T\cup B\cup\{\text{marker ends}\}.
\]
Use Q and then \(W,U,W'\) of §3 at this cut. In Q every vertex is either a surviving rim terminal or lies on a surviving C-ear missing L. Such a terminal path with no internal surviving rim site in \(G-L\) could not have met any additional terminal of \(G-B\), since those removed subsequently are absent. Consequently each Q vertex is within R steps, in \(G-B\), of a **good** terminal in \(A-B\). This terminal may later be removed in T, which is harmless. Measuring distance before removing B instead could have selected a high-degree approach to a bad root.

Thus every site of \(U^+=U\cup W'\subseteq Q\) can be assigned to a good rim site by a path of at most R steps through sites of original degree at most D, including both ends. Assign rim sites to themselves. Every site of \(U^+\) itself has original degree at most D. Assignment multiplicity is bounded by \((D+1)^{R+1}\) and \(|U^+|=O_{\alpha,D,R}(m)\). The count of marks \(W'\) and omitted rim sites is at most \(|L|+2\mu(A,L)\), arbitrarily small on scale m by (2). Neither this charge nor the coefficient on marks in [fixed-cap fragmentation](finite_component_lines.md#2-fragmentation-at-a-fixed-true-cap) depends on D or R.

## 5. Conclusion

The bank of two colors of [mixed rim access §3](mixed_rim_access.md#3-consequences-of-failure) follows from the tile estimate there and (2). By (5) we may retain linearly many of those vertex-disjoint crossings at bounded logical length. For the local transfer use [§6 there](mixed_rim_access.md#6-local-transfer-and-the-contradiction) with these new regions. All needed qualifications hold. Fixed-radius balls are tight, bounded-degree assignments in the original graph exist, and the cost of the missed rim and the boundary can be made arbitrarily small before the final price cap is fixed. All sites in each U lie at bounded distance from the original rim. This gives the same no-hanging and price-barrier conclusions. The positive-probability two-color event has finite visible slot prices and finite mean line price. The conditional flags, two-level argument and physical lift therefore force only one visible line on that event, a contradiction.

This proves the alternatives. All order and connectivity comparisons are the original ones in the cited line argument. The cuts do not impose a degree bound at an unretained terminal or at an off-rim label shared by infinitely many possible approaches.
