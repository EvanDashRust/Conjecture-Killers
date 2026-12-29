# Pass 486 — Odd-cactus completion of genuine marked trees and two-sided price boundaries

29 December 2026 UTC. Continue [Pass 485](Pass-485.md), with Mabel's [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63) unchanged. An independent checkpoint suggested a three-spoke comparison complementary to the previous triangle. The main extension here is to an **arbitrary actual tree of restored marks**: one can pair its leaves over edge-disjoint tree paths and add just one edge per pair, obtaining odd cycles and an exact independent signed path-shift bank at no additional vertex cost. This moves the comparison beyond a single high-degree hub. A finite abstract menu also demonstrates why single-hub price tests alone cannot yield the desired degree ceiling.

## 1. The pointed three-spoke comparison and upward price holes

As in Passes 483–485, use actual full two-ended private critical arms A_i from distinct midpoint sites w_i to the same folded comparison apex v, with one physical incidence at each end. Their complete price menus are denoted by the same symbols. In a selected J star, any two midpoint sites have the actual two-edge middle path via their common distinct hub z. Thus A_i+A_j+2 has no power. The arms retain their original dyadic-free interiors, and U+ has order strictly below the one-defect minimum N.

For any distinguished pair i,j and a third k in such a star, retain all three arms and their three actual unit spokes to z. Add only the edge w_i w_j. Both z and v have degree three; w_i,w_j are full, and w_k is the single bivalent. The comparison adds no vertex, is simple, and stays below N. Its only exterior cycle is a triangle. Any cross-arm cycle visits v once, using two independent arm passages and one simple midpoint-to-midpoint exterior path.

The exact exterior route lengths are {1,2} between i,j and {2,3} between i,k or j,k. The length-two cases are already forbidden in the original U+. Define C_s on the star's arm indices by ij in C_s exactly when A_i+A_j+s contains a power. Minimality gives the pointed law

    ij in C_1  OR  ik in C_3  OR  jk in C_3,                 (1)

for every distinguished pair and third arm. Pass 485's triangle comparison separately states that every triple has an edge of C_1. These are different tests.

A witness a_i+a_j=P-3 for a C_3 edge has a_i+1 absent from A_i and a_j+1 absent from A_j; either successor combined with the true length-two route would close P. Exactly one price is odd. Thus C_3 edges require genuine consecutive-run ends, with an odd end at at least one arm. If that pair is not in C_1, neither chosen price can have a +2 successor either: this would yield a C_1 witness. Such a pair requires **two-point upward holes in both actual arm menus at selected prices**, not simply a large gap at an unspecified scale.

For any fixed i let B be its t nonneighbors in C_1. Either at least t/2 members of B have C_3 with i, or the remaining set H of more than t/2 members forms a clique in both C_1 and C_3. Indeed for j,k in H neither ij nor ik belongs to C_1, so the triangle law forces jk in C_1; applying (1) with distinguished ij and third k, the absence of ik from C_3 forces jk in C_3.

In a dual clique, at most one arm lacks an odd start, and at most one lacks an odd end, because every edge has an odd carrier of each type by the two separate tests. Thus all but at most two have both types of gap (at possibly different prices and exponents). Alternatively the first branch forces the two-point upward obstruction in every one of at least t/2 partners with i.

The gap is inherited inside the actual saturated serial arm, not just in the sum. For a real representation a=u+sum a_r with u=k+1, if a+h is absent then every chosen a_r+h is absent in its own raw menu, by independent substitution. In particular a two-point upward hole implies every chosen raw price has both successors missing. An odd end with odd k (even u) requires an odd selected raw end in at least one constituent. For k=1, simultaneous odd start and odd end of the arm transfer directly to its single raw constituent. No assertion is made that these starts and ends occur in the same run.

## 2. General actual marked-tree completion

The following comparison does not require critical arms or a unit-width raw interval. It retains their useful degree and privacy hypotheses.

Let K be a nontrivial actual tree in F. Choose distinct marked sites W in K, each with one private genuine full two-ended arm to the same v outside K. Each retained arm has degree one at its two ends and full internal degrees; its interior is disjoint from K and other arm interiors. Thus this actual tree plus arms is a subgraph of the original successful dyadic-free U+. Require at least three marked sites to make v full. Every leaf of K is marked. Every unmarked vertex of K has degree at least three in K, with the possible exception of one unmarked degree-two site (there are no unmarked leaves). A marked internal site of degree two is already full after retaining its arm.

