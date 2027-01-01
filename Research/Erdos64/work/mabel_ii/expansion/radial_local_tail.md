# An upper tail for local star activation at the order of any closed region

1 January 2027 UTC. This is complementary to [the localized lower estimate](radial_local_stars.md). Here the test is the **finer local turn relation**. We use [the per-center rank test](shared_turns.md), [the block-rank calculation](shared_relative_basis.md) and [the real marked cover](../../astra63/all_boundary_names.md#actual-induced-pieces-with-only-one-global-cut). The last input permits arbitrary relative damage, without a fixed power relation between damage and order. A bridge or an articulation may make a local turn impossible forever. The proof keeps these costs separate.

## 1. Notation and result

Let X be any nonempty finite simple dyadic-free graph of order v at most the ordinary minimum. It need not be connected. Write z for its sites of degree below three, counting sites, and \(e=(1+z)/v\). Use
\[
      p=1/(1-\delta),\qquad q=1+p,\qquad b=p/q ,
\]
with \(0<\delta\le1/4\) no larger than the exponent of [all-scale paths](../../astra63/all_scale_paths.md#1-the-result). All implied coefficients here are unevaluated. At x join two edges of its star when a simple cycle of X of length at most L contains them both. Write \(c_x(L)\) for the resulting number of connected classes, counting isolated incidences, and \(r_x=c_x(\infty)\) for the count without a length restriction. Both are zero at an isolate. The number \(r_x\) is the number of blocks of X incident at x, including bridges.

With \(\tau_L(X)\) the codimension of the short span, for every integer \(L\ge3\) and some absolute \(\eta>0\),
\[
 \begin{aligned}
 \tau_L(X)+\sum_{d_X(x)\ge5}(c_x(L)-1)
    &\ll v\{L^{-q}\ln^{2q-1}(2L)+e^\eta\},\\
 \sum_x(c_x(L)-r_x)
    &\ll v\{L^{-p}\ln^{2p}(2L)+e^\eta\}.                         \tag{1}
 \end{aligned}
\]
The exponent on the length term in the first line is greater than two, and in the second greater than one. If \(z\le C_0 v^{1-\theta}\) for fixed \(C_0,\theta>0\), **replace both occurrences of \(e^\eta\) by e**, allowing the implied constants to depend on \(C_0,\theta\). Thus in this case only \(O(1+z)\) local transitions need be omitted for the respective moments below q and p. This omission is global over all indicated centers in X, allowing arbitrary degree at the marks.

In particular take \(X=G[U\cup\partial_G U]\) at either true minimum G. Here \(v=|U|+|\partial_G U|\), \(z\le1+|\partial_G U|\). The prices are evaluated using **only** the actual closed region. At interior sites the ambient classes of [the lower bound](radial_local_stars.md#1-statement) can only have fewer components than the local classes counted in (1).

## 2. Nonbridge blocks and a quotient representative

Put \(h=\tau_L(X)\). Use [the block summation](shared_relative_basis.md#1-the-rank-at-arbitrary-connectivity), which does not require the power condition on z until its final partition step. The ranks \(h_i\) at the nonbridge blocks sum to h. In the at most h contributing blocks the summed internal low counts are \(O(1+z+h)\). Indeed a low site there is either a private original low site or an articulation. In the block incidence forest, every leaf block of a tree with multiple blocks has a private low site except possibly a nonbridge block of order at least N by the one-defect comparison. There are at most four such large blocks because the block order sum is at most \(2v\le4N\). The summed branching degrees are thus \(O(1+z)\). This leaves at most two articulation charges per remaining contributing block.

For \(h>0\) the same construction gives a subgraph F of girth greater than L, of rank h and with m cyclic edges satisfying
\[
                   m\ll 1+z+v((h/v)\ln(2+v/h))^b .                \tag{2}
\]
It is the union of the cyclic edges from minimum connected supports for the short-cycle quotients of the contributing blocks. The estimate uses [the representative theorem](expander_quotient_support.md#1-the-support-bound) and concavity, with the low charges just counted. No girth claim about a graph obtained by merging several cut labels is needed. When \(h=0\) take F empty.

## 3. Making the logarithm local at arbitrary damage

Write \(V=\min(N,v/(1+z))\), with V at least \(1/(2e)\). We may assume V large by the hereditary edge bound \(2v\) from ordinary minimality. For \(2\le U_0\le V\) use the [actual induced cover](../../astra63/all_boundary_names.md#actual-induced-pieces-with-only-one-global-cut) at \(U_0\), with all low sites initially marked. For some absolute \(\rho>0\) there is a real set Y containing the initial marks, partitioning the rest into components I with their true exterior sets \(A_I\subseteq Y\), such that
\[
           |I|+|A_I|\ll U_0^{1/4},\qquad
           |Y|+\sum_I|A_I|\ll v U_0^{-\rho}.
\]
We can decrease \(\rho\) to at most \(1/4\). No temporary folded name is used here. Put \(U_0=\min(V,L^{3/\rho})\). Thus every closed component has order at most a fixed polynomial in L. The real label bill is \(O(v L^{-3}+v e^\rho)\).

Restrict F to the edges incident to each I. Apart from the repeated labels the total order of these restrictions is at most m because the retained vertices of F all have degree at least two in F. By [the elementary girth estimate](basis_moment.md#3-localizing-the-girth-estimate), each rank costs at most a constant times its order times \(\ln(2L)/L\). The hereditary edge bound needed in that argument holds since every subgraph has order at most the ordinary minimum. Gluing the components at their actual labels costs at most one unit of rank per extra copy. The edges inside Y cost at most \(2|Y|\). Thus
\[
               h\ll m\ln(2L)/L + v L^{-3}+v e^\rho .
\]
When \(h<v L^{-3}\) the desired bound on h follows at once. Otherwise \(\ln(2+v/h)\ll\ln(2L)\). Substitute (2). If its nonlinear term pays a fixed fraction of h, divide by \(h^b\) and use \(1/(1-b)=q\), \((1+b)/(1-b)=2q-1\). Otherwise the remaining terms suffice directly. We obtain
\[
                   h\ll v\{L^{-q}\ln^{2q-1}(2L)+e^\rho\}.          \tag{3}
\]
With the fixed power hypothesis on z, instead use [the sharper local rank](shared_relative_basis.md#1-the-rank-at-arbitrary-connectivity) which replaces \(e^\rho\) by \(e\ln(2L)/L\).

## 4. Counting local splits

Within every nonbridge block, the [activation calculation](shared_turns.md#2-splitting-the-vertices-before-measuring-rank) for one vertex is literal. On a split star, parity of selected incidences from one local class is a nonzero functional, since different incident edges in a 2-connected graph can be used together on a cycle. It kills the short span. The representative F inside that block must carry at least one edge end for every such incidence class, since its image surjects onto the quotient. Distinct pairs of site and local class use distinct edge ends. Summing over blocks proves
\[
                        \sum_x(c_x(L)-r_x)\le2m.                \tag{4}
\]
Bridge blocks contribute nothing here.

By (2)–(3) the right side of (4) is at most
\[
        O\left(v\{L^{-p}\ln^{2p}(2L)+e^{\rho b/2}\}\right).
\]
Indeed \(x\ln(2+1/x)\) is increasing, \(bq=p\), and \(x\ln(2+1/x)\ll x^{1/2}\) for bounded positive x. This proves the second line of (1) with \(\eta=\rho b/2\).

At power damage use the better rank input. Its second term in (2), after taking \(\ln(2+v/h)\ll\ln(2L)\) at \(h\ge v L^{-3}\), costs in normalized units at most
\[
             ( e\ln^2(2L)/L)^b
                     \ll e + L^{-p}\ln^{2p}(2L)
\]
by weighted arithmetic-geometric mean and \(p=b/(1-b)\). The case \(h<v L^{-3}\) uses monotonicity at \(h/v=L^{-3}\), sufficient since \(3>q\). This proves the improved error for all centers.

## 5. Degree at least five, including articulations

First use one 2-connected block K with \(a\) sites, \(z_K\) low sites measured inside K, and \(h_K=\tau_L(K)>0\). Then
\[
                  \sum_{d_K(x)\ge5}(c_{x,K}(L)-1)
                                             \le6 h_K+2z_K+4 .   \tag{5}
\]
Here \(c_{x,K}\) is computed inside K. We detail the modification of the [split-copy argument](shared_turns.md#2-splitting-the-vertices-before-measuring-rank). Replace each vertex by one separate site per local class, keeping the original edge set. Its components have an incidence graph with one center per component and one vertex node at each split, joined by the separate occurrences. If there are no splits there is nothing to prove. Otherwise this incidence graph is connected with minimum degree at least two, and has rank at most \(h_K\) since every short cycle survives the splitting. A degree-two center with both contacts at one original vertex forces the incidence graph to be just that center and vertex node, by 2-connectivity. The bound holds at once then.

A degree-two center with different contacts projects injectively into K. Except for a singleton edge, it is a 2-connected graph on the original sites, by edge-overlapping cycles. Its private sites have full K stars. With no private low site and order below N, each of its contacts has local degree at most two by the one-defect comparison. At most \(z_K\) degree-two centers can have a private low site, and at most two more can have order at least N, by disjointness of their \(N-2\) private sites and \(a\le2N-1\) when N is finite. Thus a vertex of K of degree at least five represented by exactly two occurrences must touch one of those exceptional centers or a branching center. Branching centers and branching vertex nodes together pay at most \(6h_K\) by the degree sum, using \(d\le3(d-2)\) for \(d\ge3\). The exceptional centers cost \(2z_K+4\), proving (5).

For the whole X, the articulations of degree at least five have
\[
                 \sum_{x:\,r_x\ge2,\ d_X(x)\ge5}r_x\ll 1+z.      \tag{6}
\]
Indeed \(r_x\ge3\) is already paid in the block forest. For \(r_x=2\), one of the two blocks has degree at least three there. It cannot be an ordinary nonbridge block of order below N with at most two joints and no private low site. Otherwise only its other joint could be bivalent inside it, contradicting the comparison. Nor can the block be a bridge. The remaining blocks are branching, have a private low site or have order at least N. Their summed joint counts are \(O(1+z)\) by the same forest bound.

Sum (5) over contributing blocks. Internal costs at a high articulation in a block where its local degree is below five are at most three per such occurrence. The baseline \(r_x-1\) is paid by (6) as well. This proves the first line of (1), with the same improved error in the power case.

## 6. Real cycle lengths represented by the bounds

For each vertex x and each block containing it, consider on its incident edges the complete metric of turn prices \(2+d_{K-x}(u,w)\), where u,w are the other ends. Use a minimum spanning tree in that metric, retaining nothing for a single incident edge. Each tree step is realized by one simple cycle through x. The number of its prices above L across all blocks at x is exactly \(c_x(L)-r_x\), since the subgraph of prices at most L has the same components as the minimum spanning forest up to that price. For degree at least five count the \(r_x-1\) impossible between-block joins separately as infinity.

Thus in (1) deleting the \(O(v e^\eta)\) most expensive entries from each **whole collection**, including all its infinities, gives the respective tails without additive error. Equivalently at \(z\le C_0v^{1-\theta}\) only \(O_{\theta,C_0}(1+z)\) entries need removal. The surviving w-th moments are \(O_w(v)\) for each fixed \(0<w<p\) at all centers and for \(0<w<q\) at degree at least five, by summing on dyadic scales. For the all-center collection, possible missing joins between different blocks were already excluded. Every realized price here is a simple physical cycle in X. No simultaneous use of different such cycles on one route is claimed.

At a site x with all incident edges retained from the larger graph G, a turn crossing ambient L classes is impossible at price at most L. For \(r_x=1\) one of the retained spanning-tree prices before the expensive-entry deletion must therefore exceed L whenever that site is split in G. At \(r_x\ge2\) the ambient split can occur solely across different blocks of X.

The latter exception for all-site moments is structural. For full-degree sites, outside \(O(1+z)\) exceptional incidences in X, every articulation has two incident blocks of local degrees at most two, by the proof of (6). Thus the remaining possibilities are a bridge and a bivalent contact, or two bivalent contacts. The two contacts of any ordinary nonbridge block in the resulting serial part are its two bivalents. These are precisely the long chains for which a physical return outside the closed region may be needed.

## 7. Opposing tests in a real region

For a closed region \(X=G[U\cup B]\) write \(a(U)\) for the number of sites of U belonging to at least two blocks of X and \(z_0\) for the count of original low sites of G in U. By [the lower estimate](radial_local_stars.md#1-statement) and (1),
\[
 \frac{|U|}{D_L^*}
  \ \le\ 1+|B|+z_0+a(U)
      +O\left(v\{L^{-p}\ln^{2p}(2L)+e^\eta\}\right).
\]
This holds for every L and does not assume that U is connected or polynomially large compared to its exposure. For power damage replace \(v e^\eta\) by \(1+z\). In a true minimum one can separately charge the whole block count at ambient scale by [the simultaneous contact bound](expander_bank_return.md#2-sharpening-the-block-count) or use a 2-connected selected block as in [the retained family](expander_bank_return.md#3-rank-in-the-retained-family). In the latter case, using its own marks and its intrinsic turns, the articulation term vanishes. The fixed-scale lower coefficient is still very large relative to these estimates. Neither (1) nor the comparison supplies an unrestricted ceiling.
