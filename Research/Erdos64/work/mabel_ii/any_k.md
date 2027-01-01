# Integral packing at any fixed threshold, with an explicit obstruction

1 January 2027 UTC. This strengthens [the larger threshold estimates](four.md) to integral packings and separates the role of a vertex of high degree from the role of **two** repeatedly connected sites. No half-density or physical hypothesis enters the graph result. Throughout \(G\) is finite simple and 3-vertex-connected, F denotes designated edges, and \(k\ge3\) is fixed. Let \(\nu_k\) be the number of F edges covered by a best **edge-disjoint** packing of simple cycles each containing at least k distinct F edges. A cycle using one hub twice is never counted.

## 1. Disjoint ears without a fractional loss

Let p pairwise vertex-disjoint simple paths be given, and j disjoint paths meeting them exactly at their two distinct ends, with no reference edge and at least one F edge each. Disjointness in the j-list includes the endpoints. Then
\[
                            j\le C_k(p+\nu_k).                   \tag{1}
\]
The constants below are large but independent of degrees and distances.

Use [the k-mark path bound](four.md#1-fixed-k-on-a-path-family) with \(K=10000k\), so on b disjoint paths their total mark count is at most \(Kb+C'\nu_k\). Put \(h=2K\) and fix \(M_0>(2h)^4+4\). As in [the original ear argument](path_packing.md#4-a-useful-extension-to-disjoint-ears), \(M_0\) ears between the same two subpaths give a single simple path of at least h marks by monotone weaving. With both ends on one subpath use disjoint-span substitutions or one stab and the same construction.

Cut the p paths into vertex-disjoint bins with at most L incidences of the j-list on each, where L is a sufficiently large integer depending on k. There are \(b\le p+2j/L\) bins. Take one actual path per distinct pair of different bins, forming a simple graph J on bins with e edges and maximum degree at most L. Set
\[
                 \rho=\frac1{4k}L^{-1+1/(k-1)} .
\]
There is a subgraph J' of girth at least k with at least \(\rho e/2\) edges. Indeed keep each edge independently with probability \(\rho\). The number of cycles of length i is at most \(2eL^{i-2}\), by an oriented first edge and all but the last further step. Delete one edge per surviving cycle of length \(3\le i<k\), if it still occurs. The expected loss is at most
\[
             2e\sum_{i=3}^{k-1}L^{i-2}\rho^i
                  \le 2e\rho\sum_{i=3}^{k-1}(4k)^{1-i}
                  < e\rho/2.
\]
The inequality uses \(-1+(i-1)/(k-1)\le0\).

Keep the actual representative ears of J' and the disjoint bin paths. Every representative outside a bridge is on some simple cycle, by lifting one projected circuit. On **any** simple cycle in this actual graph a used representative occurs in full by degree two. Projecting gives a nonempty closed trail without repeated edges since the bin paths alone form a forest. There are at least k representatives by girth. The uniform even-set average can now be taken after lifting, giving at least \((|E(J')|-b)/2\) representative marks on one edge-disjoint family of qualifying cycles. Thus \(e\le2(b+2\nu_k)/\rho\).

As before take a maximal bin-disjoint family of pairs, including diagonal pairs, with at least \(M_0\) ears each. Its size is at most \(C'\nu_k/K\) by the h-mark weaving and the path bound. At most \(2LC'\nu_k/K\) ears meet those bins. The other pairs give
\[
                j\le 2LC'\nu_k/K+M_0\{b+2(b+2\nu_k)/\rho\}.
\]
Choose L so large that \(2M_0(1+2/\rho)/L\le1/2\), possible since \(\rho L\to\infty\). This proves (1). In particular high projected degrees in the original graph have cost a fixed constant only. There is no need for edge-disjoint independent turns in a reused bin.

## 2. Two real receiving sites

