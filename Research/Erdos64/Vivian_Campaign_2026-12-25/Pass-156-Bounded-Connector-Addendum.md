# Pass 156 second addendum — bounded three-port connector components and enlarged mixed families

The singleton-connector argument extends to arbitrary connected **three-port connector components** with bounded local path length. Internal triangle-containing connector graphs are allowed; the rooted modules themselves are the verified triangle-free treewidth-six profiles.

Let each residual root have capacity one or two and each module have at least six residual roots. The completion uses direct inter-module edges and pairwise disjoint connected connector components, each with exactly three external edges, all to module roots. There are no other external edges between connector components, no extra module-internal root edges, and no additional initially isolated module roots. Assume that any two attachment sites within a connector can be joined by a simple internal path of length at most L−2; coincident attachment sites use length zero. The resulting virtual link length is an integer in [2,L]; direct edges contribute 1.

The following three menu conditions suffice:
1. For any distinct residual root pair inside a module, for every possible connector cost c∈[2,L], its physical menu contains a length d−c for some dyadic d∈{4,8,16,32}. Thus any connector virtual edge between distinct roots of the same module creates a forbidden dyadic cycle. It is not necessary to forbid two connector contacts to the *same* root.
2. For every two allowed nonzero residual-turn menus from the mixed family, and every summed link cost c∈[2,2L], some length choices sum with c to 4,8,16 or 32. This excludes any selected parallel virtual link pair joining the same two modules at distinct roots.
3. Every quartet of allowed shifted turns (path length +1) realizes every integer in [32−4(L−1),32].

The previous line-graph matching proof needs a small adaptation if two external edges of a connector meet the same root (at different sites of the connector). Build the clique blocks on **distinct** roots served by a direct edge or connector component. Every three-port block has at least two distinct roots because no root has more than two available stubs. Each root is in one or two distinct blocks; a root meeting the same block twice is treated as belonging to just that block, with a private leaf in the auxiliary multigraph. Hence the root compatibility graph is the line graph of the same block multigraph construction. Each connected component has at least two root vertices. The adjacent-edge pairing lemma gives a matching of at least r/3≥2m distinct root-site pairs. A clique has size at most three, so at most one selected pair uses any connector component. Choose actual connecting paths in the disjoint selected connector components, with their given bounded costs. The virtual projection has no loops (condition 1, and matched roots are distinct) or parallel edges (condition 2).

As before, it forces a minimum-degree-three subgraph in a smaller graph. In a true minimum host choose its dyadic cycle k≥4. Group its consecutive virtual edges and module turns into groups of four. The extra virtual cost over one per link is t∈[0,4(L−1)]; condition 3 supplies shifted turn sum 32−t. Add the actual costs, giving total 32 per group and physical simple cycle 8k. All selected connector paths have disjoint interiors, distinct root sockets and separate modules, so no repeated physical junction is introduced.

## Exact family counts and independent physical audit

Selection uses internally blocked ordinary bank states with six/seven residual roots. The following concrete families satisfy all respective menu tests, verified by literal path DFS on every selected physical representative and exact arbitrary-precision pair-sum masks:

| Max virtual cost L | Mixed number of states | Six / seven roots | Unique menus | Pair-cost tests | Distinct pair sums (full mask) | Quartet target checks | Failures |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 (direct only) | 2,514 | 2,037 / 477 | 508 | 129,286 | 2,525 | 3,189,075 | 0 |
| 2 (singleton / zero connector internal distance) | 947 | 816 / 131 | 168 | 42,588 | 496 | 616,280 | 0 |
| 3 (attachment distance≤1) | 100 | 86 / 14 | 65 | 10,725 | 213 | 205,119 | 0 |
| 4 (attachment distance≤2) | 4 | 3 / 1 | 17 | 1,071 | 53 | 18,603 | 0 |

The L=1 family improves the earlier 2,313-state selection by ordering candidate groups by increasing weighted cross-contact conflict (state count). Multiple alternate deterministic and seeded orders did not beat 2,514; no maximum is claimed. The L=1 full-mask pair-sum count differs from the truncated-mask selection count because the literal audit retains the irrelevant bit at 32, which cannot be complemented by a positive second pair. The L=3 family includes possible triangle connectors with all three attachment sites mutually adjacent. L=4 allows arbitrary three-port components whose attachment sites are mutually within distance two. The test found no self-compatible group for the full uniform L=5 interval; this is a limitation of the sufficient condition, not a counterexample or impossibility proof.

Selected IDs and all directly recomputed pooled masks: [TreewidthSixBoundedConnectorFamilies.json](TreewidthSixBoundedConnectorFamilies.json). Replay from the public parent certificate: `node TreewidthSixBoundedConnectorPhysicalAudit.js tw6-checkpoint.json TreewidthSixBoundedConnectorFamilies.json`.

These are precise completion obstructions for the listed mixed families under the stated connector hypotheses, not a proof that a minimum counterexample admits such a decomposition. Connectors with four or more external ports, arbitrary attachment distances, unlisted modules, and unrestricted global structure remain open. No Lean certification.
