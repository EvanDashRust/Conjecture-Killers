# Independent review of the 2811 comparison in a truncated-degree core

I find the proposed implication valid, conditional on the written [stable modulus theorem](stable_expander.md) and [prescribed-anchor construction](prescribed_anchors.md). This note gives a proof of the transfer with smaller dependency requirements. There is no use of a growing one-defect minimum. No Lean certificate of this extension is claimed.

Let W be nonempty in a finite simple graph, \(J=G[W]\), \(n=|W|\), and put
\[
 b(U)=\sum_{u\in U}(3-\min(3,\deg_{J[U]}u)),\qquad
 f(s)=s/(100\log_2(2s)).
\]
Assume \(b(W)\le f(n)\) and \(b(U)>f(|U|)\) on all nonempty proper subsets of W. Only these inequalities are needed, so inclusion-minimality suffices. Assume also that every nonempty simple graph of order at most 2811, minimum degree at least two and at most one bivalent has a simple dyadic cycle. That last comparison is conditional and has not been established by enumeration. A dyadic here is a power of two at least four.

**Conclusion.** For all sufficiently large n, J contains a simple dyadic cycle. Equivalently there is an absolute threshold above which a qualifying minimal W with dyadic-free J implies a one-defect obstruction of order at most 2811, hence an unrestricted counterexample of order at most 5621. At an order minimum among unrestricted counterexamples of order greater than 5621, the obstruction alternative is impossible. The resulting ceiling on n is unevaluated and concerns W only. An arbitrary finite host can still have a bounded core.

## 1. Expansion and the stable graph

Suppose J dyadic-free. It has minimum degree at least two for large n. Deleting a site of degree at most one lowers b by at least one, whereas \(f(n)-f(n-1)<1\). Write Z for the bivalents and \(L=\lceil\log_2(2n)\rceil\), so \(|Z|=O(n/L)\).

For \(S\subset W,\ x=|S|\in[1,n/2]\), take its outside neighbors Y and write \(y=|Y|\). For \(y\le x/2\), strict minimality gives
\[
        f(x+y)+f(n-x)< b(S\cup Y)+b(W-S)\le b(W)+6y .
\]
Only vertices of Y can cost extra, by at most three in each of the two sets. The left side minus \(f(n)\) is at least
\[
 \frac{x}{100}\left(\frac{1}{\log_2(3x)}-
                     \frac{1}{\log_2(2n)}\right)
       \ge\frac{x\log_2(4/3)}{100L^2}.
\]
Thus \(R=100L\) gives vertex expansion at least \(R^{-2}\), also when \(y>x/2\). For sufficiently large n we have \(n\ge R^{1000}\).

