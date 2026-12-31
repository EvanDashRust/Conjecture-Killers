# A moving internal degree test in one 2-connected block

31 December 2026 UTC. A variation of [the quantitative finite test](finite_role_reach.md) and [the weighted tail proof](marked_dose_tail.md). Repetition at a **single** label now incurs an extra cost. The cutoff grows more slowly than in the [connected case](order_growth_payment.md). All bounds are qualitative outside the indicated rates.

## 1. The outcome

For \(x\ge1\), write \(\ell_1(x)=1+\log x\), \(\ell_{j+1}(x)=1+\log\ell_j(x)\). Fix \(L\ge4,\ 0<\tau<1\), and set
\[
                   W(a)=L+\ell_3(a)^\tau,\qquad \rho=49/100.
\]
Choose any \(0<\varepsilon\le1/10\). There exist S,C,K such that a simple dyadic-free graph G with d low sites satisfies \(|G|\le C(d+|T|)\) whenever the edge set T meets all the following actual **2-connected** subgraphs B of order \(3\le a\le K\), with b bivalents in B. The alternatives are

1. \(b\le2\).
2. \(\rho\sum_{v\in B}(d_B(v)-W(a))_+\ge b+W(a)\).
3. \(a\le S\) and \(b\le\varepsilon a^{1-1/10000}\).

