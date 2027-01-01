# Identical physical sections on one simple cycle

1 January 2027 UTC. This strengthens [separate leaf switches](leaf_choices.md) from price one to **every fixed price threshold**, with a choice of the same two-terminal graph repeated on a single physical traversal. See [packing the cycles](section_packing.md) for the vertex-disjoint form, including arbitrary degrees. These are written deductions under the cited physical comparison and marked-limit inputs.

## 1. Terminal and internal versions

An ordinary body X is simple, dyadic-free and 2-connected with two bivalent ports and degree at least three elsewhere, of order strictly below the [one-defect minimum](../astra63/terminal_comparison.md#exact-reduction) N. Use any actual [physical derivation](../astra63/general_pole_geometry.md#physical-bodies-and-decomposition). Fix integers \(J,r\ge1\).

There is a finite list \(\mathcal L_J\) of ordinary bodies, independent of r. Their maximum true through prices are at least J. All sufficiently large X have the following properties.

1. **One terminal traversal** goes through r pairwise vertex-disjoint occurrences of some one member of \(\mathcal L_J\), in the same port orientation up to isomorphism. The remainder of the traversal is fixed. Every tuple of simple through paths in the r copies can be used there.
2. **One simple cycle strictly inside X** has this property, including every simultaneous choice on the cycle. Its entire support, including the r full sections, lies in a single proper descendant of order at most a constant \(D(J,r)\) that avoids both ports of X. The member of the list can differ from the terminal version.
3. There is a terminal traversal with the property **inside that same bounded descendant**, extendible to X. It need not agree with the internal cycle. We can choose the r sections on a single descent through one slot, using an immediate child of the bounded descendant, so both occurrences of the property in 2 and 3 use exactly the same r sections. In particular **any exterior return** around the bounded descendant can close the terminal version.

An occurrence has all its internal stars and only its two ports available to the exterior. Other parts of the traversal can meet the occurrence only at these ports. For a cycle, the support includes its fixed connecting paths and the entire chosen occurrences. The two ports of X are avoided by the support in 2, including the replacements.

## 2. The bounded-child test

Suppose all immediate children of an opening have order at most an integer B, increased to at least four. There is no bound on how many can be in series. For any one slot with k children write \(p_i,d_i\) for their true maxima and minima and a for its number of actual unit joins. Write
\[
           p=a+\sum p_i,\qquad d=a+\sum d_i,\qquad a\le k+1 .
\]
A bare slot has \(p=d=1\). By the [two-edge margin](../astra63/detour_margin.md) and [unit passage](../astra63/spare_unit.md),
\[
         p-2d\ge k-1,\qquad p\le Bk+1 .
\]
For \(k\ge B\) use unit pairs on B children and fill out the rest by overlapping translates, since no gap exceeds B. An interval with lower endpoint at most \(d+B^2\) and upper endpoint at least \(p-B^2\) results. In particular for \(k\ge 2(1+3B^2)\) its upper endpoint minus twice its lower endpoint is at least \(k/2\ge p/(2B+2)\). For smaller k the price has a fixed cap depending only on B. The test uses no ignored leads and works with zero-cost joins.

It follows that the whole order of X is bounded in terms of B if all immediate children are of order at most B. For a rigid opening use [fixed slot parameters](../astra63/fixed_slot_ceiling.md) including the physical conclusion. Alternatively bound the skeleton by [marked slot loss](../astra63/marked_slot_loss.md), marking the two ports, then apply [the bounded skeleton theorem](../astra63/general_pole_bound.md) to the derivation. For a parallel opening its skeleton already has order two, and every smaller skeleton is bounded by B. Write \(F(B)\ge B\) for a nondecreasing order bound in this assertion.

The same calculation works in a **partial region**. Retain just slots of this kind, mark every site whose incident slots have been lost, and require the marked three-neighbor property. The logical order is \(O_B(1+\#\text{marks})\) by the same marked theorem. No bound on a partial region's bridge lengths follows from this step.

## 3. A rank which counts whole sections

For a raw occurrence X of maximum \(p_X\), use the integer
\[
 R_J(X)=\max\left\{{\bf1}_{p_X\ge J},
           \ \max_{\pi}\sum_{e\in\pi}\sum_{Y\text{ immediate in }e} R_J(Y)
                                             \right\}.             \tag{1}
\]
The second maximum is over terminal routes in the opening, using just one alternative at a parallel node. Every slot can be reached by such a route, by a cycle through the marker and the given slot in the completion. All child ranks are therefore at most the parent rank.

For each fixed k, \(R_J(X)\le k\) implies a uniform order bound \(B_{J,k}\). For zero, \(p_X<J\), so the [bounded-maximum test](../astra63/mixed_price_barrier.md#1-law-and-conclusion) suffices. For positive k use induction at \(\lfloor k/2\rfloor\). Work at **every** rigid opening in the derivation, all of rank at most k. Flag the slots containing a child of rank greater than \(k/2\). No terminal route can contain two flagged slots, by (1). If one is g, at most one other slot h can be incompatible with it.

Indeed in the [three-edge criterion](path_packing.md#the-prescribed-edge-fact) use the marker, g and h. If the marker and g are independent, different failures give different three-edge cuts sharing two edges, impossible by symmetric difference. Adjacent but nonconcurrent triples are feasible. If g meets the marker, the only possible failure is the third edge at their common end, of degree three. This proves the assertion also when the two terminal ends have different neighbors.

Delete the at most two flagged slots and omit the marker. Mark their endpoints, at most six sites. Every unmarked star is intact. An unmarked nonempty set with at least three sites outside still has at least three outside neighbors by 3-connectivity in the completion. All remaining slots have children of order at most \(B_{J,\lfloor k/2\rfloor}\). Section 2 bounds the present logical order at fixed J,k. The physical region used in this test is a subgraph of the old one, of strict order. No connectivity assertion about the graph **after** deletion has been used.

Now all skeletons in the derivation have a common bound, including the parallel ones. Apply [the whole-body theorem](../astra63/general_pole_bound.md) to finish the induction. This step allows arbitrarily many consecutive occurrences at the old rank. Only the threshold in the induction is halved.

## 4. A finite list and two actual ways to close

Call an occurrence minimal here if its maximum reaches J and none of its proper descendants reaches J. Its children have rank zero, so its order is bounded by \(F(B_{J,0})\). Use all such types with ordered ports for \(\mathcal L_J\), counting both orientations. One may use a larger finite list of all ordinary types in this order range with maximum at least J.

Realize (1) recursively. A score obtained by counting X itself can always be moved to one minimal descendant, allowing X as that descendant. Route to it by successive terminal routes through the next slot. One obtains \(R_J(X)\) mutually incomparable minimal occurrences visited on the same simple path. More precisely the ordered list of their through subpaths and the intervening fixed paths can be constructed before choosing prices. At a series interface neighboring blocks may share a port. At a rigid parent only consecutive used slots can meet, at the one common logical site. These are the only identifications. Two occurrences meeting on this terminal route must be consecutive in the list, since every traversal has positive length and the route is simple. Open interiors share no site with any other part.

Thus at rank \(2r\max(1,|\mathcal L_J|)\) or above one can keep r identical, vertex-disjoint copies. Use every second copy among at least \(2r\) of one oriented type, fixing all other paths. The rank bound proves assertion 1.

Choose an integer A large enough that every body of order greater than A has assertion 1. Any body of order greater than \(F(A)\) has an immediate child of order greater than A. Expose the r sections inside this one child. A real cycle through its slot exists in the opened graph, since deleting the marker leaves a 2-connected rigid opening, or there are two real parallel branches. A terminal route through the same slot exists independently. For each fix all other slots and serial terms on that route. The two lifts are respectively a genuine simple cycle and a simple terminal path, even if a terminal was shared at zero cost. In the parallel case the physical cycle is simple and has length at least three because a double unit edge is impossible.

Finally take X of order greater than \(F(F(A))\). Go down to an occurrence W of order greater than \(F(A)\) with all children of order at most \(F(A)\). It is proper and of order at most \(D(J,r)=F(F(A))\). No immediate raw child contains either port of its parent. In a rigid opening both incident real slots at each port must use single incidences there by bivalence, so any expanded slot starts there with a unit lead. In a parallel opening the two outer leads are explicit. Therefore W avoids both original ports. Apply the preceding paragraph at W. This proves 2 and 3. To extend its terminal traversal choose one route through the continuing slot at each ancestor. No simultaneity between two alternative routes has been assumed.

## 5. Cost and limits of the packing

Write A for the common price set on one selected cycle, \(d=\min A,\ p=\max A\), and l for the fixed physical cost outside the r copies. All of
\[
                                l+rA
\]
are genuine cycle lengths, where \(rA\) means the r-fold sum. There is always a run of \(r+1\) consecutive lengths by the unit pairs, hence in the dyadic-free case \(r+1\) consecutive lengths **between successive powers**. For a common pair \(a,a+1\), in particular the next power above \(l+ra\) must exceed \(l+r(a+1)\).

There are absolute constants \(C,\gamma>0\) under the [linear cardinality](../astra63/linear_terminal_unbounded.md) and [two-unit margin](../astra63/bare_count_prices.md#1-statement-and-charging-convention) inputs such that
\[
                l>r(p-2d)-Cp\ \ge\ 2r+(\gamma r-C)p .          \tag{2}
\]
Indeed \(|A|-1\ge\beta p\) for fixed \(\beta>0\) by linear cardinality with two bivalents and a unit pair. The [uneven sumset lemma](../astra63/uneven_sumsets.md#an-uneven-sumset-test) fills the central interval with loss at most \(T=\lceil12p/\beta\rceil\) at either end. If \(r(p-2d)-3T\ge l\), the translated upper endpoint \(l+rp-T\) is at least twice the lower \(l+rd+T\). This would force a power. This also explains why no nonempty trimmed interval needs to be assumed for the complementary case. One may take \(C=36/\beta+3\).

For sufficiently large **absolute** r this forces a toll of order \(rp\) without any half-density assumption on the individual menu. For three copies one should use their true sumset, or a [smaller deficit test](deficit.md) when applicable. The list depends on J. The three sections may all be in one top-level slot. Neither (1) nor (2) requires that they occur on a prescribed maximizing rim, controls a prescribed outside length from above, or guarantees their total price is a fixed fraction of an enclosing maximum.
