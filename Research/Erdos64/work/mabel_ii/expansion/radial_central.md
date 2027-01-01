# A global short-ear subgraph and the terminal tail

1 January 2027 UTC. This sharpens [the central gap calculation](central_gap.md) for **all** adjacent physical terminal prices. The extra input is the same [finite site-deficit theorem](../../astra63/site_deficit.md), including its computational dependencies. No path-packing exponent, asymptotic margin or degree cap is needed.

## 1. Result

Use a 2-connected simple dyadic-free graph G of order strictly below the one-defect comparison N, with distinct terminals. Every other site has degree at least three with e possible additional bivalents, \(e=0\) or 1. Given any successive actual simple terminal prices \(a<b\), let P be the maximum such price and put
\[
                W=P-b,\qquad g=b-a,\qquad H=P-a.
\]
Then
\[
            \boxed{P\le 2a+3W+2+2e.}                             \tag{1}
\]
The [block version in §5](#5-removing-the-additive-two-with-the-block-estimates) gives \(P\le2a+3W+2e\). At \(W=0\) retain the stronger \(P\le2a+e\) of [the top-gap argument](central_gap.md#2-a-top-gap-costs-at-most-the-lower-price-up-to-one-defect). The new estimate reduces the coefficient of W. In particular the lower-price and upper-tail charges for arbitrary adjacent pairs are both linear with fixed evaluated coefficients.

Fix a longest simple terminal path Q on positions \(0,\ldots,P\). Assume \(H>2W\), since otherwise \(P\le a+2W\). A proper Q-ear of span s and price r has \(r\le s\) and either \(s-r\le W\) or \(s-r\ge H\), by substitution. Include chords. Retain a chord if its saving is at most W. Retain a component off Q, with all its real Q incidences, if **every** clean ear through it saves at most W. Use the original Q edges. Call a Q position active if it has an incidence to a retained component or a retained chord. Let F denote the number of Q edges with **both** ends active, and f the number of extra bivalents among the retained open components. The same conclusions hold when adding the edge between the terminals if absent makes the graph 2-connected. Use that completion only to obtain two distinct contact approaches to Q. Such approaches stop at Q and cannot use the added terminal edge. The key estimate is
\[
                  \boxed{F\le 2W+\lfloor3f/2\rfloor.}           \tag{2}
\]

## 2. All retained terminal paths stay above the gap

In fact **every** simple terminal path using Q, retained chords and retained open components has length at least \(P-W\). Take one candidate path. Split it at successive Q visits. Keep its actual off-Q ears as individual paths with **disjoint open vertices**, together with the chords used. Starting with Q alone, add these individual paths one at a time, keeping only the listed edges. No other incidences in an off-Q component need be present. At one step the shortest terminal distance decreases by at most the saving of this one ear. Indeed a shortest path using it traverses it in full, as all open vertices are new. Replacing it by its original Q interval gives a walk in the preceding graph of cost increased by just its saving. Erasing loops gives the distance comparison. The walk is used only for this inequality.

Consequently the successive shortest distances start at P and fall by at most W each time. Every distance is the length of one genuine simple path in G. A first step below \(P-W\) would have price at least \(P-2W>P-H=a\), impossible. The final distance is at most the length of the candidate. This proves the claim without any assumption on the order of the candidate's Q visits or the number of visits in one component.

The same shortest-distance argument works if the starting path has arbitrary high price \(B\ge b\), with \(B-a>2(B-b)\), and retains chords and components with maximum saving at most \(B-b\) from that path. Lengthening ears cannot reduce the shortest distance. In particular **any** exact price-b path becomes a geodesic after omitting every chord or component with a shortening ear. This statement concerns that new subgraph only. The active-edge estimates below use the actual longest Q.

## 3. Removing long inactive runs

If fewer than two positions are active, (2) is immediate. Otherwise take their extreme positions \(x<y\), put \(D=y-x\), and use just \(Q[x,y]\) with all the retained components and chords. The resulting graph J is connected and every x,y passage extends simply to the two original ends with the old Q tails. Thus by §2 its terminal prices are in \([D-W,D]\). Its two terminal degrees are at least two. Each internal active Q site has degree at least three. Each internal inactive Q site has degree two, and off Q the only possible low sites are the f exceptions.

Between successive active positions at distance \(d\ge2\) there is a run of \(d-1\) inactive internal sites. Call its whole path of d edges a gap segment. The different segments share at most endpoints. They account for exactly \(D-F\) edges.

For a segment with \(d\ge4\), delete all its open vertices if x,y stay connected. Do this sequentially, retaining only the component containing x,y after each successful deletion. The two endpoints of the erased segment are the only possible sites of that surviving component which lose incidences at this step. A segment already lost in its entirety requires no action. Indeed each unprocessed segment still lies wholly in one component until it is tested, since the open vertices of another segment cannot meet it. Any long segment retained because its deletion disconnects x from y remains compulsory on every x,y path, and is traversed in full. Further deletions preserving x,y connectivity keep this property.

In the final connected graph split at these compulsory long segments. Their edges are bridges separating x from y. Removing their open parts and the segment edges leaves ordered components joined consecutively by these paths. For the price comparison use the two successive terminals of each remaining component, taking x or y at the free ends. Coincident terminals have fixed contribution zero. Each other component contributes its actual minimum and maximum independently, because these are components after removal of the separating bridges and the chosen open bridge paths are disjoint. Every combination gives a single simple x,y path. Write L for the sum of lengths of the compulsory long segments.

Denote the sum of the site deficits of the nontrivial component tests by k. A terminal is charged below degree two and a nonterminal below degree three. Apart from the f exceptions, the total charges satisfy the following ledger.

* Each kept segment of length \(d=2,3\) costs at most \(d-1\) in k from its open sites.
* Each successfully deleted long segment costs at most two in k from the lost end incidences.
* Splitting at a compulsory long segment costs no further deficit. An internal active site losing one such incidence becomes a terminal, lowering its required degree by one. If it loses two, the successive terminals coincide and this test is omitted. The same omission applies at x or y if the first or last compulsory segment starts or ends there.

All comparisons are in actual connected subgraphs of strict order below N. If d and p now denote the least and greatest x,y prices after the deletions, applying the finite site-deficit inequality in the nontrivial components and summing gives
\[
             D\ \ge\ p\ \ge\ 2d-L-\lfloor3k/2\rfloor
                            \ \ge\ 2(D-W)-L-\lfloor3k/2\rfloor .
\]
Here we dropped the additive one from each nontrivial test. A short segment pays for its own deficit since \(3(d-1)/2\le d\) for \(d=2,3\). A deleted segment pays at most three using its length at least four. Mandatory segments pay exactly their length into L. Thus
\[
         L+\lfloor3k/2\rfloor\le D-F+\lfloor3f/2\rfloor .
\]
Substitution proves (2). No path uses a shortcut replacing a deleted long segment by a fictitious edge.

## 4. Counting the middle

It remains to consider \(P\ge2a,\ H>2W\). The integer middle from a to \(P-a\) has \(P-2a\) edges. No crossing chord can touch it. By [the two-ear reversal and four-leaf tree](central_gap.md#1-a-purely-geometric-statement), all middle sites touching a crossing component lie in one window of span at most W. Thus at most \(W+2\) middle edges can be incident with any of those sites. Outside these sites every middle position is active unless it is an extra bivalent on Q. This costs at most \(2(e-f)\) further edges. Therefore
\[
                P-2a\le F+W+2+2(e-f)
                         \le3W+2+2e .
\]
This proves (1).

## 5. Removing the additive two with the block estimates

The block versions behind the site-deficit input give the stronger all-gap conclusion
\[
               \boxed{P\le2a+3W+2e.}                            \tag{3}
\]
Here are the details. The graph Y of §2, retaining the whole Q, is a chain of blocks including bridges. Every retained component has at least two contacts by 2-connectivity, using the terminal completion if necessary. Every vertex in it lies on a clean passage between distinct contacts, by disjoint approaches from that site to Q stopped at first hits. These approaches never need the completing edge. Hence every vertex of Y lies on a simple passage between the original terminals. This implies the chain assertion by the block tree. In particular Q traverses every block. Every retained non-Q incidence at a Q site is on a cycle by going through the connected component to another contact, or by closing the chord. A Q position internal to a nonbridge block with no third incidence is bivalent there and **inactive**. All nonbridge **ends** on Q are active, while an internal position in such a block is active exactly when it has degree at least three. No active site is internal to a string of bridges.

For each nonbridge block let D be the price of its Q passage and \(\sigma\) its saving down to the shortest passage. Its maximum is D by longestness of the entire Q and the block chain. The sum of these savings is at most W by §2. Write t for the number of inactive positions strictly inside its Q passage and r for the number of runs of these positions. Its number of internal bivalents is \(k=t+f_i\), with \(f_i\) counting the extra bivalents off Q in this block. Indeed all block incidences are retained at interior Q sites and at off-Q sites, and at the latter the original G stars are present. The block ends are the two terminals of its price test. By [the zero-spare estimate](../../astra63/detour_margin.md), [one-spare estimate](../../astra63/spare_detour.md) and [many-spare estimate](../../astra63/two_spare_detour.md), all at the block's strict order,
\[
                 D\le 2\sigma+h(k),\qquad
          h(0)=-2,\quad h(1)=0,\quad
          h(k)=1+\lfloor3k/4\rfloor\quad(k\ge2).
\]
Thus its active-active edge count satisfies
\[
                    D-t-r\le2\sigma-1+f_i.
\]
For \(f_i=0\), equality requires \(t\in\{2,3,4\}\) and a single run. This uses \(h(t)\le t\) at \(t\ge2\), with equality there exactly at those three values. At \(f_i=1\) use \(h(t+1)\le t+1\) for \(t\ge1\) and \(h(1)=0\) at zero.

With m nonbridge blocks there are at most \(m-1\) active-active bridge edges if \(m>0\). They require neighboring nonbridge blocks separated by exactly one bridge. Hence
\[
                     F\le2W-1+f \quad(m>0).                    \tag{4}
\]
If m vanishes then \(F=0\).

It remains to exclude equality in the critical case. We may assume \(W\ge1,\ H>2W,\ P\ge2a\) by §1. Suppose \(P\ge2a+3W+2e+1\). The middle accounting of §4 gives
\[
                F\ge 2W-1+2f>0.
\]
Thus \(f=0\) and every inequality used in (4) and the middle count is tight. Every active-active edge is in the middle. Every nonbridge block has one internal inactive run, and consecutive such blocks are separated by exactly one active-active bridge.

Among inactive middle sites incident to a crossing component the two extremes u,v must have \(v-u=W\). Both are strictly inside the middle, and every edge from \(u-1\) through \(v+1\) has an inactive end. Indeed this set of sites has to account for all \(W+2\) distinct edges allowed to it, with no overlap with the possible bivalent's two edges. Its two neighbors \(u-1,v+1\) are active by extremality of u,v and this same disjointness. Therefore both neighbors belong to the same nonbridge block. Any transition between such blocks would give an intervening active-active bridge. The whole interval \([u,v]\) is the single inactive run of this block. The block's Q passage lies entirely in the middle, as extending beyond either side would place an active-active edge outside the middle.

In this block bypass u on a path from \(u-1\) to \(v+1\), possible by 2-connectivity. At successive Q visits obtain a retained ear or chord from some \(k\le u-1\) to some \(l\ge v+1\), since all of \([u,v]\) is inactive and a Q step cannot skip u. Its saving is at most W. In a crossing component incident at v choose a clean ear from a left crossing endpoint i to v, also saving at most W because v lies in the middle. We have
\[
                         i<a\le k<v<l.
\]
The ears are disjoint off Q by their different kinds. Use Q to i, the ear to v, Q backwards to k, the retained ear to l and Q to the end. The increase of this simple terminal path over P is at least \(2(v-k)-2W>0\). This contradiction proves (3).

## 6. A coefficient below three from two opposite crossing ears

One can also keep the following bound, useful at growing W:
\[
                  \boxed{\displaystyle
                P\le 2a+\frac{23}{8}W+5+\frac52e .}             \tag{5}
\]
Assume \(W\ge1,\ H>2W,\ P\ge2a\) as before. Let X be the inactive middle sites incident to a crossing component. The other inactive middle sites number at most e. If X has fewer than two sites then (5) follows immediately by \(F\le2W\) and the edge count. Otherwise put \(u=\min X,\ v=\max X,\ \Delta=v-u\le W\).

In the notation of §5 assign each nonbridge block its nonnegative integer
\[
              \eta_i=t_i+r_i-h(t_i+f_i)-1+f_i.
\]
Thus the contribution of this block to F is at most \(2\sigma_i-1+f_i-\eta_i\). The overall bridge allowance yields
\[
                    F\le2W-\sum_i\eta_i .
\]
This also holds when there are no nonbridge blocks. For any block with \(t_i>0\),
\[
                       t_i+r_i\le4\eta_i+5 .                   \tag{6}
\]
Indeed when \(k_i=t_i+f_i\ge2\) we have \(\eta_i=r_i+\lceil k_i/4\rceil-2\), and \(r_i\ge1\). The single spare case is direct.

Let O consist of the nonbridge blocks having any Q site strictly outside \([u,v]\). Let \(F_o\) count the active-active edges outside this interval, and \(I=F-F_o\) the remaining ones. Both u,v are inactive. Every active-active bridge counted in \(F_o\) lies between neighboring O blocks, so
\[
         F_o\le 2\sum_{i\in O}\sigma_i-\tau,\qquad
         \tau=\sum_{i\in O}\eta_i,\qquad
         D_0=2W-F_o\ge I+\tau .                               \tag{7}
\]
The missing unit in the bridge allowance absorbs a possible \(f=1\) when O is nonempty. Otherwise \(F_o=0\).

Discard from X every site in an O block. At most two O blocks contain sites to be discarded. Indeed one extending on the left must contain u, and one extending on the right must contain v, with these inactive sites internal to their respective blocks. Let \(\Delta'\) be the span of the surviving sites, taken as zero with fewer than two. Then
\[
                     \Delta-\Delta'\le I+4\tau+12+2e.         \tag{8}
\]
Count the edges of \([u,v]\) outside the surviving span. At most two are incident with a surviving X site. Of the others at most I are active-active and at most \(2e\) touch other inactive sites outside X. The remaining edges touch discarded X sites, hence cost at most \(t_i+r_i\) per affected O block. Use (6).

For any two distinct surviving extremes \(x<y\), there are two ears, from some \(i<a\) to y and from x to some \(j>P-a\), in crossing components, with individual savings \(s_1,s_2\le W\) and
\[
                              s_1+s_2\ge2(y-x).                \tag{9}
\]
For different components use the reversal of [the central test](central_gap.md#1-a-purely-geometric-statement). For one component use its four-leaf tree as there. The sum of its \(i,y\) and \(x,j\) lengths is at most the larger of the other two pair sums, which is at most \(j-i-(y-x)\) since \(2(y-x)\le2W<H\). This proves (9) even when the ears intersect.

Every O block is wholly before x or wholly after y, because neither survivor belongs to O. Add just the first ear of (9) to the graph of §2. Its open vertices miss that graph and its saving is at most W, so the same shortest-distance proof works. Use the ear and take every shortest block option strictly after y. Their combined saving is at most W. Separately do the same with the second ear and all O blocks before x. No joint use of the two ears is required. By (9),
\[
                          \sum_{i\in O}\sigma_i\le2W-2\Delta' .
\]
This is automatic when \(\Delta'=0\). From (7)–(8),
\[
  \Delta\le W/2+(D_0-\tau)/4+I+4\tau+12+2e
               \le W/2+4D_0+12+2e .
\]
All middle edges except those counted by \(F_o\), those within or just touching \([u,v]\), and those at an extra bivalent have already been excluded. Hence
\[
 P-2a\le 2W-D_0+\Delta+2+2e
      \le (17/8)W+(3/4)\Delta+5+(5/2)e .
\]
Using \(\Delta\le W\) proves (5). The proof bounds a terminal price, without an order comparison on any graph obtained by contracting the traversals.

[Checks](radial_central_check.py) and [receipt](radial_central_check.txt) include 1,389 gap tests on atlas and synthetic hosts, 1,855 individual ear additions, optional and compulsory long segments, paired opposite crossing ears, and 90,302 spare/run coefficient checks. They separate the graph geometry from the inherited detour theorems. The synthetic graphs need not be dyadic-free. Run `python -B radial_central_check.py`.

## 7. Individual contacts along the *entire* longest path

The same argument forces most sites themselves to have a large-saving option in the small-headroom regime. Let C count Q sites which are **not** endpoints of any ear or chord of saving at least H. With \(H>2W\) one has
\[
           C\le 3W+e+2+
                   (W+1)\big(1+\lfloor 2P/(H-W)\rfloor\big).    \tag{10}
\]
Thus \(H\to\infty,\ W=o(H)\) gives \(C=o(P)\), even if the lower price a is close to P. This concerns actual terminal shortening by one elementary exchange at each such site. A bank of simultaneously disjoint exchanges is not inferred.

Every nonbridge block of Y in §5 has \(\sigma_i\ge1\). Indeed a cycle edge off Q in this block is either a chord, always strictly shortening, or belongs to a retained component. Every clean passage of that component lies in the same block by closing along Q. More explicitly, close an extreme-contact passage along the whole Q interval. Every other closure overlaps on at least one Q edge. A component with no strictly shortening passage would have every passage equal to its span, excluded by [the three-contact and one-spare proof](central_gap.md#2-a-top-gap-costs-at-most-the-lower-price-up-to-one-defect). Thus the number of nonbridge blocks is at most W. Each has at most \(D_i+1-t_i\le 2\sigma_i+1+f_i\) active sites, since \(h(k_i)\le k_i\). This charges all active sites by \(3W+f\).

Ignore those sites, the two original terminals and the possible additional bivalent on Q. Every remaining site x counted in C is incident to a crossing component, but every ear from x has saving at most W. Take a crossing ear of that component with ends i,j, \(i<j\), and attach x as a leaf to its open part. Then \(i<x<j\). For instance if \(x<i\), the tree distance from x to j is at most \((i-x)+(j-i-H)=j-x-H\), impossible. Equality at an end was excluded by x being counted in C. Also
\[
                         x-i,\ j-x\ge(H-W)/2.
\]
Indeed \(j-x-W\le d(x,j)\le (x-i)+(j-i-H)\), and similarly on the other side.

Two remaining sites \(x<y\) at separation less than \((H-W)/2\) must have separation at most W. For distinct chosen components the left crossing end for y lies before x and the right one for x after y, so the reversal of §6 applies. For a common component both sites lie between the crossing ends of the same chosen ear. Use the four-leaf comparison of [the central test](central_gap.md#1-a-purely-geometric-statement), with the incident savings bounded by W at both x and y. This proves the claim. Starting at the first remaining site, cover the sites within the next W steps, then repeat at the first as yet uncovered one. Successive starts are at least \((H-W)/2\) apart. This gives (10). For a related circular metric argument see [the longest-cycle estimate](shared_circular_gap.md).
