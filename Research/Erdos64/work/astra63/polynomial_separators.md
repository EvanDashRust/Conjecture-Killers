# A polynomial separator profile with actual incidence accounting

**Consequence for the unrestricted target.** Suppose H is a one-defect minimum of order N. For every integer \(s\ge2\) there is a vertex set Y with
\[
                         |Y|\le C N s^{-1/10000}
\]
after whose deletion every component has at most s sites. This is only a necessary condition. The same construction bounds the **sum of distinct boundary counts of the groups** below, even when some boundary sites have unbounded degree. The proof is an application of the [expander path result](expander_path_deletion.md), no additional computational tests. It does not claim a uniform small treewidth bound.

More generally use any finite dyadic-free X of order \(n\le N\) where the one-defect minimum N can also be infinite. Mark d sites, including all vertices of degree below three. For \(2\le s<n\), one can partition \(V(X)-Y\) into groups \(I_j\), with actual exterior neighbor sets \(A_j\subseteq Y\), such that
\[
 \begin{aligned}
 |I_j|+|A_j|&\le s,\qquad \text{all the initial marks belong to Y},\\
 |Y|+\sum_j |A_j|&\le C\left(n s^{-1/10000}+
                d\left(\frac{\log n}{\log s}\right)^2\right).
 \end{aligned}
\]
A group need not be connected. We require no independent degree bound on its exterior. For the first assertion use \(d\le1\), absorbing the logarithmic term into the first for \(s<n\); for \(s\ge n\) no deletion is necessary.

## Inductive accounting

Take m sites at a current node, with b marks including all losses. Each child is induced on its chosen sites. Every unmarked vertex goes either to a single child retaining its whole current star or to one or more children where it is marked in **all** of them. Old marks remain marked at each occurrence. All vertices have at least one occurrence. At the end use as Y the sites marked in any leaf. The rules guarantee every unmarked leaf site appears just once in the whole leaf list, with its full original neighborhood present in that leaf. Thus the two counts in the assertion are each bounded by the total leaf mark count. Some leaves may have no unmarked sites.

Take \(s\) larger than an absolute constant, as smaller s is handled by marking all sites, enlarging C. Put \(\eta=1/10000\), and use potential
\[
 \Phi(m)=m[s^{-\eta}-(s+m)^{-\eta}],\quad
 w(m)=\begin{cases} 1&m\le s,\\
              100(\log m/\log s)^2&m>s.\end{cases}
\]
We show the total leaf mark count is at most \(\Phi(m)+w(m)b\). This suffices and is immediate for \(m\le s\). For \(m>s\), put \(R=\lfloor m^\eta\rfloor\).

### If expansion fails

Take \(1\le x=|U|\le m/2\) with exterior set D of size \(y<x/R^2\). Use the two children \(U\cup D\) and the complement of U. Mark D in both. The total mark count goes up by at most \(2y\). By monotonicity of w its weighted increase costs at most \(2yw(m)\). Meanwhile
\[
 \Phi(m)-\Phi(m-x)-\Phi(x)
 \ge x[(s+x)^{-\eta}-(s+m)^{-\eta}]
 \ge c_\eta x m^{-\eta}.
\]
Here \(s+x\le3(s+m)/4\). Enlarging the last child size from x to \(x+y\) costs at most \(2y\) in potential by differentiation. The saving pays both costs uniformly since \(R^{-2}(1+\log^2 m)=o(m^{-\eta})\).

### If expansion holds

The comparison \(2000R^2<m\le N\) holds. Apply the preorder construction of [polynomial localization](polynomial_localization.md#proof) with m in place of n. Use its frame, windows and augmented vertex sets, with no minimal-core assumption. The initial marks need only include low sites and all inherited losses.

In every child mark all added vertices. Also mark the window occurrence of any site added elsewhere, including an ancestor or anchor. Mark the last-site ancestors in the window and any window anchors of deleted bad links. These cover all losses by the same preorder argument. The common exceptional set is marked everywhere. All remaining sites have a single intact star. We obtain children of sizes \(m_i\le4R^{620}\le m^{0.07}\) and mark counts \(b_i\) satisfying
\[
 m\le\sum m_i\le m+4b+O(mR^{-70}),\qquad
                   \sum b_i\le 11b+O(mR^{-70}).
\]
For detail, a bad interior costs at most four added sites over at most two windows. Count these twice for the mark estimate to cover the window occurrences, and charge at most two original anchors again for deleted incidences. There are at most \(b+O(R^{500})\) such interiors. The other additions and preorder exceptions cost \(O(R^{550})\) per window, and \(m\ge R^{10000}\).

Now \(w(m_i)\le w(m)/100\) since either the child is terminal or \((0.07)^2<1/100\). Moreover, for all large m and \(s<m\) we have \(s+m_i\le3(s+m)/4\). Hence
\[
 \Phi(m)-\sum_i \Phi(m_i)\ge c_\eta m^{1-\eta}
                      -4b-O(mR^{-70}).
\]
The extra \(4b\) is paid by the drop in weight, since \(w(m)\ge100\) and \(11/100<1\). All overhead, even multiplied by \(w(m)\), is \(o(m^{1-\eta})\). Thus the induction closes.

The recursion makes no claim of lifting through a contracted quotient. It pays for the actual high-degree boundary sites in every subproblem where they occur. In particular it rules out an expanding sequence of almost-full dyadic-free graphs under the specified order comparisons, while leaving the seam and terminal-spectrum question open.
