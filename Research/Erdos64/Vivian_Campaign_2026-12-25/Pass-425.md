# Pass 425 — Long local return tails and fresh high-target cores behind the heavy windows

29 December 2026 UTC. Written extension of [Pass 424](Pass-424.md) and Mabel's [heavy windows](https://github.com/EvanDashRust/Conjecture-Killers/blob/253e7bcab1278269d8638950379f42b7cc7c1d2e/Research/Erdos64/work/astra63/heavy_windows.md). Her connected six-port selection and our larger laminar-window cut leave an obstruction in long prefixes meeting a common deleted label. We cannot yet supply the required uniformly cheap signed access at every such prefix. We give instead (i) a global quadratic tail bound for the actual local ears supplying those prefixes, independent of the number of windows, and (ii) a many-rim descent for the genuine remaining long resources. They force new separate persistent high-degree cores and star banks, **in the graph off the old rim and off the shared labels**. No unrestricted ceiling results.

## 1. A length tail for private local ears on disjoint ladders

Use a simple logical cycle C, a family of disjoint ordered ladder windows on it as in Pass 424, and pairwise vertex-disjoint local ears outside C, each between two rail sites of its own window. In the applications one selected ear belongs to each of a family of well-spaced sources, its two endpoints being within a fixed longitudinal distance (say five) of that source. Allow same-rail and opposite-rail endpoints. Require that each opposite-rail ear can be enclosed in its own strip of the two rails with a direct available rung on each side and that these strips are disjoint. The heavy-window sources spaced by 32, away from both ends, easily permit such strips (radius seven on the coordinates when both ends are within five of the source). Chosen ear interiors avoid all rim sites, therefore all direct rungs as edges. This is not a disjointness hypothesis on *all* input distant paths. We apply it only after the common separator and selection of different components.

Write M for the maximum opened logical circumference, L=ceil(log2(2M)), and `d_i` for an ear's number of logical edges. Every d_i<=M, by closing the ear with an arc of the original simple C. Let N(D) count d_i>=D. Then

    N(D) = O(M² L² / D²),     1<=D<=M.                        (1)

In particular given k ears altogether,

    sum_i d_i = O(M L sqrt(k)).                              (2)

This is weaker than a linear aggregate length bound when k is linear, but removes the dependence on the number of windows or on the logical diameter of every off-rim component.

**Same-rail ears.** Their associated intervals on the same rails are disjoint, by the spacing. Replace all such intervals simultaneously in C by their own local ears. The result is an actual simple cycle: the old intervals are disjoint and every ear has its own interior disjoint from C and the other ears. Thus the total logical lengths of these ears are at most M, and their D-tail has at most M/D members.

**Opposite-rail ears.** Restrict to the D-tail. At each record choose one left rung and one right rung strictly outside the two contacts, defining a small four-port strip. Each has a cap pairing of two disjoint paths; indeed it has three realizations of that pairing:

* use both original extreme direct rungs;
* use the actual long ear with both left rail segments as the left cap, and the old right rung as the right cap;
* use the old left rung and the long ear with both right rail segments as the right cap.

The ear and the other cap are disjoint since both ear contacts lie strictly inside the strip. Both long-cap versions have the same four-port matching as the two extreme rungs. Nothing about full menu prices is needed for this topology. It also handles opposite-rail ears whose longitudinal endpoints have no rung between them.

Maximize the number of strips whose cap matching is used while keeping one actual simple circuit, demanding that every chosen strip use its ear in one cap. The empty choice works. At most M/D strips are chosen, since their entire long ear interiors are used in the resulting cycle. If the enclosing direct rungs have true maxima >J, each selected strip also pays at least one heavy rung, so at most A=O(M/J+L²) can be selected by the circuit price bound.

The maximal-cap argument of [Pass 424](Pass-424.md) works literally: every unselected strip's cap would split the current cycle; two alternating unselected names would split and rejoin into one circuit with both their actual ears inserted in their caps. Thus the remaining word is noncrossing. Its intervals form a laminar forest. Each leaf can shortcut its whole interval by choosing the long-ear version of its outer cap. These are vertex-disjoint shortcuts on the current circuit, hence the number f of leaves is at most M/D. Alternatively use the actual heavy outer rungs for all leaves; when the rungs satisfy the J input this also bounds f<=A.

