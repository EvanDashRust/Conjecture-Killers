# Variable total length at a fixed pairing with unbounded internal degrees

29 December 2026 UTC. A finite theorem, independent of N. It is a variation result. In the cubic case [the earlier step theorem](every_feasible_steps.md) gives a stronger step of one or two under an edge boundary condition. Here the minimum degree condition permits arbitrary higher degrees, and the boundary condition is on **vertices**. Triangles are allowed.

## Theorem

Let G be a finite simple graph without a square or an octagon. Give four distinct ports and a specified pairing into two pairs. A linkage is two vertex-disjoint simple paths joining these very pairs. Assume all four ports have degree at least two, every other site has degree at least three and every nonempty set avoiding the ports has at least three distinct outside neighbors.

If the pairing is feasible then it has at least two distinct total prices. No connectivity assumption beyond those stated and no upper bound on path lengths or vertex degrees is required. The two linkages need not be disjoint from each other. In an actual subgraph the outside-neighbor condition must hold in the tested graph itself.

Suppose the conclusion fails, and among all failures take one of least order. Every linkage of its specified pairing has the same total price. Take any one and name its two paths P and Q, the rails. Directions can be chosen independently. Replacing just a portion of one rail by a path internally off both rails, or by a chord, preserves the pairing. Thus each such return has cost **exactly** its span. There are no same-rail chords and no site outside both rails sees two different sites of one rail, since a two-step return would close a square.

## Auxiliary observation about exact paths

We will use the following elementary form of the [fixed-pair observation](fixed_two_spare_step.md). In a simple square-free 2-connected graph with terminals x,y, if **all** x,y paths have the same price, there are four different bivalent sites off the terminals, two of which have a common neighbor in the graph.

Indeed choose two internally disjoint x,y paths. Neither can be a direct edge, since the other is longer then. If a path joined their open interiors, internally off the two paths, we could change rails once in each starting direction. The two new path lengths sum to the two old ones plus twice the positive joining cost. Thus the open rails are in different components after x,y are removed.

Take each such component with the two poles restored. Every vertex lies on a pole passage there by two disjoint first hits of the pole set. Consequently it consists of a chain of blocks and bridges between the poles. A nonbridge block on that chain again has constant price between its contacts by substitution. Each of its internal bivalents off its contacts is bivalent in the original graph, since only the contacts can be chain joints or original poles. Descend to such a block whenever possible, strictly decreasing order. At the last block there are at least two separate paths of the same length with all internal sites bivalent. They cannot have length two by the square exclusion. Two of their first internal sites see the same pole in the last block, and there are at least four internal sites altogether, as required.

## 1. A component away from both rails

Let W be a component after deleting the two rails. It sees at least three distinct rail sites. It sees at most two on either rail. Indeed connect three contacts on one rail by a tree with them as leaves and with interior in W. Their tree pair distances would equal the three separations on a line. The two distances using the middle leaf sum to strictly more than the other, a contradiction.

### Two plus one

Suppose W sees P twice, at x and y, and Q once, at z. Keep W with x,y and just the edges touching W in that graph. All its vertices lie on x,y paths. Otherwise the part off the union of these paths would attach at a single site and have only that site and z as possible outside neighbors in G. Consequently this graph becomes 2-connected upon adjoining its pole edge. Every internal bivalent has a direct edge to z. No two such bivalents can be joined by a path of length two or six in the graph, by square and octagon exclusion.

All x,y prices are equal. There cannot be a nonbridge block in their chain. By the auxiliary observation it would have two internal bivalents with a common neighbor, and their further edges to z would make a square. Thus the chain is just a path, necessarily of length at most three by the distance-two test on its internal sites. A two-edge path is impossible by the square test. Thus W is a single edge, and both its ends are adjacent to z. At the Q end both vertices of W have the common contact z. We retain this case for a separate argument. Exchanging P and Q gives the same result.

### Two plus two

Now W has two contacts on each rail, named \(a_1,a_2\) and \(b_1,b_2\). Suppose W contains a nonbridge block D. For each of the four contacts a use its set \(S_a\) of sites in D accessible from a by going into W and stopping at the first visit to D. Each set is nonempty. For \(s\in S_{a_1}\) and \(t\in S_{a_2}\) with \(s\ne t\), all simple s,t paths in D have equal prices. The two first-hit approaches are disjoint since different attachment sites in D imply disjoint hanging parts of W. Fix them and use the same-rail test. Similarly for the b contacts.

