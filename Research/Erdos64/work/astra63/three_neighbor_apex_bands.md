# The full-apex comparison at every fixed threshold under the three-neighbor condition

31 December 2026 UTC. Written extension of [the vertex-band comparison](full_apex_vertex_band.md). No comparison with a minimum order is used. This result uses [the analytic placement argument](dyadic_shell_pressure.md) so that the permitted base circumference is any fixed number. Neither the two-defect enumeration through 40 nor the placement LP is needed for this extension.

## Statement

Fix an integer \(L\ge4\). There exist finite \(K,A,C\) with the following property. In any finite simple graph G avoiding dyadic cycles, take a set Z containing the sites of degree below three and meeting every simple cycle in \([L,K]\). Require
\[
    \varnothing\ne U\subseteq V(G)-Z,\quad |V(G)-U|\ge3
                  \quad\Longrightarrow\quad |\partial_G U|\ge3 .         \tag{1}
\]
Thus a 3-connected G qualifies. The boundary consists of distinct outside sites.

Use finite simple dyadic-free examples J of minimum degree three of order at most A with a distinguished vertex a. Require \(J-a\) to have circumference below L, to embed as a physical subgraph of \(G-Z\), and each neighbor of a to have a true G incidence outside that support. Let t count a maximal system of these examples disjoint on their **physical supports**. Then
\[
                           |G|\le C(1+|Z|+t).                         \tag{2}
\]
The additive one can be removed for nonempty graphs with the support test counting examples wholly physical as well, as is the convention here. Enlarge A and K past the bound on the order when \(Z=t=0\). The full G would then itself qualify, with any one honest vertex chosen for a.

A useful strengthening is that the examples may be required to arise just from the one-site tests in the proof or two copies joined at that one site. No comparison graph inherits the three-neighbor hypothesis automatically. It is the **physical support before pruning** to which (1) is applied.

## 1. Local inheritance and the permitted duplication

