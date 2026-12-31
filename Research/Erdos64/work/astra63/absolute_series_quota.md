# A bounded half-degree obstruction for every edge labeling

31 December 2026 UTC. A consequence of [the bounded-cycle principle with labels](absolute_window_edges.md#6-generalization-to-edge-labels-and-other-cycle-tests). No order comparison or maximum degree is required. The cutoff is unevaluated.

## 1. Formal data

Fix any finite field k of characteristic two, for instance the binary field. Use \(u=1+t\). Give each physical edge e any formal power series \(f_e\in 1+u k[[u]]\). On a simple cycle C of length j define \(P_C\) by
\[
    \deg_t P_C\le j,\qquad P_C(0)=0,\qquad
                  P_C(t)\equiv\prod_{e\in C}f_e\pmod{u^j}.
\]
This polynomial exists uniquely: take the truncated series in u and, if needed, add its value at \(u=1\) times \(u^j\). It is nonzero since \(P_C(1)=1\). This uses **full length precision j**, not the smaller projection rank of some individual cycles. The labels do not give physical edge lengths.

There are constants \(K,C_0<\infty\) depending only on k such that in every finite simple dyadic-free G of order n with d sites below degree three, for **every** such edge labeling, any edge set T meeting every cycle of length \(j\le K\) with
\[
                             2\deg_t P_C\ge j                     \tag{1}
\]
satisfies \(n\le C_0(d+|T|)\). In particular bounded cycles satisfying (1) have an edge-disjoint packing of size at least \((n/C_0-d)/K\). The chosen cycles may depend on the labels. No simultaneous witness for different labelings is claimed.

## 2. The argument

Call (1) the qualifying condition. It is visible from finite alphabets, using just the coefficients of degree less than j in u. Doubling the multiset of full labels squares the product, and \(P_C^2\) satisfies the defining requirements at length \(2j\), by characteristic two. Thus qualification is preserved. In applications where actual copies might differ at higher coefficients, retain their coefficients **through order \(2j-1\)** when choosing a common pattern. This gives the same doubled calculation.

Suppose first there is no qualifying cycle at any length. The [deletion identity](dyadic_slack_rank.md#2-the-deletion-identity) applies unchanged to these units. Namely, the sum over even supports of products of the assigned series vanishes to order at least the cycle rank r since every positive-order edge factor costs one or more and fewer than r edge tests have even affine-fiber counts. The odd decomposition count also holds over k. Replacing a cycle product by \(P_C\) costs order at least j, enough for the whole rank loss on deleting its edges. Thus the polynomial
\[
                        \sum_{\mathcal F}\prod_{C\in\mathcal F}P_C
\]
over edge-disjoint simple-cycle families has constant term one in t and vanishes to order at least r at \(t=1\). For some family \(\sum\deg P_C\ge r\). Consequently
\[
              2r\le \sum_{C\in\mathcal F}(|C|-1)
                  \le \sum_v\lfloor d(v)/2\rfloor-|\mathcal F|.
\]
The same inequality holds on each subgraph since the labels restrict and j is **independent of the ambient graph**. This excludes every connected example of minimum degree two with at most two bivalents. It pays for the removal of at most \(4d\) edges to maximum degree four, after which the three-neighbor condition away from the low sites follows by pruning any violating side. [The linear-loss proof](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere) therefore gives \(n=O(d)\), uniformly in the labels. This verifies the hypothesis of the bounded-cycle principle and proves (1) with the stated constants.

## 3. Integral and coherent binary weights

Take \(k=\mathbb F_2\), \(f_e=t^{w_e}\), using any integer weights, including zero and negative integers. More generally one may supply consistent residues of each \(w_e\) modulo all powers of two by defining the series modulo \(u^{2^a}\) as \(t^{w_e\bmod 2^a}\). These truncations agree since \(t^{2^a}=1+u^{2^a}\). Let \(D(j)\) denote the least power of two at least j. On each cycle let \(b_C\in\{1,\ldots,D(j)\}\) be the positive representative of the sum of weights modulo \(D(j)\).

Whenever \(b_C\le j\) one has \(P_C=t^{b_C}\). For \(b_C>j\) the degree of \(P_C\) need not equal that representative, but still \(b_C>j/2\). Hence one always has the same bounded-length packing conclusion for cycles satisfying
\[
                                2b_C\ge j.                      \tag{2}
\]
For one common integer weight w on all edges equality is impossible, since it would require \(2D(j)\mid (2w-1)j\). At \(w=-1\), dyadic avoidance gives \(b_C=D(j)-j\), and (2) is precisely the strict window in [the unweighted statement](absolute_window_edges.md).

This is a necessary obstruction to label certificates at the indicated precision. It does not show that a small graph passing or failing such certificates has a dyadic cycle. In particular [the local countermodels](edge_half.md) address a different, potentially weaker precision requirement. The argument above does not upgrade equality in (1) or (2) to strict inequality at arbitrary labels.

[Local arithmetic checks](check_spare_marked_pair.py) and [receipt](check_spare_marked_pair.txt) cover the polar residues, exceptional positions among bands and polynomial doubling in binary examples. They do not prove the graph reductions, projection or limit statements.
