# All two-separators through one vertex of the least two-defect graph

This is a finite structural consequence of the paid caps of [Vivian 267](https://github.com/EvanDashRust/Conjecture-Killers/blob/1c98f00e034d71b37bd707dd85471c47cc79bfa9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-267.md) and the exact order comparison in [minimal cap](minimal_cap.md). A mate of x is a vertex y such that deleting x,y disconnects K. We include separations isolating an original defect.

Assume a simple dyadic-free K of least order M with minimum degree at least two and at most two bivalents, minimizing edges second. It has exactly two bivalents s,t and completion by st is 3-connected. Its proper nonempty induced subsets have truncated deficit at least three. In particular every vertex of a genuine two-separator has degree three or four, and every mate lies between s and t in the block chain of \(K-x\).

**Conclusions.**

* A degree-four separator site has either one mate, also of degree four, or two mates. In the latter case the mates are cubic and joined by a bridge of \(K-x\). This is precisely the same shared seam and direct edge viewed from its two ends.
* A cubic separator site has at most four mates. If it has an adjacent mate then there are at most three. If it has no adjacent mate and has nonadjacent mates on both sides of its middle contact as defined below, the middle region is a genuine three-port cap. Its interfaces to the two outer sides are **both ordinary single edges**. Neither interface can be an identification. In particular, in the four-mate case K consists of three disjoint three-port caps in order, one direct edge at each successive interface, and x joined by one edge to a distinct port of each cap. All three turns in the middle cap can then be tested by the same finite comparisons as the outer ones.

The exclusion of a zero interface uses a new smaller graph. It also has a useful general form.

## Moving one unit between the two connectors

Let F and G be connected dyadic-free graphs, each with two selected ports of degree two, at most one further bivalent and all other vertices of degree at least three. Suppose their interiors are disjoint and their selected ports are distinct within each piece. Suppose two disjoint paths join the selected pairs, missing all other sites of F,G and of total length two. Allow a zero path for a common port, with no other intersection between the pieces. A dyadic-free physical realization is impossible if
\[
                               |F|+|G|< M .
\]
Indeed take disjoint copies and always use two ordinary edges in place of the connectors, even if the original costs were zero and two. This is simple, has minimum degree two and at most two bivalents, and has precisely the same crossing cycle prices. Each crossing uses one selected port path in each piece. The corresponding paths of the original connectors lift that choice to one simple cycle. A zero connector is just the shared vertex. This gives the strict decrease. The assertion still holds at equality of orders if the new graph has fewer edges than K.

Equivalently, if two paid caps intersect only at one vertex y, and an exterior length-two path connects their other selected ports, a single omitted vertex of K off this realization suffices. The order saved by the original identification is balanced by the extra physical internal site on the length-two path.

## The chain

Fix a separator site x. It is not s or t. The graph \(J=K-x\) is connected, and \(J+st\) is 2-connected. Thus the blocks of J, including bridges, form a chain from s to t. An off-chain branch would remain separated after adding st. Its cutvertices in order are exactly the mates of x, and each cut leaves two components containing s and t separately. At any mate y the neighbors of x strictly before y and strictly after y each number one or two. This follows from the tight weak-contact tests. A mate y adjacent to x must be cubic in K with exactly one x-neighbor before it and one after it, since both separator vertices are cubic in that case. Here and below an x-neighbor means a neighbor of x in K.

Two consecutive mates with no x-neighbor strictly between them have only a bridge between them. Otherwise their intervening block has an interior site, and all its interior sites have full stars of degree at least three inside the block. Its only possible low sites are its two ends, of degree at least two in the block. This is a smaller forbidden two-defect graph. Consecutive such bridges can meet only at an x-neighbor, since an intervening cutvertex would otherwise be bivalent in K.

For degree four at x, no mate is adjacent to it. Every mate splits the four x-neighbors two against two. Thus there are at most two mates, and with two they are joined by a bridge. Each has only one incidence toward the other, so must be cubic. If there is just one mate y and it is cubic, then y has just one edge on one of the two sides in J. The other endpoint of that bridge is also a cutvertex unless that side is a singleton s or t. A singleton would make x adjacent to an old bivalent, impossible since its two neighbors are cubic. Thus a unique mate is also of degree four.

For cubic x, put a nonadjacent mate y in class I if it has one x-neighbor strictly before it and in class II if it has two. All of I precedes all of II. There are at most two mates per class by the bridge calculation. If a mate is adjacent to x, it is the only such mate and it lies between these classes. Every mate preceding that one has just one x-neighbor before it, with no further one up to the adjacent mate. That portion uses only bridges, so there is at most one earlier mate by the degree condition at their intervening sites. Similarly there is at most one later mate. This proves the counts.

## The central cap and the zero-interface obstruction

Assume x is cubic, there is no adjacent mate and both classes occur. Let y be the last mate in I and z the first in II. Exactly one x-neighbor w lies strictly between them. Their intervening block B is nonbridge, since it contains w in its interior. The only possible bivalents of B are y,z,w. Indeed w can lose only its edge to x, and all other interior sites are full. Since B must have deficit at least three, these three are bivalent in B and all other sites are full. The three-port completion and 2-connectivity assertions therefore apply.

Suppose y has degree four in K. Then y has two incidences in B and two to the left of y, and is not adjacent to x. The first x-neighbor p lies to the left of y. This left side cannot be a singleton because a singleton in the chain is s and y cannot have two edges to it. The paid left cap A at the separator x,y includes y and omits x. Its three distinct bivalents are s,p,y. In particular p is not s. At this cut x has exactly one contact p on the left. The two physical connections from A to B are the shared y and \(p,x,w\). Their total price is two. The union with x has order \(|A|+|B|\) and omits at least t. The comparison above is strictly smaller, impossible. Reflection excludes a degree-four z as well.

Thus y has just one edge to the left, a bridge \(ay\) in J, and z has a reflected bridge \(zc\). The left side is either just s or a three-port cap A with bivalents s,p,a. This is exactly the paid cap at x,y since both deleted labels have one contact on that side. The same holds on the right. When there are four mates neither outer side is a singleton. They and the middle cap are disjoint, they have the two actual bridges and all three x-incidences as stated. In particular the three selected x-neighbors are cubic in K by their paid incidences. No assumption about the other degrees was made.

## Additional prices for the four-mate case

Write \(A(p,a), B(y,w), B(y,z),B(w,z), C(c,q)\) for the indicated actual path menus, q the x-neighbor in C. Let \(X=A(p,a), Y=B(y,w), V=B(y,z), Z=B(w,z), W=C(c,q)\). All sums in
\[
                         X+Y+3,\quad Z+W+3,\quad X+V+W+4
\]
miss the dyadics. The first two use the appropriate two x-edges and one bridge. The last uses both outer x-edges and both bridges. Each is a simple cycle, including when the chosen middle route visits its third port.

For **any** two different caps among A,B,C, and **any** selected pair of ports on each, their two path menus have sums meeting the dyadics after each addition 0,1,2. Use disjoint copies and join the selected pairs by two identifications, an identification and an edge, or two edges. All have order strictly below M, since an entire third cap and x are omitted. If two port edges coincide in the double identification, keep just one. The merged degrees are still at least three, and a cycle using the common edge would already be in one cap, since its complementary path cannot switch sides off the two merged sites. Every remaining new dyadic opens to the asserted sum. Thus for example \(X+Y\) witnesses all three complementary offsets yet misses the fourth. These are exact sumsets, not interval bounds.

The earlier three-port comparisons require capacity at strictly smaller order. The bridge counting alone uses just the physical proper-subset test. In particular the absence of a zero interface in the central cap case is not a consequence of strict deficit minimality by itself.


## Exact charges along consecutive two-edge cuts

Here is a way to propagate the middle cap without choosing a common exponent. List the nonsingleton two-edge cuts in order of the s-shore. They are nested. Indeed the two opposite differences of crossing s-shores would both omit s,t and have total edge boundary at most four. Each would have deficit at most its boundary, contrary to the proper-subset test. Between any two consecutive cuts the intervening nonempty layer has two incoming and two outgoing edges. An edge skipping it would leave the layer with boundary at most two. It is connected since each component needs boundary at least three. The incoming tips are distinct and cubic and so are the outgoing tips, by the two-edge shore theorem. This ordering argument is also used in [the three-bank argument](three_bank_margin.md).

Consider just the layers having at least one site that is both an incoming and an outgoing tip.

* If both tips repeat, there is just the edge between the two repeated tips. Indeed each repeated tip has only one further incidence, so deleting both from the layer would leave any remainder behind at most two edges. The layer is connected.
* If exactly one tip repeats, call it x, and the other two tips y,z in order. The single interior neighbor w of x is different from y,z. Otherwise deleting x leaves a leaf at one of y,z, with total deficit at most three on the remaining set. Deleting the leaf decreases it to at most two, leaving at least the other tip. Thus the layer minus x is a three-port cap B on y,w,z, by the same deficit argument as in the central-cap proof. In particular w is cubic in K.

On a consecutive string of these layers assign charges for three roles. For a left endpoint layer use the turn between its two outgoing tips and add one. For a right endpoint layer use the turn between its incoming tips and add one. For an interior layer use two vertex-disjoint paths across it and add two to their total length. Permit zero paths. The two-tip edge layer has charge two in **every** role. The three-port layer has charges
\[
       2+B(w,z),\qquad 2+B(y,w),\qquad 2+B(y,z)
\]
respectively. Use the edge xw for either terminal turn and keep x as a zero path for the interior pair. The selected path within B is free to visit the third port.

Each of the three menus on a three-port layer contains prices of all three forms
\[
                         D,\qquad P+1,\qquad P'+2,
\]
where \(D\in\{4,8,\ldots\}\) and \(P,P'\in\{2,4,8,\ldots\}\). This follows from the individual cap comparisons in [the directional tests](directional_seams.md), since at least x and both outside shores are omitted, giving room for the bivalent marker. The menu for each role is independent of all the other layers. Within a single layer only one role at a time is used.

For **every interval of at least two layers** in this string the left, interior and right charges have a sumset disjoint from all dyadics. There is no alignment requirement on the two-edge matchings. Starting with one terminal turn, continue the two open ends by the actual two links and the next two disjoint paths. This always gives one longer simple path with the two new free ends. The last terminal turn closes one simple cycle. The added charges total exactly two per transition. One may also use the entire prefix or suffix cap outside the string as that end, with its actual seam-turn prices increased by one. Its charge options include \(P,P'+1,D-1\) from the corresponding cap comparisons. Consequently adjacent layers of the indicated types cannot even have a common power offered in their facing terminal roles. This also rules out successive two-tip edge layers.

There is an extra deletion test across **any** two distinct ordered cuts i before j, with no layer hypothesis. Let \(L_i\) be the prefix seam menu plus one and \(R_i\) the suffix seam menu plus one at cut i. Then
\[
    (L_i+R_i)\cap\mathcal D=\varnothing,\qquad
    ((L_i\setminus L_j)+(R_j\setminus R_i))\cap\mathcal D\ne\varnothing .
\]
The first is physical. For the second, omit all intervening sites and rejoin the prefix at i to the suffix at j by two direct links. This strictly smaller two-defect graph forces a dyadic. Neither of its two charged turns is present in the other menu of the same orientation, by the two physical exclusions. In a string of the displayed layers the same turns can also be used physically at every total increment supplied by their intervening interior roles. Thus **each** dyadic witness of the deletion test avoids a dyadic after adding **any** of those increments. This is a constraint on actual menu differences. It does not force exponents in different layers to agree.

The companion check_seam_prices.py includes a ten-site fan and an example with one high interface that passes strict proper-set deficit. Both examples are synthetic and may contain dyadics. In the second case it verifies equality of the cycle-length sets on the selected subgraph before and after moving the unit, with strict order decrease from its host.
