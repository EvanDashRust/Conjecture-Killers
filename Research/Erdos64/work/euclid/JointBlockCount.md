# A linear charge for all small-circumference blocks

2 January 2027 UTC. This strengthens [LocalBlockCount](LocalBlockCount.md) in the physical case. The main change is to charge **all incidences at an arbitrary list of sites in all the blocks** before choosing the high sites. We use the relative heavy-block and small-block estimates of [Mabel radial_relative_volume §§2–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/radial_relative_volume.md). No degree bound is assumed in X.

## 1. Two bounds

Let X be a finite simple dyadic-free graph on \(n\le2N\) sites with the strict numerical one-defect comparison below N. Take a nonempty set S of s sites containing every site low in X, and let \(L\ge3\) bound the lengths of all simple paths of \(X-S\). In the graph off S select any b distinct nonbridge blocks D of circumference at most \(c\le L\). Let \(T_D\) be arbitrary sets of sites in these blocks, with \(t=\sum_D |T_D|\). Put \(J=\ln(2L)\). Then
\[
       \boxed{\quad
       \sum_D\sum_{v\in T_D}\deg_D(v)
                 \le (s+b+t)\exp\!\left(C(J+\sqrt{cJ})\right).
                   \quad}                                      \tag{1}
\]
For \(c\le\sqrt L\ln(2L)+2\) we also have
\[
                     \boxed{\quad\sum_D |D|
                               \le(s+b)\exp(C'\sqrt L).\quad}    \tag{2}
\]
Both coefficients are absolute. There is no \(\ln s\) in the exponent. Bridges can be included in (2) by their order two.

## 2. The target sets at a common cut

In each component of \(X-S\) root the incidence tree of blocks and vertices arbitrarily. Put the entrance of every selected block into its own list, and also all sites where it meets other selected blocks. The total extra incidences in these lists are \(O(b)\). Indeed use the forest of selected block centers and their shared sites with membership edges. Every shared site has degree at least two, so there are fewer than b such sites and at most \(2b\) edges. This count includes a site shared by arbitrarily many blocks. Inside D enlarge its list to a connected set \(R_D\) using paths of length through L from its entrance. The union R costs at most \(O(L(b+t))\) sites and satisfies \(R\cap D=R_D\), since every shared site was already included.

Delete \(S_0=S\cup R\). No component of \(X-S_0\) meets two selected blocks. A connection in a block tree from one to the other passes the entrance of at least one of them. For the mass in (1) it suffices to count the actual D edges with one end in \(R_D\) and the other outside R. The edges with both ends in R contribute \(O(|R|)\), since D edge sets do not overlap and every induced subgraph of X has \(O(1)\) edges per site. For this last elementary bound, average over all subsets of order \(\min(|R|,N-1)\) using 2-degeneracy below N and \(n\le2N\), including bounded N by a larger absolute constant.

Each component that carries an edge to be counted belongs to one D for this purpose. Start it at the foot x of such an edge. For any **different** surviving foot w in that component, every simple path from x to w there lies in D. It closes to a simple cycle in D by the two specified edges and a connecting path within \(R_D\), trivial when both use the same removed site. Consequently this path has length at most \(c-2\). The connection in R need not work for any other target simultaneously.

## 3. Simultaneous incidence payment

Grow a common cut \(S_i\supseteq S_0\), writing \(s_i=|S_i|\). At each step we have a subcollection of whole components of \(X-S_i\) carrying our remaining edges. The outside endpoint of every edge being counted is still in the original R. Each current entrance has a saved path from the original x of its ancestor component, with every earlier site now in \(S_i\) and all sites off \(S_0\). Different saved paths need not be disjoint. A positive-length saved path extends to a remaining foot different from the original x since x has by now entered the cut. Its total length is bounded by c by §2.

Take \(r=\lceil\sqrt{cJ}\rceil+3\), held fixed. Use the following consequences of the cited relative estimates on this **entire** collection. The path budget off the current cut is still L.

* The number of components is \(O(s_i)\) and the number of heavy blocks is \(s_i L^{O(1)}\), with heavy meaning at least three true edges from the descendant side past its entrance to \(S_i\). For the latter assertion, first take one minimal heavy side at each distinct entrance, restoring its entrance and identifying all cut contacts. Projection of the forced power paths bounds the number of those entrances by \(O(s_i\log(2L))\). Add those entrances to the terminal list and fold **all** those contacts, including the entrances, on the minimal sides, whose interiors are disjoint. The same projection now costs \(O(s_i\log^2(2L))\) overall. Multiply by L for depth. The ordinary comparisons omit the at most eight open sides of order reaching \(N/4\). If a terminal list is of order at least \(N/4\), the ambient order itself pays for the corresponding bound. All restored paths have at most L ordinary edges off the cut, with at most two final edges.
* The sum of orders of any list of j blocks of circumference below r is at most \((s_i+j)C_0^r\). Add their entrances temporarily to separate the surviving block sites. Use the treedepth bound by circumference for nonbridge blocks, then charge all components of the deletion together in each round, as in [the simultaneous proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/radial_relative_volume.md#2-blocks-across-many-components).

Stop in each rooted block tree at all first heavy blocks having circumference at least r. Their open sides are disjoint. All earlier heavy sites, including on branches never reaching a stop, and the component entrances form a set of size at most \(s_i L^{O(1)} C_0^r\). Call it A. Every maximal light side before a stop is attached at A and has at most two incidences into \(S_i\), hence at most two of the counted edges. There are \(O(s_i+|A|)\) such sides by deleting A temporarily, since each survives whole as a component of the further deletion. The direct count at A also costs only \(O(s_i+|A|)\) edges by sparsity of the graph induced on \(A\cup S_i\). Thus all mass not entering a selected open side costs at most \(s_i L^{O(1)} C_0^r\). Neither of these two temporary deletions is carried forward.

At every stop add the access from the current entrance to the block entrance, the long cycle and the two first approaches of [ForkVolume §2](ForkVolume.md#2-price-and-order-of-a-logical-node) to the common cut. Their total size gives \(s_{i+1}\le s_i L^{O(1)}\). Direct mass at all these deleted sites is paid by sparsity on \(S_{i+1}\). The accesses before entering the selected open sides cannot enter one another's selected interiors. Every retained component in such a side is a whole component of the new deletion, reachable by a simple extension of its inherited path costing at least \(r/2\). This includes attachments at a newly deleted nonentrance site on the cycle system. Discard components with no counted edge. By the initial target comparison there are at most \(2c/r\) continuing steps. Crucially the exponent of L **per continuing step** is absolute, without a factor depending on s. Summing gives
\[
                 \sum_D \deg_D(T_D)
                 \le (s+b+t)\exp\big(O(r+(1+c/r)J)\big).
\]
Here \(\deg_D(T_D)\) means the sum of degrees. This is (1). If r exceeds c, other blocks along the way can still be large. There can be no continuing step with gain greater than c, and the same rounded estimate applies.

## 4. Flag high sites and obstructions jointly

Write \(U=\exp(C(J+\sqrt{cJ}))\) using the constant from (1). At the sites of D of degree greater than \(2U\) in D let the total count, with memberships, be t. Then \(2Ut\le (s+b+t)U\), so \(t\le s+b\), and their aggregate degree is at most \(2U(s+b)\). Call these the high sites. They need not be high-degree sites of every other block in which they appear.

Choose once in **all** of \(X-S\) a maximal internally disjoint list of proper S-to-S power paths as in [LocalBlockCount §3](LocalBlockCount.md#3-one-simultaneous-hitting-set-for-every-later-part), with distinct S ends per path and allowing two. Put their open sites in Z. By projection \(|Z|=O(sL\ln(2L))\), since the largest cost is \(L+2\). If \(s\ge N/4\) the original ambient bound suffices throughout. For each D project the Z sites of its component to D by the unique joint rule there. Take \(Q_D\) to be the union of these projections and its high sites. Then
\[
          \sum_D |Q_D|\ll b+s+|Z|,\qquad
          \sum_D\deg_D(Q_D)\ll (s+b)L^{O(1)} U .                 \tag{3}
\]
For the first inequality take the minimal forest in the block incidence trees spanning all chosen D centers and all Z sites in their components. Suppress unmarked degree-two runs. Its number of edges is \(O(b+|Z|)\), by counting leaves in each tree. Each distinct projection to a chosen center is an incident direction of that center in the forest, since the initial direction in the incidence tree specifies the actual site. Sum these degrees. The second inequality follows from (1). Repeated occurrences of the same projected site at different blocks have thereby been counted.

In the unrooted split trees of the selected D flag the roots, all nodes containing any \(Q_D\) site and all large-order sides as in LocalBlockCount §4. Include paths to the roots from all flags. The number of these exceptional nodes over all trees is
\[
                           \le(s+b)L^{O(1)}U .                    \tag{4}
\]
Indeed each Q membership costs \(O(L\deg_D(v))\) nodes by the real incident-edge paths, and filling towards the root costs a further factor \(O(L)\). Large-order sides cost \(O(L)\) per tree. Their ordinary vertex volumes, including the attached components within the original component of \(X-S\), need only be disjoint at a fixed depth in **one tree** for this last bound. We did not assert disjointness of different D expansions.

## 5. Exceptional nodes with very high degree

For an exceptional node J' of one tree, write \(m(J')\) for its number of sites plus the number of its edge occurrences. Set
\[
        d=\lceil 2U\rceil+4,\qquad
        D(J')=\sum_{v\text{ high in D, present in }J'}\deg_{J'}(v).
\]
We need the linear estimate
\[
          m(J')\le (1+D(J'))(2L)^{O(1+\ln d)} .                  \tag{5}
\]
For a triangle or bundle use the degree bound at a low vertex or the counted high incidences. For a simple 3-connected node delete the high sites, obtaining a graph F of degree through d, and mark every surviving neighbor of a high site. If there are no high sites, Jackson–Wormald on the whole node already suffices. Otherwise the number of marks is at most \(D(J')\). Every surviving component contains a mark, by connectivity. Each leaf block in a nonsingleton block tree has a mark away from its one joint. Otherwise that joint alone would cut off this part from the high sites in the original node. Similarly at any subsequent separating pair within a nonbridge block B of F, an open side with no marks and no attachment joint in F would be separated from the deleted high vertices by at most two sites, impossible.

Here are details bounding the resulting unmarked runs. Every simple path of J' has length at most \(5c/2\) by Locke, since its cycles lift in D. Thus each block tree of F has depth \(O(L)\), and the total number of blocks, counting isolated vertices, is at most \(O(L D(J'))\). Mark also each articulation in every block where it occurs. This adds \(O(L D(J'))\) marks by the incidence forest. In each nonbridge block use its own split tree, again merging adjacent bundles. Every leaf node of a nonsingleton tree has a marked vertex **off its pair of poles**, by the separating-pair test above. A leaf must have a vertex off the pair: a leaf bundle would require at least two original parallel edges in the simple block. Thus the leaves use distinct marks for this count. The length of every tree path is \(O(L)\) by the two-edge cycle argument, so at most \(O(L)\) times one plus the mark count nodes occur in this block. Each new simple rigid skeleton has maximum degree through d and circumference through c. Apply Jackson–Wormald at it, counting also its edges. Triangles and bundles cost \(O(1+d)\). Summing and restoring the high vertices with their true incident edges proves (5).

For summation it is essential that we do not pay the **largest** high degree at every node. In the split tree of D each degree at v is accounted for by genuine incident edges of D, or a marker containing v. The latter markers are pairs along the subtree of nodes containing v, whose order is \(O(L\deg_D(v))\). Thus (3) gives
\[
              \sum_{J'\ {\rm exceptional}} D(J')
                         \le(s+b)L^{O(1)}U.
\]
With the bound on exceptional node count, (5) pays for the sum of their orders and all their outgoing markers at cost
\[
                  (s+b)\exp\big(O((J+\sqrt{cJ})J)\big).          \tag{6}
\]

## 6. Remaining subtrees and completion

The number of remaining rooted subtrees costs at most (6). Each avoids its \(Q_D\) and uses only vertices of degree through d in D. Its closed-side folds are successful by the **single** hitting set and the projection to that D. Its order tests are strict since the large-order nodes were removed. Apply [LocalBlockCount §§5–7](LocalBlockCount.md#5-why-two-exceptional-incidence-counts-cost-only-once) inside each such subtree, with the replacement of the individual log node bound by \(O((1+\ln d)J)\). In detail one or two positive incidences can cost one exceptional stretch, a half drop costs one node index and depth at most \(O(J)\) times, and at most \(O(\sqrt L)\) binary steps remain by the occupied-pole argument. All physical prices in these latter count steps are **unit edges of D**. Thus each subtree has order at most
\[
                 \exp\big(O(\sqrt L+(J+\sqrt{cJ})J^2)\big).
\]
Multiplying by (6) and adding the paid node sizes proves (2), since \(c\le\sqrt L J+2\) gives \((J+\sqrt{cJ})J^2=O(\sqrt L)\). This argument in fact works while \(c\le L/J^5\) up to an absolute constant, with the same interpretation of the constants.

The graph F in §5 is a topological subgraph of one logical node. It need not retain true physical degree three. Only its bounded logical degree, inherited short paths and the location of its marked sites in the original node are used there. The second decomposition in that section is **not** subjected to a numerical dyadic test.