Take a denial of (2) with all three constants tending to infinity. Use the construction of [the marked limit](apex_one_defect_band.md#4-what-comparisons-the-marked-limit-actually-uses), including in Y the supports from the maximal family. This gives the locally finite rooted F of finite expected degree with mark set T and a common apex z satisfying all the dyadic exclusions. Every finite cycle in F has length below L, every nonbridge block is finite and every simple path within a block costs at most \(P=L^2\) by the vine bound. Sites have degree at least two and bivalents are marked.

Two separate facts transfer.

* Every nonempty finite set of **unmarked** F sites has at least three outside neighbors in F. Its entire physical star is present in the residual graph. If (1) had a small-complement qualification, the fixed set leaves at least three other vertices eventually on the growing orders.
* The zero-defect license extends to a test whose **only** bivalent is the distinguished deletion site a. Indeed identify that one site of two disjoint copies of the putative test graph. Its degree becomes four; no simple cycle visits both copies, and removing it leaves just two copies of the physical support. The resulting order is fixed. If needed for a wholly physical test with a lone bivalent, use that vertex itself as a.

Here is the support detail for this last operation. A failure of any one fixed test with positive probability has a finite-radius realization in the law, with the edges after the one deletion physical and the necessary outside incidences supplied by the omitted real sites or by genuine marks. Its remaining support may be disconnected but lies in a ball of F since F is connected. For a positive-density event of this kind in the approximants there are two disjoint occurrences: fix a sufficiently large bound on the relevant doubled-radius ball order using tightness, and greedily separate the occurrences. Choose **all** the finite exterior data in these disjoint balls; the mark incidences go to Y, outside both. Thus the two supports together meet the host condition for the doubled example off Y, contradicting maximality. There is no assumption of two copies at the same physical site. Countable finite tests and ball sizes suffice. In particular any finite physical 2-connected block has at least two bivalents; otherwise apply the test to the block itself.

## 2. Nonempty marking

The unmarked component event has probability zero. Otherwise, as in [the unmarked layer proof](no_apex_branching.md#2-local-consequences), an induced subgraph B on a linear number of vertices lies away from all marks in the finite residual graph, with \(o(n)\) exceptional boundary sites. Specifically take a distance layer at a positive index tending slowly to infinity with size \(o(n)\) and retain that layer and everything farther from the marks. Include the layer and three additional sites if necessary among its damage Z'. Apart from the layer all retained stars are intact. Every nonempty set of B off \(Z'\) has at least three outside neighbors in B by (1). The graph misses the indicated bands, with upper thresholds tending to infinity.

Apply [the absolute chorded quota](absolute_chord_quota.md) to B. A fixed positive fraction lie on cycles shorter than L. The [local cycle-band estimate (2)](local_cycle_bands.md#1-local-form) now applies on B with no marks. For clarity its W is fixed at L before the choice of the scale multiplier r. B inherits uniform integrability in the residual graphs, since it has linear order. Thus a fixed positive fraction of the short-cycle sites have W-ball order bounded by some fixed M. For each fixed r, all but \(o(n)\) are also away from the required neighborhood of Z', and the medium band is empty on B. The reciprocal-ball bound is then impossible as r tends to infinity. This proves the assertion without invoking an unrestricted vertex-band theorem for the new L.

There is no finite component of F. If at least three marks occur, attach z. With two marks use the permitted duplication at z. With one or none, use F itself, possibly duplicating at the sole bivalent. All these tests are on a fixed finite support whenever they occur.

## 3. The finite sides and the rooted arm calculations

A finite nonempty side W with its only external contact x has at least two interior marks. With at most one, every unmarked part is behind x and that possible mark, contrary to (1) as transferred above. A singleton consisting of a mark alone cannot be behind one vertex since its F degree is at least two. The degree of x into W is at most two. With at least three such incidences and at least three interior marks adjoining z gives a full example. With just two marks the only possible bivalent is z itself, so duplicate there. Thus the powers and the incidence bound of [no apex branching §2](no_apex_branching.md#2-local-consequences) hold. For its nontrivial comparisons by fusion all other sites are full and the merged site has degree at least three.

The rest of [the exclusion of two or more ends](no_apex_branching.md#3-power-arms-with-multiplicity) is unchanged. Its slot and real-cycle arguments use no numerical upper bound on L, and the comparison with a spare bivalent opposite the fused end was removed by its three-way fusion. We detail the replacements in [arm pressure](arm_pressure.md) in the one-ended case.

1. Use the actual finite sides directed away from the unique end. For each nonbridge on a root-to-mark itinerary, there is a site **other than its two contacts** which has a mark or an off-block outgoing direction to a finite side. Indeed, otherwise the internal set off the two contacts is a nonempty unmarked set with just those possible exits, contradicting (1). This site need not be bivalent in the block.
2. Use [the weighted shell argument](dyadic_shell_pressure.md) in place of the numerical first five sections. Its exact-cell induction uses the actual bivalents of the exact part, which are available as before. Thus the variable-block density remains positive, now with constants depending on L.
3. For [the first-mark estimate](arm_pressure.md#6-the-first-mark-is-much-closer-than-the-maximum), at a nonbridge entrance the two guaranteed bivalents suffice: take all other bivalents as targets, a nonempty list. They have forward continuations in the unmarked part. The fixed-entrance theorem has no odd-cycle exception with this choice. At the physical closure where the witness exits a nonbridge through w and another direction is needed, use item 1, not a third bivalent. Before the mark-free cutoff its site has a genuine forward branch, and the same choice of the connecting parity applies. The power bound, palette, unit-tree midpoint and synchronization tests are unchanged.
4. In [the variable-block argument](arm_pressure.md#7-variable-blocks-must-branch-into-further-large-arms) for gcd one or two again use item 1 to choose the cheap station. There is a passage through it by 2-connectivity. Thin the two selected **endpoint** sites to one common \(F_j\bmod g\) after fixing the baselines, as well as the other specified data; all intermediate copies remain available. The same linear-density spacing proof applies. With turn gcd greater than two the [two-spare test](fixed_two_spare_step.md) already forces at least three internal bivalents, so the power assignment there is available directly. There is no use of a claim that all bivalents in a block can serve as simultaneous terminals.

Thus every input through Section 4 of [the full-apex argument](full_apex_vertex_band.md) holds, including the uniform first-mark distance in a growing initial cone. Here too the good turn in an unmarked cone needs just two bivalents altogether. The common residue modulus can be fixed as \(\operatorname{lcm}(1,\ldots,P)\) using the new P.

## 4. After degree pruning

The original live/nonlive split in [the directed limit](full_apex_vertex_band.md#5-a-locally-finite-directed-limit-with-no-lost-directions) uses the upper arm hypotheses just checked, **before pruning**. Keep the pruning, the two protected paths in each block and the preserving of forward states, with P in place of 1600. We do not claim that (1) still holds in a pruned block.

At the directed stationary stage a finite side with one boundary v need only have **one** internal mark. With none, retain v, pruning it if a leaf. This gives a physical full example or a physical graph with a sole bivalent, impossible by duplication. With one or more interior marks, fusing v to the apex after the direct and common-neighbor tests gives a true power arm. In the case of one incidence at each, the fused site is bivalent; **it is the deletion site**, so the duplication applies. This does not invoke a comparison with a second deficient vertex. All tests are in finite neighborhoods of retained physical sites, and transfer to F even when old unused edges have been discarded. The three-way fusion inside an unused exact branch still has at least three incidences at its merged site. The subsequent directed variable-turn and entropy arguments rely on these powers and the bounded nonlive groups, not on a third bivalent or on (1) in an altered graph.

This excludes the remaining one-ended alternative and proves (2). In particular the stronger statement at 41 for arbitrary hosts is consistent with this one, but here an arbitrary L is allowed under (1). The comparison order A is not computed.