Here S can be chosen polynomial in \(L/\varepsilon\), independently of the final compactness step. In particular the last alternative is an initial finite exception; we do not discard it. The theorem also works using the constant threshold L and zero penalty only in that initial range and omitting the third alternative, if the initial range is enlarged using [fixed-threshold linear loss](concentrated_excess.md#2-bounding-order-if-1-fails-everywhere).

## 2. Finite projection at one or several labels

First work in the hereditary class avoiding outcomes 1 and 2 at every order. Carry out [finite role reach](finite_role_reach.md) through an order s in this class. The exceptional set can still have size
\[
                     |Y|\exp(O_{L,\tau}(\log^5(2s))).
\]
Here are precise changes to the output.

* The inequalities \(P\ge\rho t\) for t selected positions hold as stated whenever the selection uses at least two distinct actual labels. The equality pattern of the positions is included in each individual test.
* With one label, \(P\ge \rho t-(1+\rho)W(s+1)\) suffices and holds. If this case has \(t\ge3\) and \(P\le2\), or \(t=2,\ P\le1\), there is already a prohibited two-defect subgraph.
* The helper and private-class arithmetic is unchanged, as are the two and six distance exclusions.

The first directed graph, all the successful free-step tests and the six-step control argument of the finite proof do not use the cost premise. Consider the final grouping by determining label. We can assume \(t\ge2\). Let J in a pattern be the union of the selected marks and all paths between distinct such marks. As in [the through-core pruning proof](concentrated_excess.md#3-repeating-the-part-carried-by-distinct-labels), it is connected, its minimum degree is at least two counting the selected edges, and pruning to it does not increase P. Indeed a deleted one-contact piece pays at least one on its interior since its cost with the joint is at least two and the joint counts at most one. This uses that every nonbridge block has at least three bivalents. Each remaining joint can therefore pay for its possible increase of at most one. With just one label, a single such core with all its edges to that label is 2-connected, since every site is on a through path. Apply outcomes 1 and 2 there, proving the single-label assertions.

In a group with at most D reachable labels, separate the selections by any two distinct labels they contain, losing at most a factor \(D^2\). Keep p disjoint patterns together with their chosen selections all containing the same two labels. Remove from their selections the labels occurring on just one row, deleting all their incidences. This loses at most sD selected marks in total, increasing \(\sum(P-\rho t)\) by at most \((1+\rho)sD\). Use J separately on each reduced row.

The union of these cores with their remaining actual label incidences is **one** 2-connected graph. After removing a label, the other one of the two fixed labels connects all cores, and every remaining label sees a core. After removing a site inside a core, all labels are connected by the intact cores because every label occurs on at least two different rows. Each surviving internal site of the damaged core has an escape to a label on one of the two portions of its witnessing path; the preliminary deletion ensured every row retains two distinct labels.

For a failing row the original \(P-\rho t\) is at most \(-1/100\). In the union the bivalent count is at most the sum of the reduced P values plus D. The high-site term on the left of outcome 2 alone, measured on labels, is at least \(\rho(\sum t-D W(ps+D))\) with the reduced t. Thus p larger than a polynomial in \(D,s,L\) suffices to force outcome 2. This proves the required grouping estimate, with the same quasipolynomial overhead. No count of whole maps occurs.

## 3. Modified finite charge

Use the same local setting as in [finite mark charge](finite_mark_charge.md). Now
\[
                         T(U)\le C_0 W(s+1) Z(U)               \tag{2}
\]
for graphs of order at most s. The bound on the **number of links** on a clean chain in §4 of that proof remains absolute.

Indeed a terminal block's bivalent marks except the joint cannot have one label, since joining that one actual label would give at most two bivalents. Thus it again has exactly two helpers, with different actual labels. All tests with such a branch use the multiple-label pressure without change. This includes the finite-component and one-contact exclusion, the private spacing cases at strings and cycles, and the reduction to a path at large congruent modulus.

In [the block and chain estimate](finite_mark_charge.md#2-a-block-and-a-chain) the only losses are for a block or chain without a branch. In the block calculation, if its order exceeds \(3000(l+1)\), all the indicated direct marks have pairwise variation. Therefore their number is \(O(l+W(s+1))\) by §2 here. In the chain without a branch the same helper from the first nonbridge block works. The number of ignored positions in the first two blocks, and the possible private count on a bounded number of block indices, are now \(O(W(s+1))\). Even with the one-label version at the final selection the total is \(O(W(s+1))\). Every other local mark charge follows by the same block tree. This proves (2).

To check uniformity for clean links, each individual **nonadjustable** clean link has an absolute bound on its number of marks. With no branch it is a path of three edges by the directly marked zero-exception test. With a branch, (1) and (2) of the finite mark charge at \(E=2\) bound the number of marks on each actual block absolutely if it has a branch. A block without a branch and with two chain ends is **impossible** inside such a link, since directly marked interior bivalents give an adjustment. In this last assertion only nonbridge blocks are meant. The private indices in the chain-with-branch proof consequently each have bounded size, and so that proof gives an absolute total bound for the link. The full clean-link list uses only a test with a branch or two consecutive directly marked three-links. Thus the proof of the absolute number of links is unchanged.

## 4. Tail estimate

In [the weighted expanding piece](marked_dose_tail.md#3-a-marked-graph-with-the-local-tests) take \(S_*=M^{10000}\) for the pattern bound and \(B=B_0 W(S_*+1)\) for the coefficient in its score. This replaces the former constant B. All the expansion bounds work for large M since \(B=M^{o(1)}\) and the least size satisfies \(m>S_*\). In particular the intact sides have order \(O(BM\log(2BM))<M^2\), by comparing \(w/(1+\log(w+2))\) with \(O(BM)\). In the depth-first charge the path height h is absolute by §3. Thus the mark count increases only by the factor \(W(S_*+1)\) from (2) on defective sides and on the collections at special sites. The constants multiplying this factor do not depend on \(B_0\). This gives (4) of the cited note at the new B.

For the degree sums q after the same edge trimming, and \(M'=\lceil\exp(\log^6 M)\rceil\), the shell calculation therefore gives fixed \(c>0,\ A<\infty\) with
\[
       q(M')\le\max\{n/M,\ (1-c/W(M))q(M),\ A W(M)d\},            \tag{3}
\]
using \(W(S_*+1)=O(W(M))\). One may decrease c so the factors in parentheses exceed one half. Along the same iterated thresholds \(M_j\) one has \(\ell_3(M_j)=\Theta(j+1)\). Products of the factors from the start to step j are at most \(\exp(-c'(j+1)^{1-\tau})\) up to a constant, by summing their logarithms. The contribution of the \(n/M_i\) terms is at most a constant times n times this product, since removing the first i factors costs at most \(2^i\) and the numbers \(2^i/M_i\) are summable. The last term in (3) increases with the threshold. Consequently
\[
               q(D)\le C_1\big(W(D)d+n e^{-c_1\ell_3(D)^{1-\tau}}\big)
                                                               \tag{4}
\]
with positive constants allowed to depend on L and \(\tau\). This rate is independent of S in §1 and does not need outcome 3 excluded.

## 5. All-order density

Continue in the hereditary class with all three alternatives now absent at all orders. If \(a_i,b_i\) are the parameters of the nonbridge blocks of any graph H of order m and d low sites, the [ordinary block sum](concentrated_excess.md#2-bounding-order-if-1-fails-everywhere) gives
\[
                  \sum_i b_i\le3d,\qquad
                     \#\{i\}\le d,\qquad \sum_i a_i\ge m-3d .
\]
Indeed the number of vertices outside nonbridge blocks is bounded by the leaf and branch counts in the incidence forests, paying separately for tree components. At \(m\le S\), outcome 3 thus gives \(d>\varepsilon' m^{1-\gamma}\) with \(\gamma=1/10000,\ \varepsilon'=\varepsilon/10\).

For every set Z of vertices of H, shared-site accounting gives
\[
                   \sum_{x\in Z}d_H(x)
                         =O\big(W(m)(d+|Z|)\big).               \tag{5}
\]
The excess above the threshold within the blocks totals at most \((\sum b_i + d W(m))/\rho\) by absence of outcome 2. At each site in Z allow \(W(m)\) for a first incident block. Other incident blocks can be charged at most once per block by rooting the incidence tree and counting the parent block first whenever possible. All bridge incidences total \(O(d)\).

Use the minimum proof as in [the power-saving exception](power_initial_exception.md#2-the-first-minimum), successively with the low-fraction functions in the next display. At a least violation of \(d>mf(m)\) the expansion calculation, pruning and small-side count give a contradiction whenever
\[
 t\ge(\log m)^4,\quad t^{300}\le m,\quad
 t(f(m)-f(3m/4))\ge2,\qquad
 W(m)\big(m f(m)+t^{83}\big)=o(m f(4t+2)).                    \tag{6}
\]
The first comparison uses (5) for the pruned vertices. The last term ensures that the low sites with the neighbors of the deleted set are too few for the disjoint side count. Only a small enough fixed ratio in the last condition is needed.
\[
\begin{array}{c|c}
       f(m)&t\\ \hline
  \varepsilon' m^{-\gamma}&m^{1/1000}\\
  \alpha\exp(-\sqrt{\log m})&
            \alpha^{-1}\exp(2\sqrt{\log m})\ell_1(m)^5\\
  \alpha/\ell_1(m)&\alpha^{-1}\ell_1(m)^5\\
  \alpha/\ell_2(m)&\alpha^{-1}\ell_1(m)^5\\
  \alpha/\ell_3(m)^2&\alpha^{-1}\ell_1(m)^5
\end{array}
\]
Choose S beyond the large-order thresholds of the first row. It can be polynomial in \(L/\varepsilon\) since \(W(m)=O(L m^\theta)\) for every fixed \(\theta>0\), and the powers compared in (6) for that row are strictly separated.

For each subsequent row argue by contradiction as its own \(\alpha\) tends to zero, holding the preceding bound fixed with a positive coefficient. Orders must grow by the preceding bound. In row two \(t\le m^{2\gamma}\) eventually and the ratio \(f(4t+2)/f(m)\) grows at least exponentially in a positive multiple of \(\sqrt{\log m}\). In row three \(t\le\exp(2\sqrt{\log m})\) and that ratio is at least a constant times \(\sqrt{\log m}\). In rows four and five \(t\le\ell_1(m)^7\), giving ratios at least constant multiples of \(\ell_2(m)/\ell_3(m)\) and \((\ell_3(m)/\ell_4(m))^2\), respectively. Each dominates \(W(m)\) for fixed L. These bounds on t follow by substituting the preceding lower bound on d into \(d\le mf(m)\). The derivative comparison and remaining terms of (6) now hold in each row. Thus the last row has a valid fixed positive coefficient.

Finally if \(d=o(n)\), truncate at \(\Delta\to\infty\) growing sufficiently slowly in (4). The remaining low fraction is at most \(\beta=C_2\exp(-c_2\ell_3(\Delta)^{1-\tau})\). Minimize with threshold \(\beta+f(m)/2\) for the established last row. Then \(\ell_3(m)^2\ge \alpha/(2\beta)\), so \(\Delta=m^{o(1)}\). Use \(t=\ell_1(m)^5\) in [the second minimum](order_growth_payment.md#3-second-minimum-and-linear-loss). The varying part of this threshold has \(f(4t+2)/f(m)\to\infty\); this is exactly what the side comparison there needs. The maximum degree bound pays the touched sides, and the resulting contradiction proves all-order linear loss.

If using the optional fixed-threshold comparison at initial orders, the same proof starts with a positive \(\varepsilon'\) from the constant-threshold all-order bound instead. At the final passage to bounded subgraphs use [the 2-connected transfer](concentrated_excess.md#3-repeating-the-part-carried-by-distinct-labels). Repetition p times at two or more labels still costs just \(O(W(O(p)))=o(p)\) at each label, and the one-image error divided by the component order tends to zero in the last exhaustion. Both remaining inputs, all-order loss and the two-contact exclusion on bounded pieces, hold as shown. This proves §1.
