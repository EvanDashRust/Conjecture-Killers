# Pass 487 — Restored trees spanning every high hub of a connected critical component

29 December 2026 UTC. Continue [Pass 486](Pass-486.md), with Mabel's [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63) still unchanged. The previous marked-tree construction required genuine spare branches at its internal degree-two skeleton sites. This is a serious issue: those sites may be separated from the high hubs by arbitrarily long chains. The key observation here is that **the internal degree-two skeleton sites themselves can be paired over even actual tree paths and filled by fresh unit edges in an odd-cycle comparison**. They do not need independent extra arms. Only the tree's leaves need the original spare incidences. This enables a comparison spanning every high-degree site of an entire connected component of the residual J graph.

## 1. Choose only genuine critical strands

Keep the successful folded comparison U+ below the original one-defect minimum N, as in [Pass 483](Pass-483.md). The residual J is the simple bipartite short-strand graph within a fixed actual rigid band. Its vertices are real internal skeleton sites. An edge e=ab of J is the real two-unit strand a-w_e-b in F, with a distinct cubic physical midpoint w_e and its full private critical arm A_e to the common actual folded apex v. Its arm interiors are private across distinct J edges, and disjoint from the band skeleton and its strand interiors. Each retained arm has one incidence at each end and full internal degrees. No direct unit edge is asserted between the real J endpoints.

Let H be any actual nontrivial tree subgraph of J. Retain the full actual length-two strand of every H edge, and restore **every** corresponding midpoint arm. Denote the resulting physical tree before restoring arms by the subdivision of H. Every interior strand midpoint is now cubic after restoring its arm. A skeleton site whose degree in H is at least three is already full. The problematic sites are skeleton leaves (degree one) and the internal skeleton degree-two sites.

For every leaf z of H, allocate two distinct unused incident J edges, distinct over all leaves. For each allocated edge z-y, retain just the one actual spoke z-w_e and the full critical arm at its actual midpoint. Do not retain the far spoke w_e-y. It is immaterial whether the far site y belongs to H or happens to be shared by other allocated edges: no far spoke is used. The midpoints and arm supports of the allocated edges must be distinct, as ensured by the allocation. Call these two new marked physical leaves the stub pair at z.

We now have a genuine actual tree K, consisting of the subdivision of H and the two unit stub spokes at each H leaf. The only low sites after restoring the arms are:

* the two marked midpoint stubs at each original H leaf, each of degree two (one spoke and one arm incidence);
* the unmarked original H degree-two skeleton sites, each of degree two.

The original H leaves themselves have degree three after the two stubs. All other skeleton sites in H are full, every old and new midpoint arm interior is full, and v has degree at least three. The arm count is exactly |E(H)|+2|Leaves(H)|, which is at least five for a nontrivial tree. This is an actual subgraph of U+ with precisely the described low-site ledger. There is no demand for a private third departure at an internal H degree-two skeleton site.

## 2. Exact parity pairing of the internal skeleton sites

First match the two stub leaves at each H leaf to one another, adding their direct unit edge. Their fundamental paths are the two actual spokes through that H leaf, so each new exterior cycle is a triangle. The paths of these matches are edge-disjoint and use no edge of the subdivided H itself.

Let D be the set of original H skeleton sites of degree exactly two. If |D| is odd, leave any one selected site x in D unmatched; otherwise leave none. Pair all other sites of D over edge-disjoint paths in H. This is possible by the same parity-edge construction used in Pass 486, but with selected terminals at internal degree-two sites instead of leaves:

* an H edge belongs to the parity forest exactly when one side of its cut contains an odd number of paired D sites;
* at every vertex the degree in this forest is odd precisely at a selected site, and even elsewhere;
* each selected site has original H degree two, so its odd degree in the parity forest is exactly one. Thus it really is an endpoint of the pairing paths, not an internal point of some other pairing;
* pairing incident parity edges at all even-degree vertices decomposes the forest into edge-disjoint paths joining all selected sites, with no cycles because H is a tree.

The pairing is over H first and can be lifted to the actual subdivided H with edge-disjoint physical paths. Every pair has an even positive physical distance, since their endpoints are skeleton sites and every intervening J edge contributes exactly two real units. Add a fresh direct unit edge between the two skeleton sites. It is a simple comparison edge: in the retained physical tree there is no unit skeleton-to-skeleton edge. It gives both previously low sites their third incidence. Its fundamental cycle is odd, of length at least three.

The skeleton pairing paths use only actual H edges and are edge-disjoint from the stub pairing paths. Therefore **all** added edges, including stub matches, have edge-disjoint fundamental cycles. By the cactus argument of Pass 486 these are the complete set of pure exterior simple cycles, all odd. Every vertex of the smaller comparison is full except possibly the one unmatched original skeleton degree-two site. No new vertex is added. The original U+ is strictly below N, so this comparison is licensed without needing any extra outside-volume credit, however long the connecting tree.

