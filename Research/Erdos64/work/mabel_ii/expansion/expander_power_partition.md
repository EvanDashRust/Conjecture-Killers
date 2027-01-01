# The improved power at every separation scale

1 January 2027 UTC. This gives the full-star form of the [strict exponent improvement](expander_power.md), keeping repeated actual labels paid on all final groups. The refinement over [the explicit profile](expander_partition.md) uses the unevaluated all-scale path estimate.

## 1. Result

In a simple dyadic-free graph X of order \(n\le2N\) mark d sites including all sites of degree below three. Take
\[
       a=\frac1{3-\delta/32}>\frac13,\qquad
                 0<\epsilon<a ,
\]
with \(\delta\) as in [the expansion estimate](expander_power.md#1-statement-and-parameters). For all integer \(2\le s<n\), there are an actual set Y containing the marks and disjoint nonadjacent groups \(I_i\) partitioning \(V(X)-Y\), with actual exterior sets \(A_i\subseteq Y\), satisfying
\[
       |I_i|+|A_i|\le s,\qquad
       \boxed{|Y|+\sum_i |A_i|\le C_\epsilon
                            \left(n s^{-a}+d(n/s)^\epsilon\right).} \tag{1}
\]
One can require each closed group to be connected. In particular a balanced separator at either order minimum costs \(O(n^{1-a})\) sites. At such a minimum one can take \(s=O((\eta\lambda)^{-1/a})\) in the [logarithmic-depth construction](expander_partition.md#4-comparable-leaves-and-an-actual-hierarchy), with \(\eta\) the prescribed marked fraction and \(\lambda\) the total private loss fraction. A set of prescribed relative exposure at most \(1/b\) is guaranteed at order \(O(b^{1/a})\) at an unrestricted minimum, for \(b\ge2\). Use (1) by averaging, or take the whole graph if s would exceed its order. This does not give a lower bound on the minimum order of a qualifying region.

## 2. A large node with many marks

Fix a large integer R depending only on \(\epsilon\) and the constants below. At a node of order m with b inherited marks and \(b\ge m^{3/4}\), use [the previous one-third estimate](expander_partition.md#1-partition-statement) with second exponent \(\epsilon/2\) instead of \(1/6\), stopping at size \(\lfloor m/R\rfloor\). This previous estimate is also available from [the original profile](../third_separator.md#1-partition) with \(\ln^{4/3}\) in place of ln, at \(m\le2N-1\). For clarity, in §§2–3 of the explicit argument simply use
\[
    g(x)=x^{-(1/3-\epsilon/2)}\ln(2x),\qquad
     w(m)=100(m/s)^{\epsilon/2}\quad(m>s),
\]
and the matching change in the potential coefficient \(s^{-\epsilon/2}\), choosing the **old** fanout large enough for \((3/R_{\rm old})^{\epsilon/2}\le1/100\). Use constants depending on \(\epsilon\). If necessary enlarge the old scale denominator \(2^{17000}\) in the pruning step to make the old U child fit that fanout. Alternatively \(|U|=O(m/\ln(2m))\) there, so its size is already sufficient at any fixed old fanout for sufficiently large m. The derivative of the changed g costs a fixed positive fraction of \(g(x)/x\) for large x. The same induction gives the claimed old bound, with no use of the improved a.

Create one child per closed group and a marked singleton child for every deleted site in the old Y, even if the name also occurs in some groups. Different copies are marked everywhere. The sum of child marks and the total order in excess of m are each at most
\[
 C'_\epsilon\left(m^{2/3} R^{1/3}\ln(2m)+bR^{\epsilon/2}\right)
                         \le C''_\epsilon b R^{\epsilon/2}
\]
for sufficiently large m depending on R, since \(b\ge m^{3/4}\). The last constant is independent of this new R. No path bound on a graph with this many missing stars has been used.

## 3. A large expanding node with fewer marks

Assume \(b<m^{3/4}\) and expansion at least \(1/t\) with \(t=\lceil m^a\rceil\). Use the first round of the central decomposition, grouping all hanging components at each joint. Each such group has order at most t and includes at least one old mark, by the sole-joint test of [the block reduction](expander_power.md#5-removing-the-block-assumption). Make each group with its joint a child, marking the joint both there and in the surviving 2-connected block B. These children use at most \(2b\) marks and at most b repeated joints. Block B has expansion at least \(1/(2t)\) by the same complement argument. The number of inherited or new marks there is at most \(2b\). All sites off them keep their entire stars from this node.

If \(|B|\le m/R\), take it as one child. Otherwise \(|B|\ge m/R\); the bound \(2b=O_R(|B|/(2t)^{1/2})\) follows from \(a<1/2\). Here \(2t\le C_R |B|^a\), \(2t\ge |B|^{1/4}\). Use the **structural** output of [the improved proof §4](expander_power.md#4-stopping-at-labels-and-completing-the-count) on B at \(2t\). There is no need for B to have fewer marks than the lower threshold in its final contradiction. The implicit pruning losses are \(o_R(m)\), their surviving neighbors plus explicit losses and exceptional anchors cost \(o_R(m/t)\), and ordinary skeleton paths after the two types of charge have \(O(t)\) steps. At most \(2b\) charged links need a remote end.

Now use [the preorder windows](expander_partition.md#2-the-expanding-case-of-the-partition) on B with the new R. The implicit losses fit in a single child for large m. The other children have the same construction, costing at most twice the number of charged links plus \(O_R(m^{1-a})\) extra marks. Adding the hanging children gives child sizes at most \(3m/R\), total marks and order satisfying
\[
                \sum b_i\le 8b+O_R(m^{1-a}),\qquad
            m\le\sum m_i\le m+8b+O_R(m^{1-a}).                 \tag{2}
\]
All repeated joints in any of these children are marked. Every unmarked site occurs in just one child with its whole star. The argument includes the case where most of the volume is in the one-joint groups. Treating their terminal paths as paths in B would be unjustified.

## 4. Carrying the potential

Choose R so large that for \(D_R=8+C''_\epsilon R^{\epsilon/2}\),
\[
                      D_R(3/R)^\epsilon\le 1/8,
                          \qquad 3/R<1/2.
\]
At sufficiently large s and \(m>s\), the outputs of §§2–3 both have
\[
             m_i\le3m/R,\qquad
     \sum b_i,\ \sum m_i-m \ \le D_R b+C_R m^{1-a}.
\]
Here \(\sum m_i\ge m\). Set \(w(m)=1\) at \(m\le s\) and \(w(m)=8D_R(m/s)^\epsilon\) otherwise. Every such child then has weight at most \(w(m)/(8D_R)\). Use
\[
          g(x)=x^{-(a-\epsilon)},\qquad
          P(m)=K m s^{-\epsilon}(g(s)-g(s+m)).
\]
We claim that the number of final marked occurrences below this node is at most \(P(m)+w(m)b\).

In §§2–3 each \(g(s+m_i)-g(s+m)\) is at least \(c_\epsilon m^{-(a-\epsilon)}\) by integration from \(s+m_i\) to \(s+m\). The potential decrease is therefore at least
\[
  c_\epsilon K (m/s)^\epsilon m^{1-a} -
                         K s^{-a}(D_R b+C_R m^{1-a}).
\]
The marked charge on all children is at most \(w(m)b/8+w(m)C_R m^{1-a}/(8D_R)\). First choose K sufficiently large, then take s sufficiently large to absorb the remaining terms.

If instead expansion is below \(1/\lceil m^a\rceil\), take a set of size \(x\in[1,m/2]\) with exterior size \(y<x m^{-a}\). Use the two children of sizes \(x+y,m-x\), with all y exterior sites marked in both, as in the old proof. The potential decrease before adding y is at least
\[
                     c_\epsilon K x (m/s)^\epsilon m^{-a}.
\]
This follows from the same integration between \(s+x\) and \(s+m\). The extra costs are at most \(2w(m)y+2K s^{-a}y\), covered by the same order of choices. At \(m\le s\) the claim is immediate. For bounded s enlarge the constant in (1) and make all sites marked. Taking Y to be the sites marked in any leaf gives (1) by the [full-star argument](expander_partition.md#3-potential-with-explicit-constants). Connectivity of the closed groups can again be imposed by splitting them into their connected components.
