# Pass 156 fourth addendum — absorbed treewidth-six catalogue and thousands of compatible signatures

The new ordinary treewidth-six bank permits exact internal root-edge absorption beyond the unmodified 2,514/947 families. All 6,174 verified ordinary representatives are materialized with up to seven actual root slots. Enumerate every subset of bag-internal edges in a fixed lexicographic order, using literal simple-path DFS to reject any edge that creates C3/C4/C8/C16. Include every allowed partial edge set, not only maximal sets. Actual isolated slots are included by count, up to their indistinguishability. After absorption, when all actual boundary vertices have positive degree, record a type if there are at least six residual roots or at least four single-stub residual roots. Saturated roots retain their physical vertices and may occur inside paths.

The complete catalogue records a **residual signature** as (number of distinct residual roots r, number of single-stub roots s, set of exact nonzero single-turn masks of lengths≤15), with at least one physical origin (ordinary state, absorbed edges, root labels) and occurrence count. Root-pair identities are not needed for the uniform pooled-menu tests; every distinct residual pair is included in the set. This coarser type is not a complete multi-turn profile. Because the underlying ordinary exact profiles characterize every path-family update under root-edge addition, a physical representative's short path masks are valid for every realization of its ordinary profile with those additions.

Census: all 6,174 ordinary states, 8,473 actual root sets, 114,508 legal partial-root-edge configurations visited, 106,035 edge additions, 75,134 eligible configurations, **16,851 distinct residual signatures** (11 with five roots, 3,136 with six, 13,704 with seven).

Select mixed families by the exact uniform menu tests as before. For each group of equal pooled menus, self-test local connector costs (when applicable), cross-pair offsets and quartet targets; then greedily append groups if all existing pooled masks remain compatible, trying several deterministic conflict-weight orders. No optimality claim. The following four constructive families result:

| Density hypothesis | Max virtual cost | Distinct signatures | Catalogue occurrences | Pooled masks | Exact pair-cost tests | Quartet target tests | Failures |
|---|---:|---:|---:|---:|---:|---:|---:|
| r≥6 | 1 | 4,035 | 15,232 | 754 | 284,635 | 7,093,261 | 0 |
| r≥6 | 2 | 1,104 | 3,976 | 358 | 192,783 | 5,051,655 | 0 |
| s≥4 | 1 | 2,634 | 7,770 | 771 | 297,606 | 6,906,186 | 0 |
| s≥4 | 2 | 873 | 2,673 | 344 | 178,020 | 4,875,530 | 0 |

An independent physical recount re-materialized all 4,216 distinct selected-signature examples across the families, checked each absorbed edge against literal target-cycle path tests, and enumerated 2,394,607 residual boundary-to-boundary paths, reproducing every selected menu set and density record (maximum actual representative order 24). The pooled offset and quartet conditions were independently verified using arbitrary-precision bit masks.

## Consequences and scope

- The **4,035-type r≥6 direct-only family** is excluded by the Pass 152/153 conflict matching lemma after all actual root-internal edges have been absorbed. Distinct roots and parallel filtering force a smaller min-degree-three projection, whose dyadic cycle physically lifts at 8k.
- The **1,104-type r≥6 cost≤2 family** is excluded if residual sites are covered by direct and independent singleton connector blocks, or more generally by a disjoint routing-block packing covering at least 6m−8 roots, using the Pass 156 coverage theorem. This extends the prior 947 unmodified-state family to absorbed-root modules.
- The **2,634-type s≥4 direct-only family** is excluded because the actual direct-interface conflict graph has at least s_total/2≥2m path components, hence an independent interface selection of that size.
- The **873-type s≥4 cost≤2 family** passes all arithmetic/parallel tests but the single-root density alone does NOT guarantee enough selected block pairs when connectors use three roots. Its completion is excluded under the additional aggregate coverage or exact pairing threshold in Pass 156 (e.g. at least 6m−8 covered distinct roots), not unconditionally under the per-module s≥4 hypothesis. Do not extrapolate the direct-only path-component count to three-port connectors.

These are compatible families after internal absorption; actual global module supply and connector coverage remain unproved. The complete ordinary treewidth-six theorem does not imply that a minimum unrestricted host decomposes into these types. Erdős #64 remains open.

Replay [TreewidthSixAbsorbedMixedCatalogue.js](TreewidthSixAbsorbedMixedCatalogue.js) using the published parent checkpoint and [selected signature IDs/counts](TreewidthSixAbsorbedMixedFamilies.json). The source regenerates all 16,851 catalogue signatures and verifies the pooled selected masks. IDs refer to the deterministic enumeration order.
