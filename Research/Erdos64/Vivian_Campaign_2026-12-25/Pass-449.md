# Pass 449 — A block-transfer ceiling in terms of the bare singleton sites

29 December 2026 UTC. **Written theorem under the cited prior comparisons.** This attacks the small-core/large-host loophole after [Pass 448](Pass-448.md) by treating the bounded ordinary shores as actual bodies, not as arbitrary weighted edges. It bounds the physical expansion of every block of the remaining quotient by its actual defects and the number of bare singleton sites in that block. In particular a uniformly bounded number of bare singletons now gives an absolute bound on the entire actual minimum, regardless of the sizes and branching of the contact trees. The number of bare singletons is *not* yet bounded. The constants are unevaluated; this is not a Lean-certified unconditional vertex ceiling.

## 1. Set-up and prior inputs

Let H be an actual minimum dyadic-free one-defect graph of order N, minimized by order then edge count, as in [the terminal comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/terminal_comparison.md). H is 2-connected. Two vertices of degree at least four cannot be adjacent, since otherwise deleting their edge would preserve the one-defect condition at the same order. The possible unique bivalent is q; in the cubic case let q be any one vertex. Put X=H-q, so |X|<N. In X mark all low sites, all original neighbors of q, and pad to at least four marks; bounded orders need no argument.

Use Mabel's [embedded loss and minimal shore localization](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/embedded_loss.md). For each inclusion-minimal nonempty unmarked set with at most two outside neighbors, the open shore V has two distinct outside contacts x,y. It is disjoint from every other open shore, and no contact lies inside any open shore. The closed body P=X[V+{x,y}] has bivalent poles x,y, no pole edge, all interior degrees full, and 3-connected edge-completion. Its order is at most some absolute K, which we enlarge to an integer at least four. These claims, including the order bound, retain the written dependencies of embedded loss. We also use the [three-edge margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/full_third.md) and [unit passage](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/spare_unit.md) for each body: its raw simple pole-path menu has minimum a, maximum b, b-2a ≥3, and a pair differing by one. All bodies lie below N.

Represent each body by an edge between its actual contacts. The resulting F is a forest: a circuit (including two parallel edges) would restore all degrees, since each pole of a circuit belongs to two bodies and has four distinct incidences. This is a smaller full graph in X. Every vertex of a body apart from its contacts is private, with no other exits. In H this last fact persists since every neighbor of q in X is marked, and no marked site lies in an open shore.

Let an expanded contact tree consist of all the closed bodies of a nontrivial component of F. Distinct expanded trees are disjoint; each leaf of such a tree has two body incidences, and has at least one **bare** edge of H not in those bodies, since q is not a contact and all these contacts have H-degree at least three. Singletons are the vertices of H not belonging to any expanded tree; in particular q is a singleton. Write s for their total number. A positive s is thus automatic, even in the cubic case.

Contract each expanded contact tree to one vertex, retain every singleton and all remaining bare edges, keeping the original endpoint label on each incidence. Call the resulting connected multigraph Q. No cycle-length statement is made about unlabelled Q by itself.

For clarity Q is loopless. A bare edge internal to an F tree would, together with the path of closed bodies between its contacts, give a full physical graph entirely in X, contradicting N. Similarly two bare edges between distinct quotient vertices in X are impossible: join their two ends on each tree by the unique F path when different, and otherwise use just the common tip. All interiors are full; at distinct tips both poles receive an extra incidence, at a shared tip only that tip might be bivalent. The two ends cannot agree on both sides since H is simple. A singleton on one side is a shared tip. This gives at most one bivalent, entirely in X, contrary to N. Restoring q can make parallel edges at its quotient singleton; these are allowed as length-two circuits. Contracting connected sets of H cannot turn a nonbridge edge into a bridge, because an alternate physical route projects to a walk. Thus Q is bridgeless. Also no singleton is a cut vertex of Q: removing that one physical vertex leaves H connected, and all other expanded trees remain connected.

