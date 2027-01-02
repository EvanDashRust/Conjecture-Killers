# A lower test with bounded inside contacts and arbitrary exterior degrees

1 January 2027 UTC. The [minor test](minor_lower.md) needed no hypothesis on contacts. With at most a fixed number of **inside sites** supporting the external edges of each cell, we can improve the scale at which a small cut must occur. Failure of a direct merger now requires one small set of highly reused cells. All contacts at the same vertex are counted only once in the low-degree calculation. This is a transfer using the separate supercubic result, including its uniform and modular assumptions.

**Subsequent improvement.** [The mass selection](mass_terminals.md) removes the partition hypotheses from the girth bound and yields a linear divided by logarithmic count of short cycles in any minor of minimum degree three. See also [the exact terminal partition](terminal_partition.md) and [its endpoint improvement](terminal_endpoint.md) for the final bounds. The finite ordered pruning in §3 is independent and applies before the use of the terminal argument.

## 1. The two possible obstructions

Work in a 2-connected physical minimum G on n vertices of order at most \(2N\) and at most one low site. Let its partition into M nonempty connected induced cells have the following properties.

* Each cell has at most T sites, where \(T\to\infty,\ n\le T^C\) for a fixed C.
* At most K actual sites per cell have neighbors outside the cell, at fixed K. Their degrees are unrestricted.

