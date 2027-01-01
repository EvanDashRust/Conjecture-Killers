# Paying the repeated labels in a family of robust closures

1 January 2027 UTC. Use X at either physical order minimum, of order n, and the [tree moment](shared_tree_moment.md) at some fixed \(p>2\). Equivalently one can use the first outcome in the [standalone opposing descent](shared_tree_descent.md), with constants for the given threshold. Write
\[
                   K=\sum_B |B|^p,\qquad K=O_p(n)
\]
in its tree decomposition. All statements before substituting \(K=O_p(n)\) are finite accounting inequalities. No family of traversals through a shared hub is treated as one cycle.

## 1. Removing the harmless part of the boundary

Let \(U_i\) be arbitrary disjoint nonempty open sets with actual exterior \(A_i=\partial_X U_i\). Form \(F_i\) on \(U_i\cup A_i\) keeping all edges with an end in \(U_i\), **omitting every edge with both ends in \(A_i\)**. Suppose \(1+\operatorname{tw}(F_i)\ge h\ge3\) for each of t tests. This holds with \(h\gtrsim_\gamma b\) for the [robust extremal contacts](expander_extremal_contacts.md#1-retention-after-deletions) when \(b\le|A_i|\le2b\) are large. Indeed the ambient selection inequality works in this smaller graph. All U stars are intact, every boundary label has a U neighbor, and the split accounting for internal expansion uses only U stars. The contact retention proof then applies with this expansion, still using only those stars. A closed-graph width supplied just by edges among the labels would be a different test.

Drop from \(F_i\) each exterior label of degree one there. This preserves bag size at least h, since a deleted leaf can be restored by a bag of size two. Each remaining label has at least **two distinct true incidences** into \(U_i\). Restrict the common decomposition to the remaining vertices. Choose a bag \(B_i\) with at least h such sites and mark any h of them as a witness list \(L_i\). Thus all lists lie in the single set
\[
               Y=\bigcup_{|B|\ge h}B,\qquad |Y|\le K h^{1-p}.
\]
The total number of marked interior sites over all tests is at most \(|Y|\). This needs only disjointness of the U sites. A private site counted this way can be an exterior label in other tests.

For any integer \(D\ge1\), let \(Y_D\) consist of sites of Y occurring as surviving labels with at least two interior incidences in more than D tests. Then
\[
 \begin{split}
   &\deg_X(y)>2D\quad(y\in Y_D),\\
   &\sum_i |L_i-(A_i\cap Y_D)|\le (D+1)K h^{1-p},\\
   &\sum_{y\in Y_D}\deg_X(y)
                     \ge 2th-2(D+1)K h^{1-p}.                 \tag{1}
 \end{split}
\]
Indeed each surviving label occurrence uses two different neighbors in a fresh interior. Pay D occurrences per low-multiplicity member of Y and use the preceding interior count. When the graph is secondarily edge-minimal, at \(D\ge2\) the high labels are pairwise nonadjacent and all these neighbors have degree three, since an edge with both ends of degree above three could be omitted.

For example, suppose \(h\to\infty\) and \(t\gtrsim n/h^2\). Take \(0<\xi<p-2\) and \(D=\lfloor h^\xi\rfloor\). Now **all but \(o(th)\)** of the witnessing positions are actual high labels with degree \(>2D\), on a common set of at most \(O_p(n/h^{p-1})\) sites. Their total degree is at least \((2-o(1))th\). In particular a fixed maximum degree is not needed to rule out a given scale. An upper bound \(o(n/h)\) on the degree mass above \(2D\) at this scale already rules it out. The estimate does not imply that upper bound.

## 2. The same labels after suppressing short proper powers

Use Y in §1, and any price limit \(P\ge2\). Choose a maximal family of proper paths of power-of-two length between 2 and P joining distinct Y sites, with mutually disjoint interiors off Y. For any one power, the paths project to a simple dyadic-free graph on Y. A parallel pair would close at twice the power, and any projected dyadic cycle lifts simply on its different labels and disjoint open interiors. Any nonempty projected graph omits some vertex of X and is therefore 2-degenerate by the ordinary minimum. Thus the union T of chosen interiors satisfies
\[
                        |T|\le4P |Y|\le4P K h^{1-p}.             \tag{2}
\]
After deleting T, **no** such proper path through any one \(U_i-Y\) remains. Also no path in \(X-T\) with interior off Y and equal Y ends at a dyadic price at least four can occur, by ordinary exclusion.

At \(t\gtrsim n/h^2\) use \(P=h^\xi\) for the same \(\xi\) as in §1. Then \(\sum_i |T\cap U_i|\le |T|=o(th)\). For all but \(o(t)\) tests, \(F_i\) with these private sites removed still has bag size at least \(h-o(h)\), by restoring them to every bag if necessary. With the same exception one may remove also the \(o(h)\) sites of \(U_i\cap Y\). Use Y as labels, retaining their occurrences in \(A_i\) separately. The h-list assertion of §1 can be imposed afresh on these graphs at the reduced threshold by using the same decomposition. More precisely choose \(H=\lfloor h/2\rfloor\) and define Y at H **from the outset** in §§1–2. The constant factor in (1)–(2) changes only by \(2^{p-1}\). Omit any remaining degree-one labels and take H-list witnesses after the deletions. Their labels still have at least two true incidences, and all but \(o(th)\) positions are at repeated labels in \(Y_D\). This avoids assuming that a particular h-list survives as a width witness after deletion.

If only the labels in Y are now identified to one new site in the union of the private pieces with those labels, dropping edges among Y and keeping no sites of T, there is no duplicate and no dyadic through P. A duplicate would open at two, and a new dyadic would open at the same power. This last observation gives a **short** folded comparison only. An unbounded number of lost neighbors on T is possible. Neither the width bound nor the low-count bound on the original closures is transferred through the identification.

## 3. A smaller full-power transversal at arbitrary boundary scale

There is also a full fold paying in deleted **vertices**. For any set H of \(1\le r\le n\) true labels, all proper dyadic paths between distinct members of H, including paths of length two, can be hit off H by a set S of size
\[
              \boxed{\quad |S|\ll
                          K^{1/p}\{r\ln(2n/r)\}^{1-1/p}.\quad}  \tag{3}
\]
To see this, restrict each path to its nonempty interior off H. The bags meeting that connected set form a subtree of the decomposition tree. These subtrees admit a hitting list of nodes as short as a disjoint packing of them. Root the tree, take a remaining subtree with deepest top node, mark the top and remove all subtrees containing it. Every remaining subtree misses the chosen subtree, since any meeting would force its top to be an ancestor of the chosen top or that top itself, and the path to a meeting runs through the chosen top. This proves the assertion by iteration.

Disjoint subtrees give disjoint physical interiors. Up to price \(2n/r\) there are \(O(r\ln(2n/r))\) by the same fixed-power projection as in §2. Longer members have more than \(n/r\) interior sites, giving at most r further members. Take S to be the union of the chosen bags off H and apply Hölder using K. This proves (3). On \(X-(S\cup H)\) restoring the surviving incidences into H at one vertex gives a simple dyadic-free graph at **every** price. Equivalently, at the actual minima, for any \(c<1-1/p\),
\[
                            |S|\ll_{p,c} n(r/n)^c .
\]
One may choose \(c>1/2\) under the strict moment hypothesis, an improvement in exponent on the [earlier fold](shared_fold.md#1-uniform-folding-over-all-the-remaining-components). If desired, a further deletion by the [full-star partition](expander_subquadratic_partition.md) at size \(\lceil n/r\rceil\) in the original graph gives components of at most this order off H and S at the same asymptotic cost. At \(r=n\) no component is needed and at \(r=1\) no further deletion is needed.

The distinction between the two estimates matters. At the simultaneous large-label set \(Y\) of §1 and \(t\asymp n/h^2\), a bound of \(o(n/h)\) suffices to retain width in almost every piece. Equation (2) supplies it for \(P\ll h^\xi\) as stated. Equation (3) at this Y gives such a bound only if \((p-1)^2/p>1\), or with a smaller actual Y. The currently available p is just above two. No full-price small-damage conclusion follows at this scale.

The [finite controls](shared_tree_contacts_check.py) and [receipt](shared_tree_contacts_check.txt) test the repeated-label charge, subtree selection, deletion and physical opening claims.
