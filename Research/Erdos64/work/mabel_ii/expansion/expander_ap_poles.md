# Counting powers when only the unused branches can be folded

2 January 2027 UTC. An unused parallel alternative can have two ordinary incidences at a pole. Restoring both of its poles, prescribing an arm and simply erasing the opposite pole would then risk **two** degree losses. We instead first pay every occurrence where a power is possible between the two poles. In the other alternatives all three terminals can be identified for a test at just one pole. The remaining obstruction has a specific orientation.

## 1. Setting

Use a family of two-terminal bare networks, each 2-connected on adding its marker, allowing a single edge, in the convention of [the ordinary decomposition](../../astra63/clean_strands.md#decomposition-and-clean-pieces). Write P for a maximizing path in each. Its number of edges is p. For all true through prices S of each network assume
\[
                          2(S-S)\cap[1,g]=\varnothing,\qquad
                          g\ge2000 .                            \tag{1}
\]
In particular ten signed differences suffice. Assume the actual strict numerical and two-spare inputs of [the signed service result](shared_signed_service.md#clean-pieces). At every internal bivalent keep a private full decoration to the actual outside list Y, with no other contacts, possibly a direct edge. That means a connected open part attached at the base and at genuine sites of Y, with all open stars complete and full, or the direct incidence. Different decorations are private off Y. The following hypotheses will suffice.

* The selected P paths are disjoint and miss Y. Each visited parallel node has one chosen alternative and one or more unused alternatives. Across the family, all unused interiors and the decorations belonging to these interiors are mutually private off their poles and Y. They miss every P elsewhere. The same privacy holds for decorations at the bivalents of the P paths.
* The host is simple and dyadic-free. The individual fold on an unused alternative identifies Y while omitting exterior edges, keeping the two poles separate. It uses only decorations at its **own internal** bivalents. The comparisons have strict order below N. A connected individual decoration at a P site has the same order guard. We do not assume the simultaneous fold of a whole nested tree succeeds.

Write \(m=\sum p\), let b count the paths, and write n for an order bound on all physical witnesses. For the aggregate projections require \(|Y|<N\) and the enlarged label lists in §3 to admit the same fixed-power projection. This holds, for example, at \(n\le2N\) when \(|Y|\ln^2(2n)=o(m)\).

## 2. Every unused power costs a unit of price excess

Consider the visited decomposition on one P. At an occurrence let e be its number of distinct through prices minus one. At a series node and at a rigid node, e is at least the sum of the e's of the visited children. Keep the fixed route of P at that node, taking independent options in its visited links, and use the ordinary integer sumset inequality. At a parallel decision e is at least the chosen child's e.

If **any unused alternative** gives an ordinary price p' that is a power of two, then the last inequality is strict by at least one. Indeed the chosen alternative cannot give p'. These would be disjoint proper transits between the same poles, closing to the dyadic \(2p'\). At \(p'=1\) they would be two copies of a single edge, prohibited by simplicity. More generally if two offered prices \(a,d\) sum to a power, a cannot belong to the used alternative either. A passage of price a there, with the unused passage of price d, closes a dyadic. The case \(a=d=1\) again contradicts simplicity. This agrees with the [laminar price count](radial_ap_laminar.md#1-data-and-result). This argument uses no auxiliary labels and the chosen child may take any prices, including those obtained by still further changes.

Telescoping, the total number of visited parallel decisions with such an unused option is at most p divided by g, since the top price set is g-separated by (1). Even repeated nesting and branching are paid. Mark their two poles exceptional for this count. We may count the complementary decisions too within the same excess bound. On every other parallel decision every unused alternative has minimum at least three and no two of its ordinary prices sum to a power.

Except for \(O(p/g)\) sites it now suffices to consider bivalents of P and the two poles of the remaining visited parallel decisions. We detail why the [rigid charge](shared_signed_service.md#clean-pieces) used here applies without a simultaneous fold.

Keep just visited nonseries nodes with variable prices as in [the selected tree](../../astra63/large_gcd_service.md#the-selected-tree). The leaves have length at least g and are disjoint in edges, so the leaf, branching-node and unary-run counts are at most \(p/g,p/g,2p/g\), respectively, with a virtual root. There is no rigid node with constant prices by the internal-link identity there. At a unary node the advance to its child is nonnegative and all advances sum to at most p. A parallel advance can be zero without the full fold. Every **rigid** advance is positive since at least two real links are used.

At a unary rigid node with advance below \(g/2\), let f be the continuing link. The [rigid unary proof](../../astra63/large_gcd_service.md#a-rigid-unary-step) uses the true maximum weights, the internal band prices at least \(g/2\) by (1), and the common route through f and any other internal band link. None of these inputs uses folding. It gives the four-vertex skeleton there. The two entering prices a,d are below \(g/2\) and, with w the f price, \(w+a-d,w+d-a\) are differences of the node's prices. They are also differences of the top prices by fixed extension. Hence (1) gives \(a=d\), so \(w\in S-S\). Successive such w's in the run are strictly decreasing since each is at least the next rigid node's maximum and that exceeds its continuing link weight. All are g-separated by (1) and lie between the top and bottom lengths of the run. Thus there are at most \(3p/g\) small rigid unary advances. There are at most \(2p/g\) large ones. This bounds the number of visited rigid nodes by \(7p/g\).

The [seam count](../../astra63/large_gcd_service.md#how-many-links-can-one-rigid-passage-use) now bounds their visited skeleton links altogether by \(41p/g\). The required bound on links with a variable child still holds since the **rigid** nodes are bounded, and the branching child sum is at most \(2p/g\). The other heavy links charge disjoint real P portions. Mark the ends of these skeleton links exceptional. Together with the parallel charge this costs at most \(84p/g\) per P. Every remaining nonbivalent internal P site is a pole at a remaining parallel decision, by tracing a first extra edge unused on the chosen traversal. The argument does not require that a larger parallel decision have exactly two children.

## 3. Fold the unused interiors separately

At each remaining parallel decision fix any one unused alternative U with its two poles. Every internal bivalent is an original internal bivalent since its stars in the network remain there. U has at least two such bivalents. For a path this follows from length at least three, and a nonpath has at least three by the [two-spare step](../../astra63/fixed_two_spare_step.md) extending on its chain with all other choices fixed. Restore their private decorations. Fold Y separately on U keeping the two poles unmerged.

A failed fold supplies a power-price path between different true labels, including the duplicate-neighbor test at price two. Take a maximal matching of these failures on their **poles**, keeping at most one per pair. Their witnessing paths are disjoint off Y, since the open supports are disjoint and both poles were charged. At each fixed power [projection](angle_restart.md#5-where-the-activated-material-is-and-the-true-endpoint-tests) bounds the count by \(2|Y|\). Thus a set T of \(O(|Y|\ln(2n))\) P positions hits all the failed alternatives. Set those positions aside.

For each different remaining P position x incident with a paid-for failure, take one such failure with its opposite pole in T. Merge that pole with Y. There are at least three incidences into the merger, counting the two decorations and the pole. If there is no duplicate or dyadic, strict order fails, since only x could be deficient, pruning it if a leaf. Thus these selections supply actual power-price passages on the names \(Y\cup T\). They are mutually private off the names since all x are different outside T. Projection as before bounds the total by \(O(|Y|\ln^2(2n))\). This pays also the positions not already in T. Similarly the individual folds on the decorations of P bivalents, retaining only their base as the opposite terminal, can fail at just \(O(|Y|\ln(2n))\) sites. At every remaining such base choose the usual power arm via a direct edge, common neighbor or endpoint identification. This step is the same [repeated-contact argument](radial_extreme_parts.md#3-folding-even-at-a-repeated-endpoint) without charging the order of any decoration.

## 4. A single successful alternative

Write x and v for its poles and z for the folded label. Internal sites have degree at least three, including any decoration at an internal bivalent. The three contacts x,v,z are pairwise nonadjacent in this comparison. The decorations at the poles were not included and a direct pole edge would be a power. We know \(d(z)\ge2\). By a power at x we mean an actual x,z passage **avoiding v**, of price a positive power of two, with the incidence at z restored to its own label. This arm avoids the rest of P.

If \(d(v)=1\), such a power exists. Remove v, take a common neighbor for x,z when possible and otherwise identify x,z. The merged degree is at least three. Only the former neighbor of v has a possible loss. A forced dyadic opens to the desired passage.

If \(d(v)\ge2\), the unused alternative is a nonpath, hence \(d(z)\ge3\). Both poles have degree at most two there. Otherwise only the other could be deficient, and again pruning a possible leaf contradicts strict order.

Suppose **no** power at x is available. Then \(d(v)=2\). Omit any one incidence at v and identify x,v,z into a single vertex. Its degree, before suppressing any duplicates, is at least five. At every other site there is at most the one loss at the omitted neighbor, so a duplicate or a dyadic is compulsory. Either gives a path between two of the three former names, meeting the third name nowhere. In particular a dyadic avoiding the merged site was already impossible, and the two neighbors of a duplicate cannot come from the same former vertex. A power between x and v would be a power on the unused bare alternative itself, paid in §2. A power from x to z was excluded. The remaining possibility is a power at v avoiding x. Thus:

* At least one of the two poles is served.
* If only v is served, **either** of its two initial incidences can be specified in advance. By the same proof so can avoidance of any one particular final incidence at z, omitting that edge instead. These are separate tests.
* Such a v has at least four incidences in the original graph whenever internal to P, by its two rail edges and two unused ones.

This does not imply that the two powers obtained have different values, since their open supports might meet. If they are disjoint off v,z, the values necessarily differ by doubling in the successful fold.

## 5. Where a single power can remain

Continue under failure at x. Any genuine subnetwork from x to another site w with the following properties would already suffice to serve x.

1. Its interior misses v, with w also different from v, and every internal site keeps its full incidences there or at its own restored decorations.
2. There are at least two internal bivalents with decorations.

Indeed identify x with z on this subnetwork, using those decorations. At most w is deficient, and the merged degree is at least three. A duplicate or forced dyadic gives the desired power, pruning a possible leaf at w if necessary. The subnetwork may use w on the resulting path since it is an internal site of U.

Take the true block chain between x and v in U. Its last block J is nonbridge by \(d(v)=2\). The entire preceding part is therefore just a path of at most two edges. Otherwise it has a nonbridge block with three internal bivalents by the same signed test, or is a path with at least two internal bivalents itself. Use the preceding observation with w the first site of J.

Call the ends of J \(u,v\), possibly \(u=x\). At u in J the degree is two as well. Indeed \(J\) has at least three internal bivalents, and restoring their decorations would exclude either terminal degree above two. At the opened root J is parallel or rigid. If parallel, it has two branches of degree one at both ends. If both have minimum price at least three, each supplies a power at v missing u by deleting that opposite leaf. They are disjoint off v,z, so there are at least two **distinct** power choices at v.

If J is rigid, each of its two link expansions incident to v has degree one there. If both expansions have minimum price at least three, each supplies a power at v. Use the opening in the first paragraph of this section with v in place of x and the other end of the link for w. This w is neither x nor u, by simplicity of the capped rigid skeleton. The two w are different, and the powers again are separate and distinct.

The same conclusions hold if an individual nonpath branch or link has minimum through two, since it still has at least three internal bivalents. Thus the outstanding rigid possibility requires a **path link of length one or two at v**, regardless of the other prices.

The outstanding parallel possibility costs just \(O(p/g)\) sites on P across all decisions. Indeed with a branch of length at most two the unused minimum is through four. With the power decisions already paid it is exactly three. J cannot have exact through price equal to that branch's length, by simplicity and square exclusion for the other branch. Hence the chosen parent traversal length m' has \(m'-3>g\). This difference belongs to the top \(S-S\). On any nested run the values m' at such parallel nodes decrease strictly, since two parallel decisions are separated by a nontrivial series or rigid descent, with at least one further real edge used. Thus by (1) they are g-separated. These nodes are variable. Within the selected tree of §2 the number of such unary nodes is at most \(3p/g\), charging one per run besides its summed length decrease divided by g. Branching nodes and leaves add at most \(2p/g\).

In particular for an unused U of exact price a missing x can always be charged to two **different** powers at v. Its J cannot be rigid. Moreover if the selected alternative itself has the same price as U and its own pole degrees are one, exchanging which is used at that decision gives access at both poles. We have not presumed that all such exchanges are simultaneously advantageous.

## 6. Paying several failures at one pole

Suppose Z is the set of sites on the paths intended to be served, excluding at most
\[
                        E=O(m/g+b+|Y|\ln^2(2n))                 \tag{2}
\]
sites for the preceding reasons. We may count endpoints among the exceptions. At each x of Z for which none of its eligible choices gives a power arm, select one failed unused alternative and write \(v=v(x)\) for its opposite pole. Consider **only** individual powers and choices as in §§3–5. Thus v does have a power from this very alternative, avoiding x. No alternative is selected twice. Count f such x in total and h different such v. These v are not failed sites, though some may have been in the exceptional list. A pole used internally on the other side of an unused branch has not been visited by any of these choices.

If a v receives the same price from two selected alternatives, they make a true power passage between Y sites via v, or a forbidden cycle at equality of the labels. Choose one such instance per affected v. These passages are private off Y because they miss the opposite poles and all selected open parts are different. Thus only \(O(|Y|\ln(2n))\) different v are affected, by projection. As in §3, merge **all** such v into the paid list T and repeat the fold at each x assigned to one of them. The x are different and outside the newly paid v list. If using a previous T as well, first set aside x on that list. This pays even unbounded multiplicities by \(O(|Y|\ln^2(2n))\) further losses. Endpoints of P that may be retained as receivers need not be merged into T. We do not charge their possible multiplicity to b.

Thus after these exceptions we may use different prices at v for all its assigned x. Take one per x and a second price from that alternative when available. Write e for the number of alternatives contributing the second price. Keep the notation f,h after omissions. At the other good sites, numbering l, take one power. We have
\[
                m\le f+h+l+E,\qquad f+h+l\le m+b .
\]

Let H bound the used power prices. This is a separate price requirement for the count below. For example one may use a true bound for **all** possible passages to the labels in the tested parts. Then
\[
                   f-h+2e+\tfrac12 l
           \le E+O\big((b+|Y|\ln(2n))H\big).                    \tag{3}
\]

Indeed use the [two signed images](expander_finite.md#7-paying-for-all-original-low-sites) at each of the \(f+e+l\) records on the disjoint P paths with common offset the least power above \(2H\). Even with many prices at v there is no same-site coincidence. Uses at different sites are private off Y except for possible paired conflicts among the l sites using one unused alternative at both ends. These conflicts are a matching. Delete at most one entry per pair to avoid them inside each bucket, since the two images at a station have fixed sum equal to twice its coordinate plus the offset. Thus at least \(2(f+e)+1.5l\) entries remain.

Pair entries in each bucket. As usual each pair gives a path between labels of power cost p' through the offset. At one price keep a maximal family with disjoint closed spans on the original rails and no conflicting arm supports. Each selection costs \(O(p'\ln(2n))\) of the original pairs. This includes all pairs beginning inside an intersecting span, since the total comparable span length is \(O(p')\), the number of entries per position is \(O(\ln(2n))\) and conflicts at a different site occur only along the matching. Fixed-power projection bounds the selected count by \(2|Y|\). Summing geometrically and comparing to \(m+O(bH)\) buckets proves (3).

## 7. What near saturation forces

Write \(E'=E+O((b+|Y|\ln(2n))H)\). Since \(f\ge h\), (3) implies that up to \(O(E')\) sites the paths have a matching of failed x to different v with only **one** power price at v on the corresponding alternative. Indeed discard extra assignments to a v, the second-price cases and the l positions. We do not need a common numerical size for those single powers.

The matched intervals are nested or disjoint on each P by the ordered decomposition. They are from different decisions with different poles. Each has a rigid last block as in §5, with a path link of length one or two incident to v. Its through maximum exceeds g, by the internal-band test excluding exact rigidity and the signed separation. The matching therefore consists of long nested runs apart from \(O(E')\) breaks. Here is the count.

Every leaf of the inclusion forest of matched intervals uses at least \(g-1\) unpaired positions strictly inside it. The leaves are disjoint. Thus the number of leaves, branching nodes and maximal unary runs is \(O(E'+b)\), by counting the leaves and their branches. For a parent with a single child, if either tip movement is more than one P edge, at least one unpaired position belongs to that layer. These layers are disjoint for counting such positions. Hence except at \(O(E'+b)\) transitions a step advances by one on each side.

When every interior site is a true physical site in an edge-minimized minimum with its original incidences, the high v sites are pairwise nonadjacent on P by [the degree tie-break](../../astra63/terminal_comparison.md#exact-reduction). In particular orientations at these one-step transitions must alternate between sides. Also at most \(O(E'+b)\) other interior sites can have degree above three. Indeed the matched v already account for half the sites up to that loss, while the total number of high sites is at most half plus \(O(b)\). Discarding those other sites and the terminals leaves the failed x cubic. Since each has its two actual rail incidences, it has just one incidence in its chosen alternative.

The calculation is an obstruction under (1) and the stated price and fold hypotheses. It leaves the case of nested unused **rigid** endings with alternating high poles where each high pole has only one distinct power value. The same-price arms there might intersect. We have not concluded that all missed positions themselves have an arm, or that a chain with this pattern is feasible in a minimum.

[Finite controls](expander_ap_poles_check.py) and [receipt](expander_ap_poles_check.txt) test pair orientations and price coincidences, recursive size excess, and unrolling after one missing pole incidence.
