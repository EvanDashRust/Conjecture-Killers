# One linkage through all price thresholds

1 January 2027 UTC. A finite graph lemma for the [separate-price circumference argument](all_prices.md). It resolves a conflict between paying a separator once and keeping real paths for many different scales. The only external packing input is the [marked A-path transversal of Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230#page=3), in the form used in [the matching proof](transversal.md#2-connecting-a-set-of-sites-to-itself).

## 1. Graph and alternative

Work inside a finite simple 3-connected graph G. Keep a subgraph U, marking a set Z of its vertices such that every vertex of \(V(U)-Z\) has its whole G star in U. The unavailable marker of a rigid opening may simply have both ends in Z. Put \(V=V(U)-Z\), \(X=U[V]\). Let \(B\subseteq V\) be a base with at least three sites. Some edges of U are designated, with positive integer levels. Put
\[
 A_j=\{v\in V:\text{some designated edge of level at least j is incident to }v\}.
\]
Edges to Z are included. Write r for the maximum number of vertex-disjoint paths in X linking B to \(A_1\), allowing zero lengths and counting endpoints in disjointness. Let J be the largest level. The case \(r=0\) is vacuous.

There are graphs \(U_j\subseteq U\) for \(1\le j\le J\), nested in increasing order, with **no designation above j**. At most \(|Z|+r\) sites of each need be marked, and every other site present has its full G star. We obtain one of the following families with an absolute constant \(c_0>0\).

1. At least \(c_0 r\) vertex-disjoint paths with different ends in B and no internal B site. Each path Q has a level j, contains a designation of that level and belongs to \(U_j\).
2. At least \(c_0 r\) arms from distinct B sites to labels, with no other contacts with B or labels and disjoint except at possible common last sites. Each arm of level j contains a designation of that level and belongs to \(U_j\). Labels may be in Z or B or elsewhere. The set of B starts is disjoint from the label set.

In the second assertion one can require, for sequences with \(r\to\infty\), either a fixed positive fraction of r in the first assertion (the fraction can depend on the sequence), or **at most \(|Z|+o(r)\) labels** in the second, with an absolute positive fraction of r arms. We prove this version too. In fact for any small fixed \(\xi>0\) one can instead have \(|Z|+\xi r\) labels, at the cost of replacing the first fraction by a constant depending on \(\xi\). All sequence assertions allow passage to a subsequence.

There is no claim about linking arbitrary specified pairs. The proof preserves actual paths. The graphs \(U_j\) are used for a later **growth** test that can afford \(O(r)\) marked sites, not as if all of them were still 3-connected.

## 2. Nested cuts and a single disjoint linkage

On subsets R of V define
\[
                  f(R)=|N_X[R]\cup B|-|R|.
\]
This is submodular, since the closed neighborhood of a union is the union of the closed neighborhoods, while for the intersection one has inclusion. Minimize f subject to \(R\cap A_j=\varnothing\). The minimum equals the linkage number \(r_j\) from B to \(A_j\). Indeed
\[
                     D_j=(N_X[R]\cup B)-R
\]
is a separator of that size. Conversely, from any separator take the vertices reachable from surviving B after deleting it, obtaining f at most its size. Use vertex Menger with endpoint deletions.

Take \(R_j\) the **largest** minimizing set. It exists by closure under unions and intersections. Then \(R_j\subseteq R_{j+1}\), since for these two minimizers intersection is feasible for j and union for \(j+1\), and equality must hold in submodularity. Also
\[
 R_j\cup D_j\subseteq R_{j+1}\cup D_{j+1},\qquad
                 R_{J+1}=V,\quad D_{J+1}=\varnothing .
\]
Use in \(U_j\) the vertices \(R_{j+1}\), \(D_{j+1}\) and Z, and precisely the edges of U having an end in \(R_{j+1}\). Mark \(D_{j+1}\cup Z\). This has all the stated properties, since \(R_{j+1}\) misses \(A_{j+1}\).

We may choose disjoint paths \(P_i\) from B to vertices \(v_i\) so that for every j **exactly \(r_j\)** of their targets lie in \(A_j\). To see this start with the highest set, then enlarge the set of targets one level at a time. Preserve the previously required targets, allowing rerouting. In the vertex-split unit capacity flow model give each available target a unit arc to the common sink and each B site a unit arc from the source. Add lower targets and augment by simple source-to-sink residual paths. A used sink arc cannot be reversed on such a path. Integral flow decomposition, discarding directed cycles, gives the paths. No additional old target beyond its earlier maximum is possible. Finally truncate each path at its last B site, keeping the suffix from that site. Thus each \(P_i\) meets B just at its start \(a_i\).

Let \(j_i\) be the greatest level incident to \(v_i\). Choose such an edge \(f_i\). For every j the paths of level at least j saturate the entire separator \(D_j\), each visiting just **one** site there, and all other paths avoid it. This follows from their count and disjointness. A path with \(j_i<j\) lies wholly in \(R_j\). One with \(j_i\ge j\) lies strictly in \(R_j\) before its one cut visit and outside \(R_j\cup D_j\) afterwards. This uses \(B\subseteq R_j\cup D_j\), the separation by \(D_j\), and \(v_i\notin R_j\). Even if the cut site is the target or the start these statements hold with the corresponding part empty. Cut visits on a given path are thus in nondecreasing order of j, allowing coincidences.

## 3. One layer at a time, with disjoint interiors

For \(i\) of level j let \(b_i=P_i\cap D_j\), identifying the singleton with its vertex. In the layer \(R_{j+1}-R_j\) remove every vertex of a path \(P_l\) of level **above** j. Write \(K_j\) for the induced remainder and \(T_j=\{b_i:j_i=j\}\) for its bases. The following properties will be used.

* The suffixes \(P_i[b_i,v_i]\) are disjoint paths in \(K_j\). They start at the different \(b_i\), and \(v_i\) has an incident designation \(f_i\) inside \(K_j\) or going to a permitted label. The edge cannot go to \(R_j\), because its other endpoint in V would also be in \(A_j\).
* The permitted labels here are Z and sites of higher paths in \(R_{j+1}\cup D_{j+1}\). Every \(K_j\) site outside \(T_j\) has its full G star inside \(K_j\) and its incidences to these labels. Indeed only \(D_j\) sites can see \(R_j\) from this layer, and every \(D_j\) site is the cut visit of a path of level at least j. All higher visits were removed. Every \(D_{j+1}\) site is on a higher path.
* The only possible B sites in \(K_j\) are bases. A permitted label on a path of level \(l>j\) lies at or before that path's site \(b_i\) at its own level l, since it lies in \(R_{j+1}\cup D_{j+1}\). The whole prefix to it is in \(R_{j+1}\) except possibly that last site in \(D_{j+1}\).

Let \(t_j\) be the maximum number of disjoint paths between different \(T_j\) sites through a level-j edge in \(K_j\), with no intermediate base. If \(t=\sum t_j\) is a positive fraction of r, take the simultaneous packings in the separate \(K_j\)'s. Prepend or append each used prefix \(P_i[a_i,b_i]\). These paths are disjoint, because the prefixes are disjoint, lower layers removed all higher paths, and higher layers lie beyond the lower prefixes. The own-layer prefix meets that layer just at the prescribed base. Every path is in \(U_j\) for its level. This gives the first alternative.

Otherwise hit the tested paths in each \(K_j\) by a set \(S_j\) of size at most \(2t_j\), using the marked-path transversal. The edge form follows by subdividing the designated edges and replacing a hit subdivision by either endpoint. Put \(S=\bigcup S_j\). At least \(r-2t\) suffixes miss their own \(S_j\).

In \(K_j-S_j\) form the return core of the surviving bases, including isolated bases. Every core edge belongs to a path between distinct bases, possibly with intermediate bases. Break at successive visits to see that the core has no level-j edge. Each component outside the core attaches to at most one core site. Both facts follow from the [two-approach property](transversal.md#2-connecting-a-set-of-sites-to-itself). For a surviving suffix from \(b_i\), stop at the last core site x. Its open part before x is in the core, and the different suffixes give different x. At x there is either a direct level-j edge to a label, now allowing also \(S_j\), or a component W attached at x containing a level-j designation in W or on one of its incidences to x or to a label. This follows by following the suffix to \(v_i\) and examining \(f_i\). If it meets \(S_j\), it does so at the other end of that edge.

There is a simple passage from x through such a designation to a label. For a component W, identify the permitted label ends to one sink solely for the connectivity test and add the edge from x to the sink. There must be an incidence to a label since otherwise W could leave only through x. After deletion of x or the sink the remaining graph is connected. After deletion of a vertex inside W every remaining piece meets x or a label, since all W stars are complete and G is 3-connected. There are other sites outside W, for example the original B sites, none of which is internal to W. Thus after suppressing parallel incidences the test graph is 2-connected. A cycle through the added edge and the desired edge gives a passage, restoring the true label and incidence at the end. A direct arm needs no such test. Nothing else is identified.

Prepend the core portion to x, then the original prefix from \(a_i\). Within each layer the new paths are private except at their last labels. Their open parts avoid \(S_j\) and other bases. Between layers the only possible extra contacts are at a higher path's prefix serving as a label. In particular the prefix belonging to a lower record lies entirely before every higher layer. The portion of a higher path **after** its own base will not be used to connect any lower records. This distinction matters if a new own-layer extension meets the old suffix.

## 4. Returning on the actual higher paths

Omit indices whose original path meets S, losing at most \(2t\) more since the \(P_i\) are disjoint. Use all destinations in \(S\cup Z\) as ordinary labels. If a positive fraction of r arms go there we have the second result, with at most \(|Z|+2t\) labels. Otherwise retain the arms reaching sites of higher paths. Independently designate each index as a source or a carrier with equal probabilities. Keep arms from sources to carriers. Their endpoints have different indices, so a quarter survive in expectation. Take a suitable choice. The surviving arms have disjoint starts and avoid all carrier prefixes except at their chosen last sites. Here a prefix includes the carrier's own \(b_i\), which cannot be internal to any retained traversal.

If just \(o(r)\) different carrier sites are reached, use them as labels. Otherwise take one arm per reached site. On each carrier use arrivals in order along its prefix. A hit at its B start already gives a B path. If there is no such hit, extend the first arrival back to that B start using the carrier prefix. Pair the remaining hits consecutively, using the intervening carrier paths, dropping a possible last singleton. The number of B paths is at least half the number of arrivals (indeed the count on a carrier with k hits is \(1+\lfloor(k-1)/2\rfloor\)). These B paths are vertex-disjoint. No pair straddles the carrier's B site.

For a pair take the larger of the two levels j. Both arms lie in \(U_j\) by nesting. The carrier segment lies on its prefix up to the visit of \(D_{j+1}\) or earlier, so each of its edges has at least one endpoint in \(R_{j+1}\). The same holds for a single extension. Thus every result lies in \(U_j\) and keeps a true designation of its level. A carrier may meet S. In the carrier case the chosen arms all avoid S, so the connecting portions may pass through unused S sites. Do not charge the possibly many arrivals at such a carrier as losses.

For the fixed-\(\xi\) version first use the disjoint paths when \(t\ge\xi r/10\), decreasing \(\xi\) below \(1/10\) if needed. Otherwise at least \(r-4t\) arms remain. Use the \(|Z|+2t\) labels if at least a quarter of r arms go there. In the carrier case at least \(r/8\) arms remain for a suitable coloring. With fewer than \(\xi r\) reached sites use the label alternative. Otherwise the first alternative follows with at least \(\xi r/3\) paths. The sequence version follows by separately considering \(t=o(r)\) and a positive fraction, and doing the same for the number of reached sites. This proves the lemma.
