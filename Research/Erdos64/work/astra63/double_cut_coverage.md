# Early gaps or terminal coverage across a family of two-slot cuts

Use an ordinary body X below N and its actual rigid opening. The virtual edge e between the bivalent roots s,t has been omitted. Work with any available intervals \([a,2a+c]\), \(c\ge1\), on the indicated nonbare real slots. At a least-order weak singleton failure and its actual preceding rigid openings these follow from the smaller-body test. Require no other test on X. In particular **we do not assume that \(2+L(X)\) avoids the powers**.

List the edge cuts of the restored skeleton of the form \(\{e,f,g\}\) with both f,g nonbare. Take any k of these cuts, \(k\ge3\), no two consecutive in the list ordered from s to t. On either side of a cut call an f or g contact high if its actual degree within that shore is at least three, using its complete internal physical slots only. At a singleton end use no high contact. Require one of the following uniform choices.

* Every selected s-side has a high contact, or every selected t-side does.
* No selected cut has a high contact on either side.

Write \(w_i\) for the smaller of the two indicated widths at cut i and \(U=\sum_i w_i\). The regions are the two outer shores and the middles between consecutive **selected** cuts. An outer turn joins the root to a crossing contact on its own shore. A middle turn joins a left boundary contact to a right one, with no restriction on visiting the other two. Use simple paths within the single physical region. A zero outer turn is permitted at a singleton.

**Finite theorem.** Either the uncharged terminal spectrum has an integer interval of excess at least
\[
                           \max(3,\lceil 2k/5\rceil),              \tag{1}
\]
or in some indicated turn there are consecutive prices
\[
                   x<x',\quad x\le2d,\quad x'-x\ge U+2,           \tag{2}
\]
where d is the actual distance of that turn's two ends within its own region. Thus a root failing (W) forces (2). This uses the aggregate width of the private slots, with no upper bound on their other prices. Each nonzero turn is a genuine passage in a connected region with full stars except at the three or four contacts. It need not be an ordinary two-terminal body. In particular, (2) is not by itself the earlier large-relative-gap hypothesis.

For arbitrary lists, separate by parity of index and by the three cases high on the s-side, otherwise high on the t-side, otherwise neither. These give at most six eligible sublists before the minimum size test. In particular if the list contains at least thirteen cuts there is a qualifying sublist of at least one sixth its count. A weighted version keeps a sublist of weight at least one sixth of the total after dropping up to twelve largest weights. This last statement allows large individual weights to be concentrated in sublists of size below three.

## Why the regions are usable

The oriented shores are nested. For two incomparable s-sides A,B of cut size three, the two differences would have cut sizes totaling at most four by subtracting twice the edges from their intersection to the complement of their union, including e. Each difference needs three. Two cuts cannot share a second edge by symmetric difference. The real contacts on each nonsingleton shore are distinct and different from the marker end, since otherwise deletion of at most two sites separates, or the entire shore has just two vertices and boundary at least four.

Consequently two selected cuts give four distinct contacts in the middle. An omitted intermediate cut separates their contacts since no second edge repeats. No edge skips a region. A middle is connected since two components would each need three edges out rather than four total. The same cut test gives connected outer shores. On expansion by the actual internal slots a middle keeps at least two incidences per contact, all other sites are full, and the high status measured on the corresponding side is unchanged. A nonsingleton outer shore has the corresponding property with three possible low sites, including the old root. Its turns have maxima at least twice their minima by [the site estimate](site_deficit.md).

An orientation vector chooses one real crossing at each selected cut. Any such vector gives a terminal route through the disjoint successive regions. Each turn is used just once, and an unused boundary site within it is free to be visited. Independent through choices on all traversed slots and all those turns therefore give simple physical paths. No conclusion depends on realizing two different orientation vectors simultaneously.

## A middle with four bivalents

For each pair i,j of opposite contacts let its gain be \(M_{ij}-2d_{ij}\), using the actual maximum and minimum over all its turns. Call a middle good if some permutation of the two outputs gives two nonnegative gains, one for each input. Suppose all four contacts are bivalent. Then either a middle is good or it is 2-connected and **all** four gains are at least minus one.

