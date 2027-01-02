# A quantitative separation theorem for unbounded arm banks

2 January 2027 UTC. This applies also to ordinary arms without diagonal contacts and to cells without an eight-step extension. The distance is in the graph with the two original hubs and a **bounded list of additional real sites** deleted. There is no assertion of such separation in the original punctured graph without the extra list. The bounds on the distances are sharp for the indicated local geometries with degree losses.

## 1. Statement

Let X be a simple dyadic-free graph of order at most the one-defect cutoff N. Use one of the following lists of m disjoint pieces with two common hubs s,y outside the pieces.

* Cleaned arms \(s-v_i-b_i-y\) with \(p_i-v_i,c_i-b_i\). The four sites of a piece include both ports. The two internal arm sites are cubic with their specified neighbors.
* Diagonal cells as in [PortRing §1](PortRing.md#1-the-remaining-port-distances), either bare or singly collared. Use the whole five- or six-site cell. As in the arm case the only available sites for paths to other cells off the hubs are ordinary roots, here among p,c,w and the tip if present.

Then with absolute effective \(\epsilon>0,\ C<\infty\), there exist at least \(m^\epsilon/C\) pieces and a set Z of at most \(2^{520}\) ordinary sites outside the chosen pieces such that in \(X-\{s,y\}-Z\) every two of them are at distance at least
\[
                \boxed{18\ \text{for arms},\qquad
                           40\ \text{for diagonal cells}.}       \tag{1}
\]
Disconnected pairs are allowed. One may first take a larger of the bare and singly collared sublists. All exponents in this argument are independent of the unknown physical order. Each additional deleted site is the common midpoint of shortest connections between all pieces then kept, for some even distance in the argument. In particular each such site has one different original neighbor for each finally chosen piece, so has degree at least the final list size. Those neighbors are taken in disjoint metric balls.

The key estimate will count *all* incidence records at one distance. It allows paths with a common prefix at a piece. The only numerical-minimum use in the proof is on an actual private-link projection of constant power cost. The theorem equally holds when this projection bound is given directly.

## 2. A finite calculation for paths and two simultaneous paths

From a fixed root x let \(S_x,Y_x\) be the certified internal prices to s and y including the final incidence. Use the following minimal choices.

| Root | \(S_x\) | \(Y_x\) |
|---|---|---|
| Plain arm p | 2 | 3 |
| Plain arm c | 3 | 2 |
| Diagonal p | 2,5 | 3,4 |
| Diagonal c | 3,4 | 2,5 |
| w | 3,4 | 3,4 |
| p,w tip | 3,4,5,6 | 4,5 |
| c,w tip | 4,5 | 3,4,5,6 |

For arms keep spare s,y prices \(R=\{3\}\), for bare cells \(\{3,6\}\), for singly collared cells \(\{3,6,7\}\). These are literal choices in a single other piece. For two different endpoint pieces of types x and y put
\[
\begin{split}
 U_{xy}&=(S_x+Y_y)\cup(Y_x+S_y),\\
 A_{xy}&=(S_x+S_y)\cup(Y_x+Y_y)\cup(U_{xy}+R).
\end{split}
\]
Each sum of sets here is a sum of one element of each. A path meeting its endpoint pieces only at those roots, missing both hubs and a spare piece, closes with any term of A. Two vertex-disjoint such paths on disjoint sets of pieces can form one simple cycle by turning each into an s,y path with an offset from U. The two sets of legs meet only at s,y.

For a distance d take integers \(0\le a,b<d/2\), types x on the left and y on the right, and \(L=d-a-b\). Imagine a simple path of r links of length L in a bipartite graph. Add back a at each left end and b at each right end to get
\[
                   T(r,i,j)=rL+h_i+h_j,\qquad
                      (h_0,h_1)=(a,b).
\]
Write \(x_0=x,x_1=y\). Here \(r\ge1,\ i,j\in\{0,1\},\ j=i+r\bmod 2\). The finite calculation gives one of these alternatives:

1. L is a power of two, allowing one or two.
2. \(T(r,i,j)+A_{x_i x_j}\) contains a dyadic.
3. Two values \(T(r,i,j)+u,\ T(q,i',j')+u'\) sum to a dyadic, with the corresponding u values in U.

In the last two cases the total link count is at most 248. For plain arms the statement holds for all \(1\le d\le17\). For each homogenous diagonal list it holds through 39 with just two exceptions at 39: \(x=y=w\), \((a,b)=(7,8)\) or \((8,7)\).

[rail_scales.py](rail_scales.py) produces the certificate for each successful row. It starts with the least positive r for each choice of end sides. Increasing r by two adds \(2L\) to the price. Try each larger power and add the requisite multiple of \(2L\), including when two paths are used. [The checker](check_rail_scales.py) verifies each returned chain length, parity, offset availability and exact power independently of the search. There are 24,702 projection rows, 152,889 single-path rows and 5,921 two-path rows. The two untreated rows in each diagonal test will be handled by another argument in §6. No inference that the search is complete at untested powers is needed.

## 3. How to pay for shared initial portions

Work in the graph with the hubs and any previous additional sites omitted. Assume a current list of n pieces has pairwise distance at least d. Set \(r_0=\lfloor(d-1)/2\rfloor\). Their closed balls of radius \(r_0\) are disjoint. In each ball run a breadth-first forest rooted at its sites in the piece, with a fixed choice of one predecessor at the previous level for every other site. All root-to-site paths used here have length equal to distance from the piece. For odd d a shortest link is obtained by choosing one edge between the two balls and using the two tree routes to its ends. For even d use one middle vertex at distance \(d/2\) from both pieces, one incident edge to each corresponding ball, and the two tree routes. These middle vertices are outside **all** the balls, by the lower distance bound. The two routes end at available roots since v,b have no outside incidence off the hubs.

Take a simple graph of links on the pieces at this distance, one link per indicated index pair. For even d require for now that all chosen middle vertices be distinct. We claim the number of links is at most \(C_0 n\), \(C_0=2^{512}\), for the successful distance ranges \(d\le17\) on arms and \(d\le38\) on diagonal cells. If a terminal or reserve choice is needed we will have many more indices than the length of the path used. Work first with a bipartite sublist retaining at least half the edges (a random cut suffices) and retain one ordered root-type pair, at loss factor at most 25. At each piece the fixed root now designates one physical site.

Consider a stage with the left and right roots moved a,b levels down their respective breadth-first trees. Each original piece may supply several current roots, all at the stated depth on its assigned side. Their forward subtrees are disjoint. Each original link retained in the stage runs between its designated new roots, using only forward paths and the old middle join. It has length \(L=d-a-b\). There is still at most one link per original index pair. In particular the neighbors of any current root have **different original indices**. An endpoint of a route can be moved back up its unique prefix to the piece at cost a or b.

Choose a maximal family of current links using distinct first downward tree edges at each root. When there is no downward step on a side there is no conflict on that side. Private middle joins, disjoint trees and the choice of first steps ensure a true internally disjoint realization of this simple link graph, with all open sites missing all current roots. Let u be the total number of current roots. The family has at most \(1024u\) links:

* At a power L every simple dyadic cycle in the projection would lift at that multiplier. The projection has order strictly below N since both hubs are absent. Thus it has at most \(2u\) links.
* Otherwise more than \(1024u\) links give a subgraph of minimum degree at least 1024 by successive deletions. On this one subgraph take the one or two alternating paths of §2, starting on the indicated sides, always avoiding every previously used **original** index. This is possible since at most 250 such indices need to be excluded at any choice. The two paths do not repeat a piece even at different current roots. Returning their ends up the prefixes is therefore simple and meets no other path. The original endpoint legs can be used. An unused piece for R is available since the degree alone requires at least 1024 different neighbor indices. No path visits that piece: tree portions are confined to their own balls and a middle vertex is outside all pieces. The closures in §2 are actual dyadic cycles, impossible.

Now each link outside the maximal family uses an occupied first branch on at least one side. Keep a larger class charged on the same side, assigning ties arbitrarily. Split the roots on that side by these occupied first branches, retaining one child root per such branch in use. At most twice the number of family links many child roots are needed. The number of new roots together with all the other-side roots is at most \(2049u\). Each leg on the split side has used a genuine downward step. Thus at each split the remaining sum of downward depths drops by one, and the new data are of the same type, including disjointness of the forward subtrees.

With j remaining total downward steps the ratio of all links to u is therefore at most \(8192^{j+1}\), by induction using \(1024+2\cdot2049\cdot8192^j\le8192^{j+1}\). At zero steps all links are private. The initial \(j+1\le d\) and the factor 50 above still give the stated \(C_0\). This step is the reason a single common arm of high multiplicity does not invalidate the estimate.

## 4. Even distances and arbitrarily repeated middle vertices

At \(d=2r\) make a bipartite incidence graph with current pieces on one side and any list of distinct possible middle vertices on the other. Only sites seeing at least two pieces at distance r are considered. Each incidence is realized by a path of length r using the fixed forest in the piece ball and one last edge. There is one incidence per piece and middle vertex. For n pieces and z middle vertices its size is at most
\[
                                  C_0(n+z).                    \tag{2}
\]
Indeed run §3 on the one moving side, grouping by its original root type x. At a steps down a tree each remaining link costs \(r-a\). Apply the projection directly if this is a power (including one). Otherwise apply §2 at data \(d=2r,\ a=b,\ x=y\), meaning both prefix costs equal the current a and both types equal x. Each link of length \(2(r-a)\) in the calculation is realized by **two** successive incidence links. Start and end at the piece side, so both ends have prefix cost a. Any requested parity of the number of double steps is possible in this interpretation. At most 496 incidence links are needed. Avoid all earlier indices and middle vertices. The same minimum degree and spare counts suffice. The split recurrence is unchanged and its cost is smaller. This proves (2).

Fix an even-distance stage and take a maximal system of pairs at distance d with one actual middle vertex per pair, all these vertices distinct, one record per pair. By §3 it has at most \(C_0 n\) pairs. Any distance-d pair outside it must use one of these middle vertices. If no middle vertex sees more than \(\sqrt n\) pieces, (2) applied to just these selected middle vertices bounds the number of distance-d pairs by
\[
                   C_0n+C_0(1+C_0)n^{3/2}.
\]
An independent set in the graph of these pairs has size at least \(c\sqrt n\) for an absolute effective c by \(n^2/(2e+n)\). Its distances are all greater than d.

Otherwise delete a middle vertex seeing more than \(\sqrt n\) pieces and retain all pieces it sees at distance r. Repeat at that same d with the new list and additional deletion. While the current size stays above \(2C_0\), this can occur at most \(2C_0\) times. In fact in the graph **at the start of this d stage** every removed midpoint sees every surviving piece at distance exactly r. Each of these distances is at most r by restoration. It cannot be smaller since at least two surviving pieces reach that site within r, and their original distance was at least \(2r\). Use (2) on that original graph with the surviving pieces and all the removed middle vertices. If their number is z and the current size is n then \(nz\le C_0(n+z)\), giving the claim. There is a distinct true neighbor per surviving piece on the realizing paths because the balls of radius \(r-1\) are disjoint.

## 5. Quantitative iteration

At odd successful d the simple link bound applies to the entire distance-d graph. One step keeping an independent set costs at most a factor \(2C_0+1\). At each even d we take at most \(2C_0\) square-root selections followed by at most one further square-root bound. If the list ever falls to \(2C_0\) or smaller, keep one piece and stop. For each fixed number of stages the resulting size has a lower bound \(m^\eta/B\) for effective absolute \(\eta>0,B<\infty\). For example use a factor of \(1/[10(C_0+1)^2]\) and exponent \(1/2\) for each of \(38(2C_0+1)\) possible steps, padding by identity steps. On small lists the one-piece rule suffices. The number of removed middle vertices is at most \(38C_0\). The use of finite constants here has no connection to an ambient asymptotic uniformity assumption.

This already proves the arm statement. For a diagonal list it leaves distance at least 39. We take one additional step.

## 6. The odd distance 39

Consider a clique in the remaining graph of pairs at distance 39. Pick a shortest link for each pair using the chosen forests and its one central edge, as in §3. Order the vertices. Color each ordered pair in increasing order by its two endpoint root types. For each triple \(i<j<k\) record the common prefix lengths at the three pieces for the two incident links among the triple. If two roots at one piece are different, record a separate symbol at that position. By finite Ramsey, a sufficiently large clique gives 1,024 ordered vertices with uniform pair and triple data. More explicitly one may take clique threshold
\[
                   K=R_2(R_3(1024;21^3);25)
\]
where \(R_l(t;c)\) is the c-color l-uniform Ramsey number. These are effective by the finite pigeonhole recurrence: to extract a sequence whose earlier \((l-1)\)-tuples have fixed colors on every later last element, keep one largest color class for each newly created tuple, and then apply the lower-uniformity bound. The number of choices is finite with a computable initial size.

In the selected list partition off an earlier and a later half. For links crossing between the halves the common prefix depths on their respective sides are fixed a,b, each between zero and 19. Indeed all links from one site in a given direction use the same root in its piece. Any alternating path on different indices has price \(r(39-a-b)\) plus the two terminal prefixes. At an internal vertex of the path join just the remaining tails of the two tree paths at their last common site. This is simple by the tree structure and disjointness of the balls. On a circuit omit all terminal prefixes. Thus a power step yields a four-link dyadic circuit directly. Otherwise §2 suffices with the same private paths and closures unless the exceptional data occur.

In the exceptional rows both types are w. The middle entry of the triple color is then a genuine common depth c. It is at most \(\min(a,b)=7\): at an interior index with at least two neighbors in each direction, every incoming path agrees with every outgoing one for those c steps. Now use **increasing** paths, in which all intermediate common depths are c. The prices are \(r(39-2c)+2c\). These are precisely the prices of the \(a=b=c\) row with both types w, with no constraint on the endpoint sides. The odd step \(39-2c\ge25\) is not a power. This nonexceptional row supplies the one or two paths on disjoint ordered lists, with the same valid closures.

This excludes the clique. The ordinary two-color bound \(R(K,t)\le\binom{K+t-2}{K-1}\) follows by induction at one vertex using its neighbor and nonneighbor sets. Hence even this last step gives an independent set at least a fixed positive power of the remaining list size up to an absolute factor. This proves (1).

## 7. Sharpness as local geometry

For any number of ordinary arms attach at the p port of each a path of length three to a fresh branch vertex. Join every pair of branch vertices by a private path of length twelve. For bare diagonal cells instead attach at p by length eight and use price twenty-four on each joining link. All open sites are new and private and the two original hubs are retained. Write a for the attachment length and L for the joining length. The distances of the pieces off s,y are respectively \(2a+L=18,40\).

These are simple physical dyadic-free graphs. In the original bank the single-piece cycles and cycles using two s,y paths avoid powers (prices three, or three and six). A cycle wholly in the subdivided clique is divisible by three. Any other cycle using clique links has one or two outside connections through the bank: the only exits of a branch to the bank are its single stem, and every connection of two different pieces needs a hub. With one outside connection the price is
\[
                       jL+2a+A_{pp},\qquad j\ge1 .
\]
With two such connections both hubs are used once each and all four pieces are distinct; the possible prices are in
\[
                       jL+4a+U_{pp}+U_{pp},\qquad j\ge2 .
\]
The arbitrary internal route inside each endpoint piece uses only the listed prices. In the arm case powers from 16 onward have residues 4 or 8 modulo 12; in the diagonal case powers from 32 onward have residues 8 or 16 modulo 24. The displayed sums miss the respective residues, and no smaller powers are reached. The checker also enumerates the actual compressed cycles of the five-piece examples.

Deleting a bounded set of ordinary sites can disrupt the direct paths for only boundedly many indices after setting aside both ends of every interrupted link and each affected attachment. Thus these models prohibit any growing sublist with the next larger separation after boundedly many such deletions. They have arbitrarily many low sites. The construction addresses sharpness for the local geometry, with the order comparison for the theorem understood separately. It does not preclude a stronger conclusion in the true minimum.

## 8. A joint conclusion at the true minimum

Apply [ArmPacking §1](ArmPacking.md#1-a-finite-lower-bound-on-independent-connections) **again after making the selection**, with just these t indices as the arm list, and \(W=Z\). All the unselected arms remain in the physical host, available as ordinary sites in that proof. There are at least
\[
                              (t-2|Z|-3)/14
\]
simultaneous inter-index connectors avoiding Z and both hubs, using each selected index at most once. Each actual connector has price at least the applicable bound in (1) simply because it joins two of the selected pieces in the stated punctured graph. In the diagonal case it may visit other roots within an endpoint cell. One may trim to the last visit of the first cell before the first visit to any other selected cell if needed. Trimming need not preserve the distinct-index property if a third cell is used. The original packing already has it at the designated **port endpoints**.

One may also pay the joint price transversal through any \(B=o(t)\) as in ArmPacking §2. Apply (1) there with the union of that transversal and Z, dropping only \(o(t)\) from the lower bound on the packing count. Thus there are linearly many in t simultaneous actual connections both separated and avoiding all the stated offset prices through B. These lower bounds on length and multiplicity do not supply an upper bound on arbitrary same-pair detours or a powered sum.
