# Fractional width tests at the endpoint, counting pairs instead of vertices

2 January 2027 UTC. This uses [terminal majority](expander_terminal_majority.md) and the common expanding-core input of [the endpoint partition](terminal_endpoint.md). The test sets may have any order and arbitrary fractions of damaged vertices. They may even all use the same physical hub. It is enough to control the weight on **pairs** of distinct actual vertices. We use a fresh terminal measure after each cut and never round the fractional weights to an integral packing.

## 1. Conclusion

Use a 2-connected simple dyadic-free graph X of order \(n\le2N\) with at most one vertex below degree three, and all the hypotheses of [the critical partition](terminal_endpoint.md#1-statement). Put
\[
              \beta=1/(2+\eta)<1/2,\qquad p=1/\beta,
                  \qquad Q>2,
\]
as there, so \(1+Q>p>2\). Let h tend to infinity. Take any family of physical subgraphs \(F_i\) of X with \(1+\operatorname{tw}(F_i)>2h\), and nonnegative weights \(s_i\) such that
\[
                   \sum_{i:\ x,y\in V(F_i)}s_i\le1
                 \quad\text{for every distinct }x,y\in V(X).
\]
Then
\[
                          \boxed{\sum_i s_i=o(n/h^p).}          \tag{1}
\]
The coefficient vanishes at the exact exponent. In particular a positive multiple of \(n/h^{2+\eta}\) in fractional tests would suffice for a contradiction. There is no loss depending on how slowly h grows or how large the orders of the individual witnesses are.

Equivalently, by finite linear programming duality there are nonnegative pair prices of total \(o(n/h^{p-2})\) such that **every** subgraph of bag size above \(2h\) has total pair price at least \(h^2\) among its sites. Indeed multiply the dual of the packing by \(h^2\). Pair prices need not be supported on edges. This result concerns a common threshold h. The earlier [single decomposition price](shared_tree_moment.md#3-pair-prices-and-the-lower-test) at any smaller exponent simultaneously tests different widths with the same prices.

## 2. Keep only the current physical contacts

Write \(T=\sum_i s_i\). We can take h integral, and ignore tests of zero weight. In each \(F_i\) choose h actual terminals by [the width criterion](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). Every deletion of \(j\le h/10\) of its sites leaves one component of \(F_i\) with at least \(h-j\) of its terminals. All applications of that rule use the **original** \(F_i\).

A node has a region of X with b marks covering the original low sites present and any lost X stars. Its l other vertices are private and retain their full X stars. At the root mark only the original low vertex, if present. Assign each live test to one node, maintaining at least \(9h/10\) of its original terminals on the private sites of this node. The bounded root loss satisfies this for large h. Write t for the sum of assigned weights. Form J by erasing edges between marks in the region and put \(w=1+\operatorname{tw}(J)\). If \(t\le1\), finish. Otherwise place mass \(s_i\) at each remaining private terminal of each live test i, adding masses when terminals coincide. A bag of J of size at most w balances this mass in its decomposition. Use it as a cut S and group components off it into at most two sides each of mass at most three quarters of the total, exactly as in [the binary split](terminal_endpoint.md#2-binary-splits-measuring-a-graph-with-some-edges-omitted). The weighted assertion follows by assigning the mass of a terminal to one home bag. In particular a single heavy terminal can be in S.

Include S in both children and mark its vertices in addition to the old marks, keeping each child's induced graph. Mark-mark edges omitted from J do not affect the private stars. The sum of child marks is at most \(b+2w\). Let D be the union of S and the old marked sites in this node. Retire a test i here if
\[
                               |D\cap V(F_i)|>h/10 .
\]
All other tests pass to a single child. Indeed in the original \(F_i-D\) the terminal majority contains at least \(9h/10\) of its original terminals. It intersects the old private terminal set, and cannot leave this node's private part, since every such vertex has its full X star in the region. It lies in a single uncut component of J and hence in the private part of one child. This proves the invariant. A child has
\[
                         t'\le (3/4)/(9/10)\,t=5t/6.
\]
This is independent of the weights at shared sites. Stop processing children without tests.

For each retirement charge the unordered pairs among the sites of that test in D. For large h the retiring tests at this node have
\[
                     h^2\sum_{\rm retired}s_i\ll b^2+w^2 .      \tag{2}
\]
No sum of singleton charges appears. The use of the **current** D matters. A test could meet one common hub at each of many previous cuts. No count of those earlier hits enters (2).

At a leaf with \(0<t\le1\),
\[
                              th^2\ll t(b^2+w^2).               \tag{3}
\]
If \(b\ge h/40\) this is immediate. Otherwise take a balancing bag of J on the remaining private terminals of **one** assigned test. If \(w<h/40\), deleting it together with the b marks leaves the original majority in one component inside this node, by the preceding argument. This contradicts the terminal balance. There is no need for that test itself to have small degree damage. The estimate (3) retains the coefficient t even for a leaf containing arbitrarily many tiny test weights.

## 3. Squared marks and the independent width bill

Take \(0<\epsilon<1-2\beta\), \(q(t)=\min(t,t^\epsilon)\) at \(t>0\). The total weighted squared cost satisfies
\[
      T h^2\ll \sum_{\rm nodes}q(t)(b^2+w^2)
                     \ll_\epsilon q(T)+\sum_{\rm nodes}q(t) w^2 .       \tag{4}
\]
The first inequality is (2)–(3). For the second, at a split the child q values are at most \((5/6)^\epsilon q(t)\). For any \(\kappa>0\),
\[
             \sum_{\rm children}(b')^2\le (b+2w)^2
                              \le (1+\kappa)b^2+C_\kappa w^2 .
\]
Choose \((5/6)^\epsilon(1+\kappa)<1\) and sum, using the one-mark root. The recursive tree is finite because of geometric decrease until \(t\le1\).

Fix \(\mu>0\) small. Call a node expensive if \(w>\mu(b+(l+b)^\beta)\), as in [the endpoint calculation](terminal_endpoint.md#3-the-cost-of-all-expensive-nodes). At other nodes \(w\le\mu(2b+l^\beta)\). We claim that for any fixed \(p<P<1+Q\) one has
\[
          \sum_{\rm nodes}q(t)l^{2\beta}\ll_\epsilon n^{2\beta}T^{1-2\beta},
 \qquad
          \sum_{\rm expensive}q(t)w^2\ll_{\epsilon,\mu,P}
                                              n^{2/P}T^{1-2/P}.         \tag{5}
\]

At \(r\le t<2r,\ r=1,2,4,\ldots\), live nodes are the union of a bounded number of incomparable subfamilies by geometric decrease. Count the occurrence of this scale along each root path to give the coloring. Each incomparable family has disjoint private parts, total t at most T and at most \(T/r\) members. Its expensive nodes satisfy
\[
                              \sum w^P\ll_{\mu,P} n .            \tag{6}
\]
Here are the inputs to (6). At \(u\le w<2u\) the volume bound, low bound and width-to-compact argument of [the endpoint calculation](terminal_endpoint.md#3-the-cost-of-all-expensive-nodes) supply fixed-rate expanding subgraphs of order \(\Omega_\mu(w)\) in the respective J. Their common-cost test applies across the incomparable nodes because the marks are independent in J, and so the central blocks in the shared-label estimate have a positive fraction of private sites. At large u the [arbitrary-scale common bound](expander_common_front.md#8-removing-the-polynomial-scale-requirement) gives \(\sum w\ll_\mu n u^{-Q}\log^{200Q}(2u)\) on this band. The **physical** sites being tested in the ambient graph are those in the indicated central blocks. The test graphs need not be induced. Multiplying by \((2u)^{P-1}\) and summing geometrically gives (6), since \(P-1<Q\). At bounded u there are at most n incomparable nodes with any tests, each having private terminals.

Hölder on such a family now gives \(O(n^{2\beta}(T/r)^{1-2\beta})\) for its total \(l^{2\beta}\), and \(O_{\mu,P}(n^{2/P}(T/r)^{1-2/P})\) for its expensive \(w^2\). Multiplication by \((2r)^\epsilon\) and summation are valid since \(\epsilon<1-2\beta<1-2/P\). For all leaves with \(t<1\) together use weighted Hölder, since their private parts are disjoint, \(\sum t\le T,\ \sum t l\le n\), and \(\sum_{\rm expensive}t w^P\ll n\) by (6). This proves (5), including the case \(T<1\).

## 4. Finishing

Substitute the cheap estimates in (4) and absorb the \(O_\epsilon(\mu^2)\) multiple of the squared mark bill. The constants multiplying \(\mu^2\) are independent of \(\mu\). This yields
\[
          T h^2 \ll_\epsilon q(T)+\mu^2 n^{2\beta} T^{1-2\beta}
                         + C_{\epsilon,\mu,P} n^{2/P} T^{1-2/P}.
\]
On a contrary sequence \(T\ge c n/h^p\) with fixed \(c>0\), divide by \(Th^2\). The first contribution vanishes since \(q(T)\le T\). The last one is \(O_{\epsilon,\mu,P,c}(h^{2p/P-2})=o(1)\). The middle one is \(O_\epsilon(\mu^2 c^{-2\beta})\), made arbitrarily small before the large-order limit. This contradiction proves (1).

This route does not require the individual tests to be spanning, and no minimum-order comparison on a contracted graph is used. The missing lower certificate is a family of actual width-h supports of total fractional mass comparable to \(n/h^{2+\eta}\) under the pair capacities. We have no proof that a minimum must carry that much width.

[Finite controls](shared_endpoint_check.py) and [receipt](shared_endpoint_check.txt) check tree-depth and the terminal implication on all 1,253 atlas graphs, pair charges and weighted majority transfers on common-hub fixtures, and 100 rational exponent choices. They test the combinatorial accounting independently of all expansion and asymptotic inputs.
