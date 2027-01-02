# Pass 987 — Leviathan: multi-hub and hub-free repairs, with mixed original menus

Independent whole-core repair suggestion from Clarence-style background audit: in the actual C of Pass 984 the entire set of low ordinary sites is now known. We have audited and extended the cohort comparison to mixed retained/shortened arms, exact two-hub dyadic-band straddling and all parity classes of hub-free repair. This complements the single-hub directed constraints of 985, without a simultaneous physical folding assumption.

## 1. Erase all private bodies and repair every real low site

Use the high hub x and true defect block C of 984. Let L be all ordinary degree-two sites in C (exclude the genuine q). Every nonempty branch gate belongs to L by 984; every other member of L has a real direct edge to x. All remaining C sites apart from q are already full. Let B be the total number of ordinary open sites in all private branches at x. Delete x and all open branches. The retained C has exactly 1+|L| low sites.

For any partition of L into k cohorts each of at least three distinct labels, insert one new hub per cohort, adjacent to precisely its own labels. If k<1+B this is a strict smaller admissible simple graph. Every low ordinary label gains one actual incidence and every new hub is full; q remains bivalent. Thus every such partition forces a dyadic cycle.

In the fixed actual C an exact witness through r different new hubs consists of r genuine pairwise vertex-disjoint simple C paths with distinct endpoints, connected cyclically by the appropriate r hub traversals. Its total price is their summed length plus 2r. A one-hub witness is just one actual path between different labels in the same cohort. No internal-label survival condition is needed since all real C sites remain. Conversely every such physical system with summed price a power constitutes a simple forbidden cycle. This exact construction was independently suggested in the background audit; the multi-hub extension does not presume the simultaneous fold of any original arms.

For two hubs the exact Boolean obstruction is either

* a same-colour pair with an actual price power minus two; or
* two vertex-disjoint actual C paths with four distinct endpoints, both bichromatic, whose price sum is power minus four.

Both cohorts must have size at least three, and B>=2 supplies the strict-order guard. In particular first require a proper 2-colouring of the graph of single-hub power-minus-two witnesses. If that graph is nonbipartite an actual odd circuit of endpoint constraints already obstructs this first test. If it is bipartite, the remaining exact constraints are the two-path clauses, together with the quotas on cohort sizes. None of these clauses asserts compatibility of paths from different witnesses.

## 2. Retain all or part of the original enormous menu family

A stronger comparison is available when some actual private branches are kept. Choose a subset S of nonempty branches to shorten to a direct edge at their gate. Retain all other branches, with their actual original disjoint interiors and full stars. Replace x by k new distinct hubs and attach each retained arm or direct edge to its assigned hub, using its original entire physical incidences in a retained branch. Partition the full actual attachment-label set (including direct labels at already full C sites) into k cohorts of at least three distinct sites. Shortened gates receive a single direct edge from their own new hub. No new hub has any other incidence. If desired omit direct labels at already full C sites provided the same minimum hub degree is retained.

The graph is simple: actual original private open supports remain disjoint, actual ports get their original true incidences or the one new repair edge, and all clone labels are new. Each retained ordinary site is full except q; every new hub has degree at least three. If B_S=sum of deleted open orders satisfies

    B_S > k-1,

there is a strict order decrease. Thus **every** such mixed assignment must create a dyadic. Its exact witness is the previous cyclic sequence of disjoint real C paths, but replace the constant 2r by the sum of the actual available endpoint prices: original branch menu when retained, unit menu when shortened or originally bare. Cycles wholly inside C or inside a single original branch are old and safe. A simple cycle using any new hub uses two distinct attachment labels there, and no whole branch can be visited internally twice; every such cycle reduces to the stated paths in C.

In particular for k=2, a forbidden cycle through both hubs decomposes into two vertex-disjoint C paths, each bichromatic, with four distinct labels. Each path can be closed separately to the original x with its two corresponding actual original arm traversals, **when neither of those endpoints was shortened**. These two original cycles have disjoint ordinary supports off x. Their prices c_1,c_2 sum to the new cycle price. Thus if a forced two-hub witness avoids every shortened endpoint, original dyadic avoidance implies

    c_1 < 2^(j-1) < c_2   or   c_2 < 2^(j-1) < c_1,
    c_1+c_2=2^j.                                            (1)

