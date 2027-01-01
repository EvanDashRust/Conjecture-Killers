# One physical tree decomposition with a superquadratic bag moment

1 January 2027 UTC. This gives a weighted test for the opposing lower bound. Unlike a test on one induced piece, individual test subgraphs may have a positive fraction of damaged sites. A single hub may belong to all tests. Only **pairs** of actual vertices will need a congestion budget.

## 1. Statement and dependency

Use the [full-star partition](expander_subquadratic_partition.md) at its exponent \(a=1/(2-\zeta)>1/2\), with the strict expansion inputs there. Let X be simple dyadic-free of order \(1\le n\le2N\), with d actual vertices below degree three. The cutoff N licenses comparison at orders strictly below N. For any fixed
\[
                    2<p<\frac1{1-a},\qquad \eta>0
\]
X has a tree decomposition with actual vertex bags B satisfying
\[
                   \boxed{\quad \sum_B |B|^p
                         \ll_{p,\eta} n+d^p n^\eta .\quad}          \tag{1}
\]
The right side is \(O_p(n)\) at either the ordinary or one-defect minimum, using for instance \(\eta=1/2\) and \(n\le2N-1\). It is also linear at any \(d=O(n^{1/p-\epsilon})\) with a fixed positive saving, choosing \(\eta\) accordingly. Thus every pair of co-occurring sites of a large bag can be charged a *growing* weight, and all of these charges together cost only linear order.

The proof uses only the following partition input, applied with inherited marks. On any current induced graph of order m with h marks covering all low sites, at \(2\le s<m\), delete Y containing all marks and group the remaining sites into interiors \(I_i\) with no intergroup edge. Their exterior sets \(A_i\) in this current graph satisfy
\[
    |I_i|+|A_i|\le s,\qquad
           |Y|+\sum_i |A_i|\le C_\epsilon
                  (m s^{-a}+h(m/s)^\epsilon).                    \tag{2}
\]
An exterior repeated at several children is paid at **every occurrence**. It would not suffice to know just a bound on \(|Y|\) in this proof. More generally (1) works for \(1<p<1/(1-a)\) given (2) at any \(0<a<1\). Thus the [sub-half input](expander_half.md) alone gives every fixed \(1<p<2\). We do not infer the strict superquadratic conclusion from that weaker input.

## 2. Recursing at externally chosen scales

Set \(\rho=1-p(1-a)>0\), \(0<\epsilon p<\min(\rho,\eta)/2\). Take \(C=\max(1,C_\epsilon)\) in (2) and \(A=2^{2p-1}C^p\). Choose an integer \(R\ge2\) so large that
\[
              Q=A R^{\epsilon p}\le\min(R^\rho/2,R^\eta).
\]
This R is chosen **after** the fixed partition constants. Let J be least nonnegative with \(2R^J\ge n\) and \(s_j=2R^{J-j}\), \(0\le j\le J\).

At depth j each active node has a graph of order \(m\le s_j\) with h marked vertices and \(l=m-h\) private vertices. Start on X with the d low vertices marked. At \(j<J\), split as in (2) at \(s=s_{j+1}\), using Y as a bag and each nonempty \(I_i\) with \(A_i\) as a child. Mark precisely \(A_i\) at the child. Every private vertex keeps its original X star and lies in only one current interior. Indeed parent marks lie in Y, and a child retains every neighbor of its private vertices. If \(m\le s\), simply carry the whole node to the next depth without adding a bag. At depth J take each whole current graph as one bag. Empty bags may be kept or suppressed. Below the root every active node has at least one private vertex.

This gives an ordinary tree decomposition. Edges between members of Y are covered in that bag, and every other edge occurs in some child. A site shared between children belongs to Y, and in every such child it is a mark and hence in the child's first bag. A private site passed without becoming a mark belongs to just one child. These facts inductively give connected occurrence sets, including across carried steps.

Put \(E_j=\sum h^p\) over the current nodes. At a split use \(D=|Y|+\sum_i|A_i|\), and at a carried node use \(D=h\). In either case
\[
                D\le C(l s^{-a}+2h R^\epsilon).
\]
Let \(M_j\) be the sum of bag sizes to power p added at this step. Using \(\sum l\le n\) and \(l\le Rs\),
\[
 \begin{aligned}
       M_j+E_{j+1}
       &\le\sum D^p\\
       &\le A R^{p-1} n s^{-\rho}+Q E_j.                       \tag{3}
 \end{aligned}
\]
In particular the marks may all go to a single child. No balanced distribution of damaged sites is used.

Since \(E_0=d^p\) and \(Q R^{-\rho}\le1/2\), both \(E_{j+1}\) and \(M_j\) are bounded by
\[
                  2 A R^{p-1} n s_{j+1}^{-\rho}+Q^{j+1}d^p.
\]
The geometric sums cost \(O_{p,\eta}(n+d^p n^\eta)\), since \(Q>1\) and \(R^J\le Rn\). The terminal bags cost at most \(2^p n\), also when \(J=0\). This proves (1).

## 3. Pair prices and the lower test