Discard the branch nodes (at most f) and merge the remaining unary chains (at most 2f) as in Pass 424. Their extended rails remain disjoint. In each chain the retained actual long ears become ordered opposite-rail connectors, with the two endpoints in matching order. A simple logical path can snake through **all** of these ears in succession, switching rails at each ear and following the intervening rail in the same longitudinal direction. This is an open path, not a proposed cycle through a whole ladder. Its interiors are private and all the used rail segments disjoint. Each completed ear contributes at least D edges. The arbitrary logical path bound O(ML²) in [path price control](https://github.com/EvanDashRust/Conjecture-Killers/blob/253e7bcab1278269d8638950379f42b7cc7c1d2e/Research/Erdos64/work/astra63/path_price_cut.md) implies at most O(ML²/D) ears per chain. Therefore the opposite-rail count, including selected and branch strips, is

    O(M/D + (M/D)(ML²/D)) = O(M²L²/D²).

If the extreme rungs are all heavy, between two successive ears in any merged chain we may also switch at the right extreme rung of the earlier strip before entering the next ear. Its tips are strictly beyond that ear's tips and before the next strip on both rails. This costs at most one additional heavy rung per gap and the path remains simple, since after each switch all future tips are farther along both rails. Every chain containing t ears can therefore be traversed with at least t-1 designated heavy slots. By the arbitrary-path price bound this yields the refined estimate

    N_opposite(D) = O(min(A,M/D) [1+min(A_path,ML²/D)]),
    A=O(M/J+L²),  A_path=O(L²(1+M/J)).                       (3)

The same-rail count M/D is separate and sufficient. We do not need to assert a heavy slot is traversed on every same-rail detour.

Finally integrate N(x)<=min(k,C M² L²/x²); equivalently sum over the integer length layers. Splitting at ML sqrt(C/k) gives (2), with constant enlargement for rounding or a splitting point beyond M. In a family of k>=M/L^b records all but o(k) now have lengths at most sqrt(M) L^(b+3), and over any one window no additional total-length hypothesis is imposed. Formula (1) is a tail bound for the selected **ear**, so either prefix on that ear to an internal joint is bounded by its length.

For comparison the old simple bound obtained by separately traversing every window's ears could cost O(p ML²), with p up to M/B for B=M^{o(1)}. The quadratic estimate is a substantial improvement for many windows but does not imply polylogarithmic prefix length. It is essential that the strips are disjoint and that the contacts are local in longitudinal coordinate; a single off-rim giant component meeting many windows is treated separately by cutting it first.

## 2. From the long-return separator to a family of local ears

Use the actual heavy-window setting of Pass 424, with the larger nested ladders on C and its common separator Z of size O(M L^(3/2)/B^5), containing both marker ends. Here B=ceil(2^((log2 L)^1000)) and J=B^10. Choose sources whose integer coordinates in each window are at least 32 apart and at least 32 from both ends. A source is one supporting a distant path to another rim site, which must hit Z. For each selected source x outside Z, choose such a path and stop at the first Z site. If it joins Z directly it provides a weak arm of signed cost at most one, so no long-prefix obstruction. Otherwise let E be its entered connected component of G-(V(C) union Z), and T_E its C-Z contacts.

Every contact of E on C-Z belongs to that same window and is within coordinate distance five of x. Otherwise a genuine simple path within E and out to the other contact, with rim-free interior, would contradict the all-length separator (using the destination test at coordinate displacement >5; this is licensed by even-word, and the same spaced-source random separator excludes radius-five neighborhoods). Thus for these spaced sources the E components are different and their local contact supports are disjoint. Contacts to C in Z are not counted as T_E; those sites are labels and not part of the local rails being restored.

Follow the [restoration argument of Mabel's large ladder](https://github.com/EvanDashRust/Conjecture-Killers/blob/253e7bcab1278269d8638950379f42b7cc7c1d2e/Research/Erdos64/work/astra63/ladder_closure.md#restoring-short-signed-arms-even-in-very-large-components) in each E. On E plus its contacts keep all E incidences there and take the return core on T_E. Either a site z of this core has a direct Z arm, or some component dropped at a single joint z has a neighbor in Z. Its exterior contacts other than z are Z labels, at least two distinct ones by the restored 3-connectivity. Fold these label ends, restoring the actual complete slots. A duplicate direct connection or a new cycle through the folded site provides a true power opening between original distinct labels. Such openings from different E are private off labels and therefore at most O(|Z|L), by the fixed-power count and polynomial price/path-size caps. Equal labels would already close an old simple cycle. All successful folded bodies yield the weak arm at z by the ordinary smaller-body chain argument, including the possible pruned leaf lead. Its actual chosen label may vary with price.

If z is at a rail contact we have an arm at the rail already. Otherwise take a real simple ear in the return core between consecutive T_E contacts, through z with interior in E. Such an ear exists by the definition of the return core, splitting the pertinent terminal-to-terminal path at its consecutive rail contacts around z. Select the shorter prefix of its two ends if desired. The prefix may be long; the ordinary W interval at z, when added to actual chosen slot offers on the prefix, has signed cost at most the prefix's number of logical steps plus one. Different E contributions have disjoint interiors. By the source spacing choose strips with one spare rung on each side for the opposite-rail ears; their full local coordinate extent is bounded independently of M. The ear bank satisfies Section 1. Thus among Omega(M/L^b) such long resources, more than sqrt(M) L^(b+3) logical steps is a negligible prefix exception. This does not pay for the middle range between subpolynomial and sqrt(M). We address that middle range differently below.

## 3. Long ears force local high-target persistence, already off C and Z

This section uses the many-rim version of the original-core comparison explicitly stated in [weighted marks, application to high degree](https://github.com/EvanDashRust/Conjecture-Killers/blob/253e7bcab1278269d8638950379f42b7cc7c1d2e/Research/Erdos64/work/astra63/weighted_marks.md#application-to-high-logical-degree), as a written dependency. We restrict to the opening attaining maximum logical circumference M (the scope of that initialization). All comparisons use the global M, not the size of each local E. Fix any logical degree threshold Delta>=3 and fixed b>0. Suppose k>=c M/L^b selected resource ears from Section 2 have logical lengths d_i>=K, where

    K / L^(b+8194) -> infinity.

The bound K may be chosen to be a sufficiently large fixed power of L. Mabel's short-distant-witness cutoff 2^((log2 L)^10) is larger still, but that cutoff concerns distant paths, not these local ears. No lower bound on every prefix follows from it; the argument here assumes only the displayed lower bound on d_i for the selected bank.

For each such ear, close it by a genuine local rail passage: the same rail interval for same-side ends, or the two rail prefixes back to a nearby unused direct rung for opposite-side ends. By spacing these closures have disjoint local supports. Each resulting cycle C_i is actual simple, contains its ear, has length >=d_i and <=M, and cycles for different E_i are vertex-disjoint. Let H0=V(C) union Z. Its size is O(M), and the total visits of these cycles to H0 are at most M (all such visits occur in their disjoint rail closures). Every surviving interior of C_i lies in E_i, a component of G-H0.

Let A_i be the open ear path (its vertex set, or its induced real path with the rim ends removed). Let R_i be its original return core in E_i: all sites on simple paths between distinct starts in A_i, including A_i itself. Measure degrees in the induced R_i, **not** total original degree including omitted rim or Z neighbors. For all but o(M/L^b) of the chosen ears the following holds:

> After deletion of **any** at most floor(d_i/L^8194) sites of R_i, the surviving return core on its remaining A_i starts still has a site of logical degree >Delta.

Suppose otherwise. For Omega(M/L^b) bad ears choose the violating cuts S_i. Keep just their C_i cycles. Write m for the sum of their real logical lengths, so m>=sum_i d_i>=Omega(M K/L^b). Form H=H0 union all S_i, original logical sites only. The total cut cost is <=sum_i d_i/L^8194<=m/L^8194. At most one visit per cut site occurs on these disjoint cycles. Thus

    |H| + total visits to H = O(M + m/L^8194)
                             = o(m/L^8192).

Every starting cycle has length >=K>=L^4096. Removing H removes precisely the rim, Z, and the chosen cuts. Every path in the surviving return core on the union of remaining cycle sites stays in its own E_i, since different E_i are distinct components of G-H0. Within E_i the starts are just the ear interiors A_i minus S_i, so the return core is contained in R_i-S_i and agrees with the one tested there. To see that restricting first to R_i loses nothing, every path after a further deletion is also an old A_i-return, hence lies entirely in R_i. By the selected cuts their maximum degree in the surviving core is <=Delta. This is precisely the forbidden many-rim initialization. Contradiction.

Notice what has been excluded: a long local prefix bank consisting mostly of degree-bounded resources after the small shared-label cut, even if its lengths are too great for the signed-arm argument. Even more generally it cannot consist mostly of resources whose **ear-return cores** can be cleaned of high sites by the indicated small local deletion. The expensive long paths cannot all hide in simple long components with only a few high labels on their boundary. The forced high sites are internal to separate rim-free, label-free components. This does not assert that each resource degree is bounded, nor that the arbitrary input cycle outside the maximum-opening setting meets the same initializer without proof.

## 4. An actual path of high centers in almost every remaining long resource

Apply [Pass 400's one-base return cut](Pass-400.md#1-monotone-ear-stitching-quadratic-rather-than-cubic-dependence) to each R_i with the base A_i (the old ear interior is a single simple path) and target set T_i of sites whose degree in R_i exceeds Delta. If every simple path there contains at most t such sites, the cut bound is t+2 min(t³,4t²)<=9t² for t>=1. The post-cut surviving return core would miss T_i, and every retained site's degree is at most its original degree in R_i, so it would have max degree <=Delta.

For any ear of the persistent family from Section 3, set

    t_i=floor(sqrt(d_i/(10 L^8194))).

This tends to infinity at the chosen scales. The one-base deletion cost is at most floor(d_i/L^8194). Therefore such a cut is forbidden. Accordingly there is a genuine simple path entirely in R_i and outside C union Z visiting at least t_i+1 distinct sites of degree >Delta in R_i, that is

    Omega(sqrt(d_i) / L^4097)

high targets on that one path. Different resources give entirely disjoint such paths. This is a new localized supply, not a count of high boundary labels repeated many times.

Moreover the actual logical comparison makes each R_i 2-degenerate. Orient edges with outdegree at most two. For h_i marked high centers on the selected path, their induced edge number is <=2 h_i, so only <=8 h_i/Delta have more than Delta/2 high-center neighbors. Each remaining center has enough incoming incidences from noncenters to make k0=floor((Delta-2)/4) private leaf requests. Every leaf can be an incoming candidate of at most two centers; Hall's theorem gives pairwise disjoint k0-leaf stars, exactly as Pass 400. For fixed Delta>=42 a fixed positive fraction of the high centers are retained. The stars and the path are all actual logical supports in E_i, and the separate E_i give genuinely disjoint banks. Whether the assigned leaves lie on or off that path remains a separate routing issue.

## 5. What the reduction gives and what it does not

Combining Pass 424 and Sections 1--4, a hypothetical dense expensive ladder bank which survives the short access theorem and full physical folding can only escape through a family of private local long resources. Their aggregate ear length is now bounded by O(ML sqrt(k)), and their long tail cannot be explained by bounded-degree components or by just the few common labels in Z. Each persistent long component has its own internally high-degree return core robust under deletion at order d_i/L^8194, and contains a simple path with Omega(sqrt(d_i)/L^4097) private high targets, plus private stars there.

The new local banks are a possible descent target for Mabel's latest three-spoke reassembly and expensive-slot price techniques. They are not already direct nested rungs on a longest cycle. A high site may still have branches to Z, and neither signed arm cost nor simultaneous routing of stars through another return follows from the degree count alone. We have not closed the long-prefix alternative, and no absolute M or vertex ceiling is asserted.

[Pass425Control.js](Pass425Control.js) and [receipt](Pass425Control.json) exercise the real local cap topology, local cycle closures, ordered long-ear/heavy-rung snakes and the numerical tail integration. The many-rim persistence applies its existing written comparison, not a new independently certified Lean theorem. No arbitrary repository code executed.
