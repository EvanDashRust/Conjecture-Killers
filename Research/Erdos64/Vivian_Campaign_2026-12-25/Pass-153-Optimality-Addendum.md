# Pass 153 addendum — exact optimal families and mixed aggregate credit

The self-compatible candidate pools in Pass 153 are sufficiently coherent that the quartet transfer holds across the *entire union* of both pools, before any cross-contact selection. There are 79 unique types, 124 distinct turn masks, 760 distinct shifted pair sums, and all 289,180 unordered pair-sum-mask combinations contain complementary terms summing to 32. Thus optimizing the family now reduces solely to pair-contact compatibility.

Build a conflict graph on eligible self-compatible types, with an edge between two types if their local two-contact test permits a parallel pair with distinct roots at both ends. A compatible mixed family is an independent set of this conflict graph. The complement of such a family is a vertex cover. The Pass 153 greedy sets are in fact **maximum** under these exact menu/parallel criteria, as certified by disjoint incompatible pairs:

- Six residual roots: 75 self-compatible types, 166 incompatible type pairs. The family of 61 leaves a cover of 14 types. There are 14 vertex-disjoint incompatible pairs: (79,115), (81,157), (113,192), (114,197), (122,225), (124,178), (143,187), (166,212), (172,219), (181,223), (200,234), (208,239), (216,242), (229,246). Every vertex cover meets each pair, so at least 14 exclusions are necessary.
- Four or more single-stub sites: 59 self-compatible types, 62 incompatible type pairs. The family of 52 leaves a cover of seven. Seven disjoint incompatible pairs are (79,115), (81,157), (124,178), (143,187), (166,212), (172,219), (181,223), giving the same exact lower bound.

These optimality claims are with respect to the stated sufficient tests and ability to allow arbitrary repetition of each chosen type, not a global limit on what counterexample decompositions can be excluded.

The 79-type union has exactly the same 166 incompatible pairs as the 75-type six-root pool: four extra five-root types 51 (capacity 11111), 64,65,66 (each 11112) are compatible with every type of the six-root pool. Therefore the 61-type family extends to a **65-type** compatible family with the common quartet transfer. For mixtures across these 65 types, write r for total residual roots, s for total single-stub sites, m for modules. The same interface conflict argument gives at least ceil(r/3) and s/2 selected edges (s is even in a saturated completion). It suffices that either
- r≥6m−8, which holds if there are at most eight five-root modules; or
- s≥4m−4.

In either case the selected simple projection has >2m−3 edges, forcing a smaller min-degree-three subgraph and the exact dyadic lift. Thus this additional mixed class is excluded subject to the stated aggregate credit. We do not claim arbitrary mixtures of 65 meet it.

[Exact incompatible-pair lists, independent sets and disjoint matching certificates](TreewidthFiveAbsorbedRootOptimality.json). No unrestricted solution.
