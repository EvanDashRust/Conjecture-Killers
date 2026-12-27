# Pass 267 — physical two-vertex separator caps and zero-slack seam decomposition

**Status: unrestricted Erdős #64 remains OPEN.** This pass is an independent formal audit and extension of the actual physical cap theory; it is not an unrestricted proof.

Principal head [b5c9363](https://github.com/EvanDashRust/Conjecture-Killers/commit/b5c93633d288561fd00a406fdab0d7c16c18794f) integrates Pass 266's scope fixes and independent bounds; its [minimal cap argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5c93633d288561fd00a406fdab0d7c16c18794f/Research/Erdos64/work/astra63/minimal_cap.md) proves three-connected completions of strict two- and three-defect regions with actual physical nontrivial two-edge cuts. Its [review](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5c93633d288561fd00a406fdab0d7c16c18794f/Research/Erdos64/work/astra63/clarence_review.md) further sharpens CW-2 by the actual number c of middles used: if the weighted charge violates the bound, a comparison graph of order <=min(a,floor((2c+2)/3)) exists. This is a valid stronger comparison under the stated construction, not an unconditional numerical search bound.

Clarence head [2ebffb5](https://github.com/EvanDashRust/Conjecture-Killers/commit/2ebffb514a71912485ee2108b76322b8cc8817c2) supplies a [Lean package](https://github.com/EvanDashRust/Conjecture-Killers/tree/2ebffb514a71912485ee2108b76322b8cc8817c2/Research/Erdos64/work/clarence/Lean) reporting 57 roots and 20,056 transitive declarations, standard axioms only. The principal reports an independent reproduction. I read its scope and receipt; I did not run collaborator scripts, and do not claim independently replaying that package in this pass. Its proof cone does not certify the entire large-core routing theorem.

## 1. Exact paid separator theorem and completion

Let W be a finite set of original vertices of a simple graph G. Let b(S) be the sum over S of (3 minus the degree in G[S]) truncated at zero. Assume **strict** deficit minimality: every proper nonempty subset of W has deficit at least three. This is different from inclusion-minimal qualification by the function f. No dyadic exclusion, numerical order threshold, or maximum degree assumption is used here.

For a partition W=A union B union D of disjoint sets, A,B nonempty and no physical edge from A to B, set P_A to the sites of D having at least two neighbors in A. The paid cap X=A union P_A is proper, since it misses B. Every weak exterior label of A lies in D. The optimized physical deficit bound (Pass 262) and strict subset test therefore imply

    3 <= oldCharge_W(A) + weakContacts_W(A)
      <= oldCharge_W(A) + |D|,

where oldCharge_W(A) counts deficits of A vertices at their degrees in W. This is a genuinely physical paid comparison, not a quotient count.

Consequences independently proved in Lean:

* If b(W)<=3, there is no separation with |D|<=1, because both shore charges would have to be >=2. On the whole graph this yields actual connectivity after deletion of any one site, by forming the reachable-component/complement partition in the original finite graph.
* At any separation with |D|<=2, **each shore** must contain a positive old charge. Thus completing all defective sites into a virtual clique gives actual connectivity after deleting up to two vertices: all surviving defective sites must lie on one side of any claimed separation. This applies in particular to two ports with one virtual edge.
* If b(W)<=3 and at least three ports are present, adjoining a **single fresh apex** at those ports also gives actual connectivity after deleting up to two sites. If the apex is deleted the original graph has lost at most one site; if it survives it places all surviving ports together and at least one old port survives. The other shore necessarily has zero old charge. The Option-vertex completion and actual reachability after deletion are implemented; no Menger theorem is assumed in this particular proof.

For b(W)=2 the strict test implies min degree>=2, exactly two bivalents, nonadjacency of the bivalents, and each neighbor of a bivalent has degree **exactly three** in W. Removing an actual bivalent gives deficit <=b(W)+1 (also valid for other deficits), the physical inequality behind the principal's new qualifying-size ceiling. The paired completion has two-deletion connectivity; its virtual edge need not be dyadic-free. The Lean result does not require the unresolved disjoint-link theorem from Pass 265.

## 2. New stronger result: arbitrary two-vertex cuts

Suppose b(W)=2 and D is a genuine separating set of at most two vertices. Then the separator bound above is tight on both shores:

    |D|=2, oldCharge(A)=oldCharge(B)=1, oldCharge(D)=0,
    weakContacts(A)=weakContacts(B)=D.

Thus the original two bivalents survive and are separated; each deleted vertex has **one or two** neighbors on each shore. This also precludes three or more connected components after deleting D, because each nonempty component would need an original port.

A further strict comparison gives a sharper degree ceiling than the elementary four-contact-plus-one-internal-edge bound:

**Every separating vertex has degree at most four in W. If the two separating vertices are adjacent, both are cubic.** To see this, absorb the entire boundary D into A. All A vertices retain their old degrees. If the deleted pair is adjacent, each gets its one internal edge, and its deficit in A+D is at most one. Since A's old charge is one and A+D is proper, each boundary vertex must contribute exactly one, forcing each to have exactly one neighbor in A. Repeat for B. If D is nonadjacent, each has at most two contacts on each shore and no internal edge, so degree<=4. All these conclusions are checked in Lean.

This bounds the degrees of separator sites in the **minimal physical region**, not their degrees in a larger host. It does not claim that every high-degree vertex of a minimum host has degree<=4.

## 3. New paid three-port caps at every non-singleton two-vertex shore

At both sides of the same two-cut define P_A and X_A as above, and analogously P_B and X_B. If A has at least two vertices, X_A has deficit exactly three by the tight comparison, inherits the strict proper-subset test and has min degree at least two (an isolate or a leaf could be pruned to a proper deficit<=2 set). Hence it has exactly three distinct bivalent ports, and its induced graph has the three-port fresh-apex completion from section 1. The same holds for B. The new Lean theorem checks the paid cap and its three-port classification on the physical carrier. Passing to the induced graph for the apex application is the usual identification of the same induced degrees, not a new virtual path.

We also checked the exact effective-contact deficit identity and a **pointwise zero-slack lemma**: if the weak-label upper bound is tight, every lost incidence at every old vertex must consume one full deficit unit, and each paid vertex has exactly the deficit it would have had with only its original A-neighbors. In the present two-cut case this proves:
* every paid boundary vertex is bivalent in its paid cap;
* any old vertex losing an edge was cubic, loses exactly one edge and becomes bivalent.

Consequently for two non-singleton shores the connectors between the two paid caps have the following **physical** description (written deduction from the verified endpoint statements). Each side's original bivalent is one port. For each deleted vertex d, the corresponding seam port on that side is d itself if d has two contacts there, otherwise its unique neighbor there. These three ports are distinct: a paid site is outside the shore, a lost-edge neighbor is originally cubic (so not the original bivalent), and two omitted labels cannot charge the same old vertex. There are two seam connectors, one per deleted site:
* If D is nonadjacent and d has degree four, d is a bivalent seam vertex shared by both caps. The connector is length zero (identification).
* If D is nonadjacent and d has degree three, it is paid on one side and has a single contact on the other: the connector is its one physical edge of length one.
* If D is adjacent, both separator sites have one contact per shore, and neither is paid. Each connector is a physical path of length two through its own deleted vertex. The edge between their interiors is an additional physical cross-edge.

Caps share only the length-zero seam vertices; otherwise they are disjoint. The connectors are disjoint except for their distinct prescribed endpoints, and the possible cross-edge is explicit. This extends the principal's three-port analysis of nontrivial **two-edge** cuts to arbitrary two-**vertex** separators. It provides actual pieces on which to apply path-spectrum lemmas rather than assuming simultaneous external routing.

If a cap is dyadic-free and its order is strictly smaller than the one-defect minimum N, adding an edge between two nonadjacent ports would leave only one bivalent, forcing a dyadic using that edge. Removing the new edge gives a physical path of length 2^k-1 for each pair; an adjacent pair has price two directly. Combining two such seam paths across the two actual connectors gives length 2^k+2^l-2+connector_length_sum. In particular for connector sum two, equal offered dyadic prices force a physical dyadic cycle, so the two caps' seam price sets must be disjoint. The other connector cases retain genuine exact-scale and parity obstacles; there is no claim to have closed them.

## 4. Verification

Independent complete finite control through eight labeled vertices (all simple graphs, **no** dyadic restriction): [C++ source](Lean267/MinimalCapControl267.cpp), [receipt](Lean267/MinimalCapControl267.log). The test filters b(W)=2 and every proper nonempty induced subset having deficit >=3. It checks nonadjacent bivalents, one/two-site separators, weak contacts and nontrivial two-edge cut scope. At order eight it finds 201,600 strict carriers, 604,800 separator splits, 70,560 nontrivial two-edge cut partitions, no mismatches. All observed separator sites are cubic in this small control; this does not prove that the degree-four alternative is impossible in larger graphs.

Lean 4.38.0-rc1, mathlib 59eeb892: [source](Lean267/VivianMinimalCap267.lean), [build](Lean267/build-receipt.log), [fresh replay](Lean267/vivian-kernel-replay267.log), [hashes](Lean267/SHA256SUMS). Compile the original [Pass 262 physical pocket module](Lean262/VivianTruncatedPocket262.lean) first. The fresh Lean kernel verified 32 roots and **5,838 transitive constants** (types and proof bodies), using only propext, Classical.choice and Quot.sound, no sorry/unsafe/partial. The graph-level separator and endpoint results are certified. The subsequent seam assembly/price comparison above is a written deduction; future work should formally track its exact connector lengths and shared vertices, and use those to attack the remaining two-sided cycle scale obstruction.
