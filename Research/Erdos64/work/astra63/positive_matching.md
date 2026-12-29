# Positive foot pairs in the physical one-apex count

This is the extraction part of the [one-apex signed-count program](signed_attempt.md). Matching pairs admitting a positive saving avoids paying the inductive menu loss successively at arities four, three and two.

## Statement

Take a finite simple physical graph \(U^+\) with vertex v and \(U=U^+-v\). Every edge has cost one. The graph \(U^+\) is dyadic-free, below the one-defect minimum N, and small enough that every strictly smaller ordinary body passes (W). Allow d exceptional sites of U, including distinct prescribed roots x,y connected in U. All other sites of U have degree at least three in \(U^+\). The degree of v is arbitrary. Choose a longest simple x,y path P in U of length m in edges, ordered from x to y. Write K for all nonnegative savings in U with those ends and \(q=|3K-K|-1\). Use an integer L bounding the number of possible power exponents in the projections below, including one and two, and at least \(1+\lceil\log_2(m+1)\rceil\).

For sufficiently large L, assume
\[
                             q+d+1<m/L^{200}.                    \tag{1}
\]
Then there is a set H of labels including v and otherwise sites on P, with \(h=|H|\le10^9 L(q+d+1)\), and a dyadic D satisfying
\[
                             \frac{m}{L^{10}(q+d+1)}\le D\le m . \tag{2}
\]
We obtain at least \(m/L^{15}\) records, grouped into \(O(m/D)\) ladders. Each ladder has at least \(D/L^{12}\) records. Its two rails are disjoint subpaths of P of at most \(D/128\) edges each. All rails of all ladders are pairwise vertex-disjoint. H sites **may** still lie on these rail subpaths.

Each record is a different nonempty connected component W of \(U-V(P)\) containing an original neighbor of v. Its **fresh feet** T are its neighbors on P outside H. There are two to four, on both rails, at most two on either. The closed hull of its feet on each rail has length at most \(L^{10}\). Within a ladder the hulls on each side are disjoint and occur in opposite orders on the two rails read in the original P direction. All proper same-side paths between fresh feet, with open interior in W, have length exactly their P-span. The largest length of any proper passage is in \([D,2D)\), between opposite sides.

Keep W, T and all edges at W, merging its H neighbors to one new apex. The resulting physical graph is simple, dyadic-free and strictly smaller than \(U^+\). Off T and the new apex all stars are full. Delete this new apex for its through test. Between **any** two opposite fresh feet the maximum is at least \(D/2\) and at most \(6D\). A through choice here may visit the other fresh feet. In an alternating weave choose its two roots facing the retained rail portions, so these other feet lie entirely on the skipped side of each rail.

## Two elementary charges

For any subinterval I of P let \(K_I\) use returns between its two ends using the interval and selected private connections at that interval. Include zero. Only returns missing the rest of P may be used. When several vertex-disjoint intervals use distinct components of \(U-P\), their savings sets add by substitution along P. Therefore
\[
                        \sum_I (|3K_I-K_I|-1)\le q              \tag{3}
\]
by elementary sumset addition. One may give each interval only the components actually used there. In particular (3) applies at a fixed depth in the ordinary bisection of the ordered sites of P whenever each source component is assigned to a single node. There are at most L depths.

