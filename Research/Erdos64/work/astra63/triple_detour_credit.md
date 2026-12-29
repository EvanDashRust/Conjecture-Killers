# Three detour costs at a one-spare equality

29 December 2026 UTC. Written proof using [site deficit](site_deficit.md), [one spare](spare_detour.md), the [shared-apex classification](apex_width_three.md) and the [three-edge cycle criterion](two_mark_boundaries.md#a-body-behind-three-sites-away-from-the-ports). In particular there are computer-assisted inputs. The application is to [large V activations](dominant_linkage.md).

The [four-unit bound](sharp_three_port_gain.md) is sharp without a distance threshold when all three ports are bivalent. Here the common-cycle budget of [total detour](three_port_total_detour.md) gives a stronger conclusion at larger distance, allowing arbitrary degrees at two of the terminals. The case without a common cycle uses a separate reduction.

## 1. The inequality

Let G be finite simple dyadic-free, 2-connected and of order below the one-defect minimum N. Give three distinct terminals \(a,b,c\), with c bivalent and all other sites outside these three of degree at least three. Write \(d_{ij},p_{ij}\) for the shortest and longest lengths of simple \(i,j\) paths and \(e_{ij}=p_{ij}-2d_{ij}\). In particular \(e_{ij}\ge0\) by [one spare](spare_detour.md) and [the ordinary case](full_third.md).

**Claim.** If \(d_{ab}\ge7\), then
\[
                        e_{ab}+e_{ac}+e_{bc}\ge6.                \tag{1}
\]
Thus at an equality \(p_{ab}=2d_{ab}\) of this scale the other two turns pay at least six between them. No upper degree bound on a or b is used.

For a contradiction let the sum be at most five. Put \(u_i=p_{jk}-d_{ij}-d_{ik}\) at each of the three terminals i, using the other two j,k. A simple \(j,i,k\) path exists by 2-connectivity. Thus \(u_i\ge0\), and their sum is exactly the sum in (1). On any simple path ordered \(j,i,k\) the two legs together have at most \(u_i\) excess over their respective distances. In particular \(\min(u_i,u_j)\le2\) for any two terminals.

## 2. If a common cycle exists

Choose a **longest** cycle C through the three terminals. Write \(L_{ij}\) for the length of the arc between i,j missing the third terminal, \(v_{ij}=L_{ij}-d_{ij}\) and
\[
               w_i=u_i-v_{ij}-v_{ik}\ge0,\qquad
               W=\sum_i w_i\le5-2\sum_{ij}v_{ij}.
\]
The last sum is over unordered pairs. These quantities are nonnegative by taking the two arcs through i as an ordered path. In particular \(\sum v_{ij}\le2\).

### Crossing contacts at a corner

Take the three terminals in any order \(x,y,z\). Consider a C-ear joining the interior of the \(x,y\) arc to the interior of the \(x,z\) arc. Let i,j be the contact distances from x on the respective arcs and h the ear length. Write \(A=w_y,B=w_z\). Starting at x along the first arc, crossing the ear and continuing through z to y gives \(i+h-j\le B\). The other direction gives \(j+h-i\le A\). Thus \(h\le2\) and the offset \(\delta=i-j\) satisfies
\[
                             h-A\le\delta\le B-h.                \tag{2}
\]

Count distinct positions i used this way, selecting one ear per position. Take two records in increasing order \(i<i'\). Whenever the ear interiors are disjoint, one can switch out and back, continuing through y to z. If \(j\ne j'\) one can do the same from the other arc, starting the switches at the smaller of \(j,j'\). Thus
\[
 \begin{aligned}
             A&\ge h+h'+|j'-j|-(i'-i),\\
             B&\ge h+h'+(i'-i)-|j'-j|\qquad (j\ne j').
 \end{aligned}                                                 \tag{3}
\]
These two paths are tested separately, and the first remains simple at \(j=j'\).

If any ear has length two, all selected ears have the same j. Indeed different j's with that ear and disjoint interiors would give \(A+B\ge6\). Two length-two ears sharing their interior vertex give all four combinations of their contacts, whereas the length-two offsets in (2) span at most one. With common j all offsets span at most three, and a length-two ear uses an interior value of this range. A length-one ear cannot occur at a neighboring i because that would make a square. Thus at most two positions occur.

It remains to count unit chords. Three positions with the same j are impossible. By (2) their span is at most three, so some two differ by two and give a square. Also **no three positions in increasing i have strictly increasing j**. Otherwise switch at all three, starting at x and finishing through z to y, and separately switch the other way, finishing through y to z. The two lengths exceed their two original arc sums by six in total, contradicting \(A+B\le5\). In particular each fixed offset occurs at most twice.

We need the following bounds.

* For \(A+B\le3\) there are at most two positions by (3), since then all j's agree. There is at most one for \(A+B\le2\) by (2), or for \(A=0\) since (3) forces the offsets to increase by at least two.
* For \(A+B=4\) there are at most two positions. Indeed for three in increasing i, any two with distinct j have
  \[
                       i'-i=|j'-j|+2-A.
  \]
  If just two j's agree, they cannot be consecutive on the list since their differences in i from the third could not both have the required size. If they are first and last, their span is at most two by (2), so exactly two, giving a square. If all three j's differ, put \(b_{rs}=|j_s-j_r|\) in the indicated order. Then \(b_{13}=b_{12}+b_{23}+2-A\). This forces \(A=2\) with the j's monotone, or \(A=4\) with the smaller of \(b_{12},b_{23}\) equal to one. The latter gives a nonpositive i increment. Increasing j's were excluded above, and decreasing j's would span at least four in offset.
* For \(A+B=5\), at most two positions occur if \(A=0\) by the same offset increment. If \(A=1\), there are at most three. Otherwise four offsets must increase by exactly one each time by (2),(3), and the j's are nondecreasing. Thus they form two consecutive equal pairs by the triple exclusions. But the extreme i gap and the middle i gap then differ by at least two, whereas (3) allows at most one difference at that fixed nonzero j gap.
* For \(A+B=5,\ A\ge2\), at most four positions occur. If \(B\le1\), an offset cannot repeat by (3). Otherwise \(A,B\) are two and three in some order. For nondecreasing j's the triple exclusions suffice. In a decrease the offset rises by at least three, since a rise of two would use two adjacent tips on each side and give a square. Thus both extreme offsets in (2) occur. No two offsets differ by two in absolute value, since a decrease was just treated, equal j's at that gap give a square, and at an increase (3) gives \(2-A\le\delta'-\delta\le B-2\). Hence the two interior offsets are absent, leaving at most four positions.

These bounds include the length-two case since its occurrence requires \(A+B\ge4\).

### The exposed arc

Keep the \(a,b\) arc, its internal chords, and all components off C having all their C contacts on that arc, with their incident edges. Call this graph D. Each site of D lies on a simple \(a,b\) path in D, since adding the terminal edge gives a 2-connected completion. Indeed after a deletion every remaining part of an attached component still reaches a surviving contact by 2-connectivity of G. Every \(a,b\) path in D has length at most \(L_{ab}\) by the maximality of C. Its length is at least \(d_{ab}\).

Every internal bivalent of D lies on the arc at a position counted above at one of its two corners. Indeed a lost incidence into another arc gives such an ear, directly or through a discarded component. No lost incidence can go to c since c is bivalent. Put \(r\) equal to the number of these internal bivalents. If \(W\le3\), then \(r\le3\). For both corner counts to exceed one we would need \(w_b+w_c\ge3\) and \(w_a+w_c\ge3\), forcing \(w_a=w_b=0\) if both equal the entire budget, which also precludes two. If \(W\le1\) there are no such contacts. In general \(r\le5\). Indeed for \(W\le4\) each count is at most two. For \(W=5\) a corner exceeding two requires, say, \(w_a=0\). If \(w_b=1\), the first count is at most three and the other at most two. If \(w_b\ge2\), the counts are at most four and one since the other corner uses \(A=0,B=w_c\le3\).

Write \(C_*(r)=\lfloor3r/2\rfloor\). The [block-chain proof of site deficit](site_deficit.md#the-block-chain) gives
\[
                         d_{ab}\le1+C_*(r)+v_{ab}.              \tag{4}
\]
In fact the two end deficits cost at most one each **separately**. The chain maximum minus twice its minimum is at least \(1-2-C_*(r)\), and the maximum is at most \(d_{ab}+v_{ab}\). For \(v_{ab}=1\) we have \(W\le3\), so (4) gives \(d_{ab}\le6\). For \(v_{ab}=2\) we have \(W\le1\), also impossible.

For \(v_{ab}=0\) all passages in D are rigid, meaning they have one common length. In a square-free chain of blocks with rigid length d between its ends and r internal bivalents, one has \(d\le r+1\). Here is an induction. In a rigid nonbridge block of length b between its chain ends there is no direct end edge, and two internally disjoint passages give \(b\ge3\) by square exclusion. Their interiors cannot be connected away from the ends. A first connector between them would give two switched passages of summed length greater than \(2b\). Thus there are at least two branches after deleting the ends, each of which with the ends restored is a smaller rigid chain. Internal degrees are retained in each branch, so by induction this block has at least \(2(b-1)\ge b+1\) internal bivalents. Summing the latter bound over all nonbridge blocks proves the chain assertion, since the bridges number at most the nonbridge count plus one plus the number of junctions between two bridges. Those junctions use further internal bivalents. A chain of bridges alone satisfies the assertion directly. This induction on size uses smaller branches for a single block and smaller blocks for a longer chain. Thus \(d_{ab}\le r+1\le6\), the last contradiction in the common-cycle case.

## 3. A terminal-preserving reduction without a common cycle

For completeness use the following elementary reduction, with no unique decomposition required. Work with a loopless 2-connected multigraph torso. An edge represents a private two-contact piece, initially just itself, whose completion by the edge on its ends is 2-connected (or the piece is a single edge). At most one of the three terminals may be internal to each piece. Terminals remaining as vertices of the torso are also allowed.

Whenever the torso edge set splits into two parts of at least two edges each, meeting on just two sites x,y, one part contains at most one terminal off \(x,y\), counting the terminals in its edge interiors too. Replace that part by a single edge \(xy\), remembering its physical expansion as one piece. Both parts connected by \(xy\) separately are 2-connected, with the two-site case allowed. Indeed after any deletion every remaining site still reaches one surviving boundary site and, if both survive, the added edge connects them. This follows from the one-deletion test in the original torso. Restoring private pieces preserves the same completion property by that test. Distinct edges still have private expansions. Any represented internal terminal can lie on a simple end-to-end path of its piece, by 2-connectivity of the completion.

The process terminates. A final parallel pair in a torso on at least three vertices would give another split, as would any separating pair in a simple torso. Hence the final torso is a triangle, a bundle of at most three parallel edges, or a simple 3-connected graph. The triangle immediately gives a common cycle after expanding. In the bundle the same holds unless all three terminals are in three different edge interiors.

In the simple 3-connected case, if any terminal remains a vertex of the torso there is again a common cycle. First take a cycle through the other two prescribed vertices or edges, available by 2-connectivity, for instance by subdividing the edges. If the remaining vertex is outside that cycle, use a three-fan to it in the original torso. Two hits delimit an arc containing neither prescription in its open interior or edges, by the three arcs between consecutive hits. Replace that arc by the two fan legs to include the remaining vertex. Expanding gives the desired cycle. Thus all three terminals are internal to three different edges. By the three-edge criterion, those edges must share a vertex or constitute a three-edge cut.

### A proper three-edge cut

If the three edges form a cut with two nonsingleton shores, the three inward contacts on each shore are distinct. Otherwise moving one vertex across would give a cut of size at most two. Either shore is 2-connected. Indeed if a shore had a cutvertex, one component off it would have at most one departing edge, and deleting the cutvertex and the far endpoint of that edge would disconnect the torso. After expanding the unmarked edges of the shore, all internal degrees are retained, and each contact has degree at least two. The only possible bivalents are the three contacts. Each contact-to-contact turn has width at least one by [one spare](spare_detour.md) or [ordinary detour](full_third.md).

For each order \(j,i,k\) use the j piece to approach its first-shore contact without visiting the opposite contact, take the first-shore turn to i, take a through passage of the i piece via its terminal, take the other shore to k and finish in k's piece avoiding its first-shore contact. The single-piece passages exist by their completion property. Both shore choices are independent, so the resulting family of ordered paths varies by at least two. This forces \(u_i\ge2\) at each i, impossible.

### Three edges meeting at a common vertex

This includes the parallel case. Call the common vertex x, and the opposite endpoint of the piece containing terminal i its site y (depending on i). The opposite sites are all connected to one another avoiding x and the three marked edges, or coincide in the bundle. Within each marked piece consider the paths from i to x avoiding y, and separately from i to y avoiding x. Both families have spread at most two. In fact either family varies within an ordered path using **either** of the other two terminals as the middle. Use the whole middle piece through that terminal, join the two opposite sites that are needed by one fixed path outside x, and take the appropriate one-sided passage at the remaining terminal. The opposite-site path may be trivial. Even if it meets the unused opposite endpoint of the third piece, the corresponding passage avoids that endpoint. Thus either spread is at most the smaller of the other two u values.

We bound the minimum of the first family by four, tracking the spread of both. In the piece with y deleted take the chain of blocks between i and x. Each internal bivalent on this chain must be adjacent to y. Otherwise, since it retains at least three incidences in the piece before deletion, it has a hanging component off the chain. Such a component sees y by the completion property. Together with its joint and y it gives a nonedge two-contact piece with full interior and 2-connected completion, again by the one-deletion test. Its passage spread is at least nine by [ordinary spread](spare_detour.md#the-single-loss-in-a-private-piece). This contradicts the other one-sided spread bound, by first reaching that internal joint from i without visiting x and then using the full passage to y.

Use [the shared-apex classification](apex_width_three.md) with outside vertex y on each nonbridge block. The total spread is at most two. Thus only triangles T of spread one and the two types A and C of spread two in that table can occur. All their internal bivalents are linked to y. We record the exact consequences. In the following descriptions the chain is traversed from terminal i towards x.

* With no nonbridge block the minimum is at most three, since three consecutive internal sites joined to y give a square. At minimum three the second family varies by at least one by leaving to y from either internal site.
* Two triangles would need at least one bridge in between, since otherwise the two third corners of the triangles, both linked to y, give a square at their shared joint. Reaching y by the third corner of the first triangle, or passing through it along the longer route to reach y by the third corner of the second, then gives second-family spread at least three.
* For a single triangle there is at most one bridge on either side. Two consecutive bridges next to it would give a bridge junction and the third corner both joined to y at distance two. Thus the minimum is at most three. At minimum three the exit of the triangle is not x, so the third corner can be reached from the entry directly or via the exit before continuing to y. The second family varies by at least one.
* For a single A or C block there is at most one bridge before it and none afterwards. In the table's labeling, each possible entry of A is adjacent to an internal bivalent joined to y. The same holds for entry 3 of C. For entry 5 of C the path \(5,0,1,2,3,4\) has length five and ends at such a bivalent. Thus the junction of two preceding bridges would give a square or octagon via y in every case. If a bridge followed the block we could use its exit internally on the way to y. In A the routes \(2,3\) and \(2,1,0,4,3\) (or their reflections) to a y neighbor differ by three. In C use \(3,4\) and \(3,2,1,0,4\) from entry 3, or \(5,0,4\) and \(5,0,1,2,3,4\) from entry 5. Thus no bridge can follow. Even avoiding the exit, the second family varies by at least one. In A use \(2,3\) and \(2,1,5\) or their reflections. In C use \(3,4\) and \(3,2,6\) from entry 3 or \(5,0,4\) and \(5,1,0,4\) from entry 5. Append the actual edge to y in each test. Thus the first minimum is at most four, with four possible only for C preceded by an edge.

Consequently a first minimum of at least three requires second-family spread at least one. A first minimum of four requires first-family spread two. The short approaches from a and b to x use disjoint pieces and have total at least \(d_{ab}\ge7\). Thus one, say a's, has minimum four, while b's has minimum at least three. It follows that \(u_b,u_c\ge2\) from a's first spread and \(u_a\ge1\) from b's second. But in order \(a,c,b\) those two spreads are independently usable on the **same** route pattern with middle c. Thus \(u_c\ge3\), contradicting \(\sum u_i\le5\). This completes (1).

## 4. Consequence at a large V activation

Use [large V activations](dominant_linkage.md) and the notation there. Thus X is the root, Y has \([l,2l+1]\) with \(l>K\), the immediate exterior is the pair of leaf leads and block F, and \(d\le4H\) while \(K\ge256H\). Suppose the [equality subgraph](equality_linkage.md) is of the paired kind. We claim that X itself passes the stronger W test, with an interval of excess at least three.

In the paired subgraph use end labels \(a_i,b_i\) on the s and t sides of the piece \(Y_i\), and \(c_i\) for its spare. The latter sites are the two root terminals. Write \(m\ge7\) for the common end-to-end minimum in these pieces, with both maxima \(2m\), and \(j\in\{0,1,2\}\) for the number of triangular links. Thus \(d=m+2+j\). At each turn from \(c_i\) to one end let its minimum be q and give it the credit
\[
                       v=\min(6,\ p_{\rm turn}-2q).
\]
By (1) the two credits of each piece have sum at least six. One of the two **opposite** choices of ends, one on the s side and one on the t side, therefore has total credit at least six. Denote the corresponding two minima by \(q_1,q_2\).

Each selected turn admits a price between \(2q_i+v_i\) and \(2q_i+v_i+4m\). Indeed two terminal paths can be connected by single-ear replacements whose spans and ears form individual cycles. Every cycle of the piece has length at most \(4m\) by disjoint access from its two original ends to two distinct cycle sites, using the longer arc. Thus a first crossing of the desired threshold between a shortest and longest passage suffices. The same access follows by the two-set linkage theorem in a 2-connected graph, allowing a trivial access at an endpoint already on the cycle. Also \(q_i\le2m\) by taking an end-to-end path through the spare.

The two resulting total linkage prices \(T_0,T_1\), using both minima and shorter leads, then the selected higher prices and longer leads, satisfy
\[
 \begin{aligned}
     T_0&=q_1+q_2+2+j,\\
     2T_0+4&\le T_1\le16m+18 .
 \end{aligned}
\]
These are true simultaneous linkages in distinct pieces and on distinct links. They are used on separate occasions. Adding the two exterior leads of Y and any Y price from its interval gives two actual root intervals. They overlap since \(T_1-T_0\le16m+18<l\). Their union runs from \(l+2+T_0\) to \(2l+3+T_1\), of excess at least three. This proves the claim.

## 5. The precise surviving root

In particular at a **failed W root** with all proper descendants passing V, any proper raw activation above K requires the chorded-hexagon subgraph in F. In fact F then equals that subgraph. Use vertices \(0,\ldots,5\) in cyclic order with chord \(02\), end sites \(1,4\) and spares \(3,5\). The spares are bivalent in F. No extra edge can run from 4 to \(0,1,2\) since the end distance is three. No component off the hexagon can see two of \(0,1,2\). A route via such a component has length at least two between them. If they are \(0,2\), prepend edge \(10\) and append \(2,3,4\). If one is 1, follow the route to the other, continue across \(02\), then use the two-edge route to 4 on that side. Either gives an end path longer than four.

Thus any such component has exactly two contacts by 2-connectivity, at 4 and a triangle site. It would supply a two-contact piece with full interior and 2-connected completion, whose spread at least nine contradicts the end-price spread one. The whole exterior is therefore fixed.

Equivalently, the root consists of that bare hexagon with chord \(02\), joined at 1 and 4 by one lead on each side of Y, with root terminals \(3,5\). It has the exact relations
\[
    (L(Y)+\{5,6\})\cap\{4,8,16,\ldots\}=\varnothing,\qquad
    L(X)=\{2,3,4\}\ \cup\ (L(Y)+\{5,6\}).
\]
Indeed the two end-to-end lengths in the hexagon are three and four. The disjoint two-linkage totals from the spare pair to the end pair are also three and four, obtained by using \(4\) from one spare and the triangle from the other. The paths between the spares avoiding Y have lengths two, three and four. In particular the formula itself precludes even V in X. Its only possible dyadic price is four, it misses one and five, and an interval \([q,2q+1]\) for \(q\ge3\) would require five or a larger dyadic.

These conclusions hold with the actual order check and no claim that such a Y exists. In this geometry \(l=D-4\), and the entire complement of the two forbidden consecutive prices near each power is filled in that one band of Y.

[Finite controls](check_triple_detour_credit.py) exercise the angular counts for chord depths up to eight, one-sided block models from the cited classification, the triple sum on all labelled graphs in the indicated class through order eight, and the prism linkage and activation arithmetic. The [receipt](check_triple_detour_credit.txt) is separate from the structural argument.
