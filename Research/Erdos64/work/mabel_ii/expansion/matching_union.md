# Joining selected regions by a matching across the real cut

1 January 2027 UTC. This is an opposing expansion lower bound. It permits a second minimization over **unions of whole induced pieces**, including singletons. The price on that second cut is the size of a maximum matching in the physical edges across it. Repeated use of one vertex does not multiply the price. The internal expansion loss is a constant independent of the two orders, the number of pieces, the number of incidences and the two expansions. In particular the construction does not multiply the expansion of the pieces by a further small factor.

## 1. Local measurement

Take a connected graph G. For sites C put
\[
 B(C)=\{x\in C:N_G(x)\not\subset C\ \text{or}\ d_G(x)<3\},
                 \qquad b(C)=|B(C)|.
\]
This is an **inside** count. At any nonempty set U let \(\nu(U)\) be the size of a maximum matching between U and its complement in G. It is also the least number of vertices on either side together meeting all these crossing edges. For the latter fact, take alternating reachability from unmatched U vertices in the bipartite cut graph of a maximum matching. Unreached U sites and reached outside sites cover every edge and give one site per matched edge. This uses no relation between a matching in a quotient and disjointness in G.

Fix \(0<\gamma<1\), \(\rho=1-\gamma\), \(0<\lambda\le1/8\). Use a partition of G into cells. A cell can be a singleton. Each nonsingleton C must be inclusion-minimal among the nonempty sets for
\[
                  b(C)\le\lambda_C |C|^\rho,\qquad
                            \lambda_C\ge\lambda .                \tag{1}
\]
The coefficients can differ. In particular, take any disjoint list of such sets, and leave every other site a singleton. In (1) every proper nonempty subset of C must fail the same test; sets outside C do not matter. No connectivity is assumed on an open part. For the inspiration of counting defects in two induced children compare [Fuhong Ma, Lemma 2.1](https://arxiv.org/pdf/2612.42014#page=4). The contact estimate, rounding and matching criterion below concern physical stars and a different objective. No girth hypothesis is made.

Suppose \(C=A\cup T\cup D\) disjointly, with no A-to-D edge and \(a=|A|\le |D|\). Write \(q=|T|,\ k=|C|,\ \theta_C=\lambda_C k^{-\gamma}\). With \(c=1-2^{-\gamma}\),
\[
       \boxed{\quad c\lambda_C a^\rho\le2q,\qquad
                  |A\cap B(C)|\le q+\theta_C a\le (1+2/c)q.\quad} \tag{2}
\]
For \(a=0\) the needed estimates are immediate, including the singleton case. Otherwise the two induced subsets \(A\cup T,D\cup T\) are nonempty and proper. Off T they retain every original C incidence. The sum of their inside counts is at most \(b(C)+2q\), whence
\[
                 \lambda_C[a^\rho+(k-a)^\rho-k^\rho]\le2q.
\]
The bracket is at least \(a^\rho-a k^{-\gamma}\ge c a^\rho\). Just using \(D\cup T\) gives
\[
           \lambda_C(k-a)^\rho
                \le b(C)-|A\cap B(C)|+q ,
\]
and proves the second claim. Thus even when the small side contains many vertices, only a bounded number of contacts per cut vertex can be on that side. There is no corresponding bound on the number of edges at those contacts.

## 2. The union theorem

Take U inclusion-minimal **among nonempty unions of cells** for
\[
                             \nu(U)\le\lambda |U|^\rho .         \tag{3}
\]
It is always possible to start with the whole graph. One can instead start with any particular eligible union and minimize inside it. Put \(u=|U|,\ H=\lambda u^\rho\). Choose any minimum vertex cover Z of the cut edges at U. Use the actual induced graph
\[
                     W=G[U\cup Z],\quad w=|W|.
\]
Then \(u\le w\le u+H\le9u/8\). Any W site below degree three must be in Z or be below degree three in G. With \(c=1-2^{-\gamma}\) one has
\[
             \boxed{|\partial_W A|\ge c_1\lambda |A|^\rho
                       \quad(0<|A|\le w/2),\qquad c_1=c^2/100.} \tag{4}
\]
In particular \(\alpha(W)\ge c_1\lambda w^{-\gamma}\). Every neighborhood in (4) is in W. The claim also holds if every proper union has \(\nu(S)\ge\lambda |S|^\rho\) with equality permitted.

To prove (4), write \(A,T,D\) for the split of W at \(T=\partial_W A\), put \(a=|A|,\ q=|T|\). Suppose \(q<c_1\lambda a^\rho\), so \(q<a/16\). Each site in \(Z-U\) has its own different neighbor in U, by the maximum matching across the original cut. Indeed every minimum cover meets each matching edge in exactly one endpoint, with no spare sites. Counting these pairs on each side,
\[
        |A\cap U|\ge(a-q)/2,\qquad
        |D\cap U|\ge(|D|-q)/2\ge(a-2q)/2 .
\]
This is why the outside endpoints restored from Z cannot hide a large side in added sites alone.

Assign each entire cell of U to the larger of its A and D parts, breaking ties arbitrarily. Let E be the union of the strictly off-assignment sites in A or D, excluding T. In (2) take \(T\cap C\) on each cell. By subadditivity of the power \(\rho\),
\[
       c\lambda |E|^\rho\le2q,\qquad
                     |E\cap\bigcup_C B(C)|\le (1+2/c)q.          \tag{5}
\]
For singletons use zero on the left in each local count. Hence \(|E|\le a/16\) and the assigned unions \(U_1,U_2\) both have order at least \(a/4\). They are proper, even though neither was required to be connected.

Take as a common charge list L all T and the off-assignment contacts in (5), of order \(\le(2+2/c)q\). We claim
\[
                   \nu(U_1)+\nu(U_2)\le |Z|+2|L| .             \tag{6}
\]
Pay L in both cut covers. Every remaining edge between the two assigned unions would be a real intercell edge whose ends in U both obey their assignments. It would cross from A to D, impossible. Assign each site of \(Z\cap U\) to its own union. This pays all remaining cut edges from U to sites outside W, since their Z endpoint has to be inside U. Give each site of \(Z-U\) outside L to the union on its side of the split. Its remaining neighbors in U are contacts and could not be on the other side or misassigned. These two covers prove (6) even when one added outside site had neighbors in many cells.

Now \(\lambda(|U_1|^\rho+|U_2|^\rho-u^\rho)\le2|L|\) by (3) on proper unions and (6). The left side is at least \(c\lambda(a/4)^\rho\), contradicting \(q<c_1\lambda a^\rho\) since \(2|L|\le 8q/c\). This proves (4).

## 3. The actual block and the exponent

Let G be an ordinary minimum of order n or a one-defect minimum, each with its own actual order at most \(2N-1\). No assertion that the ordinary minimum is 2-connected is needed. Along any application with \(u\to\infty\), \(H\to\infty\), W has a 2-connected induced block K satisfying
\[
 \begin{gathered}
                 w-v=O_\gamma(w H^{-\gamma/\rho}),
                  \qquad v=|K|,\\
        \alpha(K)\ge(c_1/2)\lambda w^{-\gamma},\qquad
        d(K)\le H+1=o(v),\qquad d(K)\ll_\gamma \alpha(K)v.        \tag{7}
 \end{gathered}
\]
The hypotheses are uniform even if \(\lambda\) decreases with the graph order.

Take the usual incidence tree of blocks and physical vertices, each site adjacent to all its block nodes, and put unit mass only at physical vertices. A centroid cannot be a site for large H. Otherwise every component after its loss has at most half the vertices; grouping them gives a union of size between \(w/4\) and \(w/2\), contradicting (4) at a single exterior vertex. Use the centroid block. At each of its vertices x the combined group of all parts outside the block attached there has order at most \(w/2\). A nonempty group thus has order
\[
                         \le(c_1\lambda)^{-1/\rho}
                                      =O_\gamma(u H^{-1/\rho}).
\]
The group contains a W-low site, since otherwise restoring x and pruning it first if it is a leaf would give a one-defect test of order \(o(w)+1<N\), by \(w\le 2N-1\). The groups are disjoint, and W has at most \(H+1\) low sites. This proves the first line of (7) and excludes a bridge as the centroid block. A newly low joint in the block is paid by its own lost group. To transfer expansion, extend a subset of K by all groups at its sites. Its exterior is unchanged. If the extension exceeds half of W, use the opposite side off the exterior, whose size is at least the old subset size minus the exterior size. Thus the block inherits at least \(\alpha(W)/(1+\alpha(W))\), or the same expression at the lower rate from (4). Finally \(H\le u^\rho/8\), giving both low-count estimates.

For any fixed \(0<\gamma<a<1/2\), put \(T=\lambda^{-1/\rho}\). The [block-ratio exclusion](block_ratio.md) with its additional fixed-modulus hypothesis implies that on growing scales \(T\to\infty\) any such minimal union has
\[
                         u=o(T^{\rho/(a-\gamma)}).               \tag{8}
\]
Otherwise \(\lambda u^{a-\gamma}\) is bounded below, H diverges, and (7) gives the prohibited region. If a sequence of growing minimal unions had \(\lambda\) bounded below by a fixed positive constant the same contradiction applies. With the additional [strict inputs](expander_subquadratic_escape.md) one may instead take \(a=a_*\). This result is useful when the permitted unions have an independent lower order bound. A choice of singleton cells alone leaves the familiar gap from \(T\) up to \(T^{\rho/(a-\gamma)}\) in the ordinary case, except when the whole graph is already smaller. The proof does not presume that coarsening makes every small matching cut disappear.

## 4. Bounded contacts and large numbers of cells

The same argument works with **any connected cells of order at most T**, each with at most K distinct inside contacts, for fixed K and \(\lambda=T^{-\rho}\le1/8\). They need not be minimal. Indeed a nonzero small side inside such a cell needs at least one cut vertex. Thus \(\lambda a^\rho\le1\le q\), and lost inside contacts cost at most \(Kq\). Singletons still require nothing. In §§2–3 take for example \(c_1=c^2/(100(K+1))\). Both types of cells may be used together.

More generally the sufficient conditions on **each** cell are the two inequalities in (2) with \(c\lambda_C\) replaced by \(c'\lambda\) and \(1+2/c\) by any fixed C. They need only count actual inside contacts, and allow an isolated low vertex its own singleton cell. The lower constants in (4) and (7) then depend on \(\gamma,c',C\) alone. In particular room inside a cell can be measured in physical sites while its connections to other cells are measured by the vertices needed to cover crossing edges.

Suppose all cells have order between \(bT\) and T at fixed \(b>0\), satisfy the preceding conditions, and at least \(k_0\) cells are required before any union of k cells can have \(\nu(U)\le k^\rho\). Then the first eligible union for (3) has order at least \(b T k_0\). Combining with (7) gives
\[
 \alpha(K)\,v^a\gtrsim
                     k_0^{a-\gamma}/T^{1-a}                   \tag{9}
\]
for its actual large block when \(k_0\to\infty\). Thus **a local matching condition just through**
\(k_0\asymp T^{(1-a)/(a-\gamma)}\)
**cells suffices for the lower witness**. No assumption on matching cuts after this number or on the expansion of the entire graph is needed. For \(a<1/2\) the exponent of the required number can be taken arbitrarily close to one from above. For \(a=a_*>1/2\), using \(\gamma<2a_*-1\), it is strictly below one. The second statement is a transfer with the additional inputs in §3. Neither asserts a lower bound on \(k_0\) in a minimum.

The matching cut is necessary in this reduction. Merely counting many intercell edges is insufficient when they can all meet the same terminal. For example a star of singleton cells has cuts with unboundedly many incidence edges all covered by its one center. Conversely a lower bound on the number of vertex-disjoint **actual** crossing edges survives every contraction used for bookkeeping. All regions assembled by this theorem are induced on original vertices.

[Finite controls](union_check.py) and [receipt](union_check.txt) test assignments in real cuts, the incidence costs of suppressing actual paired nodes, and integer interval propagation after selecting the initial positions. The degree fixtures use diamond graphs with four-cycles to check the separate deletion implication. The interval fixtures use direct sums at small orders. None is claimed to realize all minimum hypotheses.