We use two finite bounds from [the physical signed count](linear_signed_count.md#aggregating-the-cuts).

* The number of chords and off-P components having full stars in U is at most \(24576 Lq\). Only these components use the power selection by folding their feet. All auxiliary comparisons there are below N.
* For any b off-P components the number of distinct feet they meet is at most \(4b+4Lq\). Assign each foot to just one of the components and use the cut calculation in the cited proof, assigning a component with two or more assignments at the smallest bisection node containing its assigned feet. The estimate on assignments uses only the actual trees and longestness. It applies also to components with lost degree. The summation uses (3).

Start S with x,y, the exceptions on P, chord endpoints, and all feet of full components and components containing any exceptional site. Greedily take remaining components having at least five feet not in S, adding five fresh feet of each to S. The assignment bound permits at most \(4Lq\) such components. Add all their other feet too by the same bound. Thus \(|S|+1\le10^6 L(q+d+1)\). Every component still under consideration is disjoint from the exceptions, has at most four feet off S and contains a neighbor of v. A component with no neighbor of v would have been full.

A **positive pair** consists of two fresh feet of one such component with a simple proper passage strictly shorter than their separation on P. A proper passage has both ends in the named feet and all internal sites in the component. Every proper passage is at most that separation by longestness. Take a maximal family of positive pairs with disjoint endpoint sets using distinct components, and call its size t.

## Small matching would force forbidden arms

We show \(t\ge m/L^4\). Suppose not. Put v, S and **all** feet of the selected components into a temporary label set \(H_1\). Its size \(h_1\le |S|+1+4t\) is \(o(m/L^2)\). Every other component has at most two nonlabel feet. In fact every passage between two of them is exact by maximality, and three such feet could be joined as leaves of a tree with interior in the component. The three distances of leaves cannot all be their distances on a line, since the middle foot has a positive pendant leg.

For a label set J equal to v and some sites on P use the following test on a component W under consideration. Its nonlabel feet T number at most four. Retain W with all incidences, keep its T sites, and identify all J ends of these incidences with one fresh apex. Retain no edges among the feet. This operation omits at least \(m+1-4\) path sites before the possible addition of the new apex, so the comparison is strict. A duplicate gives a genuine two-edge path between two labels. A new dyadic gives an actual power path between distinct old labels since no dyadic occurred before the fold. Thus for a family of tests with pairwise disjoint T sets at most \(2|J|L\) can fail. Indeed the openings are private outside J. At a fixed power they project to distinct edges, and any dyadic in that projection would lift with the common power multiplier. Its order is below N, so the projection is 2-degenerate. The same count applies to arbitrary families of such private power openings with at least two edges. This uses physical unit edges throughout.

With just one foot t in T a successful test gives an arm from t to the fresh apex with at least a true interval \([a,2a+1]\). Indeed W is full internally, and both ends have positive degree. A branch off the two-terminal chain would give a smaller one-defect graph by adjoining its one joint and pruning a possible leaf. Prune a leaf at either end if needed. Two leaf ends cannot meet a common site, since that site would either have degree two or lead to a nonempty side behind just that site. All nonbridge blocks on the chain have bivalent ends by the one-defect comparison. At least one such block exists since no interior site can be bivalent. The [ordinary chain calculation](serial_reassembly.md#the-block-chain-at-a-bivalent-vertex) gives excess at least \(3k-(k+1)\ge1\) over k blocks and at most \(k+1\) bridges including the possible leads. The arm ends at one actual label, allowed to depend on the choice of price.

For two exact feet \(a,b\) and a successful fold take the union R of all a,b passages avoiding the new apex. Every site of R off the two poles has degree at least two there. A bivalent among those sites has an arm to the apex, either directly or through a component hanging at just that joint of R. Such a component must meet the apex because otherwise it is a smaller one-defect comparison. Retain it with its joint and the apex and all edges at the component. The same one-foot proof gives an arm of weak interval type. Different bases have private interiors. In particular two such bivalents cannot be joined by a path of length two in R, by the square or interval test at the apex.

**The exact core is a path.** Fix a through path Q in R. A chord would shorten it. Every component off Q has at least two contacts, since all its sites lie on through paths. Every proper ear has length equal to its span. Each component has just two contacts by the three-leaf argument. Disjoint ear interiors cannot have strictly interlacing tips since reversing the central segment then gives a longer through path, gaining twice the overlap. If there is an ear, choose one of shortest span on Q. Every Q site strictly in its span must be bivalent in R: an incident off-track component would give a shorter span or strictly interlace the chosen one. The span is at most three by the bivalent two-step test, and neither one nor two is possible by simplicity and square exclusion. At span three exchange the ear and the segment. On the new Q the old segment is an ear of span three, again shortest since no ear of span below three is possible. Thus both three-step alternatives have bivalent interiors. Their first internal sites share an endpoint, contradicting the two-step test. This proves the assertion.

The path R therefore has at most three edges. It has at least two by the nonempty interior, and two would close a square with the original P segment. In the length-three case its two internal sites are adjacent, so both arms are direct edges. Otherwise the one-edge passage plus the two arms has signed cost at most one and hits a dyadic. Each of the two original feet now has an actual access of prices \([2,3]\) to the labels, going to its near internal site or onward to the other. Neither route uses the opposite foot. The two feet are exactly three apart on P.

Among failed two-fresh-foot tests at \(H_1\) take a maximal family with disjoint feet. Add both feet of each such test to get \(H_2\), with \(h_2\le(1+4L)h_1=o(m/L)\). Every previously failed pair now has at most one surviving foot. Keep the arms above at surviving feet of successful pairs. These avoid the newly added labels internally. For any remaining site of P outside \(H_2\), use a direct edge to v if present. Otherwise a third incidence exists, and one can choose a component with just that site fresh relative to \(H_2\). The chosen components are distinct for these different sites. All but at most \(2h_2L=o(m)\) give arms by the one-foot test. Thus all but \(o(m)\) sites have a direct unit, a weak arm or a \([2,3]\) arm.

Take the first three positions in each successive block of six on P when all three have these offers. In each triple two of the sites give a power using their arms and the intervening P segment.

* With a weak arm, combine it with either available adjacent site. The total signed cost is at most one.
* With a mixture of unit and \([2,3]\), an adjacent change of type gives four.
* For three units use the two outer sites for four. For three \([2,3]\) offers use them for eight.

All internal sites of the used segment avoid \(H_2\). Within a triple no two accesses use the same two-foot component since its feet are three apart. Different triples are spaced at least four apart, so this also holds across triples. Repeated final labels would close a forbidden simple dyadic. Otherwise the \(\Omega(m)\) private power openings contradict \(2h_2 L=o(m)\). This proves the lower bound on t.

Return to the original S. The temporary labels are not retained.

## Remote contacts cost only a signed signature

Use the positive matching chosen above. Name its endpoint pairs \((x_i,y_i)\), \(x_i<y_i\), identifying positions with their integer coordinates on P. Other fresh contacts of their components can be shared. We first restate the running-minimum calculation needed to handle this.

At one bisection node I take distinct starts in the left half in increasing order. Each has a nonempty set of right partners in the other half and an available private proper passage to each. If the current largest partner exceeds the previous minimum u, use an earlier record to u and the current record to a larger partner. Provided the two open supports are disjoint, the two pairs interlace strictly. Their two savings minus the saving of the central reversal are \(2(u-x)\) for the current start x. Indeed the two passage costs cancel. These positive signatures strictly decrease, so there are at most \(q_I=|3K_I-K_I|-1\) such events. After dropping each offending row the remaining partner ranges are in nonincreasing order, allowing equality only at a shared endpoint. We also use the reflected version, scanning the right half in reverse orientation.

Call an extra fresh contact \(w<x_i\) remote if at the smallest bisection node containing w and \(y_i\), **both** \(x_i,y_i\) lie in the right half. Define a remote contact beyond \(y_i\) by reflection. There are at most \(8Lq\) distinct remote sites in all. To prove this, choose a representative i for each distinct remote left w. An index represents at most two, so retain at least half with indices distinct. At each indicated node use the reflected scan on the starts \(x_i,y_i\), both with the same partner w. All starts at the node are distinct. A strict violation always uses different components because the partner is fixed within a component. At most \(q_I\) indices are spoiled. The surviving pairs have disjoint closed intervals on P since occurrences of one fixed partner are consecutive and the partners of different indices are distinct.

The positive saving of each surviving pair can therefore be taken independently. Using cumulative positive savings shows there are at most \(q_I\) such pairs, since \(K_I\subseteq 3K_I-K_I\). The argument only uses proper passages with open interior off P. The unused remote contact of a component is never passed through. Sum by (3), restoring the initial factor two and the reflected case. This proves the remote-site count.

Put \(H=S\cup\{v\}\cup\{\text{remote sites}\}\). Delete all selected pairs meeting H, costing at most \(8Lq\) since the matching ends are distinct. For every remaining index **all** its fresh feet now lie in the smallest bisection node separating \(x_i,y_i\). Indeed any foot farther left than this node would separate from both chosen sites at an earlier split, and similarly on the right.

## Ordering all remaining contacts

Assign each record to this smallest node. Within one node let \(X_i,Y_i\) be the fresh feet in the left and right halves. Apply the scan from all \(x_i\) with whole partner sets \(Y_i\), and the reflected scan from all \(y_i\) with whole partner sets \(X_i\). At most \(2Lq\) records are lost in total. Hence in increasing \(x_i\) order the right hulls are nonincreasing. Because the chosen \(y_i\)'s are distinct, their order is strictly decreasing, so the left hulls are nondecreasing in the same list by the reflected scan.

In either half, any one point belongs to at most three hulls. A repeated shared endpoint can have at most one singleton hull because its designated representative is distinct. There can be at most one further hull with positive extent on either side. A hull can meet other hulls only at its two endpoints. The conflict graph on the two lists together thus has maximum degree at most eight, so retain a ninth of the records with disjoint hulls in both lists at that node. A largest depth over the whole bisection now gives at least \(m/(20L^5)\) records with all these hulls disjoint globally.

If two feet of one record on the same side have a positive saving on a proper passage, choose such a pair. These intervals are disjoint across the records, so again there are at most q records of this kind. Delete them. Same-side passages are now exact, hence at most two feet lie on either side by the three-leaf argument. Drop hulls of length above \(L^{10}\), losing at most \(m/L^{10}\) records. The H folds on all remaining components use disjoint fresh sets, so at most \(2hL\) fail. The H size bound and (1) make this negligible.

## Proper maximum and orientation

For each surviving record let p be its maximum length of a proper passage between fresh feet. At a record with \(p<2m/(L^{10}(q+d+1))\), use one original positive passage of its matched pair. At every fixed passage length the [linear three-summand bound](linear_ear_signatures.md) allows at most \(4096q\) such records because the starts are distinct, every selected passage saves strictly, and \(0\in K\). Summing over those integer lengths loses at most \(8192m/L^{10}\) records. Take a dyadic class \(D\le p<2D\) of maximum cardinality, so D satisfies (2), and at least \(m/(40L^6)\) records remain for sufficiently large L.

Since \(D>L^{180}\) by (1) and (2), a maximizing proper passage has opposite feet. To change its left end to another left foot, connect the new foot through the connected interior W to the first hit of the passage inside W. The discarded initial portion, together with the connection, gives a proper path between the two left feet. Its length is at most \(L^{10}\). Concatenating instead with the rest of the passage leaves a proper opposite passage. Repeat at the other end. Thus any prescribed opposite pair has a passage of length at least \(D-2L^{10}\ge D/2\). In the full nonapex graph a path between two such feet can break at the other fresh feet into at most three proper passages. Its length is at most \(6D\).

## Binning before cutting at H

Each retained node has at least D steps since a proper passage never exceeds its span. Partition each of its two half-intervals into consecutive vertex-disjoint bins of at most \(D/128\) edges, taking maximal bins except possibly the last. The total bin count is \(O(m/D)\). At most \(O(m/D)\) records have a hull straddling a boundary. Omit those. At each node the remaining occupied bin pairs are ordered monotonically in opposite directions, so their total number over all nodes is also \(O(m/D)\). Discard pairs with fewer than \(D/L^9\) records. This costs \(O(m/L^9)\), leaving at least \(m/(80L^6)\) records eventually.

Within an occupied bin pair take the full list of records as one ladder, using as its rails the intervals between the extreme hull contacts of that list on either side. The consecutive lists in each node have disjoint hulls on both sides. Thus even when two different pairs have one bin in common the **actual rail intervals** of their lists are disjoint. This proves the asserted count, with slack in the exponents. No H cuts have been charged. In particular the number of ladders before any further subdivision is \(O(m/D)\).

For later use, if a cut at H is required, drop any record with an H site inside one of its hulls and split the ladders also at all H sites between hulls. The extra loss and the extra list count are each \(O(h)\), by the disjoint intervals at this depth. One must account for that term when computing packet sizes. No such loss is needed to use the original apex alone at the large scale.

This is a written extraction result. The [attempted recurrence](signed_attempt.md#where-the-recurrence-is-lost) describes the former obstruction if one matched full foot sets from the outset. The positive-pair tests above use only one enlargement of H on the retained branch. They do not themselves supply the arithmetic on the resulting ladders.