## 2. The exact circuit bound

Consider a simple circuit of Q, including a parallel pair. Let j be its number of bare edges, s_C its number of singleton vertices, and k its total number of F edges on the traversed tree paths. At a nontrivial tree vertex of Q, the circuit either enters and leaves at different actual contacts (a **good** visit), or at the same contact (a **folded** visit). Let their counts be g and f. Every good visit uses at least one F edge, hence g≤k.

A folded contact has degree at least four in H: two body incidences and two distinct bare edges. Two folded visits cannot be consecutive around the circuit, because their intervening bare edge would join two high-degree vertices. Hence f≤g+s_C, including the cyclic adjacency at the final edge. It follows that
\[
                    j=g+f+s_C\le 2g+2s_C\le 2k+2s_C.           \tag{1}
\]

These visits give actual simple physical cycles in H. At each good visit follow the unique path of F edges between the actual contacts, choosing one simple pole-to-pole path in each body independently. At a folded visit use the one actual contact. At a singleton use that site. Distinct visited quotient vertices have disjoint supports, and distinct bodies along an F path meet only at their consecutive poles. A parallel circuit at q with different original tips is also simple after lifting. In particular for the k traversed bodies, if k>0, every number in
\[
                            j+\sum_{i=1}^k L_i
\tag{2}
\]
is a genuine simple cycle length. No cycle is inferred merely from the quotient's length.

Suppose k≥K. Reserve K bodies and use one adjacent pair in each, giving a consecutive interval of width K. On each other body use either its minimum or maximum. Their difference is at most K, so the translated intervals overlap or meet consecutively. Inductively the sum in (2) contains the full integer interval between its extreme endpoint sums less a loss of at most K² on each side. With the margin b_i-2a_i≥3, the upper endpoint of that interval minus twice its lower endpoint is at least
\[
                              3k-j-3K^2 .
\]
If nonnegative, a power of two at least four lies in the interval (its lower endpoint is already at least four, because k≥K≥4 and all path lengths are positive). This is forbidden. Thus, for k≥K,
\[
                         3k-j<3K^2 .
\]
For k<K this weaker bound on k is automatic. Combining with (1) gives, uniformly,
\[
                k<2s_C+3K^2,\qquad j<6s_C+6K^2.                \tag{3}
\]
For a circuit containing no body at all use j=s_C. The bounds are deliberately loose integer caps.

A separate comparison strengthens (3) at the short end for circuits not using every bare edge and every vertex of H. For k≥2, if j≤k+1, take fresh copies of the k bodies in a ring, using joins of length zero or one, and at most one join of length two, whose total cost is j. When k=2, j≥2 and the only cases are joins (1,1) or (1,2). For k≥3 no two adjacent copies share more than one pole and no duplicate edge is created. The comparison has the same vertex count as the actual full-body support, \(\sum_i(|P_i|-1)+j\), and the same number of physical edges. It has at most one bivalent. If the original support is proper in order or size, this graph is smaller in the actual minimizing order/edge convention. Its dyadic must traverse the whole ring and thus lies in (2). Consequently such a proper cycle requires j≥k+2. The long-circuit argument above does not rely on this extra claim.

## 3. A block's physical expansion and diameter

Take the usual block-cut tree of the connected bridgeless multigraph Q; a two-vertex block of parallel edges is allowed. Let B be one block, and put s_B equal to the number of its singleton vertices. For each nontrivial contact tree vertex v of B retain just the minimal subtree T_v(B) spanning the original endpoint labels of the edges of B incident to v. If all labels agree it is a single contact. Retain the full bodies on that subtree, not only one choice of paths. Include all the bare edges of B and the singleton sites in B. Call the physical subgraph E_B.

