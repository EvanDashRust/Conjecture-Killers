# A cycle-space estimate stable under arbitrary vertex deletion

1 January 2027 UTC. Combine [powered signed distance](signed_power.md) with [the connection exchange](minimum_support.md) and [the cut for nearby paths](expander_quotient_support.md#3-small-disjoint-neighborhoods-by-a-cut). This improves [the first deletion bound](deleted_support.md). The estimate involves the number of deleted vertices. In particular the rates below keep a fixed power gain even if the removed sites had very many neighbors.

## 1. Supporting any quotient

Let G be a simple dyadic-free graph of order \(n\le2N\), with z original low sites. Delete any h vertices Y. Fix a binary linear map on \(\mathcal C(G-Y)\) of rank \(1\le k\le n\). With \(\beta=1/2+\tau^2/10^5\) from [signed power](signed_power.md#1-result), some subgraph of \(G-Y\) of rank k maps onto its image, has no bridges, and costs
\[
                   \boxed{O(z+n^{1-\beta}(k+h)^\beta)}           \tag{1}
\]
actual edges. No connectivity of \(G-Y\) is required.

First take G 2-connected. In the separate components of \(G-Y\) choose connected supports with common image the desired one, minimizing total edges. Empty contributions are allowed. As in [the deletion argument](deleted_support.md#1-surjectivity-on-the-remaining-graph), their union has cycle rank k and satisfies the same ear exchange. There are at most \(3k\) segments, and distinct components of \(G-Y\) give no off-support intersections when working outside Y. Use [the interior windows](minimum_support.md#3-disjoint-neighborhoods-of-long-segments), taking
\[
             p=1/(1-\delta),\qquad R=20+\lceil(n/k)^{1/(1+p)}\rceil
\]
as the scale r of that construction. Set B there after fixing the slope from signed power. Instead of a least populated layer take disjoint Menger cuts from the sources to depth \(\lfloor R/2\rfloor\) off the support, in \(G-Y\). Keep the unchanged central interval and the off-support vertices reached before the cut, restoring their cut neighbors and those of surviving sources. The cuts count \(O(1+z+n/R^p)\) sites by [the packing bound](../../astra63/all_scale_paths.md#1-the-result) in the **original** 2-connected G. Indeed if the path count exceeds \(1+z\), disjoint paths of length \(\Omega(R)\) give that count times R bounded by C times its \(\delta\)-th power times \(n^{1-\delta}\). This application pays no degree losses at Y.

Restore all edges from the different disjoint central tests to the original Y, in one graph, omitting all other edges outside those tests. Their summed original low count in this comparison is \(O(z+kR+n/R^p)\). Each is its own component after deleting Y. Their actual distances are the prescribed interval lengths by the two contact inequalities in [the exchange proof](minimum_support.md#2-short-connections-in-the-minimizing-graph). The number of tests is \(O_B(k)\). Apply [signed power](signed_power.md) once on this auxiliary graph. It gives the total shortfall with cost
\[
          O_B(z+kR+n/R^p+n^{1-\beta}(k+h)^\beta).
\]
The first two scale losses are absorbed since \(p/(p+1)>\beta\). Pick B large enough to pay the two discarded windows of each segment from the positive slope. By [the one-circuit calculation](minimum_support.md#4-independent-physical-choices-and-one-averaging-step) this bounds the whole cyclic length of the support. Deleting the bridges proves (1).

For arbitrary G work in its original nonbridge blocks before deletion. Each remaining simple cycle lies in one such block. Order the blocks and take their image spaces in succession modulo the accumulated earlier image. The ranks \(k_i>0\) of the contributing steps sum to k. Applying the preceding proof to the projection onto the new coordinates suffices by induction on this list. The union of their bridge-free supports has rank k by the direct sum of the **original** block cycle spaces. If \(k_i\) exceeds the block order \(v_i\), one can simply take a minimum carrier there and use \(v_i+k_i\) edges, paid by \(O(k)\) in total, since an injective carrier has rank \(k_i\).

The summed orders are at most \(2n\). Summed internal low counts are \(O(1+z+k)\), and the summed deletion counts at most \(O(h+z+k)\). Indeed in the original block forest every leaf block needs a private low site or has order at least N by the sole-joint test. Large blocks cost \(O(1)\) by \(n\le2N\). Thus the total branching degree in the forest with at least two blocks per tree is \(O(1+z)\), as in [the original block summation](shared_relative_basis.md). Each contributing block with at most two joints incurs at most two extra low or repeated deletion charges. Isolated block trees need no joint charge. Hölder now bounds the sum of the nonlinear terms by \(O(n^{1-\beta}(1+h+z+k)^\beta)\). To absorb z here one must avoid raising it to a fractional power. The following sharper count does this.

Use the minimal subtree joining just the **contributing block centers and the Y sites** in each original incidence tree, omitting trees without any contribution. The number of these marks is at most \(k+h\). Every occurrence of a deleted site in a contributing block is a retained incidence. The total degrees of marked nodes are \(O(k+h)\) since all leaves are marked, even if many unretained leaves needed original low sites. Thus the nonlinear term uses only \(O(k+h)\) summed deletions. The previous low count enters linearly. This proves (1).

## 2. Long basis members after deletion

Keep the same order guard \(n\le2N\). Put
\[
              Q=1/(1-\beta)>2,\qquad w_L=\ln(2L)/L .
\]
If the original \(z=O(n^{1-\theta})\) for some fixed \(\theta>0\), then for all \(L\ge3\)
\[
          \boxed{\displaystyle
           \tau_L(G-Y)\ll_\theta n w_L^Q+
                             (z+n^{1-\beta}h^\beta) w_L .}       \tag{2}
\]
Here \(\tau_L\) is the codimension of the span of simple cycles of length at most L. For arbitrary z, replace \(\ln(2L)\) everywhere by \(\ln(2n)\) with no constant depending on \(\theta\).

Indeed choose the quotient by the short span. Remove output coordinates above n if necessary as in [the quadratic argument](quadratic_tail.md). Every subgraph of order u has at most \(8u\) edges. For \(N\ge 12\) split into five classes as evenly as possible. Any pair of classes has size at most \(2\lceil 2N/5\rceil<N\) when N is finite, so is 2-degenerate by strict comparison. Sum over all ten pairs. At infinite N use degeneracy directly. At \(N<12\) one can use \(11u\) instead by simplicity. The surviving rank k is therefore at least one eleventh the actual codimension, and its support has girth greater than L. Use [the localized girth estimate](basis_moment.md#3-localizing-the-girth-estimate) on it within G using this fixed linear edge bound in place of the coefficient two, at \(s=L^J\) for an integer \(J\ge\max(12,4/\theta)\). At \(s<n\) use [the explicit partition](expander_partition.md) with the inherited exponent reduced to \(\min(\theta/2,1/6)\). The original z term in that partition is \(O(n s^{-\theta})\) since \(n>s\). Thus the total cut cost is \(O_\theta(n L^{-3})\). At \(s\ge n\) no partition is needed. This gives
\[
               k\ll_\theta (z+n^{1-\beta}(h+k)^\beta)w_L+n L^{-3}.
\]
If the term using \(k^\beta\) supplies half of k, then \(k\ll_\theta n w_L^Q\), and otherwise (2) follows directly. The unpartitioned estimate uses just the original order bound in the girth test.

## 3. A second moment even with a moving set of removed hubs

At the actual ordinary or one-defect minimum, let \(\mathcal B\) be a shortest total-length basis of \(G-Y\). Write \(B_*=n^{1-\beta}(1+h)^\beta\). For \(1<s<Q\),
\[
       \max_{C\in\mathcal B}|C|\ll B_*,
               \qquad
       \sum_{C\in\mathcal B}|C|^s
                      \ll_s n+B_*^s\ln(2+B_*) .                 \tag{3}
\]
An empty basis has maximum zero. For the maximum, any missing short direction gives a nonzero quotient of dimension one annihilating every short cycle. By (1) this implies a longer cycle within a support of size \(O(B_*)\). For the sum, count by dyadic scales up to this cutoff using (2). The \(n w_L^Q\) term sums to \(O_s(n)\), the other to \(O_s(B_*^s\ln(2+B_*))\). Include triangles by the edge bound.

Consequently for every
\[
                  0\le\zeta< (2\beta-1)/(2\beta)
\]
one can choose a fixed \(s>2\) sufficiently near two so that **all** deletions of at most \(n^\zeta\) vertices leave a basis with s-th moment \(O_\zeta(n)\). The expression \(s(1-\beta+\zeta\beta)\) is strictly below one, hence the logarithm is absorbed. Arbitrary overlap among the deleted stars is allowed. This does not require the number of newly deficient vertices to be sublinear.

## 4. Isometric cycles, gaps and same-label distances

Take at most one isometric cycle in each of m distinct components of \(G-Y\). The same proof gives aggregate length
\[
                     O(z+n^{1-\beta}(h+m)^\beta) .              \tag{4}
\]
For a 2-connected host use the loops themselves and their isometry as in [the earlier deletion version](deleted_support.md#3-isometric-cycles-and-actual-terminal-gaps). For general G use the same sum over the original blocks as in §1 with at most m contributing blocks. Isometry persists in a smaller host containing the cycle. In particular for successive terminal path prices \(a<b\) in G,
\[
                      b-a+2\ll z+n^{1-\beta}(1+a)^\beta .
\]
Apply [the minimum exchange](../../astra63/metric_gap.md#what-survives-for-an-induced-cycle-or-a-restricted-metric) deleting at most a common outside sites. The same bound on an already punctured graph with h labels removed uses \(1+h+a\).

Finally in each component after deleting Y take **any** pair of different neighbors of one deleted label, choosing the label separately per component. Every internal price closes with two genuine edges, so \(E_i<2\). By [signed power](signed_power.md#1-result) the sum of these distances is \(O(z+n^{1-\beta}(1+h+m)^\beta)\), with z measured before deletion. In particular we may use the worst distance in each component, charging all the components even at a repeated hub. A small distance between neighbors does not require low incidence multiplicity or supply vertex-disjoint return paths at the same hub.
