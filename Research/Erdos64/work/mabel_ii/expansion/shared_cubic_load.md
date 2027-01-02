# A genuine degree bill inside every large private two-terminal test

2 January 2027 UTC. We remove the width restriction for a weaker, still **polynomial**, internal receiver conclusion. The point is to bound the number of actual cubic neighbors needed in the part, even if some other neighbors have arbitrarily high degree. We preserve an actual short and an actual long path. No interval is needed at the terminal pair, and two identified last labels need not have the same color. This uses [the subpower circumference and terminal test](shared_subpower_cycle.md#2-no-polynomial-terminal-maximum-in-an-ordinary-body).

## 1. Preserving paths while reducing degrees

Let G be finite simple dyadic-free, \(|G|\le2N\), using strict numerical comparison below N. Define
\[
        c_G(v)=|\{w\in N_G(v):\deg_G(w)=3\}|,\qquad
        z_G=|\{v:\deg_G(v)<3\}|.
\]
Given any subgraph F of maximum degree b, G has a spanning subgraph H containing every edge of F with
\[
          \boxed{\quad \min(3,\deg_G v)\le \deg_H v
                                    \le c_G(v)+z_G+12+b .\quad}  \tag{1}
\]
In particular one can keep a constant number of specified paths and cycles, regardless of intersections among them.

First, for any A, at most \(2|A|\) sites **outside** A have at least two neighbors in A. Choose one such pair through each of those sites. Their projection on A is simple by the square exclusion and dyadic-free by lifting a projected dyadic cycle with lengths doubled. For \(|A|<N\) it is 2-degenerate by strict order. For larger A even the number of all outside sites suffices.

Have each v choose \(r_v=\min(3,\deg_G v)\) different neighbors. Give site u capacity \(c_G(u)+z_G+9\) for the number of times it can be **chosen**. The integral capacitated matching criterion asks that for every A
\[
        \sum_{v\in V(G)} (r_v-|N_G(v)-A|)_+
                              \le \sum_{u\in A}(c_G(u)+z_G+9).
\]
Indeed use two copies of the sites, source capacities \(r_v\) on the first list, unit arcs for actual neighbor choices, and the displayed receiving capacities on the second list. For A the set of second-list sites on the source side, minimizing over the first-list choices gives this exact cut inequality.

The empty set is immediate. Each v in A costs at most three, and the sites outside with at least two neighbors in A cost at most \(6|A|\) by the projection. A site outside with just one neighbor in A costs one only at degree at most three. The cubic sites are paid by \(\sum_{u\in A}c_G(u)\) and the remainder by \(z_G\). Thus the integral choices exist. Keep the union of their underlying undirected edges and add F. Each site has at most three outgoing incidences besides those charged for receiving, proving (1). This makes no claim that H retained every original star whose size was above three.

## 2. The full maximum forces an actual cubic-neighbor concentration

Use original size parameter n. Let K be a connected simple dyadic-free graph of order at most n and **strictly below** N. It has two distinct poles x,y of positive degree at most two, with every other vertex of degree at least three. Use the physical and comparison inputs of [the ordinary subpower result](shared_subpower_cycle.md#2-no-polynomial-terminal-maximum-in-an-ordinary-body), including their use on genuine 2-connected blocks of a strict-order subgraph with two bivalent poles. Suppose
\[
              \operatorname{dist}_K(x,y)=n^{o(1)},\qquad
                   \max\{\text{simple }x,y\text{ prices}\}\ge n^a
\]
for a fixed \(a>0\). Then for some fixed \(\rho=\rho(a)>0\) at all sufficiently large n there is an internal site v with
\[
                         \boxed{c_K(v)\ge n^\rho.}             \tag{2}
\]
In particular the high site is not one of the two designated poles. All counted cubic neighbors are internal as well.

Suppose to the contrary that \(\max c_K=n^{o(1)}\) on a sequence. Use (1) on K keeping both a shortest path and a maximizing path, with \(b\le4\). The resulting graph has subpower maximum degree. Both poles keep their original incidences and every other site has degree at least three. The two paths still have their original extrema. No separate component is possible since it would be full at strict order. No block off the pole chain can occur either, by adjoining its sole joint and pruning a leaf if necessary. There are subpower many blocks in this chain because each uses at least one edge of the preserved shortest route. In every nonbridge block the chain ends are bivalent there and all other vertices full, by the same strict comparison at either chain end. Its own terminal minimum is subpower. Thus the ordinary result applies to each such block. All their maxima are subpower, uniformly by selecting any offending sequence first. Adding these and the bridges contradicts the preserved long path.

The power conclusion follows by taking a contradicting sequence with successively smaller fixed exponents if no positive exponent works. One can require a fixed short-distance allowance \(d\le n^\rho\) as well, decreasing \(\rho\), by the same argument. In particular a condition that the ordinary menu lack a long interval, or have a prescribed gap, is completely absent here.

## 3. Individual folds and the actual graph

In a 2-connected physical X of order \(n\le2N\) with subpower original low count, take a private open piece as in [the two-label receiver test](shared_rank_colors.md#1-physical-statement). Its only contacts are its own joint x and one or two actual last labels. Every open site has all original incidences restored, all full. The individual test with just the edges meeting the open piece, identifying the last labels as y, is simple, dyadic-free and of strict order. Assume x has an incidence outside the piece. The pole degrees in this individual test are at most two, by strict comparison after pruning an opposite leaf if necessary. Use the short generator rank in X.

If at a true label the maximum through price is at least \(n^a\), the same is true in the fold. A minimum price in the fold is subpower. The parity of the incidences at x into the open piece is nonzero on the cycle space by the other incidence and 2-connectivity. A witnessing short generator gives an actual passage to a true final label, not necessarily the same one. That is sufficient for §2. At every internal vertex the fold has the same degree as X and the same internal neighbors because it was simple and retained full stars. Therefore (2) supplies at least \(n^\rho\) **actual cubic neighbors in X inside this piece**, all at one actual internal vertex. There is no use of a common terminal extension at both labels.

For a list of q such pieces with disjoint open sets the high vertices are different and the paid neighbors are disjoint. The estimate is uniform across the list at fixed a. It is weaker in the exponent than the [full narrow-width theorem](shared_rank_colors.md) in its own domain. In particular (2) does not claim activation at those cubic neighbors.

## 4. A single polynomial bill for a costly linkage

Use the input hypotheses of [the clock service result](shared_clock_service.md#1-statement), in the original 2-connected X with the same short rank and order conventions. In particular H is the marginal order of a minimum linkage of rank j with total order M between sets at subpower cross distances,
\[
                   H\ge n^\epsilon,\qquad jH\le Mn^{o(1)}.
\]
Use §2 on strict subgraphs as above. No short-deletion assumption on X, degree bound or edge tie-break is needed. Then some fixed \(\gamma=\gamma(\epsilon)>0\) gives
\[
           \boxed{\quad
             \sum_{v:\,c_X(v)\ge n^\gamma} c_X(v)
                                          \ge M n^\gamma .\quad} \tag{3}
\]
One can charge at least \(M n^\gamma/3\) **distinct** original cubic vertices. In particular the linkage order is power-smaller than n.

First in the [clock core proof](clock_core.md#4-no-proper-unit-and-the-core-cut) one can replace its first alternative by
\[
            \sum_{v:\,c_X(v)\ge L^{1/20}}c_X(v)\ge M L^{1/10},
                          \qquad L=\lceil H^{1/1000}\rceil.
\]
Indeed this is used solely for the actual low count in \(X-E\), where \(|E|\le M L^{-1/10+o(1)}\). Newly low sites originally of degree at least four have at least two different neighbors in E, so the projection in §1 gives at most \(2|E|\) of these. Those originally cubic cost at most \(\sum_{v\in E} c_X(v)\). Thus under denial of the revised first alternative the same low count \(O(M L^{1/10})\) holds, and all the subsequent core and service conclusions apply unchanged. The alternative itself gives (3) at every fixed \(\gamma<\epsilon/20000\).

In the other case there are \(\gtrsim_\epsilon M\) disjoint genuine private interiors with actual maximum \(\gtrsim_\epsilon L^{1/400}\) apiece. Their joints have exterior incidences by the rail or ordinary through membership. In the possible terminal shift off a temporary q the previous base supplies the exterior incidence. Take \(a=\epsilon/800000\) in §3. This gives an internal contribution at least \(n^{\rho(a)}\) from each of these different pieces, even when their actual last-label menus have large widths. Taking any fixed \(\gamma<\min(\epsilon/20000,\rho(a))\) proves (3) after absorbing the fixed coefficient. A cubic vertex may occur in the sum at most three times.

The output is an incidence bill. The first alternative can still be concentrated at few sites. In the second alternative one obtains linearly many different high vertices instead. The order, branch and clock allowances are separate, and (3) is not an absolute upper bound on the order of an unrestricted minimum.

[Checks](shared_cubic_load_check.py) and [receipt](shared_cubic_load_check.txt) test the exact capacitated cuts, retained paths and cubic-loss projection.
