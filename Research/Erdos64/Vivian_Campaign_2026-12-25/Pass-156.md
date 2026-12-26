# Pass 156 — physical verification of the 2,313-state mixed treewidth-six direct completion obstruction

The exploratory family of Pass 155 is now independently verified on the actual physical representatives of all its listed states. In particular it yields an exact non-homogeneous completion obstruction, not merely an exploratory catalogue.

Let a true minimum counterexample be assembled entirely from rooted ordinary partial modules, each belonging to one of the listed **2,313 exact treewidth-six state profiles**, with all positive-degree root sites as given in the module and no additional initially isolated root sites. Each has six or seven distinct residual roots of degree one or two; its interior vertices have degree at least three. Any degree-three-or-more root is already saturated. The physical modules can be different realizations of their state profiles. Suppose all residual deficits are filled by inter-module direct edges (and no added connector component).

For every selected state independently reconstruct its physical graph from the published parent certificate, and enumerate all simple paths between active boundary sites through length 15 by direct DFS. Comparison against the verified single-path record union had no mismatch. Counts: 2,313 states (2,006 six-residual-root, 307 seven-residual-root), 1,737,175 encountered boundary-to-boundary paths, 41,127 active-root pair masks. Each active pair contains length 3, 7 or 15, excluding further internal root edges. Thus the absence of root-internal additions is not an extra assumption for these types (unless extra previously unused root sites are introduced, not covered here).

Pool the exact residual-root single-path length masks; obtain 433 distinct nonzero masks. For every unordered mask pair with repetition, independently enumerate its lengths. In all 93,961 pairs, there exist local lengths whose sum belongs to {2,6,14,30}; two distinct-root contacts would make a cycle of length 4,8,16,32 when the two physical edges are included. Thus any locally admissible parallel-contact pair must share a root in at least one module.

The shifted pair sums (one interface edge per turn, two per pair) were independently computed using arbitrary-precision integer masks, discarding sums≥32 because the complementary pair contributes positive length. There are 1,686 distinct masks, and all 1,422,141 unordered pair-mask combinations contain complementary terms totaling 32. This confirms the prior 32-bit implementation. Every quartet of proper local turns from any mixture of the selected states has exact total 32.

Apply the Pass 152 conflict selection lemma to actual saturated inter-module edges. Each residual root has capacity at most two, and the total distinct residual roots is at least 6m over m modules, hence there is an independent interface set of size≥2m. No selected pair shares a root in a module, and any parallel projection pair would be a shared-root conflict. The selected projection is simple and not 2-degenerate, so has a nonempty subgraph of minimum degree three. It is smaller than the true minimum physical host. By minimality it has a simple cycle of power-of-two length k≥4. Distinct modules/sockets give actual local simple paths; groups of four visited modules can each realize shifted total 32, lifting to a physical simple cycle of dyadic length 8k, contradiction.

Thus direct-only saturation of arbitrary mixtures of this **2,313-state family** is excluded in a true minimum host. This is a statement about the explicitly listed ordinary profiles, not all bounded-width modules, and does not establish that the global host decomposes into them. Extra connector modules, initially isolated additional root sites, other state families and arbitrary global width remain to be handled.

Replay from the public `tw6-checkpoint.json` parent certificate and [selected IDs](TreewidthSixLargeMixedFamily.json):
```
node TreewidthSixLargeFamilyPhysicalAudit.js tw6-checkpoint.json TreewidthSixLargeMixedFamily.json
```
[Independent physical counts and exact pooled masks](TreewidthSixLargeFamilyPhysicalResults.json). No Lean certification or unrestricted solution.