Select an even set W_0 of tree leaves, equal to all leaves or all but one. Let u be the number of unmatched leaves (zero or one), and r the number of unmarked degree-two sites in K. Require u+r<=1. Assume the paired leaves are in the same bipartition class of the actual tree (or directly require the even path condition below).

### Parity pairing lemma

It is always possible to pair the selected leaves over **edge-disjoint actual tree paths**, without any distance or degree bound. For every edge e of K mark it if the number of selected leaves on either side of its cut is odd. The parity is the same for both sides because the selected set is even. The marked-edge forest has odd-degree vertices exactly at the selected leaves: at an internal vertex the counts over the incident sides sum to the total selected count, which is even, and at a selected leaf the unique edge has an odd selected side. Pair incident marked edges at each internal vertex. This decomposes the forest into edge-disjoint paths whose endpoints are exactly the selected leaves, since a finite tree has no closed trail with distinct edges. Each selected leaf appears once. Conversely in any edge-disjoint matching over these leaves, an edge is used exactly when that cut has odd selected count.

For each pair add one unit edge directly joining its two leaf endpoints. Denote the matched actual tree paths by Q_e and their lengths by d_e. The paths have even length, at least two, under the parity assumption. The added edges are simple and distinct; they are new edges in the comparison, not claimed as original F edges. No new vertex is introduced.

The resulting exterior graph K' is a cactus with pure simple cycle lengths exactly among the d_e+1. To see this, every non-tree edge defines its fundamental cycle with Q_e. These cycles are edge-disjoint, since the Q_e are. Every cycle is a binary sum of fundamental cycles in the ordinary cycle space. A sum of two or more of these edge-disjoint cycles cannot be a simple cycle: it is disconnected or has a vertex of degree at least four. Thus every simple cycle of K' is one of the actual fundamental cycles. Each has odd length at least three, so none is a power of two.

Each matched leaf now has degree three after its arm is restored. Every other site is full except the u+r allowed bivalents. All arm interiors are unchanged, and v has degree at least three. The smaller comparison is therefore licensed by the original one-defect minimum: it contains no more vertices than the actual restored subgraph of U+, which has order below N.

Consequently the required power cycle must use **two distinct private arms**, not just the exterior cactus or an arm's internal cycle. It must use at least one fresh matched edge, since the version with no fresh edges was a subgraph of the successful original U+. This is a general no-raw comparison for a whole marked tree, including high branching, not a new hypothesis that the original graph already contains those artificial edges.

## 3. Exact signed menu on the matching cactus

Fix any two marked sites a,b, and let R be their unique actual K-path, of length t. For every matched tree path Q_e that shares edges with R, put r_e=|E(R) intersect E(Q_e)|. The intersection of two tree paths is itself a contiguous path, so r_e>0 is a single entry-to-exit segment of the corresponding fundamental cycle. There are two alternative simple passages of lengths

    r_e,                  d_e+1-r_e.

Their difference is the signed odd integer

    delta_e = d_e+1-2r_e.                                  (2)

When d_e is even this cannot be zero. Different encountered cycles have edge-disjoint bodies and meet at most at a cactus joint. Their passage choices are independent along the block chain from a to b. Equivalently any cycle with only a one-vertex intersection with R cannot be used on a simple a-b path: it would require returning to that vertex. Thus the **complete** exterior path menu is precisely

    t + { sum_{e in S} delta_e : S subset of encountered cycles }.

This includes negative shifts when a shortcut replaces a long segment, and positive shifts when the complementary arc is longer. It also includes zero sums from cancellation if present. It is not an approximate interval or a physical lifting assertion into the original tree.

Minimality of N and §2 now force some distinct marked pair, real chosen arm prices a_0,b_0, and nonzero signed adjustment Delta from (2), with

    a_0 + b_0 + t + Delta = P                              (3)

