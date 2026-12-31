# What the length-only deletion equations can miss

31 December 2026 UTC. A finite obstruction for one algebraic approach. In particular imposing **all** residual rank tests simultaneously, retaining each cycle length separately and the parity of each profile multiplicity, still allows a numerical family with no dyadic member at any prescribed lower length scale. No graph realizing the table is claimed.

## 1. A common system

Take an actual finite simple graph G of cycle rank r. Form the binary polynomial
\[
                 F(X)=\sum_{\mathcal C}\prod_{C\in\mathcal C}X_{|C|},
\]
over all families of edge-disjoint simple cycles, including the empty one. Each monomial represents a multiset of lengths. The empty coefficient is one. Its weighted degree with \(X_i\) of weight i is at most \(M=\sum_v\lfloor d_G(v)/2\rfloor\). In the minimum-degree-three class \(M\le2r-2\) for connected G.

Make the substitution
\[
                 X_j=(1+u)^j+z_j,\qquad
             \mathrm{wt}(u)=1,\qquad \mathrm{wt}(z_j)=j .
\]
**Every resulting monomial has weight at least r.** Indeed on choosing the z terms of a subfamily W, the remaining factor summed over the possible completions is the even-support polynomial of \(G-W\) at \(1+u\), by [the odd decomposition identity](dyadic_slack_rank.md#2-the-deletion-identity). It vanishes to order at least \(r(G-W)\ge r-\sum_{C\in W}|C|\). This proves the joint statement. It includes all orders of divided derivatives at the indicated points, with the length bound on deleted rank.

This is the universal tail of that test when only the lengths are kept. It allows substitution of \(1+u\) by any series with constant term one and of each \(z_j\) by any series of order at least j. In particular the series can have several indeterminates, using total degree as order.

For example the same order is required when
\[
                 X_j=(1+u)^j\prod_a\big((1+v_a)^j+v_a^j\big).
\]
Use \(1+u\) times the product of the \(1+v_a\) as new principal series. Every remaining term has order at least j. On subcubic graphs the factors in parentheses are the [cycle matching polynomials](matching_layers.md#2-what-the-test-says-in-lengths) at separate matching variables \(v_a(1+v_a)\). This explains a failure of adding repeated full matching tests with weights uniform by length. Edge-dependent data, graph-specific rank losses and positivity away from characteristic two lie outside this statement.

## 2. Eight profiles at every power rank

Take \(p\ge4\) a power of two, and \(r=2p\). Use the empty profile, the singleton \(2p+1\), and the six pairs
\[
\begin{array}{lll}
  (p-1,p+1), &(p-1,p+2), &(p-1,2p+1),\\
  (p-1,2p+2), &(p+1,2p-1), &(p+2,2p-1).
\end{array}
\]
Use coefficient one on each of them. None of the lengths is dyadic. They all lie between \(p-1\) and \(2p+2\). The largest weight is \(3p+1\le2r-2\). The only nonempty profile of dyadic total is \((p-1,p+1)\). Treating this sum as a single simple cycle would give an incorrect inference.

Put \(t=1+u\). With no z present the polynomial is exactly \(1+t^{2p}=u^{2p}\). All terms using two z's already pay at least \(2p\). The one-z coefficients requiring checks are
\[
\begin{array}{c|c|c}
 j & [z_j]F & \text{order at one in } t\\ \hline
 p-1   & t^{p+1}(1+t)(1+t^p) & p+1\\
 p+1,\ p+2 & t^{p-1}(1+t^p) & p\\
 2p-1 & t^{p+1}(1+t) & 1 .
\end{array}
\]
They satisfy every required bound. In particular even retaining a nonzero leading term in the principal series, as in an odd spanning-tree count, need not prevent the formal obstruction.

For arbitrary sufficiently large r and a fixed desired minimum member length b, take the binary decomposition of the part of r rounded **up** to a multiple of a power of two \(L\ge 2(b+1)\), \(L\ge8\). Multiply the indicated polynomials for its distinct binary summands. Orders add, so the result obeys the test through r. The empty coefficient is one and all lengths are at least b. Weighted degree is at most \(3r/2+O(L+\log r)\), thus at most \(2r-2\) eventually. The two-member limit applies only to the single power-rank example.

## 3. Scope and controls

The obstruction is to the **simultaneous length-only equations**. It has no edge set on which to test the real projection ranks, a forced part of a route, or a cut contraction. Finding an inconsistent system on an actual subgraph can still be useful. A search on small integer partitions gave the first table. The [independent checker](check_length_only.py) expands the actual family polynomial on small graphs, verifies the proposed obstruction and sorting of the profiles by ordinary integer length, and checks prefix ranks for the products. Its [receipt](check_length_only.txt) has no census of large graphs.
