# Pass 296 — A uniform gap below edge saturation from marker criticality

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** Mabel's actual-minimum strengthening of the incidence quotients closes the exact saturated strip and bounds the physical group sizes without needing the priced return of Pass 295. Here we prove a further finite structural consequence: in the second quotient, the number of high vertices and the size of a feedback vertex set are O(edge deficit). The weighted version also bounds all active contracted groups by O(deficit). Combining with Mabel's finite forest estimate excludes **every sufficiently large near-saturated second quotient**, not only the exactly saturated one. All constants are finite at fixed real-slot mean. This is a restriction on the shape of a possible large rigid torso, not a universal upper order bound.

## 1. The new actual-minimum license

Use [Mabel's weighted second quotient](https://github.com/EvanDashRust/Conjecture-Killers/blob/378cd241a4243f41d98b0cb676c89acd430789a8/Research/Erdos64/work/astra63/weighted_second_quotient.md) in the actual one-defect minimum H, with edge count minimized second, and any of its true opened rigid nodes. This stronger result is not automatically applicable to auxiliary folded bodies. Both terminal contacts are actual, and the entire original exterior is restored when making a proper-subgraph comparison. Reassembly along a suppressed branch preserves order, edges and physical terminal menus; cycles crossing the exterior use real terminal routes. Hence a proper retained part that preserves the two marker degree requirements and all other full degrees contradicts the minimum order or minimum edge count.

Write J for the simple nontrivial second quotient, n=|V(J)|, m=|E(J)|, and

    delta = 2n-3-m >= 0.

There are exactly two bivalent marker sites; all other degrees are at least three. No nonempty subgraph has minimum degree at least two with at most one bivalent (property P). The marker-preserving rule says no proper subgraph retaining both markers at degree >=2 and all other retained sites at degree >=3 exists. In particular high vertices (degree >=4) are independent. These rules concern degrees; they are not claims about quotient-cycle lengths.

Mabel's stronger geometry says each nonpositive component and each doubled-tree component is a star in this actual-minimum setting. Each J group has size at most three times its J degree and a<=12n, where a counts original logical anchors. A nontrivial marker group is an actual three-anchor triangle. These price-free bounds strengthen the conditional fixed-h contraction bound of [Pass 295](Pass-295.md) on this true-node class. Mabel also proves all maximal triangle clusters are fans with singleton rim sites in the long case; the new window test closes mixed fans at fixed real-slot circuit mean. Thus the saturated branch that Pass 295 restricted to a large hub is fully bounded at fixed constants under this stronger minimum license. The next unresolved branch is the nonsaturated cyclic part. We now narrow it further.

## 2. An exact low-component identity

Let Y be the high set, c=|Y|, and let L=J-Y be the induced low graph on n-c sites. Its components have number q and total cycle rank r=|E(L)|-(n-c)+q, using zero rank for a tree. Let p<=2 be the number of those components containing a marker. All low sites are cubic in J except the two markers, so their degree sum in J is 3(n-c)-2. All high-high edges are absent. Consequently

    m = 3(n-c)-2-|E(L)|,
    delta = r+2c-q-1.                                   (1)

This is valid for arbitrary low-component sizes, including cyclic ones. We will bound q relative to c by stronger means than simply applying degeneracy to an incidence graph.

### Essential high sites

For each component U of L containing no marker, remove all of U while keeping the rest of J. All remaining low sites have unchanged degree, because different low components are anticomplete. If all retained high sites kept degree >=3, this would be a forbidden marker-preserving proper subgraph. Therefore there exists a high site y with

    number of edges from y to U >= d_J(y)-2.

Assign U to any one such y. If y receives two assigned components, its total original degree must be four, and both components receive exactly two of its edges; this exhausts all its incidences. Indeed for degree d>=4, two disjoint assigned incidences each demand at least d-2, possible only for d=4. It cannot receive three assignments.

Let c0,c1,c2 count high sites receiving zero, one, two assignments respectively. We have

    q=p+c1+2c2,    c=c0+c1+c2,

and (1) becomes the exact identity

    delta = r+2c0+c1-p-1.                              (2)

The double-assigned high sites do not appear directly in (2). They are the remaining object to pay for.

## 3. Charging the double assignments to the other high sites

For each double-assigned high y, form the connected bundle B_y consisting of y and its two assigned low components. These bundles are disjoint. No edge can join two different bundles: high sites are independent, the low components are anticomplete to one another, and a double-assigned high has all its incidences exhausted by its own two components.

Thus every boundary edge of a bundle goes to the set Z of the other high sites, of cardinality z=c0+c1. Retaining a bundle and all its boundary incidences makes every vertex in the bundle full; its low components contain no markers. The following elementary peeling argument gives

    c2 <= 2z.                                           (3)

Keep any surviving collection of bundles and the labels of Z they meet, with every edge internal to a bundle or joining it to a label. If every used label had degree at least three in that retained graph, all its sites would be full, contrary to P. Hence there is a used label of degree one or two (a zero-degree label can be ignored). Delete that label together with the at most two incident bundles. Every other surviving bundle still has all its boundary incidences, so the argument repeats. A bundle with no labels would itself be full and is impossible. All initial bundles can thus be charged to at most two per label. This does not require the low components themselves to be trees, or any bound on the degree of a label.

Combining (2),(3) gives

    c <= 3(c0+c1) <= 3(delta+p+1-r),
    c+r <= 3delta+9-2r <= 3delta+9.                    (4)

A feedback vertex set of J can be obtained by deleting the high set Y and at most r low vertices: in each low component take a spanning tree and delete one endpoint of each non-tree edge. Therefore, with f the minimum feedback vertex set order,

    f <= c+r <= 3delta+9.                              (5)

The argument also handles c=0, where all low vertices comprise the whole connected J and (1) still holds. The constants are intentionally conservative. No numerical order threshold or cycle-length assertion appears in (1)–(5); they are purely finite degree and marker-criticality deductions.

In particular a near-saturated quotient cannot have an independently large cyclic core or a large high set. It must be close to a forest after deletion of a number of sites bounded by its precise edge deficit.

## 4. All active groups obey a comparable estimate

There is a useful refinement using the **weighted** second quotient of Mabel, not merely high degree. Each real single edge has incidence weight one at a central Q site and two if it arrives at a low doubled leaf. At a non-marker J site define W_v as the sum of its external incidence weights. A nonterminal is active if it is high in J or has a doubled edge in its group. Thus its weighted total is at least four. An inactive nonterminal is cubic and is a single literal original anchor. Set A to be the active sites together with both markers, and write a_A=|A|. Every site outside A is therefore passive, cubic, and has no weight-two incidence.

We use two distinct weighted rules from the principal proof:

* A selected subgraph with all weighted degrees >=2 and at most one exactly two is forbidden (in particular if all are >=3).
* In a proper selection preserving the two actual marker groups, all nonterminal weighted degrees >=3 and the two marker requirements (>=2, or >=1 for a nontrivial marker group with its terminal doubled leaf retained) are forbidden.

The principal active-edge rule says that each edge between nonmarker active sites is the exceptional weight-two incidence of at least one endpoint, which must be a cubic triangle group with W=4 and only that one weight-two incidence. Choose an orientation from one such end. Each site has outdegree at most one. Edges involving the markers need not satisfy this orientation test here; there are at most four of them.

Let L'=J-A, now with q passive components and cycle rank r'. As the passive sites all have exactly degree three in the original J, counting their original incidences and allowing e_A edges inside A gives

    delta = r'+2a_A-q-3-e_A.                           (6)

Remove one passive component U. All other passive sites are unchanged. The weighted marker-preserving rule forces at least one active or marker label y to lose sufficient weight that it drops below its required weighted degree. Assign U to one such label. At a nonmarker active site with W_y>=4 this means a loss of at least W_y-2, so it has zero, one, or two assignments, and two again means W_y=4 and all incidences exhausted. Define b0,b1,b2 to count these nonmarker labels. Assignments to marker labels total p'<=4, since each of the two marker groups has only two external edges. Then

    a_A=b0+b1+b2+2,     q=b1+2b2+p',
    delta=r'+2b0+b1+1-p'-e_A.                          (7)

Let X be the set of singly assigned nonmarker active sites that have an outgoing oriented edge to a nonmarker active site. Such a site has spent at least W_y-2 weight on its assigned passive component, leaving at most two weight for every other incidence. Its outgoing exceptional edge spends exactly that two. Thus it has **no other active edge and no links to other passive components**. In particular it cannot receive another active edge. All nonmarker active edges have sources among the b0 unassigned sites or X. As the outdegree is at most one, and there are at most four marker edges,

    e_A <= b0+|X|+4.

Put z'=b0+b1-|X|. Equation (7) then implies

    z'+r' <= delta+7.                                  (8)

It remains to pay for the X sites and the double-assigned active sites.

For every double-assigned active site make a bundle of it and its two assigned passive components. For every x in X make a bundle of x and its one assigned passive component. These bundles are disjoint. Every double-assigned site has all incidences to its own components; every x has just its own component and its one outgoing active edge. That outgoing edge cannot reach another X site because the latter has no incoming active edge; nor can it reach a double-assigned site. Different passive components are anticomplete. Hence no edges join distinct bundles, and all their external incidences go to the z'+2 remaining active and marker labels.

With all its boundary incidences included, each bundle has weighted degree at least three everywhere. The same peeling proof as §3 applies with weighted degrees at the labels. A used label has some positive weight and must have weight at most two in at least one label of any nonempty selection, or weighted P is contradicted. Because every incidence weight is at least one, it meets at most two bundles. Thus

    |X|+b2 <= 2(z'+2),
    a_A = z'+|X|+b2+2 <= 3z'+6,
    a_A+3r' <= 3delta+27.                              (9)

This is stronger than just saying high vertices are exceptional. It shows that all expanded or high nonmarker groups of a near-saturated second quotient, together with the passive cyclic rank, can be paid for directly from its edge deficit. At least n-3delta-27 of the quotient sites are single original cubic anchors. It does not claim their incident slots are bare. Marker edges are paid explicitly by the constant four in (8); no orientation hypothesis is silently imposed on the ordinary marker singleton.

## 5. A definite positive density gap at fixed mean price

Mabel's [finite forest estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/378cd241a4243f41d98b0cb676c89acd430789a8/Research/Erdos64/work/astra63/low_forest_cost.md) states, with the same actual-minimum weighted star and physical clipping hypotheses, that if

    sum_e p_e <= A0 a

where p_e is the maximum real slot price in the original opened torso, then

    n <= C(A0)(f+2).

Its constant C(A0) is given by finite counts and a finite consecutive-window test; it does not require an individually bounded slot price. Apply (5):

    n <= C(A0)(3delta+11).                              (10)

Therefore

    delta >= n/[3C(A0)]-11/3,
    m <= (2-1/[3C(A0)]) n+2/3.                        (11)

The additive constants merely cover the small graphs. This is a **uniform positive gap below the simple degeneracy saturation count** for sufficiently large actual-minimum quotients at fixed mean cost. It excludes any growing sequence with delta=o(n) at that fixed mean. The previous saturated-strip closure only covered delta=0 (a special case). Equation (9) additionally bounds active-group density and passive rank quantitatively in any surviving near-saturated candidate, while (11) shows the edge deficit itself must be linear in n.

At fixed ordinary child order h the mean A0 is explicit. With p slots around a simple logical cycle and total K children, Pass 295's raw surplus estimate implies 2K-p<3h², and its total maximum is <=hK+p. As p>=3, this gives a mean circuit bound, for example

    L_h=1+h+h³.

By averaging over uniform even edge sets of the original G (2-connected after deleting the marker edge), sum p_e<=L_h |E(G)|. The first quotient has at most 2c_Q-2 edges, and the induced nonpositive forest has a-c_Q edges. Hence |E(G)|<=2a-2 and A0=2L_h is a valid common upper bound. Fixed true-slot constants give a common mean in the same way from the principal circuit estimate. The numerical value of C(A0) may be very large; we do not infer a practical cutoff or a bound on h.

Equations (10),(11) use the current principal finite forest argument, with its physical menu, clipping, comparison and finite selection dependencies. The component assignment proofs (1)–(9) depend only on the stated degree rules and actual-marker criticality. They require none of the principal asymptotic logical-distance or stationary marked-law bounds. They do not turn the simple quotient into a graph on which physical dyadic cycle lengths can be read without lifting.

## 6. Relation to the upper vise

The new chief restrictions at a true node are now as follows.

* Contraction cannot discard unbounded volume alone: Mabel's star bound gives a<=12n without a priced return in the actual minimum; Pass 295 gives a broader priced bound without that stronger criticality.
* Large triangle clusters, hence the pure saturated branch, are bounded by the new principal finite fan-window estimate. Pass 294 provided an independent pure-strip proof with weaker contraction assumptions.
* This pass handles **all near-saturation** rather than requiring the entire simple quotient to be a triangle strip: its deficit pays for the high and active structure and low cycle rank. The finite forest estimate then rules out sublinear deficit.

The remaining graph can have linearly growing deficit and linearly growing feedback rank, with abundant degree-three sites and small triangle fans. Neither the assignment count nor the preceding path theorems cap that cyclic region. In particular a large almost cubic quotient may have a large edge deficit, so the theorem does not resolve that regime or establish an unconditional ceiling on the minimal counterexample. The next structural target is to combine the linear deficit and the actual physical adjustable/cycle supply, not to repeat the already bounded high-degree fan case.

Latest principal head checked: [378cd24](https://github.com/EvanDashRust/Conjecture-Killers/commit/378cd241a4243f41d98b0cb676c89acd430789a8), especially [weighted second quotient](https://github.com/EvanDashRust/Conjecture-Killers/blob/378cd241a4243f41d98b0cb676c89acd430789a8/Research/Erdos64/work/astra63/weighted_second_quotient.md), [low forest cost](https://github.com/EvanDashRust/Conjecture-Killers/blob/378cd241a4243f41d98b0cb676c89acd430789a8/Research/Erdos64/work/astra63/low_forest_cost.md), and [inside hubs](https://github.com/EvanDashRust/Conjecture-Killers/blob/378cd241a4243f41d98b0cb676c89acd430789a8/Research/Erdos64/work/astra63/inside_hubs.md). Her inside-hub result shows bounded group-internal simple path lengths and enables bounded-cycle projection, not necessarily vertex-disjoint projected cycles. This proof depends on those principal written inputs where explicitly stated; no independent full replay or Lean verification claimed. Clarence remains [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf).

## 7. Finite controls

The independent [control](Pass296Control.js) and [receipt](Pass296Control.log) test 45,966 small marker-critical simple quotients through seven sites, and 257,112 weighted assignments through six sites (up to two nonunit incidences with both marker threshold choices). Of these, 136,392 satisfy the tested weighted P, criticality and active-edge conditions; 131,628 have nonunit incidences. All obeyed the component assignment identities, disjoint-bundle check, peeling bound, feedback bound and weighted active/rank estimate. Eight longer diamond chains, 164 total sites, exercise the nonsaturated block-chain and double-assignment cases; seven had a double assignment with the chosen labeling. The degree controls for the small graphs test proper vertex selections, precisely the deletion type used here; possible additional proper edge selections are not independently classified by these controls. These are abstract combinatorial checks, not dyadic-free counterexample examples, finite-order lower enumeration or a proof of the principal finite forest estimate. No collaborator scripts executed.