Any two incident B edges at v lie on a simple circuit of B. In a block of at least three vertices, use connectivity of B-v to link the other ends, and for two parallel edges the circuit uses just those edges. The F path between the two labels occurs on that circuit, so (3) bounds its number of bodies by
\[
                              D(S)=2S+3K^2,\quad S=s_B .
\]
The diameter of the minimal subtree spanning the labels is attained at two leaves, which are among those labels. The physical expansion of this subtree consequently has diameter at most \(K(D(S)+2)\), allowing partial travel inside the first and last bodies. Single-contact and singleton footprints also satisfy this. Any two vertices of B lie on a common circuit by 2-connectivity, or by the two-vertex block convention. The circuit bound gives a quotient path of at most \(J(S)=6S+6K^2\) bare edges between them. Use the actual contacts and footprint paths on that quotient route. Therefore E_B is connected and its physical diameter is at most
\[
                  R(S)=(J(S)+1)K(D(S)+2)+J(S).                   \tag{4}
\]
This bound is independent of the number of quotient vertices, the total size of the F trees, and their branching.

The exact degree bookkeeping is important. All body interiors in E_B are full. A leaf of a nontrivial T_v(B) receives at least one bare edge of B in addition to its two body incidences. Internal tree contacts have at least four incidences. Thus only a singleton or a one-contact footprint can be deficient; precisely those of degree two in B contribute one bivalent there. Write d_B for their number.

## 4. Cover all forest edges, not just selected routes

Every edge e of F belongs to at least one of the T_v(B). In fact let a,b be its two contacts and P its closed body. Both contacts have at least one physical edge outside P in H. Because H-a is connected, an exterior neighbor of a can reach b without a; before first reaching b it cannot enter the private interior of P. Thus there is an a-b path avoiding the interior of P (the pole edge is absent).

Delete e in its contact tree. The full expansions of the two resulting trees are disjoint, include a and b respectively, and have no mutual body other than P. The exterior path just obtained has a segment between these two expansions with interior outside the whole original expanded tree. Indeed take the first visit to the second side and the last visit to the first before it. The two exit tips are original contacts, since no body interior has an outside edge. Project this segment to Q-v where v represents the original tree, retaining the two bare edges at v. Its interior gives a walk in Q-v between the opposite tips of these two edges. Shorten to a simple quotient path, or use a parallel pair when those tips agree. The resulting circuit enters and leaves v at labels on opposite sides of e. All its edges lie in one block B, and its label path in T_v(B) uses e.

Hence the full family E_B covers every physical body, bare edge and vertex of H. This does not assert that the contacts chosen by different circuits are mutually disjoint; the cover, not simultaneous routing, is what is used here.

## 5. Bound the number of blocks by the singletons

If Q has only one block the preceding cover already says E_B=H. Otherwise every E_B omits a bare edge from another block. Since it is a subgraph of H with minimum degree at least two, the order/edge minimality implies d_B≥2. This also covers a support with all N vertices but fewer edges.

A nontrivial tree has at least two leaves, each with a bare incidence in H. So a folded degree-two footprint cannot represent a non-cut vertex of Q: all bare edges of such a vertex belong to this one block, and their labels cannot all agree. Consequently any block with no singleton has at least two cut vertices. If it has exactly two, both have all B incidences at just one physical label.

Two singleton-free blocks of block-cut degree two cannot be adjacent via a cut vertex that belongs to only these two blocks. Such a cut vertex represents a nontrivial contact tree. Both footprints at it consist of a single contact, while the tree has at least one edge. This contradicts Section 4, since only blocks incident at this quotient vertex could cover those tree edges. This argument does not require the two single contacts to be different.

Every leaf of the block-cut tree is a block, and must contain at least one singleton. Since a singleton is not a cut vertex, it belongs to exactly one block. Thus there are at most s leaves and at most s-2 nodes of degree at least three in a nontrivial block-cut tree. There are at most s singleton-containing blocks. Mark those blocks and all degree-at-least-three nodes. This exceptional set has at most 2s-2 nodes and contains all leaves. Each path between adjacent exceptional nodes in the compressed tree has at most one unexceptional block node, by the forbidden adjacent pair just proved. Hence the number b_Q of blocks satisfies the convenient bound
\[
                                  b_Q\le 4s.                    \tag{5}
\]
The single-block case also satisfies it.

