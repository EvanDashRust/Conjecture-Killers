# A near-square-root price test for large owners at a single long turn

2 January 2027 UTC. This improves the large-component threshold in [the original arm alternative](radial_apex_arms.md) from \(D^{1/15}\) to \(D^{1/2-o(1)}\). The ingredients are [four-price separation](radial_four_prices.md#2-paying-for-two-differences-at-one-of-many-independent-windows) with the actual angular entrance, [signed service](shared_signed_service.md#1-a-local-replacement-for-congruence) and a bound on the **last** portion of the fixed approach to a decoration.

## 1. Statement

Use the single-apex setup and comparison inputs of [the original theorem](radial_apex_arms.md#1-statement-at-a-growing-turn), with at most one original low site and a genuine geodesic P in \(X-y\) of length \(D\ge n^a\), fixed \(a>0\), joining two neighbors of y. Require the signed service theorem above, instead of the large-modulus condition for service. Use subpower thresholds for the short-rank, fresh-wave and protected-distance inputs, possible by the fixed-power hierarchy or by the uniform version under its stated additional hypotheses.

There is an interval I of at least \(D/200\) consecutive positions in the middle third of P and a threshold \(T=D^{1/2-o(1)}\) such that at least one of the following holds. Use the components W off P and y, counting \(k_W\) different P contacts and \(z_W\) sites of degree below three in W alone.

* At least \(cD\) sites in I see a W with some ordinary P-to-P price greater than T, using a nonempty open path in W between **different** P sites. Except at \(o(D)\) positions, every such W offers a short path to y from the indicated start and satisfies
\[
                1+z_W+(1+k_W)r_*\gtrsim T,\qquad
                                  r_*=D^{o(1)}.                 \tag{1}
\]
  In particular each of these owners has at least \(D^{1/2-o(1)}\) true incidences to P and y combined. No bound on the number of starts charged to a single owner is asserted.
* There are \(\Omega(D)\) true full two-contact decorations at y as in [the private-arm conclusion](radial_apex_arms.md#1-statement-at-a-growing-turn), with actual open parts disjoint, each of strict order with its contacts, and fixed approach prices \(u_i=o(D)\). Their real through menus \(A_i\) have minima at most \(r_*\), least power in \(u_i+A_i\) at least \(c'D\), and no integer interval of width \(10r_*+10\) through cost \(D/100\). In particular [the nested volume alternative](radial_nested_volume.md#3-returning-to-the-denial-at-one-real-arm) can be used on the same family.

The second case keeps the forbidden interval and the true price and order guards. Since its approaches may be larger, the original \(O(D^{2/5})\) approach cap is not part of this new alternative.

## 2. A gap for four prices over nearly the full turn scale

Fix a sufficiently large integer \(g_0\ge 10^4\), also large enough for the local wave in [the fresh argument](radial_apex_fresh.md#4-eventual-alternatives-inside-w). Use [the angular entrance](radial_apex_modulus.md#3-a-choice-of-direction-with-all-unit-corrections) at \(g_0\) unit corrections, with resulting orientation of P. Put w at its midpoint. The entrance from y to \(P_u\), \(u=w+3r\), offers a consecutive interval of width \(g_0\) at base cost at most \(30W_0\), with open support in \(X-y\) within \(30W_0\) of \(P_w\). Here \(W_0\) is the position error of [the short y connectors](radial_apex_modulus.md#2-access-to-y-at-every-position), at least \(100r\). Increase \(r_*=D^{o(1)}\) to dominate both constants and all fixed multiples of the local wave bounds as needed.

Choose
\[
           k=\lceil10r_*+10\rceil,\qquad
           B=\left\lfloor\frac{D}{(k+1)\ln^2(2D)}\right\rfloor .
\]
Use I between \(w+20B\) and \(w+\lfloor D/100\rfloor\), rounding inward. On any window J of at most B P edges in I, take all genuine replacements in \(X-y\) of length at most \(2B\) meeting P only inside J, between the given ends. Write S for their price set. Then except on windows touching a union of \(O(k\ln(2D))\) intervals each of length at most \(20B\),
\[
          u',v'\in S-S,\qquad 0<|u'-v'|\le g_0
                                  \quad\text{is impossible}.   \tag{2}
\]
The total exclusion costs \(o(D)\) positions.

Indeed, if \(k\lceil10\log_2(2D)\rceil\) failing windows have pairwise separations greater than \(5B\) in P order, all their witnessing changes are usable together. Every changed site is within distance \(2B\) in \(X-y\) of a window endpoint and the reference path is geodesic there. The entrance is clear by the location of I. In each group of \(\lceil10\log_2(2D)\rceil\) failures, isolate a difference between one and \(g_0\) by [the signed collision](radial_four_prices.md#2-paying-for-two-differences-at-one-of-many-independent-windows). For clarity, the first differences have two equal subset sums by their bounded range. On a nonzero coefficient of the resulting signed relation substitute the second difference of that window and keep all the others. The new signed sum is the desired actual two-choice change over the group. This uses one price per window in each choice.

Combined with the entrance, the groups give every price \(b+[0,k]_{\mathbb Z}\) from y to the last position h of I. We have \(b\le D/100+o(D)\), since all additions cost \(O(r_*+k B\ln(2D))=o(D)\). Take a power \(\Pi\in[D/8,D/4)\), and choose a connector to y from P at a position j within \(W_0\) of
\[
                              h+\Pi-b-4W_0.
\]
It has length \(e\le3r\), and j lies on P at least \(D/12\) beyond h. The connector misses all changed supports and the entrance off y by geodesicity and the distance estimates. The shortfall to \(\Pi\) from \(b+j-h+e\) lies in \([2W_0,5W_0]\) and so is payable. This gives one simple dyadic cycle. Hence a maximal separated list of failing windows has smaller size. Exclude their \(6B\)-collars to obtain (2).

In particular outside an additional \(o(D)\) cost of local collars, every component W incident at a surviving station offers a proper passage of cost at most \(r_*\) from it to y. Apply [the four-price wave](radial_four_prices.md#3-exits-from-a-whole-component-without-a-common-modulus) with labels P and y, centered on the clean window there. Every ordinary site is full except possibly for the one original low vertex. Mark that vertex as well in the growing test. The extra constant does not affect the large test, and a small saturated W containing it costs only a bounded number of stations, as in [small saturation](radial_apex_fresh.md#4-eventual-alternatives-inside-w). No short exit to a P position of displacement above \(B/2\) is possible, by geodesicity in \(X-y\).

## 3. Local owner comparison and priced blocks

Set
\[
             H=\lfloor\sqrt B\rfloor,\qquad
                      T=\lfloor H/\ln(2D)\rfloor .
\]
In particular \(T=D^{1/2-o(1)}\), \(T=o(H)\), \(H(T+1)\le B\) and \(T^2=o(D)\). Call W large if its maximum ordinary price exceeds T.

For any surviving x at such an owner, apply [the few-contact comparison](radial_apex_arms.md#2-few-contacts-make-a-long-ordinary-excursion-impossible). Its geometric construction is independent of the exponents. Here are the scale and replacement checks. A countersequence to (1) has
\[
                1+z_W+(1+k_W)r_*=o(T).
\]
It supplies a long ordinary witness at x,v through W, of price greater than \(T/2\), and the actual short exterior of cost \(O((1+k_W)r_*)\) avoiding W. The connected through core with that exterior is a real 2-connected graph with \(o(T)\) low sites and order at most n. The proper gap test at a sufficiently small fixed power gives an attained price between \(T/4\) and \(T/2+o(T)\). The cited local unit test then gives two proper x,v paths through W of costs at most \(10T\) differing by one. Their common span is at most \(10T\) by geodesicity. Avoid the \(10T\)-collars of the excluded windows and of the ends of I at the outset, costing \(o(D)\) more positions. This contradicts (2), proving (1).

If fewer than \(cD\) starts see any large W, group the sites of I into blocks of H sites, dropping one remainder. Omit blocks touching the exceptions for (2). As in [the actual block construction](radial_apex_arms.md#3-many-short-through-owners-can-be-grouped-on-one-real-rail), keep each block's rail, the nonlarge W having all their P contacts there, and all their incidences including y, and add the actual rail incidences to y. Omit the boundedly many tests reaching the order cutoff N with y. The tests are disjoint off y. Their low counts apart from y total at most \(cD+o(D)\). In fact missing incidences beyond those to large owners only affect a T-margin at either end by geodesicity, and \(D(T+1)/H=o(D)\).

Delete y to test each block. Every transit between its two ends costs at most \(H(T+1)\le B\), by splitting at P visits. This includes all transits of its through core. By (2) the full menu meets the hypothesis of [signed service](shared_signed_service.md#1-a-local-replacement-for-congruence) at \(g_0\). Indeed the difference between two differences is exactly a difference of two sums. The true decorations at the bivalent sites and the charge \(O(cD)+o(D)\) for exceptions are unchanged from the cited block construction. In particular every part hanging off the through core meets it only at its joint, and one failing to give a full arm must have a loss by the strict one-joint comparison.

Use the indicated service paths on the blocks, otherwise retaining the old P. Their individual lengths are at least the old spans by geodesicity and at most B. On the resulting one actual rail of length \(M\ge D/201\), at least \(0.9M\) positions offer power arms to y for sufficiently small c. This follows from the \(110/g_0\) proportional loss and the constant times the exception and block count, together with the negligible omitted spans. The arms meet the rail only at their own start, with matched conflicts as in that theorem.

## 4. The last excursion instead of the diameter of the block

In a chosen power arm let \(v_i\) be the base of its final decoration and \(u_i\) the cost of the fixed bare approach. Concatenate the chosen block traversal up to the offer with that approach. This is a simple path in the through core from the first block endpoint to \(v_i\), with no visit to y. Split it at P visits. All complete portions together cost at most \(H(T+1)\). The remaining terminal portion after the last P visit stays in a **single** nonlarge W. Its length is at most \(1+16T^2\), as follows.

Use in W only the edges and incidences occurring on ordinary P-to-P passages. Identify their P tips as a single site q, suppressing duplicate edges. Every retained W site is on a cycle through q or has just its one link to q, the latter only for a singleton passage interior. More explicitly any incident retained W edge already belongs to a passage with at least two internal sites, giving such a cycle. For each nonsingleton component off q, its union with q is 2-connected. Deleting q leaves it connected, and after deleting another site every surviving site can still reach q by its own cycle.

Each cycle through q here has length at most \(2T\). If it opens at different P tips use T directly. If both incidence choices open at the same tip a, approach its open W part from some other P contact of W, stopping at the first hit. There is such a contact by the retained passage, and W itself is connected. Continue on the longer portion to a. This gives an ordinary passage with at least half the cycle length. Every cycle missing q has length at most \(4T\) by two disjoint approaches from q to distinct points and retaining the longer arc. Thus the circumference in the indicated 2-connected graph is at most \(4T\). The [path versus circumference bound](radial_apex_arms.md#4-least-powers-at-the-same-last-piece) bounds every simple path there by \(16T^2\). These are graph-length comparisons only. The only claim of physical realization used the two **different** P tips.

Every W edge used in the actual through core was retained, since its block transit splits at successive P contacts. The last portion after leaving P therefore costs at most the one entrance edge plus this path bound, also valid for the singleton case. In particular the whole approach to \(v_i\) starting at the block endpoint, and \(u_i\) itself, cost at most
\[
                           H(T+1)+1+16T^2=o(D).
\]
This is where using a separate last portion matters. Squaring the bound on the whole block need not give \(o(D)\).

## 5. Actual shifted powers

The [least-power placement](radial_apex_arms.md#4-least-powers-at-the-same-last-piece) now applies. At each station use the least power in \(u_i+A_i\) available at that same prefix. Prices through \(M/100\) account for at most \(2(1.08M+1)/3\) offers by the two-image count allowing a matched conflict pair. This leaves \(\Omega(D)\) arms at higher power. Retain one per conflict group. Their full last decorations and private approaches are genuine and disjoint off the rail and y by the original service geometry. None is just a direct edge because of the bound in §4. The short-generator incidence test at its base gives a minimum at most \(r_*\) in its full unshifted menu.

For the interval bound, use the approach of §4 from the original first block endpoint to the decoration. Its price is \(o(D)\) and its only P visits are inside the block. The [angular placement against that decoration](radial_apex_arms.md#5-no-early-long-interval-on-any-of-the-same-pieces) uses only this price condition and the \(o(D)\) block span. A putative interval of width \(10r_*+10\) through \(D/100\) can be positioned at a power between \(D/16\) and \(D/8\) using a short connector to y from the unaffected earlier part of P. That connector misses every retained W inside the block because its P tip is outside it. This yields a forbidden simple cycle, proving the interval assertion. The earlier proof supplies an actual bypass for the two contacts as well.

The estimates at large owners measure true incidence loss, not boundary size or the density of hereditary deficits. They leave open the possibility that one such owner supports many different P stations.

[The finite controls](radial_angular_check.py) and [receipt](radial_angular_check.txt) check the projected through cores, including cycles with two incidences of a common original contact, and the angular reserve arithmetic. [The four-price script](radial_four_check.py) separately checks the signed isolation step.
