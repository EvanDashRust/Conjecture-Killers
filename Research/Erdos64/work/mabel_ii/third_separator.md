# A separator profile of exponent one third, with repeated boundaries paid

1 January 2027 UTC. Use [the blocked-trial theorem](third_escape.md). The main difference from [the seventh-power partition](seventh_separator.md) is that the implicit pruning losses are **one separate part**, even when their count exceeds the separator allowance. Only their exterior is repeated.

## 1. Partition

For a simple dyadic-free X of order \(n\le 2N-1\) mark d sites including all sites below degree three, with N the [one-defect minimum](../astra63/terminal_comparison.md#exact-reduction). For every fixed \(0<\epsilon<1/3\) and \(2\le s<n\), there is a set Y including the marks and a partition of \(V(X)-Y\) into groups \(I_i\), with their actual outside neighbors \(A_i\subseteq Y\), such that
\[
 |I_i|+|A_i|\le s,\qquad
 |Y|+\sum_i |A_i|\le C_\epsilon
             \left(n\,s^{-1/3}\ln^{4/3}(2s)+d(n/s)^\epsilon\right). \tag{1}
\]
All components off Y have order at most s. In particular both a hypothetical least ordinary counterexample and a least one-defect example have balanced separators of order \(O(n^{2/3}\ln^{4/3}(2n))\) by [the order transfer](transfer.md). For the former and every \(\lambda\ge2\) there is an induced subgraph of order at most \(C\lambda^3\ln^4(2\lambda)\) with at least \(1-1/\lambda\) of its sites retaining their entire stars at degree at least three. Use s of that order with sufficiently large constant and a group with \(|A_i|\le|I_i|/\lambda\), or take the whole graph if \(s\ge n\). The one-defect version works for \(n\ge\lambda\).

## 2. At one expanding node

Use a current induced graph of order m and b marks. Put
\[
     L=\ln(2m),\qquad t=m^{1/3}/L^{4/3},\qquad
                 D(m)=m^{2/3}L^{4/3}.
\]
When its expansion is at least \(1/t\), use the **structural** part of [third escape §1](third_escape.md#1-a-structural-conclusion-with-marks). Indeed \(t^3L^3=m/L=o(m)\). We need neither a large matching nor an assertion that H diverges for this step. The total implicit loss U has size \(O(m/L)\), while the explicit set Q, the neighbors of U in K, and the exceptional anchors together cost \(O(t^2L^4)=O(D(m))\). Call this last union F. No site in \(K-F\) is adjacent to U. The number j of charged links is at most b.

First make one child \(U\cup F\) when U is nonempty. Mark all of F there. The sites of U not already marked keep their entire stars from this node. Do not put U into the other children. For the interior of K use the following version of [the one-end preorder construction](seventh_separator.md#2-a-decomposition-at-an-expanding-node).

Ignore F in the forest. Take a depth-first forest on the nonexceptional T anchors off F with the charged edges removed. Its height is \(O(t)\) by the path conclusion. For each ordinary link put all its open part off F on a private chain hung below its deepest surviving anchor, or separately if neither survives. Do the same with each anchor's hanging groups. A charged link with two surviving anchors has one chosen owner. Put its open part below that owner, ignoring just the incidence to the other end for now. All nonignored edges off F have comparable endpoints, and the resulting height is \(O(t)\). Deleting extra sites of open parts into F is harmless since the remaining parts are put on a single chain each.

Choose a large fixed integer R depending on \(\epsilon\). Break the preorder into windows of at least \(\lceil m/R\rceil\) sites except the last, finishing each appended chain as one unit. For a window include all F and the ancestors of its first site. For each charged interior include its ignored other anchor in the window containing this interior, if there is an incidence to be restored. There is at most one addition per charged link. Use induced children. Mark all additions and their original occurrences, all sites in F, the ancestors of the last site in each window, the ignored other anchors at their original positions, and retain the old marks in their respective windows. An earlier outside neighbor is present as an ancestor of the first site unless it was included separately. A site with a later outside neighbor is an ancestor of the last site unless its external incidence was paid separately. This uses just the descendant-interval property. If \(K-F\) is empty one may put F in its own child. The total number of children can always be taken at most \(R+2\).

Each unmarked site occurs just once with its full star. For child orders and marked counts \(m_i,b_i\), for sufficiently large m we obtain
\[
 \begin{split}
     m_i&\le3m/R,\qquad m\le\sum_i m_i\le m+j+O_R(D(m)),\\
     \sum_i b_i&\le b+2j+O_R(D(m))\le3b+O_R(D(m)).
 \end{split}                                                       \tag{2}
\]
In particular the other anchors added in a window number at most its initial size, and \(O(m/L)=o(m/R)\) at fixed R. This proves the size bound also for the U child. No bound on the degree of a repeated site is used.

## 3. Induction including small cuts

For clarity use the potential argument of [the earlier partition](seventh_separator.md#3-paying-for-sparse-cuts-and-repeated-marks-together) with
\[
 g(x)=x^{-(1/3-\epsilon)}\ln^{4/3}(2x),\qquad
 \Phi(m)=K_0m s^{-\epsilon}\big(g(s)-g(s+m)\big),
 \qquad
 w(m)=\begin{cases}1&m\le s,\\100(m/s)^\epsilon&m>s.\end{cases}
\]
Take R sufficiently large that \((3/R)^\epsilon\le1/100\) and \(3/R<1/2\). For small s put every site in Y, increasing the final constant. For large s the logarithmic derivative \(xg'(x)/g(x)\) lies between \(-(1/3-\epsilon)\) and \(-(1/3-\epsilon)/2\). Thus for \(m>s,\ 1\le x\le m/2\),
\[
    \Phi(m)-\Phi(m-x)-\Phi(x)
        \ge c_\epsilon K_0 x(m/s)^\epsilon D(m)/m.
\]
Also \(\Phi'\) is at most \(O_\epsilon(K_0 s^{-1/3}\ln^{4/3}(2s))\).

Bound total final mark occurrences below a node by \(\Phi(m)+w(m)b\). A node of order at most s is a leaf. If expansion is below \(D(m)/m\), take a set of size x at most half with exterior size \(y<xD(m)/m\), and children the set with its exterior and its complement in the original node (the latter means the complement of the x sites). Retain old marks and mark the y boundary sites in both. Both children are smaller. Pay at most \(2yw(m)\) in extra weighted marks and the derivative bound times y in potential. Choose \(K_0\) large enough and then s large to pay from the displayed inequality.

Otherwise use (2). The child weights are at most \(w(m)/100\). Since \(s+m_i\le3(s+m)/4\) and there are at least m site occurrences in all, we have
\[
 \Phi(m)-\sum_i\Phi(m_i)\ge
  c_\epsilon K_0 (m/s)^\epsilon D(m)
   -K_0s^{-\epsilon}g(s)\big(b+O_R(D(m))\big).
\]
The weight decrease covers the b term for large s. Choose \(K_0\) sufficiently large in terms of \(\epsilon,R\) to pay for the additional \(O_R(w(m)D(m))\) mark errors. Then increase the lower threshold for s to absorb the remaining derivative-sized error. This proves the induction.

Take Y to be the sites marked in any leaf. Each other site occurs in just one leaf with its full star. The unmarked portions of the leaves are the desired groups. The number of marked occurrences bounds both terms on the left of (1). The assertion follows from the root bound.

## 4. Inclusion-minimal regions

Use either the truncated degree deficit or the full star count of [core transfer §2](core_transfer.md#2-a-moving-scale-at-the-full-order-comparison), for the same ambient comparison \(n\le2N-1\). For \(0<\kappa\le1/4,\ \lambda\ge1,\ p\ge1\), put \(f(s)=\kappa/(\lambda(1+\ln s)^p)\). Then an inclusion-minimal nonempty region with \(b(U)\le u f(u)\), \(u=|U|\), satisfies
\[
                         u=O_{\kappa,p,\epsilon}(\lambda^{3+\epsilon})
                                                                  \tag{3}
\]
for every fixed \(\epsilon>0\). This concerns every such minimal region. In (1) the closed group obtained by averaging need not be one of these regions.

Suppose instead \(u\to\infty,\ \lambda\le u^{1/(3+\epsilon)}\). Choose \(1/(3+\epsilon)<\nu<1/3\) and \(3\nu<\rho<1\). By the cited overlap proof, \(X[U]\) has expansion at least \(1/t\) with \(t=u^\nu\). The original maximal one-contact groups have order at most t. Each contains a site counted by the deficit, by the one-defect comparison on at most \(t+1\) sites. In the estimate for such a group W and its one joint x we can improve the factor four there to three, since x has degree **at least one** on this set. Thus
\[
    |W| f(t+1)< b(W\cup\{x\})\le b_U(W)+2\le3 b_U(W),
\]
where \(b_U(W)\) is the original contribution on its sites. Consequently the removed groups together have order at most \((3\nu^p+o(1))u\), strictly below u by a fixed proportion. There is a 2-connected original block of order \(\Omega(u)\).

Apply [third escape §6](third_escape.md#6-when-just-one-original-block-has-linear-size) directly on **all** \(X[U]\), marking the sites counted in \(b(U)\). The number of marks is at most \(b(U)=o(u)\). Hence \(H\to\infty\) and the charged links number \(o(uf(u))\). Repeat §2 here with windows of \(\lceil u^\rho\rceil\) sites. The implicit loss child has size \(O(t^3\ln^3(2u))=o(u^\rho)\) before adding F. The total error in mark and repetition counts beyond the charged endpoints is
\[
        O\big((1+u^{1-\rho}) t^2 \ln^4(2u)\big)=o(uf(u)),
\]
since \(\rho>3\nu\) and \(1/f(u)< t\) eventually. All child sizes are at most \(3u^\rho\). Every repeated or possibly damaged occurrence costs at most three. The total cost of the others is at most their original contribution to \(b(U)\). Minimality and the lower bound on the summed sizes give
\[
      (\rho^{-p}-o(1))u f(u)\le\sum_i b(S_i)
                                      \le b(U)+o(uf(u)),
\]
impossible. This proves (3).

For the power profile \(f(s)=\kappa s^{-\gamma}/\lambda\) with \(0<\gamma<1/3\), the analogous bound is
\[
             u=O_{\kappa,\gamma}
                 \left((\lambda\ln^{4/3}(2\lambda))^{1/(1/3-\gamma)}\right).
\]
Otherwise one obtains \(1/f(u)=o(u^{1/3}/\ln^{4/3}(2u))\) along a subsequence. The overlap bound in [core transfer §3](core_transfer.md#3-a-direct-power-profile) gives expansion \(\Omega_\gamma(f(u))\). The one-contact losses are \(o(u)\) by the same ratio argument at this profile. Now [third escape §6](third_escape.md#6-when-just-one-original-block-has-linear-size) contradicts the bounded ratio of the original deficiency to \(u f(u)\). The inversion uses \(\ln u=O_\gamma(\ln(2\lambda))\) from the bound before logarithm removal.

The constants in these comparisons are unevaluated. None gives an upper bound on the absolute order of the first finite obstruction.
