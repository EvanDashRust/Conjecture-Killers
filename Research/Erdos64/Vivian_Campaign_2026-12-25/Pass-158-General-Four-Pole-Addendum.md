# Pass 158 addendum — exact three/four-incidence substitution catalogue

A true minimum counterexample cannot contain a shore admitting a strictly smaller target-free replacement with no additional short-turn possibilities. This extends the previous three-edge-pole substitution to four-edge cuts, including repeated attachment sites, by using exact total-length masks of two disjoint physical paths.

## 1. Port-level substitution lemma

Suppose an induced shore H has exactly t∈{3,4} physical cut edges, every interior vertex and every nonattachment vertex of internal degree≥3, and each attachment root has capacity (internal deficit) one or two; the external cut incidences saturate the capacities. A replacement P has t labelled external stubs, internal minimum requirements at its attachment roots, and no power-of-two cycle. Label existing cut incidences 0,...,t−1. A stub bijection from P to H is allowed if any two stubs attached at the same root of P are also attached at the same root of H. This prevents merging two formerly distinct H roots whose exterior neighbors might coincide; splitting a root is permitted if the path-profile inclusion test allows it. Retain each physical exterior incidence with its corresponding P stub.

A simple cycle crossing the cut uses two or four distinct incidences. For two, record the exact physical simple path-length mask for the two stubs, using a zero-length turn occupying the root if the stubs coincide. For four, record the total lengths of a pair of vertex-disjoint physical paths, one for each pair of a specified matching on the four stub labels. If two stubs at a root are paired together, the zero-length turn occupies that root and the other path must avoid it. If a root's two stubs are in distinct pairs, the two paths cannot be disjoint and that matching is inadmissible. Other boundary roots can be interior vertices of a path if not required by the other path. These are exact physical compatibility conditions.

Require every single-turn length and every matching-specific two-turn total length achievable in P to occur in H under the stub bijection. Then any simple cycle in the smaller replacement host lifts:
- if outside P, it is unchanged;
- if wholly inside P, it is not dyadic by P's own target-free property;
- if crossing the cut, replace its one or two internal paths with the H witnesses to the same pairings and total length. The paths are physically disjoint, the outside portion is unchanged, and attachment coincidences are handled by zero turns.

The lifted cycle is simple and of precisely the same total length. The substitute graph has min degree≥3 and is simple by the capacity and no-merging conditions. If P is smaller, minimality is contradicted. This argument is independent of the width of the remaining host.

## 2. Complete rooted small-cut catalogue

Use the general (triangles allowed) treewidth-four ordinary bank of Pass 157 and all allowed internal root-edge subsets. With minimum internal degree at least one and total deficit three or four, the physically attainable order is at most 15 or 30 respectively. Every possible one or two internal paths therefore has total length≤31, so the exact ordinary 32-bit profiles are sufficient for full port-profile extraction, not merely a short-distance approximation.

For a single nonzero pair, union every compatible single-path record over all interior bag masks. For two distinct nonzero pairs, union every matching record with that pair set. If one pair is a zero turn at r, use the single-path record for the other pair but exclude interior occupancy of r. If both are distinct zero turns, total length zero is present; if two pairs would use the same root, the mask is empty. Canonicalize by all root permutations within equal capacities, including the matching-specific masks. The order of each realization is fixed by the ordinary state's exact interior count plus actual boundary order, as shown in Pass 158.

The complete census visits 22,484 legal configurations (including the empty actual-root case) over 9,111 root sets; 1,114 have deficit three or four and positive interior degrees. It yields **183 exact port profiles**:

| Stub capacities on distinct roots | Profiles | Configurations |
|---|---:|---:|
| 1,1,1 | 6 | 109 |
| 2,2 | 1 | 1 |
| 1,1,2 | 9 | 278 |
| 1,1,1,1 | 167 | 726 |

All 183 types have fixed physical order individually in the observed complete rooted census. Using every allowed stub bijection to compare full single-turn and four-incidence total masks against every smaller type, **26 types yielding 219 final configurations are eliminated** in a true minimum host: one three-stub type (25 configurations), one repeated-root four-stub type (53 configurations), and 24 four-distinct-root types (141 configurations). Every witness uses the full matching-specific condition. No size threshold is claimed for uneliminated types beyond the existing rooted order bounds.

Examples: the previously described order-eight all-[2,7] three-pole reduces to an order-seven pole; a repeated-root four-pole of order nine reduces to order eight; distinct-root examples include 10→9, 11→10, 14→13, some 15→13, and 16→14. Complete mappings and replacement IDs are in the data. No target-free candidate was omitted on the ground of root configuration or matching ambiguity.

## 3. Independent physical verification of actual substitution witnesses

For every one of the 43 distinct types involved as either forbidden shore or smaller witness, reconstruct its physical representative and absorbed root edges. Directly enumerate all simple root-pair paths, and compute matching-specific total lengths of physically disjoint path pairs (including singleton zero-turn occupancy). Group actual paths by length and find disjointness by literal vertex masks, using a bitset of blocked paths for large groups. In total 24,668 distinct path-mask records and 9,706 fixed-length disjointness checks reproduce every abstract port profile exactly. All witness orders agree with the exact catalogue; the parent bank's physical representatives and final root-edge operations were checked in Pass 157. Thus the stored subset mappings correspond to actual smaller legal replacement graphs, not an interval approximation.

Replay [GeneralSmallPoleSubstitution.js](GeneralSmallPoleSubstitution.js) on the complete fresh general-width-four production JSON. [Catalogue, exact mappings and physical audit](GeneralSmallPoleSubstitutionResults.json). This is a genuine minimum-host reduction for these 26 types, not a homogeneous completion theorem. It does not show that every true minimum graph contains such a shore, nor exclude the residual 157 types, arbitrary larger cuts, general higher width, or the unrestricted conjecture.
