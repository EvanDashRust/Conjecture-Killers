# A universal tree-depth deletion at the critical exponent

2 January 2027 UTC. This uses the [terminal endpoint partition](terminal_endpoint.md). A short recurrence is enough, with no change to any physical comparison. Its point is to choose the **previous deletion itself** as the terminal list. Each surviving component then incurs at most the terminal cap in the next depth bound, irrespective of its order.

## 1. Result

Let X be a 2-connected dyadic-free host of order \(n\le2N\) with at most one low site and the full hypotheses of [the terminal endpoint theorem](terminal_endpoint.md#1-statement). Write \(\beta=1/(2+\eta),\ p=1/\beta\). Tree-depth is the minimum number of sites on a longest root path in a rooted forest on the graph's vertices with every edge joining comparable sites. The empty graph has depth zero. For every \(h\to\infty\), X admits a set Y and a partition of \(X-Y\) into nonadjacent groups \(I_i\) such that
\[
          \operatorname{td}(X[I_i])\le h,\qquad
              \boxed{\quad |Y|+\sum_i |\partial_X I_i|
                                    =o(n h^{1-p}).\quad}        \tag{1}
\]
Consequently
\[
                             \operatorname{td}(X)=o(n^\beta).   \tag{2}
\]
These are simultaneous statements for **all** its subgraphs. Any subgraph of depth at least \(2h\) meets Y in at least h different sites. Indeed deleting r arbitrary sites can decrease tree-depth by at most r, by restoring those sites on a common ancestor path. This applies also if arbitrarily many incidences are lost at one of the restored sites. In particular (1) gives a small physical set hitting every large pathwidth or treewidth witness in many sites, since each of those widths plus one is at most tree-depth. For pathwidth use bags consisting of the ancestor stack at successive vertices of a preorder traversal.

The same Y works for every minor of X. Drop branch sets meeting Y and group all others by their actual group. Within any group every connected branch set has a unique shallowest site ancestral to its entire set. This follows by following edges between comparable sites along a connected path. If two branch sets are adjacent their shallowest sites are comparable. Restrict the physical ancestor order to these distinct shallowest sites. This proves the same depth cap for the surviving minor. The deleted branch sets and cost of repeated exterior names in the minor are bounded by the same left side of (1), by the [branch boundary argument](terminal_partition.md#5-exact-minor-and-opposing-interpretation). This is an order-of-deletion assertion with no hypothesis on the number or cost of the model's individual sets.

## 2. The recurrence

For integers \(j\ge1\) write \(r(j)\) for the smallest number of sites whose deletion leaves depth at most j. If \(r(j)\le j\), the whole host already has depth at most \(2j\). No deletion or boundary is needed at that cap. Otherwise take a minimum set R at j. Mark the possible original low vertex and prescribe **all unmarked sites in R** as terminals, of number M between j and \(r(j)\). Apply the terminal partition at cap j. Every remaining group \(I_i\) contains at most j members of R, because the original mark if present belongs to the new deletion. Therefore
\[
               \operatorname{td}(X[I_i])
                   \le j+\operatorname{td}(X[I_i-R])\le2j.
\]
Write \(C(2j)\) for the minimum cost as in (1) with this depth cap. For some function \(\omega(j)\to0\) independent of n,
\[
             r(2j)\le C(2j)\le
                 \omega(j)\, n^\beta (r(j)/j)^{1-\beta}.         \tag{3}
\]
In the case \(r(j)\le j\) the left two terms vanish. In the other case the one-mark term in the partition bound, at any fixed exponent below \(1-\beta\), is absorbed because \(n\ge M\ge j\to\infty\). Uniformity of the little-o in that theorem is used precisely here.

Normalize \(u(j)=j^{p-1}r(j)/n\). Then
\[
        \frac{(2j)^{p-1}}{n}\,C(2j)
                   \le 2^{p-1}\omega(j) u(j)^{1-\beta}.        \tag{4}
\]
The cancellation is exact since \(p(1-\beta)=p-1\). On dyadic j the u values are bounded uniformly. Indeed start after \(2^{p-1}\omega(j)\le1\) permanently and use the trivial \(u(j)\le j^{p-1}\) at the fixed starting scale. Applying (4) again gives the little-o in (1) on dyadic scales. Monotonicity of the cost with depth gives it at all scales, by rounding down. Finally set \(h=\lceil\epsilon n^\beta\rceil\) for fixed \(\epsilon>0\). The deletion cost is \(o_\epsilon(n^\beta)\). Restoring the deletion above the entire surviving forest and then reducing \(\epsilon\) proves (2).

There is a nested version for the deletion order alone. At each dyadic h take the union of all the selected sets at larger dyadic caps and at h. Its size is still \(o(n h^{1-p})\) by geometric summation, and the surviving depth remains at most h. No repeated exterior count is inferred after intersecting unrelated groupings.

## 3. An arbitrary number of original losses

Under the [ordinary terminal partition](terminal_partition.md#1-the-estimate), without the extra compact-core hypothesis for the little-o, take **any** simple dyadic-free graph of order \(n\le2N\) with d prescribed marks covering its low sites. For every fixed \(\sigma>0\) and integer \(h\ge2\) there is a partition as in (1), with Y containing all d marks, at total cost
\[
                   O_\sigma\left(n h^{1-p}
                              +d(1+d/h)^\sigma\right).           \tag{5}
\]
In particular \(\operatorname{td}(X)\ll n^\beta+d\), with no logarithmic multiplier even when d is large. Under the stronger hypotheses of §1 with \(d\) arbitrary extra marks in that same ambient graph, the first term in (5) can be replaced by \(o(n h^{1-p})\) as \(h\to\infty\).

Indeed fix \(0<\epsilon<1-\beta\) so that \(\epsilon/(1-\epsilon)\le\sigma\). Use \(r(j)\) as before, counting just sites and imposing no extra marking requirement in this auxiliary minimum. Apply the terminal partition with the d marks, using as terminals the unmarked part of a minimum deletion. If their number is at most j, delete just the marks and group the rest together. That costs at most \(2d\) and achieves depth \(2j\). In the other case bound the terminal number by \(r=r(j)\). For any fixed small \(a>0\), the first cost obeys
\[
                  C_\epsilon d(r/j)^\epsilon
                   \le a r + C_{a,\epsilon}d(1+d/j)^\sigma
\]
by Young's inequality. The volume cost likewise satisfies
\[
      c(j)n^\beta(r/j)^{1-\beta}
             \le a r+C_{a,\beta} c(j)^{1/\beta} n j^{1-p},
\]
with \(c(j)\) bounded and tending to zero in the stronger case. Each next deletion and the corresponding repeated-name bill therefore cost at most \(2a r\) plus the two indicated error terms. Take \(2a<2^{-2-\max(\sigma,p-1)}\) and sum over doubling steps from \(r(1)\le n\). The earlier errors are dominated by a geometric series relative to the respective final terms. A coefficient tending to zero in the volume term remains so, by splitting off a fixed finite initial part. Rounding the depth cap down to the previous power of two gives (5) at every order. Taking \(h=\lceil n^\beta+d\rceil\), increasing to two as necessary, and adding the deletion above the retained forest gives the stated whole-depth bound.

## 4. Scope

For an arbitrary physical minimum including a cutvertex, use the theorem on its two true one-defect lobes separately. Put the shared site into the deletion if necessary. When \(r(j)\) for both lobes is at most j there is no need to delete the joint at the larger cap \(2j+1\), since one root above the two forests suffices. Otherwise the extra one is absorbed at growing j, since (2) in at least one lobe forces \(n\gg j^p\). For repeated exterior counts the joint can be handled by adding it to the deletion from the outset at **each** lobe using the marked partition step when the lobe needs a split. When a lobe already fits in the smaller depth allowance, simply use its vertices off the joint as one group. If both fit by the direct test, take the whole graph as one group at the indicated cap.

A matching lower test for a ceiling is that a physical minimum or any minor forces at least \(c n/h^{1+\eta}\) vertex deletions to reach depth h at some unbounded h. Such a lower estimate is not proved here. Equation (1) controls the number of vertices and distinct exterior names, with no claim of an edge cut of the same order. The [fractional width test](shared_pair_endpoint.md) treats common hubs via pair capacities separately.

[Finite controls](shared_endpoint_check.py) and [receipt](shared_endpoint_check.txt) check tree-depth and the terminal implication on all 1,253 atlas graphs, pair charges and weighted majority transfers on common-hub fixtures, and 100 rational exponent choices. They test the combinatorial accounting independently of all expansion and asymptotic inputs.
