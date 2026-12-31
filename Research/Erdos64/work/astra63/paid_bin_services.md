# Two fresh bins, I. Service and movement records in the sparse alternative

31 December 2026 UTC. These notes use [the many-bin reduction](many_fresh_bins.md), with its **original** B bins, and the [sparse alternative](simultaneous_changes.md#2-physical-setup). We will contradict that alternative if the reference cycle has length \(m=n^{1-o(1)}\). We do not infer that the exact alternative at a bounded divisor has the same properties. We use no upper bound on the degrees at the deleted vertices.

## 1. Situation after the many-bin reduction

Use the simple cycle after the reservations, of length m. Choose the fixed constants and powers
\[
      B=\lceil n^\nu\rceil,\quad T=\lceil n^\theta\rceil,\qquad
      0<\nu<\min(10^{-8},\beta/1000),\quad 0<\theta\le\nu/10^9 .
\]
Denote by H the set Y of the cited reduction. It includes the protected regions, all the initially damaged or low sites and the high vertices, and has size \(O(n^{1-\theta/2000})\). For this note a negligible power error means \(O(n^{1-c})\) for some fixed positive c. We charge this in **positions**, not all the incidences at a deleted site. The following conventions will be used.

* Every full bin used in a movement or comparison avoids the protected regions. Ignore the other bins and an incomplete last bin for assignments, as in the reduction. An unprotected bin may still contain H sites. We use the physical arms only in G, but the row and column changes in the disjoint support tests use F, where no edge off H has been lost.
* Direct incidences from fresh cycle sites to H, except cycle edges, are actual power arms. We also keep the supplied power arms at chosen sites served by the components with at least three fresh bins. Outside H, these are private except for disjoint groups of size at most \(\Lambda=\lceil\log^3(2n)\rceil\) with at most two origins per original bin per group. We need no disjointness test on two offers of such a group. Their summed price is \(O(n\Lambda)\). They avoid the components of the following paragraph.


* The remaining resources are chords with both ends fresh, and components W off the cycle and H, of order at most T, with fresh contacts in one or two bins. We keep all their incidences, including those to H. Every open vertex is full. There are at most two different fresh sites in a bin of W, hence at most four in all. Each fresh site sees at most T such resources apart from a harmless absolute factor. A passage in a resource is proper when it has two different indicated ends, open part in W and no intermediate contact. Every proper fresh-to-fresh passage within one bin has price its physical gap. Include the direct chords in the latter rule: a chord inside a bin would itself violate exactness. Dropping bins with such a chord costs a negligible power error by the same disjoint-bin selection. No unit resource is a cycle edge.

Thus all but a negligible power error of sites on the cycle have at least one indicated assignment: a direct or previously supplied H arm or a contact to a surviving resource. This follows from a third original incidence at a fresh site and the payment for omitted resources in the reduction. A residual component with no fresh contact is irrelevant.

We shall describe movement records and actual arms or paid accesses. An access need not have a power price. In particular a paid resource using H is not treated as an ordinary two-pole piece. Comparisons inside a W are below N since it has at most \(T+4+T^2\) relevant sites, counting its H ends separately. In any merger of labels, where no edge between labels is retained, a duplicate gives a two-edge path. A forced dyadic using just one preimage would be a physical dyadic. Thus every opened power in these tests has different real endpoints.

Each fresh site of a W touching H is tagged. It has a simple access to an actual H label, missing all other cycle sites until that label, by connectivity of W. Also tag every site with a direct or previously supplied H arm. In selecting a cap at any one tagged site one can choose any indicated such access. Select one per site once and for all. Their prices sum to \(O(n\Lambda)\), since a W of the present type accounts for at most four sites. These accesses can overlap arbitrarily within a W. Our eventual simultaneous tests never use a second access from it.


## 2. Movement records

A movement at a site x has one of these forms, with tips in two distinct bins and origin x. Any paired choice of tips through one W avoids all other tips and the cycle internally.

1. A direct chord, or a crossing from x with two prices differing by one or two.
2. A crossing of price two from x, whose middle has a power arm to H.
3. A tripod whose three leaves are fresh contacts and whose x leg has price one or two. In the latter case its intermediate vertex has a power arm to H missing the tripod except at its base.

All arms are physical and avoid the other cycle sites until the label. Every indicated path, including its H arm if present, is in its own W apart from external ends. Only one passage in a W is used at a time except for the explicit access along a traversal to a position with an arm. The **representative** of a tripod is its passage from x to one chosen tip on the other bin. We shall also use its other possible crossings in a local price comparison.

Here is a common observation. A connected two-terminal network with positive terminal degrees and all other sites full has a power passage if below N. Use an edge, a common neighbor, or identify the two terminals. Also, unless it is just the unit edge, there is a unit variation: each omitted side behind one joint would violate the one-defect comparison, so a network with open sites and full interiors has a nonbridge term on the through chain. Apply [the unit theorem](spare_unit.md). With just **one incidence to H** at an open site as the missing degree, a nonbridge term still gives a unit variation. Indeed after deleting that incidence, every internal bivalent of the through core requires it or a hanging part containing it, since a hanging part not reaching H is impossible. Thus at most one such bivalent occurs. In the absence of a nonbridge term the core is just an edge or a path of length two. In the latter case its middle has a power arm to H: use the incidence itself or the full hanging part to the unique label. Every part dropped from the through core has just one joint, by its block chain.


### Three or four fresh sites

At each contact x of such a W use [the last-separator argument](many_fresh_bins.md#3-a-terminal-branch-private-from-the-other-assigned-sites), with all other individual contacts as the targets. There are at least two of them. From a chosen inward neighbor take the last joint p giving two paths to distinct other sites, disjoint off p. If the inward neighbor has such a fan, take it as p. Otherwise use Menger as in that argument: the last compulsory site before reaching two available targets is in W. The component D of the inward neighbor in \(W-p\) has no fresh contact except x and the fan misses D. The leg at the initial neighbor is a unit when no D is required. In all these tripods at least two bins occur, since there cannot be three fresh sites on one bin.

When D is required take all its incidences to \(x,p,H\). With no H incidence there is a unit change in the x,p leg by the observation, giving kind 1 above on extending to a fan endpoint in the other bin. With one H incidence the same holds or the leg has length two with the stated arm, giving kind 3. With two or more H incidences merge x and these H ends. Keep p if it has at least two incidences into D and omit it otherwise. All sites except possibly p or the single neighbor of an omitted p are full, with degree at least two at that possible exception. The merger before any pruning has at least three distinct edges unless a duplicate already gives an opening. Thus some power goes from x to H, or between two actual H sites. A possible interior visit to p is allowed.

The second outcome costs \(O(|H|\log(2n))\) sites: take at most one such failed comparison per W and project the disjoint power paths on H. Charge at most four contacts per omitted W. At each price the graph of openings is simple by doubling and dyadic-free by lifting, with at most \(2|H|\) edges since \(|H|<N\) for large n. This is the fixed-power projection we use throughout. The surviving offers from one W, at most four, can be kept as one conflict group with at most two starts in either bin. We have a movement or a proper power arm at **every** remaining fresh contact of every such W.


### Two fresh sites in different bins

If a movement of kind 1 or 2 exists take it for either direction. Otherwise W must see H at least twice by the common observation. Call this a residual pair. It is tagged at both ends. For either end x, **permitting an internal visit to the other end u**, there is a power arm to H or a power path between H labels. Indeed merge x with the H ends, retaining u at degree at least two and omitting it when it has just one incidence. The same one-defect comparison applies. If the opening is between H labels its only possible cycle-site visit in its interior is u.

The residual pair may require the opposite visit. We do not discard one such comparison per W by projection at this stage. A site of the opposite bin may occur in many of them. The directed selection in §5 handles this.

### Just one occupied bin

We defer any such W, having one or two fresh sites, to the label test below. If W sees no H then one fresh site is impossible by the one-defect comparison, and two would have a unit change in conflict with same-bin exactness. Thus both cases have tagged ends.

## 3. Controlling the partner lists

Use all movement records, one choice per qualified incidence, including both directions when needed. Discarding a resource in the following cuts means dropping its whole set of incidences and charging at most four positions. No other type of resource is deleted just because a bin pair does not support a large movement list.

Count multiplicities by bin pairs of the resources having a movement in at least one direction. Drop pairs of multiplicity below \(B^{.95}\). This costs at most
\[
                            O(n T^6 B^{-.00005})
\]
positions. Indeed choose one record per resource. For the pair records use a distinct-tip thinning, losing \(O(T)\), and [menu projection](menu_projection.md#1-a-projection-for-private-link-menus) as every pair offers one, two or a variation of one or two. For tripods, thin for disjoint tips and disjoint closed hulls of the two tips in the same bin, losing \(O(T^2)\) since these spans are at most \(T+1\) and the incidence multiplicity is at most T.


Color the bin roles and split into the \(O(T^4)\) choices of the three prices and the two-tip gap. The signed expression giving twice the leg at x is two or four, so [two-bin projection](CloseTripodProjection.md#statement) applies. Both projection bounds have parameter at least \(B^{.05}\); all logarithmic restrictions hold eventually. Each bin now has at most \(O(T B^{.05})\) movement partners by the original tip degree cap. Ignoring an incomplete or protected bin was part of §1.

Use also a list of **crossings for comparison** on each of these resources. Include every pair of its fresh contacts across bins, whether or not the pair itself has a price variation. For a repeated pair of sites one may retain multiple records from different resources. In all order arguments thin to distinct tips and distinct resources when using a physical operation. The list multiplicities are \(O(T)\), and in each resource there are at most four records of each list. Include every direct chord as its own resource. These lists can be restricted arbitrarily.

The cut count from [part I §3](occupied_repeated_setup.md#3-variation-and-the-localization-of-a-list-with-bounded-tip-multiplicity) now has the following form. In a sublist with tip multiplicity at most D, in source order the number of consecutive pairs headed from one specified other bin to a different specified one is \(O(D)\). Within one bin pair, the number straddling any one target cut is \(O(D)\). The same holds in reverse and after arbitrary further restriction. In these assertions we work after deleting one further negligible power error, as follows.

An alternation with sufficiently many pairs after thinning supplies the two-letter operation of [the matching proof §3](unordered_occupied_matchings.md#3-alternations-without-an-upper-cost-per-step-on-the-axis). We need just ten groups of three records, alternating the two destinations C,D with common source bin A. The destinations can be disjoint intervals of the same bin. As there, for a group the cap savings include \(S_{12},S_{23},S_{13}\) with \(S_{13}-S_{12}-S_{23}=2p_2>0\), so a constant menu must be strictly negative. For any two successive groups S,R, the set \(\{0\}\cup(S+R)\) is therefore nonconstant.


By the alternating cap rule choose the end letters to keep one circuit in any current exterior order. Activate the middle three CD pairs, with their middle pair optional, using the first D or last C of the ten groups as needed for the prescribed end letters. This gives a universally variable activation, with no hypothesis about an individual cap saving or divisor. The open routes use distinct resources and avoid the whole ring except for the two selected tips of each link. Exclude these systems as in [many fresh bins §2](many_fresh_bins.md#2-two-types-of-branching-record), by taking a maximal bin-disjoint list and dropping resources incident at those bins. Its size is \(O(n^{1-\beta/50})\) by [microscopic transfer](microscopic_transfer.md#2-working-on-the-cycle-after-reservation), so the loss is \(O(BT n^{1-\beta/50})\) positions. One may retain all previously supplied H arms on unrelated components.

In the remaining lists the asserted cut counts follow by thinning disjoint directed pairs for no shared tips or resources across pairs (cost \(O(D)\)), followed by two monotone subsequence selections to get thirty pairs, using alternately the C or D member per triple. A tie **within** the chosen pair of occurrences is harmless since only one is used. Thus the cut counts hold with an absolute factor.

Two useful consequences, using the argument of [part I §3](occupied_repeated_setup.md#3-variation-and-the-localization-of-a-list-with-bounded-tip-multiplicity), are as follows. Any bounded number of coordinate cuts per pair can be used to label the records by a cell within the pair. Partner and cell changes give in total at most
\[
               O((1+n/B)T^3 B^{.10})=O(n B^{-.8})
\]
equal-label runs. We may ensure uniqueness of the label at a site by dropping records on each site with several labels, at cost \(O(T nB^{-.8})\) sites. The later unarmed argument will introduce its own fixed cuts of this kind. For the low-multiplicity movement selection below use just the partner bin as list label. Whenever dropping records here use the entire affected resource.


For a sublist of multiplicity at most D, in disjoint source blocks keep the block's opposite hull, the interval of its partner bin spanned by its representative opposite tips. Drop blocks with several partner names and blocks whose opposite hull contains another name on that restricted list. This costs \(O(D nB^{-.8})\) blocks by the gap count there. The remaining opposite hulls have multiplicity \(O(D)\). Indeed a gap of successive occurrences of one list label interrupted by a different one is charged once to a run transition. At most \(O(D)\) source blocks can straddle such a gap in the image, by the cut test. After this removal hulls from different labels cannot meet, and the same cut test immediately beside each site gives bounded multiplicity for that one label (plus the at most D possible singleton hulls).

## 4. Two thresholds on an A-site block

Use a scale \(A\to\infty\) with
\[
           A=n^{o(1)},\qquad (2+n/m)\log(2n)=A^{o(1)}.
\]
We will show in [part II](paid_bin_spacing.md) that in any disjoint family of A-site blocks inside individual bins, the blocks containing even one tagged site number \(o(m/A)\). It suffices to prove this for one whole A-block partition of each bin. Each such block or final remainder meets at most two members of a disjoint A-site list, and the number of bins is negligible compared with m/A.

For the image argument partition each full bin into A-site blocks with a last short remainder if necessary. Ignore bins meeting the protected arcs and any short bin in all counts of movement. Those bins have total order only a negligible power error by §1. The real images below can be counted on these bins as well when needed, with capacity at most that same error plus the extensions of the image intervals. Put
\[
                   K=\lceil A^{.01}\rceil,\qquad Q=\lceil A^{.0001}\rceil .
\]
For this step disregard all W in §2 of order above \(Q-3\); at most \(O(n/Q)=o(m)\) positions depend on them.



Call a cycle site popular if it has more than K incidences at these resources, counting also direct chords. There are \(O(n/K)\) such sites. Use for **movement** only the controls of §2 from resources with no popular site. They have tip multiplicity \(O(K)\) and prices at most Q, including any H arm at a midpoint. At a paired tip all the contacts in that same bin are within Q of one another by same-bin exactness. Call a full A-site block busy if at least \(A^{1/2}\) of its sites have a movement with origin there. Call a busy block charged if it contains any tagged site (even if that tag was supplied originally by a more expensive resource). We will prove separately
\[
                 \#\{\text{charged busy blocks}\}=o(m/A).        \tag{5}
\]
In that proof only tags whose access price is at most \(A^{11/10}\) need be paid, since higher costs affect \(O(n\Lambda/A^{11/10})=o(m/A)\) blocks. The cutoff Q is not imposed on previously supplied many-bin arms when choosing tags.

## 5. Serving positions in the other blocks

Assume (5) for the rest of this note. We prove that all full blocks that are **not busy** have only \(o(m)\) sites in total. Call them deficient and let M denote their total order. We argue by contradiction with \(M=\Omega(m)\).


Count positions inside the deficient blocks. Ignore the earlier power errors and those depending solely on an oversized W. Positions already with controls from the movement list cost at most \(O(m A^{-1/2})\). Choose one of the remaining indicated witnesses at each other position. We describe the real offers in several families. Only one system of offers is built, using one chosen assignment per position, except for the deliberate transfer of payments in the residual-pair count below.

**Ordinary offers.** Use the directly supplied H arms and those of the many-bin reduction where assigned, discarding prices above Q at cost \(O(n\Lambda/Q)=o(m)\). In a W of §2 with two fresh bins, no popular contact and at least three fresh sites, an assigned position without a movement has its genuine H power by §2. Use the offer there. Each W counts as one conflict group, with at most two uses per bin. When a direct chord leads to a popular site, use that site as a temporary label and take price one.

**Folding to temporary labels.** The original H and all positions within Q of a popular site in their own bin give a temporary pool of size
\[
                    O(|H|+n Q/K).
\]
Use this for all W with one fresh bin, and W with two fresh bins and at least one popular contact. For each latter W temporarily make every contact on a side containing a popular site an exterior label; these contacts belong to the pool. In every test in this family treat every other contact already in the temporary pool as exterior too. If both sides contain popular sites there is nothing left. Any assigned positions thereby lost are in the temporary pool, and we charge their count once. A required W now has at most two retained fresh sites, both in one bin.

Identify just the exterior ends (actual H and the contacts made exterior) at one temporary vertex, keeping the remaining fresh sites individually with all their original edges into W, no edges along the cycle. If the test has no exterior incidence, an unmarked W with just one contact violates the one-defect comparison, and two contacts would have a unit variation by §2 contrary to same-bin exactness. Thus there is at least one such incidence. A duplicate or dyadic in the fold opens to a power between distinct real temporary labels. Its interior might visit a retained fresh site.



To pay such failures take a maximal subfamily having disjoint retained fresh sets. Its openings are private off the pool, costing \(O((1+|\text{pool}|)\log(2n))\) members by projection. Keep all successful tests permanently, with their **current** preimages. Add all retained fresh sites of the selected failures to the pool and retry only failures still needing to be served, treating their current pool contacts as exterior. Each loses at least one fresh site by maximality, so two rounds suffice. Assignments lost on these newly added sites are charged to the final pool Z. In particular
\[
                   |Z|=O((1+|H|+nQ/K)\log^2(2n)).             \tag{6}
\]

In a success with one fresh site take a proper power arm there to the folded vertex by identification. With two fresh sites, all proper prices between them stay equal to their span, at least three (price two would close a square). Use [the two exact offers](apex_positive_ladders.md#two-offers-in-the-exact-case): either both sites can send a proper power to the folded vertex, or one can send two different powers. Both avoid the other fresh site. Their last edge unfolds the actual final label. All internal sites of W had their full stars with the folded incidence, so the hypothesis there is valid. Use as many of these offers as there are assignments at this W, one or two. They may be moved by up to Q along that very bin, possibly to one common origin. Keep both uses in one conflict group. A later enlargement of Z does not change these prices or the first successful fold.


**Power through a tip on another bin.** It remains to pay the assignments made at residual pairs of §2 with neither contact popular. Take a minimal list of those pairs covering the positions assigned to them, allowing one selected pair to pay a position assigned to another. Its graph on actual contact sites has no repeated edges and is a disjoint union of stars. Indeed each edge has a required contact incident with no other selected edge. No other offer family uses a W here.

In a star with d edges, \(2\le d\le K\), take the d powers or tests of §2 **from the center**, permitting the corresponding leaf in each open path. In a single-edge star take one test from each of the two ends. Thus all possible visits to the opposite tip go to a different bin, and **each actual site is used at most once as such a visit**. This property would be wrong if every leaf in a large star were asked to visit the center. A failed test gives a power between true H labels. Its only possible fresh interior site is that same opposite tip. Inside an edge take at most one failure for projection. Thus \(O(|H|\log(2n))\) edges have failures. Discard the stars containing these edges, charging \(O(K|H|\log(2n))=o(m)\) positions. A two-ended choice at one edge lies in different bins at its two origins. It can conflict internally only with its mate. Power arms in different edges are private off their own tips and H, and opposite sites in different stars are disjoint.

A transferred offer from a center is placed in the center's own block. Every such center has a real H **tag**, even when the test for that power had to pass through a leaf: the W itself has an incidence to H and the tagged access need not be the power arm. Therefore such an offer either occurs in a deficient block or in a charged busy block, aside from partial final blocks or ignored bins.

Before localization we can ensure that the powers taken at any one center are distinct. If two are equal, join the arms via their common center, making a doubled power. They have different possible leaf visits and different open resources. If their labels agree, the cycle is already forbidden. Otherwise select one collision per such center. The paths are private off H across centers by the star construction, and use distinct real labels at their endpoints, so projection costs \(O(|H|\log(2n))\) centers. Ignore the stars there, again charging \(o(m)\) positions.


## 6. Image accounting with the opposite visits

Call the real offers on the surviving stars type II and all other offers type I. Their prices are at most Q. A type I offer never visits a cycle site before its true label, after its actual origin. Its origin differs from the assigned position by at most Q within the same original bin. Hence type I multiplicity at a given origin is at most \(2Q+1\). Type II offers can have higher multiplicity only at a star center, where distinct powers give at most \(1+\log_2 Q\). Within a bin the type II offers from different starts are private away from H, with no additional contact on that bin.

Omit all offers with origins within \(10Q\) sites along their bin of any Z vertex, and those with opposite visits at a site of Z. This costs \(O(Q^2 |Z|+|Z|)=o(m)\) offers by (6) and injectivity of those visits. For two remaining offers at the same origin with equal prices and not in a paired conflict, joining the arms via their origin either gives an immediate dyadic or a power between Z sites. Two unit offers on a repeated actual edge are excluded by using each edge only once: the unit itself can only be an edge with no open interior, and it has a unique source among the direct records retained, with H edges and non-H chords separate. Type II paths have nonempty open interiors. Within one paired conflict at a common origin only the two **distinct** exact prices were used.

For completeness the same-start openings are private after a bounded thinning with loss \(O(\Lambda+1)\). Choose one colliding pair per bad origin. Each chosen path meets others in the same assigned conflict group at most \(O(\Lambda)\) times counting paths. Outside those groups and Z the only intersections occur when an opposite visit of one meets the other's origin. In any subfamily each path has at most two such outgoing conflicts, and the opposite visits are injective. Thus the projection costs \(O((1+\Lambda)|Z|\log(2n))\) bad origins. Discard all offers there, at a cost \(O(Q(1+\Lambda)|Z|\log(2n))=o(m)\).


Use the actual coordinates i within each original B bin, and place the two images
\[
                              i+p_i,\qquad i-p_i+U
\]
for an offer of price \(p_i\), where \(4Q<U\le8Q\) is a power. A collision within one bin from different permitted groups gives a power opening between distinct true labels, or an immediate dyadic, by using the intervening rail span. The span has length at most U. The rank of a label on any *other* bin plays no role: a possible opposite visit is outside this bin, the two visits are different, and no Z site lies internally on either arm or the joined interval. The calculation uses twice the larger power for equal signs and U for the other signs.

Take a maximal family of disjoint closed collision spans across the bins from different permitted groups. Their physical paths admit thinning to privacy off Z at a factor \(O(Q+\Lambda)\). Indeed each uses two arms, each meeting only \(O(\Lambda)\) other possible arms in its own conflict group. Outside those intersections it can be hit on at most \(U+1\) sites of its span by opposite visits, each at most once. Its own at most two such visits can each hit at most one disjoint span. Opposite visits themselves are injective. Thus, by projection, before thinning there were
\[
                       O((Q+\Lambda)|Z|\log(2n))
\]
spans. Omitting origins within U of any selected span costs at most
\[
                 O(Q^2(Q+\Lambda)|Z|\log(2n))=o(m)
\]
offers by (6), since \(Q^4\log^6(2n)=o(K)\) and \(n/m\) is smaller than any fixed positive power of A. This kills every collision between different groups on an individual bin.

The total capacity used by these images on **all** the bins is at most \(M+o(m)\). Indeed the deficient blocks contribute M. Charged busy blocks contribute \(o(m)\) by (5). Allow \(10Q\) further positions at each boundary of these blocks to cover short shifts and the possible change of an actual origin. This adds \(O(m Q/A)=o(m)\). Partial end blocks and the omitted bins have total length \(o(m)\) with these extensions as well.


In each original bin a type I conflict group uses at most two offers. Even two at one site pay at least three images since their prices differ there. At distinct sites the sum of the two images recovers the position, so a pair likewise loses at most one. Hence type I contributes at least \(3/2\) images per assignment, less the losses of \(o(m)\). Type II contributes both images of every remaining offer. In a star of size d at least two we paid at most \(d+1\) assigned sites and give \(2d\ge4(d+1)/3\) images before the individual discards. A single edge pays at most two sites with four images. No permission to traverse a pair of conflicting offers was needed. Consequently at least
\[
                              4M/3-o(m)
\]
images were placed at capacity \(M+o(m)\), a contradiction. In particular the possible opposite-tip visit does not force a loss depending on T or on the maximum degree at a label.

We conclude, subject to (5), that all but \(o(m)\) individual sites lie in busy blocks. It follows at once from (5) that
\[
 \text{the number of A-site blocks meeting a tagged site is }o(m/A).
                                                                  \tag{6'}
\]
We only used the growth requirements of §4 on A and the indicated cuts. The quantities in (5) and (6') need not satisfy a power rate.