for a power P. Delta=0 is excluded by the actual original tree path of length t. Neither a_0+Delta nor b_0+Delta can be present in its respective actual arm menu: such a substitution would use the unchanged real middle path t to obtain P. For Delta positive this gives upper holes, for Delta negative lower holes. All alternative actual independent changes with combined shift Delta are excluded in the same fashion. If all marks belong to the midpoint parity class, t is even; an odd Delta then selects one odd price. It need not supply a unit-sized gap unless Delta is plus or minus one.

More generally, if an actual simple path in F of length t+Delta exists between the two selected sites, avoiding their private hanging interiors, then (3) is already impossible. Different possible pairs need not have their replacement paths simultaneously disjoint: each equality is tested on a single simple cycle. Therefore a powerful **physical sufficient test** for excluding a chosen scaffold is to find an edge-disjoint pairing whose nonzero adjusted lengths for every marked pair are either all actually realizable on independent real middle paths or excluded by the genuine arm menus. With the degree ledger of §2 this would contradict N. This is an exact finite target for the large-core linkage problem; it does not assume the needed paths exist.

A one-path scaffold already has useful exact content. If its even-length terminal leaf pair is matched by the added unit edge and all its internal degree-two sites except at most one are restored marks, then between any two marks separated by distance t the alternative exterior passage is d+1-t, where d is the complete path length. No basis of vague near-powers is involved. More generally the parity-edge identity identifies precisely which real tree edges participate in the matching comparisons, independent of the local choices of path decomposition. When the number of leaves is odd and no other defect is left, every possible single excluded leaf is a separate licensed comparison; changing the excluded leaf toggles the parity ledger on the unique path between the exclusions.

## 4. Sibling specialization, and genuine multi-hub transfers

If matched leaves share their tree neighbor, the new cycles are triangles. For a pair of distinct marks which are not matched to one another, the entire exterior route menu becomes

    {t,t+1,...,t+h},

where h in {0,1,2} is the number of the two marks that are matched leaves. Indeed the only nontrivial alternative is the extra unit detour at a matched endpoint; another triangle on the tree path cannot be used without repeating its hub. For a matched sibling pair, the route menu is {1,2}. All signs and lengths agree with (2).

If all sibling matches are chosen to lack C_1 (their actual two-step route excludes C_2), then none of the same-pair shortcuts can supply a dyadic. Hence any forced witness must involve distinct matched groups or an internal restored mark, with a positive shift one or two from its actual tree distance. For a shift one witness at even t, at least one odd price must have its immediate successor missing, and both price successors are absent. For shift two, both +2 successors are absent and the two selected prices cannot both have immediate successors. If its shift-one ticket is also absent, both chosen prices lack both successors.

An example requiring no nonlocal tree assumptions is **two adjacent actual J hubs** z,z'. Take their actual intervening length-two strand, but omit its midpoint arm. Choose two further critical arms incident at each hub, with all four midpoint supports private and different from the connecting strand. Retain one actual spoke to each of the chosen midpoint leaves and the actual connecting path. Add the two sibling edges separately. This is exactly §2 with the connecting midpoint as the sole unmarked bivalent, four restored marked leaves and no unmatched leaf. If neither selected same-hub pair belongs to C_1, a forced dyadic must use a cross-hub pair of arms. Their actual middle path has length four. The fresh length choices are 4,5,6. The true four is excluded; thus one of the four cross-hub pairs offers a power with +5 or +6.

This supplies an exact new upper-hole condition across distinct high hubs, not a fictitious shortcut across their marker poles. In particular a +5 witness has both immediate successors missing, and a +6 witness has both two-step successors missing; no common exponent from prior negative tickets is required.

For **two J hubs at distance two through a shared true skeleton site**, retain both connector midpoint arms. The shared skeleton site is the only unmarked bivalent. Select and pair two extra critical leaves on each far hub as above. The connector marks' true mutual distance is two; with no paired endpoint they offer no altered length. The extra-leaf to near-connector/far-connector actual distances are respectively two and four, with a single possible +1 shift. The cross-star true distance is six, with possible +1/+2 shifts. If the two same-hub pairs lack C_1, one of these genuine upper-boundary tests must succeed. With three or more distinct J hubs attached to a common site, restore their connector midpoint arms and pair two additional leaves per hub; the central site now has full degree and there is no unmarked bivalent.

