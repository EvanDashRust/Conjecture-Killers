# An exact two-rail normal form and a sharp reversal bound

2 January 2027 UTC. This concerns a different packing from the one in [Vivian 946–948](https://github.com/EvanDashRust/Conjecture-Killers/tree/144b262d6dfe0a72659cff9118d8afb2e2723b14/Research/Erdos64/Vivian_Campaign_2026-12-25). The two actual proper paths must have disjoint **ordinary interiors**. They may have the same starting label, the same final label, or both. This is sufficient for the single-passage placement of V948 and permits an ordinary-separator alternative even for singleton label classes. We obtain a strict bound by using three legal choices of **reversals** on the same shortest path. No analytic assumptions enter.

## 1. The statistic

Work with a finite simple graph on ordinary sites U and two nonempty actual label classes A,B. Use edges touching U only. Crossings are simple paths with first vertex in A, last in B and nonempty open part in U. Let t and p be the minimum and maximum of their prices. Fix a shortest crossing J. Let \(F_o\) be the minimum total cost of two crossings with disjoint open parts, or infinity if absent. If finite,
\[
         \boxed{\quad F_o\le t+p+
                    \max(0,\lfloor(p-t)/2\rfloor-2).\quad}     \tag{1}
\]
One can restrict the graph to any subgraph with the same convention and use its own t and p. In particular when the low hull of [SharpHull](SharpHull.md) contains no crossing above a and admits two such paths, use a instead of p in (1). The conclusion is then a **linear** cost with a smaller coefficient than two on large a.

For the proof only, combine the A ends into one source and B ends into one sink in the test, remembering the actual label of each incidence. Equal incidences can be simplified. Every simple path between these two sites opens to a true crossing at its original labels. Conversely a crossing makes one such path. Pairwise disjointness off these two sites is exactly the condition on the ordinary interiors. We never lift a cycle through a combined site in this proof. No new minimum-order comparison uses the combined graph.

Use J in the combined graph, with positions \(0,\ldots,t\). A bypass is a path between two positions \(\alpha<\beta\) meeting J only there, outside J on edges. It skips the strictly intermediate positions. Its price c has gain \(\delta=c-(\beta-\alpha)\ge0\) by shortestness. A cover means a family whose skipped intervals contain every internal J position. Require bypass open parts disjoint from each other. The ordered family is called irredundant if none can be dropped and still leave a cover.

## 2. The cost of an optimal cover

For an irredundant cover, the left ends and the right ends increase strictly, as containment would be redundant. The first left end is zero and the last right end t. For adjacent records
\[
                \alpha_i<\alpha_{i+1}<\beta_i<\beta_{i+1}.
\]
Otherwise \(\beta_i\) would be uncovered. Also \(\beta_i\le\alpha_{i+2}\), since strict overlap of the outer two would cover every position of the middle one. Thus one can use the odd bypasses in place of their forward J intervals, leaving the rest on J. Independently do the same on the second path using the even bypasses. Their ordinary sites are disjoint, since each internal rail position is skipped on at least one path, and the open bypasses are all private. This is a true pair of crossings. The sum of prices is \(2t+\sum_i\delta_i\).

Conversely take any two crossings with disjoint ordinary interiors and split at J visits. For every internal J position one path avoids that position. A successive pair of recorded coordinates on that path straddles it, so the bypasses cover. All their open parts are disjoint by the original choices. Taking absolute coordinate displacements on each path costs at least t. The sum of its gains including zero on rail steps is the path price minus this total displacement. Thus the total pair price is at least \(2t+\sum\delta_i\), even before we reduce to an irredundant subfamily. The reductions only drop nonnegative gains.

It follows that
\[
                     F_o=2t+\min_{\rm covers}\sum_i\delta_i.   \tag{2}
\]
Moreover **every** minimum pair visits J in increasing order, since otherwise its total displacement would exceed \(2t\). With fewest off-J edges as a further tie-break, the minimum pair has no redundant bypasses, including zero-gain ones. These assertions concern actual unit edges. When a true starting label is also the starting label of J, the comparison uses the combined root only as a bookkeeping endpoint.

## 3. Three choices on the original rail

Use a minimizing irredundant cover with q records from (2). Write
\[
            o_i=\beta_i-\alpha_{i+1}\ge1,\qquad
                 O=\sum_{i<q}o_i .
\]
Choose any subset of records containing no three consecutive indices. Each singleton run is installed forward. For a two-record run use the first bypass, traverse J **backwards** from \(\beta_i\) to \(\alpha_{i+1}\), and use the second bypass. The cost above the replaced interval is exactly
\[
                       \delta_i+\delta_{i+1}+2o_i .
\]
This is a simple physical path. The backwards part lies strictly inside J. Different runs occupy intervals with disjoint open spans by the two-apart property, and the open bypasses are disjoint. All changes of original endpoint labels occur just at the initial or final step.

Omit one residue class of indices modulo three at a time, using the other two. In the three resulting crossings every gain occurs twice, and each adjacent reversal once. Each crossing has price at most p. Hence
\[
                  2\sum_i\delta_i+2O\le3(p-t),\qquad
                  F_o\le2t+\lfloor3(p-t)/2\rfloor-O .          \tag{3}
\]
When \(q\ge3\), \(O\ge2\). At \(q=1\) use its sole crossing, giving \(F_o\le t+p\). At \(q=2\) use both and get \(F_o\le t+p-2o_1\). This proves (1).

In fact if \(\beta_i<\alpha_{i+2}\) throughout, **all** the consecutive reversals can be used in one crossing. The backward rail pieces are then vertex-disjoint and avoid all later joins. This gives \(F_o\le t+p-2O\). To force the worse coefficient some equality \(\beta_i=\alpha_{i+2}\) is necessary, not just interleaving of adjacent spans.

## 4. Consequences in the common-gap setting

Use a threshold a in SharpHull so every low-hull crossing costs at most a. In the induced low test the existence of an ordinary-disjoint pair is equivalent to absence of a single compulsory ordinary site, by vertex Menger in the combined graph. Accordingly either there is such a pair in the actual graph with total price bounded by (1) at a, or **one ordinary site is on every low crossing**. This holds even when there is only one true terminal in each class. No omitted high terminal is counted as an ordinary site.

When all crossings are in the test, the absence of such a pair gives the ordinary separating chain of [V949](https://github.com/EvanDashRust/Conjecture-Killers/blob/c14cf5ef0bcd943751ece9aa009ff6938730ecf7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-949.md), also for singleton classes. Otherwise the compulsory site need only hit the low list. With two proper rails disjoint off their original labels, each of the placements in V948 §1 still works. In particular two ordinary points on different rails use one **A prefix** and one **B suffix**, whose old label endpoints differ even if both rails share their starting or final label. For two points on one rail use its outer flanks. At an old end choose a flank to the other color. These operations yield a single true crossing and never identify real labels used by an exterior bank.

Equation (1) gives no numerical upper bound for the minimum total cost when the two routes must also use **different true labels on each side**. Even the finiteness can change. A second bypass starting at the actual initial label of J can follow a first one changing that label in the formal graph of V946. A reversed rail arc then visits the old initial label internally, which is inadmissible. The open-part formulation is essential.

## 5. A sharp three-bypass example with surplus two

Let \(r=2^k+2\) for \(k\ge5\). Use five ordered sites \(0,1,2,3,4\) and consecutive J lengths
\[
                             r,\ 1,\ 1,\ 4r-1 .
\]
Give the bypasses \(02,13,24\) lengths \(2r+1,r,5r\), respectively. All routes are subdivided with fresh internal sites. Take 0 and 4 for the terminal labels. The actual values are
\[
                 t=5r+1,\qquad p=7r+1,\qquad F_o=13r .
\]
Indeed the two bypasses at indices one and three meet at site 2. The three gains are \(r,r-2,r\), the two overlaps one each. The only disjoint pair uses 024 and 0134. Its cost is \(13r\), equal to (1). Taking all three in order with reversals would repeat site 2. The cycle prices are \(3r+2,4r+2,13r,r+2,10r,9r\), none powers.

For a wide real bank take \(T=128\cdot2^k,\ u=T-p-1,\ l=(u-2)/2\). Make an exterior series of l blocks as in SharpHull §4, one pentagon and otherwise triangles with adjacent contact sites. Thus every price in \([l,u]\) occurs, with surplus two. The least total price \(t+l\) exceeds \(T/2\) and the greatest \(p+u=T-1\). Internal cycles of the exterior are odd. This graph is genuinely dyadic-free. The ordinary degrees along the long subdivisions are low. The example certifies sharpness of the graph inequality with the exterior price restriction, not a minimum obstruction.
