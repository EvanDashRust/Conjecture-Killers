# Separating any prescribed terminal set at the critical exponent

2 January 2027 UTC. Use the hypotheses of [terminal majority](expander_terminal_majority.md#1-the-concentration-alternative) and write \(\beta=1/(2+\eta)\), so the [volume exponent](mass_terminals.md#2-lift-through-an-actual-block) is \(1-\beta\). The terminal selection can be made for the component carrying the **designated sites** rather than the one carrying most physical vertices. The resulting partition pays every repeated occurrence of an exterior vertex. This gives a direct lower test at the critical power for minors, with no limiting loss in the exponent.

## 1. The estimate

Let X be simple and dyadic-free on \(n\le2N\) sites with d marks covering every site below degree three. Take any set of M unmarked terminal sites and \(1\le k\le M\). For fixed \(0<\epsilon<1-\beta\), one can delete a set Y containing the marks, and partition all other sites into groups \(I_i\) with no edges between groups and at most k terminals per group, satisfying
\[
       \boxed{\quad |Y|+\sum_i |\partial_X I_i|
             \ll_\epsilon n^\beta(M/k)^{1-\beta}
                               +d(M/k)^\epsilon .\quad}         \tag{1}
\]
No claim is made on the number of nonterminals in a group. A terminal may itself be deleted and paid once in Y. This concerns actual physical vertex boundaries.

## 2. A balanced cut of specified sites in a block

Let a 2-connected induced block have order \(v\le2N\) and at most b sites below degree three. Take any M different specified sites L there. For every fixed \(0<c<1\) there is a constant \(C_c\) such that when
\[
                          M>C_c (b+1+v^\beta)
\]
a deletion of at most \(c(b+1+v^\beta)\) sites leaves each component with at most \(4M/5\) specified sites. This is a cut on **one selected pool**; those sites need not be equidistributed before the cut.

Indeed suppose on a contrary sequence \(M/(b+1+v^\beta)\to\infty\), and set \(h=\lfloor c(b+1+v^\beta)\rfloor\to\infty\). Every deletion of at most h sites leaves a unique component with more than \(4M/5\) sites of L. In the [integral selection](mass_terminals.md#1-integral-selection-with-a-prescribed-pool) impose
\[
           |Y'\cap U|\le|\partial^- U|
                     \qquad\text{for }|U\cap L|\le M/2,
\]
where \(\partial^- U\) is the inside boundary in this block and \(Y'\subseteq L\). Take an inclusion-maximal such set. If \(|Y'|<h\), every tight set U contains at most \(M/5+h<M/4\) pool sites. Indeed deleting its inside boundary cuts it off, and the component with more than \(4M/5\) pool sites must be outside U. Thus unions of two tight sets are eligible and tight by submodularity. As in the earlier selection the union must cover L, impossible. Choose h of \(Y'\).

After any deletion of j sites, \(0\le j\le h\), the complement of the unique component with more than \(4M/5\) pool sites, including the deleted sites, is eligible with inside boundary at most j. Consequently this component contains at least \(h-j\) selected sites. With \(b=O_c(h)\) and \(v=O_c(h^{2+\eta})\), terminal majority contradicts this: the same majority cannot lie in a component of order \(O_c(h)\) after just \(o(h)\) losses, since \(M/h\to\infty\). This proves the cut assertion.

## 3. A complete stage with no bound on degree

At a node keep an induced graph on v vertices with b marked sites, including every site missing any original incidence and every original low site present. Let \(l=v-b\) be its private count and m the remaining **unmarked** terminals there. Marked copies are never charged as unmarked terminals. Stop at \(m\le k\), keeping the node as one leaf. Separate disconnected nodes into connected components without making any copies, so long as they need to be processed. For leaves with no unmarked terminals this operation is unnecessary.

Fix a large integer \(R\ge10\), set \(\sigma=1/(10R)\), and take \(\mu>0\) sufficiently small, all depending only on \(\epsilon\). Use the following rules on connected nodes.

* When \(m\le C(b+1+v^\beta)\), mark every remaining terminal and finish this node. Its final mark count is \(O_C(b+l^\beta)\) since \(l\ge m>k\ge1\). Take C sufficiently large after fixing \(\mu,R\).
* Otherwise, if any nonbridge block contains at least \(m/R\) of the m terminals, apply §2 to that block on that pool. It has at most \(b+4\) low sites by the [joint estimate](mass_terminals.md#2-lift-through-an-actual-block), and order at most v. At sufficiently large C the resulting cut has size \(y\le\mu(b+l^\beta)\). Use its sites in the full node. Any remaining component contains at most \(4/5\) of that pool. Paths between block sites cannot leave the block. So each remaining component has at most \((1-2\sigma)m\) terminals.
* If no such block exists, first use a single-site cut if it gives this same terminal balance. Its cost fits \(\mu(b+l^\beta)\) by increasing C. If neither test applies, take a centroid of the m terminal weights in the block-site tree. It is a block node, possibly a bridge. Each attached group outside that block has fewer than \(2\sigma m\) terminals. Otherwise its joint deletion gives the stated balance, since the entire group has at most \(m/2\) terminals by the centroid property. The number of nonempty groups is at most \(b+4\), using the same strict comparison at each joint. Take as children the block and the individual groups with their joints. Mark every joint on both sides, retaining every old mark. Each child has at most \(m/R\) unmarked terminals, with total child marks at most \(3b+8\). This is the large-fanout case. It uses only the order of the actual node and no bound on the number of neighbors of one joint.

In the ordinary balanced-cut cases put the remaining components in at most two groups each having at most \((1-\sigma)m\) terminals. If the whole remainder does not already fit, take a sum first reaching \(\sigma m\). The last addition has weight at most \((1-2\sigma)m\). Put the cut back in each group, marking it in addition to the old marks. The total marks in the children are at most \(b+2y\). A site of the cut may lose many neighbors, but every unmarked site retains its whole current star.

## 4. Summation

Use weight \(w(m)=100(m/k)^\epsilon\) at \(m>k\) and 1 otherwise. In the two ordinary children each weight is at most \((1-\sigma)^\epsilon w(m)\). Choose \(\mu\) so that \((1+2\mu)(1-\sigma)^\epsilon\le1\). At high fanout each weight is at most \(w(m)\max(1/100,R^{-\epsilon})\). Choose R first so three times that maximum is below one. Thus at any split the total new weighted mark bill is at most the old weighted bill plus
\[
                               O_\epsilon(w(m)l^\beta).
\]
The additive 8 at high fanout is included here. Separating connected components never increases the bill. A node finished early pays \(O_\epsilon(1)\) times its own weighted mark budget plus the same new term. Equivalently carry a fixed multiplier on the potential \(w(m)b\) throughout, large enough to cover all early finishes. Once the unmarked terminals have been marked at such a finish the leaf has weight one.

Group the splitting and early-finished nodes with \(2^j k<m\le2^{j+1}k\). Along any branch there are \(O_R(1)\) such nodes in the range, since all splits except free component separation decrease m by a fixed factor. Each private site belongs to at most one descending branch and is never private in two children. Thus the sum of l at this scale is \(O_R(n)\), that of m is \(O_R(M)\), and there are \(O_R(M/(2^j k))\) such nodes. Their total new bill is at most
\[
       O_\epsilon\left(2^{j\epsilon}
                          n^\beta(M/(2^j k))^{1-\beta}\right)
\]
by Hölder. Sum geometrically and add \(w(M)d\). The union Y of all marked names in all leaves and the exterior names of the remaining private groups together cost at most twice the final number of marked occurrences. All unmarked sites of each such group retain their neighbors within the same leaf. This proves (1).

## 5. Exact minor and opposing interpretation

Apply (1) to a model of any simple M-vertex minor J in a minimum of order n. Use one actual terminal in each disjoint connected branch set, except if the only available site is the original low mark. Such a branch set is deleted. One may instead use fewer than M terminals throughout, finishing immediately if their number is at most k. Delete in J the vertices whose branch sets meet Y. Every remaining branch set is connected and thus lies in just one private group. Group these minor vertices accordingly. If a deleted branch set has an edge to a surviving branch set inside \(I_i\), it has a site in \(\partial_X I_i\). Indeed either the endpoint lies there or one follows a path within the branch set out of \(I_i\) to its first exterior site. Different branch sets require different sites. All surviving minor edges stay within one group. Now with \(t=n/M,\ 1\le k\le M\), the deletion plus total boundary cost obeys the exact exponent bound
\[
       \boxed{\quad f_k(J)\ll n^\beta(M/k)^{1-\beta}
                   =M(t/k^{\,1+\eta})^{1/(2+\eta)} .\quad}       \tag{3}
\]
The original one-mark term is absorbed by the first term, taking for example \(\epsilon=(1-\beta)/2\). There is no maximum cost of a branch set. At any fixed normalized budget \(cM\), it suffices to use \(k=\lceil C_c t^{1/(1+\eta)}\rceil\), including when the whole minor already fits. A factor tending to infinity over this threshold gives a vanishing fraction. For the sum over **different** sizes with different minors, the [bag-moment deduction](minor_lower.md#4-a-simultaneous-opposition-test-with-reuse-across-scales) still uses \(p<2+\eta\).

For the weaker target requiring an induced lower witness at one exponent below \(1/2\), the [standalone minor descent](minor_lower.md#1-lower-implication) still provides the direct implication without terminal majority, at any fixed \(p<2\). The stronger critical bound (3) also rules out families of witnesses by the more specific volume-retention contradiction. No existence of a violating family follows. In particular counting the branch sets of one long sparse ring would fail the local expansion hypothesis even though it may have many vertices.
