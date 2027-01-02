# Expansion by simultaneous choices on both sides at a smaller price

2 January 2027 UTC. We can impose the [two-sided adjustment condition](two_shores.md) in the [short-cycle lower bound](cycle_neighborhood.md), retaining the exponent. This also permits a polynomial improvement on the price needed for a pair at the critical separator. The adjacency condition below is physical but includes pairs which need not be adjacent in the original graph.

## 1. The simultaneous statement

Let X be finite simple dyadic-free, 2-connected of order \(n\le 2N\), with at most one site of degree below three. Use the numerical one-defect cutoff N, [guarded path exponent and generator estimate](cycle_reach.md#1-result), and the [fixed small-slot local test](finite_private.md). Keep \(\delta,q,\rho,L,\Phi(n),H_R\) from [the short cycle proof](cycle_neighborhood.md#1-the-scale) and [the two-sided proof](two_shores.md#1-statement). Thus
\[
 \begin{gathered}
  q=1+1/(1-\delta)>2,\quad L=2-1/q,\quad
  \rho=\delta q/(q+1-\delta),\quad
           \Phi(n)=n^{1/q}\ln^{1-1/q}(2+n),\\
        H_R=R\left(1+\frac{R^{1+1/q}}
                       {n^{1/q}\ln^L(2+n/R)}\right)^\rho .
 \end{gathered}
\]
Fix \(k\ge1\). For \(C\Phi(n)\le R\le n\), with C a sufficiently large constant, partition the sites as \(A,S,B\) with **no physical A,B edge**. At all sufficiently large n suppose
\[
     \min(|A|,|B|)>K_k(1+|S|),\qquad
                              |S|\le c_k H_R                    \tag{1}
\]
for sufficiently large fixed \(K_k\) and sufficiently small fixed \(c_k>0\). There is a single physical simple cycle with k independently variable ordinary sections in A and k more in B, with every price at most R. All ordinary choices are bounded in terms of k and all their closed supports are pairwise disjoint.
One can require one oriented type on each side. The actual power-of-two locations are not specified in this assertion.

Consequently at a linear split with separator cost as in (1), there are
\[
                     \Omega_k\big(\min(n,H_R)\big)
\]
such cycles with **pairwise disjoint supports of all designated sections** across the list, after reducing \(c_k\) by a constant depending also on the linear fraction. To see this, move just those supports into S after each selection. Each iteration adds bounded order, and the graph is unchanged. The remaining parts of the cycles can overlap, and the same contact can be used repeatedly.

## 2. Turning the middle carrier into a contradiction

Use the lemma [on bounded private adjustments](finite_private.md#1-local-lemma) on the original graph marking S and the one possible low site, separately in the graph of edges meeting A and in the graph of edges meeting B. In each graph the only possible sites missing ambient incidences are in S. By the first part of (1) both tests succeed. In X call an edge red if it meets the open part of **any** such bounded network lying openly in A, with k unit choices inside A and the network size bound of that lemma. Define blue in B similarly. These families are disjoint. Their sites on boundaries need not be distinct.

If a cycle of length at most \(R/2\) contains both colors, take witnessing networks at the two edges. The two open sets are disjoint and nonadjacent, and any shared network contacts are outside both. The cycle crosses both networks, each between its two contacts. A cycle entirely inside one network cannot contain the other color. The two through passages can be replaced independently, paying an additional \(O_k(1)\) for the two bounded networks together. All contacts stay fixed. This gives the assertion.

Otherwise the [edge distance](cycle_neighborhood.md#2-the-short-cycle-separating-the-two-sides) between the red and blue families exceeds \(R/2\). That metric step used only two nonempty edge lists and a basis at sufficiently small price. It did not need the lists to contain every edge incident to A and B. Use that step at \(R/2\), increasing C to allow the basis bound.
We get a specified edge e with every cycle through e of length at most \(R/6\) missing both colors, and one seed cycle through e of length in \([R/20,R/20+\lambda_1(X)]\).

Use the actual growth in [§§2–3](cycle_reach.md#2-growth-within-the-price-allowance) at \(d=D=\lfloor R/20\rfloor\) and this one seed. In that proof \(D/F\to\infty\) uniformly since \(R\ge C\Phi(n)\). For any fixed \(\epsilon>0\) it gives a physical subgraph P of order at least \(c H_R\) with at most \(\epsilon |P|\) sites missing X incidences. Every P edge occurs on some simple cycle through e of length at most \(R/6\). Only the growth and stopping argument, **before any section packing**, is being used.

Mark all P sites missing incidences, all its sites in S and the one possible X-low site. First take \(\epsilon\) small in terms of the fixed local test, then \(c_k\) small relative to c and that test. Since \(H_R\to\infty\), (1) gives the required mark fraction. Apply the same private lemma within P. Its open set is connected and misses S, so is entirely in A or entirely in B. It retains all its true X stars. This is a witnessing network of exactly the class used to color the edges, since its order bound is unchanged. An edge meeting its open part is in P and colored, impossible. This proves the result.

## 3. A lower bound and the cost to project it

Let \(J_R^{(k)}\) on the physical sites contain every X edge. Also join x,y if there are \(2k\) choices as in §1 on one simple cycle through the two designated lists of sections, with x in the closed support of a section of the first list and y in that of the second. We can insist that x and y are **ports** and are on the cycle for every variation. Use the corresponding definition with this requirement. Traversals may vary, and all prices must be at most R. Then
\[
             \boxed{\alpha(J_R^{(k)})\gtrsim_k \min(1,H_R/n).}  \tag{2}
\]

For a nonempty A of order at most half, use its exterior S in this graph, and let B be the complement of both. We have \(|B|\ge|A|-|S|\) and \(|S|\ge1\) by connectedness. If \(|S|<|A|/(4K_k)\), then both parts meet the size condition of (1). Hence \(|S|>c_k H_R\), since otherwise the selected port pair gives an edge to B. This proves (2). No minimum-degree loss is charged to the artificial graph. No claim of dyadic exclusion there is made.

At \(R=\lceil n^{1/2-\delta/16}\rceil\), (2) gives at least \(n^{-1/2+\delta/16}\) for large orders, by [the strict exponent calculation](cycle_neighborhood.md#3-fixed-powers). Thus one may use just **these** adjustable outside vertices, or actual neighbors, in the [first-exit test](cycle_neighborhood.md#4-what-a-physical-separator-now-has-to-support). Moreover in any balanced physical cut with \(|S|=o(\sqrt n)\), the iteration of §1 gives at least \(n^{1/2+\delta/16}\) different selections with disjoint designated supports for large n. They give the same number of matched pairs of different physical ports. Choose any simultaneous options in each. Some separator site must receive at least
\[
                             2 n^{1/2+\delta/16}/|S|
\]
of the first hits, counting both directions. The statement is about port pairs. A particular cycle can carry multiple disjoint selections.

Nothing in (2) shows such a load can be divided among other physical exits. In particular the density of the adjustable **relation** alone is not a bound on the original vertex count.

## 4. A whole tradeoff in fixed powers

For \(1/q<r<1\) use \(R=\lceil n^r\rceil\). For every
\[
               t<\min\{1,g(r)\},\qquad
               g(r)= r+\rho\big((1+1/q)r-1/q\big),
\]
there are at least \(n^t\) disjoint designated lists per side in §1 at any balanced split with \(|S|=O(n^t)\), by keeping all the strict power slack over logarithms. For \(r<1/2\) one already has \(g(r)>1/2\) when
\[
                   r>r_0=\frac{q+1+\delta}
                                      {2(q+1+\delta q)} .
\]
Indeed solve \(g(r_0)=1/2\). The extra lower limit \(r>1/q\) is compatible since each right side is strictly below \(1/2\). To get a larger power in the number of lists than the reciprocal of the price fraction, take
\[
                   r>r_*=\frac{q+1}{2(q+1)+\delta(q-1)}
                              =\frac1{2+\delta/(3-2\delta)} .
\]
This solves \(g(r_*)=1-r_*\), and \(1/q<r_*<1/2\). Thus both the price scale R and the reciprocal expansion scale of (2) can be below the square root by fixed powers, with product \(o(n)\).

For the [endpoint separator](terminal_endpoint.md) at parameter \(\beta=1/(2+\eta)\), the infimum of the fixed powers allowed by this proof for a joint cycle is
\[
             \max\left\{\frac1q,\
                     \frac{\beta(q+1-\delta)+\delta}{q+1+\delta q}
                 \right\}<\beta .
\]
This gives a fixed-power improvement over merely \(o(n^\beta)\) in the [direct construction](two_shores.md#6-whole-partitions-types-and-both-minima). The gap between the physical expansion upper bound and lower witnesses has not been closed by reducing this cycle cost.
