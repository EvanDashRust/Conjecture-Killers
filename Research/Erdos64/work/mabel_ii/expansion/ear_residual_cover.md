# Hitting the required augmentations instead of all vertices of all marked ears

2 January 2027 UTC. The [ear packing test](short_connectivity_certificate.md) may be applied at much larger prices by using a sparse alternative with no multiplicative length loss. The new ingredient is a simultaneous residual flow with some of the original arms already installed. We need to hit just a fixed polynomial list of traces and pairwise interactions. The theorem makes no claim for arbitrary systems of length-bounded paths.

## 1. Finite setting and conclusion

In a finite simple graph T of order v take a simple path P. Some edges of T are marked. A marked P ear has two **different** P ends, no internal P sites, no edge of P and at least one marked edge. Let N count a maximum vertex-disjoint packing of these ears through cost t, including disjointness at the tips and allowing chords. In this note N denotes a packing count. Let \(Q_0\) be an initially forbidden set. It is enough to count ears missing \(Q_0\). Take integers
\[
                     b\ge2,\qquad t\ge 100 b,\qquad
                             L=\lceil\log_2(2v)\rceil .
\]

Suppose there are m pairwise vertex-disjoint simple paths \(K_i\) of cost at most b missing \(Q_0\). Each goes from a site \(x_i\) on P to a site \(w_i\) off P, meeting P just at its start, with last edge \(f_i=v_iw_i\) marked. Permit \(x_i=v_i\). For each i require some marked ear in **the full T**, of price at most \(t/10\), using \(f_i\), with no restriction on either end. That witness may hit \(Q_0\). Witnesses for different i can overlap.
There is a set \(Q\supseteq Q_0\) with
\[
             \boxed{|Q-Q_0|\ll b L^2(N+1+mb/t)}                \tag{1}
\]
such that, apart from \(O(L^2(N+1+mb/t))\) indices, there are **actual simultaneous arms** from \(x_i\) to Q of length at most t, containing \(f_i\), missing P off the start and possible last tip, and disjoint from Q internally. Their closed paths are mutually disjoint except at their final Q sites. All claims are about T before any edge expansion. If the marked links have bounded-price alternative traversals with private interiors the arms can subsequently use them as in [the passage transfer](radial_affordable_sparse.md#5-transfer-and-a-repeated-label).

## 2. One trace per arm

For individual index i remove \(f_i\) and give the new source \(o_i\) outgoing arcs to \(v_i,w_i\), with capacity one on each. Direct ordinary edges both ways, with no steps out of P. Put a unit capacity gate from the input to the output of every vertex of T. The P outputs discharge at a common sink. Adjacency and discharge arcs may have capacity \(2v+2\). Keep the initially forbidden sites for this **individual** operation.

Install one unit at \(o_i\) via \(v_i\) along \(K_i\) backwards to \(x_i\). In the union with the given witness a two-unit flow exists by splitting the witness ear at \(f_i\). Thus there is a simple residual augmenting path. Choose it once, using only this union. The support, in original undirected edges including \(K_i\), costs at most \(b+t/10\).
Record the trace up to its **first input** at one of the following sites, including that site.

* A member of \(Q_0\).
* A P site other than \(x_i\).
* A site of another \(K_j\).

This endpoint exists since the original discharge at \(x_i\) cannot be canceled without a visit to the sink. Its gate was full and there are no ordinary steps out of P, so an augmenting path stops elsewhere. All vertices outside \(K_i\) on the trace are visited first at their inputs and can be discharged there if made terminals, because they were unoccupied and the only reversed arcs lie on the old path. Along \(K_i\) the trace may use genuine residual reversals.

At any site of the trace outside \(K_i\), one can follow its prefix **back to** \(K_i\) by ordinary edges, then to \(x_i\) along \(K_i\), as an undirected walk. For the first part use the prefix only up to its nearest earlier \(K_i\) hit, so that any backward flow arcs at the initial path cause no problem. We count the entire initial \(K_i\) in the support of any prefix even if it was not all visited. This convention is important at the hitting step.

## 3. Record every possible early collision

Use at most \(2L+1\) red-blue partitions of the indices, separating every ordered pair with the first red and the second blue in some partition. Use both orientations of the binary digits and the all-red choice.

For one partition work in \(T-Q_0\) and remove the edges \(f_i\) for red indices only. Use all red sources together, with the two outgoing arcs described in §2 and one new super-source feeding each red source with capacity two. Install one unit per red source along its old path. This is feasible by original disjointness. Blue initial paths have no flow. Record in this common residual network the following paths, always beginning with an additional supply to a red source.

1. A recorded red trace reaching a different P site before \(Q_0\) or any other initial path may discharge directly.
2. At a first hit of a blue initial path before \(Q_0\), instead finish on it toward its P start. This includes hits at the P start itself.
3. At any meeting z outside the initial paths and \(Q_0\) of a red and a blue trace, with both still strictly before their recorded stopping sites, use the red prefix to z, then the ordinary walk from §2 on the blue side to its P start.

These are genuine residual routes. The red prefix sees no other red initial path, and before its first hit of any other initial path it cannot use a marked link removed for another red source. The continuations are along unoccupied sites, off all red initial paths. They make no internal P visit since on the blue side we go back only to the **first** initial-path site encountered in reverse and then use the initial path to its start. Erase loops in the directed residual walk. A shared original site on the two traces needs only one visit. In case 3 include one record per possible meeting on the two fixed prefixes. There are \(O(v^4)\) records in total for any one partition even if visits to inputs and outputs are distinguished.

For each record use a support set consisting of the original sites of the involved prefixes up to the indicated hits and **all** sites of the one or two associated initial paths. The sets include endpoints. The route uses only those sites, source arcs and a final discharge. It visits at most \(2(b+t/10)+2\le t/3\) original sites, since the selected traces are in the two indicated unions. No bound on the number of potential alternative routes in T is needed.

## 4. Charge a fractional packing by integral physical ears

Give each original site capacity one in a fractional packing of the support sets of §3. Denote the optimum by H and the number of red sources by l. Send that packing along its residual routes. This is a valid fractional augmentation:

* each non-sink arc of the residual route incident with an original site uses at most one unit in total by the site budget, including any reversed arc,
* the additional supply at each red source is at most one since every support starting there contains its fixed \(x_i\).

Thus in the forward network a feasible flow of value \(l+H\) exists with total cost on the ordinary vertex gates at most
\[
                            mb+(t/3)H .
\]
There were at most b old gates per source, since the original marked edge was split at its source and only the side toward \(x_i\) was used. Reverse gate use can only decrease cost.

Reduce the value to \(l+\lfloor H\rfloor\), for example by scaling the augmentation. Use integral minimum-cost flow at this integer value in the **original forward network**. For completeness integrality follows by cycle rounding: with integral balances the undirected graph of nonintegral arcs has no degree-one vertex. On a cycle of those arcs adjust in the less costly of the two directions up to the first integral arc value, preserving capacities and balances. Repeat until all arcs are integral. There is no requirement that this rounded flow preserve the initial assignments.

Remove any circulations. At least \(\lfloor H\rfloor\) red sources now send two units each. Both outgoing arcs must be used there. Except at the artificial endpoints every flow path has disjoint actual sites by the vertex gates, and every visited P site is a final output. For each doubled source, concatenate its two arms by the actual \(f_i\). This produces vertex-disjoint marked P ears, with different P ends, all missing \(Q_0\). No \(f_i\) lies on P. Each ear's cost is at most its two arms' combined gate count.
At most \(mb/t+H/3\) of these disjoint ears can cost more than t. Therefore
\[
                 N\ge \lfloor H\rfloor-mb/t-H/3,\qquad
                        H\le\tfrac32(N+1+mb/t).                 \tag{2}
\]
There is no loss t multiplying N. The bill for the possibly expensive *initial* flow contributes just \(mb/t\).

## 5. The stopping set

By linear programming duality the supports of §3 have a fractional hitting set of total weight H in this partition. It suffices to use \(O(LH)\) sites. Indeed with any nonempty remainder of the polynomial-size list, some site hits at least \(1/H\) of those remaining by averaging with the fractional weights. Greedily take such sites. When the list is empty no sites are needed. By (2) the union over all partitions has order \(O(L^2(N+1+mb/t))\).

Add these sites to \(Q_0\). Whenever an initial path has been hit, put **all** its sites in Q and discard its index. Since the initial paths are disjoint this step does not propagate beyond these paths. This proves both numerical bounds.

Trace each surviving index to its first Q input, or until its original stop if no Q input has yet appeared. It must reach Q. Indeed a different P hit or a hit on an unblocked initial path would give the first or second type of record in a separating partition, missing the hitting set. In particular every trace before its first Q visit avoids the other initial paths. No two such open prefixes meet off the initial paths: the third kind of record in an appropriate partition again gives a missed support. This uses the fact that the records of **prefix** collisions were fixed before choosing Q.
At the first Q site, outside its own initial path, finish the individual residual augmentation by allowing a new discharge there. Use the original discharge if the Q site is on P. The two-unit flow in this **individual** network uses both arcs of \(o_i\) and ends at \(x_i\) and the Q site. This follows from the retained old discharge and the one new discharge. Delete any cycles and join through \(f_i\). The resulting marked arm has cost at most \(b+t/10\) by its original support. Its only possible meetings with another such arm are the permitted final Q sites. We did not use the rounded simultaneous flow to prescribe these arms, only to bound how many traces could be left unhit. This proves the claim.

## 6. Interaction with the bare approach and first-deletion test

Return to the setting of [the sparse proof](radial_affordable_sparse.md#1-setup-and-conclusion). Write m here for the length of its terminal path, and \(L=\lceil\log_2(2n)\rceil\) for the larger logarithm of the original order. Suppose k is its short-path mark limit. Count by N all disjoint marked P ears of price at most t missing the marker ends. Assume
\[
                  k L^4(N+1+mL/t)=o(m),\qquad t\gg L^2 .
\]
Here and below \(t\gg L^2\) requires a diverging ratio. There is a set of \(o(m/k)\) labels Q, now including both marker ends, and either

* \(\Omega(m)\) disjoint small supports of the single-deletion type there at distance \(\gtrsim t/L\), or
* \(\Omega(m)\) marked arms of cost at most t, private except at their final labels in Q, as in that proof.
We assume also \(k^2=o(m)\), as in the applications. To see the deduction, take the marker ends, the at most \(2k\) ends of P marks, and all sites of any maximal disjoint packing of marked ears through \(10b\) missing the marker ends. Use \(b=\lceil C_0 L\rceil+5\), with the fixed coefficient from [the initial flow](radial_affordable_sparse.md#2-many-separate-approaches-to-marked-links). This gives \(Q_0\) of order \(O(k+LN)=o(m/k)\), hence the \(\Omega(m)\) bare approaches there. All collisions excluded before the first-deletion test use a marked ear of price below \(10b\), so this smaller initial list suffices. If sufficiently many approaches end by a marked link directly into \(Q_0\), retain that outcome alone.

Otherwise take the thinned list of disjoint initial paths and adjoining P edges and make [the individual one-site repairs](radial_affordable_sparse.md#3-repairs-at-a-single-site) at \(\Delta=\lfloor t/(100b)\rfloor\). Failures have the stated distance. At each success its small cycle containing both the marked link and the adjoining P edge yields a marked ear through the link by splitting at P visits, of cost at most \(b(1+\Delta)\le t/10\). Its initial path without the adjoining edge qualifies for §1. If a positive fraction of indices are successes, use §§2–5 on these only. Equation (1) gives \(o(m/k)\) further Q sites, so a linear number of successes remains. In an arm P is met only at its initial end and possibly at the new last site. It cannot use the terminal marker because both its endpoints were in \(Q_0\). This proves the alternative.
[The exact tests](ear_residual_check.py) include rational primal and dual solutions on 84 support systems, including seven genuinely fractional optima. They verify individual residual arcs, the simultaneous forward balances at the source, integral extraction of marked P ears, and the separate order calculations for descending layers. [Receipt](ear_residual_check.txt). They use finite examples with no reliance on a gap or on dyadic avoidance.