Assume \(c(G-S)\le b_0(1+|S|)\) for a fixed \(b_0\), as holds in every completed ordinary rigid host [by degeneracy](transversal.md#1-statement). For distinct x,y let \(\lambda_a(x,y)\) count the maximum number of mutually internally vertex-disjoint simple x,y paths **each with at least a designations**. They must be distinct as paths. Put \(L_a=\max(1,\max_{x\ne y}\lambda_a(x,y))\). Then, at \(K=10000k\), for a constant independent of \(L_2\),
\[
        \boxed{\quad\operatorname{matching}(F)
                        \le C_{k,b_0} L_2^{6K}(1+\nu_k).\quad}   \tag{2}
\]
In particular **one unbounded vertex degree is harmless** if all others are bounded. The number of incidences into single hubs is not the parameter of (2). With no component bound one may replace the right side by \(C_k L_1^{14K}(1+\nu_k)\). The original triangle-copy and two-apex obstructions in [the examples](four.md#2-four-on-a-matching) illustrate the different hypotheses. For \(k=3\) no such condition is needed, and at \(k=4\) the component count alone suffices.

Here is the proof and the actual failure certificate. Retain the [transversal proof](transversal.md#2-connecting-a-set-of-sites-to-itself) with (1) as its ear estimate. In the count of active joints, every packed path joining two different active sites is extended through the chosen outer components to **different** labels in S, using two actual F edges. The two-exit assertion there is a test in the original graph. Each extension has its interior disjoint from all other extension interiors, including at the different joints. On the label multigraph repeatedly lift and remove any simple cycle with at least k edges in the **underlying simple graph**, choosing one supplier per used pair. At most \(\nu_k/2\) extensions are used, since the lifted circuits are edge-disjoint. The remaining underlying simple graph has fewer than \(k|S|\) edges when S is nonempty by a longest path in every subgraph. Each pair occurs at most \(L_2\) times, giving
\[
              t\le\nu_k/2+kL_2|S|                              \tag{3}
\]
for the original joint-pair packing size t. A Gallai cut of size at most \(2t\) separates the remaining active sites. By the component bound this yields \(O_{k,b_0}(1+\nu_k+L_2|S|)\) active sites. In the general graph, each component counted by \(c_F(G-S)\) with \(|S|\ge3\) can supply one path between two different S sites through a chosen F edge by two disjoint approaches. Its interior stays in the component. The same greedy deletion gives \(c_F(G-S)=O_k(1+\nu_k+L_1|S|)\), including smaller S by connectivity. The active bound is then \(O_k(L_1^2(1+\nu_k+|S|))\).

For clarity about the remaining powers, put \(L=L_2\) with the component assumption, \(L=L_1\) otherwise. Write \(R=1+\nu_k\), and use \(a=1\) with the component assumption and 2 without. The cut (4) of the [original proof](transversal.md#2-connecting-a-set-of-sites-to-itself) on p paths now has size \(O(L^a(R+p))\) by (1), the marked path transversal and the active count. Let \(p_i\) be the maximum number of disjoint paths with i or more marks. By [path packing](four.md#1-fixed-k-on-a-path-family) one has \(p_{2K}=O_k(\nu_k)\).

At the first pairing in [the descending induction](transversal.md#3-the-induction), for t disjoint links between path terminals, the cut on the hit terminals and the component count give \(p_i=O(L^{2a-1}(R+t))\). At odd i use \(t\le p_{i+1}\). At even i the second marked test gives the separator \(O(L^a(R+p_{i+1}))\) there. Its active joints cost \(O(L^{2a}(R+p_{i+1}))\). The other links pay once each by \(p_{i+1}\) with the same middle-coordinate replacement as in that proof. Thus
\[
                 p_i=O(L^{4a-1}(R+p_{i+1})).
\]
At most \(2K\) applications give (2) and the general version. We have used neither a 3-connected price prefix nor a simultaneous joining of two alternative passages through one component.

## 3. The stronger qualitative obstruction

Under the component assumption, suppose \(m=\operatorname{matching}(F)\to\infty\) and \(\nu_k=o(m)\). On a subsequence there are

* \(o(m)\) actual sites S,
* \(\Omega(m)\) paths between **two different** members of S, with interiors disjoint from S and one another, each using at least **two** F edges,
* fewer than \(k|S|\) different pairs and a uniformly diverging number of suppliers for each retained pair.

Furthermore they can be obtained with the two distinct private hanging parts at the two extremities of the path-pair construction above. With F itself a matching, almost all the used F edges avoid S on both ends, since only \(|S|\) can be incident there.

Indeed if every active-site count at a cut of \(o(m)\) were \(o(m)\), then (1) would give a cut (4) of size \(o(m)\) on every \(o(m)\) reference paths. The fixed descending induction just used, starting at \(2K\), would imply \(p_1=o(m)\). To make the quantifier explicit, choose a subsequence on which a fixed \(p_i\gtrsim m\) but \(p_{i+1}=o(m)\). If the first pairing has \(o(m)\) links, its transversal has \(o(m)\) sites and path terminals. Apply the just-described cut on the hit list to contradict \(p_i\gtrsim m\). If the pairing is linear, i is even. The second marked pairing has \(o(m)\) links and the same cut argument applies to its hit terminals. The ordinary-middle case costs \(o(m)\) by \(p_{i+1}\). The remaining links now supply \(\Omega(m)\) active sites at a cut of \(o(m)\). Thus some such active count is linear in every case, possibly inside the construction of the cut on hit paths. Gallai and the component bound force \(\Omega(m)\) disjoint joint-to-joint paths there. Perform the greedy deletion of §2. Only \(o(m)\) are deleted, and all pairs with fewer than a sufficiently slowly growing threshold of suppliers cost \(o(m)\) in total by the bound \(k|S|\). This proves the certificate. The argument works on a maximal matching taken as the entire designated set, since replacing F by its matching only decreases the optimum.

One can keep a strengthening of the certificate on every remaining edge xy of the projection. Mark in each supplier the two F positions from its two private arms. If a given pair has two different suppliers, their union is a simple cycle with **at least four**, even if k is much larger. At any subsequent arithmetic test requiring four, the suppliers can simply be paired disjointly per xy. More generally a projected cycle of \(\lceil k/2\rceil\) or more different pairs was already sufficient for k positions, so the projection can be required to have circumference smaller than that threshold. Thus a failure at a larger k still returns to the four-position arithmetic in a precisely localized configuration.

## 4. Returning to the price budget

At a qualified opening of size n realizing a fixed fraction of M, take one true F band \([s,2s)\) of adverse slots with the small fixed margin of [the unrestricted-price test](inverse.md#2-the-payment-with-a-fixed-larger-number-of-terms). Let k be the absolute number of terms needed by the donor there. It can be increased to at least five. The true unit charge and clipping give
\[
                         \nu_k=O(1+n/s)
\]
in the completed host, paying at most one selected marker passage by its actual clipped path count. Therefore
\[
    |F_s|\le C_k\,\Delta(F_s)L_2^{6K}(1+n/s).
\]
A useful refinement first takes a maximum matching of this band and measures \(L_2\) **just on its marks**. The displayed bound still follows since the matching endpoints cover all the designations. In particular a summable tail of \(\Delta(F_s)L_2^{6K}/s\) over dyadic prices, and a sublinear sum of \(\Delta(F_s)L_2^{6K}\) through the actual top price, pay the high terms in [the unit-toll comparison](unit_toll.md). For instance a bound by \(C s^{1-\eta}\) on this product at fixed \(\eta>0\) works by the near-linear price cap. This use does not require moving counts, even on repeated pairs. It still needs fixed comparisons up to the chosen lower threshold and uniform constants selected beforehand. The estimate alone has no power to upgrade the finite intermediate tests.