No one vertex s of D can have constant prices to two different other sites u,v. A simple s,u path through v and a simple s,v path through u exist by 2-connectivity, requiring each constant to be strictly greater than the other. Thus \(|S_{a_1}\cup S_{a_2}|\le2\). Indeed any element of one set has at most one different element in the other, so if either has size two the other is a subset of it. Likewise for the b sets.

All D sites with an incidence outside D in G belong to these four sets. A component hanging off D inside W must reach some rail contact since otherwise it would have just one outside neighbor. Thus at most four D sites can be bivalent in D. If either pair offers two distinct first hits, choose those as terminals in D. The auxiliary observation contradicts constant price there. Otherwise each pair is confined to one attachment, so the other vertices of D, a nonempty set, have at most two outside neighbors. This too is impossible. W is a tree.

A leaf of W must meet one contact on each rail. No two leaves use the same pair, by the square test. Two leaves using different contacts of P have tree distance equal to the P separation minus two, and likewise on Q. If at least three leaves occur, a pair differs on both rails. Thus all distinct leaf pairs have the same distance d. Three leaves force d even by the tree distances to their median. At \(d=2\) the same-rail return costs four and closes an octagon. At \(d\ge4\) take a leaf and the next tree site u. This site has tree degree two, since otherwise two leaves in different further branches would be at distance \(2d-2>d\). Hence u needs a rail contact. On that rail its label must be the same as the leaf's, since their distance is one. But on this rail some other leaf uses the other label and is at distance \(d-1\) from u, impossible.

A single vertex cannot see four contacts under the square test. Hence W is a path. If its two leaves differ on both rails, no internal vertex can meet a rail, since its distance to the end with the other label would be too short. It follows that W is one edge. If they differ only on P, write d for the tree distance. All internal vertices must meet Q, and the second Q label must be present somewhere. It can occur only at the midpoint, since it must have equal distances to the two ends. Thus d is even and all other vertices have the same Q label. For \(d=2\) the two ends give a square. For \(d=4\) use the sites next to the midpoint and for \(d\ge6\) use the first and third sites for the same square. This proves the classification.

In the two-plus-two case the component is therefore an edge uv, with u seeing one site on each rail and v seeing a different one on each. On either rail those two sites are three steps apart. This conclusion applies to every linkage of the given pairing.

## 2. An order test that permits repeated tips

Call a direct P,Q edge a rung. In any two subintervals of the rails with at least two sites each, the following configuration is impossible.

* Each of the two extreme P positions has a rung to an interior Q position, possibly both to the same position.
* Each of the two extreme Q positions has a rung to an interior P position, again allowing equality.

Retain the two tails of each rail outside its interval, and retain on each the segment between its two interior hits. The latter segment can be a single site. Use the rungs to connect the P tails through the retained Q segment, and the Q tails through the retained P segment. The two paths are disjoint and the pairing is unchanged. Four rungs have replaced four positive lengths, so equality requires all four removed intervals to have length one.

