# A rounded packing polynomial divisible to the full cycle rank

31 December 2026 UTC. Written argument with no minimum-order, connectivity or degree hypothesis. A family below is **edge-disjoint**. Its members are ordinary undirected simple cycles of a finite simple graph G. Vertex-disjointness holds at maximum degree three. Empty families are allowed. No family with a dyadic total is treated as a single cycle.

## 1. A necessary score near powers of two

Let \(D(j)\) be the least power of two **at least** j for \(j\ge1\), and \(s(C)=D(|C|)-|C|\). Put \(r=r(G)=|E|-|V|+c(G)\), with c the number of components including isolates. Then in \(\mathbb F_2[t]\)
\[
                    (1+t)^r \mid
          A_G(t):=\sum_{\mathcal F} t^{\sum_{C\in\mathcal F}s(C)}.       \tag{1}
\]
If G has no dyadic cycle then \(A_G(0)=1\), so there is an edge-disjoint family with
\[
                   \sum_{C\in\mathcal F}\bigl(D(|C|)-|C|\bigr)\ge r.    \tag{2}
\]
One can require the displayed score to occur an **odd** number of times. Moreover if \(r>0\), for each power of two \(p\le r\) the number of nonempty families with positive score divisible by p is odd. Indeed reduce (1) modulo \(1+t^p\) and take the constant term. The maximum in (2) and the divisibilities use all families, without a cap on the number of components.

Write \(M(G)=\sum_v\lfloor d(v)/2\rfloor\), bounding the total number of edges of a family by disjointness. In a connected graph of minimum degree at least two with at most one bivalent, \(2r>M(G)\). Thus some cycle in (2) has
\[
             \tfrac12 D(|C|)<|C|<\tfrac23 D(|C|).                 \tag{3}
\]
The same holds for a graph with at most two bivalents. Indeed \(2r\ge M(G)\), with equality allowed, and integer \(3|C|\) cannot equal \(2D(|C|)\). The degree calculation follows from \(d-2\ge\lfloor d/2\rfloor\) at \(d\ge3\), with loss one at degree two.

This score differs from [the two-part packing score](packing_valuation.md). For example a cycle just above a large power contributes almost its entire order to (2), even if odd. A cycle just below a power contributes one.

## 2. The deletion identity

Use Laurent polynomials at \(t=1\), or power series in \(1+t\), so negative integral exponents are allowed. For any integer weights \(w_e\) define \(w(U)=\sum_{e\in U}w_e\). Let \(Z_H=\sum_{U\text{ even in }H} t^{w(U)}\) where every vertex has even degree in U. Then
\[
                         (1+t)^{r(H)}\mid Z_H .
\]
Expand \(t^{w_e}=1+(t^{w_e}-1)\) edge by edge in this sum. To give a nonzero term, the indicated set of edges must occur in an odd number of even sets. Its coordinate tests on the binary cycle space must have full rank, since a nonempty affine fiber of positive dimension has even size. Hence at least \(r(H)\) factors vanishing at one are present. This includes weight zero and negative weights.

Each even set U has an odd number of decompositions into edge-disjoint simple cycles. For every even U and fixed edge e in U let \(a(U)\) count its simple cycles through e. For all even \(X\subseteq U\) containing e sum \(a(X)\). Each cycle C through e contributes \(2^{r(U-C)}\), odd only if \(U=C\), since \(U-C\) is even. For \(U=C\), \(a(U)=1\). Otherwise the sum is zero modulo two, \(r(U)\ge2\), and the number of proper such X is odd. Thus \(a(U)\) is odd by induction. Now the decomposition recurrence proves the assertion, also given by [the support product](support_trace_product.md#a-binary-code-identity).

Consequently \(Z_H=\sum_{\mathcal F\subseteq H}\prod_{C\in\mathcal F}t^{w(C)}\) over the families at hand. For a family W use \(H-W\) for deletion of **all its edges**, retaining vertices. Given replacement factors \(P_C\) write \(R_C=P_C-t^{w(C)}\). Expanding by the family W on which the replacement term is used gives
\[
                 \sum_{\mathcal F}\prod_{C\in\mathcal F}P_C
                     = \sum_W Z_{G-W}\prod_{C\in W}R_C.          \tag{4}
\]
Let \(\lambda(U)=r(G)-r(G-U)\). This is the projection rank of the binary cycle space onto the specified edge coordinates U. It is subadditive under unions. In particular
\[
                  \lambda(C)=|C|-c(G-C)+c(G)\le |C| .
\]
The possible loss is the **entire** cycle length. It is not always \(|C|-1\). A cycle whose deletion leaves a connected graph in a connected host has equality.

Whenever each \(R_C\) vanishes to order \(\lambda(C)\) or higher at one, every summand on the right of (4) vanishes to order r. For (1) take \(w_e=-1\), with \(P_C=t^{D(|C|)-|C|}\), so \(R_C=t^{-|C|}(1+t)^{D(|C|)}\). This proves (1).

If no dyadic occurs then every nonempty W contributes at order **greater** than r in this proof. Thus
\[
              [(1+t)^r]A_G(t)=\#\{\text{spanning forests of G
                  with one tree per component}\}\pmod2 .
\]
The bracket refers to expansion around \(t=1\). Indeed the leading term of \(Z_G\) is the parity count of bases of the cycle-space coordinates, each weighted by one since \(w_e=-1\). Their complements are the indicated spanning forests.

## 3. Signs, residual ranks and local violations

Choose arbitrary integer weights, and for each cycle C put
\[
             h_C=D(\lambda(C)),\qquad b_C\in\{1,\ldots,h_C\},
                     \quad b_C\equiv w(C)\pmod{h_C}.
\]
Then some edge-disjoint family has \(\sum b_C\ge r\), without a cycle restriction. In (4) take \(P_C=t^{b_C}\). The correction is zero or divisible by \((1+t)^{h_C}\), and the constant coefficient of the resulting polynomial is one. More generally choose any signed representatives modulo \(h_C\). If the Laurent polynomial is nonzero then the range of family sums has diameter at least r. One may also choose general polynomials divisible by t for \(P_C\), agreeing with \(t^{w(C)}\) modulo \((1+t)^{\lambda(C)}\), and use their degrees in the lower bound. All these conditions may be tested just for nondyadic cycles if arguing by contradiction.

For \(w_e=-1\) and dyadic-free G the residual-rank prices never exceed \(s(C)\), since \(s(C)\) is a positive representative. For \(w_e=+1\) on the same graph, every C with \(\lambda(C)\le D(|C|)/2\) has \(b_C\le |C|-D(|C|)/2<|C|/2\). Thus some cycle in the corresponding packing must have \(\lambda(C)>D(|C|)/2\) under the degree conditions of (3), although the two packings need not coincide.

The scores at arbitrary signs do not in general produce a dyadic. Even (3) allows lengths 5, 9, 10 and many larger lengths. A forbidden-degree instance would have to pass **all** the packing inequalities on its actual graph and its subgraphs. The finite tests in [the script](check_dyadic_slack_rank.py) and [receipt](check_dyadic_slack_rank.txt) verify sample identities only.
