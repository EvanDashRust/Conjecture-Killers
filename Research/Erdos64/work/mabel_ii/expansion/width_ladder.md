# Long returns between robust terminals cost a power more than nesting predicts

2 January 2027 UTC. We use the [one-cycle selection](width_cycle.md) twice, first to choose the terminals and then to bound disjoint long exits. The graph theorem here is independent of dyadic exclusion and order comparisons. It crosses the \(3/2\) support exponent when circumference and width agree to within a sufficiently small power.

## 1. Result

In a 2-connected simple graph K of circumference p, suppose Y of size h satisfies
\[
  |D|\le h/(10C)\quad\Longrightarrow\quad
     \text{a component of }K-D\text{ contains at least }h-C|D|
                                      \text{ members of }Y
\]
at fixed \(C\ge1\). As h grows there is a set A of \(\Omega_C(h)\) actual vertices on a simple cycle of K, satisfying the same condition at its own size and coefficient \(C+1\), such that for fixed \(a,b>0\) with
\[
                             13a+20b<1/2,                       \tag{1}
\]
every vertex-disjoint family of simple paths between sites of A contains **fewer than**
\[
                   \boxed{p^{1-b}\text{ paths of order at least }
                                                   p^{1/2-a}}    \tag{2}
\]
for sufficiently large h. The same A works for all fixed pairs, with the threshold allowed to depend on the pair. Internal visits to A are allowed, and so is starting with a family in any subgraph. There is no hypothesis on the order of K as a function of h or p.