With all tips distinct the removed edges with the four rungs form a simple 2-regular graph on eight sites, alternating rail edges and rungs. It is an octagon or a pair of squares. With a repeated P tip, the P interval has length two. The initial Q extreme and the adjacent Q interior site seeing a P extreme give a square with that P extreme and the repeated P tip. The same argument works if the repetition is on Q. This proves the order test, including the four distinct-rung patterns in [the earlier proof](every_feasible_steps.md#four-direct-rungs).

## 3. Flips and a smaller rectangle at a common neighbor

Suppose there is still an off-rail component. Recall that it is a single edge uv with its two endpoints each contacting both rails. Its two contacts on any one rail are either equal or at separation three. At least one rail has distinct contacts, say \(P_0,P_3\) at u and v respectively. Replace \(P_0P_1P_2P_3\) by \(P_0uvP_3\), retaining the coordinates at the occupied positions. Call this a flip. The pairing and price are unchanged. By Section 1 the old middle sites form one new off-rail edge, because they are adjacent. It follows that in the original linkage **both \(P_1,P_2\) are cubic with just one direct rung each**, and their Q images either coincide or have gap three. This holds again after any sequence of flips.

If u and v both reach a single site y on Q, then the Q images of \(P_1,P_2\) must be distinct. Indeed a common image \(y'\) gives a square through \(P_0,P_1,y,u\) if \(y'=y\), and otherwise the octagon
\[
                    P_0P_1y'P_2P_3vyuP_0 .
\]
Thus by flipping we can always obtain an off-rail edge with distinct contacts on both sides. If any off-rail edge with coincident contacts is ever possible, the resulting edge with distinct contacts has a pair of middle sites with a **common image**, namely u and v after the flip.

We now exclude this last arrangement by order minimality. Orient and translate the rails so that u of the edge with distinct contacts sees \(P_0,Q_0\), v sees \(P_3,Q_3\), and \(P_1,P_2\) both see \(Q_q\). These are fresh names. The Q middles also have one direct rung each.

### Locating the common image

We can assume \(q\ge8\) by simultaneous reflection. Indeed q cannot be 0 or 3 by a square. To either of those positions there are paths of lengths four, five and six from \(Q_q\) off the Q rail. For example toward \(Q_0\) use
\[
     Q_qP_1P_0uQ_0,\qquad Q_qP_2P_1P_0uQ_0,\qquad
     Q_qP_1P_2P_3vuQ_0.
\]
So q has distance different from 2,3,4 to both positions, excluding every integer from \(-4\) to 7.

Let p be the smaller P image of \(Q_1,Q_2\). They either both reach p, in which case \(p\ge8\) or \(p\le-5\) by the same test, or reach p and \(p+3\). In the latter case, apart from \(p=0\), p is at least 3 or at most \(-3\), since positions 1 and 2 on P already have their sole rungs. At \(p=0\), the rung \(Q_1P_0\) makes a square with \(Q_0,u\), while \(Q_1P_3\) makes the octagon \(P_0 P_1 Q_q P_2 P_3 Q_1 Q_0 u P_0\). If \(p\le-3\), use some \(Q_iP_p\) and the two replacements
\[
                 P_pQ_i\ldots Q_3vP_3,
                   \qquad Q_0uP_0P_1Q_q .
\]
These cost at most nine instead of \(3-p+q\ge14\). If \(p=3\), a rung from \(Q_2\) to \(P_3\) gives a square. A rung from \(Q_1\) gives an octagon
\(P_0P_1Q_qP_2P_3Q_1Q_0uP_0\). Thus \(p\ge4\). With different images the rungs must be \(Q_1P_{p+3},Q_2P_p\). Otherwise
\[
              P_0uvQ_3Q_2P_{p+3},
                 \qquad Q_0Q_1P_p\ldots P_1Q_q
\]
cost \(p+7\) instead of \(p+3+q\). In all cases there are rungs \(Q_2P_p,P_2Q_q\), and at least one, here the latter, permits moving the index 2 to 1 without changing its opposite site.

### Every interior contact stays in the rectangle

Consider \(P[3,p]\) and \(Q[3,q]\). Any connection from \(P_i,\ 3<i<p\), to Q internally off the rails must end in \([3,q]\). In this assertion it suffices to consider direct rungs and passages through one off-rail component. Such a passage is disjoint from uv.

Suppose the end is \(Q_j\) with \(j>q\). Use these four connections, in P order, for \(h=1,2\):
\[
               P_hQ_q,\quad P_3vuQ_0,\quad P_i\to Q_j,\quad P_pQ_2 .
\]
The middle two have the extreme Q ends. The surgery of Section 2 therefore gives two disjoint paths with the old pairing. Changing h alone changes their total by one. This is impossible. The procedure works for any price of the new connection.

For \(j<3\) the ends 1 and 2 have already used their unique direct rung, so \(j\le0\). Now take
\[
                P_0uvQ_3,\quad P_hQ_q,\quad P_i\to Q_j,\quad P_pQ_2 .
\]
The middle two again have the extreme Q ends. Moving h changes the length of the retained middle P portion by one, the same contradiction.

The rule holds from Q to P as well. For clarity, when \(3<j<q\) and \(i>p\) use, in Q order,
\[
                 Q_2P_p,\quad Q_3vuP_0,\quad Q_j\to P_i,\quad Q_qP_h .
\]
For \(i\le0\) use
\[
                 Q_0uvP_3,\quad Q_2P_p,\quad Q_j\to P_i,\quad Q_qP_h .
\]
In both lists the two middle connections have the extreme P tips. The P middle interval changes by one. Neither 1 nor 2 is a possible exterior P end by the single-rung property.

Take every off-rail edge component touching a site of the **interior** of either interval. All its contacts on the other rail are in the indicated closed interval. So are all its contacts on the starting rail. Indeed a contact pair of gap three starting strictly inside cannot extend below 3, since positions 1 and 2 already have their unique direct rungs. To extend strictly above q from the Q interior it would have to straddle the position q. This would force \(Q_q\) to be a middle site of that flip, impossible because it already has two direct rungs. This argument works also for p when it is a common image. Otherwise the P sites \(p+1,p+2\) are already cubic and have just one direct rung each. To see this, flip Q on \([0,3]\). The old Q middles give an off-rail edge with P contacts p and \(p+3\). Thus \(P_{p+1},P_{p+2}\) have unique direct rungs in that linkage, and cannot touch another off-rail edge of the original linkage. These are the only two possible sites strictly beyond p that could be reached by a three-step span starting below p. This proves the rule for the whole component.

### The smaller problem

Keep these edge components with all their edges, both rail intervals, and all direct rungs between them. Every interior rail site retains its whole star. On each rail call a site used if it has a retained incidence off that rail. There are at least two used sites on each rail. This holds on Q since \(q\ge8\). If only one site of P were used, a retained off-rail component could only have that common P contact. But its two Q middle sites, strictly inside \([3,q]\), would have distinct direct images by the flip test at a common target. This would give two used P sites. In the absence of retained components, the consecutive internal Q sites would all reach a single P site, giving a square. No used P site at all is impossible for the same reason.

Trim each rail interval to its first and last used sites. No retained nonrail incidence disappears. The four new ports at the two ends of each trimmed rail have degree at least two. All remaining internal vertices keep every original neighbor. In particular any set of these internal vertices misses all four old ports and still has three outside neighbors. The new graph is strictly smaller, omitting at least the original off-rail edge component uv. The retained rails give the prescribed pairing in the new graph. Any change of total price there would extend by the old rail tails to a change with the original pairing, since the retained off-rail components were wholly off the original rails.

This contradicts minimal order. Thus across **all** linkages in our minimum there is no off-rail edge with equal contacts on one side, and no flip creating one. This proof uses minimality only for the stated finite linkage problem. It does not compare a graph of order N with a different degree class.

## 4. The two distinct images on both sides

Thus any remaining off-rail edge has distinct contacts on both sides. Align them again as \(P_0,Q_0\) at u and \(P_3,Q_3\) at v. On each rail the two middle sites have one direct rung each and their images on the other rail have gap three, by the exclusion just proved.

We show that the two Q images of \(P_1,P_2\), and the two P images of \(Q_1,Q_2\), are on intervals **disjoint** from their respective \([0,3]\). This part needs extra tests at the endpoints, which might have several rungs.

### Hitting 0 or 3

By reflection and exchange of rails suppose a P middle site reaches Q position 3. It cannot be \(P_2\) by the square through \(P_3,v,Q_3\). Thus \(P_1Q_3\) is a rung. A rung \(P_2Q_0\) gives the octagon
\[
                        P_0 P_1 Q_3 v P_3 P_2 Q_0 u P_0.
\]
So \(P_2Q_6\) is required. Write \(Q_1P_a,Q_2P_b\) for the other two middle rungs and \(p=\min(a,b)\). Neither a nor b can be 1 or 2 because their P sites already have a unique rung. If \(p=0\), either \(a=0\) gives a square \(Q_1Q_0uP_0Q_1\), or \(a=3\) gives the octagon \(P_0P_1Q_3Q_2Q_1P_3vuP_0\). Therefore \(p\ge3\) or \(p\le-3\).

For \(p\ge3\), \(a=3\) gives an octagon \(P_0P_1Q_3Q_2Q_1P_3vuP_0\), and \(b=3\) gives a square. Otherwise \(p\ge4\). Replace the two intervals from 0 to \(p+3\) and from 0 to 6 by
\[
         P_0P_1Q_3Q_2Q_1P_a\ldots P_{p+3},
                 \qquad Q_0uvP_3P_2Q_6.
\]
They are disjoint and cost \(10+(p+3-a)\le13\) instead of \(p+9\). Equality requires \(p=a=4\), giving an octagon \(P_0\ldots P_4Q_1Q_0uP_0\).

For \(p=-3\), either \(a=0\) gives a square, or \(a=-3\) gives an octagon \(P_{-3}\ldots P_1Q_3Q_2Q_1P_{-3}\). For \(p\le-4\) take \(i\in\{1,2\}\) with \(P_{p+3}Q_i\) present. Use
\[
            P_p\ldots P_{p+3} Q_i\ldots Q_3vP_3,
                       \qquad Q_0uP_0P_1P_2Q_6 .
\]
These paths cost \(14-i\le13\) instead of \(9-p\). Equality requires \(p=-4,\ i=1\), giving \(b=-4\) and an octagon \(P_{-4}\ldots P_1Q_3Q_2P_{-4}\). All ellipses in these tests follow the indicated rail and may involve zero edges.

### Hitting the middle

The crossed edge \(P_1Q_2\) gives an octagon \(P_1P_2P_3vuQ_0Q_1Q_2P_1\), and similarly \(P_2Q_1\). Up to reflection take \(P_1Q_1\). The remaining direct rungs are \(P_2Q_y,P_xQ_2\), with \(x,y\in\{-2,4\}\). Opposite choices give an octagon by using those rungs and the two rail gaps of lengths two and four. With both equal to 4 use the two passages
\[
            P_0P_1Q_1Q_2P_4,\qquad Q_0uvP_3P_2Q_4
\]
of total nine instead of eight.

With both equal to \(-2\), flip P. The new off-rail edge sees Q at \(-2,1\), so its two Q middle sites have direct rungs at P separation three. The image of \(Q_0\) is the new \(P_1\), namely u. Hence the **original** \(Q_{-1}\) has a rung to \(P_{-2}\) or \(P_4\). The corresponding octagons are
\[
 P_{-2}Q_{-1}Q_{-2}P_2P_3vQ_3Q_2P_{-2},
       \qquad P_4Q_{-1}Q_0Q_1Q_2Q_3vP_3P_4 .
\]
These octagons use the original naming. No rule that \(P_{-2}\) could not have a second direct rung is needed.

### Disjoint images and the last flips

The two intervals of direct images have initial coordinates at least 4 or at most \(-4\). The [two disjoint-interval tests](every_feasible_steps.md#a-two-leaf-edge-and-its-immediate-neighbors) now apply. For clarity, write the P interval \([p,p+3]\) and the Q interval \([q,q+3]\).

If \(p\ge4,\ q\le-4\), choose \(i,j\in\{1,2\}\) giving direct rungs \(Q_iP_{p+3},P_jQ_q\). The disjoint replacements
\[
         P_0uQ_0\ldots Q_iP_{p+3},\qquad Q_qP_j\ldots P_3vQ_3
\]
each cost at most five, replacing a total at least fourteen. This also handles the reflected case. Take both intervals on the right by simultaneous reflection if necessary. If either direct pair is increasing, exchange the rails so we have \(Q_1P_p,Q_2P_{p+3}\). Use \(P_jQ_{q+3}\) from the other pair and take
\[
              P_0uvQ_3Q_2P_{p+3},
                    \qquad Q_0Q_1P_p\ldots P_jQ_{q+3}.
\]
Their total \(5+p+3-j\) is below \(p+q+6\). Thus both direct pairs are decreasing. If the off-rail endpoints occur in opposite orders, apply this rule reflecting one rail, so the two new pairs are increasing and on opposite sides.

Use the following sequence of [three flips](every_feasible_steps.md#three-successive-flips). Initially \(P_1Q_{b+3},P_2Q_b\) with \(b\ge4\). Flip P at \([0,3]\). The edge off the rails now has reversed order of contacts. Its P middles reach \(Q_0,Q_3\), to the left, so the Q middles reach rightward in increasing order. We get \(P_aQ_{b+1},P_{a+3}Q_{b+2}\) for \(a\ge4\). Flip Q at \([b,b+3]\). Now the direct rungs of the new Q middles (the former \(P_2,P_1\)) reach \(P_3,P_0\) in decreasing order to the left, so the P middles reach leftward in decreasing order, giving \(P_{a+1}Q_{d+3},P_{a+2}Q_d\) for \(d\le b-4\). The last four indicated rungs were all edges at the original positions, since the first two P endpoints were beyond 3 and the second two Q endpoints were below b.

Flip P at \([a,a+3]\). The off-rail edge has opposite contact orders, so one obtains rungs from \(Q_{d+1},Q_{d+2}\) to \(P_c,P_{c+3}\) for \(c\le a-4\), in increasing order. At least one of these latter P positions z is outside \(\{1,2\}\). It has never changed occupant. Neither has its Q partner j. In particular even \(z=0,3\) work, since only the **middle** two sites of a flipped interval change. We have on the original rails the following ordered lists and their images:
\[
\begin{array}{c|c|c}
   &\text{P sites}&\text{Q images}\\\hline
   z\le0 & z,1,a+2,a+3&j,b+3,d,b+2\\
   z\ge3 & 2,z,a,a+1&b,j,b+1,d+3 .
\end{array}
\]
In both rows the extreme Q images are in the middle, impossible by Section 2. Thus no component off the rails exists.

## 5. Only direct rungs remain

Every site has a rung by its degree. Choose an inclusion-minimal subset covering both rails. Each selected edge has an endpoint of selected degree one, since otherwise it could be omitted.

As long as both rails have at least two sites, some selected edge must join two extreme positions by Section 2. Otherwise all four extremes would have interior partners, with coincidences explicitly allowed there. Pick such a corner edge. If both endpoints have selected degree one, remove both endpoints. Otherwise remove only the degree-one endpoint. Remove that selected edge as well. Both intervals stay contiguous and fully covered, and the square prohibition and Section 2 apply on all remaining subsets. The property that each edge has a degree-one end persists.

When an interval first drops to a single site, the other can have at most two sites since three consecutive positions all reaching one site give a square. Removing only one endpoint at this final step must have left two sites opposite, so before removal there was a covered two-by-two rectangle. Such a rectangle contains a matching of two rungs, hence a square. Removing both endpoints must have started from a two-by-two or a two-by-three rectangle. In the latter case the remaining singleton sees both other sites, including the one adjacent to the deleted corner, again giving a square. This final contradiction proves the theorem.

[Checks](check_unbounded_pairing.py) and [receipt](check_unbounded_pairing.txt) test ordered incidence systems, terminal coincidences in the four-rung rule and the extra endpoint and overlap cases of the flip argument. This is a written result with finite controls. Obtaining the stated hypotheses at a cut in an ambient graph is a separate step.

## Cyclic application with one or two visits

Take any family of pairwise vertex-disjoint subgraphs of a graph avoiding squares and octagons, each with four ports as above. Require that all edges from each subgraph to the exterior use its ports, and that the subgraph is 2-connected. Let an actual simple cycle meet every subgraph in the family in either one positive-length arc between different ports or two vertex-disjoint positive-length arcs with all four ports as ends. On a twice-visited piece the theorem just proved gives an alternative with a different total and exactly its current pairing. On a once-visited piece there are at most two other bivalents, so the auxiliary observation gives the same conclusion with a single path. The latter path may pass through an old unused port. It does not meet the rest of the cycle, since that piece had exactly the stated intersection.

All substitutions can be made independently and the result is still one simple cycle. If k pieces are used in this way the cycle lengths include at least \(k+1\) distinct integers. Start with the shorter actual choice at each piece and change one at a time. The different sizes of the changes do not matter. On [the cycles near a power](cycle_reserve.md), or on any cycle at sublinear edge distance on that scale, this implies **\(k=o(c)\)** by the fixed-pairing bound there. This includes arbitrarily large pieces. Neither an assumption about the other matchings nor a prescribed parity of the local change is required.

One sufficient placement is a family of disjoint 2-connected induced shores with exactly four leaving edges at four distinct ports, satisfying the stated vertex-neighbor requirement off the ports. Any visiting cycle lying wholly inside none of them has exactly the indicated intersections. A repeated boundary contact giving a zero-length visit is not covered by this corollary.
