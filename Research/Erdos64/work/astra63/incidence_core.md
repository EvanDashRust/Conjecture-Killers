# A core using actual incidence losses

This is a written reduction, in response to Ra Fangtang's [large-girth theorem](https://hexagonmath.org/pdf/2612.07229v1) and Vivian's independent notes (especially passes 110, 114, 115, 133 and 134). Use of those ideas here does not attest the rest of the notes. I use Fangtang's pruning and reservoir ideas and Vivian's physical weighted theta and central skeleton. I change the core criterion and use a local folded-branch test instead of a global residue frame. No reliance on a girth bound. No Lean verification of this extension.

Take X finite simple dyadic-free, Z including all sites below degree 3. For a nonempty set U let
\[
 r(U)=| (Z\cap U)\cup\{v\in U:N_X(v)\not\subseteq U\}|,\qquad f(t)=t/(100\log_2(2t)).
\]
Thus a vertex losing ten incidences counts **once**, even if its remaining degree is high. Choose W inclusion-minimal with \(r(W)\le f(|W|)\), when there is one. Put \(J=X[W], n=|W|, L=\lceil\log_2(2n)\rceil\). This definition differs from both truncated degree and counting edges. The conclusions below involving \(n\to\infty\) refer to arbitrary sequences, with no growing global minimum presumed.

### Expansion

J is connected by summing the inequalities for its components. For \(S\subset W\), \(1\le x=|S|\le n/2\), write \(Y=N_J(S)\setminus S\), \(y=|Y|\). If \(y\le x/2\), the two proper sets \(S\cup Y, W-S\) obey
\[
 f(x+y)+f(n-x)<r(S\cup Y)+r(W-S)\le r(W)+2y.
\]
Indeed away from Y there is no extra loss. Since \(n\ge 2x\), the left side minus \(f(n)\) is at least
\[
 \frac{x}{100}\left(\frac{1}{\log_2(3x)}-\frac{1}{\log_2(4x)}\right).
\]
Thus J has vertex expansion \(\nu=c/L^2\) for an absolute \(c>0\), also in the easy case \(y>x/2\). Here and below vertex expansion bounds the number of distinct external neighbors from below by the expansion times the size for sets up to half order.

For any fixed polynomial in L, deleting at most that many sites leaves an induced graph E of expansion \(\nu/2\) after deleting at most another \(2|P|/\nu\) sites, where P is the initial deletion. Indeed repeatedly discard sets of at most half remaining order with external boundary below \(\nu/2\) times their size. For the discarded union D, the original boundary lies in P and the union of those small boundaries, hence \(|D|\le 2|P|/\nu\) while \(|D|\le n/2\). Each next removed set alone has original boundary at most \(|P|+|D|+\nu |S|/2\) and size at most \(n/2\), so is polylogarithmic as well, proving the induction for large n. The argument applies again inside any such expander with its own parameter. The diameter there is \(O(L^3)\) by growing balls.

### Counting small sides without a degree cap

Let E be such an induced expander of order \(n-O(L^a)\) for fixed a and put \(Q=W-V(E)\). Consider **any disjoint** family of nonempty site sets \(P_i\) in E of order at most \(C L^2\), each having at most two actual neighbors outside it in E. Let \(D_0\) be the sites counted by \(r(W)\), and add to it the sites in E adjacent to at least two vertices of Q. The latter cost \(O(|Q|)\). Indeed choose two such neighbors per site. The projected pairs form a simple graph by square exclusion, and a dyadic cycle of pairs would lift to a simple dyadic of twice the length. Use the hereditary linear edge bound for dyadic-free graphs as in [the hub argument](many_hubs.md).

Then all but \(o(n)\) **sites** of the family belong to pieces of order \(<s_0\), disjoint from \(D_0\). Here \(s_0\) is an absolute constant independent of a and C. To see this let \(s_i=|P_i|\), \(d_i=|P_i\cap D_0|\). For any selection I, put together its pieces, their E neighbors and all their Q neighbors Q'. At every site of its pieces outside \(D_0\) this union has the full X star. Hence if the union is proper in W,
\[
  f(\textstyle\sum_{i\in I}s_i)
       <\sum_{i\in I}(d_i+2)+ |Q'|.                       \tag{1}
\]
Here use only Q neighbors of sites outside \(D_0\) if necessary. There are at most \(s_i\) per piece. This last observation replaces the use of degree saturation at repeated high vertices in Fangtang's small-set proof.

For clarity use \(A=\lceil(\log_2 L)^2\rceil\), increasing n as needed. For \(s_0\le s<A\), call a piece light if \(d_i+2 < s/(10000\log_2(2s))\). For fixed s and identical Q neighbor set as above, fewer than \(k=\lceil10^4\log_2(2s)\rceil\) light pieces occur. Otherwise take k of them. Their union with the neighbors has order at most \(k(s+2)+s<n\). The right side of (1) is at most \(2ks/(10^4\log_2(2s))\), impossible since \(\log_2(2ks)\le 3\log_2(2s)\) for large \(s_0\). There are only \((1+|Q|)^{O(A)}=n^{o(1)}\) choices. Other pieces in this range satisfy \(s_i\le 2\cdot10^4\log_2(2A)d_i\) by taking \(s_0\) large.

