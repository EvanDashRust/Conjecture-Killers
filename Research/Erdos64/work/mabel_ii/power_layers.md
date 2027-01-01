# A square-root logarithm for power ears with repeated ends

1 January 2027 UTC. This improves the loss \(\log n/\log\log n\) in [repeated power rank](../astra63/repeated_power_rank.md) and in particular removes the host length from the [separate price-group bound](power_groups.md). A normalization by terminal savings is followed by a directed graph on the spans. In long directed paths it is the number of possible **left tips** that decreases at every prescribed price. No separation at the right tips is needed.

## 1. Result

In a finite simple graph without a dyadic cycle take a longest simple path P between its prescribed endpoints. Take n private ears with **different left tips**, allowing arbitrary repetitions on the right. The open ears are disjoint from P and from one another, and no edge is shared. Use one price \(p_i\in\{1,2,4,8,\ldots\}\) per ear, a unit being a chord. Write K for the set of savings in length from P on all simple paths between its endpoints in this union and \(q=|K|-1\). Then
\[
                           n=O\big(q\sqrt{\log(2+n)}\big).                  \tag{1}
\]
The same bound holds with the number of **distinct endpoints** as n for a family with repeated starts too. Keep one per different left tip or one per different right tip, whichever has more, and reverse P if necessary. No comparison at a minimum order is needed. The proof uses the unequal-power estimate at one cut. It is a written argument. In particular (1) still loses a factor over [the matching bound](../astra63/power_matching.md).

## 2. Reduction and good left tips

Keep at least a quarter by two-coloring the tips, requiring the left tip of each retained ear to be red and its right tip blue. Use n of the original family as a uniform upper bound hereafter. On **any** nonempty subfamily of these retained ears write t for its size, K and q temporarily for its own savings set and count, M for the largest saving and g for the gcd of all savings. Set \(g_0=g/\gcd(g,2)\). We will show
\[
                         t\le C\sqrt{\log(2+n)}\ M/g .                     \tag{2}
\]
With \(x_i<y_i\) the endpoints on P, let \(I_i=[x_i,y_i]\), \(l_i=y_i-x_i,\ s_i=l_i-p_i\). The \(s_i\) are positive multiples of g, by longestness, simplicity and exclusion of the cycle of length \(2p_i\). Also \(q\le M/g\). For any two strictly crossing spans, \(x_i<x_j<y_i<y_j\), use the first ear, go backwards from \(y_i\) to \(x_j\) on P, and take the second ear. This gives
\[
                          s_i+s_j-2(y_i-x_j)\in K .                        \tag{3}
\]
In particular the overlap is at most \((s_i+s_j)/2\).

