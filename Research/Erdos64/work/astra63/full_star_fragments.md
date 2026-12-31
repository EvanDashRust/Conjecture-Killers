# Polynomial fragmentation into actual induced graphs retaining almost all stars

31 December 2026 UTC. This strengthens the output of [polynomial vertex fragmentation](polynomial_fragmentation.md) under the one-defect order comparison. Even a vertex receiving arbitrarily many incidences can be retained as a boundary site of several pieces. Count its appearances, without charging each edge incident to it.

## 1. Statement

Take any finite simple dyadic-free graph G of order \(n\le 2N\), where N is the least one-defect order, infinity allowed. Let Z be a set of z sites containing every vertex below degree three. Fix \(0<\lambda\le 1/4000\). For any integer \(R\ge 2\) we can cover the sites by sets \(S_i\) of order at most R, with marks \(E_i\subseteq S_i\), such that

* \(Z\cap S_i\subseteq E_i\), and any site occurring more than once is marked in every occurrence.
* Every \(v\in S_i-E_i\) has its **entire original star** in the actual induced graph \(G[S_i]\).
* The total charge is
\[
              \sum_i |E_i|\ll_\lambda z n^\lambda+n/R^{1/2000}.
                                                                  \tag{1}
\]
In particular \(\sum_i |S_i|\le n+\sum_i|E_i|\). There are no virtual sites in a resulting piece. We do not require every edge joining two marked sites to occur.

If \(z=O(n^{1-\epsilon})\) for fixed positive \(\epsilon\), choose \(\lambda\le\epsilon/2\). For \(2\le R\le n\) the right side of (1) is \(O(n/R^\kappa)\), \(\kappa=\min(\epsilon/2,1/2000)\). The constants are independent of the ratio between n and R.


## 2. The recursive step

At a node with \(m=|S|\), use its induced graph and its e current marks, starting with G and Z. The marks include every site of S missing an original star and every original Z site present. Stop if \(m\le R\). By using singletons with all sites marked at bounded R we can suppose R exceeds any sufficiently large fixed constant where needed, depending on \(\lambda\). Put \(t=m^{1/1000}\).

If a nonempty set U of \(s\le m/2\) vertices has fewer than \(s/t\) neighbors outside it in S, put B equal to that boundary of size h. Split into \(U\cup B\) and \(S-U\). Keep the old marks by restriction and mark every occurrence of B. This preserves the requirements, adds h to total order and at most \(2h\) to the mark count. The first child has order at most \(3m/4\).

Otherwise we claim a split with

\[
 \max m_i\le m^{.8},\qquad
 \sum m_i\le m+C e+C m^{.7},\qquad
 \sum e_i\le C e+C m^{.7}                                    \tag{2}
\]
for an absolute C on child orders and mark counts. The coefficient of e in this split need not be one. We pay it using the **power decrease** of each child order.

## 3. A shallow part in the expanding step

