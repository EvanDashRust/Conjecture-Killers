# A linear total return budget for a positive density of contacts

30 December 2026 UTC. This is a finite extension of [Vivian 541](https://github.com/EvanDashRust/Conjecture-Killers/blob/5b1b33a6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-541.md) and [its addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/5b1b33a6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-541-addendum.md). The return resources can have different diameters with no restriction on their ratios. The tree version permits arbitrary overlaps outside the path supports. One resource may be a single arbitrarily high-degree hub. No graph-order comparison is needed.

## 1. The estimate

Use the path with independent two-unit switches and regular contact positions of [the common-diameter result](switch_hub_load.md#1-actual-data-and-conclusion). Recall the exact requirement. The assigned positions have distinct integer coordinates x on a midpoint axis of length L, and an individual parity bit at each position. Between any two assigned positions the physical path system gives all prices in one parity class within a radius at least their coordinate distance divided by A of that distance, for fixed \(A\ge1\). The parity is the sum of the bits at the two ends. Prices on disjoint sections are simultaneous. In the switch path this is the actual lower-price parity and the radius is the number of intervening switches.

Assign each of t distinct positions to one resource y. For any two of its assigned sites a private return of length at most \(H_y\ge1\) is available between them. The interior and edges of a return miss the entire path system. Its parity is the sum of fixed endpoint bits for that resource. A tree with the assigned leaves at pairwise distances at most \(H_y\) works. The supports for **different** resources are disjoint. No two returns at a given resource are required simultaneously. All cycles described below are in a finite simple dyadic-free physical graph.

Write \(n_y\) for the number of contacts assigned to y, and \(Z=\sum_y H_y\) on the nonempty resources. There is a constant \(C_A\) such that
\[
       \sum_y n_y\log_+\!\left(\frac{n_y}{H_y}\right)
                           \le C_A (1+L).                       \tag{1}
\]
Here \(\log_+ u=\max(0,\log_2 u)\). Consequently, by convexity,
\[
        t\log_+(t/Z)\le C_A(1+L),\qquad
        t\ge\delta(1+L)\ \Longrightarrow\
                    Z\ge 2^{-C_A/\delta}t .                    \tag{2}
\]
There is no factor for the number of price ranges or the overlap of the resource spans. On several disjoint path systems one can sum (1) using the resource count on each separate system. When their supports are private for joint use this does not automatically allow charging the same y just once across different systems. The [fixed H argument](switch_hub_load.md) has a better exponent for sparse contacts at one common cutoff.

Give each contact a phase, the sum of its path parity bit and its resource parity bit modulo two. A shortcut joins two contacts in the same resource and phase. It preserves the parity of the original section. We use the one-resource estimate of Vivian 541, recalled in [the bin argument](switch_hub_load.md#2-thinning-at-a-scale-r). On any interval of length d at least \(H_y\) the number of contacts of y is
\[
                  O_A\left(d^{1-\alpha}H_y^\alpha\right)        \tag{3}
\]
with \(\alpha=\alpha(A)>0\). This needs only one return at a time.

## 2. What a single enclosing shortcut forbids

Put \(\theta=\epsilon=1/(100A)\). Call a shortcut cheap when its span d on the midpoint axis is at least \(H_y/\theta\). Suppose a cheap shortcut of label z spans an interval I of length w. Inside I select pairwise disjoint **closed** cheap shortcut intervals of lengths at most \(\epsilon w\), using distinct labels and not z. Then
\[
                       \sum_{\text{selected }J}|J|<3w/4.       \tag{4}
\]
Here and below lengths and measures are real axis lengths. The positions themselves are integer sites.

To verify (4), use the z return to close the section of the path on I. Replace the selected intervals by their chosen shortcut returns, one at a time in any order. Every stage gives a simple cycle and its price has even parity. Indeed the unaltered gaps join regular positions, the replacements respect the parity of the sections they remove, and all used labels are distinct. All choices on the unaltered gaps remain simultaneous. If v is their total midpoint length, the cycle's center lies in \([v,v+2\theta w]\). Its attainable prices include all even integers within \(v/A\) of that center, since the gap progressions add. The center drops by at most \(\epsilon w\) at a step.

Take a power D in \((w/3,2w/3]\). This is a dyadic since \(w\ge100\). If the selected length were at least \(3w/4\), the center would start above D and end below D. At its first crossing the new center is within \(\epsilon w\) of D, with \(v\ge w/3-\epsilon w-2\theta w>w/4\). This gives a genuine dyadic, proving (4).

## 3. Counting contact scales

For a contact x count one incidence \((x,r)\) for each dyadic scale \(r=1,2,4,\ldots\) at which it has a cheap shortcut of length in \([r,2r)\). Retain just one such interval as its witness, chosen arbitrarily. It is immaterial if both endpoints use the same interval as a witness. We prove that the total number of these incidences is \(O_A(L)\).

In any working interval, order the witnesses entirely inside it by decreasing length. Greedily select disjoint closed witnesses. Every unselected witness meets an earlier selected one at least as long. Either it is contained in one of the selected parents I or it crosses an endpoint of such a parent and has length at most \(|I|\). In the crossing case its x site is within \(2r\) of that endpoint. There are \(O(r)\) integer sites there and at most one incidence per x at scale r. Summing the dyadic r through \(|I|\) charges \(O(|I|)\) per parent. Touching an endpoint without containment has the same bound.

It remains to process one parent I, of length w, with its contained witnesses. The estimate will consist of \(O_A(w)\) incidences paid here and recursion on disjoint subintervals of total length at most \(25w/32\).

### The uncovered length

Among all families permitted in (4) maximize total covered length. This optimization uses **all** eligible shortcuts, even those not chosen as witnesses. For each selected resource y let \(l_y\) be its selected length. Use \(l_y=0\) for all other resources. Let U be the uncovered part of I. Put \(\xi=1/64\) and take O to be the union of all intervals in I whose uncovered fraction is strictly below \(\xi\). We can equivalently take relatively open intervals of positive length, by slightly enlarging any qualifying interval within I. In particular every selected shortcut interval belongs to O in full.

Then
\[
                |O\cap U|\le2\xi w,\qquad |O|\le25w/32.         \tag{5}
\]
Every finite union of the defining intervals has a subcover of multiplicity at most two. In an inclusion-minimal cover none contains another, and a middle interval of three meeting at one point is redundant by ordering their left and right endpoints. Summing uncovered lengths and exhausting the open union proves the first estimate. The second uses (4).

Recurse only on witnesses contained in single connected components of O. There are only finitely many components with witnesses. Any other witness I' in I satisfies
\[
                            |I'\cap U|\ge\xi|I'| .             \tag{6}
\]

### The incidences paid at this stage

First pay all witnesses above \(\epsilon w\), at cost \(O_A(w)\) by the number of scales and sites. Pay all witnesses of the parent label z. By (3) and the cheap length threshold these cost at most
\[
        O_A\left(w^{1-\alpha}H_z^\alpha
                            (1+\log_+(w/H_z))\right)=O_A(w).
\]

Consider a remaining witness I' in (6), of length d in \([r,2r)\). If either end belongs to a selected J with \(|J|\ge\xi d/4\), the witness meets the boundary of J, since it is not contained in O. Its x site lies within \(2r\) of that boundary. Charge \(O(r)\) sites per scale as in the parent selection, this time up to \(4|J|/\xi\). The total is \(O(w)\) by disjointness.

For every remaining witness of label y we have
\[
                         l_y\ge\xi d/2 .                       \tag{7}
\]
Indeed replace all intersected selected intervals and the possible old selection of y by I'. On I' itself the coverage gained is at least \(\xi d\). Beyond its two ends the intersected intervals cost less than \(\xi d/2\) together. Losing the old selection of y costs at most \(l_y\) extra. This proves (7) by optimality. In particular y was selected. Any selected interval containing the x site of this witness has length at most \(l_y/2\).

Fix y, one phase and a cell of a partition of I into \(O(1/\epsilon)\) intervals of lengths at most \(\epsilon w\). We claim all the remaining x sites of this kind lie in at most three intervals of length \(O(l_y/\xi)\).

* If two such x sites are not both in the same connected component of O, the interval between them has uncovered fraction at least \(\xi\). If its length is below \(H_y/\theta\), it is already at most \(l_y\). Otherwise that interval is itself an eligible candidate for the optimization. The ends meet selected intervals costing at most \(l_y/2\) apiece. The replacement argument therefore bounds the distance by \(2l_y/\xi\). If two sites in different components exist, every further site is close to at least one of these two. A site outside O is close to all the others by the same argument.
* If all these x sites are in one component of O, each has its own witness leaving that component, of length at most \(2l_y/\xi\) by (7). They are therefore near one or the other endpoint of that component.

This proves the claim without assuming a single uncovered site at the witnesses' ends. By (3) there are \(O_A(l_y^{1-\alpha}H_y^\alpha)\) such x sites over all cells and phases. For each, (7) and the cheap condition permit only \(O_A(1+\log_+(l_y/H_y))\) scales. The product is \(O_A(l_y)\). Summing over selected labels costs \(O_A(w)\), as required.

The total input length at the next recursion level is at most \(25/32\) of this level's input length, since parents in one working interval are disjoint. Start with the whole axis and sum the geometric bound. This proves the incidence count.

## 4. The entropy lower bound

For one label y and one phase, let n be its contact count. Starting with this set, whenever its diameter d exceeds \(2H_y/\theta\), divide its convex hull into eight equal subintervals, assigning boundary points uniquely. Recurse on the nonempty parts. Every contact in the parent has a mate at distance between \(d/2\) and d, using a farther endpoint. This counts an incidence at some dyadic scale greater than \(d/4\). At a descendant the diameter is at most \(d/8\), so all these incidences on one branch are distinct.

Each leaf has at most \(2H_y/\theta+1\) integer sites. In a tree of arity at most eight with this bound b on leaf multiplicity, the mean depth of a uniform contact is at least \(\log_8(n/b)\). Indeed assign leaf weight \(8^{-\text{depth}}\); these sum to at most one. Averaging the weights over the contacts gives at most \(b/n\), and convexity gives the claim. Thus the incidence count dominates \(n\log_+(n/H_y)/3-O_A(n)\). Sum over both phases and all resources; splitting into two phases costs at most one additional bit per contact. Since \(t\le L+1\), the count in Section 3 proves (1) and (2).

This argument uses the actual disjoint return supports in (4). It does not sum contacts on resources that could interfere at internal vertices. The conclusion concerns the summed return diameters, not the price of the longest incident slot when a shorter choice is possible.

## 5. Overlapping trees

The **second** estimate (2) holds with the same form after changing the constant if the resources are arbitrary trees as in Vivian 541, even when they intersect away from the switch bank. Retain every position under just one assignment. Prune each tree to the smallest subtree spanning its assigned leaves. For singleton assignments keep only the marked site. The pruned tree has diameter at most \(H_y\) since its leaves are among the assigned sites. Its only contacts with the path system are those assigned sites, all leaves.

Group intersecting pruned trees by connected components of their union. In a group the distance between any two vertices is at most the sum of its constituent \(H_y\), by using a simple chain of intersecting trees. Take a breadth-first spanning tree in each group. Its diameter is at most twice that sum, the assigned leaves are still leaves, and all the new trees are disjoint. Apply (2) with total budget at most \(2Z\). This argument proves a demand on the original total, without asserting the individual entropy sum (1) in the original overlapping groups.

[Finite controls](check_switch_hub_entropy.py) and [receipt](check_switch_hub_entropy.txt) test the interval exchanges, occupied-gap placement, elementary scale count and crossing margins. The recursive proof is not machine-certified.
