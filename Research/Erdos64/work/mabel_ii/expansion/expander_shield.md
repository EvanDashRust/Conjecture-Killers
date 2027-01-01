# Protecting a large tree by a small separator

1 January 2027 UTC. This supplies a different buffer for [the improved expansion bound](expander_two_fifths.md). Only a separator around the buffer needs to be excluded from the next working core. The other essential change is to keep one end of the eventual path in a fixed, higher-capacity buffer throughout, and to renew the moving end by a short trip back into a freshly pruned giant.

## 1. A connected set of specified rank

Write \(u\to\infty,\ L=\lceil\log_2(2u)\rceil\). The following construction is in a graph J of order \(u-o(u)\) with expansion at least \(1/T\). Let \(P_0\) be an arbitrary list of f forbidden sites. Take a positive integer k with
\[
                             T(f+k)=o(u).
\]
Expansion here counts outside vertices up to half. Put \(J'=J-P_0\). At every deletion of at most k more sites the giant in \(J'\) has more than half u sites and misses only \(O(T(f+k))\) sites of J, including the explicit losses. This follows by grouping small components and applying expansion to their union. Under subsequent deletion in this range each new giant is contained in the preceding giant.

Prune J afresh off \(P_0\) to expansion \(1/(4T)\) as in [quarter-rate pruning](../long_padding.md#3-a-larger-pruning-range). This leaves a connected subgraph of \(J'\) on \(u-o(u)\) sites, of diameter \(O(TL)\). Take a breadth-first tree in it. The root may be prescribed anywhere in this subgraph. In particular when \(P_0\) is empty prescribe any root of J. Grow a prefix of the tree, adding one site at a time after its parent. For each prefix use the least size of a deletion in \(J'\) that leaves the giant disjoint from the prefix, capped at \(k+1\) if impossible with k deletions. This number starts at zero for the empty prefix and increases by at most one. One can add the newly included site to the deletion, using the nested-giant assertion. A full prefix cannot be avoided. Thus some connected prefix A has rank exactly k. There is a set D of k sites in \(J'\) such that
\[
                 A\cap C=\varnothing,\qquad
           C=\text{giant of }J'-D .
\]
The prefix itself has diameter \(O(TL)\) inside its tree. The crucial point is that the **test for D is in all of \(J'\)**, not only in the auxiliary pruned graph furnishing the tree.

## 2. A tree reaching its own separator and a diffuse law

Put
\[
                       d_* = T L^3(1+f/k).
\]
For any target containing at least half the sites of \(J'\), there are k disjoint paths in \(J'\) from A to this target, counting endpoints in the disjointness and allowing zero length. Indeed after any fewer than k losses the giant reaches both A and the target. Apply Menger. By [the full-rank length bound](../short_rank.md#1-the-rank-bound) on J with f losses, their total order is \(O(T f+T k L)\). In particular all but \(O(k/L^2)\) paths can be taken of length at most \(d_*\). This use allows \(J'\) itself to have poor expansion.

First take the target C. Each of the k paths hits exactly one member of D, since every such path must hit D and the paths are disjoint. Take the short ones up to their first D hits and adjoin them to A, keeping the whole prefix tree. We obtain a connected buffer B, with a chosen internal tree by taking a shortest tree from its original root. It satisfies
\[
    B\subseteq J'-C,\quad A\subseteq B,\quad
       \operatorname{diam}_B(B)=O(d_*),\quad
                         |D-B|=O(k/L^2).                          \tag{1}
\]
Indeed each added site is within \(d_*\) of the prefix inside this union. In later applications we allow B to have as many as \(O(T(f+k))\) sites. The deleted set protecting B is D.

Second, against **every** half target use the uniform law on its shorter paths, at least \(k/2\) for large u. Mix these distributions as in [the target-set averaging argument](../short_rank.md#3-a-short-distribution-out-of-one-buffer). We have a law of actual paths from B in \(J'\) with
\[
            |P|\le d_*,\qquad
            \Pr(x\in P)\le 2/k,\qquad
                         \Pr(P\text{ ends at }x)\le3/u             \tag{2}
\]
at every site. For example, repeatedly choose the half target with the smallest accumulated endpoint masses. At the last increase of a coordinate, its prior mass was at most twice the current average. Divide by the number of rounds and use more than \(8u\) rounds. The bound \(3/u\) follows since \(|J'|=u-o(u)\). This is a law on graph paths and **does not count a tree passage** from a prescribed held contact to a chosen start.

Trim a sample to its **last** visit to B before using its suffix. If its endpoint belongs to C and the original sample misses \(D-B\), all sites after that last contact lie in C. No such site is in D, and the remaining suffix belongs to the component of its endpoint. By (1)–(2) this costs probability \(o(1)\). A tree passage from a held contact to that last visit stays in the reserved B, and the resulting route is simple.

## 3. A hierarchy with one permanent buffer

Use a stable working graph E of order \(u-o(u)\), expansion at least \(1/(4t)\). Assume \(t\ge u^{1/4}\) and choose integers K and \(k_i\) with
\[
 \begin{gathered}
         tLK=o(u),\qquad
         k_i=\lceil tL^{100-4i}\rceil\quad (0\le i\le3),\qquad
         k_0=o(K).
 \end{gathered}
\]
Here K denotes a **capacity**. We use Z for small surviving boundaries of pruning losses. All the per-trial reservations below in E include every still relevant support, even unused alternatives. A vertex exterior to E on an optional visit is recorded separately.

Select one permanent buffer B by §§1–2 on E at rank K with no forbidden sites, giving separator \(D_B\). In a **fresh** pruning of E off \(D_B\) use the lower floor \(1/(4tL)\), obtaining \(I_B\). Its missing implicit sites have at most \(K/(L-1)\) neighbors \(Z_B\) in \(I_B\). Indeed at a floor \(1/(TL)\) the union of all implicit losses of order s has surviving boundary at most \(s/(TL)\) and original exterior at most \(K+s/(TL)\), giving \(s\le TLK/(L-1)\). The [first-crossing test](../long_padding.md#3-a-larger-pruning-range) still holds since this floor is at most the quarter rate. Hence \(I_B\) is connected of order \(u-o(u)\) and lies in the giant of \(E-D_B\). It misses the **entire** B. The small contact cost \(|Z_B|=o(K)\) will enable the permanent law to reach all subsequent working graphs.

At the current moving stage a list \(F_0\) of \(o(K)\) earlier sites of E is fixed. Use a fresh quarter-rate pruning of \(I_B\) off \(F_0\cap I_B\), giving a connected J of expansion at least \(1/(16tL)\), order \(u-o(u)\), with surviving boundary \(Z_0\) of the new implicit losses of size \(O(|F_0|)=o(K)\). Whenever \(F_0\) is empty use \(J=I_B\).

Select the moving buffer A of rank \(k_0\) by §§1–2 on J with no holes. Its root can be specified. Allow a list \(\Delta\) of \(O(tL^{23})\) further actual reservations after this selection, missing B and A. This covers either the initial pair query or the approach to the new A in §5. Put \(F=F_0\cup\Delta\). Make up to three further choices \(B_1,B_2,B_3\), in that order in the same J. Denote their separators by \(D_i\) and the separator of A by \(D_0\). Use §§1–2 at rank \(k_i\) in J with holes
\[
                         P_i=\Delta\cup\bigcup_{0\le j<i}D_j .
\]
The tree in the auxiliary pruned graph and its extensions into \(D_i\) all stay in the giant of \(J-P_i\). In fact all selected sites are connected to the original prefix tree in that graph. This giant is contained in the preceding giants after the earlier separators, so each new B is disjoint from all earlier trees. These applications have \(T=16tL,\ f=O(k_0)\). Every buffer diameter and every law path in the entire construction has size \(O(tL^{16})\) or less: for \(i=3\) the ratio \(f/k_i=O(L^{12})\), and the other cases are smaller. The stated hypotheses ensure \(T(f+k_i)=o(u)\).

## 4. Simultaneous protected suffixes

In the main stability trial explicitly omit the sites
\[
             D_B,\ Z_B,\ F_0,\ Z_0,\ \Delta,\ D_0,\ldots,D_j        \tag{3}
\]
for however many fresh choices \(0\le j\le3\) are required. Cumulatively prune as in the main trial, obtaining a working graph P of order \(u-o(u)\). The extra explicit cost in (3) is \(O(K)\). The trial P is contained in J. Indeed \(Z_B\) separates the small fresh losses outside \(I_B\) from \(I_B\), and \(Z_0\) does the same for the losses outside J in \(I_B\). A connected subgraph of order \(u-o(u)\) avoiding these boundaries and explicit sites has to be inside both. It belongs to each of the successive giants and misses every buffer. This is the reason for retaining the two Z lists even though all later working graphs have expansion of their own.

For each selected law, whenever we require its endpoint to lie in P, the following hold simultaneously except for probability \(o(1)\).

* At B, after the last B visit the suffix avoids \(D_B\) by (1)–(2), paying only \(D_B-B\). It avoids all the other sites of (3) by (2), since their total is \(o(K)\). It therefore lies in \(I_B\), then in J, and in every later giant by connectedness to its endpoint. It misses all other buffers.
* At A, after the last A visit the suffix avoids \(D_0\), paying only \(D_0-A\). It already lies in J. By (2) the cost of \(\Delta\) and the later D lists is \(o(1)\), since \(|\Delta|+\sum_{i>0} k_i=o(k_0)\). The suffix thus lies in every required later giant.
* At \(B_i\), the entire sample is in \(J-P_i\) by construction, so misses all earlier trees by its endpoint in P and its connectedness. The sites after its last tree visit miss \(D_i\) except with probability \(O(1/L^2)\), and miss every subsequent D list except with probability \(o(1)\) since their sizes sum to \(o(k_i)\).

The endpoint test itself costs \(o(1)\) by (2). Every suffix also misses any prescribed \(O(tL^{23})\) extra off-buffer sites with probability \(1-o(1)\), even the law at \(k_3\). This last allowance is for the current off-tree supports and joins. The sampled suffix may reach the giant by any legal edges of E. It does not have to avoid unused vertices of the earlier auxiliary pruning tests. Only a bounded number of choices are made together. For example sixteen independent samples per tree are simultaneously disjoint off the trees with the stated avoidances by the union bound, applying the visit probability against each other path, which has \(O(tL^{16})\) sites.

Here the suffix assertion concerns the actual sites **after** each last buffer contact. The contact itself may be on its own separator and need not lie in the giant. Tree portions at old or retired contacts are traversed only in their own tree. The current off-tree lists F miss B and A. In the initial query an omitted passage must also avoid the two trees; this holds for a passage in P with any additional label outside E.

## 5. Renewing one moving contact at full rank

Keep the permanent contact on B throughout. The moving contact starts at A. For an ordinary switch use the three exits from a simple test cycle of P, one to each fresh tree. Keep any two, calling their trees U and V, irrespective of which came first in the selection. Use a single join from A to U, the internal U passage to its exit, the two exits and one of the cycle arcs, stopping at its first V contact. For a two-exit optional visit the same operation uses just its two exit trees. For an extension without a switch select just \(B_1\) and join A to that new tree, writing V for the arrival tree. In all cases the advancing path now touches V at just its actual contact. The other held contact on B has not moved. A join uses two suffixes with legal endpoints in a fresh quarter-pruning of P off new off-buffer material. Connect those endpoints inside that graph and erase loops, using the internal tree from the old contact and stopping on first arrival at the destination tree. Such a joining graph still has order \(u-o(u)\) for an \(O(tL^{23})\) current step. Old and newly used supports are avoided by §4. All unchosen alternatives and the used portions of retired trees are paid.

For the next stage do **not** keep decreasing ranks. First let \(F_0^{\rm new}\) be all actual reservations so far off B and V, including both alternatives. Its size remains \(o(K)\) by the main budget. Take a fresh quarter-pruning of \(I_B\) off \(F_0^{\rm new}\) as in §3, obtaining \(J_{\rm new}\). Use the just-selected law at V to travel to a point x of \(J_{\rm new}\). Indeed the law was constructed off the old \(F_0,\Delta\), and §4 allows its suffix to avoid B, every older tree and the \(O(tL^{23})\) new off-buffer sites. We may insist also that the endpoint is in the just-used P and in \(J_{\rm new}\), since each has order \(u-o(u)\). Use the tree from the V contact to the last V visit and then take the suffix. This actual route has length \(O(tL^{16})\). At x in \(J_{\rm new}\) choose a new A at **rank \(k_0\)** with root x as in §3. Stop the route to x on its first visit to this new A. This still works if A intersects V, since no prior material except the just reached contact uses V, and A avoids all of \(F_0^{\rm new}\) and B. The used part outside the new A is the new \(\Delta\). It has the required size, and the new A law loses \(o(1)\) probability against it. All other parts of V can now be released.

Thus every renewal returns to the same starting capacities. The reset can add zero edges, but a no-switch step always makes positive progress before resetting, because the two relevant trees in that join were disjoint. An immediate final join to B can use the V contact before resetting or the new A contact after resetting. There is no conditioning of a held law on a previously sampled path. No cost proportional to the **order** of an old tree is needed after it is retired.