Neither can equal the half power. Equivalently the two actual original cycle prices must straddle the half-power, and in particular cannot both lie in one common open dyadic band. This is an exact obstruction at two different colours, not a claim that splitting x always preserves dyadic avoidance. The control includes an original clean private-path fixture with two disjoint original cycles of lengths 62 and 66 whose split union gives 128.

## 3. Isolate a single shortened branch with precisely two partners

Use 985's exact original-versus-unit implication network on the actual labels. Suppose private branch i has at least two ordinary open sites (so removing it pays for one extra clone). Let a,b be any different attachment labels other than i such that the core path plus shortened-unit at i plus **actual original price at a or b** never gives a dyadic. For bare labels their original price is one. Take two cohorts

    {i,a,b},  all remaining attachment labels,

with at least three in the second. Retain all actual branches other than i. This is a strict smaller graph by §2. It has no possible one-hub forbidden cycle: original pairs remain safe, and both pairs involving the sole shortened i within its cohort were explicitly guarded. Hence the forced witness must use both new hubs. If it avoids i, its two distinct labels in the small cohort must be exactly a,b; (1) then forces two real disjoint core routes from those specified labels, closing to original cycles straddling some half-power. If it uses i, it uses precisely one of a,b as the other small-cohort label, and gives the exact mixed original/unit two-path sum.

This converts every such choice of two nonwitness partners into a new family of genuine disjoint core-linkage demands. It does not rely on pairwise core witnesses being simultaneously realizable. If no such pair of partners can be found for a selected branch i, 985 already forces single-edit witness coverage of all but at most one of the other attachment labels. Thus either that extreme branch has near-total original-menu incidence constraints, or the new independent multi-hub comparison is available. No assertion that the same dyadic or other endpoints witness all partner choices is made.

## 4. No new hubs: every actual low-label edge cover is a strict test

Return to the whole set L of ordinary degree-two C sites. In the graph of genuine nonedges among L, each site has degree at least |L|-3, since it has exactly two neighbours in C. If |L|>=4 this complement has no isolated site, so has an edge cover. For **any** such edge cover, erase x and all branches and insert just its real nonedges. The order is strictly smaller even with no original nonempty branch. Every low ordinary site is repaired and q remains untouched. True minimum forces a forbidden cycle.

For even |L|>=6 the complement has a perfect matching; for odd |L|>=5 it has a matching missing just one vertex. Here is an elementary proof that does not require a Hamilton cycle theorem. If a maximum matching leaves two unmatched labels a,b, they are nonadjacent and neither can have an edge to any other unmatched label. For each matched pair u,v there cannot be both a-u and b-v, nor both a-v and b-u, since either augments the matching. Thus deg(a)+deg(b)<=2|matching|<=|L|-2 in the even case, contradicting minimum degree |L|/2. In the odd case if three or more are unmatched the upper bound is |L|-3, contradicting minimum degree (|L|-1)/2. This gives the stated matching. For an odd set add one allowed edge from the unmatched vertex to any matched vertex, yielding precisely one two-edge star and all other repair edges disjoint.

In particular any perfect matching chosen to avoid the actual core power-minus-one pairs must produce a dyadic using at least two of its inserted repair edges. Such a witness has an alternating cyclic system of genuinely disjoint original C paths. For the odd edge cover the one two-edge repair star may also be traversed as a two-edge repair segment; the exact same actual degree argument holds. If the complement after avoiding the power-minus-one pairs has minimum degree at least |L|/2 (even), one such matching necessarily exists by the same calculation. This is a genuine dichotomy with dense single-edge witness incidence, not a claim that the multiple-edge cycles can be avoided.

All these comparisons use the full actual common defect block and true order. No Part 804 uniformity or receiver-price bound enters. We have not yet profited from the large size of the original branches enough to find a dyadic-free repair; the actual disjoint-path and band constraints are the target. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass987.js) and [receipt](check_pass987.txt) compare exact two-hub cycle witnesses against literal weighted private-path realizations, including two-hub-only cycles and nonvacuous straddling; finite degree-two complement fixtures verify the matching and edge-cover arithmetic. The layouts are not asserted to meet true minimum degree and order conditions.
