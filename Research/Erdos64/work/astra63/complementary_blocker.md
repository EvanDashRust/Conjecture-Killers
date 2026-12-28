# The complementary obstruction at a proper passing occurrence

This gives a second kind of finite witness next to [the simultaneous comparison](balanced_departures.md). A failed replacement produces a witness **using** a changed piece. The comparison here forces cycles **avoiding** a prescribed piece. No upper bound on exterior order, ratio, or degree is used.

## A comparison on the exterior alone

Take an order-minimal failed weak singleton X below N with two bivalent terminals s,t. Let Y be any proper private ordinary body in its real derivation, **without** its external joins. Write u,v for its ports, and
\[
                          [l,2l+3]\subseteq L(Y).
\]
Keep the exterior K, removing all edges and open sites of Y but keeping u,v. It is connected. Indeed the open piece has no other contacts, both poles have exterior incidences by 2-connectivity and properness, and failure of an exterior u,v connection would separate X at one pole. Neither s nor t is strictly in Y by degree, and neither can be a Y pole since the latter has two internal incidences and at least one exterior incidence. The roots s,t are nonadjacent by the [ordinary first-failure argument](bounded_gap_singleton.md). All vertices of K except possibly u,v,s,t have degree at least three. All u,v paths in K have at least six edges. Otherwise adding the path to the given interval would give a cycle interval of excess at least minus two and minimum at least three.

Take a forest of r edges of K, \(1\le r\le3\). Contract those edges. Require distinct images of u,v, no loop other than contracted edges and no coalesced parallel edges. Require all nonpole images to have degree at least three. Both terminal images retain degree at least one by connectivity. Then there is an old simple cycle in K of length \(P+i\), where P is a dyadic at least four and \(1\le i\le r\). It uses exactly i of the contracted edges.

To prove this, every simple path between the projected terminals lifts to a simple u,v path in K by joining its hits within each contracted tree along the unique tree path, using u or v itself as the appropriate endpoint there. Each tree is visited once. This adds between zero and r edges. The same statement holds for cycles. If the quotient has a dyadic, the increase is positive because K was dyadic-free. This gives the claim.

Otherwise the quotient is smaller than X. Prune a terminal leaf at each end if present. There is no issue of coincident inward ends since the original u,v distance is at least six and \(r\le3\). The remaining graph is connected, all nonterminal stars full and its two designated ends have degree at least two. Both must be bivalent by N. As in [the block-chain proof](serial_reassembly.md), there are no extraneous hanging branches, and each nonbridge block has precisely the two bivalent chain ends. Every such block supplies raw interval excess at least three by smaller order. Including the pruned leads, at most \(k+1\) bridges occur with k nonbridge blocks and \(k\ge1\). Thus the full quotient u,v spectrum contains an interval of excess at least one.

Add that interval to \([l+r,2l+3]\), which has excess \(3-2r\). The resulting interval has excess at least minus two, and minimum at least three. It contains a dyadic. Lift the projected path increasing its price by i, and **decrease** the selected Y price by i, which remains available. This gives an old dyadic with independent private parts, impossible. The proof permits \(r=4\) if neither quotient terminal is a leaf, since the quotient then supplies excess three and \(l\ge2\) by the rigid opening.

At a genuine one-defect minimum X the same assertion holds with just q in place of s,t if the smaller-order ordinary interval comparison on the pruned quotient blocks is licensed. Without that comparison, in the dyadic-free quotient case **some such block fails (W)**, of order at most \( |X|-|Y|+2-r\). This last alternative uses N alone in addition to the given Y interval. It is a smaller failure relative to X, with no assertion of minimality as a failing singleton.

## Actual mandatory rows at the two bivalents

In the first setting, choose \(i,j\in\{1,2\}\) with \(i+j\le3\). At s contract one incident edge for \(i=1\) or both for \(i=2\), and similarly at t for j. If the simple-quotient test succeeds, the degree condition is automatic. Each nontrivial contracted component contains a nonsuppressed site, since s,t are nonadjacent. The degree of its image is two plus the sum of the old degrees minus two per vertex. Any component off u,v therefore has degree at least three. The two poles cannot merge by their distance. A cycle using even one contracted edge at a bivalent uses both its incident edges. Thus **at least one** of the following holds in K:
\[
\begin{array}{c|c}
  \text{which of }s,t\text{ are on the cycle}&\text{length}\\ \hline
   s\text{ alone}&P+i\\
   t\text{ alone}&P+j\\
   s,t\text{ both}&P+i+j
\end{array}
\]
The powers can change between tests. For instance all three tests are legal if neither bivalent lies on a triangle and no five-cycle uses both. A loop or pair of parallel edges would come from a cycle of length at most \(i+j+2\), using a contracted edge. A five-cycle formed using three contracted edges must use both sites, and squares were already excluded. A contraction at s and another at t may share a nonsuppressed endpoint.

## Tight six-edge return through both markers