Keep all actual adjacencies in the simple quotient J between different cells. Let \(\eta>0\) be as in [terminal majority](expander_terminal_majority.md#1-the-concentration-alternative), and \(Q>2\) as in [the simultaneous compact test](expander_joint_compact.md#1-statement). Use all their hypotheses. For any fixed
\[
                    1/(1+\eta)<b<1,\qquad M\ge 2 T^b
\]
choose \(\gamma>0\) small with \(\rho=1-\gamma\) and
\[
           b((2+\eta)\rho-1)>1,\qquad
                           \psi=b\rho Q-1-C\gamma>0 .
\]
Both inequalities hold for sufficiently small \(\gamma\), since \(Q>2>1+\eta\). Fix \(0<l<1/8\).

For all sufficiently large T at least one of the following holds.

1. There is a nonempty set U of \(k<T^b\) cells with at most \(l k^\rho\) members of U having a J neighbor outside U.
2. Some set A of at most \(M T^{1-b\rho Q+o(1)}\) cells has at least \(c M^\rho\) different neighbors off A, with c depending only on the fixed parameters. In particular its mean degree in J is at least \(T^{\psi-o(1)}\), and the same exposure must be visible at the at most \(K|A|\) physical sites in those cells.

In (1) the **names on the inside** are counted, not edges. In (2) we count distinct outside neighbors in the cell graph, each needing a different physical neighbor on its own side. One cell of A may serve many. The tested size \(T^b\) is strictly below T. The method is meaningful even at the actual choice \(\eta=(\delta/4)^2/(8\cdot10^5)\), without evaluating \(\delta\). It does not rule out outcome 2 via a degree cap on the true minimum.

## 2. Proof

For a hypothetical failure of outcome 1 choose a threshold \(h_0=\lfloor c_0 T^{b\rho}\rfloor\), with sufficiently small fixed \(c_0\). By [the common hitting set](expander_joint_compact.md#6-one-sparse-real-set-meeting-every-compact-expander-in-many-sites), all fixed-rate expanding subgraphs of physical orders at least \(h_0\) meet one set S of at most
\[
                        O(n\log^{203Q}(2h_0)/h_0^Q)
\]
sites. Use here the fixed rate supplied by [the compact extraction](expander_width_carrier.md#6-a-constant-expansion-region-in-the-concentrated-case) at the constants below. The logarithmic relation between n and \(h_0\) follows from \(n\le T^C\). For subgraphs of orders greater than a fixed multiple of \(h_0\), take the union over doubling scales as in the hitting-set proof. Let A be the cells containing a site of S. Their count is at most the claimed bound since \(n\le MT\). It is \(o(M)\).

Write \(\partial^-_J U\) for the sites of U with a J neighbor outside U. If \(|\partial_J A|\le l (M/2)^\rho\), the set \(V(J)-A\) satisfies the test
\[
                         |\partial^-_J U|\le l |U|^\rho .
\]
Inside it choose an inclusion-minimal nonempty solution U. By hypothesis \(k=|U|\ge T^b\). The [inside split calculation](matching_union.md#1-local-measurement) applies with just \(\partial^-\), with no addition of originally low sites in J. Indeed off an actual separating set every old cell adjacency remains, exactly as used there. Thus \(J[U]\) has outside expansion \(\gtrsim_\gamma l k^{-\gamma}\). Explicitly for a side of size x at most half, if its exterior has size below \(x/2\), the opposite private portion has at least \(x/2\) cells. Apply (2) there to the smaller private side. Otherwise the expansion estimate is immediate.

It follows that the bag size \(1+\operatorname{tw}(J[U])\) is at least \(c_\gamma l k^\rho\) for a fixed positive \(c_\gamma\). A centroid in a tree decomposition with one home per vertex leaves components of size at most half, so either already has size \(k/4\), or a union of components between \(k/4\) and \(k/2\) has all its neighbors in that bag.

Restore the **entire** selected cells as the induced physical graph F. The quotient \(J[U]\) is a minor of F, so its width lower bound survives. Each cell strictly inside U has all its physical stars, and a boundary cell can lose degree at at most K sites. Thus, for \(h=\lfloor c_\gamma l k^\rho\rfloor\),
\[
      1+\operatorname{tw}(F)\ge h,\quad
        d(F)\le1+K l k^\rho=O(h),\quad
       |F|\le kT\le k^{1+1/b}=o(h^{2+\eta}).
\]
Here \(h\gtrsim T^{b\rho}\). Select a 2-connected block of largest treewidth. It has at most \(d(F)+4\) low sites by the [one-joint charge at the actual order](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound). Now [the low-count width test](expander_cubic_arms.md#6-consequence-for-a-physical-width-witness) gives an expanding subgraph of order at least a fixed positive multiple of h in F. Its fixed expansion coefficient and size factor depend only on the parameters already specified; take \(c_0\) smaller than the resulting size factor times \(c_\gamma l/2\). No expansion is claimed for this graph after restoring the ambient edges to vertices outside it. By construction F misses S, a contradiction.

Consequently A has more than \(l(M/2)^\rho\) neighbors when outcome 1 fails. Divide by the bound on \(|A|\) and use \(M\le T^C\) for the stated mean degree. Choosing S uses a uniform hitting statement **before** choosing U. Applying the compact size inequality separately at unrelated right endpoints would not establish this conclusion.

## 3. An ordered pruning argument for unrestricted degrees

Here is an elementary graph lemma that eliminates outcome 2 at sufficiently large girth in the scale comparison below. Use any simple m-vertex graph of minimum degree at least three. Let A be any set of vertices. Choose integers \(r\ge1,D\ge3,l\ge1\). If its girth exceeds \(4rl\) and
\[
                           (D-1)^l>m ,
\]
then
\[
                 \boxed{\sum_{x\in A}d(x)
                        \le D|A|+m/2^{r-1}.}                \tag{2}
\]
This controls the actual degree sum, even if a vertex off A serves many members. The retained walks in this proof are used to get a short cycle in the simple graph of this lemma, never a cycle of a specified length in a physical expansion.

Keep all vertices and edges of the original graph throughout. At an active center x call an outgoing incidence good if a simple path of length at most \(2r\) beginning there reaches a **different still active center**. Start with A active. As long as possible deactivate a center having fewer than D good incidences. At its removal we charge the other incidences as follows.

* If an incidence can reach **any** other original A site within r steps, choose such a path stopped at the first A site. Its terminal x' is necessarily already inactive. Use x' for the charge. Two different incidences from the same x cannot reach the same x', by girth. Two different centers cannot charge the same x' either. Otherwise the paths of length at most r have no internal sites in A. From the earlier of the two centers use its path until first meeting the other path, then turn toward the later center on the other path. The result is simple, begins at the indicated earlier incidence and has length at most \(2r\), contradicting that it was not good. The first meeting cannot be the earlier center itself. This argument pays at most \(|A|\) incidences altogether.
* Otherwise assign all sites reached by walks without immediate reversal of lengths 1 through r with that first incidence. These walks are simple by girth. At each further step there are at least two choices. The resulting sites at distance r along these walks are distinct even between different incidences of the same center, since two different such routes to one site give a cycle of length at most \(2r\). Thus each charge has at least \(2^{r-1}\) sites. The walks avoid **all** other A sites, including those already deactivated. A meeting between walks charged at different centers would therefore give the same prohibited turn from the earlier to the later center as in the first case. Thus these sets cost at most \(m/2^{r-1}\) incidences in total.

No nonempty active set can remain. Otherwise for each active center and each of D different good incidences choose one specific witnessing path to another active center, truncated at the first such center. Start at a fixed active center and take l successive paths, each time avoiding just the reversal of the arriving edge. There are at least \((D-1)^l\) resulting walks with no immediate reversal. Different choices give different walks because one can read off the successive first encounters with active centers. They are all simple and have different endpoints by girth, since lengths are at most \(2rl\). This contradicts the bound on m. Summing the fewer than D good incidences at each deactivation and both types of charges proves (2).

## 4. The girth test, including the high-degree case

For the partitions of §1 with minimum degree at least three in J, writing \(g(J)\) for ordinary unweighted girth, the conclusion is
\[
         \boxed{\quad \limsup_{T\to\infty}
                      g(J)/\log_2 T\le 2/(1+\eta) .\quad}        \tag{3}
\]
The assumption \(M\ge2T^b\) is immaterial here. This improves the corresponding coefficient from [the unrestricted minor comparison](minor_lower.md#3-a-dense-piece-with-few-true-losses-in-the-minor) using the particular constants of the strict transfer. Indeed \(2(1-a_*)/a_*=2(1-\zeta)\) with \(\zeta=\eta/4\), whereas \(2/(1+\eta)<2(1-\zeta)\). It is still a necessary condition at a minimum. There is no assumption that a short cycle in J has any particular physical price in G.

To prove it, fix \(b\in(1/(1+\eta),1)\). Suppose \(g(J)>(2b+\epsilon)\log_2 T\) on a growing sequence, \(\epsilon>0\). The [entropy bound](minor_lower.md#3-a-dense-piece-with-few-true-losses-in-the-minor) gives \(M\ge2T^b\) eventually by minimum degree. Fix l of §1 small enough that
\[
                    2b/\log_2(2-3l)<2b+\epsilon.
\]
No set from outcome 1 exists, since the induced graph on it has average degree at least \(3(1-l)\) by retaining the entire J stars except on the listed boundary. Its order below \(T^b\) would force girth at most \(2b\log_2(T)/\log_2(2-3l)+O(1)\).

For outcome 2 take
\[
 d_0=(bQ-1)/4,\qquad
 L_0=\lceil2(C+1)/d_0\rceil,\qquad
 r=\lceil 2C\gamma\log_2 T\rceil,\qquad
 D=\lceil T^{d_0}\rceil .
\]
Take \(\gamma>0\) sufficiently small for §1, \(\psi>2d_0\), and \(8C\gamma L_0<2b\). Apply (2) to J at \(m=M\), with \(L_0\) steps in place of its l. Its girth hypothesis holds, and \((D-1)^{L_0}>T^C\ge M\) eventually. Then
\[
       \sum_{x\in A} d_J(x)\le D|A|+M/2^{r-1}
                    =o(M^\rho).
\]
Here \(M^\gamma\le T^{C\gamma}\) and the two relative errors are \(O(T^{d_0-\psi+o(1)})\) and \(O(T^{-C\gamma})\), respectively. This contradicts outcome 2. Now let b decrease to \(1/(1+\eta)\) and \(\epsilon\) decrease to zero, proving (3). All parameters in one application are fixed before taking the large-order limit.

The physical conditions in §1 matter. Without bounded inside contacts the lift back to F could create many more than \(O(h)\) low vertices. Without the size relation a proof is needed for the compact hitting set outside its polynomial scale. In those cases the [minor-bound fallback](minor_lower.md) still uses average cost, not the special scale in (3).

## 5. Repeated failure needs many short cycles, even after deliberate edge losses

Fix \(b\in(1/(1+\eta),1)\) and \(\epsilon>0\). With M as in §1, \(M\ge2T^b\), suppose J has minimum degree at least three. Then J contains at least
\[
                   M^{1-o(1)}
\]
edge-disjoint cycles of lengths at most \((2b+\epsilon)\log_2 T\). The meaning is that for each fixed \(\kappa>0\) at least \(M^{1-\kappa}\) are needed at sufficiently large T depending on these parameters. The cycles claimed here lie in J only. Some can share high sites.

First, (2) has an additive \(+d\) version with d the number of sites of degree below three in the graph of girth above \(4rl\), with no other minimum degree assumption. In the second type of charge, the sets of all reached sites are still disjoint. If any site on an attempted expansion below depth r has insufficient degree to continue with two choices, the charge contains a low site. The initial center need not branch since its incidence is prescribed. All other such charges pay their full exponential count. The rest of the argument uses no minimum degree.

In J delete the edges of an inclusion-maximal disjoint list of cycles up to the stated length, and let E contain all endpoints of deleted edges. If the list has size below \(M^{1-\kappa}\), we have \(|E|\le M^{1-\kappa/2}\) eventually since \(M\ge 2T^b\). Write J' for the result. It has large girth and at most \(|E|\) low sites. Add E to the exceptional set A of §2, keeping the original cells unchanged. Choose \(d_0\) in §4 reduced also to at most \(b\kappa/8\). Recompute \(L_0,\gamma\), taking \(\gamma<\kappa/8\) as well. The pruning bound on J' now gives
\[
      \sum_{x\in A\cup E}d_{J'}(x)
          \le D(|A|+|E|)+M/2^{r-1}+|E|=o(M^\rho).
\]
Indeed \(D=O(M^{\kappa/8})\). As every removed edge is internal to E, the exterior of \(A\cup E\) is unchanged from J to J'. Use the original minimization of §2 in **J**, avoiding \(A\cup E\). Its initial candidate still qualifies by this exterior bound. The induced graph on the selected cells has not changed in J' and has the same intact interior stars in J. If k is small the density argument of §4 contradicts the girth of J'. If k is large, the original physical compact-expander contradiction holds because the selected cells still miss S. This proves the count.

In the case of a sequence with \(M<2T^b\), the same argument applies whenever M grows at a positive power of T, decreasing the exponent used for \(d_0\) to that smaller power. When M is smaller than every positive power of T one may use the coarser density proof directly on the entire minor for a fixed positive proportion of edge removals, since \(\log M=o(\log T)\). The choice of a partition with no shared vertices and bounded inside contacts remains essential to the proof at larger M.
