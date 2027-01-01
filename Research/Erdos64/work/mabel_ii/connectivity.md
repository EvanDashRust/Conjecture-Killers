# The threshold supplied by vertex connectivity

1 January 2027 UTC. A finite graph theorem, extending [triple packing](transversal.md) and [the four-mark result](four.md). The integrality here concerns a family of **edge-disjoint** simple cycles. The explicit examples are abstract graphs. No expanded ordinary slot or infinite-order comparison is needed.

## 1. Two sharp thresholds

Let \(d\ge3\) be fixed. Let G be a finite simple d-vertex-connected graph, F any set of edges, m the maximum matching size in F, and \(\nu_k\) the largest number of F edges covered by edge-disjoint simple cycles each containing at least k F edges. Then
\[
 \begin{split}
                        m&\le C_d(1+\nu_d),\\
                        m&\le C_{d,b}(1+\nu_{2d-2})
       \quad\text{if}\quad c(G-S)\le b(1+|S|)
                         \quad\text{for all vertex sets }S.                \tag{1}
 \end{split}
\]
Here \(c(G-S)\) counts nonempty components. Thus an absolute-in-the-data positive fraction is covered for large matchings. If using the prescription input in §6, for any \(k\le d\) the additive one can be absorbed once \(m>d\). For larger k in the second bound it suffices that m exceed a constant. Both thresholds are best possible uniformly in the indicated classes; see §5.

