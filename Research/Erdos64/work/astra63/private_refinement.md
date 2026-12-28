# The V-minimum licenses the ordinary blocks in the two refinements

Use the nonadjacent-root V-minimizer P of [the irreducibility theorem](irreducible_singleton.md). An ordinary private body in P is a genuine subgraph with two bivalent terminals and every **internal star intact in P**. Any outside attachment is therefore at one of its two terminals. We do not require the body to be a node of a canonical decomposition.

**Finite implication.** Use any actual relative gap in P or in any ordinary private body Q in P. The smaller-singleton hypothesis for the [two refinements](two_level_gates.md#data-at-any-level), including the all-link version, is available. This also applies to the [returned-exit version](returned_exits.md), through selection of the block and its outside return. The proof concerns the literal chamber construction with its real contacts and formal boundary labels. It is not a license for arbitrary smaller graphs.

## Invariant

For a chamber with physical host H, connected base S and boundary labels off S, require
\[
 \text{every site of } H-S \text{ without a boundary label has its entire P-star in H.}
\]
In the initial chamber H is P or Q. The two terminals of H belong to S and all other stars are intact in P, so the invariant holds. Every internal site of a body occurring in the original private-slot derivation has the full star in P by transitivity because the interior cannot contain an ancestral bivalent terminal, and the only exterior attachments of each body are at its own terminals.

Take the physical contact graph of one exterior component Y, before deleting or compressing any of its blocks. It includes all edges incident to Y in H. Every nonbridge block K of this graph has the following property:

*Any vertex of K whose star in K is not its P-star is a direction site of K in the augmented contact subtree.*

Indeed a vertex in S is an actual contact and supplies that direction. A labeled internal site is joined to a formal leaf, which supplies its direction even when the site was not a cutvertex. Every other site has all its P incidences in the contact graph. If one of these edges is outside K, the site is incident to another block. The other block node is on the real-contact subtree by the connected-base deletion argument of [two level gates](two_level_gates.md). Thus that incidence supplies a direction as well. Here missing **even one** edge is tested, irrespective of whether the remaining degree is already three or larger.

Consequently a nonbridge block with only two augmented directions has all interior stars intact in P. Its direction sites have degree exactly two in K by the usual strict order comparison. It is strictly smaller than P. The two original terminals of H at level zero each have degree two in H and lose at least one edge to the initial base. Neither can belong to a level-zero nonbridge exterior block. All later hosts are subgraphs of such blocks. Thus every two-direction ordinary block priced in the construction is a smaller private body in P and passes (W).

## Passage to the next level

In an active central block every accessible direction site lies in the new low hull, by its role as an endpoint of a tested pair. If the site is inaccessible and off the new hull, mark it and retain it as a boundary site in the next chamber, exactly as in [the boundary accounting](refined_exits.md#the-depth-cuts-and-their-cost). This includes all previously inherited labels. By the preceding property, **every** site off the new hull with an incomplete original P-star has now been marked. This proves the invariant for the next chamber. The argument works before any depth cut there, so a deleted block and a later compression cannot conceal the old incidence. No extra marks beyond the prescribed incidence costs have been introduced.

Induction proves the claim through the last comparison. Every applied (W) test concerns an actual ordinary two-direction block with its original interior stars, not an arbitrary contraction of a marked graph. A future proof dropping a still-high-degree boundary label would need to check this invariant again.

## Caution on later comparisons

This removes the smaller-body issue for applying the bounded-depth distant-exit argument to a gap in the private-first class. It does not make a multi-direction block itself an ordinary body. It also does not automatically license an unrelated test on an off-path component of a chosen central block. There too any interior site lacking a P-incidence, even one still of degree at least three in that central block, must be retained as a boundary direction if privacy is invoked.
