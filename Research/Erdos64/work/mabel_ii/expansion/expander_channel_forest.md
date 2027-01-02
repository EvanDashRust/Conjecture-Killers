# Charging only the steps cut by additional centers

2 January 2027 UTC. This is a finite graph argument for [the two-thirds estimate](expander_metric_optimal.md). It uses **two** kinds of short links. The pairs of bins supporting many separated links are noncrossing. They give the ordered lists on which we count full steps. Between other bin pairs there may be many centers. The expensive event is a center interrupting the steps of one of the earlier lists. A short cycle among such interruptions permits free choices between three local paths, using the opposite rail. We show that all three can be merged into one circuit component whenever needed. In addition we count whole groups of nearby interrupted steps rather than paying for every such step as a new end.

## 1. Hypotheses and the two lists

Use the [ordinary path, fixed-edge or two-contact setting](metric_price_power.md#1-statement). P is a physical path and the allowed P ears have open parts off P, use no prohibited edges and respect the chosen open region. Suppose **no** permitted shorter path with the original endpoints drops fewer than g undirected P edges. In the two-contact case require all new paths to have nonempty open part. The applications below retain a positive length of P.

Take \(r\ge1\), an integer H at least \(20\log_2(2b)\), and b disjoint consecutive bins of positions in a P interval I, each of diameter at most \(g/(100H)\). The second list consists of all allowed P ears with both tips in I, of length at most \(2r\) and strictly cheaper than their span. The short list is the part costing at most r. Every listed span is at least g. Thus every link joins different bins. Take g sufficiently large compared with Hr.

Call a list separated if its open interiors are disjoint and all its tips are mutually at distance greater than \(20r\) **on P**. One link of length at most \(2r\) can meet openly at most one of any set of links of length at most \(2r\) whose tips in a common source bin are separated by more than \(20r\). Otherwise join the two source tips through the meetings, simplifying the walk of price at most \(6r\) off P. This would shorten P by dropping fewer than g old edges. Use this test on any such set, not only a separated list.

Call a bin pair thick if it has five separated second-list links. Otherwise call it thin. The simple graph of thick pairs is noncrossing in bin order. Otherwise take two separated links for one pair. For the other pair at most two of its five choices meet these openly, so take two remaining. Within either pair their tips must occur in reverse P orders. Indeed the two-link reversal for strict interleaving drops only two within-bin intervals, both longer than \(20r\). Now use the [four-link reversal](shared_anchor_matching.md#4-actual-third-destinations) on the four interlacing groups. It gives a single permitted path after dropping only four within-bin intervals. The old lengths lost exceed the new prices and sum to less than g. This is impossible. Drawing the bins on a convex polygon therefore gives \(O(b)\) thick pairs, including the cases \(b\le2\).

Take an inclusion-maximal separated family \(\mathcal F\) of second-list links on thin pairs, without any other conditions. Each bin pair occurs at most four times, so \(\mathcal F\) costs \(O(b^2)\) links. All its limiting roles here are physical: each selected link has its own two actual tips. Call its tips additional centers. A second-list link of a thin pair whose start lies farther than \(1000r\) from all additional centers gives a passage from that start to within \(20r\) of one of them at price at most \(4r\), otherwise off P. Indeed its other end is that close or it meets one selected link internally, in which case follow that link to an end, erasing loops. The span of the original link itself is above \(20r\).

## 2. The ordered rectangles, built before the additional centers

Use the [center construction](metric_price_power.md#3-centers-and-ordered-lists) on all second-list links of the **thick** bin pairs, at threshold \(2r\). Include the bin ends and any \(O(b)\) further prescribed names (in particular the domain ends). This is the initial center list. Do not yet split any range at an additional center from §1.

For completeness, in an ordered pair of bins a witness has two links with source separation greater than \(40r\) and different targets. With no witness, either all sources are within \(80r\) of one center or one common target is a center. With witnesses use as centers the minimum larger source and maximum smaller source over witnesses. Cover separately the two outer source portions strictly beyond these bounds by the no-witness rule. Do this in both directions. It gives \(O(b)\) initial centers. For links with both tips farther than \(1000r\) from these centers, the source ranges for different targets are disjoint, even with a margin of \(800r\) instead of \(1000r\) from the two witness bounds. Indeed at a common interior point take an earlier witness to the first target and a later witness to the second in cyclic target order. The groups have source tips separated by more than \(40r\) within each group and by more than \(1600r\) between groups. All four open parts are disjoint by the shortening test, and both orders reversed since the source gaps alone pay both links in either pair. The same four-link reversal as in §1 drops less than g but saves strictly.

Make rectangles on the **short** links of thick pairs with both tips farther than \(1000r\) from initial centers. Each rectangle has a rail in each of its two bins. Orient the first forward and the other backward. In increasing order of coordinate sum take running maxima of the two coordinates. These recorded coordinates are nondecreasing and differ by at most \(2r\) from their true tips by the usual inversion test. Split when either recorded coordinate passes an initial center. There are \(O(b)\) rectangles: the lists cost one each initially and a center can cause at most one split since the target ranges are disjoint. The projected intervals have pairwise disjoint interiors and no other projection endpoint lies inside one.

Set \(R=10^9 r\). Starting at the first record in each rectangle, repeatedly take the earliest next record where both coordinates have advanced by at least R since the last chosen record. Use these records as anchors; each full step is the closed pair of projections between consecutive anchors. There is also a last tail. Each anchor has a true short link with both errors at most \(2r\). Successive true anchor tips are separated by at least \(R-4r\) on **both** projections and have the indicated orders. These are real P-ears.

Call a full step interrupted if either closed projection is within \(2000r\) of any additional center. Then all interrupted steps can be covered in their respective lists by
\[
                 \boxed{O(b)\text{ consecutive runs of at most } O(H)\text{ steps each}.}                    \tag{1}
\]
The next three sections prove this assertion. In particular the number of **other** additional centers need not be bounded by (1).

## 3. Forming a bipartite graph

Count the two projections separately, fixing for the moment one of the two orientations as the source. For the corresponding projection of each rectangle it suffices to count steps literally containing an additional center. Apart from the first and last full steps, any other interrupted projection is adjacent to such a step since each full step has length at least R on the projection. For each occupied step take one such center and its actual link in \(\mathcal F\). Drop the first and last
\[
                             H_0=100H
\]
steps on each rectangle, paying for two runs per rectangle. Take the earliest remaining occupied step, record its chosen center and link, and cover that step and the next \(H_0-1\) steps (or all those remaining). Repeat on the uncovered remainder. Thus recorded indices in one rectangle are separated by at least \(H_0\) steps. A center at a seam cannot be recorded twice on this list. Enlarge each covering run by one step on each side where available to include the neighboring interruptions.

Each chosen link goes from a point on the chosen projection, called A, to a bin C different from **both** bins of the rectangle. Indeed the target pair is thin, while the rectangle is on a thick pair. Color the b bins independently red or blue, keeping an occurrence if its two rectangle bins are red and C is blue. Each is retained with probability \(1/8\), even when bin roles vary across the list. In each retained list the links used are different: one orientation per rectangle is being counted and one link cannot be counted from both its ends by the colors.

Work separately with occurrences whose source bin precedes its own C in P order and those whose source follows its own C. Make a bipartite graph with one vertex per source rectangle and one per target bin C; each occurrence connects its two indicated vertices. A pair of graph vertices has at most four edges, so keep one per pair. There need not be a common cut. The opposite B projections may be anywhere.

**This simple graph has no cycle of length at most \(2H\).**

## 4. Two switches at each rectangle on a cycle

Suppose a cycle uses j rectangles and j bins C, \(2\le j\le H\). Choose the corresponding \(2j\) actual links in \(\mathcal F\), called stars here. They are mutually private, and their two tips in each C bin have distance greater than \(20r\). At each rectangle let x,y be the two selected tips on A in its oriented order. On both A and its opposite projection B take short-interval boundaries L,R and U,V respectively, in the two increasing orders. In this section R as a boundary means the right end of the local A interval. Require room between L and x, between x and y, and between y and R for one anchor rung in each of these ranges, in increasing order on **both** rails. Make all these choices strictly in the projection interiors. There are at least \(H_0-6\) candidate anchors per needed rung by the removed end steps and recorded index spacing. One may discard the two anchors nearest each prescribed position and use interior rail boundaries just outside the range of remaining anchors. Thus the \(2r\) errors do not change any required strict order. If A is the later rail, simply use its specified orientation.

Select the \(3j\) rungs one at a time so their open interiors miss all stars and previously selected rungs. Each of fewer than \(5H\) old choices rules out at most one by the first meeting test in §1. The P portions used in the rectangles are mutually disjoint by interior placement and are disjoint from every blue target bin.

For the combinatorial test add a formal closing edge between the original P ends. First drop the open portions between the two selected sites in each C bin and between x and y on each A. Insert all \(2j\) stars. We have a union of circuits. The three local connections at each rectangle are
\[
                            Lx,\quad yR,\quad UV.
\]
Here and below an open portion dropped includes its edges but excludes its two named ends. The following four choices are all physically possible. A name in the second column denotes the two ends of a single local path.

| Switches | Three connections | Rungs used |
|---|---|---|
| neither | \(Lx,yR,UV\) | none |
| left | \(LU,xV,yR\) | before x and between x,y |
| right | \(Lx,yU,RV\) | between x,y and after y |
| both | \(LU,xy,RV\) | before x and after y |

For example, for the left switch traverse from L to the first rung and return toward U, then go from x to the middle rung and onward to V. The y-to-R part stays straight. The two rung positions are strictly ordered on both rails. For both switches, restore the interval from x to y, taking the two disjoint outer turns. Each row uses disjoint local paths and visits neither star tip on the other two paths. These local paths need not cover all old sites inside the two short projections.

## 5. Merging the circuits

On the circuits of the initial assignment make a graph with two possible edges per rectangle. Connect the circuit of \(Lx\) to the circuit of \(UV\), and that of \(yR\) to the circuit of \(UV\). Loops may be ignored. This graph is connected. Indeed after identifying according to its edges at each rectangle one can pass from L to R there. Read P so each selected star goes from A to a later C. After the identifications all portions between the gaps in the C bins, including the two outside flanks, are individually connected. At every C gap the portion starting just to its right is connected by the star at that right tip to an A lying strictly earlier. Thus these portions are connected inductively from left to right. No other circuit is possible.

Choose a spanning tree of these edges. Apply the left or right switch corresponding to each chosen edge. More explicitly, process the edges in any order. The next two circuit classes are distinct by acyclicity. At a first switch in a rectangle the two indicated local strands are re-paired crosswise, hence their circuits become one circuit. After a left switch the right switch operates on \(yR,xV\), giving \(xy,RV\); the previously retained \(LU\) stays. The xV strand lies in the class already containing the original UV. The reverse order works with \(Lx,yU\) in the same way. Thus the same merger assertion holds at a second switch. In either order the physical paths are the appropriate row of the table. All switches together give one circuit and removing the formal closing edge yields one genuine simple path with the original endpoints.

The old edge cost lost is at most \(3jg/(100H)<g\), since only one short interval per C bin and two per rectangle are affected. In each C bin the original loss is still more than \(20r\). The stars cost at most \(4jr\) together and all used rungs at most \(2jr\). Hence the path is strictly shorter. This proves the high-girth assertion. In particular it was necessary to merge the circuits before claiming a physical shortening.

## 6. Counting the interruptions

A simple graph on v sites with no cycle through length \(2H\) has \(O(v+v^{1+1/(H-1)})\) edges. For nontrivial average degree prune sites of degree below half the original average and count a breadth-first tree through depth \(H-1\), with no identifications possible. Here \(v=O(b)\) and \(H\ge20\log_2(2b)\), so this is \(O(v)\). The total vertex count over both orders is \(O(b)\), since there are \(O(b)\) rectangles and b bins. Restoring multiplicity four and using expectation over the colors gives \(O(b)\) recorded occurrences in total. Each is responsible for a whole run of at most \(H_0+2\) steps. Including the dropped end runs proves (1). Overlaps between covering runs cause no problem: removing their union leaves at most \(O(b)\) uninterrupted runs.

Only the step count uses this improvement. The center neighborhoods themselves may be kept with no restriction on their positions outside these runs. [Finite checks](expander_channel_check.py) and [receipt](expander_channel_check.txt) exercise the actual switch paths, both merger orders and the connectivity test for interleaved positions of the second rail.

## 7. Refinement only for the girth test

There is a version avoiding any nontrivial bound on the **total** number of initial bin pairs. Start with \(b'\) coarse bins of diameter at most \(g/100\), still with \(g/(Hr)\) sufficiently large, and \(H\ge20\log_2(2b'H)\). The same construction of thick and thin pairs, centers, rectangles and anchors works in §§1–2. Indeed at this stage every reversal uses at most four bin gaps. Thus there are \(O(b')\) rectangles, \(O((b')^2)\) centers, and each thin bin pair still carries at most four representatives.

Refine each coarse bin into \(O(H)\) subintervals of diameter at most \(g/(100H)\) for the **cycle test only**. For example partition at a regular grid with that spacing, with unambiguous assignment of boundary points. If a full step has its two anchor records in different subintervals on either projection, peel that step. There are \(O(b'H)\) such steps: on each projection the indices of subintervals are nondecreasing in the oriented order, and every rectangle is on one pair of coarse bins. Thus the remaining full steps break into \(O(b'H)\) runs with all recorded points in one subinterval on each side. Count interruptions on each of these runs as in §3, dropping \(O(H)\) steps at either end as before. A center just outside a run can only affect the first or last step because of the length R.

Use the coarse bins for the coloring and for the comparison of source and target order. In the bipartite graph use one vertex per **run** and one per target subinterval. There are \(O(b'H)\) vertices and the edge multiplicity is still at most four. All selected operation intervals in §4 are strictly inside the recorded projections of their runs. In particular the lengths used on the two rails are bounded by \(g/(100H)\), including the true anchor tips because we discarded neighboring anchors before selecting and used internal margins. Each target gap is now also that short. Thus §§4–6 give \(O(b'H)\) selected occurrences, and we have covered all interruptions and the extra steps at subinterval changes by
\[
                     O(b'H)\text{ runs of }O(H)\text{ steps}.
\]
No new center or required landing was introduced at any of these auxiliary subdivisions.
