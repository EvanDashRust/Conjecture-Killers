# Full-star partitions from block escape

1 January 2027 UTC. This upgrades [the earlier partition](expander_power_partition.md) to every \(a=1/(3-\sigma)\) with \(0<\sigma<2\delta\) of [the expansion theorem](expander_multiscale.md). The new step is to change the expansion threshold at nodes with many inherited marks. A weak split there can pay its larger separator by the decrease of the weight on the old marks.

## 1. The statement

Take any finite simple dyadic-free X of order \(n\le2N\), and d prescribed marks including every site of degree below three. For fixed \(0<\epsilon<a\) and \(2\le s<n\) there is a set Y containing the marks and disjoint groups of sites \(I_i\) partitioning \(V(X)-Y\), with no edges between different groups, such that for the **actual** exterior \(A_i=\partial_X I_i\)
\[
       |I_i|+|A_i|\le s,\qquad
       |Y|+\sum_i |A_i|\le C_{\sigma,\epsilon}
                          \big(n s^{-a}+d(n/s)^\epsilon\big).       \tag{1}
\]
The closed groups can be taken connected. In particular ordinary and one-defect minima have balanced separators of size \(O_\sigma(n^{1-a})\). At the ordinary minimum a region of exposure at most \(1/b\) is available at order \(O_\sigma(b^{1/a})\), by averaging at this size or taking the whole graph when the size bound exceeds its order. The [comparable leaf construction](expander_partition.md#4-comparable-leaves-and-an-actual-hierarchy) now uses starting order \(O_\sigma((\lambda\eta)^{-1/a})\) for private loss fraction \(\lambda\) and final marked fraction \(\eta\). As there, this does not impose a lower bound on the order of the least weak side.

## 2. Threshold depending on the inherited marks

Fix a large fanout R, and a constant \(J\ge100/\epsilon\). Consider a large node of order m with b inherited marks. For \(b\ge m^{3/4}\) use [the coarse partition reduction](expander_power_partition.md#2-a-large-node-with-many-marks) unchanged. Its children have sizes at most \(3m/R\), with total marks and total excess order at most \(C_\epsilon b R^{\epsilon/2}\), the constant independent of R.

Otherwise take
\[
         t=\left\lceil \min(m^a,Jm/b)\right\rceil ,
\]
interpreting division by zero as infinity. Thus \(b=O_J(m/t)\) and \(t\ge m^{1/4}\). Suppose the expansion of this node is at least \(1/t\). By [block escape](expander_escape.md#1-result), **no** 2-connected block has order at least \(m/R\) for all sufficiently large m depending on R, J and \(\sigma\). Otherwise a sequence contradicts that result with \(\alpha=1/t\ge m^{-a}/2\), \(b=o(m)\) and \(b=O_J(\alpha m)\). In this invocation the node itself has order at most \(n\le2N\).

Apply the [single-joint decomposition](../../astra63/trunc_skeleton.md#two-rounds-of-maximal-small-sets) at \(M=t\). Its central 2-connected block has order below \(m/R\). Each maximal single-joint group has order at most t and contains an old mark by the sole-joint test at \(t+1<N\). Use one child per group with its actual joint, and one child for the central block. Mark the joint in both. Each child has size at most \(3m/R\) for large m, their total order is at most \(m+b\), and their total marks at most \(3b\). Every unmarked occurrence keeps its complete original star and has no copies.

Both types of high-fanout step therefore give
\[
             m_i\le3m/R,\quad
      m\le\sum_i m_i\le m+D_R b,\quad
                      \sum_i b_i\le D_R b,\quad
                D_R=3+C_\epsilon R^{\epsilon/2}.
\]
Choose R so large that \(D_R(3/R)^\epsilon\le1/8,\ 3/R<1/2\).

In the remaining case choose a witness of size \(0<x\le m/2\) with y exterior sites satisfying
\[
                           y<x m^{-a}+ bx/(Jm).                    \tag{2}
\]
Take children of sizes \(x+y,m-x\), preserving old marks and marking the y exterior sites in both. For all large m, \(y\le x/4\), so the larger size is at most \(m-x/2\). The increase in orders is y, that of marks is at most \(2y\). These are actual induced children as before.

## 3. The induction

Take
\[
  w(m)=\begin{cases}1&m\le s,\\8D_R(m/s)^\epsilon&m>s,\end{cases}
  \qquad g(x)=x^{-(a-\epsilon)},\qquad
  P(m)=Kms^{-\epsilon}\big(g(s)-g(s+m)\big).
\]
Bound total marked occurrences in all leaves by \(P(m)+w(m)b\). At \(m\le s\) this holds directly. For high-fanout steps \(w(m_i)\le w(m)/(8D_R)\) and the child marked charge is at most \(w(m)b/8\). The possible increase in the total P term is at most \(K s^{-a}D_R b\) by monotonicity of \(g(s)-g(s+x)\), absorbed for sufficiently large s after fixing K.

At a weak split all child weights are at most
\[
             w(m)(1-x/(2m))^\epsilon
                   \le w(m)(1-\epsilon x/(2m)).
\]
The old marks save at least \(w(m)\epsilon bx/(2m)\), regardless of their distribution. The two extra mark charges cost at most \(2w(m)y\). For the two P terms the saving before adding y is at least
\[
            c_{\sigma,\epsilon}K x(m/s)^\epsilon m^{-a}.
\]
Indeed integrate the derivative of \(-g\) from \(s+x\) to \(s+m\) in the x contribution, and use monotonicity for the other term. Increasing x to \(x+y\) costs at most \(2K s^{-a}y\) by differentiation. For large s the two costs proportional to y are at most \(3 w(m)y\) in total. Substitute (2). The old mark saving pays the part \(3w(m)bx/(Jm)\). Choose K large enough to cover the first term in (2), then s large to absorb the earlier error terms and satisfy the structural thresholds. This proves the induction. The constants depend on the previous coarse bound and the block escape threshold. For the finitely many bounded s enlarge the constant and mark every site.

Finally take Y to be the names marked in at least one leaf. Every site outside Y appears unmarked in exactly one leaf with its full original star. The old copying convention and the [full-star counting proof](expander_partition.md#3-potential-with-explicit-constants) give (1), increasing the constant by at most two. Splitting the closed groups by connected components does not create any extra copies.
