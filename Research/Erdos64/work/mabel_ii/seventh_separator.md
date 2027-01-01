# A seventh-power separator profile at the one-defect comparison

1 January 2027 UTC. This is a transfer from [short prescribed returns](short_routing.md) to physical order, including at the least unrestricted order. It strengthens the exponent in [polynomial separators](../astra63/polynomial_separators.md) under the written inputs. We use its two-branch induction, a one-end charge on a broken link and a different weight for old damage. No connectivity or maximum-degree hypothesis is required for the separator theorem.

## 1. Result

Let X be a finite simple dyadic-free graph of order \(n\le2N-1\) at the [one-defect minimum](../astra63/terminal_comparison.md#exact-reduction) N, with infinity allowed. Mark d sites, including all sites below degree three. For any fixed \(0<\epsilon<1/7\) and integer \(2\le s<n\), there is a set Y containing the marks and a partition of \(V(X)-Y\) into groups \(I_i\), with their actual outside neighbor sets \(A_i\subseteq Y\), such that
\[
 \begin{split}
                       |I_i|+|A_i|&\le s,\\
                   |Y|+\sum_i |A_i|&\le C_\epsilon\left(
                   n\,s^{-1/7}\ln^2(2s)+d(n/s)^\epsilon\right).       \tag{1}
 \end{split}
\]
One may take \(\epsilon=1/14\). For \(d\le1\) the second term is absorbed by the first. This covers both a true one-defect minimum and a minimum graph of minimum degree at least three, by the [order comparison](transfer.md). All components outside Y have order at most s. In particular the two minima, if they exist, have balanced vertex separators of size \(O(n^{6/7}\ln^2(2n))\).

Here is another consequence. For every \(\lambda\ge2\), a least ordinary graph has an induced subgraph of order at most
\[
                             C\lambda^7\ln^{14}(2\lambda)
\]
in which all but at most a \(1/\lambda\) fraction of its sites are full with **all their original incidences**. Indeed take s at this scale with a sufficiently large factor. Then the right side of (1) is below \(n/(3\lambda)\), so some group has \(|A_i|\le |I_i|/\lambda\). Use its closed set. For \(s\ge n\) use the whole graph. The same conclusion holds for the one-defect minimum if \(n\ge\lambda\), so that one low site is allowed when using the whole graph.

## 2. A decomposition at an expanding node

Consider a current induced graph of order m, with b marks including all sites below degree three there. Put \(L=\ln(2m)\). Assume expansion at least \(1/t\), with
\[
                    t=m^{1/7}/L^2 .
\]
In particular \(t^7 L^{10}=m/L^4=o(m)\). The following decomposition works for all sufficiently large m, for any b. There are induced children of orders \(m_i\) with mark counts \(b_i\) satisfying
\[
 \begin{split}
      m_i&\le 3m/L^2,\qquad m\le\sum_i m_i\le m+b+O(m^{6/7}L^{-4}),\\
             \sum_i b_i&\le3b+O(m^{6/7}L^{-4}).                      \tag{2}
 \end{split}
\]
Every old mark is marked in each occurrence. A vertex present in several children is marked in all. Every unmarked child site occurs only once, retaining its whole star from this node.

Fix an absolute h large enough for the [large H path estimate](stable_escape.md#5-a-path-pays-for-a-large-modulus). Apply [short routing](short_routing.md#1-statement), writing J for the result, Q for the omitted vertices, B for the slot and attachment bound enlarged by four, and T for the central skeleton. In particular \(B=O(t)\), \(q=|Q|=O(t^5 L^6)\). Make the simultaneous power guards of [stable escape §3](stable_escape.md#3-simultaneous-protection-against-bad-folds), paying \(O(Bq)\). Temporarily remove the anchors among the guards and both poles of any link meeting them internally. The following split into cases does **not** use the assertion that H grows in a 2-connected graph.

* If \(H>h\), remove every remaining T link e with at least \(H/(2C_0)\) original low sites in its open part, using \(C_0\) of [the path estimate](stable_escape.md#5-a-path-pays-for-a-large-modulus). Every simple path of remaining links has \(O(B)\) steps by (5) there. That argument does not require 2-connectivity of the whole graph. It uses the bare through core at each link, permitting one charge per defective hanging branch actually needed, and the individually smaller-order comparisons.
* If \(H\le h\), then H has a nontrivial odd part by [short routing §7](short_routing.md#7-one-actual-path). Remove every remaining link with any low open site. The remaining clean links are off the guards. Each gives the power record of [wide escape §2](wide_escape.md#2-keeping-the-smaller-order-comparisons). At most \(qh^2\) remain **in all**. Indeed two different links with one record give a dyadic via opposite orientations even when they share a pole by [the two-link theorem](two_links.md#2-application-to-real-central-links). The attached components in this reasoning belong to the slot. A full attached component with no Q incidence is already impossible by the one-defect comparison at its joint. No assumption that the original expanding graph is 2-connected was used. Remove the endpoints of the remaining clean links as additional exceptional anchors.

In either case the number j of removed **charged links** is at most b by disjoint open interiors, increasing h so that \(h>2C_0\). Combine the exceptional anchors and Q into F. Then
\[
                          |F|=O(Bq)=O(m^{6/7}L^{-6}).
\]
Use the forest of [the cover argument](core_transfer.md#1-the-cover) with the following change. When a charged link has two surviving endpoints choose **one** owner. Attach its whole interior as a single chain below that owner. Ignore only the incidences to the other endpoint for now. With at most one surviving endpoint attach the chain to it or put it in a separate tree. The intact links use the deeper surviving endpoint and need no ignored incidence. Separate groups at one anchor are also chains below it or separate trees when it is absent. The height is \(O(B)\), since the T forest has this height and every added chain lies below original anchors only. All nonignored edges off F have comparable ends.

Partition the preorder into consecutive windows, starting a new window as soon as the current one has reached \(\lceil m/L^2\rceil\) sites and is at a boundary between units. Count each appended chain as one indivisible unit and each skeleton site as a unit. Thus no window exceeds \(\lceil m/L^2\rceil+O(B)\). Add F to each window and include all ancestors of its first site. For each charged interior add its possible other endpoint to the **one** window containing that interior. This costs at most j additions over the entire list. Even on one window it adds at most its order, giving the individual bound in (2).

Mark all additions, their original window occurrences, and the ancestors of the last site within a window. Mark the ignored endpoint at its original window as well, including the case this needs no repeated occurrence. The latter endpoint costs at most twice per charged link in this count, since it is precisely the possible one-end addition. Keep every old mark in its window. An earlier neighbor of a site in the window, outside it and off F, is an ancestor of the first site when the incidence was not ignored. A site missing a later neighbor is an ancestor of the last site under the same condition. This proves the star assertion. The additions other than those charged to links, and the other preorder marks, cost \(O(L^2(|F|+B))\) occurrences, proving (2).

## 3. Paying for sparse cuts and repeated marks together

It is enough to prove the result for s above a sufficiently large constant depending on \(\epsilon\). Otherwise put all sites in Y. At a node of size m define
\[
 \begin{split}
   \eta&=1/7-\epsilon,\qquad g(x)=x^{-\eta}\ln^2(2x),\\
   w(m)&=\begin{cases}1&m\le s,\\100(m/s)^\epsilon&m>s,\end{cases}\\
   \Phi(m)&=K m s^{-\epsilon}\big(g(s)-g(s+m)\big).
 \end{split}
\]
K is a sufficiently large constant fixed before the lower threshold on s. For large x the logarithmic derivative \(xg'(x)/g(x)=-\eta+2/\ln(2x)\) lies in \([-\eta,-\eta/2]\). Thus \(\Phi\) is nonnegative with derivative \(O_\epsilon(Ks^{-1/7}\ln^2(2s))\). For \(m>s,\ 1\le x\le m/2\),
\[
  \Phi(m)-\Phi(m-x)-\Phi(x)
   \ge Kx s^{-\epsilon}(g(s+x)-g(s+m))
   \ge c_\epsilon K x(m/s)^\epsilon m^{-1/7}\ln^2(2m).            \tag{3}
\]
Use \(s+x\le3(s+m)/4\) in the derivative bound.

We show inductively that the total leaf mark count is at most \(\Phi(m)+w(m)b\). Stop at \(m\le s\). If expansion is below \(m^{-1/7}\ln^2(2m)\), use a set of size \(1\le x\le m/2\) with exterior size \(y<x m^{-1/7}\ln^2(2m)\). For the chosen set U and exterior D, use the children \(U\cup D\) and \(V-U\). Mark D in both and retain old marks. The children are smaller, every unmarked star persists, and the additional weighted cost is at most \(2yw(m)\). Adding y to the child of size x also costs at most \(O_\epsilon(Ks^{-1/7}\ln^2(2s))y\) in potential. Choose K large and then s large so (3) pays both costs.

In the expansion case use (2). For large s we have \(w(m_i)\le w(m)/100\) by the factor \(3/\ln^2(2m)\) or the terminal rule. Also \(s+m_i\le3(s+m)/4\). Hence
\[
 \Phi(m)-\sum_i\Phi(m_i)
 \ \ge\ c_\epsilon K m(m/s)^\epsilon m^{-1/7}\ln^2(2m)
          - K s^{-1/7}\ln^2(2s)\big(b+O(m^{6/7}L^{-4})\big).
\]
Indeed apply the same bound on \(g(s+m_i)-g(s+m)\) to at least m sites and charge the excess occurrences at \(Ks^{-\epsilon}g(s)\). The b term is absorbed by the decrease of the old weight from \(w(m)b\) to at most \(3w(m)b/100\). The terms in \(m^{6/7}L^{-4}\), including the weighted mark error of (2), are absorbed by the positive term. This proves the induction.

At the root Y is the set of vertices marked in any leaf. Every vertex with an unmarked leaf occurrence has just that occurrence with its whole original star. Take the unmarked parts of the leaves as the groups. Their actual neighbor sets lie among the respective leaf marks, since all unmarked neighbors in such a leaf belong to its group. The total leaf marks bound both \(|Y|\) and \(\sum|A_i|\). Using \(\Phi(n)\le Kn s^{-1/7}\ln^2(2s)\) gives (1).

The estimate is structural. Neither the leaf size nor the implicit coefficient has been shown small enough to exclude a finite first failure. The construction uses separate physical subgraphs with repeated marked vertices, and does not turn a circuit of groups into a simple cycle.
