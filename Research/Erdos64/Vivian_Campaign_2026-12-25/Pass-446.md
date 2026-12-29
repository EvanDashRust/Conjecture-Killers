# Pass 446 — Bounded switch modules inside arbitrary-degree low-defect cores

29 December 2026 UTC. **Written transfer of the new bounded-interval packing theorem to arbitrary low-defect cores, without assuming a large 2-connected component or bounded degree.** This changes the active direction: Mabel has now excluded the sparse maximum-number packing branch of Passes 444–445 in a growing-order regime. Rather than continue relying on that branch, we transfer her result into the qualifying-core/residual-linkage approach of Passes 251–260.

In particular a growing minimum qualifying core, of unrestricted internal degree, now has a linear bank of bounded actual adjustable pieces with two distinct bivalent sockets that have genuine external incidences. This is a supply theorem, not the required simultaneous outward linkage or an unrestricted ceiling.

## 1. Mabel's new bounded-interval result and small-cycle factors

At [commit 5566bdd0](https://github.com/EvanDashRust/Conjecture-Killers/commit/5566bdd03149cc26d1add6331a0e9bb0155337d8) Mabel proved the following written [bounded interval packing theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5566bdd03149cc26d1add6331a0e9bb0155337d8/Research/Erdos64/work/astra63/bounded_interval_packing.md). For every fixed \(L\ge4\), there are finite \(K_L\ge L,C_L\) such that in any actual dyadic-free 2-connected graph of order at most the one-defect minimum \(N\), every set Z containing the original degree-below-three sites and meeting all cycles of length in \([L,K_L]\) has
\[
                            |G|\le C_L(1+|Z|).
\tag{1}
\]
Constants are not evaluated. This is substantially stronger than the earlier bound for a set hitting **all** long cycles. In particular every maximal disjoint packing in the bounded band has size at least \((|G|/C_L-1-|Z_0|)/K_L\), with \(Z_0\) the original deficient sites. Taking just one old defect, this excludes a sparse maximum-cardinality packing at any fixed L in the growing-minimum argument. The former sparse branch and its short-crossing deductions remain valid implications but are no longer the principal unresolved growing case.

I read the proof, particularly the interfaces to [our vertex-rooted finite-block law](Pass-442.md#a-vertex-rooted-no-raw-law-for-finite-blocks) and the final physical projection. Its initial high-degree cutoff uses direct unit marks and produces a bounded-circumference limit; the earlier finite-block no-raw law eliminates marks, giving uniformly integrable original degrees. In the double-ray block-tree case the proof sums the physical ordinary-gluing margin over cyclic edges by the binary cycle space. In the branching case it selects separated bounded two-price blocks; the projected crossings are between actual disjoint trees with the selected open interiors deleted. A high-girth contraction raises average degree exponentially in tree radius; a balanced subdivision of a clique then yields a sequence of physical cycle intervals with bounded insertion jumps. Both parity and the physical turn costs are accounted for. I use (1) as a cited written theorem with these dependencies, not an independent end-to-end Lean replay.

The same Mabel commit closes separated seven-type covers of triangles and pentagons with up to two holes under its specified seam restrictions, and gives additional heptagon-factor results. See [the pinned index](https://github.com/EvanDashRust/Conjecture-Killers/blob/5566bdd03149cc26d1add6331a0e9bb0155337d8/Research/Erdos64/work/astra63/VisePacking.md) for the precise assumptions and finite receipts. These cannot be applied to every bounded-band packing: the latter can have larger cycle sizes, uncovered vertices, and arbitrary degrees.

## 2. The actual low-defect core theorem

Let \(G\) be an actual dyadic-free one-defect minimum of order \(N\), or one of the licensed hosts of order at most \(N\) with the same strict and fixed-order comparisons. Take an **induced** subgraph \(X\) of order \(r\), with \(d_X\) vertices of degree below three in \(X\). Assume a growing sequence (equivalently the finite-constant denial-sequence formulation with growing comparison threshold) with \(r\to\infty\) and \(d_X=o(r)\). We do **not** require connectedness, 2-connectivity, an upper bound on the degrees, or a bound on the order of X relative to any preferred path packing. In particular this applies to a growing minimum qualifying core \(W\), since its number of degree-below-three sites is at most its truncated deficit \(b(W)\le |W|/(100\log(2|W|))\).

**Claim.** With the comparison assumptions of (1), there are absolute positive constants \(\alpha\) and \(M\) for which at least \(\alpha r\) pairwise vertex-disjoint physical pieces can be selected in the growing regime. Each is an induced 2-connected subgraph of \(X\), of order at most \(M\), with distinct sockets \(x,y\) bivalent in that piece but of degree at least three in \(X\). Each socket has a genuine external incidence in \(X\), and there are two actual simple \(x,y\) paths in the piece whose lengths differ by \(\delta\in\{1,2\}\). Upon thinning by a factor of at most two we can take a common \(\delta\). We can also arrange a uniform bound on the sum of the \(X\)-degrees of all vertices in each selected piece, independent of the maximum degree elsewhere in \(X\).

The constants remain unevaluated and may depend on the fixed theorem values at \(L=4\). The external neighbors of the two selected sockets are not claimed distinct in the general branch, and no independent outward linkage is claimed. The pieces themselves and their two through paths are entirely physical.

Key point: a growing qualifying core may have many articulation vertices, and the original Mabel theorem (1) assumes 2-connectivity. We resolve that obstacle by pricing blocks according to their actual incidence forest, instead of presuming that a positive fraction of the core is in one block.

## 3. Block-forest accounting with arbitrary degrees

Take the ordinary block-cut forest of X: nonbridge blocks are maximal 2-connected subgraphs with at least three vertices, bridges are separate two-site blocks, and articulation nodes are the shared vertices. Use isolated vertices as separate singleton components. Let \(t\) count nonbridge blocks. Write \(d=d_X\). As usual each actual edge belongs to exactly one block, blocks are induced on their vertex sets, and distinct blocks share at most one actual articulation. The forest identity gives
\[
               \sum_{\rm nonbridge\ B}(|B|-1)\le r,
                   \qquad \sum_{\rm nonbridge\ B}|B|\le r+t\le 2r .
\tag{2}
\]

We need four elementary charges. Allow \(O(1)\) padding for a whole component equal to the original minimum.

* **Leaves.** Each leaf nonbridge block has at most one articulation and at least two bivalent sites within the block, by the smaller one-defect comparison. Thus it has a bivalent non-articulation of X to pay for the leaf. A leaf bridge charges its non-articulation endpoint of degree one. Single-block components pay from their low-degree sites if they are proper; singleton components pay directly. Different charges can use different vertices. Hence the number of leaf block-cut nodes is at most \(d+O(1)\). Articulation nodes have block-tree degree at least two.
* **Branches and degrees.** In a tree the sum of degrees at nodes of degree at least three is at most three times its number of leaves, by \(\sum(\deg-2)=-2\) per nontrivial tree. In the block-cut forest the total number of branch nodes and the sum of their degrees are therefore \(O(d+1)\). In particular the sum of the block-cut degrees of all nonbridge blocks is at most
\[
                            2t+O(d+1).
\tag{3}
\]
A nonbridge vertex of tree degree one or two contributes no more than two; all the excess degrees are absorbed by the branch charge.
* **Vertices outside cycles.** An actual vertex not belonging to any nonbridge block either has degree below three or is a branching articulation, since all its incident edges are bridges. Thus all vertices outside the union of nonbridge blocks cost \(O(d+1)\). In particular
\[
                            \sum_B |B|\ge r-O(d+1).
\tag{4}
\]
* **Bivalent incidences.** For a nonbridge block B, write \(Z_B\) for the sites of degree below three in B, namely its internal bivalents. A non-articulation in \(Z_B\) is a site counted in d, and such a site belongs to just one block. A remaining occurrence in \(Z_B\) is an incidence of a block with an articulation. The sum is bounded by (3):
\[
                            \sum_B |Z_B|\le 2t+O(d+1).
\tag{5}
\]
Actual high-degree articulations can have huge physical degree; the bound is on their total block-cut degree at branch nodes, not a hidden maximum physical degree assumption.

These charges do not infer that a short cycle is a block, or that the cycle vertices have no internal chords.

## 4. Few-block branch: many bounded cycles in the actual core

Suppose \(t=o(r)\) on a subsequence. Apply Mabel's theorem (1) at \(L=4\) **inside each nonbridge block B**, using its own \(Z_B\). Every such B is an actual dyadic-free 2-connected graph of order at most N, with all defective sites in \(Z_B\). The comparisons in (1) are the same global one-defect comparison, not a claim that B itself is an order-minimum witness. Inequalities apply to each graph separately with the same constants.

In B take a maximal disjoint packing of cycles of lengths in \([4,K_4]\), of cardinality \(p_B\). Its union together with \(Z_B\) hits the whole band in B. Hence
\[
           |B|\le C_4(1+|Z_B|+K_4p_B).
\]
On summing and using (4)–(5) we obtain
\[
                     r-o(r)\le C_4K_4\sum_B p_B .
\tag{6}
\]
Distinct blocks can meet at articulations, but by (3) the total articulation incidences across all nonbridge blocks is \(o(r)\) on this branch. In a single block's disjoint cycle bank an articulation site can meet at most one packed cycle. Remove every packed cycle meeting an original articulation of X, and every packed cycle containing a site of \(X\)-degree below three (at most \(d=o(r)\) more, since the remaining banks are disjoint). This loses only \(o(r)\) cycles. Thus linearly many bounded-band cycles of lengths at most \(K_4\) now have disjoint actual vertex sets throughout X and contain only \(X\)-degree-full vertices.

For each such cycle C keep the **induced** subgraph \(P=X[V(C)]\). It is 2-connected, since its spanning cycle survives. It has bounded order, all its sites are originally \(X\)-degree-full, and \(P\) is dyadic-free of order \(<N\) eventually. It must have at least two sites bivalent in P or we would already have a smaller one-defect witness. Each of these bivalent sites has a genuine extra incidence into \(X-V(P)\). They are actual ports, not auxiliary labels at arbitrary cycle positions.

Fix one such bivalent x. The [movable-bivalent step theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5566bdd03149cc26d1add6331a0e9bb0155337d8/Research/Erdos64/work/astra63/movable_step.md) supplies a different bivalent y and two simple x,y paths in P differing in length by one or two. This theorem only requires 2-connectivity and the two bivalents, not absence of chords, a fixed circumference, or external degree hypotheses. Therefore the pieces provide the claimed bounded real switches. In particular we do not choose antipodal cycle vertices speculatively and then assume they have external edges.

## 5. Many-block branch: ordinary two-port pieces directly

Otherwise pass to a subsequence on which \(t\ge\epsilon r\) for a fixed \(\epsilon>0\). By (2) at least \(t/2\) of the nonbridge blocks have order at most \(4/\epsilon\). All but \(O(d+1)=o(r)\) nonbridge blocks have **exactly two** articulation sites and no non-articulation deficient site of X. Indeed a block with fewer than two articulation sites is a leaf or single-block component and charges to a non-articulation low site. A block with at least three articulation sites is branching and the count above applies. A block containing an original low-degree site that is not an articulation charges to such a unique site of X. Hence we have a linear family of bounded-size ordinary two-port blocks.

For each such ordinary block B, every site apart from the two articulation ports \(x,y\) has full degree at least three within B. By the one-defect comparison both ports must be bivalent in B; otherwise at most one bivalent would remain in the whole block. The [ordinary unit passage theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5566bdd03149cc26d1add6331a0e9bb0155337d8/Research/Erdos64/work/astra63/unit_passage.md) gives **two consecutive actual through lengths** at these fixed ports; the [three-edge margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/5566bdd03149cc26d1add6331a0e9bb0155337d8/Research/Erdos64/work/astra63/full_third.md) also gives the stronger maximum-shortest excess for this ordinary branch. Both external directions are genuine because both sockets are articulations in X. Here external neighbors at the two sockets can necessarily be chosen distinct: if one outside site were adjacent to both, its two-edge path, together with B, would make a strictly larger 2-connected subgraph, contrary to maximality of B.

There may be many blocks around one high articulation. Discard every selected block meeting an articulation of block-tree degree at least three; the total incidences at these branch nodes is only \(O(d+1)\), so this is negligible. Among remaining selected blocks, each of the two ports belongs to exactly two blocks. The intersection graph of the selected blocks has degree at most two. A greedy independent family therefore keeps at least one third of them, giving linearly many mutually vertex-disjoint physical blocks with exactly the desired ports and unit variation.

This branch does not require any lower-cycle interval theorem. It also explicitly pays the potential concentration of many cyclic blocks at a shared high site by counting the block-cut degrees, not by using a false upper bound on its physical degree.

## 6. Uniformity and incidence bounds

The preceding division into few and many nonbridge blocks was stated for subsequences. It gives fixed \(\alpha,M\) by the standard compactness/denial-sequence argument: if no such pair of constants worked, choose successively \(r\) large, \(d/r\) small and the allowed piece size tending to infinity while the maximum bank density tends to zero. After choosing a subsequence for \(t/r\), either Section 4 or 5 gives a fixed piece-size bound and a positive density, a contradiction. Thus a finite comparison threshold and a sufficiently small positive deficiency tolerance also exist, subject to the same upstream inputs.

The total degree in X is \(O(r)\) by hereditary dyadic-free sparsity (or 2-degeneracy in the strictly smaller-order case). Since our selected pieces are vertex-disjoint, the sum of the \(X\)-degrees over all their vertices is \(O(r)\). Removing pieces whose total \(X\)-degree exceeds a sufficiently large constant costs less than half the positive-density bank. Hence the retained bounded pieces also have a fixed bound on the **number of real exterior incidence edges**, not merely their number of exterior neighbor labels. This step does not require a bound on the degree of any such exterior neighbor.

Every piece is of bounded order, so its two actual passage prices are bounded. We may thin once more to equal price pair if convenient for a downstream exact-sum construction, and to a common step \(\delta\in\{1,2\}\). An arbitrary separately protected set of \(o(r)\) actual core vertices intersects only \(o(r)\) pieces; the remainder is still a linear supply. This last protection applies to the piece interiors and sockets, not to all the possible neighbors of its ports. An exterior high-degree vertex may still be a shared obstacle to outward paths.

## 7. Relationship to the old large-core ceiling

[Pass 259](Pass-259.md) already Lean-verifies the entire large-minimal-core branch for two-edge-connected cubic hosts, using a bank of eligible 2–4-port shores and complete disjoint residual linkages. [Pass 260](Pass-260.md) extends that argument to a large qualifying core in an arbitrary-degree host **if a positive fraction of its sites have a deep cubic neighborhood**, leaving high internal-degree incidence as the obstruction.

Today's theorem provides a different linear supply of **bounded actual adjustable two-port passages inside arbitrary growing qualifying cores**, even if there are no deep cubic sites at all. The actual pieces have bounded total degree in the core, and every selected port has degree two in its piece and a genuine external incidence. Thus the problem of finding small local variable geometry is no longer limited to cubic neighborhoods; in the block-rich branch the two sockets also have distinct external neighbors automatically.

The precise remaining large-core task is to connect these selected socket pairs simultaneously to fresh reservoirs with short disjoint stems, or to replace a failed pair by another actual variable pair in a smaller protected region. In the previous cubic proof, a stalled multi-source flow gave a smaller-cut cyclic eligible shore, using the very small physical port count and cubicity; that conclusion is not a consequence merely of bounded piece size or of a bounded total core degree. In particular the two sockets in the bounded-cycle branch can share their only exterior neighbor, and different pieces may see the same high-degree boundary site. Do not feed this theorem into the old residual-flow bank without addressing those issues. The small qualifying-core loophole also remains.

For comparison with the most recent physical-packing route, the bounded interval theorem (1) makes the sparse maximum-number branch unnecessary in the growing-order case; the present blockwise transfer addresses the linear bounded-cycle supply in a part of the actual graph whose degrees need not be full. It uses the large existing modular proof infrastructure at the place where it could supply a full unrestricted proof if the linkage obstacle can be resolved.

## Verification scope

The finite control checks the elementary block-cut counts (outside-block sites, articulation incidences, bivalent occurrences, and ordinary-block exceptions) on all labeled simple graphs through six vertices satisfying the two-bivalents-per-nonbridge-block condition. The new transfer uses Mabel's bounded interval theorem and the movable-bivalent and ordinary-unit written results, and has not been formalized in Lean. No claim of an independent proof of the bounded interval theorem, a proven arbitrary-degree module linkage, or an unrestricted vertex ceiling is made.