More generally take any actual tree in J, subdivide each tree edge by its actual midpoint, and retain the private critical arms of these connector midpoints. Add enough additional one-spoke marked leaves at skeleton sites of tree degree one or two to make the skeleton sites full, aside from the allowed one defect. Choose the additional strands privately (one occurrence per actual midpoint, no reused hanging interior). This is an actual marked tree with all marks in the midpoint parity class. The general cactus matching can pair nonsibling leaves if desired, so the local availability of a non-C_1 sibling pair is not required for the general theorem.

Care is needed in using the sufficient test in §3: actual routes confined to a modulus-four internal band between midpoint marks may have only even lengths. It would be wrong to assume a +1 route there. The odd shifts point to the need for real non-band connectors or actual arm-price variation, rather than allowing the artificial matching edges to be counted as physical evidence.

## 5. An exact abstract obstruction to single-star arithmetic alone

The additional comparison tests are real necessary conditions on critical arms. They do **not** by themselves bound the number of critical arms at a single hub if the menus are treated as arbitrary finite sets. For example use the same abstract menu at every spoke, with

    A = {13,14,18,20,32,33,43}.

This is a numerical control, not a claimed realized ordinary graph body. It lacks P-1, supplies P-2 (14), P-3 (13), and positive tickets of shifts 0,1,2 (32,33,18, respectively). These are the single-raw saturated-arm shift requirements. A+A+2 contains no power, whereas A+A+s contains a power for each s=0,1,3,4. For example 14+18=32, 13+18+1=32, 18+43+3=64, 14+14+4=32. Therefore both pointed and triangle comparisons hold with a complete C_1; all same-hub two-step routes are excluded; the odd-cactus sibling tests on an isolated star are compatible. The selected negative-two exponent can be shared by all spokes there, consistently with Pass 484 because the true midpoint path in an isolated star is two, not four.

It also satisfies the full fixed-pair wrapper-chain arithmetic of Pass 485 for **all m>=1 and all b in [0,m-1]**, not just small reserves. Let T={1} union A. The required expression is A+A + mT + b, where mT is the independent m-fold sumset. For m<=31 an exact finite check covers all 496 cases. For m>=32 reserve 12 copies of T, using 13 or14 in each; their sum is every integer in [156,168]. In the remaining m-12 copies use 1 or13, giving step-twelve shifts from m-12 to 13(m-12). These combine into the full integer interval [m+144,13m+12]. With distinguished pair prices 13 and13 and join cost b, the full interval is

    [m+170+b, 13m+38+b].

Its upper endpoint is at least twice its lower endpoint minus one, since 11m>=301+b for m>=32 and b<=m-1. Such an interval contains a power of two. Thus every chain test is passed. If an all-direct choice is forbidden in a particular case, its power witness necessarily uses actual non-direct choices, exactly as the abstract numerical theorem requires.

This control explains why iterating the same hub-only price constraints may not be productive. It makes no statement about the realizability of A as a single actual raw body of a minimal counterexample. Further, A+A+4 contains a power, so repeating that same menu on different spokes connected by a true length-four route would fail immediately. This is precisely why **actual inter-hub geometry and raw-body realization**, rather than more copies of the same price constraints, should drive the next attack.

## Status and controls

The new odd-cactus theorem gives a degree-accounted whole-tree comparison at arbitrary prices without requiring each leaf to have a sibling. Its exact signed shift bank is built from physical edge-disjoint tree paths, and the multi-hub cases supply upper as well as lower price restrictions. The unresolved step is forcing a useful full-restoration tree and finding enough **real** connector prices for its artificial shifted routes, or excluding the abstract surviving menus inside growing actual raw atoms. None of this claims an unrestricted vertex ceiling or a Lean closure.

[Controls](Pass-486-controls.js) independently enumerate the actual exterior path menus of 1,446 triangle fixtures and 1,754 general odd-cactus matchings, check the parity-edge identity, and verify complete comparison cycles/degrees on nine full graph fixtures. The arm fixture intentionally has forbidden internal cycles; these finite checks establish comparison identities, not the hypotheses about the minimum. The script also exhausts small pointed compatibility states and the abstract menu's finite chain prefix. [Receipt](Pass-486-controls.txt).