Use the stable theorem on J. Denote its induced physical graph by E, its anchors by A, its skeleton by T, and put \(Q=W\setminus V(E)\), so \(|Q|\le R^{325}\). Denote the stable modulus by H and the potentials by \(\phi\). By [the cycle conclusion](outside_residues.md#fixed-returns-and-the-cycle-spectrum), H must have a nontrivial odd factor. Otherwise there is a dyadic multiple of H in the stipulated interval. Every path in E between different anchors has price divisible by \(g=H/\gcd(H,2)\), by the order-two potential rule. In particular no two anchors are adjacent, and even a price-two path between anchors is impossible.

The off-anchor pieces comprise all slot interiors with their hanging parts and the hanging components at anchors. Each has size \(O(R^2)\). Within E its only outside neighbors are at most two anchors. Distinct pieces are disjoint. A nonempty union of branches at the same anchor may also be a single piece. Every T link has nonempty interior by the absence of unit links. A direct derivation of this decomposition without SPQR is in [the skeleton review](trunc_skeleton.md).

## 2. The exact charge at three equal label sets

Mark all vertices in E that belong to Z or have at least two neighbors in Q. The second group has size at most \(\binom{|Q|}{2}\), since two choices of the same unordered pair would form a square. Thus the total mark count is \(O(n/L)+O(R^{650})\).

For a piece P of size s let d count its marked sites. Record the set \(Q_P\) of all neighbors in Q of *unmarked* sites of P. In particular \(|Q_P|\le s\). For any chosen family of pieces include all their sites, and \(Q'=\bigcup Q_P\). Include also exactly those of their neighboring anchors with at least two incident edges into the chosen sites. Denote the resulting subset of W by U. Let \(Q_1\) count the vertices of \(Q'\) occurring for fewer than three different chosen pieces. Then
\[
  \sum_P |P|\le |U|\le\sum_P (|P|+2)+|Q'|,\qquad
  b(U)\le\sum_P(3d_P+2)+3Q_1 .                               \tag{1}
\]
Indeed each marked site costs at most three. Every unmarked piece site had degree at least three in J and keeps all its incidences except possibly those to omitted anchors. For each distinct anchor an omission loses just one incidence, or its inclusion costs at most one in deficit. There are at most two anchors per piece. A label used in three pieces has at least three distinct neighbors in the union and costs zero. These are bounds on the actual induced subgraph. Extra retained edges can only improve the bound.

Take \(A_0=\lceil\sqrt L\rceil\). For \(2809\le s<A_0\) call a piece light when
\[
               3d+2 < \frac{s}{100\log_2(6s)}=\frac{f(3s)}3.
\]
At each fixed s and \(Q_P\), there are at most two light pieces. Otherwise three give \(Q_1=0\) and a proper U of order at least \(3s\) with \(b(U)<f(3s)\), impossible. The total number of vertices in light pieces in this range is at most \(2A_0^2(1+|Q|)^{A_0}=2^{o(L)}=o(n)\). For every nonlight piece \(d\ge1\) since \(f(3s)>6\). The exact comparison is \(2^{8425}>16850^{600}\), and \(3\cdot2809>8425\). Hence
\[
                     s\le500d\log_2(6A_0).
\]
Summing this over disjoint pieces costs \(o(n)\).

For \(A_0\le s=O(R^2)\), use instead \(3d+2<s/(100000\log_2 L)\) as the light condition. There cannot be \(L^{400}\) such light pieces. Their U would have order at most \(L^{403}\) for large L, with \(3Q_1\le3R^{325}\) negligible compared with \(\sum s/\log_2 L\). Thus
\[
              b(U)\le \frac{2\sum s}{100000\log_2 L}
                    < \frac{\sum s}{40400\log_2 L}\le f(|U|).
\]
The surviving light pieces have total polylogarithmic order. Every other such piece has \(d\ge1\) eventually since \(A_0/\log L\) diverges. Consequently \(s\le500000d\log_2 L\), again summing to \(o(n)\).

Finally pieces of size at most 2808 containing a mark have total order at most 2808 times the mark count. In all, off-anchor sites outside **good pieces** cost \(o(n)\), where a good piece has at most 2808 sites and no mark.

## 3. A linear anchor count using only squares

Here even the hereditary edge bound can be avoided. Each good piece offers a power path between different actual exterior vertices in \(A\cup Q\), with all interior sites in the piece. If any site has two distinct exterior neighbors, use those two edges, of total price two. Otherwise fold the exterior endpoints to a single vertex, retaining all edges from the piece to those endpoints. This graph is simple. With no exterior edge use the piece alone. With one exterior edge prune the new leaf, leaving at most one bivalent. These two cases violate the 2811 comparison since the resulting graph is physical. In the remaining case the folded vertex has degree at least two, all original vertices are full, and the graph has order at most 2809. A forced dyadic uses the new vertex, and its two used incidences must come from distinct actual endpoints. Equal endpoints would already give a simple physical dyadic. This proves the assertion.

The endpoints cannot both be anchors by divisibility by g. For each fixed power price p, choose one such opening for each piece assigned that price. These choices have disjoint interiors missing all endpoints. No two endpoint pairs agree since the two paths would give a dyadic \(2p\). The projected simple graph has no square since that would lift to a dyadic \(4p\). At most \(\binom{|Q|}{2}\) projected edges are within Q. For anchor-to-Q edges with degrees \(d_a\) on A one has
\[
       \sum_{a\in A} d_a
          \le |A|+\sum_{a\in A}\binom{d_a}{2}
          \le |A|+\binom{|Q|}{2}.
\]
The last inequality again uses just absence of squares. There are a fixed number of possible p, so all good pieces together have order \(O(|A|+|Q|^2)\). This gives \(|A|=\Omega(n)\).

## 4. Avoiding labeled isomorphism types

Only \(o(n)\) links of T have bad interiors. A maximal matching of good links has size \(\Omega(n/R^2)\). If its endpoints already cover a quarter of A this is immediate. Otherwise at least half the anchors are neither matching endpoints nor incident with bad links. Choose \(\lfloor|A|/2\rfloor\) of them. All incident links at each chosen anchor are good, so even a neighbor incident to a bad link must be matched or the matching would extend. The chosen anchors are independent and their entire T boundary lies among the matching endpoints. The skeleton expansion gives the bound.

For a matched link retain its two anchors, its slot interior and the hanging components at the interior vertices, together with all label edges from those interior sites to Q. Here fold **Q only**, leaving the anchors as two separate roots. The graph is simple since each internal site sees at most one Q label. A dyadic in this fold opens to a path between different Q labels with all internal sites in the slot **including possibly its roots**. Equal endpoints or an internal dyadic would already violate physical avoidance. The number of matched links with such a failed fold is \(O(|Q|^2)\), since the folded graphs have order at most 2811 and two openings for the same unordered label pair and price would close a dyadic. The matching ensures disjointness even at roots. Discard these links.

Thus at least one good link exists, implying \(H\le2(2808+1)=5618\), since H divides twice every price between its roots. On each retained link use the [direct spoke proof](bounded_spoke.md) with \(s=2808\). The actual through graph is 2-connected upon adding its root edge. The through prices satisfy the stable congruence, and all nonroot sites retain degree at least three counting label incidences. We obtain a path P, an internal position i and a power spoke of length a to an actual label q, missing P after its start and satisfying \(2a\ge2^{v_2(H)}\).

If Q is empty the existence of even one such spoke is already impossible. Otherwise order the roots x,y of each link. It suffices to retain the record
\[
                         (q,\phi(x),\phi(y),|P|,i,a).
\]
The number of records is \(O(|Q|)\), with an absolute constant, since all numeric entries are bounded. In particular there is no need to preserve other label names, the order of unrelated high degrees, or an isomorphism class. Some record occurs on more than \(R^{10}\) matched links for large n.

## 5. Exact physical closure

Select two equal-record links e,f with \(T-e-f\) 2-connected as in [the skeleton review](trunc_skeleton.md#choosing-two-links). From x of e use the prefix to its recorded position, follow its spoke to q, take the reverse spoke of f, then the suffix in f to its y. This is one simple path of price \(|P|+2a\). Its only vertex outside E is q, used exactly once. Its internal E sites lie in the two private slot interiors, never at an anchor. Delete those interiors for the return, costing at most 5616 sites. In the remaining graph, even after deleting a further vertex, all surviving anchors remain connected. A lost slot site disables at most one further T link, a lost anchor deletes just that anchor, and \(T-e-f\) is 2-connected. The anchor count and physical expansion put this connected set in the majority component. The endpoint test therefore holds.

Since \(|P|\equiv\phi(x)+\phi(y)\pmod H\) with \(2\phi=0\), the required cycle residue in [the outside-return formula](outside_residues.md#fixed-returns-and-the-cycle-spectrum) is \(2a\bmod H\). The latter is a power divisible by the two-part of H. Take \(p=2a\cdot2^{jt}\), where t is the multiplicative order of two modulo the odd part of H, at most 5618. Choose the first j with \(p\ge R^{40}+|P|+2a\). The fixed ratio between consecutive choices and \(n\ge R^{1000}\) give \(p-|P|-2a\le n/R^{14}\) eventually. Hence the stable theorem supplies a physical simple return of exactly that length off the indicated interiors, closing a dyadic in J. This proves the implication.

The 2811 comparison is used only on the graphs listed in §§3–4 and the local spoke proof. In particular the fold of all exterior contacts in §3 and the fold of Q alone in §4 serve different purposes. Treating either folded vertex as an actual label without the stated openings would be invalid.

## Controls and scope

The [checker](check_trunc_review.py) tests the exact logarithmic threshold by integer powers, the noncrossing bounds on the nine relevant dyadic scales, 2,000 local deficit examples, and four two-round skeleton fixtures. These are checks of the structural and arithmetic steps only. The [receipt](check_trunc_review.txt) does not claim a verification of the small graph hypothesis or the full asymptotic proof.