Suppose a u,v path \(P_0=v_0,\ldots,v_6\) in K contains both s,t. Then \(D=l+5\) is dyadic by the endpoint test in [the short-return control](departure_controls.md). Assume \(D\ge16\). There are two alternatives:

* K contains a simple cycle through at least one marker of length \(P+a\), where \(P\ge2D\) is dyadic and \(a\in\{1,2,3\}\).
* After possibly reflecting the indexing, K has a length-five ear between \(v_0,v_5\) and a length-three ear between \(v_0,v_3\) or \(v_2,v_5\). Their interiors are disjoint and off \(P_0\). One marker lies strictly inside the three-step index interval, the other strictly inside the five-step interval but outside the closed three-step interval. In particular \(v_0\) has degree at least two in K.

Consequently if both Y ports have a single exterior incidence, as with two paid joins, **the larger scale is forced**. In this case the two raw poles cannot lie on the forced cycle in K. Hence \(|X|\ge |Y|+2D+1\) by counting disjoint vertices. This applies regardless of whether the original root length set contains any dyadic minus two.

### Short paths are rigid

Every u,v price in K is either six or at least \(D+6\). Indeed the original Y interval on a return of cost six is \([D+1,2D-1]\). A larger return must reach the next band at its lower end. Hence any simple ear between \(v_a,v_b\), \(a<b\), with open interior off \(P_0\) and no path edge, has length either \(b-a\) or at least \(D+b-a\). Replace that segment of \(P_0\) to see this. Call the first kind short. Its span is 3, 5 or 6, since an ear of span one duplicates an edge, and spans two and four close a square or octagon.

Two short ears with strictly interlaced intervals and disjoint interiors would replace the covered portion while reversing the middle gap, producing a u,v path longer by twice the middle gap, positive and less than D. Also short ears with different endpoint pairs have disjoint interiors. Indeed each is part of a shortest u,v path, so any shared vertex has the same integer distance-coordinate h from u on either. If the left endpoints differ, take the earliest common internal vertex and join the two prefixes there. This is an ear between the two left endpoints, of length greater than their separation and at most twelve, impossible. When using this argument the prefixes start at different path vertices and cannot meet the opposite path vertex internally. If only the right endpoints differ, use the last common vertex and the two suffixes. This proves noninterlacing for distinct short intervals.

### Applying the three comparisons

Any cycle through one or both markers containing a long ear has length at least \(D+1+2m\), with m the number of markers it contains. Indeed the marker sites have both incident edges on the six-step path and these \(2m\) edges are distinct. Hence for any forced row above with a long ear, \(P>D\), giving the first alternative.

Every cycle through a marker with only short ears has length twice its index span. To see this, list the visited path sites in cyclic order, with each intervening piece a step of \(P_0\) or one ear. There are at least three visited sites because the marker is internal and bivalent. No two moves strictly interlace. In a simple cyclic order of these sites this forces the increasing order up to rotation and reversal. Indeed a diagonal in the cyclic order of the sorted sites would force the complementary path to switch between its two open sides, creating an interlacing edge. Thus there is a closing ear across the extremes and a forward monotone path. The only possible lengths are 6, 10, 12. In particular the three simple-quotient tests are licensed.

Assume no larger-scale row is present. The choice \(i=j=1\) requires an even row through both of length \(P+2\), hence six or ten. Six is impossible since its forward path of span three cannot include four marker edges. Ten forces a closing ear of span five and a completely bare forward path, since four edges are mandatory and a further short ear costs at least three. Reflect so the interval is \([0,5]\). Both markers are strictly inside it.

The mixed choices \((1,2)\) and \((2,1)\) now each force a cycle with just the marker charged two, again of length six or ten. In a six-cycle the closing span-three ear has exactly one marker strictly under it. In a ten-cycle the closing ear must again be \([0,5]\), since \([1,6]\) interlaces it. To omit a marker the forward path uses a span-three ear, skipping just that marker among the two. In either case a span-three interval containing precisely one marker internally is needed. It cannot have a marker endpoint by bivalence, and must be inside \([0,5]\) by noninterlacing. The choice \([1,4]\) leaves no place for the other marker. This proves the second alternative.

If only a single spare q is present in the genuine minimum case and lies on the length-six path, suppressing it by one contraction forces a cycle of length \(P+1\) with \(P\ge2D\), or the smaller failed block described above. Indeed short cycles there are even and a triangle through q is impossible.

These comparisons do not bound an arbitrary high exterior price or force either marker to lie on a shortest return. The second alternative is a necessary local configuration when the three comparisons can be paid at the short scales. It is not a construction with all interior stars full.

Run `python -B check_complementary_blocker.py` and compare [the receipt](check_complementary_blocker.txt). This tests 20,928 integer budgets and all 72 short-interval systems on the seven positions satisfying the spacing, endpoint and noninterlacing rules. Sixteen systems can pay the three rows locally, all of the displayed form. Multiplicity of parallel short ears at identical endpoints is irrelevant to the marker cycles, which visit at least three path sites. These checks concern arithmetic and path geometry, not a search for admissible bodies.
