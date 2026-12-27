# Pass 261 — exact incidence descent, private-contact supply, and localized degree-four obstructions

**Status: unrestricted Erdős #64 remains open.** This pass builds a new exact descent for high-degree-rich cores, not a bound on the order of every counterexample. All graph-theoretic results below are formalized in Lean 4.38.0-rc1 at Mathlib revision 59eeb892, building on the archived Pass 260 and the pinned RA fangtang proof environment (revision 96e26f1f10ba1de172888af933c39a299ab52c5a).

## 1. Exact physical compression

Assume G has no power-of-two cycle and is minimum in order among unrestricted minimum-degree-three counterexamples. In particular G has no square. Let A and B be two disjoint physical vertex families, with chosen incidences R between them; extra physical edges can be ignored. Write d(a) for the number of chosen B neighbors of a.

Suppose every b in B is assigned exactly two distinct A neighbors, and each a retains at least three chosen incidences. Construct K on A using each b as a length-two edge. Two different b cannot supply the same pair because they would create a square in G. Every K vertex has degree at least three. The compression is an actual exact 2-subdivision: branch vertices are distinct, middles are distinct on different edges, and no middle is a branch. Thus a simple cycle in K lifts to a simple cycle of twice its length in G. This proof checks tail-support distinctness and edge distinctness, rather than just abstract path lengths.

If A is nonempty and smaller than G, minimality gives a dyadic cycle in K. Its physical lift contradicts G. This rules out every such pair system, independently of other incident edges in G.

Lean roots: `TwoSubdivision.lift_dyadic`, `minimum_forbids_exact_subdivision`, `minimum_forbids_pair_system`.

## 2. Triple-middle thinning with Hall's theorem

Allow each b to have two or three chosen A-neighbors, with every d(a) at least three. Let C consist of the triple middles. For each a assign deletion capacity c(a)=d(a)-3. Each b in C must discard one of its three incidences. Apply finite Hall matching to give each triple distinct capacity slots (a,i) for 0<=i<c(a). The exact sufficient Hall criterion for this assignment is

    |S| <= sum_{a in N_R(S)} (d(a)-3)   for every S subset C.

All retained middle degrees are two, and branch degrees remain at least three. If t(a) counts the triple middles adjacent to a, an easy sufficient condition is t(a)<=3(d(a)-3) for every a, since every S contributes exactly three incidences to its neighborhood. In particular d(a)>=5 suffices; for degree four, at most three triple neighbors suffices; for degree three, no triple neighbor suffices. This is a capacity matching, not a simultaneous arbitrary identification of three-way vertices.

There is consequently **no physical bipartite cross-incidence subgraph with branch cross-degree at least five and middle cross-degree between two and three** in an order-minimum unrestricted counterexample. This statement holds even if there are arbitrary edges within either side and to the rest of G. The compression decreases the order and doubles the dyadic length.

Lean roots: `triple_thinning_of_hall`, `triple_thinning`, `minimum_forbids_five_three_incidence`, `minimum_forbids_five_three_shore`. The Hall theorem is the finite theorem in Mathlib.Combinatorics.Hall.Finite, not a newly assumed axiom.

## 3. If thinning fails, a specific tight degree-four neighborhood exists

In an order-minimum counterexample any such 2/3-middle system with d(a)>=3 and a proper nonempty branch family must fail Hall at some nonempty S of triple middles. Put T=N_R(S), D=sum_{a in T} d(a). Then

    sum_{a in T}(d(a)-3) < |S|,    3|S| <= D,
    2D < 9|T|.

If d(a)>=4 throughout, write X=sum_{a in T}(d(a)-4) and B_out=D-3|S|, the number of selected incidences from T to middles outside S. The sharper inequality is

    2X+B_out < |T|.

In particular strictly more than half the branches in T have degree exactly four. This supplies a localized, quantitatively tight pocket if one cannot compress. The degrees and boundary are in the chosen cross-incidence relation, not necessarily total physical degrees or the full physical edge cut of the pocket.

Lean roots: `minimum_forces_capacity_deficiency`, `deficient_neighborhood_degree_bound`, `deficient_neighborhood_majority_four`, `deficient_neighborhood_boundary`.

## 4. All-subset incidence bound