Apply [the divisor reduction with ties](../astra63/repeated_power_rank.md#a-divisor-bound) through the construction of the separated left tips. Here are the details of what we need.

* Any family with no strictly crossing triangle has at most \(5q\) members. Order tied right ends by decreasing left tip to preserve the circle graph. Use [Kostochka's five-color theorem as recalled by Kostochka and Milans](https://kostochk.web.illinois.edu/docs/2016/book13-m.pdf#page=2) and the laminar saving count in [power groups §1](power_groups.md#1-a-range-at-one-cost). The latter adds one for each enclosing power because the price cannot already be realized inside its own span by the children. At a repeated end the comparison is between two different paths to that one end. No path visiting that end twice is used.
* First remove \(p_i\) not divisible by \(g_0\), at cost at most \(5q\). Indeed three strict crossings force both endpoints of the middle ear into the same residue modulo \(g_0\) by (3), and \(g\mid s_i\). Group the rest by strict crossings or shared tips. All endpoints of one component are congruent modulo \(g_0\). One representative per component is noncrossing, so there are at most q components. Drop the ears whose **left** tip is an extreme of its component, at most \(2q\) more. All surviving left tips are now separated by at least \(g_0\), even across components. In fact, as in [the gap proof](../astra63/power_matching.md#2-laminar-and-modular-reductions), the endpoints of either other connected drawing lie in a single circular gap. Distinct components' hulls are disjoint or nested with no outer tip strictly inside an inner hull. Each remaining left tip has endpoints of its own original component at least \(g_0\) away to either side.

Call the ordered set of surviving left tips B, and \(r(J)=|B\cap J|\) on any real interval J. Write \(r_i=r(I_i)\). Use the measure \(\mu\) on P whose cumulative total at a site is the maximum sum of \(s_i/g\) over pairwise disjoint closed spans ending at or before that site. This is nondecreasing, of final value at most \(M/g\) by simultaneous disjoint changes on P. Also \(\mu(I_i)\ge s_i/g\), by adjoining i to choices strictly before \(x_i\).

For \(0<\epsilon\le1/128\) remove tips in B lying in any interval with \(\mu(J)>\epsilon r(J)\). The number lost is at most \(2M/(\epsilon g)\) by a minimal cover of the bad tips from such intervals, of depth at most two. Keep the set B unchanged for measuring r. On the remaining good ears
\[
                s_i/g\le\epsilon r_i,\qquad
                r_i\ge1/\epsilon,\qquad
                   p_i\ge g r_i/3,\qquad s_i\le 3\epsilon p_i .         \tag{4}
\]
Indeed \(l_i\ge g(r_i-1)/2\) by the left-tip separation.

## 3. An orientation and a contraction at a single specified power

On the good ears put an arrow \(i\to j\) when their spans strictly cross and \(l_i\le2s_j\). Thus \(p_i\le6\epsilon p_j\), so powers increase strictly. Every crossing triangle contains such an arrow. In order of left tips, summing the two consecutive instances of (3) gives \(2p_{\rm middle}<s_{\rm first}+s_{\rm last}\), since the sum of the two overlaps exceeds the middle length. Thus \(p_{\rm middle}<\max(s_{\rm first},s_{\rm last})\), and \(l_{\rm middle}\le2p_{\rm middle}\). The full power price of the selected outer ear may be much larger than the actual savings tested in this step.

Fix a real interval J and one price \(p_i=p\). Consider all good ears at that price with \(I_i\subseteq J\). Split their left tips into bins of length \(p/4\) on the line, using half-open bins. In each occupied bin take a representative j of largest saving. Then **all** these ears of that bin have their left tips within \(s_j\) of \(x_j\), and their right tips within \(2s_j\) of \(y_j\). Indeed in increasing start order right tips cannot strictly increase, since a crossing would have overlap at least \(3p/4\), contrary to (3)–(4). Thus the difference of any two left tips is at most the difference of their savings at this common power. Ties are allowed here.

Every immediate predecessor of one of these ears has length at most \(2s_j\) and contains one of its endpoints. Therefore the two intervals
\[
              J\cap[x_j-4s_j,x_j+4s_j],\qquad
              J\cap[y_j-4s_j,y_j+4s_j]                                  \tag{5}
\]
contain all the candidate starts in this bin and separately the **whole spans** of all their immediate predecessors whose spans are inside J. For a predecessor one of the two intervals suffices. The r counts of the two intervals together are at most \(34s_j/g\), by separation and \(s_j\ge g\). Summed over bins, the r counts are at most
\[
                             C_1\epsilon\, r(J),                          \tag{6}
\]
for example \(C_1=400\). Indeed (4) gives \(s_j/g\le\epsilon r_j\), and the representative spans of length at most \(2p\) inside J have multiplicity at most ten since at most one starts per bin. Condition (6) is independent of how many other arms use a right tip.

## 4. Counting long paths of arrows

In applying (6) recursively, it is essential to keep all the required earlier spans inside the current interval. A two-step neighborhood of an endpoint could otherwise leave the first intervals in (5). Use instead intervals of radii **\(6s_j\)** there throughout, still with an absolute \(C_1\), say 600. If the first reverse step makes an ear h a predecessor of an ear i in that bin, its span lies within \(2s_j+2s_j\) of one indicated endpoint of j. All earlier spans in a reverse chain are reached by successive strict overlaps and have total length at most
\[
              2s_j\sum_{d\ge1}(6\epsilon)^d < s_j .
\]
Here \(l_{\rm previous}\le 2s_{\rm next}\le 6\epsilon l_{\rm next}\). Thus one of the enlarged intervals contains **all** earlier spans of that chain, whenever they lie in J. Each interval has r-count at most \(25s_j/g\), so the stated coefficient still works.

For any specified increasing sequence of a powers, the number of possible **initial ears** of directed paths with precisely these vertex prices, whose spans are all in J, is at most
\[
                              (C_1\epsilon)^a r(J).                       \tag{7}
\]
For a single power count the different left tips covered by (5). For a longer sequence, group the final ears in their bins, then apply induction for the earlier powers inside the enlarged intervals. Sum the bounds by (6). This is a count of starting ears only. A charge per possible choice of all succeeding ears would not follow.

On a path of \(a+1\) vertices, all but its last price belong to \([g/3,2\epsilon gn]\), by (4) and the next arrow. Thus these first a prices have at most \(L=\lceil\log_2(8n)\rceil\) possible powers. Ignore the restriction on the final vertex. On taking \(J=P\) in (7), at most
\[
                  |B|\binom La (C_1\epsilon)^a
                           \le |B|(eLC_1\epsilon/a)^a                     \tag{8}
\]
ears can start such a path, with zero count when \(a>L\). Take \(a=\max(2,\lceil 4 e C_1\epsilon L\rceil)\). Discarding those ears loses at most \(t/4\). Color each remaining vertex by the maximum number of vertices of a directed path starting there in the remaining graph. There are at most a colors and every arrow has different endpoint colors. By §3 each color has triangle-free crossing graph, so has at most \(5q\) members. We obtain
\[
                  t\le 7q+2M/(\epsilon g)+t/4+5a q .
\]
Taking \(\epsilon=1/(128\sqrt L)\) proves (2).

## 5. Ordinary cardinality

The [two-rail cut theorem](../astra63/power_rail_count.md#1-statement-and-the-only-pair-test) bounds the ear count straddling any one cut in every subfamily by \(O(q)\) for the **ordinary prices of that subfamily**. The different left tips and possibly repeated right tips have the required endpoint roles. Use (2) and this cut bound in [the two-halves induction](../astra63/power_ear_count.md#the-two-halves) on the retained family with n fixed. In detail take a smallest violation of \(t\le C'\sqrt L\,q\) with \(C'\) large. Cut at the median left tip. After the cut loss each half has at least \(.49t\) surviving ears. Their two savings sets add into K. If the smaller-maximum set lies in the stabilizer of the sum modulo the larger maximum, then its gcd divides out at least the period spacing in the sense that all its members are multiples of that spacing. The size of the stabilizer is at least its maximum divided by that spacing, and (2) bounds its ear count by \(C\sqrt L\) times that size. This contradicts the choice of \(C'\) since K has at least that many nonzero savings by the translated-residue count there. Otherwise [Kneser's theorem](https://arxiv.org/abs/1303.3539) gives at least the first excess count plus \(3/2\) times the second, contradicting minimality since \(2.5\cdot .49>1\). Restore the initial factor four. This proves (1).

[Finite checks](check_layers.py) with [receipt](check_layers.txt) enumerate simple cycles and terminal paths by weighted edge IDs, including 14,279 small configurations with tied ends. The separate stress family has directed paths through as many as 18 different powers and tests the nested endpoint containment and the two-price inequalities only. No longest-path or dyadic certificate for that stress family is used.
