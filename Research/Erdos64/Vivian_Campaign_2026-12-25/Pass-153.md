# Pass 153 — absorbing internal root edges and two larger mixed completion families

The 17/23-type obstruction of Pass 152 treated unmodified rooted ordinary partials. We now exhaust legal *internal root-edge absorption* for the full 98-state triangle-free treewidth-five ordinary bank. Exact single-turn signatures yield two larger mixed families of **61** and **52** types. These are constructive families, not asserted maximal.

## 1. Absorbed root catalogue

Root a width-five tree decomposition at a bag of at most six sites. Delay the edges internal to that bag, as in the previously audited ordinary closure. Every forgotten vertex has full degree at least three. The 98 exact state profiles determine all future root-edge cycle tests and path-family updates; a physically materialized representative of each state therefore suffices to enumerate the legal root edges and their resulting single-turn masks through length 15, independently of the forgotten graph's order.

For each representative, introduce every count of optional isolated root sites (using a prefix of the indistinguishable zero slots), and enumerate every subset of the at most 15 root edges in increasing edge order. Before adding an edge, direct physical DFS tests for an old simple path of length 2,3,7,15; this is precisely the test that adding it creates a triangle or a C4/C8/C16. Thus every allowed set is reached; no assumptions on maximality of the root edge set. After any allowed set, retain a root signature if every actual root is positively degreed and either:
- six sites have residual positive capacity, or
- at least four roots have residual capacity exactly one.

Residual capacities are 3−degree for degree-one or degree-two roots, and zero for saturated roots. Degree≥3 sites remain in the physical graph but cease to be residual ports. Directly enumerate every simple path length≤15 between distinct residual roots, including paths using saturated roots. Canonicalize by the exact capacity vector and pair masks under every permutation among equal capacities. This signature is sufficient for the mixed contact and transfer tests below; it is not asserted to encode all possible multi-turn interactions.

Complete census: 140 actual-root sets, 5,075 allowed partial root-edge configurations visited, 4,935 edge additions, 1,782 eligible configurations, **250 distinct residual-turn signatures**. Of those, 241 have six residual roots and 128 have at least four single-stub roots (overlap allowed). The archived catalogue gives for every signature the ordinary state ID, actual root mask, absorbed edges, root labels, capacity vector, exact pair menus and a concrete physical representative order. A representative order is not used as a universal size bound.

## 2. Two constructive compatible mixed families

For two signatures, test all two-edge inter-module contact pairs with distinct physical edges and local stub capacity respected. If endpoints coincide at either side, the local turn is zero. Reject a contact pair when some two recorded local path lengths plus the two edges sum to a power of two through 32. A family passes the parallel-contact condition if every surviving pair shares a root on at least one side. The test uses only recorded lengths≤15, so it is a sufficient obstruction to unsafe parallel pairs, even if a physical realization has longer paths.

Pool the distinct nonzero turn masks of a family, shift each by +1, and form all unordered pair sums with repetition. Test every unordered pairing of these pair-sum masks for complementary terms totaling 32. If all pass, every quartet of actual proper turns has an exact shifted total of 32. In particular a simple projected cycle of dyadic length k≥4 can be physically lifted to 8k.

A deterministic greedy construction first retains every self-compatible signature satisfying the quartet test; sort by decreasing physical representative order and increasing signature ID; append a type only if every cross-type contact test and the pooled quartet test hold. Results:

| Family | Eligible types | Pass self tests | Retained types | Unordered type pairs | Locally surviving contacts | Distinct-root parallel survivors | Distinct turn masks | Pair sums | Quartet mask-pair tests | Failures |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A: six residual roots | 241 | 75 | 61 | 1,891 | 11,594 | 0 | 110 | 640 | 205,120 | 0 |
| B: ≥4 single-stub roots | 128 | 59 | 52 | 1,378 | 4,296 | 0 | 110 | 638 | 203,841 | 0 |

Full type lists and exact masks are in the companion JSON. These are two different compatible families, not a claim their union is compatible. Every additional inter-module interface must be formed by direct pairing of the remaining stubs after the module's chosen local edge set has already been absorbed. No extra connector graph is permitted.

## 3. Conflict selection in each family

For m disjoint modules saturating their residual stubs by direct edges, let s be the number of single-stub root sites and d the number of double-stub root sites, aggregated across modules. The conflict graph has V=(s+2d)/2 actual interface vertices and E=d conflict edges (no duplicate physical edge). Max degree≤2; the number of path components is exactly V−E=s/2. Its independent number satisfies both

    α ≥ (V + #paths)/3 = (s+d)/3
    α ≥ #paths = s/2.

Family A has s+d=6m, so α≥2m. Family B has s≥4m, so α≥2m by the second inequality. Every selected interface uses distinct sockets and, by the exact pair contact condition, no parallel pair is selected. Hence the simple mate projection has at least 2m edges and a nonempty min-degree-three subgraph. If the original graph is a true minimum counterexample, this smaller subgraph contains a simple dyadic cycle of length k≥4. Partition its visited modules into groups of four. The pooled exact quartet test selects actual local paths whose shifted lengths total 32 per group; distinct modules/socket choices make the resulting cycle physically simple, length 8k, a contradiction.

Thus no true minimum counterexample consists solely of arbitrary mixtures of either family, with internal root edges already absorbed and direct residual saturation. This covers many cases with admissible local root edges and, in Family B, some with a smaller residual boundary. It does not establish that a minimal host admits such a module decomposition, or exclude other signature families, connector components, triangles, or unrestricted width.

## 4. Replay

```
node TriangleFreeTreewidthOrbitProfiles.js 6 > tw5.json
node TreewidthFiveAbsorbedRootFamilies.js tw5.json
```
[Exact catalogue, family lists and counts](TreewidthFiveAbsorbedRootFamilies.json). All local cycle/path enumerations use physical graph adjacency lists reconstructed from the previously independently verified 98-state closure. No Lean certification or unrestricted proof.
