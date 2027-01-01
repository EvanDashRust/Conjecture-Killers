# Cut returns at the order of the actual weak side

1 January 2027 UTC. This extends [the block-rank estimate](expander_bank_return.md#3-rank-in-the-retained-family) to disconnected physical regions and applies it to [the cut paths](shared_cut_returns.md). A separate [packing result](shared_pairing.md) gives disjoint ordinary interiors, with less control of the lengths. The two selections need not coincide.

## 1. The rank at arbitrary connectivity

Take a simple dyadic-free graph X of order \(v\le n\), where n is the least unrestricted order and \(n\le2N-1\) for finite one-defect minimum N. Write z for the number of sites below degree three. Suppose
\[
                   z\le C_0 v^{1-\theta}
\]
with fixed \(C_0,\theta>0\). Write \(q=1+1/(1-\delta)>2\) as in [the basis proof](expander_basis_moment.md#1-statements). Then
\[
         \boxed{\quad
          \tau_L(X)\ll_{\theta,C_0}
             v L^{-q}\ln^{2q-1}(2L)+(1+z)\ln(2L)/L,\quad L\ge3 .
                   \quad}                                      \tag{1}
\]
No lower bound on the orders of the individual nonbridge blocks is needed. An individual block can have exactly two bivalents or a positive fraction of its sites bivalent.

Indeed let \(h=\tau_L(X)>0\). The short-cycle quotient splits as a direct sum over nonbridge blocks, with dimensions \(h_i\) summing to h. Consider just the at most h blocks with positive \(h_i\), writing \(v_i,z_i\) for order and low count within such a block. We have
\[
              \sum v_i\le2v,\qquad \sum z_i=O(1+z+h).
\]
For the second bound use the incidence tree of all blocks including bridges and articulation sites in each nonsingleton component. In a tree with more than one block, every end block has a private low site, except possibly a nonbridge block of order at least N by the one-defect comparison. There are \(O(1)\) such large blocks by the first bound. The branching-degree sum over these trees is therefore \(O(1+z)\). A low site in a used block is either low in X or an articulation, and at most two articulation incidences at each used block are uncharged by that branching-degree sum. A low vertex appearing in several blocks is already an articulation. This proves the claim also for components consisting of a single block.

Apply [the connected quotient representative bound](expander_quotient_support.md#1-the-support-bound) to each used block with its own quotient. Deleting bridges and isolated sites in its representative gives a subgraph of girth greater than L and rank \(h_i\). The union F of these subgraphs still has girth greater than L and rank h, since a simple cycle of X lies in just one block. Write m for its number of edges and \(b=(q-1)/q\). By concavity of \(x\mapsto(x\ln(2+1/x))^b\) and the summed bounds,
\[
             m\ll 1+z+v((h/v)\ln(2+v/h))^b .
\]
For the concavity assertion \(x\ln(2+1/x)\) is increasing and concave, as one checks by differentiating twice. Apply the perspective inequality with weights \(v_i/\sum v_i\) and use \(\sum v_i\le2v\). The h term is absorbed since \(h\le2v\) by the ambient edge bound.

Apply the [localized girth step](expander_bank_return.md#3-rank-in-the-retained-family) directly to F inside X. This step needs only the partition of X, the inherited edge bound and the girth of F. Explicitly reduce \(\theta\) to at most \(1/4\), take \(J\ge\max(10,4/\theta)\), and use order cutoff \(s=\lceil L^J\rceil\). If \(s<v\) the partition at mark exponent \(\theta/2\) costs \(O(v L^{-3})\), since \(z(v/s)^{\theta/2}\ll v s^{-\theta}\). Keep only the F edges in those pieces. The [girth argument](basis_moment.md#3-localizing-the-girth-estimate) gives
\[
                        h\ll m\ln(2L)/L+vL^{-3}.
\]
Here \(|V(F)|\le m\) after deleting isolates. The same estimate holds without a partition when \(s\ge v\). Inserting the m bound gives (1): when \(h\ge v L^{-3}\) use \(\ln(2+v/h)=O(\ln(2L))\) and \(1/(1-b)=q\), and otherwise \(q<3\) suffices.

## 2. Charging just the breaks

Let U be a nonempty region of a true ordinary minimum G, with exterior \(B=\partial_G U\) of size \(b_0>0\), \(u=|U|\). Suppose \(b_0=O(u^{1-\theta})\) for some fixed \(\theta>0\). On **all** crossing incidences at once there are at most \(O_\theta(b_0)\) nonempty lists, and between successive incidences there are genuine physical transitions of [the cut theorem](shared_cut_returns.md#1-finite-comparison-with-any-simple-cycle-basis). Each is internal to U apart from its two labels in B. The total edge congestion is at most two. The lengths r satisfy, for \(1\le s<q\),
\[
                         \boxed{\sum r^s=O_{\theta,s}(u)} .       \tag{2}
\]
Constants here may also use the constant in the exposure estimate. This holds, for instance, on each [ambient extremal side](ambient_extremal.md) at fixed positive exponent.

Use \(X=G[U\cup B]\) and \(z\le b_0\). Every component meets each side by connectedness of G and the definition of B. There are \(O(1+b_0)\) components inside U by the degree-ordering charge in [the cut application](shared_cut_returns.md#2-consequences-for-weak-vertex-separators). Apply the cut argument on each component with the same L. Sum the size of the initial deletion from the metric forests, at most \(b_0\) edges. The remaining count above L is at most \(\tau_L(X)\) by (2) of that argument. Remove \(O_\theta(b_0)\) additional most expensive edges across the whole list, enough to pay the second term in (1) simultaneously for all L, since \(\ln(2L)/L\) is bounded. The final number above L is at most \(C_\theta v L^{-q}\ln^{2q-1}(2L)\). For \(L=1,2\) use the ambient edge bound directly. Summing on dyadic scales gives the s-th moment \(O_{\theta,s}(v)\). The same realization by a separate contour for each remaining tree gives (2). We have \(v=O(u)\).

## 3. Passing to a 2-connected single-apex test

In the [bounded fold with degree losses](shared_extremal.md#3-paying-a-small-amount-of-degree-damage-instead-of-avoiding-every-hit), write X for the connected folded graph with y distinguished, t for its ordinary order, q' for \(\deg_X(y)\), and d for its number of ordinary low sites. Put \(\xi=\alpha/32\), so \(q'\ge\xi t,\ d\le\gamma t\). In the fixed positive concentration regime take \(\gamma\le\xi/8\). The following additional conclusion uses only \(|X|<N\).

There is a 2-connected **induced block** K through y, of order k, with
\[
       d_K(y)\ge \xi(k-1)/4,\qquad
       2\le z_K\le 4\gamma(k-1)/\xi,\qquad
       d_K(y)\ge 4 ,
\]
where \(z_K\) counts low sites off y. To prove the claim take the components of \(X-y\), writing \(t_i,q_i,d_i\) for their order, y incidences and number of X-low sites. Every component contains an ordinary low site. Otherwise restoring y alone, or pruning it if a leaf, would contradict N. Hence components with \(q_i\le3\) cost at most \(3d\) incidences. Those with \(q_i<\xi t_i/4\) cost at most \(\xi t/4\), and those with \(d_i>4\gamma q_i/\xi\) at most \(\xi t/4\). The total is at most \(7\xi t/8\), leaving a component.

All its q_i edges to y belong to one nonbridge block K because their other ends are connected off y. Every low site off y in K is low in X or a joint of a hanging part inside that same component. Each such hanging group contains a distinct old low site, by restoring the joint and pruning it if necessary. Thus \(z_K\le d_i\) and \(k-1\ge q_i\). Since \(d_K(y)\ge4\) and \(k<N\), the strict comparison also gives \(z_K\ge2\). This proves the assertion. It preserves high independence when imposed on X.

For the [cubic logarithm order bound](shared_extremal.md#smaller-ceiling-at-fixed-defect-fraction), this yields \(z_K=O_\xi(k^{2/3}\ln(2k))\) as \(\gamma\to0\). Indeed \(k\le S=O_\xi((\gamma^{-1}\ln(2/\gamma))^3)\) and \(2\le 4\gamma(k-1)/\xi\). Thus (1) applies at any fixed \(0<\theta<1/3\). By §2 or its direct proof on K, the occurrences at y admit orders with \(O_\xi(z_K)\) breaks and total return moment \(O_{\xi,s}(k)\) for \(1\le s<q\). Each consecutive transition here is a true simple cycle in K through y, with edge congestion two. K is a comparison graph. This conclusion makes no claim to lift the transition through y to a single original label.
