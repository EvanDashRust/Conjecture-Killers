# Full-star partitions with strictly subquadratic extraction order

1 January 2027 UTC. Use the hypotheses and \(a_*=1/(2-\zeta)>1/2\) of [the strict expansion transfer](expander_beyond_half.md#1-statement-and-constants), including the uniform path theorem. Let X be simple and dyadic-free, of order \(n\le2N\), with d prescribed marks including every site below degree three. For any fixed \(0<\epsilon<a_*\) and \(2\le s<n\) there are a set Y containing the marks and a partition of \(V(X)-Y\) into disjoint groups \(I_i\) with no intergroup edges and actual exteriors \(A_i\) satisfying
\[
             |I_i|+|A_i|\le s,\qquad
           |Y|+\sum_i|A_i|\ll_\epsilon
                     n s^{-a_*}+d(n/s)^\epsilon .              \tag{1}
\]
In particular at the ordinary minimum a side of exterior rate at most \(1/B\) is available at order \(O(B^{2-\zeta})\), or one may take the whole graph at that smaller order. Its exterior then has order \(O(B^{1-\zeta})=o(B)\). To obtain it average (1) with no original marks at \(s\) a sufficiently large constant times \(B^{2-\zeta}\). This conclusion does not supply the opposite lower bound on side order.

## 1. A large-node step

Use the [mark-dependent construction](expander_steeper_partition.md#2-threshold-depending-on-the-inherited-marks) with exponent \(a_*\). Fix large fanout R and \(J\ge100/\epsilon\). At order m with b inherited marks use the original coarse high-fanout step when \(b\ge m^{3/4}\). It costs \(O_\epsilon(bR^{\epsilon/2})\) excess sites and marks with coefficient independent of R. Otherwise set
\[
              t=\left\lceil\min(m^{a_*},Jm/b)\right\rceil ,
\]
with division by zero interpreted as infinity. Thus \(m^{1/4}\le t=o(m)\) up to rounding and \(b=O_J(m/t)\). A failure of expansion \(1/t\) gives the same weak split, with \(0<x\le m/2\) sites and \(y<x m^{-a_*}+bx/(Jm)\) exterior sites.

Suppose instead expansion is at least \(1/t\). By (1) of [the expansion proof](expander_beyond_half.md#1-statement-and-constants), \(b\gtrsim m/t\) when \(m^{-a_*}=o(1/t)\). In general we use also the following direct scale choice. **Reduce** the first entry of the minimum defining t to \(c m^{a_*}\) for a sufficiently small fixed \(c>0\), with \(c^{-1}\) greater than four times the constant of that bound. Then for all large m,
\[
                              b\gtrsim m/t .                    \tag{2}
\]
The first term of the weak split is accordingly multiplied by \(1/c\), harmless in the potential. Keep the coarse threshold as stated, since \(c m^{a_*}\ge m^{1/4}\) eventually.

Take the central 2-connected block B and its single-joint groups in this current graph. Each actual group has order at most t and contains a mark, by the one-defect test at order \(t+1<N\). Use a separate child for each group with its sole joint marked. This costs at most b repeated sites, and every group fits \(m/R\) eventually. In B mark its original marks and all such joints, at most \(2b\). If \(|B|\le m/R\) it can be one child. Otherwise the induced B of order v has expansion at least \(1/(2t)\), by the [sole-joint comparison](expander_power.md#5-removing-the-block-assumption), and \(2b=O_{J,R}(v/(2t))\).

Use the structural stop on **this block**, at inverse rate \(t'=2t\). If \(v> (t')^{2+\eta}\), use [the sub-half construction](expander_half.md) at fixed \(\gamma=\eta/2\), with the explicit smaller-t fallback if \(t'<v^{1/4}\). In this range \(t'=o(v/t')\). Otherwise \(v\gtrsim_R(t')^{2-\zeta}\) since \(v\ge m/R\), and the [shorter construction](expander_beyond_half.md#7-activation-and-stop) applies with arbitrary \(O_{J,R}(v/t')\) prescribed marks, charging every link with one such mark. In both cases use only the structural stop, before inferring low-count contradiction. It leaves \(o(v/t')\) exceptional anchors and a depth-first forest of height \(o(v/t')\) on the other anchors when charged edges are ignored. In the shorter case the height is \(O((t')^{1-\eta})\). There are at most \(2b\) charged links. Every charged link has nonempty open part. The explicit loss set and the surviving neighbors of implicit losses are \(o(v/t')\) and the implicit losses have total order \(o(v)\).

## 2. Counting only anchor ancestors

Use the [preorder construction](expander_partition.md#2-the-expanding-case-of-the-partition) within B, with the exceptional anchors, explicit losses and surviving implicit boundary in the repeated set F. Make a separate child for the implicit losses and F. The remaining slots and first groups, after removal of F, are now treated as **whole single nodes with physical weights**, attached below the deeper retained anchor, or alone when necessary. A charged link with two retained anchors instead attaches to one, with its remote pole recorded for that node. Old marks in attachments stay marked. The number of ancestors of any node is at most the depth-first height plus one. Each weight is \(O(t')=o(m)\). Only a charged slot can need its remote pole, and each such slot requires its own nonempty part unless that part was entirely in F, in which case no copy of a remote pole is needed.

Break the weighted preorder at threshold \(\lceil m/R\rceil\) without splitting any node. Add F, the anchor ancestors of the first site and all necessary remote poles in each window. Mark also the anchor ancestors of its last site and the original occurrences of all duplicated names. A whole private node is a leaf with no children, so no boundary ancestor list ever needs all the vertices of such a node. All edges except charged remote incidences are internal to a node, along comparable nodes or touch F. Thus every unmarked site retains its star and occurs only once. There are \(O(R)\) windows. Their orders after additions are at most \(3m/R\) eventually: each remote occurrence uses a nonempty private node, all other additions and the overshoot are \(o_R(m)\). The notation \(o_R(m)\) here means for fixed R.

The total cost in repeated sites and marks at all children together is \(O(b)+o_R(m/t)=O(b)\) with an absolute leading coefficient for large enough m at fixed R, by (2). Indeed the charged remote additions cost at most \(2b\), each with at most one original occurrence to mark. The old marks including the single-joint copies cost \(O(b)\). All other repetitions from F and boundary ancestors cost \(O(R)o_R(m/t)\). There is no additive \(O_R(t)\) mark loss here; such a loss could exceed (2).

Use the [same induction](expander_steeper_partition.md#3-the-induction) at \(a=a_*\), with the constant enlarged for the weak split term \(x m^{-a_*}/c\) and the large-node coefficient enlarged by an absolute amount. The high-fanout factor remains \(O_\epsilon(R^{\epsilon/2})\); choose R after its coefficient as there. The derivative and weight tests require only \(0<\epsilon<a_*<1\). The final accounting gives (1), including every repeated exterior name.
