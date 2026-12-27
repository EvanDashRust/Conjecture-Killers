# Pass 272 — three- and four-vertex separator bounds, with new physical seam prices

**Status: OPEN.** We extend the paid two-separator structure used in the principal [separator fan](https://github.com/EvanDashRust/Conjecture-Killers/blob/c61744e041bd90615678bb6e2aa70935435f0089/Research/Erdos64/work/astra63/separator_fan.md) and [directional seams](https://github.com/EvanDashRust/Conjecture-Killers/blob/c61744e041bd90615678bb6e2aa70935435f0089/Research/Erdos64/work/astra63/directional_seams.md), with precise component counts for three and four deleted vertices **even in arbitrary degree**, plus a further smaller-order reconnection test. Both collaborator heads checked: principal [c61744e](https://github.com/EvanDashRust/Conjecture-Killers/commit/c61744e041bd90615678bb6e2aa70935435f0089), Clarence [2ebffb5](https://github.com/EvanDashRust/Conjecture-Killers/commit/2ebffb514a71912485ee2108b76322b8cc8817c2). No collaborator code run. The counting lemmas apply to strict proper-deficit minimality alone; the reconnection deductions require actual least order M.

## 1. Definitions and a physical contact lemma

Let W be finite simple of minimum degree at least two, with exactly two bivalent sites, and assume strict proper-deficit minimality: every nonempty proper induced subgraph S has

    b(S)=sum_{v in S} max(0,3-d_S(v)) >= 3.

There is no subcubic or dyadic exclusion hypothesis in sections 1–4. Let D be a deleted set, and C a component of W-D, assuming at least two such components. Write b_C for the old deficiency in W of vertices of C. Let w_C count distinct sites d of D with one or two neighbors in C, and n_C count those with at least one.

Include in C's paid cap every d of D with two or more C neighbors. Every omitted singleton contact costs at most one at its C endpoint; every included site with two contacts costs at most one at that site; included sites with at least three contacts cost nothing. Extra edges only help. This cap misses the other component(s), so strictness implies

    3 <= b_C + w_C <= b_C + n_C.                      (1)

Call C free when b_C=0. All free components meet at least three distinct separator labels. If a free component meets exactly three labels then all three contacts are weak (one or two neighbors); its paid cap has exactly three distinct bivalent ports and all other vertices of degree at least three. Indeed the bound is then tight, so each potential deficit contribution must be exact: singleton losses have distinct formerly cubic endpoints, paid degree-two sites are genuinely bivalent in the cap, and no edge between them can silently remove a paid deficit.

More generally, for any selected free components use their union together with just the separator labels they meet (include all actual such labels). Each C vertex retains its entire W star. If t_d counts the number of selected components adjacent to d, then the deficit of the union is bounded by

    sum_{d:t_d>0} max(0,3-t_d).                         (2)

This pays distinct physical incidences from different components; untouched separator sites are omitted, not charged as isolated vertices. Extra multiplicities and edges in D only reduce the bound.

A proper nonempty induced set of deficit exactly three with more than one site has minimum degree two: otherwise deleting an isolated site or a leaf removes at least two units and adds at most one, giving a forbidden smaller proper set of deficit at most two. This elementary pruning observation is used below.

## 2. Three deleted vertices: at most three components

Suppose |D|=3 and W-D has at least four components. At most two components have old deficiency, so choose two free ones. Each touches all three D labels by (1). Choose a third component, still omitting at least one, with old deficiency b<=1: if only two free components exist, the remaining two or more charged components split at most two units. If more free exist choose a free third instead.

Take these three components and all of D. Every separator site has at least two contacts from the first two free pieces. By (1), the third contacts at least 3-b labels, so the total remaining deficit at D is at most b. All retained component sites keep their original stars; their total old deficit is b. Thus the induced proper set has deficit at most 2b<=2, contrary to strictness. Hence **every three-vertex deletion leaves at most three components**.

### The three-way free/free/charged case

Suppose exactly three components, of which two are free. The union of the two free pieces and D is proper and must have deficit at least three. Every separator label has at least two neighbors in this union, so all three labels must have degree exactly two there. Consequently D is independent, and each free component attaches by exactly one edge to every D label. All three attach at distinct formerly cubic sites in each component by the paid cap equality. These are two disjoint connected genuine three-port caps F,G.

Write E for the third component. If E has old deficiency b, and meets r labels, then the only bivalent sites of D in W are the 3-r labels not met by E. Since W has two units of deficit, b+3-r=2, i.e. r=b+1. Equation (1) gives r>=3-b. Thus b is one or two. If b=1, E meets exactly two labels and the remaining separator label is the other old defect; if b=2 it meets all three. Three free components are impossible: all D labels would have three contacts and no vertex of W would be deficient.

## 3. Four deleted vertices: at most four components

Suppose |D|=4. Any four free components have 4-tuples of contact counts t=(t_1,...,t_4), each t_i<=4 and sum t_i>=12 by (1). Formula (2) is at most two. For example if a label is untouched, all other three counts are four and the charge vanishes. If all are touched, the largest possible charge at total at least twelve is two. This finite inequality is Lean-checked. If these four components omit any other component, this contradicts strictness.

For any three free components omitting at least one other, each t_i<=3 and total at least nine. Formula (2) is at most three, so exact equality is forced. No label can be untouched (then all the other counts are three), hence all four labels are included, total t is nine, and each free component meets exactly three labels. The actual deficit at every deficient separator vertex equals its count-based deficit. If a count were one, that site would actually have degree one in the induced region of deficit three, which is forbidden by the pruning observation. Thus the counts are necessarily a permutation of (3,2,2,2).

In particular, **three free components in a proper selection on a four-gate separator miss three distinct labels, one each**. The fourth label is touched by all three. The three count-two labels have exactly two physical contacts into this union, so each is reached by two different free pieces by one edge each; no edges among D are possible (any such edge touches a deficient label). The fourth label may have one or two contacts from each free component, since all three contacts from each component are weak by (1). The union of the three free pieces and D is a genuine three-port region, its ports precisely the three count-two labels.

Now suppose there are at least five components. At least three are free. Four or more free would contradict the four-free bound on a proper selection. The only remaining possibility is exactly five components: three free and two charged, each with one old bivalent and none in D. Use the triple-free region as the starting set. Its separator deficits sum to three. Adding either charged component alone is still proper, so its deficiency is at least three. The added component has one old unit (and all its D neighbors now present), hence the separator deficits can decrease by at most one. The reduction from adding both is at most the sum of their individual reductions: for any gate with degree d its gain g(d,h)=(3-d)_+-(3-d-h)_+ has diminishing returns, and g(d,p+q)<=g(d,p)+g(d,q). Thus adding both charged pieces repairs at most two of the three gate deficits, leaving one old gate unit plus the two original charged units. This gives b(W)>=3, contradiction.

Therefore **every four-vertex deletion leaves at most four components**, with no maximum-degree assumption.

### Equality restrictions

If there are four components they cannot all be free. Otherwise every triple is proper and every label has at least two contacts from each triple, as above. Every label must then have at least three contacts among all four, and every component vertex is full, contradicting b(W)=2.

If exactly three components are free and the last E carries positive old deficiency b, the triple-free union has the (3,2,2,2) description above. E must repair exactly b+1 of the three count-two labels. If b=1 precisely two are repaired and the remaining label is the second old defect. If b=2 all three are repaired. The full label can receive extra contacts but does not need repair.

### Comparison with the subcubic case

For arbitrary |D|=k in a subcubic W, summing the strict component inequalities directly gives

    3p <= sum_C b(C) = 3k+2-2b_D-2e_W(D),

where p is component count and b_D is the old deficiency on D. Hence p<=k. This is a direct cut count. The new results above establish its three- and four-site instances without restricting the degree of D or any component.

## 4. Actual smaller-order reconnections and physical prices

Assume now an actual dyadic-free least two-defect graph K of order M, with strict proper-deficit minimality and edges minimized second. These deductions use the order comparison (not merely the preceding counts).

### Two free components across a three-site separator

Use F,G and labels 1,2,3 from section 2. For i<j write X_ij,Y_ij for the respective actual port-to-port path length sets. The original union with D has three separate length-two connectors, so every pair-turn set X_ij+Y_ij+4 avoids the dyadics.

Shorten any one connector i from length two to one, keeping the other two as length-two links with separate fresh intermediate sites. Use disjoint copies of F,G. All six ports are repaired, exactly the two remaining link interiors are bivalent, and the resulting graph is smaller than M since E is omitted. A forced dyadic must cross the two pieces twice, using i and some j: all other pair turns retain the original cost four. Thus for every i, some incident pair (i,j) has X_ij+Y_ij+3 hitting a dyadic.

Likewise shorten that chosen connector to zero by identifying its two ports. This is simple (only one merger and no other shared sites), and has still smaller order and two bivalents. A crossing simple cycle switches twice. If the merged site is passed inside one of the two paths rather than used as a switching site, its unmerged version is still a physical path, and repeated visits to the shared vertex cannot occur. Hence some incident pair has X_ij+Y_ij+2 hitting a dyadic.

There are three possible physical pairs, and both families of marked pairs cover all three labels. Each family therefore has at least two marked pairs, and they intersect. In particular **at least one common physical port pair offers dyadics at both shifts 2 and 3, while shift 4 is forbidden**. This is exact pairwise alignment of the port identities, not a claim that the two dyadics use the same exponent. Lean checks the finite edge-cover intersection. Unlike general independent two-port sums, the actual three-label topology forces one pair to satisfy both lower shifts.

### Four-site separator with three free components: at most one double payment

For the triple-free case of section 3, call the full label d. Every free cap meets exactly three separator labels. Its two count-two labels have one actual contact each. At d each cap has one or two contacts. Two different free caps meet the same two labels d and one of the three count-two labels c. If both pay d by two contacts, their paid caps share d, and their c-ports are joined by a length-two physical path through c. No other intersection exists. Their other ports are left bivalent. This is exactly the zero-plus-two connector in the principal [unit-moving comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/c61744e041bd90615678bb6e2aa70935435f0089/Research/Erdos64/work/astra63/separator_fan.md): take disjoint copies and join both pairs by direct edges, preserving crossing cycle lengths. There is no duplicate or physical repeat because the only original common site was d and the c-interior is outside both caps. The replacement has order equal to the physical union used (one identification balances one extra connector interior), omits the third free component and E, and has only two bivalents. It would be a smaller dyadic-free graph, impossible.

Thus **at most one of the three free components pays the common full gate twice**. The full gate has degree exactly three or four in the triple-free proper region. This is a true least-order restriction; it is not asserted for an arbitrary strict-deficit synthetic graph.

Neither the count bounds nor the shifted pair offers force a finite upper bound on M. They exclude certain separator configurations and refine the actual cap decomposition.

## Verification

[Lean source](Lean272/VivianSeparator272.lean), [build receipt](Lean272/Build272.log), [independent control](Lean272/SeparatorControl272.py), [receipt](Lean272/SeparatorControl272.log), [checksums](Lean272/SHA256SUMS). The source checks contact/deficiency inequalities, low-degree pruning arithmetic, exact triple contact counts, diminishing returns, the general subcubic cut count, and the simultaneous pair-coverage fact. The graph arguments are written, not claimed fully mechanized. The control tests all 70 feasible four-free count vectors, all 125 three-mask choices (60 exact, 24 leafless exact), 12,800 two-charged addition vectors, and 180 seeded physical graphs, 155 strict and 31 with high sites. It also exercises two explicit strict motif graphs (order 12 with two free across three labels and order 16 with three free across four labels), and rejects a proposed nonstrict high-degree motif. All physical-cut checks agreed. The controls may contain dyadic cycles and are not examples at M.

**Next:** combine the four-separator triple-cap structure and the actual two-/three-exit integral obstructions of Pass 271. Further progress needs a length-alignment argument or a global theorem excluding the surviving structures at a true minimum.
