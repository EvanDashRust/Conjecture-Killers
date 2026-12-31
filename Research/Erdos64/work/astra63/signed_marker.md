# Marked access with a signed interval test instead of a width bound

31 December 2026 UTC. We use [the first length over a cutoff](first_over.md) and the **combinatorial** sections of [polynomial marker access](polynomial_marker_route.md). A bound on the width of a terminal interval is not needed. We can ask for a path whose number of steps is also bounded **below**, using an interior return. The interval input is needed only at the starting terminal pair.

## 1. Statement

Work in one actual ordinary rigid opening \(R-e\) strictly below N. Fix a connected logical subgraph G, with all its slots and at most six sites missing R incidences. Give it two different terminals. Take p sufficiently large bounding all simple logical paths in this opening at true slot maxima. For example take twenty times the price maximum of the starting raw, by [the path charge](signed_geodesic_expansion.md#2-parameters-and-the-local-partition). We allow the following choices.

* Take \(S=2^{\beta\sqrt{\log_2 p}}\) for sufficiently small absolute \(\beta>0\) and p equal to twenty times that starting maximum.
* Or use any \(S\to\infty,\ S\le p^{1/10000}\) if **each immediate raw term** on the slots of G has maximum at most \(T=\lfloor p/S^2\rfloor\). In this case there is no condition on the raw terms elsewhere. The whole serial slot may have maximum much larger than T.

In both cases put \(U=p/S^{1/2}\), \(k=\lfloor p/S^{200}\rfloor\), using the same definition of T. Let \(E_G\) denote the best signed excess of a consecutive interval of physical prices at the indicated pair, and require \(E_G\le C T\) with C fixed. Color logical edges of G green, requiring every nongreen slot to have true maximum at most a fixed J. If a simple terminal path of G uses a green slot then one such path has **fewer than U logical steps**.

If the maximum terminal **logical** length reaches k, we may require at least \(\lfloor p^{1/100}\rfloor\) steps on that path too. The exponent in this lower requirement can be increased slightly. These estimates concern a visit to some green edge. The physical minimum of a short template need not follow from its logical length alone.

## 2. Exteriors on compatible slots

Let \(b=\lceil 8p/U\rceil,\ h=\lfloor U/(100b)\rfloor\). Thus \(T=o(h)\), \(h\asymp p/S,\ h/k\to\infty\). Uniformly in connected subtests as above the [first-length estimate](first_over.md) gives a signed interval of excess at least \(4m-O(T)\), where m is the first logical terminal length reaching k, whenever there is one. It also bounds the shortest length in the same fashion. At the slower S this uses the [global expansion](signed_global_tradeoff.md) under the new initial choice of path, and at the power scale the immediate-raw assumption makes the conclusion local.

In either setting the physical sumset on any fixed simple logical path of j steps in G has an interval of excess at least
\[
                              -(1+\gamma) j-O(T),               \tag{2}
\]
with \(\gamma\le1/10\). Indeed unpack its slots, use [the full-list calculation](signed_global_tradeoff.md#4-closing-the-terms), holding bare edges fixed. In the second setting all raws are already small, while two joins per term are covered at rate \(1+\gamma\). No large cost for the number of nonbare terms occurs in (2).

At the root with a green route requiring at least U steps we can thus find a nongreen P with \(k\le|P|\le h\), by the first-length estimate and the hypothesis on \(E_G\). For the lower requirement suppose there is no green route in the stated range, and the logical maximum is at least k. The same choice of P is again possible, with \(k\le |P|\le h\), so P is nongreen.

## 3. Finding the two private exits

Use the recuts and continuation of [polynomial marked access §§3–5](polynomial_marker_route.md#3-choosing-the-intermediate-length-and-the-depth). We give the quantitative changes, including how to replace the distance input. A node at depth i below the root will have every green terminal path of length at least \(U-4ih\ge U/2\), and a nongreen P between k and h steps. The root may also have green routes of fewer than \(d_0=\lfloor p^{1/100}\rfloor\) steps, in proving the lower requirement. Use the following protection there only.

In the initial cut at any node include all lost-star sites and the two terminals. At the root include additionally the P sites at distance less than \(d_0\) along P from either end. Call the P sites outside those end strips available at the root and allow all P sites in the lower nodes. A proper P-ear through a green edge with **both** tips available must have length at least \(U/2-h\). Indeed its insertion always gives a green route, and at the root this retains both P end strips. The maximum number of such ears with disjoint tips and interiors is \(O((1+p/U)^3)\) by stabbing spans and the two orders, with the common upper bound p on arbitrary logical path length. In the graph without P edges and with unavailable sites deleted, use the marked-path transversal from the cited proof to include an additional \(O((1+p/U)^3)\) sites in the initial cut \(Z_0\). Thus \(|Z_0|=O(p^{1/100})\), since \(S\le p^{1/10000}\).

As there let \(q=|Z_0|+1\). In at most two recuts one obtains q disjoint stems from surviving P sites to different joints with a green route to an original label, the stems costing at most h steps **altogether**. Here are the checks on applying that argument.

* With current cut Z the return core on \(P-Z\) (excluding P edges) contains no green edge, and each hanging part has just one joint with the core. The extra P sites at the root are actual labels, not deleted incidences when applying the full-star tests to the hanging parts. The invariant gives a green route from each colored joint via its part to one original label, also allowing a direct edge. The number of colored joints is \(\Omega_J(k)\) by [marked slot loss](marked_slot_loss.md), since \(|P|\ge k\). Those using a part with at least three label incidences cost \(O(|Z|\log(2p))\) by the physical power projection. Only nonexceptional joints are requested.
* A failed linkage of rank q permits a cut of size below q. A failure of the cost bound at rank at least q gives the same dual tolls with \(\ell\ge h/q\gg p^{9/10}\), of total at most \(q\ell\). Removing tolls greater than \(\ell/p^{9/10}\) costs \(O(p^{.91})\) sites. The surrounding A-ears through remaining targets require \(\Omega(p^{9/10})\) steps, so their packing and hence the further marked-path cut cost \(O(p^{.3})\). Thus throughout the recuts \(|Z|\log(2p)=O(p^{.91}\log^3(2p))=o(k)\), since \(k\gtrsim p^{.98}\).
* Each recut removes the old colored joints from the new core, giving every new colored arm one additional cut incidence while keeping a route to the original labels, as in [the two recuts](cheap_terminal_marker.md#4-two-cuts-force-many-short-approaches). Hence two failures are impossible by the third-incidence bound. As in that proof trim the stems at their last visits to P. Their starts are still outside \(Z_0\).

Two of the arms reach the same label z. Their supports meet each other only at z. Each consists of the hanging component with its joint and z, omitting the other label incidences, or the corresponding direct edge. All internal logical stars are full except at most the endpoint of the one omitted incidence. Each has a green traversal. The two stems meet the arms only at the assigned joints and miss Z. We keep the entire price menus in these two tests, without an assertion about the individual prices on the stems.

## 4. Using both child tests on a cycle

If z is on P, close either test separately by its stem and the old P segment from the start to z. This is a simple cycle of real slots, since all stem starts are outside Z and the arm misses P except possibly its own joint at a trivial stem and the endpoint z. If z is off P, close both tests together by both stems and the P segment between their starts. This uses each arm test once and z just once. The outside length in either case is at most \(2h\). Its slots contribute at least \(-2(1+\gamma)h-O(T)\) in signed excess by (2), applied separately to the bounded number of paths if needed. The total excess on each cycle must be negative.

In particular the shortest length in each arm is at most
\[
                 \frac{2(1+\gamma)h+O(T)}4<h .
\]
For the simultaneous calculation the mate contributes at least \(-O(T)\) even before obtaining this bound. The very same estimate holds for the first length at least k in **either** arm whenever it exists, by (1) of the [cutoff proof](first_over.md).

Use any green traversal in the chosen arm to replace the P segment in the parent, using a shortest logical passage through the mate when z is off P. This costs at most \(3h\) other steps. At the root the new path has length at least \(d_0\), since even in the on-P case it retains the end strip on the side of the interior start away from z. Thus in both formulations each green traversal of the child costs at least \(U-4(i+1)h\) steps. This excludes the direct-edge child. It also shows that the first logical length over k exists in each arm and gives the desired nongreen reference there. No extra term proportional to depth enters the upper bound h. This proves the induction with the same active slot list and at most three damaged stars below the first level.

The two tests therefore exist down to depth b. Use [the long continuation argument](cheap_terminal_marker.md#6-a-long-arbitrary-path-by-continuation-through-the-two-tests) on this tree. One can start in either direction, traversing a green child and continuing in the other. If z is behind both starts one uses the first child in reverse and continues from the second joint, missing z in the next call. The terminal of degree at most two to be avoided cannot be a stem start or the next repeated z on such an ordering. This gives an arbitrary simple logical path of at least \(b U/2>p\) steps, impossible. The chain uses logical steps throughout, with choices of physical prices only in the independent cycle tests of §4. This proves the assertions.