For application at d three, a completed rigid host strictly below N has \(b=2\) by [the degeneracy argument](transversal.md#1-statement). This gives the four-mark conclusion. It does not give higher connectivity after deleting the marker. [The next two thresholds](chambers.md) have a more specific obstruction in these same hosts.

## 2. Packing representatives from choices of label pairs

Let S be a set of vertices and let there be private pieces. On piece i a list of allowable unordered pairs of different S sites is given. Each pair is realizable by a simple path between those sites, through at least a F edges, with all interior sites off S. Paths from different pieces have disjoint interiors, and no common edge. They may share sites in S. In our uses a is one or two. Different pairs in the same piece are **alternatives**.

Fix \(r\ge3\) with \(ar\ge k\), and a constant \(H\ge r\). The number of pieces whose allowable pairs contain a simple cycle of length between r and H is \(O_H(|S|+\nu_k)\). Retain just these pieces. As long as a simple cycle of length at least r can be supplied by **distinct** retained pieces, lift it using their actual private paths and retire those pieces. These lifts are edge-disjoint and each is a simple cycle by the distinct visiting order on S and privacy. Thus at most \(\nu_k/a\) pieces have retired. In the remaining family make a maximal assignment of distinct pairs to different pieces. Its simple graph on S has circumference below r, so has at most \(r|S|\) edges, by a longest-path endpoint in every subgraph. Every unassigned piece has all its pairs among these edges. If all pairs of its indicated cycle had at least H remaining suppliers each, we could choose a different one for each pair greedily. Thus that piece contains a pair with fewer than H remaining suppliers. These rare pairs account for at most \((H-1)r|S|\) unassigned pieces. This proves the claim.

We will also use the process on lists with only a single pair available, stopping after the actual cycle removals. The surviving different pairs then form a graph of circumference below r. No conclusion about the number of parallel suppliers follows from this alone.

## 3. What a component or a private attachment can offer

Take \(S\) with \(|S|\ge d\) and a component W of \(G-S\) containing \(f=uv\in F\). Consider all paths through f joining different S labels via W, without any other visit to S. Their label pairs form a complete multipartite graph on \(N(W)\cap S\). Indeed split the boundary sites into sources only, delete f, and stop at u,v seen as sinks. Each source reaches at least one sink. Nonlinkable source pairs are precisely pairs with a common compulsory vertex, by Menger. This is an equivalence relation, as seen by ordering the compulsory vertices on one path from the common source, in [the original proof](transversal.md#counting-only-components-that-retain-a-designation). Linkable sources give the two disjoint approaches joined by f.

There are at least d labels. Even after omitting any \(d-2\) labels, a pair remains: the graph with those vertices deleted is 2-connected, so u and v have disjoint links to different remaining S sites. Truncate at first visits. No two links can use f. Consequently every part has complement of size at least \(d-1\). This graph contains a cycle of length d or \(d+1\). If some part has size at least \(\lceil d/2\rceil\), alternate that many vertices there and in its complement. Otherwise take d vertices. The induced graph has minimum degree at least \(d/2\), so has a spanning cycle. To check the last fact take a longest path. Its ends have all neighbors on the path, and their degree sum is at least the graph order. Some successive two sites of the path are therefore adjacent to the last and first endpoint respectively. Reversing the second part makes a cycle on the path sites. Connectivity would extend the path if any vertex were missing.

Now consider the [return core U](transversal.md#2-connecting-a-set-of-sites-to-itself) in \(G-S\), on any surviving base A. At an active site h an off-core component W attaches only at h outside S. Fix one designated edge f internal to W or from h into W. Let \(L_h\) be the possible S endpoints of h-to-S paths through this very f and with all their open sites in W. Then
\[
                                    |L_h|\ge d-1.                           \tag{2}
\]
Indeed delete any \(d-2\) members of S. At least two remain. The reduced graph is 2-connected. Keep W with incidences to h and the remaining S sites, identify the latter to t, simplify parallel edges and add ht. The resulting graph is 2-connected. The open W is connected and sees h and some surviving S site by d-connectivity. After an interior vertex is removed each remaining part sees h or t by connectivity of the original graph with at most \(d-1\) sites removed. A simple cycle through ht and f now gives the desired path on undoing the last incidence. This proves (2). In the case \(d=3\) it recovers the exact two different exits at a single prescribed mark.

Pair active sites by disjoint paths in U. For each path, with ends h,j, extend it using the two private components at its ends. The offered pairs are exactly the distinct cross-pairs we choose to allow between \(L_h,L_j\). Each uses at least **two** marks. If both sets have at least \(r\ge3\) entries, restrict each to r. All their distinct cross-pairs give a complete multipartite graph on their union. Each of the two differences is an independent part and the intersection consists of singleton parts. Its order is between r and \(2r\) and its minimum degree is at least half its order. Thus it has a cycle of length in \([r,2r]\) by the preceding argument. For \(r=2\) use the parallel-pair proof in [four §2](four.md#2-four-on-a-matching).

## 4. Packing

For \(k=d\), §2 with \(a=1,r=d,H=d+1\) on the first construction gives
\[
       c_F(G-S)=O_d(1+|S|+\nu_k),
\]
where the subscript counts only components retaining a mark. Smaller S are covered by connectivity. For \(k=2d-2\) use the assumed component bound instead. In both cases \(r=\lceil k/2\rceil\le d-1\), so on the second construction §2 with \(a=2,H=2r\) bounds the disjoint pairing number by \(O_d(1+|S|+\nu_k)\), using the separate parallel-pair case for r two. Indeed at r two the multigraph of chosen pairs has at most \(|S|\) bridges, and every lifted circuit of a uniform even subset qualifies, including a parallel pair.

By the [ordinary path transversal](https://arxiv.org/pdf/2009.12230#page=3), at most twice the pairing number of sites of U separate all the remaining active sites. Their components in the punctured graph still retain their F witnesses, as in [the active-site estimate](transversal.md#2-connecting-a-set-of-sites-to-itself). Thus the active-site count and the component count have exactly the required linear form. Pad small S to d when required for the argument.

For completeness, on p disjoint base paths the [integral ear estimate](any_k.md#1-disjoint-ears-without-a-fractional-loss) gives at most \(O_k(p+\nu_k)\) disjoint marked paths between base sites, including the one-edge cases. The marked-path transversal and the active-site count just proved give a cut of \(O_{d,b}(1+p+\nu_k)\) vertices after which no component meeting the bases retains a mark. The [descending path-pair induction](transversal.md#3-the-induction) now applies verbatim, padding the cuts to d. It uses only this cut bound, the marked component and active-site counts, and the two path transversals. If \(p_j\) is the maximum number of disjoint paths with at least j marks apiece it gives \(p_j=O_{d,b}(1+\nu_k+p_{j+1})\). At \(j=20000k\) use [the fixed-k path bound](four.md#1-fixed-k-on-a-path-family) to start with \(p_j=O_k(\nu_k)\). Stop at \(p_1=m\). In the first case no b enters. This proves (1).

## 5. Threshold examples

For the first threshold take d independent labels, and m disjoint copies of the complete graph on d sites. In each copy connect its d vertices by a matching to the d labels. Mark one internal edge per copy. For \(m\ge d\) the graph is d-connected: with fewer than d deletions one intact copy joins all the remaining labels, and every nonempty remaining copy still reaches a surviving label through an intact incidence. Every cycle using more than one copy needs at least one visit to a label per visited copy, so at most d marks can occur. One simple cycle can take any d copies and their marks, since any two different contacts in one clique have a path through its mark. For d fixed and m growing this excludes a threshold of \(d+1\). This example has unboundedly many components on deleting the labels.

For the second threshold take a long cycle on sites \(x_i\), retaining in the graph also all edges at cyclic distance up to d. Attach a private \(a_i\) by \(a_ix_i\) for each i and join every \(a_i\) to all of \(d-1\) further independent labels. Mark the edges \(a_ix_i\). Fewer than d deletions leave the surviving x sites connected, since every gap has fewer than d deleted sites. If any label survives, it attaches through an intact pair, and every surviving \(a_i\) reaches that label. If all labels are gone no other site is deleted. This proves d-connectivity. For arbitrary S, the cyclic x backbone contributes at most \(1+|S|\) components. An \(a_i\) with missing \(x_i\) adds at most one per missing x, and label-only components add at most \(d-1\). Hence the component hypothesis holds at fixed d. Every visited mark on a cycle needs a separate incidence to one of the \(d-1\) labels at its \(a_i\) end, so at most \(2d-2\) can occur. For a sufficiently long backbone, pairing consecutive x sites through distinct label choices alternating with ordinary x-edges gives a cycle at that threshold, closing by the remaining cyclic interval. Thus neither threshold in §1 can be raised in general.

## 6. Removing the additive one at the first threshold

For d three, [the classical result](quartets.md#1-all-individual-triples) directly gives a triple once \(m\ge4\). In higher connectivity, using [Li, Liu and Ning, Corollary 1.4, p. 2](https://arxiv.org/pdf/2612.20768#page=2), for any \(d+1\) independent edges at least d lie on one simple cycle. The cited statement is from a December 2026 preprint. We isolate the dependence on it rather than assuming an independent verification of its proof.

In fact every selection of d of these edges works for even d, and at most one selection fails for odd d. A failing selection in the odd case must be a cut of size d by the cited statement and edge connectivity. If two fail their symmetric difference is a cut of size two, impossible. More generally see [the sharp count of odd minimum cuts](odd_cuts.md). The packing estimates (1), with their additive one, do not use this preprint.

## 7. The first threshold beyond d without a component bound

There is a sharp structural alternative for \(k=d+1\) in **arbitrary** d-connected hosts. Suppose \(m\to\infty\) and \(\nu_{d+1}=o(m)\) on a sequence. Use one maximum matching as the designations. On a subsequence there exist

* \(o(m)\) sites S,
* \(\Omega(m)\) different components W of \(G-S\), each containing a mark f,
* just \(o(m)\) different d-sets of labels in S, each occurring a uniformly diverging number of times as **the entire neighborhood** of one of these components, and forming the vertex sets of complete blocks of a single graph of circumference at most d on S.

For every retained component, every two different labels of its d-set can be joined through its own selected mark with open interior in the component. Thus at d three the obstructions for four include precisely the repeated three-label pattern of the clique example as a necessary local feature. This does not say that adding such a pattern by itself forces a failure.

For proof consider any S of size at least d. In the component construction of §3 all multipartite graphs having more than d labels contain a cycle of length at least \(d+1\) and at most \(d+2\). Indeed take \(\lceil(d+1)/2\rceil\) on each side of a sufficiently large part if present. Its complement has at least \(d-1\) entries. Otherwise take \(d+1\) arbitrary labels and use the spanning-cycle argument. Thus only \(O_d(|S|+\nu_{d+1})\) components with a mark have larger neighborhoods, by §2. At exactly d labels the multipartite graph must be complete.

Remove the cycles and assign distinct pairs for the latter components as in §2 with \(r=d+1\), without requiring a long cycle on each individual piece. The price is \(O_d(|S|+\nu_{d+1})\) components. Each remaining component has its entire d-clique in the graph of assigned pairs. This graph has circumference at most d, so every d-clique is a full block. A path through an additional part of the same block between two different clique vertices, open off the clique, would close with a spanning path on the clique to a longer cycle. Such a path exists by 2-connectivity if the block is bigger. In particular the different cliques together number at most \(|S|\).

If no sublinear S had a linear count of marked components on any subsequence, the component estimate at every sublinear cut would be \(o(m)\). The active pairing still costs \(O_d(|S|+\nu_{d+1})\), since \(\lceil(d+1)/2\rceil\le d-1\). Thus all corresponding active counts would be sublinear by the Gallai cut. The [qualitative path-pair induction](any_k.md#3-the-stronger-qualitative-obstruction) gives \(m=o(m)\), impossible. Apply the preceding construction at a violating cut and drop label sets of bounded or sufficiently slowly growing multiplicity. This proves the assertions.

There is also a finite linear form. If no d-set T leaves at least h different components of \(G-T\) containing a designation, the count at every cut S is \(O_{d,h}(1+|S|+\nu_{d+1})\). Indeed each retained W with neighborhood T is still one component on removing T alone. The proof of §4 then gives \(m=O_{d,h}(1+\nu_{d+1})\). It suffices to impose this bound on the subfamily of marks being packed. This condition ignores all unmarked components at all cuts.
