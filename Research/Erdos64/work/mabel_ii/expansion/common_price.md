# One interval at one location for many prescribed pairs

2 January 2027 UTC. We use [the reserve construction](expander_reserve.md), with a change in the short signed alternative. Merely knowing that each pair has a long interval somewhere does not permit using one pair to position a test and then choosing a different pair to finish it. Here the interval can be made the same. We allow a loss of two prescribed vertices.

## 1. Result

Use a polynomial-circumference genuine logical T with its true expansions in X as in [the choice of skeleton](expander_reserve.md#2-a-real-skeleton-all-its-shortest-prices-and-three-different-anchors). Require the entire physical, rank, price, comparison and packing hypotheses there, also [the cheap rooted intervals](radial_ap_interval.md#1-physical-statement-and-quantifiers) on the indicated parts. In particular the link used as a marker has a short actual exterior representation, used only when lifted with that exterior. The unrooted tree case can keep any one minimum there. Let n be the ambient order.

Take **any** prescribed list Y of \(n^{o(1)}\) distinct T sites and any integer \(h=n^{o(1)}\), \(h\ge1\). There are a set \(E\subseteq Y,\ |E|\le2\), an integer b and a single actual subgraph H of order \(n^{o(1)}\) such that for all different \(u,v\in Y-E\)
\[
             \boxed{\quad [b,b+h]_{\mathbb Z}
                          \ \subseteq\mathcal L_H(u,v).\quad}   \tag{1}
\]
Every path is simple. It can visit other Y sites internally. The choices are only for one pair at a time. There is no bound here on b in terms of h. In particular no assertion about positive signed interval excess. The power version is useful too. At each prescribed order allowance \(n^\omega\), \(\omega>0\), there is a fixed \(\eta>0\) for which the result holds for all \(|Y|,h\le n^\eta\) at sufficiently large orders with \(|H|\le n^\omega\). Indeed failure would supply violations at input exponents tending to zero. We can suppose \(|Y|\ge4\) by padding.

## 2. Extracting one large passage

Suppose the conclusion fails with the original subpower inputs, so along a subsequence it fails with order allowance \(n^\omega\) for some fixed \(\omega>0\). Failure with every subpower allowance gives this formulation by looking at a smallest sufficient order, taking it to be infinite if necessary. Use the proof of [the reserve theorem §§2–4](expander_reserve.md#3-three-consequences-of-the-denial) with
\[
         0<\theta<\min(\omega,a)/10,\qquad D=\lfloor n^\theta\rfloor,
\]
where \(n^a\) is a lower bound on logical circumference. Once g for the omission estimates is fixed, prepare **five** different anchor links with g consecutive increments at subpower price by the same successive deletion proof. Fix these links and a short upper bound on their activating prices and all link minima, including the real marker choice. There are two ways for the argument of that proof to be interrupted.

* A disjoint list of eligible link or three-contact parts has more than \(|Y|+3\) members having some indicated price above \(D^{1/2}\). The open interiors are disjoint and avoid every other contact. Use the strict individual tests of that result. Choose one such part W whose interior misses Y. Suppress it from T, retaining all sites of Y. For a link just suppress that link. In the three-contact case use the [two-connectivity and bounded entering link count](ap_terminal.md#2-uniform-visibility-at-three-contacts), with all contacts retained. The resulting graph is 2-connected. Every pair of Y sites can therefore attach disjointly to any indicated two contacts of W in some pairing, with trivial approaches allowed. These two paths have total price at most \(s=n^{o(1)}\), uniformly, by the short fixed-rank bound with the bounded suppressions. For each pair fix these approaches for each possible choice of last label. Choose an interval in W at a single last label of width \(h+2s\), at subpower cost. This follows by the [individual interval theorem](radial_ap_interval.md) at all sufficiently small fixed polynomial caps, exactly as in [the large-part test](expander_reserve.md#3-three-consequences-of-the-denial). Its translates by all the chosen exterior costs for this label contain the same h-step interval. The union of representatives needed for these costs and prices has subpower order. No name is lost here. When a link has several components we use one eligible component and avoid the whole link in the exterior.
* On some simple T path of physical realization through D there are polynomially many disjoint signed windows of [the small graph test](expander_reserve_torso.md#3-obtaining-the-small-graph-from-many-signed-comparisons) through D, with at most ten differences. Their endpoints are logical sites and their supports, including the baseline portions, have the indicated privacy. We treat this case below.

In the absence of both events, the uniform bound on the number of signed windows is subpower, by considering the worst path. In each disjoint large-part test, the \(|Y|+3\) exceptions are still fewer than \(D^{1/2}\). The bounded number of guard omissions for unrooted large-order jobs remains permitted. The marked-path bound, actual price margin and the transfer of the four signed uses in [the reserve argument §4](expander_reserve.md#4-from-these-three-facts-to-the-terminal-exclusion) are therefore unchanged. They give [the laminar contradiction](ap_close.md). None of those arguments needed a reserve in X before the terminal test. It remains to analyze the second event.

## 3. Isolate one long ear before taking the protected torso

Let P be the path of the second event. Take the first and last sites of P and all the ends of the five anchors, the marker ends, and Y as protected vertices. Pad to at least four vertices. In T build a subpower 2-connected graph B containing these sites, still joining all surviving protected sites after any two vertex losses. Keep the five anchor edges. Indeed take shortest paths, one backup for each first internal loss and a further backup for each possible second loss on that backup, on every pair. The union has subpower size including its edges, since all these lengths are subpower by hypothesis. All protected sites lie in a common block. Each added path has ends in that block and thus lies wholly in it.

Drop every window meeting a B vertex in any option, at subpower cost. Take a portion R of P between consecutive visits to B with polynomially many of the remaining windows. This is possible since P has at most \(|B|\) visits. R has different ends, is internally off B, and all the indicated options miss B and the rest of R outside their own intervals. In \(B\cup R\) use **only this one** new ear R for the preliminary topology. We cannot charge the whole of every other long portion of P as a short approach.

Use [the protected reduction](radial_activation_anchor.md#2-a-protected-path-with-two-anchors) to a simple 3-connected graph J, retaining the protected vertices. Every retained site lies in B. The ear R is contained in the representation of a **single** link f, with both flanks in B. All other represented paths use only B edges. Here are the choices verifying that assertion.

1. At a cut of size two in the current block retain the side with all surviving protected sites and replace each discarded bridge across that pair by an edge, selecting one representative when parallel choices arise. Every discarded open component has both boundary sites as neighbors by 2-connectivity. The retained completed side is again 2-connected and the protection persists by projection.
2. Until the first suppression meeting the open R, its internal sites have degree two. One can, more simply, **begin** by suppressing all of its open sites, retaining the resulting edge even in preference to a direct edge. None of these sites is protected and any path using them between protected sites uses R in full. At each subsequent cut if the current distinguished edge falls in a discarded side choose a path through it between the two cut vertices. Such a path exists: the discarded component with both vertices and a cap is 2-connected, so use a cycle through the edge and cap. A distinguished direct edge on the cut pair can be retained itself.
3. Give the distinguished representation priority on any simplification. Otherwise keep actual anchors over parallel replacements. An anchor can disappear only by having the same two ends as the distinguished edge, since its ends are retained. This can happen at most once. Thereafter both those protected ends of the distinguished edge persist. Thus at least four different anchor links remain outside f. All chosen representations are interior-disjoint and their intersections are only their prescribed common ends. Reversing suppression concatenates a simple passage with each affected occurrence used only once.

Take the physical representations at minimum prices on the B portions, except when using an anchor's activated interval. Fix a subpower S bounding the total cost of **all** B edges even after these anchor changes. Use the old true P prices on R. Inside R take
\[
             H_0=h+2S+10,\qquad
             H_0\lceil20t\log_2(2+tD)\rceil
\]
windows of one common signed order t, dividing into \(H_0\) equal batches. Here \(1\le t\le10\), increasing to ten by padding if necessary. In each batch [signed translation](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route) gives two attainable sums differing positively by at most g. Thus on f we have the R prices
\[
               r_0<r_1<\cdots<r_{H_0},\qquad
                                   r_{j+1}-r_j\le g
\]
before the fixed B flanks. Every one comes from one genuine selection using these windows in P order. The used alternatives avoid every B vertex in their logical supports. Physical privacy follows by the private link interiors, including when a marker is represented by a true exterior. Keeping all the chosen witness options, even the original P choices with their supporting edges, costs \(O(D^2)n^{o(1)}\) sites at most. The supports of differing options within a window require no simultaneous use.

## 4. The common price location

Set E equal to the members of Y at either end of f, losing at most two sites. For \(u,v\in Y-E\) add an edge e between them in J, using the existing edge as marker if present. J with e is simple and 3-connected. The edges e,f are disjoint. Of the at least four remaining anchors one may be e, and at most one other can complete a three-edge cut with e,f. Indeed two such bonds would give a two-edge cut by symmetric difference. Thus some anchor a is compatible with e,f on one simple cycle, by [the three-edge criterion](../path_packing.md#the-prescribed-edge-fact). If a meets an end of one of e,f, the usual incident-edge case follows by deleting the common end, joining the two other ends through the third edge in the remaining 2-connected graph and restoring the deleted site. The three edges cannot all share one site.

Open at e. Use f with its R list, a with its g increments and all the rest at the fixed costs. The two choices are independently available on a single path. The interval supplied contains
\[
                            [r_0+S,r_0+S+h]_{\mathbb Z}.
\]
Indeed its first point is \(r_0\) plus a nonnegative B price through S, inclusive of the flanks of R and the lower anchor price, and its last is at least \(r_0+H_0\). No gaps remain between successive translates of the anchor interval. The same R list works in both orientations. This location is independent of u,v and the choice of anchor or supporting cycle. The union of all needed representatives has order at most \(D^2 n^{o(1)}<n^\omega\). Thus the second event is also impossible under the denial of (1).

## 5. Use with incoming paths

Let P be a further actual path missing Y, in the same physical graph. Suppose we have two approaches from different positions i,j on P to **different** sites of \(Y-E\) with open parts disjoint, avoiding both H and P, and the intervening portion of P misses H. Then if the prices of the two approaches are \(a_i,a_j\), the entire interval
\[
              |i-j|+a_i+a_j+[b,b+h]_{\mathbb Z}
\]
is available on simple cycles. In particular one can make the following choice without knowing the actual names at the two selected positions. Take a dyadic Q with \(Q>b+h\), put \(L=Q-b-\lfloor h/2\rfloor\), and require two different positions with \(\big||i-j|-L\big|\le h/8\), at costs through \(h/8\). The displayed interval then contains Q for \(h\ge8\). There is no common-contact conclusion at coinciding labels or for a path to one of the discarded sites. A connector may visit the rest of the prescribed label list, so the avoidance of H in this test cannot be omitted.

[Controls](common_price_check.py) and [receipt](common_price_check.txt) concern the one-ear reduction, short shifts, residues and genuine end choices. No numerical value of the exponent in the fixed allowance version is asserted.