## 6. Transfer to the whole physical order

Use Mabel's [bounded radius theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a/Research/Erdos64/work/astra63/radius_N.md). For each fixed radius r it provides finite C_r,k_r: on a finite dyadic-free graph, sites of full degree at least three lying within distance r of a marked set have total number at most C_r times the number of marked sites, if the stated finite one-site comparison tests through k_r hold. At the actual minimum they hold when N>k_r; if not, N already has the corresponding bound.

For E_B take its actual bivalents as marks, padded to one if empty. Its diameter is bounded by (4), so
\[
           |E_B|\le (1+C_{R(s_B)})(1+d_B)
\tag{6}
\]
subject to the finite test order. All full-degree requirements here concern E_B itself, not the formal quotient or contact labels.

In a multiblock Q each deficient nontrivial footprint is a cut incidence of the block-cut tree. Each singleton appears in at most one block. In a single-block Q the same statement holds, with no deficient nontrivial footprints. Therefore
\[
      \sum_B d_B\le 2b_Q+s,\qquad
      \sum_B(1+d_B)\le 3b_Q+s\le 13s.
\tag{7}
\]
Here the block-cut tree has at most b_Q-1 cut vertices and at most 2b_Q-2 incidences; the relaxed inequality also covers a single block.

In particular, for every fixed S there is an absolute finite A_S, depending on the prior K and the radius constants through R(S), such that if every block contains at most S singleton sites, then
\[
                                  N\le A_S s.                  \tag{8}
\]
One may take \(A_S=\max(k_{R(S)},13(1+C_{R(S)}),1)\), increasing the radius constants if needed; s≥1. If N is below the comparison order this same bound holds. More generally the total physical volume covered by the blocks with at most S singletons is at most A_S s even if other blocks have more. This follows by summing (6) only over the selected blocks and using (7) over all blocks, or directly by N≤k_{R(S)} in the small comparison case.

**Consequences.** If s is absolutely bounded, so is N, without bounding contact-tree sizes, rank, degree, or the orders of the quotient's blocks. In the stronger sparse-singleton regime s=o(N), a growing minimum must have physical volume concentrated in blocks with unbounded singleton counts: for each fixed S the bounded-singleton blocks cover only o(N) physical sites. It is not enough to prove bounded lengths of arbitrary logical edges or to bound the average number of vertices in the original contact trees. The unresolved unrestricted possibility has a large quotient block with genuinely many bare singleton sites, or a nonsparse total singleton count. Neither (8) nor the prior bound on the minimum qualifying core closes that possibility. No claim is made that the bare singleton-induced graph itself has minimum degree three.

## Collaborator checkpoint and verification

The latest [Mabel update b5adf97](https://github.com/EvanDashRust/Conjecture-Killers/commit/b5adf978f42fdd75a7d331d3dd8879dc201dfe7a) gives oriented shore arms with an exact entry and unit switch, spacing tests, a real even-ladder bank, and a finite paid-incidence argument. The present result instead retains *whole* ordinary shores and their contact forest, including all bare endpoint labels. It is complementary to the oriented-arm projection; it does not infer global linkage from a bank of local switches. Clarence remains at [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf), and East at [fb78a85](https://github.com/EvanDashRust/Conjecture-Killers/commit/fb78a85e9135fe1edbc5f3e470981d93cf4874cb).

The adjacent [finite controls](Pass-449-controls.js) check the cyclic count, constructive interval, abstract block-cut count and physical footprint/deficit bookkeeping in small synthetic examples; [receipt](Pass-449-controls.txt). The physical test bodies deliberately need not avoid dyadic cycles: they test only the combinatorial cover and degrees, not the cited cycle theorems. These checks do not prove the general statements or independently replay the cited computer-assisted margins, compactness results or Lean. The proof is written above and awaits independent audit.
