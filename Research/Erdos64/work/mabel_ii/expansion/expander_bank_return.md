# Paying for all bank corridors with a single quotient

1 January 2027 UTC. This applies [the connected quotient support](expander_quotient_support.md) to [the extremal banks](extremal_banks.md), saving a strict power over the square-root bound on their block count. It also bounds the aggregate rank inside those same physical blocks. All constants associated with the disjoint-path estimate are unevaluated.

## 1. Contact distances without a common exterior choice

Let X be simple, dyadic-free and 2-connected, of order \(n\le2N\) with z low sites. Use \(p=1/(1-\delta),\ q=p+1,\ b=p/q>1/2\) as in [the rank proof](expander_basis_moment.md). Take h actual two-ended regions, edge-disjoint and never sharing sites except common ends. Every open site keeps all X incidences inside its own region. Require for each an actual exterior path between its two distinct ends avoiding the open region and its edges. Write \(d_i\) for the least true through length in that region. Then
\[
                \boxed{\sum_i d_i
                      \ \ll\ z+n((h/n)\ln(2+n/h))^b.}            \tag{1}
\]
A region consisting of a single prescribed real edge is allowed. Exterior paths may overlap arbitrarily. For \(h=0\) read the sum as zero.

Take one binary functional per region counting modulo two the selected incidences inside it at its first end. This functional is nonzero by the union of its interior and exterior paths. The map collecting these functionals has rank \(h'\le h\). Take a connected minimum-edge representative onto its **image**, using [the support proof](expander_quotient_support.md#1-the-support-bound). For every i, some binary even edge set in the representative has its ith coordinate equal to one. Decompose into simple cycles. One of them has the same nonzero coordinate. That cycle must traverse the region from one end to the other, by the interior star condition. It uses at least \(d_i\) distinct cyclic edges of the representative inside this region. Those charges are disjoint over the regions even though the witnessing cycles need not be. Apply the support bound and \(h'\le h\), using monotonicity of \(x\ln(2+1/x)\).

Here is a version for multiple contacts. Suppose each of several private edge regions is connected, all incidences off its specified contact set are private, regions share only contacts, and h is the **sum** of their contact counts. For each region P remove its open sites and all its edges from X, leaving all contacts. There is one subgraph inside each P joining all contacts in any one component of that exterior, with total edge count over P bounded by the right side of (1). In fact take **all** contact incidence parities in one map. If two contacts x,y are joined by an exterior path, take any internal x,y path too. Their binary sum has exactly x,y as odd-incidence sites inside P, even when the paths meet at other contacts. In a preimage inside the minimizing representative, the cyclic edges in P thus include a path from x to y, by the elementary parity condition per component. Taking all its cyclic edges within P works for all such pairs at once. This does not guarantee disjointness for multiple pairs in one region. If the image is zero, the assertion follows by using the empty subgraph.

## 2. Sharpening the block count