For each unordered pair of distinct physical vertices give the nonnegative price
\[
           c_{xy}=\sum_{B\supseteq\{x,y\}} |B|^{p-2}.
\]
The total price is at most half the right side of (1) with its constant. For every subgraph F, let \(w=1+\operatorname{tw}(F)\), where treewidth is measured by maximum bag size minus one. Restricting the decomposition to F gives one bag with at least w members of F. Hence, simultaneously for **all** F with \(w\ge2\),
\[
             \sum_{\{x,y\}\subseteq V(F)} c_{xy}
                    \ge {w\choose2}w^{p-2}\ge w^p/4 .           \tag{4}
\]
Pairs in (4) need not be edges. None are interpreted as paths. For any family \(F_i\) with \(w_i\ge2\) and nonnegative weights \(\lambda_i\),
\[
  \boxed{\quad
      \sum_i \lambda_i w_i^p
          \ll_{p,\eta}(n+d^p n^\eta)
          \max_{x\ne y}\sum_{i:\ x,y\in V(F_i)}\lambda_i .
        \quad}                                                 \tag{5}
\]
In particular at a minimum there can be only \(O_p(n/H^p)\) pairwise vertex-disjoint subgraphs of width at least H, or subgraphs intersecting pairwise in at most one site. They can overlap at one common high-degree site with no loss. Each can be heavily damaged, of arbitrary order, and need not be induced or connected.

A repeated pair is a genuine exception. For each i let \(D_i\) be a designated set of contacts inside \(F_i\). If pair congestion is at most one except on pairs with both ends in \(D_i\) on their counted occurrences, put \(r_i=(w_i-|D_i|)_+\). One witnessing bag still contains at least \(r_i\) private vertices. Among w selected vertices there are at least \(r_i(w_i-1)/2\) pairs with a private end. Therefore
\[
                   \sum_i\lambda_i r_i w_i^{p-1}
                              \ll_{p,\eta} n+d^p n^\eta .        \tag{6}
\]
This variant charges every occurrence of the same label paired to a fresh private site. A sharper form uses \(r_i\) equal to the minimum number of private sites among all w-subsets of F in a single bag, or counts private pairs at the actual witnessing bag. In particular if \(\lambda_i=1\) and private sites are disjoint and occur in no other member, then the number of width-H tests with at least \(\xi H\) private sites in every possible witnessing H-subset is \(O_{p,\xi}(n/H^p)\) at a minimum.

For example it suffices for the desired opposition, along any growing sequence of putative minima, to find \(\Omega(n/H^2)\) tests of width H at an unbounded H with pair congestion \(H^{o(1)}\). The same conclusion holds with arbitrary contact repetition if each test has at most \((1-\xi)H\) contacts and otherwise private sites, using (6). The [physical contact criteria](expander_reverse_width.md#3-contact-criteria-for-the-lower-witness) apply to each test separately. No comparison on the test orders, expansion of the individual subgraphs, or cap on their own low counts enters (4)–(6). This avoids paying all repeated defects as fresh damage on each separate width test. Finding this much weighted width is still a missing lower bound.

### Vertex congestion and pathwidth

For any fixed \(1<q<p\), the same decomposition gives
\[
   \sum_i\lambda_i(1+\operatorname{pw}(F_i))^q
       \ll_{p,q,\eta} (n+d^p n^\eta)
                        \max_x\sum_{i:\ x\in V(F_i)}\lambda_i .
\]
For treewidth at exponent p charge each x the sum of \(|B|^{p-1}\) over its bags, covering \(w_i^p\) on the witnessing bag. At order \(m_i\ge1\) recursive centroid separation in an optimal tree decomposition of the subgraph, putting the centroid sites into every bag of concatenated child path decompositions, gives path bag size at most \(w_i(1+\log_2 m_i)\) since each surviving part has at most half the preceding order. Its q-th power is \(O_{p,q}(w_i^p+m_i)\). Indeed if \(w_i^p<m_i\), use \(m_i^{q/p}(1+\log_2 m_i)^q=O_{p,q}(m_i)\), and otherwise absorb the logarithm into \(w_i^{p-q}\). Summing proves the claim. Unlike the width assertion (5), this argument uses **vertex** congestion to pay the order term.

## 4. One deletion valid at every width

Fix the same decomposition and \(H\ge2\). Let \(Y_H\) be the union of all bags of size at least H, nested as H decreases. Then
\[
        |Y_H|\le \sum_{|B|\ge H}|B|
                     \ll_{p,\eta}(n+d^p n^\eta)H^{1-p}.
\]
The graph outside \(Y_H\) has a decomposition with bags smaller than H by restriction. The exponent of H in this deletion bound is strictly below minus one. The same bound, up to a constant, pays the **sum** of distinct exterior counts of a suitable grouping of the remaining vertices.

Indeed remove the large bag nodes from the decomposition tree, calling the remaining components small trees. Every surviving site occurs in one small tree. Adjacent surviving sites occur in the same tree. An exterior site of such a group occurs in a small bag of that tree and in a large bag, hence lies in the adhesion across some incident tree edge to a large node by connectedness of occurrences. If no large nodes exist the exterior is empty. Otherwise group all small trees incident with a single common large node and no other large node together for that node. Their union costs at most the size of that large bag. For the other small trees count at most \(H-1\) sites per incident edge. In the tree obtained by contracting the small trees there are fewer than twice as many incidences at these latter small trees as large nodes. To see this, suppress any adjacency between two large nodes for the count and sum the degrees of the small nodes of degree at least two. Their summed degree minus their count is at most the number of large nodes minus one, and each degree is at least two. This proves the total exterior bound even for arbitrarily many trees attached to one large bag. It does not bound the order of any resulting group.

The [finite checks](shared_tree_moment_check.py) and [receipt](shared_tree_moment_check.txt) exercise the recursion, carried nodes, bag and pair accounting, and the grouped exterior assertion independently of the expansion inputs.