For disjoint physical sets H,L in a minimum counterexample, suppose every vertex in L has at most three neighbors in H. In every nonempty induced cross-relation on subsets, either some H vertex has at most four neighbors in L or some L vertex has at most one neighbor in H; otherwise section 2 applies. Empty sides are trivial. Delete such vertices iteratively. Counting edges when deleted gives the unconditional-on-maximum-degree bound

    e(H,L) <= 4|H| + |L|.

The same bound holds on all smaller pairs of subsets. In particular for L consisting solely of vertices having two or three H neighbors, |L|<=4|H|. This is a new physical incidence constraint and does not require H to be independent.

Lean root: `minimum_incidence_peeling_bound`.

## 5. Connect to Pass 260's large-core ceiling

Use exactly the induced-host notation J=subG G W from Pass 260. Let H=highCore(J,W) be internal-degree-at-least-four vertices, C=highContacts(J,W) be internal cubic vertices adjacent to H. Split C into P (exactly one H neighbor) and L (two or three H neighbors). Section 4 gives |L|<=4|H|.

Pass 260 proves that at a minimum unrestricted counterexample above order 2222, a sufficiently large minimum qualifying core obeys

    |W|/2 < |H| + 4^r |C|,

where r=cubicDeepRadius (a fixed absolute, potentially huge constant). Combining,

    |W|/2 < (1+4*4^r)|H| + 4^r |P|.

Thus even with unbounded internal degree, a large core cannot concentrate its contact supply solely on a small number of high vertices and a large number of shared cubic contacts. Either there are linearly many distinct high vertices or linearly many distinct cubic vertices touching exactly one high vertex. No bounded maximum degree is assumed.

Remove from P every vertex adjacent within J to an internal degree-defect vertex (<3). Call the remainder P_clean. The removal costs at most twice the truncated deficit of W. Pass 260's negligible-deficit lemma yields, eventually,

    |W|/4 < (1+4*4^r)|H| + 4^r |P_clean|.

Each vertex of P_clean has a unique high neighbor plus two distinct internal cubic neighbors. These are actual length-two branch extensions from a high vertex. This does not yet make all extensions mutually disjoint or build a dyadic cycle; extracting compatible physical routes is the next issue.

Lean roots: `shared_contacts_le_four_high`, `eventual_high_or_private_contact`, `clean_private_physical_neighbors`, `eventual_high_or_clean_private`.

## 6. Independent principal-branch update, not included in our Lean replay

During this pass the Astra/Mabel research branch advanced to [5b9106d](https://github.com/EvanDashRust/Conjecture-Killers/commit/5b9106dcc43bbd2f9429ebd73275d2ab7d03f7c7). Its [truncated transfer](https://github.com/EvanDashRust/Conjecture-Killers/blob/5b9106dcc43bbd2f9429ebd73275d2ab7d03f7c7/Research/Erdos64/work/astra63/truncated_transfer.md) reports a written arbitrary-degree large minimal-core dichotomy: a sufficiently large qualifying minimal core contains a dyadic, or there exists a one-defect comparison graph of order at most 2811 (and hence an unrestricted minimum-degree-three counterexample of order at most 5621, by identifying the unique bivalent site in two copies). This makes no claim about the order of the whole host when its minimum core is small. The report explicitly depends on the prior written stable modulus, two-compatible-slot, and nested-spoke arguments. Its supplied finite checks test truncated deficit accounting and residue arithmetic, not the whole proof. I inspected the written statement and dependencies, not independently certified them. The claimed arbitrary-degree large-core transfer is separate from the Lean results above; the next audit should prioritize that dependency chain and the small-core/large-host loophole.

## Reproduction and scope

The six new proof modules in Lean261 are to be built after the previous campaign modules, using the same pinned Lean/Mathlib and RA fangtang checkout. Compile them in this order: VivianExactSubdivision, VivianPairCompression, VivianTripleThinning, VivianHighIncidenceDescent, VivianHighIncidencePeeling, VivianPrivateContactDichotomy. Replay the cumulative theorem roots using VivianKernelReplay261.lean. The replay includes these new formal results, previous roots, and the earlier published large-girth proof; it does not certify all claims in earlier written passes, the principal branch's new transfer, or unrestricted #64.

Fresh kernel replay completed: **25,608 transitive constants**, only propext, Classical.choice, Quot.sound; no unsafe/partial constants and no sorryAx. Source and receipts are hashed in Lean261/SHA256SUMS.