Use the closed pieces \(W_U\) after [the multiple-threshold selection](extremal_banks.md#2-several-thresholds-inside-a-single-partition), in the same 2-connected ambient graph with \(z\le1\). The total marked count \(Z\le2n/R\) pays every possible overlap and every missing incidence. Each piece is proper, connected, induced, and no unmarked site loses a star. As in [the block count](extremal_banks.md#3-dealing-with-every-corridor-at-once) its block incidence tree, retaining the marks, has no unmarked leaves. Split at marks and branching positions into \(O(Z)\) branching blocks or other designated single blocks, and \(O(Z)\) genuine serial chains. To see the count explicitly, keep the bipartite nodes of the blocks and of all articulation or marked sites, joining a block to each such site in it. Every block node has degree at least two. The summed degrees of branching nodes and of marked site nodes are \(O(Z)\). Take the branching block nodes separately, and split the remaining chains at every marked site, every real branching site and every site incident to a branching block. Interior block nodes on the resulting chains have degree two and their intermediate site nodes have degree two. A chain includes the whole physical blocks. Its only possible contacts to other pieces or blocks are its two end sites.

Single-block chains cost \(O(Z)\) in count. Every multi-block chain has a genuine exterior bypass by 2-connectivity of X, since one of two internally disjoint paths between its ends avoids its internal joint and cannot use any part of its interior. Intersections between different chains are only at shared contacts. In particular a shared edge with two marked ends cannot occur in a multi-block chain, since its block would then either be a branching block or a chain of its own. Thus (1) applies simultaneously. The minimum through length of each multi-block chain is at least its number of blocks. Consequently their entire block count m, including the other blocks and bridges, satisfies
\[
                 m\ll Z+z+n((Z/n)\ln(2+n/Z))^b
                         \ll n(\ln(2R)/R)^b.                     \tag{2}
\]
In the ordinary cutvertex case use this separately on the two lobes.

For the same scale \(s=\lceil R^{(1+2\eta)/a}\rceil\) as in [the bank theorem](extremal_banks.md#1-statement), now discard only blocks below \(R^{b-\mu}\) in the lower-size step. Their total order is \(O(n R^{-\mu}\ln^b(2R))\). The excess mark bound \(\sum_K(z_K-2)\le Z\) and the expansion inheritance there are unchanged. Thus one may require
\[
   R^{b-\mu}\le v_K\le2s<N,\qquad
   \operatorname{exp}(K)\ge c/(R^{1+\eta}\ln s),\qquad
   2\le z_K\le2+v_K R^{-1+\mu},                                 \tag{3}
\]
covering at least
\[
        n-O\big(n\{R^{-\eta\log_2(6/5)}
                                  +R^{-\mu}\ln^b(2R)\}\big)
\]
different unmarked sites. The interval \(v_K<R^{1-\mu}\) still forces exactly two marks. These bounds improve the guaranteed lower size, but (3) does not put every block above the threshold in [the escape test](expander_escape.md).

## 3. Rank in the retained family

For any fixed \(\theta>0,\ C_0>0\) a 2-connected X as in §1 with \(z\le C_0 n^{1-\theta}\) satisfies
\[
        \tau_L(X)\ll_{\theta,C_0}
                  n L^{-q}\ln^{2q-1}(2L)
                       +(z-2)_+\,\ln(2L)/L,\qquad L\ge3.         \tag{4}
\]
For clarity one can replace \(\theta\) by \(\min(\theta,1/4)\). In the [localized girth proof](basis_moment.md#3-localizing-the-girth-estimate) take piece cutoff \(s_0=\lceil L^J\rceil\) for a fixed \(J\ge\max(10,4/\theta)\). If \(s_0<n\), the [full-star partition](expander_steeper_partition.md) with mark exponent \(\epsilon=\theta/2\) costs
\[
       O(n s_0^{-a}+z(n/s_0)^{\epsilon})
                    = O(nL^{-3}),
\]
since \(z(n/s_0)^\epsilon\ll n s_0^{-\theta}\). If \(s_0\ge n\), apply the girth estimate directly. The elementary girth proof needs a constant upper bound on the average degree of every subgraph, available by the absolute linear edge result; the corresponding inequality for \(\ln(x-1)\) at \(x\ge2\) just has a changed fixed coefficient. In the partition case reinserting edges on the separator costs at most the same absolute constant times its order. The logarithm of the order cap is \(O_J(\ln(2L))\). Hence for a quotient representative with cyclic length m and rank h we obtain
\[
              h\ll_J m\ln(2L)/L+nL^{-3}.
\]
Substitute (1) of [the quotient support proof](expander_quotient_support.md#1-the-support-bound) with the original z term. A contribution from z costs \(O_{\theta,C_0}(z\ln(2L)/L)\). The other terms are treated in [the basis argument](expander_basis_moment.md#2-choice-of-the-subgraph). When \(h\ge1\), the part from at most two low sites is absorbed on the left for sufficiently large L. For bounded L enlarge the first constant. This proves (4).

Apply (4) to each K in (3), using its internal degree count, at most \(z_K\). The exponent \(\theta>0\) can be fixed since \(v_K\le 2s\) is a fixed power of R up to a fixed factor, and \(v_K\to\infty\). Summing and using \(\sum(z_K-2)\le 2n/R\) yields
\[
           \boxed{\displaystyle
               \sum_K\tau_L(K)\ll
               n L^{-q}\ln^{2q-1}(2L)
                        +\frac nR\,\frac{\ln(2L)}L .}            \tag{5}
\]
This counts internal binary cycle-space codimensions separately in the blocks. In particular, at \(L=\lfloor R^{1/p}\rfloor\) the sum is \(O(nR^{-1-1/p}\ln^{2q-1}(2R))\). There is no presumption that the internal ranks add as ranks of crossing cycles in the ambient graph.
