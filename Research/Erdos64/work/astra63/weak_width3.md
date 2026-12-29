# Width three with arbitrary weak interval prices

29 December 2026 UTC. This extends the bare three-port test in [partial3_general.md](partial3_general.md). It uses exact graph types and a separate finite verification.

**Hypotheses.** Work with a finite simple logical graph. Every edge independently offers either the singleton \(\{1\}\) or a full interval \([l,2l+1]\) of integers for a positive integer \(l\). A physical application requires simultaneous realizability around each tested simple logical cycle, including the choices on all its slots. Distinct choices on different cycles need not be compatible with one another.

**Three ports.** Let \(B\) be a triple of vertices. Ignore all edges within \(B\). Suppose at least one other vertex exists, every vertex outside \(B\) has degree at least three, and completing \(B\) to a clique gives treewidth at most three. Then either some simple cycle on at most **24 logical edges** admits dyadic total price, or the underlying graph is one of **19 exact topologies** listed in [the verifier](check_weak_width3.py), up to permuting \(B\). Every remaining topology has at most 15 interior vertices, all cubic, and every port has degree one or two. Each topology does occur with all slots bare. There is no claim that every pricing of those topologies avoids dyadics.

**Two ports.** With a pair \(a,b\) in place of \(B\), the cycle conclusion always holds, with **no degree requirement** on \(a,b\) and without using the edge \(ab\), present or absent. Indeed a single interior vertex cannot have degree three. With at least two, choose a third port \(x\) in a common triangle with \(a,b\) in a 3-tree completion. Apply the triple test, then restore the possible edges \(ax,bx\) and require \(d(x)\ge3\). The final 119 cases all force a cycle. In particular the result applies if a width-three completion has any bag containing the only two possible defects. It applies to any chosen edge of a width-three minimum-degree-three graph.

The number 24 bounds logical length. No upper bound on the winning power or on the input prices is assumed.

## Why the finite computation suffices

Use the 3-tree decomposition rooted at the boundary clique. At a tetrahedron introducing \(x\) from an older triple, choose any subset of the three real edges from \(x\) to the older triple. On each of the three other faces put an optional child patch, with disjoint interiors. Forget \(x\) when it has degree at least three. Patches attached on the same face can be joined in parallel along exactly their three ports. Boundary edges belong only to the step which introduces their younger endpoint. Every nonempty patch has this grammar by rooting and reordering the tetrahedral bags, including the case where a port is never touched. The computational check does not assume that each port is touched.

No cycle of this kind may occur in any child of a putative avoider. By induction the children must therefore be among the 19 graphs, in 61 orientations. These are **actual edge lists**, not path profiles chosen by dominance. The verifier uses adjacency masks for each template, with ports numbered \(0,1,2\). It checks the degree claims directly. To compare graphs, partition off the ports individually, refine remaining cells by neighbor counts to each cell, individualize tied vertices successively in all possible ways, then take the lexicographically least resulting edge list. Equal such lists give an explicit isomorphism respecting the ports.

### A price test without a cutoff on prices

Replace an interval \([1,3]\) by bare throughout since this can only help avoidance. Call all remaining intervals active. For a cycle of logical length \(k\) with exact active edge set \(A\), put \(a=|A|\) and \(S=\sum_{e\in A}(l_e-1)\ge a\). The available interval is
\[
 [k+S,\ k+2S+2a].
\]
Avoidance gives a preceding power \(P\ge2\) with
\[
 S+\lfloor k/2\rfloor+1+a\le P\le S+k-1.
\]
Thus \(k\ge3+2a\), all triangles are bare and a square is impossible.

For a group of cycles with the same nonempty active edge set, a common \(S\) is necessary. If the ranges for \(P-S\) intersect, accept the group as possibly legal. Otherwise at least two powers differ. Their difference is at most the largest logical length in the group, and at least the smaller power. Hence \(S\) is bounded by that largest length. Check all such integers, allowing different \(P\)'s on different cycles. This relaxation never rejects a legal group. Moreover failure persists when the common active count increases, since every test for larger count also works for smaller count.

Only support choices must now be searched. Each cycle mask omits edges already forced bare by triangles. During search, designate disjoint sets of compulsory active and compulsory bare edges. A currently unhit dyadic-length cycle needs some undecided edge of its mask activated. For cycles already hit, group them by their intersections with the compulsory active set. If the common-price test fails for a group, some undecided edge occurring on some but not all of its masks must become active. Otherwise the whole group still has a common active subset, with count at least as large. Thus each rule provides an obligatory set of alternatives. Branch by the first activated edge of one such set. An empty obligatory set rules out the branch. Different groups are never required to have consistent prices in this relaxation.

### Enumerating compositions

For two children on different faces there are exactly two common ports. Enumerate simple paths between them on each child. Every such pair forms a simple cycle. Retain pairs of total length at most 24 plus each child's internal cycles through 16, and reject on price-test failure. The two edge index ranges are disjoint. The 1,891 unordered oriented pairs reduce to 14 possibilities. For parallel children sharing all three ports, do this separately on each pair of ports requiring the second path to avoid the third. This still gives simple cycles. Another prefilter joins a proposed direct edge to each child whose ports contain both its ends.

The remaining productions use literal graph unions and simple-cycle DFS through logical length 16. Failing any subset of the necessary tests suffices for exclusion. All nonexcluded productions are themselves catalogue graphs, and all catalogue graphs are witnessed by productions on strictly smaller children. Since there are at most 18 vertices in any surviving graph, the bare cycle test through 16 also certifies bare realizability. Finally the root check adds both possible edges to the third port independently and uses the same DFS and price test.

Run `python -B check_weak_width3.py` with Python 3.10+ and assertions enabled. Compare the [receipt](check_weak_width3.txt). This is a computer-assisted finite argument, with no claim of a proof-assistant verification. It does not assume the unrestricted conjecture or a minimality comparison. The treewidth hypothesis concerns the logical patch completed at its ports, so using this lemma on arbitrary larger pieces would require a separate reduction.