The gain over (2) of [the first bound](width_cycle.md#1-the-terminal-and-path-assertions) concerns **how many paths** can be large. We will not infer a bound \(o(p^{3/2})\) for the sum of all path orders from (2). A few paths can consume many distinct ears. See [the smaller induced support](width_short_support.md) for the loss accounting.

## 2. One maximizing path

Use the simple 3-connected graph T of anchors from [the terminal suppression](width_cycle.md#2-a-genuine-simple-skeleton). Give each edge the positive integer weight of its greatest physical passage. A path in K between anchors projects without repetition to T, with weight at least its actual length in edges. Lifts over different links have disjoint open parts. In T **every simple path** has weight at most \(5p/2\), by [Locke's path cover](https://www.sciencedirect.com/science/article/pii/0095895682900363). In particular we can use the following two facts.

* Between two disjoint rails in T, disjoint rungs of weight at least w, with open parts missing both rails, number at most \(p^{1+o(1)}/w\) by [the two-order traversal](../../astra63/almost_linear_rungs.md#1-statement). This is used only when \(w\le 5p/2\).
* For any simple path in T, disjoint ears of weight at least w on that path number at most \((p/w)^2p^{o(1)}\). Bisect the path by vertex counts and group the ears at the first split separating their tips. Per parent use the two-rail count on its children. At each depth at most \(5p/(2w)\) parents are occupied, by using one ear per parent on the original path. The logarithm of the number of vertices is absorbed since that number on a path is \(O(p)\).

Use the linked anchor set \(A_0\) on the depth-first path in [the first selection](width_cycle.md#3-one-hitting-path-then-one-cycle), of size \(h_0\gtrsim_C h\), before or after its cycle step. Among **all** simple T paths choose P maximizing
\[
       \operatorname{score}(P)=
              \operatorname{weight}(P)+(10p/h_0)|V(P)\cap A_0| .
\]
Its score is between \(10p\) and \(25p/2\), so it retains at least \(3h_0/4\) of those anchors. The path is nontrivial. By the same ten-cycle cover, some simple T cycle contains at least two fifths of the retained ones. Choose these as A on a single physical lift. Their old disjoint approaches to Y prove the required retention. For deletions of anchors it holds also in T, by projecting the surviving connections of K. In particular any two disjoint subsets of A of equal size j can be linked in T by at least \(c_C j\) vertex-disjoint paths, by Menger.

The following feature of P will be used repeatedly. In a subinterval B of P of score at most L, any simple traversal from one end to the other avoiding the rest of P has **weight at most L**. Otherwise use it instead of B and retain all score off B. This also applies to a traversal between interior sites of B that can be extended by the two untouched outer portions.

## 3. Many long paths would give many nested systems

Suppose (2) fails. Project a family of at least \(p^{1-b}\) long paths to T. Fix a small \(\epsilon>0\) with
\[
       13a+20b+40\epsilon<1/2,\qquad
                     11a+18b+40\epsilon<1/2 .
\]
All powers in the remainder may be rounded as specified or changed by bounded factors. Discard those paths with more than \(p^{b+\epsilon/2}\) visits to P. At most \(O(p^{1-b-\epsilon/2})\) are discarded by disjointness. Also discard paths spending at least \(p^{1/2-a}/3\) weight on P edges, at most \(O(p^{1/2+a})\) of them. This leaves a fixed fraction. Each remaining path has an ear on P, possibly a chord, of weight at least
\[
                         r=p^{1/2-a-b-\epsilon}.
\]
Take just one such ear from each path. All their tips on one chosen side, **one per ear**, can be linked by disjoint subpaths of the family to distinct sites of A. Any set of these selected tips thus has retention at its own size with coefficient \(C+2\) in T. This is why we do not count arbitrary numbers of ears from one long path.

Group by the first split in the bisection of P as above. At some depth there are \(\gtrsim p^{1-b}/\ln(2p)\) selected ears. Write
\[
   L=p^{1/2+a+2b+2\epsilon},\qquad
   j_0=p^{1/2-a-2b-2\epsilon},\qquad
   k=\lfloor p^{1/2-3a-5b-6\epsilon}\rfloor.
\]
There are at most \(O(p/r)\) occupied parents at this depth and at most \(p^{1+o(1)}/r\) selected ears in any parent. Parents of score greater than L therefore cost at most
\(O(p/L)p^{1+o(1)}/r\)
ears, and those with fewer than \(j_0\) cost at most \(O(p/r)j_0\). Both bounds are at most \(p^{1-b-\epsilon+o(1)}\). There remain
\[
                          m\ \ge\ p^{1/2-a-2b-\epsilon-o(1)}      \tag{3}
\]
disjoint parents, each of score at most L with at least \(j_0\) rungs.

In one parent order the rungs by first tips. On any increasing list of second tips we can traverse an odd number of the rungs in succession, alternating the two rails in increasing direction, preserving the two outer ends. If the list is even omit the last rung. Thus no such list has more than \(1+L/r\) members. Partition by lengths of longest increasing lists ending at each rung. Each class is decreasing and one has at least \(j_0/(1+L/r)\ge k\) members for large p.

Keep k of them in that parent. Write the tips in order on P as
\[
                    x_1,\ldots,x_k,\ y_k,\ldots,y_1,
\]
and write \(R_i\) for the rung from \(x_i\) to \(y_i\). We call the union of the entire interval \(P[x_1,y_1]\) and these rungs a ladder. The m ladders are disjoint. Every \(x_i\) used here can be taken as the selected tip in the retention statement. We next show that only a vanishing fraction of their deep tips can be linked disjointly between different ladders.

## 4. Short rank changes within a ladder

Use both sides in inward order, first x and first y at the outside. Assign rank i to all sites of \(R_i\). On each side assign rank i from its i-th tip up to but excluding its next tip. Give the whole central interval \(P[x_k,y_k]\) rank k.

If a simple path between two ladder sites misses this ladder and P internally, its two ranks differ by at most
\[
                          q=\lceil 10+L/r\rceil .                 \tag{4}
\]
This holds also for single edges. Indeed let the lower and upper ranks be \(i<j\), ignoring gaps below four. From one outside end approach the shallow site along its own side, using part of its rung if needed. Follow the proposed connection to the deeper site. From there approach one of the two sides at rank j, or at rank \(j-1\) if on an intervening rail. On a rung one uses just its portion up to the chosen side, and at a central point one uses the central interval to the chosen tip. Work **outwards**, alternating whole rungs of ranks \(j-1,j-2,\ldots,i+1\) in order. Omit the last if necessary to finish on the side opposite the first approach. Leave along that side to its outside end.

This is simple. On the initial side the shallow approach did not reach rank \(i+1\), and the final side has not been used below that rank. The approach at the deeper site uses no open portion of a rung of rank below j. All intervening portions on either side are disjoint by the order, and the connection has no internal site there. Thus at least \(j-i-2\) whole rungs can be used on this traversal. Extending to the ends of the parent gives \((j-i-2)r\le L\), proving (4).

We also use an **open** version. Any site of rank at least \(k/4\) can be reached from one outside tip by a simple route in that ladder of weight at least
\[
                                  D=kr/10                         \tag{5}
\]
for large k. Start at the site, approach its side, and alternate rungs outwards from the next lower rank down through rank two. Exit along the resulting side. This route avoids the whole outer rung \(R_1\) except for its single outside tip. No assertion that it reaches the opposite outer end is needed.

## 5. Deep departures cannot serve many different ladders

Put W equal to P together with all the ladder rungs. Consider a family of pairwise vertex-disjoint paths with both ends in W and no W vertex internally. Each starts at a site of rank at least \(k/4\) in a ladder and ends **outside that ladder**. We show that the number of different starting ladders is at most
\[
                            (p/D)^3 p^{o(1)}=o(m).                \tag{6}
\]
Keep one path per starting ladder. Let \(P'\) be P with each whole ladder interval replaced by its outer rung. This is one simple path. All deep approaches of (5) at distinct ladders are disjoint from each other and from \(P'\) except at the indicated starts.

If a chosen path ends outside all ladders, append it to (5) to give a \(P'\) ear of weight at least D. These are disjoint, so there are only \((p/D)^2p^{o(1)}\) such paths. For paths ending in a different ladder, form the graph on ladder names of these ordered pairs, ignoring directions for matching. Any matching again gives disjoint \(P'\) ears of weight at least D. At a destination in the outer rung one simply stops there. At any other destination one can approach an outside tip in that ladder missing the outer rung until the end, by its own rung and a side or directly on the interval. The matching uses each ladder at most once, and distinct chosen connections have disjoint interiors off W. Consequently at most \(2(p/D)^2p^{o(1)}\) ladder names cover all those pairs by taking the ends of a maximal matching.

Discard the paths with starting ladder in this cover. Every remaining destination is in the cover. In **one** such destination ladder all its sites are covered by two simple paths, used as alternatives only. Use the whole original interval, and a path traversing every rung by alternating sides in increasing rank. Group the incoming connections by one of these two paths containing the last site, and by whether their sources precede or follow the destination interval on P. Use the part of \(P'\) strictly on that side of the destination ladder as first rail and the selected destination path as second rail. Joining each connection with (5) now gives disjoint rungs of weight at least D. Distinct destination sites are essential here and follow from the original disjointness. Hence there are at most \(p^{1+o(1)}/D\) paths for each group. This proves the first bound in (6). Indeed \(p/D=O(p^{4a+6b+7\epsilon})\), so the bound is \(o(m)\) by (3) and \(13a+20b+22\epsilon<1/2\).

## 6. Many passages out through the shallow ranks give expensive through paths

Use half the ladders as sources and another equal number as destinations, ignoring one if necessary. Take the tips \(x_i\) with \(i\ge 3k/4\) on both lists. By retention of these particular tips there are \(\Omega_C(mk)\) mutually vertex-disjoint paths in T between the lists. They are allowed to meet any other parts of W. Read the successive W visits of each until the first visit outside its own source ladder. Across this step the leg has no internal site of W. By (6) all but \(o(m)\) source ladders have **no** such departure from rank at least \(k/4\). At most k paths start in each. We can thus fix one ladder with at least \(c k\) paths, for a fixed \(c>0\), each reaching rank less than \(k/4\) there before leaving. Read just their prefixes up to reaching such ranks.

Within these prefixes successive W visits move at most q ranks by (4). Select \(\gtrsim k/q\) half-integer levels between \(k/3\) and \(2k/3\) separated by \(4q+4\). At each level, on each prefix, take the step of consecutive W visits first crossing down through the level. The two ranks are different and within q of that level. All these selected steps have distinct endpoints, since different paths are disjoint and different levels use disjoint rank ranges on any one path. Their open parts are mutually disjoint and off W.

Let \(d=\lfloor c'k/q\rfloor\) for a sufficiently small positive constant \(c'\) depending on c. At most \(O(L+1)\) steps can use a site of the original interval. At most \(2kd\) further steps can use a rung position within d edges along its own rung of the **left** tip, counting in T edges, irrespective of their weights. We use only the first d open sites from each left tip. This count would also hold measuring distance by the weights since all of them are positive integers. Here
\[
       k^2/q^2\ \gtrsim\ p^{1-10a-16b-18\epsilon}\gg L
\]
with power room. Thus these two exclusions leave at least one usable step for each of \(\gtrsim k/q\) levels. On an eligible step both endpoints are inside two different rungs, each at weighted distance at least d from the left tip.

At each such level replace the portion of the left side between the two indicated tips by the two rung prefixes from those tips and the step between them. Their open parts avoid the original interval. The replacements on different levels are disjoint even at tips, by the separated rank ranges and step privacy. The entire right side and the center survive unchanged. We have one simple traversal between the outside ends of weight \(\gtrsim d k/q\gg L\). This contradicts maximality in §2 and proves (2).

These [finite controls](width_ladder_check.py) and [their receipt](width_ladder_check.txt) test the local rank constructions, disjoint replacements, score inequalities and exponent choices. The proof uses retention to get the many paths before reading their successive W visits. Nothing asserts that arbitrary short portions of different test paths can always be joined.
