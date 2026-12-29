# Pass 475 — Pay the heavy bridges except for trapped accesses to deleted rim sites

29 December 2026 UTC. Independent extension of Mabel's [high-price return cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/4a86e4abb114b33b02400456ab088bb6e461fcfe/Research/Erdos64/work/astra63/return_price_bridges.md) and [expensive approaches](https://github.com/EvanDashRust/Conjecture-Killers/blob/4a86e4abb114b33b02400456ab088bb6e461fcfe/Research/Erdos64/work/astra63/expensive_approaches.md), using the unrestricted enclosed-path estimates of [Pass 473](Pass-473.md). This pass removes every remaining expensive class-P bridge except those trapped between actual components whose only access to the cut is costly and ends on the deleted part of the reference rim. The endpoint-on-rim exception is essential; it cannot be dropped by applying a longest-cycle replacement through a site already on that cycle. This is a residual structural reduction, not an unconditional price cutoff or logical circumference ceiling.

## 1. Setting

Let G be a genuine rigid opening in an ordinary derivation below the one-defect minimum N, with R_0 its simple 3-connected completion and its marker omitted in G. Assume the opening has an actual exterior return as in [Pass 473](Pass-473.md#1-the-actual-exterior-condition). In particular a proper occurrence qualifies; so does a root on the genuine bivalent minimum's actual block ring. Work in an opening attaining maximum logical circumference M. Write L for a common logarithmic bound on logical and physical prices; L=O(log(2M)) follows from Mabel's new [polynomial physical pricing](https://github.com/EvanDashRust/Conjecture-Killers/blob/4a86e4abb114b33b02400456ab088bb6e461fcfe/Research/Erdos64/work/astra63/polynomial_logical_prices.md).

Keep the H/P classes from [logical heavy order](https://github.com/EvanDashRust/Conjecture-Killers/blob/4a86e4abb114b33b02400456ab088bb6e461fcfe/Research/Erdos64/work/astra63/logical_heavy_order.md#1-two-classes-of-true-slots): H consists of high-ratio slots (p_e>=2R_d d_e for the bounded donor ratio R_d), P consists of other slots of sufficiently large maximum. Every P-slot offers an actual interval of signed excess at least beta p_e with an absolute beta>0. Every remaining slot has maximum bounded by an absolute P_0. H-slot menus have a unit step and satisfy the explicit endpoint-loss hypothesis. All cores and cuts below are in the **logical graph**, but costs and interval excesses count full real physical prices.

Choose a scale J sufficiently large relative to L, and another scale T>=8 with

    T <= c J,                  T L^2=o(M),             (1)

where c>0 is a sufficiently small absolute constant fixed later. Use the capped high-ratio edge score from the expensive-approaches proof,

    g_T(e)=1+1_{e in H} min(p_e,T).

Unlike the packing theorem, choose a **single** actual simple logical circuit C maximizing its score S(C). Every edge score is positive. Donor trimming yields S(C)=O(|C|+T L^2) on any such circuit, with the O(L^2) exceptional H slots clipped at T. Since a longest logical circuit has score at least M, this optimizing C satisfies

    |C|=Omega(M),              S(C)=O(M)                (2)

under (1). The reference circuit need not have length exactly M. We do not use a theorem requiring exact attainment on this modified reference without a separate transfer.

Apply Mabel's return-price bridge cut to this C. Her proof also works in an enclosed root: the two uses of properness there are the O(M L^2) logical path bound and closing a terminal route for the high-ratio donor bound with O(M) extra raw unit charge. Both hold in an enclosed root by Pass 473, using its actual return (zeta<=M+1). The rest uses simple circuits and actual ear geometry. Thus for an absolute C and

    A=1+ML^3/J+L^2

take a cut Z of h=O(A^2) sites, enlarged by the two marker ends. In the return core B on the surviving original C vertices in G-Z, all H maxima are below epsilon J/L (epsilon sufficiently small), and each edge of maximum >=J is a P-bridge lying on C. Enlargement of the cut preserves these properties. The weight estimate on each B cycle also persists. Let b be the number of remaining heavy bridges, and let q be the number of C segments after deleting Z. If C is uncut it is itself a circuit and b=0. Otherwise q<=h+1 and all the surviving C segments are vertex-disjoint simple paths (singletons allowed).

## 2. Heavy-bridge forest in the actual residual graph

Restrict G-Z to the components meeting C-Z. Every omitted component off B has at most one joint in B, by the return-core property. Consequently a bridge of B remains a bridge in this larger graph: entering a hanging component cannot give an alternative passage between distinct B sites. Delete just the b heavy bridges. Contract the resulting components U. The graph of the deleted bridges is a forest, disregarding isolated contracted sites. Every forest edge was a surviving C edge and is used by exactly one of the q C segments. Each C segment therefore projects (after suppressing consecutive repeated sites) to a simple path in the forest, since repetition after traversing an edge would give a closed forest trail with distinct edges. The paths are edge-disjoint and cover the forest edges.

There are at most 2q leaves of the nontrivial forest: each is the end of at least one of those projected paths. The number of degree>=3 nodes is at most the leaf count, and their total degree is O(q), by the degree sum in a forest. Also at most 2q nodes are ends of nontrivial projected paths, and at most q nodes occur as projections of C segments with no forest edge.

Call a degree-two contracted component **eligible** if it is internal on a single projected C segment and contains no vertices of another surviving C segment. All but O(q) of the nonisolated contracted components are eligible. Indeed a degree-two node not internal on one projected path uses its two incident edges as ends of paths. If it is internal on one path, another nontrivial projected path cannot use either of those edges. Any other C segment visiting the node must then project there as a singleton, paying one of the q exceptions. In particular the total forest degree of noneligible nodes is O(q), even when some are high-degree branching nodes.

An eligible U has exactly two edges leading to other contracted components of G-Z. Both its outside neighbors along those two edges exist. Therefore U has an actual incidence to Z in G, by 3-connectivity of R_0: otherwise it would have at most two outside neighbors in R_0, since both omitted marker endpoints are in Z. The complement contains the two marker ends and an outside neighbor of one of the deleted bridges, hence at least three sites. This uses all hanging parts in U, not just the visible block on the rim.

Inside U connect its C portion to an actual neighboring site z in Z, and trim the path to its last C contact and first Z contact. It is an approach with its starting site on the assigned C segment, no other C or Z site internally, and all internal sites in U. Distinct eligible U give mutually private approaches, including distinct starts, except that their endpoint label in Z may repeat. Every actual neighboring label of U in Z is reachable by such an approach, by connectedness and the absence of any other C segment in U. These are true logical paths, and their independent physical realizations use their actual slots.

## 3. Three kinds of eligible components

Classify the eligible components by their **available** approaches, not just by one arbitrarily chosen long path.

* Cheap: there exists an approach of score strictly less than T. Retain any such approach.
* Exterior-expensive: no cheap approach exists, but U has a neighboring label outside the original C. Choose an approach to such a label.
* Trapped: there is no cheap approach, and all its neighboring labels in Z belong to the original C.

The classifications are exhaustive. Every trapped U has at least one approach, all of them have score at least T, and every final label lies in (Zcap V(C)). These are statements about the original available approaches before further cuts. They do not say that each trapped U has a single label.

### Count exterior-expensive components

Open the original C once and partition its sites in order into score-bins of internal score less than T: start at the first ungrouped site, admit those strictly less than T farther in the cumulative score coordinate, and repeat. The number of bins is at most 1+S(C)/T. A large step skipping the price threshold just costs one new start.

Two private approaches of score at least T with starts in the same bin and the same exterior label z not on C would allow replacing the intervening C span by these two approaches via z. Their interiors miss all of C and one another, so the new reference is one genuine simple logical circuit. Score strictly increases (removed less than T, added at least 2T), contradicting the single-circuit maximality. This comparison needs neither a physical price equality nor an assumption about the topology of the rest of the core.

There are at most h possible exterior labels. Therefore

    # exterior-expensive U = O(h(1+M/T)).               (3)

It is crucial that the label in this test is outside **the original C**, not merely outside the surviving C-Z. If z was on C, the proposed replacement could revisit z on the retained complementary arc and split the circuit. The maximality of one circuit would not prohibit that. This is why the trapped case is not disposed of by (3).

## 4. Count cheap components by positive P intervals

If an approach has score less than T, all its H slots have *uncapped* prices <T and their summed maxima are <=T. Otherwise one H slot would already score at least T+1. At those H slots use a fixed actual price at most its maximum. Every P slot has its available positive-excess interval. Each remaining slot has price at most P_0. Since the total logical number of steps is <T, these independent choices on the approach give an actual consecutive interval (a singleton is allowed) whose signed cost, twice lower minus upper, is at most C_a T for an absolute C_a. This is exactly the bounded-score access calculation in Mabel's expensive-approaches proof, and we need no V or W for these arms.

Order the retained cheap starts along each surviving C segment. Pair consecutive ones, using disjoint pairs. If there are k cheap components, at least (k-q)/2 pairs result. The intervening arc of C in each pair contains a heavy P bridge: the two starts lie in different degree-two forest components, and the route of this C segment in the forest is a simple path. The pair supports, including the corresponding C arcs, are disjoint off Z. This holds even if an arc traverses other, unselected forest components: all retained approach interiors avoid every C site.

Let r be the logical length of one intervening arc. Its actual menus contain an interval with signed excess at least

    beta J - C_1 epsilon J - P_0 r.                    (4)

Indeed its P slots supply positive excess (including at least beta J from its heavy bridge). Its H slots all have maxima below epsilon J/L and high ratio, so the [explicit endpoint-loss theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4a86e4abb114b33b02400456ab088bb6e461fcfe/Research/Erdos64/work/astra63/route_trim.md#an-explicit-interval-loss) on their entire raw slot sum produces interval excess at least -O(epsilon J). Their full-hull excess is positive. If the trimmed interval is empty, choose their minima and use the same loss bound: the hull width is then no greater than the endpoint loss, and cost at fixed minimum is bounded below by minus that loss (the high-ratio margin even improves this). Each remaining slot costs at most P_0 as a singleton. The actual unit costs and identifications are already included in the slot prices. This is the path version of the retained-cycle price computation, used only on this arc. It does not assert that a bridge itself belongs to a surviving core circuit.

Choose epsilon in the original return cut small enough that C_1 epsilon<=beta/4 (decreasing it only changes the absolute cut constants), choose delta>0 with P_0 delta<=beta/4, and choose c in (1) so that 2 C_a c<=beta/4. If r<=delta J, adding the two cheap arm intervals to (4) leaves a real label-to-label price interval of excess at least beta J/4. The arm choices are independent of the arc and each other. Its endpoints are actual sites of Z. If they coincide this already gives a forbidden cycle. Otherwise project each such short paired path onto a multigraph on Z, retaining its complete real interval as an edge. Any cycle in this multigraph, allowing a parallel pair or loop, lifts to a genuine simple physical cycle since all projected paths have disjoint open interiors, their C arcs and arm resources are private, and there is no repeated label inside a path. Summing their positive intervals yields an interval of positive excess and hence a dyadic. The projection must be a forest. Thus there are at most h short pairs.

The longer paired arcs, r>delta J, are disjoint on C, so there are at most M/(delta J). We conclude

    k=O(q+h+M/J)=O(h+1+M/J).                           (5)

This projection is independent of the maximizing-score comparison: no book value is assigned to an artificial edge in the final cycle price. All inserted interval lengths are actual simultaneous physical possibilities.

## 5. A fully priced core modulo a single precise residual

Combining the structural forest count, (3), and (5), the total forest degree of all components **other than eligible trapped ones** is at most

    O(h+1+M/J+h(1+M/T)).                               (6)

Indeed the noneligible forest degree bill is O(q); every eligible node has degree two, so the other two classes cost twice their component count. Delete one actual endpoint of every heavy bridge incident with one of these paid components. This costs at most (6) additional logical vertices. By monotonicity the new return core contains no additional heavy edge (everything was already in B), and every remaining heavy edge was an old C bridge connecting two eligible trapped components of the old forest. All surviving cycles retain the old bound O(j+J) on the sum of their actual slot prices.

Take T=floor(cJ) with c small as above, and J=ceil(M^(2/3) L^b) for fixed b>2. For large M and polynomial physical prices, T L^2=o(M), and the total cut size is

    O(h+M/J+h M/J+1)
         = O(M^3 L^6/J^3 + M L^4/J + M^2 L^6/J^2 + L^4)
         = O(M L^(6-3b) + M^(1/3)L^(4-b)
                 + M^(2/3)L^(6-2b) + L^4).            (7)

In particular by choosing b sufficiently large for any fixed requested exponent d, the cut is O(M/L^d). The returned core has all nonbridge prices <J and the only remaining price>=J edges are between trapped old forest components, with their exact boundary/access properties in Section 3.

If there are *no* trapped components (for example every eligible component has a cheap access or a connection to a label outside C), this is a complete no-V/W price cap J=M^(2/3) times a fixed polylogarithmic factor on every surviving core slot. This conditional conclusion uses a near-longest optimizing rim (2), not necessarily an exact M-cycle.

More generally if there are Omega(M) heavy bridges at that scale before the new deletions, there must be Omega(M) trapped eligible components. Their incidence count is a genuine residual geometry, not merely a count of large-price occurrences in a decomposition. Giving one approach to each and pigeonholing among Z intersect C yields a single deleted original-rim site with Omega(M/h) private approaches from **distinct bridge-separated pieces**, all of score at least T. Each such approach has no C vertex internally; its endpoints are its chosen surviving C start and the common deleted C site. Every one has **both** original C side spans of score at least its own score, by comparing the actual ear with each side separately in the score-maximal C. If the approach is itself the single original C edge incident to the label, its corresponding side has equal score and the other side has larger score by (1),(2); no two-edge traversal of that edge is inferred. Also every trapped component has no direct or indirect access to a Z label off the old rim and every approach to the cut has score at least T. These restrictions are stronger than merely noting that a high-degree hub could support many heavy bridges. They reduce the unresolved price obstruction to repeated **old-rim** labels, rather than to arbitrary deleted-site degree.

## 6. Controls and limitations

The [finite controls](Pass-475-controls.js) check the bridge forest and eligibility count, preservation of core bridges after restoration of hanging components, existence of a label incidence and absence of other rim segments at eligible components, positive interval charges and the scale arithmetic. [Receipt](Pass-475-controls.txt). The graph fixtures are synthetic simple 3-connected wheel completions with omitted marks and cuts; they are topological controls, not admissible ordinary physical examples. In particular these tests permit short dyadic cycles and do not test the donor/slot assumptions. The main result is the written dichotomy (6)-(7) under Mabel's earlier price and cut inputs. It neither charges repeated expensive approaches to a deleted **rim** site by the exterior-label argument, nor establishes an unconditional bound on the logical circumference, numerical overall size ceiling, or solution.
