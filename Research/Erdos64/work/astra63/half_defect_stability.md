# The remaining cycle rank at the two sharp thresholds

31 December 2026 UTC. A stability consequence of [sharp defect density](half_defect_girth.md) under the same sparse vertex deletion to high girth and dyadic avoidance. Write
\[
   \beta(F)=|E(F)|-|V(F)|+\operatorname{comp}(F),\qquad
   \beta_B(G)=\max_{\Delta(F)\le B,\ F\subseteq G}\beta(F)
\]
for the binary cycle rank and its maximum in a degree-bounded subgraph. No order license is used.

## 1. Inequality and stability

At each fixed B,
\[
          b+\tfrac32 l_1+\tfrac12l_0
                        \ \ge\ \tfrac n2+\tfrac12\beta_B(G)-o(n).       \tag{1}
\]
Consequently if \(l_0+l_1=o(n)\) and \(b\le n/2+o(n)\), or more generally if the left side of (1) is at most \(n/2+o(n)\), removal of \(o(n)\) actual vertices leaves a forest. In particular this holds whenever the number below degree three is at most \(n/3+o(n)\). At bounded degrees one can instead remove \(o(n)\) edges.

Indeed \(\beta_B(G)=o(n)\) at every fixed B for these sequences. Choose B increasing sufficiently slowly so this remains true. Remove all vertices of degree above B. They number \(o(n)\) by the [average-degree bound](marked_girth_density.md#4-passing-to-arbitrary-degrees). The resulting graph loses at most \(\beta_B(G)\) edges in passing to a spanning forest. Remove one endpoint of each such edge. Both sharp examples in the original result have this sparse vertex deletion.

## 2. The potential

In the proof of [the uniform marked implication](half_defect_girth.md#4-a-uniform-marked-graph-implication) replace \(\Phi\) everywhere in the minimizing criterion, the upper bound and the cuts by
\[
                            \Psi(F)=\Phi(F)+\tfrac12\beta(F).
\]
Keep the original vertex weights W, including on every interior strand. Forests are unchanged. Removing a single site costs at most its degree in rank. For the two covering induced subgraphs at a cut with h shared vertices, the rank of their union is at most the sum of their ranks plus h. Indeed start with their disjoint union and identify the h shared vertices one at a time, each increasing cycle rank by at most one. Removing duplicate edges cannot increase rank. Thus the \(3h\) in the boundary inequality of that proof becomes \(7h/2\), still permitting the same slack 64. The cut expansion and bound on clean side sizes follow unchanged.

In summing the costs \(p(U)=\Psi(H)-\Psi(H-U)\) of clean sides to prove the positive robust count at each fixed degree bound, each such side of size s contributes at most one extra unit of rank. Its incident graph is a tree meeting the rest in at most two sites. The number of sides is bounded by the degree sum on robust sites. Thus if those sites were sublinear both the old exterior losses and the new rank terms would sum to \(o(N)\). All rounding is still at half-integer values.

At the reduced kernel K with a vertices and k edges we have
\[
                          \beta(H)\le k-a+1+o(N).
\]
In fact discard the omitted vertices outside J and every dirty side, whose total edge loss is \(o(N)\) at the fixed degree bound. Each remaining side at two robust sites represents one edge and otherwise adds just subdivisions and trees. Each remaining side at a single robust site is pendant. Direct edges between robust sites are absent. Thus the remaining rank is at most the rank of K. This graph is connected by connectedness of J and replacing each transit of a side by its edge.

Add this rank bound in [the kernel count](half_defect_girth.md#5-the-reduced-graph-and-the-diagonal-choice). With z bad representatives the resulting inequality is
\[
         (2\lambda-1)N-o(N)\le 2\Psi(H)-N\le 3z+1+o(N).
\]
The needed coefficient of N is still independent of the particular degree bound. Therefore the same nonbacktracking comparison proves the strengthened marked inequality \(\Psi(F)\le(1/2+\epsilon)|F|\).

## 3. Reintroducing the original graph

For the omitted labels Y and the power-path interiors T of [the projection](half_defect_girth.md#6-lifting-to-arbitrary-degrees-and-a-sparse-deletion-x), removal of \(Y\cup T\) from a subgraph of degree at most B loses rank at most \(B(|Y|+|T|)\). Its remainder has rank at most \(\beta(F)\), by monotonicity under taking a subgraph. Thus one can add \(\beta_B(G)/2\) to the original potential before the projection, with additional loss at most \(O_{B,j}(\eta n)+o(n)\). Taking the same limits, then excluding isolated vertices, proves (1). There is no claim about the total rank at an omitted vertex of unbounded degree.