For \(A\le s_i\le C L^2\), take \(b>a+5\) a fixed integer, and now use the lightness test \(d_i+2 < s_i/(10^4(b+4)\log_2 L)\). Fewer than \(\lceil L^b\rceil\) light pieces occur. Otherwise take that many. The union has polylog order, the logarithm in (1) is at most \((b+4)\log_2 L\), and \(|Q|=o(L^b/\log L)\), a contradiction. For the others absorb the 2 as before since \(A/\log L\to\infty\). In both size ranges summing the nonlight bound gives \(O_{a,C}(n\log L/L)=o(n)\). Finally pieces of order below \(s_0\) meeting \(D_0\) cost \(O(s_0|D_0|)=o(n)\).

### A second useful consequence of minimality

For any fixed R the number of disjoint pieces of size at most R with a common **bounded** set of E anchors, all full outside the pieces only to those anchors and Q, is at most polylogarithmic. Use (1) with the actual union of anchors in place of \(2|I|\) and no defects. A large enough polynomial number of pieces would already give a proper set violating minimality. This argument alone is not a linear bound in the number of arbitrary anchors.

### A linear skeleton with fixed-size tests

Suppose now that every nonempty finite simple graph of order at most \(K_0=100s_0+100\), minimum degree two and at most one bivalent contains a dyadic. This is an **assumption**. In applications with an actual one-defect minimum N it costs only \(K_0<N\). We never infer that such a test has been computed.

Use the following counting fact. Disjoint nonempty pieces of order \(<s_0\), with minimum degree three counting their incidence to a set Y of external sites and no missing required edges, number \(O(|Y|)\). One only needs every piece vertex to have three neighbors in its piece and Y combined. If a site sees two external sites we have a price-two opening. Otherwise fold Y to one vertex separately on each piece. A fold with no incident edge already contradicts the test, as does a dyadic-free fold, pruning the folded vertex first if a leaf. Thus each piece gives a power-price path between **distinct** external sites with interior in that piece. Equal actual ends would close a physical dyadic. At each of the boundedly many prices, parallel pairs and logical dyadic cycles are impossible as before. This proves the count. In particular no comparison on the order of a large subgraph of X is needed here.

Use a centroid block of E, with unit vertex weights in its block and cut-vertex tree, counting each site once (cut vertices at their own nodes, other vertices at their blocks). A cut-vertex centroid is impossible since each branch would have order at most half and hence \(O(L^2)\) by expansion. The small-side estimate would leave \(n-o(n)\) sites in bounded undamaged branches, impossible by the count with that vertex and Q. At a block centroid the same argument counts all attached components by their distinct block anchors and Q. Therefore the central block B is 2-connected of linear order. The total weight at any individual B vertex, including its attached components, is \(o(n)\) by the same count there.

Use the usual reduced SPQR tree of B, with weight at a B vertex including all attached branches and allocated to a single bag containing the vertex. At its weighted centroid each off-bag expansion, excluding both poles but including components attached to interior vertices, has E boundary in those two poles and weight at most half. This follows since the occurrences of every nonpole interior vertex are on that side of the tree. Its physical order is \(O(L^2)\). A parallel centroid is impossible by applying the count to its many separate interiors with just the same two poles and Q, after the small-side estimate. A polygon centroid is impossible by expansion. Indeed the alternating list of vertex weights and expansion interiors around it adds to the order of E with maximum item \(o(n)\). A consecutive stretch between two omitted vertices, omitting the branches at those vertices too, can have order between a quarter and a half, with outside boundary at most two. A single real edge cannot be central with these bounds.

Thus there is a simple 3-connected skeleton T. The off-skeleton pieces are its expansion interiors (with branches) and the separate components attached at skeleton vertices. All have E boundary at most two. Applying the small-side estimate once to this disjoint family, then the count with \(Y=V(T)\cup Q\), proves \(|T|=\Omega(n)\). Every edge is real or has an actual two-terminal expansion in B with disjoint interior, of order \(O(L^2)\) including its interior attachments. Only \(o(n)\) edges can have interiors of order \(\ge s_0\) or meet \(D_0\) in their interior pieces.

The skeleton has expansion \(\Omega(1/L^2)\). For any set S of at most half its sites and its external T boundary Y, enlarge S in E by its own branches and every incident edge interior with its branches. This has E boundary contained in Y. If the enlargement exceeds half, take instead the complement of the enlargement and Y. It also has boundary in Y and contains at least \(|T|-|S|-|Y|\) sites. These two tests give the bound. These uses of centroid decomposition and expansion adapt Vivian's passes 114–115. The fixed-order count via folds and the loss convention allow us to avoid any assertion that the whole induced subgraph is a smaller global comparison.