First consider separation. In the logical middle, deleting a cut vertex leaves each component incident to at least two of the four exterior cut edges. A component with at most one could be separated by the vertex and at most one exterior site in the original 3-connected skeleton. Thus there are two components, each with two contacts, and the joint is not one of the contacts. They cannot be pure left and right groups. That would disconnect the restored skeleton on deleting this vertex and then the marker edge, impossible. Likewise a logical bridge separates two groups each with two contacts by the original edge cuts. Again the split must be mixed, since that bridge and the marker would otherwise separate the restored skeleton.

If the expanded middle is not 2-connected, at least one such logical separation occurs. Otherwise expansion preserves 2-connectivity by the bypass and block-chain checks of [the two omissions](every_slot_return.md#a-small-block-chain-after-two-edge-omissions). At a logical cut vertex use the two expanded sides with that joint. At a bridge, cut the actual connecting slot on a joining edge or at an identification. This is possible even for a single nonbare child, since its outer interfaces are real edges or identifications. On each side keep an attachment joint of degree at least two, dropping a leaf joint if necessary. Each side retains its two opposite contacts, has all other degrees full except for at most one additional unit of truncated deficit, and the [site bound](site_deficit.md) gives a nonnegative gain between those contacts. If the deleted joint was a leaf, the one extra loss is at its neighbor. If the bridge cut was a real edge, each side lost only one incidence to begin with. Thus a good permutation exists.

Now suppose the expanded middle is 2-connected. Each gain is at least minus two. If a crossing \(x,y\) has gain minus two, use [the four-bivalent equality reduction](four_bivalent_equality.md). In the chorded hexagon case both crossings in the opposite matching have positive gain by direct inspection. In the other case the two spares occur one per piece. Let z be either spare and let u,v be the two ends in its piece on the x and y sides, respectively. Write \(d_1,d_2\) for the distances from u,v to z there. The common end distance of the two pieces is r, with maximum \(2r\). Write \(p_x,p_y\) equal to one or two for the short costs on the x and y links from the indicated terminal into either piece. Then
\[
 \begin{split}
       d(x,z)&\le p_x+d_1,\qquad d_1\le r+d_2,\\
       M(x,z)&\ge(2p_x-1)+2r+2p_y+2d_2\ge 2d(x,z)+1 .
 \end{split}
\]
For the second line start toward the **other** piece on the long choice, traverse it at its maximum, cross the far link through y, and use a v,z turn of at least twice distance by the one-spare estimate. The steps lie in disjoint pieces with only the stated attachments. The same holds starting at y. Hence the matching not using \(x,y\) is good. This proves the assertion.

## An unavoidable change of starting price

Here is the key use of [adjusted start charges](four_start_charges.md). Consider a middle which is not good and has no positive gain. Write a table
\[
                            T_{ij}=p_i+q_j+d_{ij}
\]
for **any** nonnegative integer row and column costs. Then two entries have distinct values \(x<y\le2x\).

To see it, the distances in any row or column are within a factor \(3/2\). Indeed a simple path for the nearer entry can visit the other endpoint on the same side by 2-connectivity. If the two distances are a and \(b\ge a\), this gives \(2a\ge b+(b-a)\). The same reasoning applies in both directions.

Suppose distinct entries always differ by a factor greater than two. The largest corner must agree with one of its two neighboring corners. Otherwise it exceeds their sum, whereas its own distance is less than the sum of the neighboring distances and the other costs are nonnegative. After transposition and relabeling take \(T_{00}=T_{10}\) to be that largest value and \(x=d_{01}\le y=d_{11}\). Then
\[
             T_{11}-T_{01}=y-x+d_{00}-d_{10}.
\]
Here \(0\le y-x\le x/2\), and when \(d_{00}\ge d_{10}\) their difference is at most \(d_{00}/3\le x/2\). The reverse difference is at most \(d_{10}/3\le y/2\le3x/4\) when positive. Thus \(|T_{11}-T_{01}|\le x\le\min(T_{11},T_{01})\), forcing equality also in that column. The distances satisfy \(d_{00}+d_{11}=d_{01}+d_{10}\). By the adjusted-start theorem some gain is positive, a contradiction.

## From independent turns to a whole interval

Suppose (2) fails on every indicated turn. Stop a nonzero turn with endpoints at distance d and maximum M at its first price reaching \(\min(M,2d+1)\). Its consecutive steps through there are at most \(U+1\). Indeed a larger step has its lower endpoint at most \(2d\). Start with the independent sum of the selected crossing intervals. Its width is at least U, and its excess at least k. Append each stopped menu using all its translates of the available interval. They overlap or abut, so each contributes at least \(\min(M-2d,1)\) in excess. Zero turns contribute zero. The lower price of the resulting full interval is exactly the sum of the chosen crossing lowers and the shortest turn distances.

If all cuts have the high contact on the same prescribed side, choose at each such cut a crossing leaving a high contact of that side unused as an endpoint. Every middle turn then has at most one unit of truncated deficit, so all gains are nonnegative. Thus the total excess is at least k. If a singleton is present it cannot supply the high contact in question and the selection rule was on its other side.

It remains to handle all-bivalent middles. Choose one good permutation on each of the g good middle regions. Impose exactly these relations on the orientation variables. Each group joined by good permutations is now controlled by a single free binary choice, in either direction. The remaining \(k-1-g\) transitions each allow every pair of states, with gains at least minus one. **Every** feasible assignment therefore gives an interval of excess at least \(g+1\). If \(g\ge2\), this is already enough for three units.

Of the free transitions let u be those with at least one positive gain. Choosing alternate members of their ordered list gives at least \(\lceil u/2\rceil\) with disjoint pairs of variables. Set those pairs to give positive gains, improving the total bound by at least \(2\lceil u/2\rceil\).

Let v count the remaining transitions, with no positive gain. Choose every third member of this ordered list, starting with the first. Their pairs of variables are separated by at least one other variable, and there are at least \(\lceil v/3\rceil\) of them. For this argument fix all other variables arbitrarily. The lower price of the whole route is a sum of nonnegative unary terms and two-variable terms on successive variables. Each of these selected pairs now controls a separate table of the form just proved, after permuting indices within the pair. Include the boundary terms toward its fixed neighbors in this table. No term depends on two different selected pairs.

Use the two values \(x<y\le2x\) on each table, initially all at their lower choice. Change them one after another to their upper choices. Each change increases the total lower price by at least one and at most its current value since that value includes x. Hence the separately realized intervals of excess \(g+1\) overlap at every step. Their union contains an interval of excess at least \(g+1+2\lceil v/3\rceil\). These are alternatives on individual physical routes. No simultaneous use of different routes on overlapping vertices is made.

Taking the best of these estimates yields at least
\[
                  g+1+2\max(\lceil u/2\rceil,\lceil v/3\rceil)
\]
in excess. Since \(k=g+1+u+v\), this is at least three for \(k\ge3\), and at least \(2k/5\). This proves (1).

## Scope of the gap

The bound (2) puts a large price difference at a turn **before the first strict doubling gain**, or at the step crossing that threshold. At a least-order failed singleton, for any \(R_*>0\), it therefore gives either \(x'-x>R_*x\) in that three- or four-contact region or \(d\ge (U+2)/(2R_*)\). Its extra contacts are important. A bound on relative gaps of all ordinary constituents cannot simply be applied to the prices of this region. Nor has a large family of such cuts been proved necessary. The [separate no-hit test](linked_cut_gaps.md) uses a smaller early cutoff, and can use a single chosen cut, under the additional absence of \(2^j-2\) in the root terminal spectrum.

## Finite controls and dependencies

The proof uses the [adjusted four-contact theorem](four_start_charges.md), including the earlier computer-assisted private transit estimates. Run `python -B check_four_start_charges.py` with assertions and compare the [receipt](check_four_start_charges.txt). The control computes all simple turn extrema on 68 generated small physical graphs with the degree conditions, tests 13,944 adjusted charge choices, examines 140,800 row and column offsets, and computes the actual unions for 606,120 orientation assignments on 2,400 synthetic chains. It also checks the price-window arithmetic of [the slot deletion test](slot_omission.md). This is finite testing of formulas. It neither proves the separator theorem nor exhausts all physical graphs.

For the no-hit case, run `check_cut_compensation.py` and `check_linked_cuts.py` with Python and compare their [cut](check_cut_compensation.txt) and [linked](check_linked_cuts.txt) outputs. See [the cut changes](cut_compensation.md), [simultaneous omissions](second_omission.md), [several changes](several_omissions.md), [the shore donor](shore_compensation.md) and [incidence tests](wire_incidences.md) for the scope of the actual modifications.