By minimality a dyadic must occur. It cannot be internal to any critical arm or entirely in the odd exterior cactus. It uses two distinct private restored midpoint arms and some artificial exterior route between them. The underlying actual tree route is available in U+ and excluded, so the route has a nonzero signed change.

This removes the former full-restoration prerequisite at every internal skeleton site simultaneously, without assuming either bounded degree or a raw interval. In particular it applies to arbitrarily long paths of real J degree-two sites even if none of them has a spare critical incidence beyond the path itself.

## 3. Exact leaf-only incidence allocation

The only allocation remaining is the two stubs per H leaf. For a subset S of H leaves let J\H denote the graph of real J edges not used by H. A leaf z has exactly one edge of H incident to it, so it has deg_J(z)-1 candidates. The number of distinct candidate edges available to S is exactly

    sum_{z in S}(deg_J(z)-1) - |E_{J\H}(S)|.

The subtraction accounts for the only possible double-counting: a candidate edge whose two endpoints both belong to S. Thus Hall's theorem, applied to two abstract copies of each leaf and its candidate edge labels, gives an exact allocation criterion:

    |E_{J\H}(S)| <= sum_{z in S}(deg_J(z)-3)
         for every S subset of Leaves(H).                    (1)

For a set of demand copies that contains only one copy of some leaf, the condition with both copies is stronger, so this checks the complete Hall family. No abstract copy ever becomes a physical vertex or path. A chosen edge is actually truncated at its one allocated leaf, as in §1.

There is also an exact minimum-incomplete-demand count, if needed for identifying the obstruction:

    max_{S subset of Leaves(H)}
       [|E_{J\H}(S)| - sum_{z in S}(deg_J(z)-3)].

The empty set makes this nonnegative. This is the standard matching deficiency, since taking all copies of the represented leaves maximizes the unmatched-demand excess for their common neighbor set.

Several useful sufficient conditions require no computation:

1. If every H leaf has deg_J>=5, it has at least four candidates, each candidate appearing on at most two lists. Thus every set of leaves has at least 2|S| distinct candidate edges. Condition (1) holds. This uses no degree bound on the internal H sites and not even the 2-degeneracy of J.
2. If the H leaves have no unused J edges to one another and each has deg_J>=3, every leaf has two candidates and they are private. In particular leaves in the same bipartition class are fine.
3. For a path between two distinct sites of J degree at least three, choose a shortest path when both endpoint degrees equal three. Its endpoints have no unused J edge joining them (if the distance is one the edge is already in H). Thus the path is licensed. If at least one endpoint has degree at least four, even a nonshortest simple path has enough candidates: their two lists have sizes at least two and three and can overlap on at most one edge. No restriction on internal degree is needed.

In contrast to the earlier full-restoration demand criterion, **nothing is being allocated at the internal degree-two sites**. An original low skeleton site of J degree two causes no Hall deficiency whatsoever when it is internal to H.

## 4. Every high hub in a connected J component is accessible

Fix any connected component of the actual J graph within one band, and let Z be an arbitrary chosen subset of its sites of J degree at least five. If |Z|>=2, take a spanning tree of that component and then prune it to the minimal subtree containing Z. Its leaves belong to Z: a leaf not in Z could be deleted without losing any selected site. All the leaf degrees in J are therefore at least five, so §3 supplies the two actual private stubs at each. **Every site of Z, even if separated by a long low-degree corridor, lies in this single licensed smaller comparison.** No demand is placed on the intervening skeleton degree-two sites, by §2.

If the component has just one such site, use its actual star and the prior one-hub comparisons. For the high set Z of Pass 483 with threshold U>=5, this covers the full high set in each connected J component, not only high hubs adjacent to other high hubs. It can in particular cover every large internal R-band skeleton site lying in that component whose residual J degree is at least five after paying the controlled links, exceptions and seam incidences in Pass 483 equation (3).

There is a lower threshold variant. Given any independent set Z of at least two sites with J degree at least three, the minimal connecting subtree again has leaves in Z, so sufficient condition 2 applies. Because J is bipartite, one may select at least half of the degree-at-least-three sites of any one component from a single bipartition class. If this class has at least two sites, all of those chosen sites are accessible in one comparison. The two-hub case can always be treated by the actual shortest path and sufficient condition 3.

This is a **coverage theorem for the actual comparison scaffold**, not a numerical upper bound on the number of hubs. It removes the obstacle that the previously separate high-star banks may be joined only through arbitrarily many low-degree skeleton sites. It also allows different connecting trees on the same chosen hubs for independent comparisons, without treating overlapping physical supports as disjoint across those comparisons. The comparison retains the selected high sites, not every original incidence at those sites. No global assertion is made across different rigid bands whose physical links may overlap.

## 5. Exact signed shifts throughout the comparison

Let R be the unique real K-path between any two restored midpoint marks a,b. Its length t is even because all marks are midpoints (either of complete strands or of one-spoke stubs); the actual subdivided tree is bipartite with all such marks in the midpoint class.

For every encountered paired fundamental tree path Q_e let d_e be its even physical length and r_e=|E(R) intersect E(Q_e)|>0. Its added edge gives the exact independent switch

    delta_e = d_e+1-2r_e,

