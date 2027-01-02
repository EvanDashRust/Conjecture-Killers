# A small adjustable cycle or a small adjustable two-contact piece

2 January 2027 UTC. This is an alternative local input for carrying a **specified edge** into a cycle with many private changes. It does not use the fixed-threshold marked logical theorem. The proof uses the [actual label-pair result](shared_label_connectivity.md#1-the-statement) with its physical and finite-test dependencies, [weighted extraction](shared_weighted_cutoff.md#1-finite-lemma) and the finite [unit theorem](../../astra63/spare_unit.md).

## 1. The local alternative

Fix an integer k. There are \(c_k>0,C_k<\infty\) such that the following holds. Work inside a simple dyadic-free G on \(n\le2N\) sites, with N a numerical one-defect cutoff under strict comparison and n sufficiently large. Let J be any actual subgraph and mark sites in J covering all vertices of degree below three in it and every site missing an incidence of G. If fewer than \(c_k |V(J)|\) sites are marked, one of these occurs in J:

1. There is a genuine simple cycle with k pairwise vertex-disjoint ordinary two-port bodies traversed on it, all of total supporting order at most \(C_k\) including the rest of the cycle. Each body's nonports keep their entire G stars. The bodies have two prices differing by one; all choices give simple cycles with the same exterior.
2. There is a nonempty connected open set U with exactly two exterior sites in G, with \(|U|+2\le C_k\), full stars in J on U, and a proper traversal between those contacts with the same k independent unit choices. The bodies lie inside the set and its two contacts. They may alternatively be required to lie strictly inside by increasing the requested chain length in the proof.

There is no assertion that the first outcome is always available. A chain between two remote gate sites can supply the second without a cycle crossing the entire chain in J.

## 2. A bounded actual test with its own marks

Choose a fixed large integer t below, at least \(2^{20}\). At \(c_k\le 1/(2t^5)\), [weighted extraction](shared_weighted_cutoff.md#1-finite-lemma) with constant weight one and parameter \(1/2\) gives a nonempty induced subgraph F of J of order \(v\le K=2^{t^{40}}\), with at most \(z=2v/t\) marked occurrences after adding all sites missing an incidence in the extraction. Use n large enough that \(N>K+10\) from \(n\le2N\), also giving the requisite small-test premises at t. Every unmarked site now has its true G star. We will take \(C_k=K+2\).

Use the following marked interpretation of [the actual label-pair theorem](shared_label_connectivity.md#3-true-stars-before-merging-any-labels). When prescribed extra marks are included in its initial low list, the private unit bodies can be taken off these marks in their open interiors. Indeed add the extra marks to Z at the very start of the shore calculation. Every tested unmarked star is unchanged. The counts of required witnesses in the true and merged graphs use the set enlarged this way, the minimum-shore sites are chosen off it, and the costs of covering the exceptional sites and applying the weak path test only increase by those additional marks. Equivalently rerun §§3–6 there replacing each count of low occurrences by this upper charge. Only the open interiors need this protection; a terminal of a body may have additional outside incidences. The finite small-body bound and the fixed through unit changes require no degree at the outside poles beyond the stated terminal comparisons.

Consequently in any nonbridge block B of F with all its articulations in F additionally marked, writing b for this block's total marks, either
\[
                            |B|\le A_k(1+b)                       \tag{1}
\]
or it has the first outcome. Choose an actual edge xy in B and use the theorem with precisely x and y as labels. Every nonempty component off them sees both by 2-connectivity. If any one supplies the stated path, close it by xy. Its marked variant guarantees that the nonports of the chosen copies are unmarked and hence have their true G stars in B. Otherwise all the components have disconnected adjustable label graph, so \(|B|-2\ll_k 2+b+|B|/N\), proving (1). Using an actual edge to close is important for this count.

## 3. The block forest inside the test

Each isolated site is marked. In any other component take the tree of block centers, including bridges, and site nodes at all marks and articulations. Its leaves are marked. Indeed a terminal block with no other mark or articulation than its sole attachment would give a full part with one joint, prohibited by the strict comparison after pruning that joint if necessary. A component with at least two sites has at least two marks by the same test if a sole low site remains. A bridge has both ends as site nodes. Thus all block centers have degree at least two, and all branching nodes and all marked site nodes together have total degree \(O(z)\).

The remaining strings of degree-two block centers joined through unmarked degree-two articulations number \(O(z)\). A string with more than \(4k+10\) such blocks gives the second outcome. Its internal sites are unmarked, and its only exterior contacts are its two different end sites. There are no two consecutive bridges, since their common unmarked articulation would then have degree two. Every nonbridge block of the string has just its two joining sites possibly low; both are bivalent inside that block by strict comparison. It has actual terminal prices differing by one by the unit theorem. Avoid the extreme blocks and use every second remaining nonbridge block to get k disjoint choices. Their simultaneous traversals concatenate simply with all other blocks of the string kept at arbitrary passages. The open set after omitting the two extreme end sites is connected, even if an end block is a bridge. All of these assertions concern real graph edges; missing neighbors in G would already have marked an interior site of the string.

Otherwise there are \(O_k(z)\) blocks and \(O_k(z)\) total occurrences of their articulations and marks. Sum (1) on nonbridge blocks and count bridges and isolated sites directly. If the first outcome also failed this would give \(v\le C'_k z\) with a constant independent of t. Taking \(t>4C'_k\) yields the contradiction. This proves the local alternative.