Apply [the mixed expander input](marked_dose_tail.md#2-a-finite-expanding-graph-input) to \(G[S]\), of vertex expansion at least \(1/t\). We use only its order-free graph input. There is an induced graph I omitting a set K of at most \(t^{83}\) sites in S and retaining expansion at least \(1/(2t)\). No two robust sites of I are adjacent. No connected open side of at most \(4t\) sites with exactly two distinct robust exterior neighbors has a passage of length two or a nonconstant through menu with difference gcd one or two.


A robust site means one remaining in the giant after deletion of any two or fewer other sites. The inclusion-maximal connected nonempty sets W of order at most half of I with at most two external neighbors in I are disjoint, nonadjacent and of order at most \(4t\), by [the small-side calculation](pocket_torso.md#2-separate-all-small-sides-at-once). Each W has one or two exterior neighbors there, called its poles. The sites outside these sides, including all poles, are exactly the robust sites.

For each power \(2\le q\le m^{1/10}\) take a maximal collection of paths of q edges between distinct K sites, internally off K and vertex-disjoint outside K. Each collection has \(O(|K|)\) members. Indeed its projection on K is simple and dyadic-free by doubling and lifting, with order below N. If K is empty use no paths. Write Q for K, all open sites of the chosen paths and the entire W of each side containing any such open site. It has order \(O(m^{.184})\). In particular, on any at most \(m^{1/10}-2\) sites off Q one can identify the exterior ends of any chosen incidences to K in a **single** apex without introducing a duplicate or a dyadic cycle. Either would open into a power-length path missed by the corresponding choice, unless both incidences used the same old site, in which case the old graph already failed.

A side disjoint from Q is dirty if any old mark is **inside W**. For this definition ignore marks at its poles. Let D be the union of these dirty sides. We claim that
\[
                    G[S-(Q\cup D)]
                    \quad\text{has no path of }m^{1/10}
                              \text{ or more vertices}.         \tag{3}
\]
We have retained every robust site outside Q, including those carrying marks or adjacent to a dirty side.


Indeed between consecutive robust visits a simple path must use a whole passage of a clean two-pole W. Both poles of each such side are off Q, so they are still present. No side can be used twice between consecutive visits since then both poles would repeat. Before and after its robust visits the path can use at most one additional side at each end.

The chain proof of [polynomial fragmentation §4](polynomial_fragmentation.md#4-what-comparisons-a-short-chain-really-uses) applies with side bound \(B=\lceil 4t\rceil+3\). Here are the relevant checks.

* Take the union of all through paths on each side with its two poles. Its passages have length at least three and all lengths agree modulo some integer greater than two, using the expander exclusions, or are constant. It has an internal bivalent by the [fixed-pair step](fixed_two_spare_step.md) on a nonbridge block or directly for a path.
* Restore the missing degree at each internal bivalent by an incidence to K or a connected hanging component with that one joint and incidences to K. Indeed all W sites have their entire G stars within the side with its poles and K. A component off the through core can meet it only at one site by the block tree, and this site is internal since W is connected. If that component had no K incidence, restoring its joint and pruning the joint if a leaf gives a one-defect comparison below N. Thus the required private decorations, including a possible single incidence after folding, are present.
* No incidence at a pole is needed by [the decorated-chain bound](polynomial_nonbare_chains.md#1-statement). The order of one link with its two poles and the folded site is at most \(B<N\), since \(m\le n\le2N\). A first violating chain at \(C_1 B^{90}\) links for the absolute coefficient in that bound would have order \(O(B^{91})=o(m^{1/10})\) including all the decorations. It therefore has the required common safe fold. Only such a small test is folded.


This bounds the path order by \(O(B^{91})\), proving (3). In particular no restoration is required at a robust site for this path estimate. The hypotheses concern the clean interiors of the successive links.

## 4. The actual children

Put \(u=\lceil m^{3/4}\rceil\). In the graph of (3) one can cut \(O(m^{.35})\) vertices to leave components of order at most u. Indeed use a depth-first spanning forest of height below \(m^{1/10}\), with every edge joining comparable sites. If a tree is too large, choose a deepest remaining vertex whose remaining subtree has more than u vertices. Take this site and its ancestor stack for the cut. Set aside all the remaining sites of that subtree. The child subtrees there have order at most u, separate from one another and from the other remaining sites after the cut. This continues even in the remaining forest using the original order since removed stack sites cannot leave a gap on an ancestor chain between surviving sites in a single remaining subtree. Equivalently work successively in the subtrees branching off the deleted stack. The subtree charges use disjoint sets of more than u sites. This proves the bound, including when the original graph has many components.

Write B' for the union of this cut and Q. Set aside all the dirty sides as separate units. The rest of \(S-B'\) is partitioned into units by the connected components after removing also D. Use two separate lists of units, one list for dirty sides and one for the rest. Batch each list in arbitrary order, closing each batch on first reaching u sites with a possible last smaller batch. There are \(O(m^{1/4})\) batches and each has at most \(2u\) sites.


Make a child for every batch, with the following additions.

* Add **all real sites of B'** in every child, marking them there.
* In each dirty batch add and mark the poles of its sides. In the other batches mark each member that is a pole of any dirty side.
* Keep every inherited mark present. Take the actual induced graph of every resulting set.

Thus a site in a dirty side keeps every neighbor formerly in S. An unmarked site in a remaining component can have no omitted neighbor there, since a neighbor in D would make it a pole. Old losses remain marked, and all repeated sites are marked everywhere they occur. At most \(2e\) pole additions are made over the dirty batches, since the dirty sides are disjoint and each contains an old mark. They cost at most \(2e\) further marks among the other batches. A dirty batch adds at most twice its own initial order in poles. The total number of appearances of B' is \(O(m^{.25+.35})\). These estimates prove (2) upon choosing the fixed initial lower bound on R. Since \(B'=o(m)\), there is at least one batch.

## 5. Potential and full charge

Give each node potential
\[
                               m+m^\lambda e .
\]
At a sparse split the sum of the child potentials increases from the old one by at most
\[
            (1+2m^\lambda)h\le 3s m^{-.001+\lambda}.
\]
At an expanding split, (2) bounds the same increase by
\[
     C(e+m^{.7})+Cm^{.8\lambda}(e+m^{.7})-m^\lambda e
                          \le C' m^{.8}
\]
for all sufficiently large R depending on \(\lambda\). In particular, repeated exposures to dirty side endpoints do not require a constant multiplier per recursive level in the final budget.


Each site token passes to exactly one child, creating one new token per extra appearance. The initial volume n is therefore at most the final total leaf volume \(n'\), which counts all tokens ever created. Charge each sparse increase to the s tokens of U, all going to a child of size at most \(3m/4\). Charge each expanding increase to all m tokens there. At successive charges to any individual token, the order falls by at least a factor \(4/3\), allowing steps without charges. Thus each token pays \(O(R^{-1/2000})\), by the geometric series and \(\lambda\le1/4000\).

The final potential is at least \(n'+\sum_i |E_i|\), and at most
\(n+n^\lambda z+O(n'R^{-1/2000})\).
Absorb the term in \(n'-n\) on increasing the initial lower bound on R. This proves (1). The proof used no simplicity of a quotient after folding beyond the short K tests in §3. Every resulting marked or unmarked vertex in a piece is an original real vertex, and no outside excursion is presumed in that piece.


The [finite checks](check_full_star_fragments.py) and [receipt](check_full_star_fragments.txt) test the expanding-node bookkeeping with synthetic high-degree exteriors and dirty interiors. They do not verify the expansion or one-defect inputs.