an odd signed integer. The argument of Pass 486, using edge-disjoint cycles and the cactus block chain, shows that the **complete** exterior path menu is

    t + { sum_{e in S} delta_e : S any subset of encountered cycles }.

Pairs whose path meets a cycle only in a vertex cannot use that cycle without returning to the vertex, so no switches are counted there.

The comparison in §2 forces some two independent genuine arm prices p,q at distinct marked sites and some nonzero switch sum Delta with

    p+q+t+Delta = P

for an exact power P. Since the unmodified route t really exists in U+, both p+Delta and q+Delta must be absent from their actual respective arm menus. More generally any actual independent arm changes with total adjustment Delta are forbidden there. If the original F itself has an actual simple middle route of length t+Delta between that marked pair, the forced witness is already impossible. A proof that a sufficiently large J component provides one connecting tree and pairing for which every altered length is covered by actual private routes or ruled out by prices would therefore close that large-component branch. The present theorem supplies the real tree and degree completion for the entire high set; it does not yet supply all replacement routes.

## 6. Arbitrarily long corridors: exact contiguous unit-adjustment menu

The construction has particularly simple arithmetic on a path H=z_0,z_1,...,z_k of k real J edges, endpoints with the two allocated stub pairs. Restore the critical arm of each original connector midpoint w_j between z_{j-1} and z_j, j=1,...,k, and restore the four additional endpoint stub arms. Pair the degree-two skeleton sites consecutively:

    (z_1,z_2), (z_3,z_4), ...,

leaving z_{k-1} unpaired if k-1 is odd. Each paired skeleton segment is a single J strand of physical length two. Its new direct comparison edge and the two real units make a triangle, as do the two stub-tip matches. **There are no long or variable prices attached to the fresh shortcut edges.** Their role is only in the smaller comparison, not in the actual F.

Hence every encountered fundamental cycle has length three; it contributes +1 when a tree path uses only one edge of its original two-edge segment, and -1 when the path uses both. For any two marks with actual tree distance t, let c_+ and c_- count these two types. The complete comparison route menu is the full integer interval

    [t-c_-, t+c_+].

This follows from independent choices of each unit switch. A positive switch can occur only at a marked endpoint of the path (the middle of a matched connector segment, or a stub tip), so c_+<=2 for distinct marks. A long internal portion contributes many independent -1 choices, but they are still artificial shortcuts, not actual shortening paths.

For two original connector midpoints w_i,w_j with 1<=i<j<=k, put d=j-i. The actual path length is t=2d. Let E be the even indices in [2,k-1], precisely the midpoints of all skeleton-paired connector segments. Then

    c_- = |{e in E : i<e<j}|
        = floor((j-1)/2) - floor(i/2),
    c_+ = 1_{i in E} + 1_{j in E}.

In particular the comparison route interval starts between 3t/4 and 3t/4+1 and ends between t and t+2. These exact counts do not depend on the length or complexity of the hanging critical arms. They apply even when every intervening skeleton site has original J degree two. For a tip-to-connector or opposite-tips pair the same edge-intersection formula gives the complete interval, and the same-pair tip alternatives are exactly one and two.

The forced cycle therefore locates an actual missing upper adjustment of one or two, or a selected lower-price hole whose size is at most the number of complete crossed matched segments. If the chosen witness uses two original connector midpoints, its sum lies at the precise distance-adjusted power window supplied above, and never at its center P-t (which would yield a physical power cycle already). This is a quantitative path tool at arbitrary restored-arm prices, without an assumption that a long chain already has cheap alternate physical returns.

The critical gap remains physical: the original E/F graph may provide only even middle paths in a modulus-four band, and a fabricated odd shortcut cannot be used to close it. The exact signed interval is a comparison constraint, not that missing path itself. Prior Pass 486's abstract repeating-menu control also prevents mistaking such local arithmetic alone for an unconditional bound.

## 7. Controls and remaining target

[Controls](Pass-487-controls.js) independently verify the parity pairings on trees of two through six skeleton sites, including the degree-two sites as internal targets, the degree ledger with actual restored arm fixtures, and the complete signed route menu. They check the explicit corridor counts through 80 J edges, actual independent exterior route enumeration through 15 J edges, and the exact leaf Hall criterion and deficiency against matching across random actual tree subgraphs of bipartite graphs. The full arm fixture deliberately contains a dyadic internal cycle; it tests the comparison identities, not the graph-minimality hypothesis. [Receipt](Pass-487-controls.txt).

The substantive new reduction is that **there is no need to find an independent extra third arm at every low spine site in order to compare a whole high-hub component**. Arbitrarily long connections are accessible with only their already retained midpoint arms, and the local repairs can be made with edge-disjoint odd fundamental cycles. The next attack should use the real external-link/third-incidence supply to replace or avoid the exact changed lengths exposed by this full-coverage tree scaffold, or exploit the actual raw-menu gaps at its selected witnesses. No unrestricted size ceiling or Lean closure is claimed.
