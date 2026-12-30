# All large narrow deletions in an ordinary hierarchy lie on one branch

30 December 2026 UTC. The [single-opening theorem](exceptional_deleted_receiver.md) has an across-level version. The distinction between one real outside return and **all** real outside returns is essential here.

## 1. Physical scope

Let X be a finite simple 2-connected dyadic-free graph. Use any ordinary body tree inside X with the [usual physical inclusions](general_pole_geometry.md#physical-bodies-and-decomposition). Every raw body has order strictly below N and two bivalent ports. Its open interior has no other incidences in X. Distinct child raw bodies lie in their own serial positions and can share only ports. Ancestor ports, if retained in a child, are child ports. We may also take a forest of these trees if its top bodies have disjoint edges and share only ports, with no other incidences of their open interiors. This includes the blocks of a [least genuine defect ring](serial_reassembly.md) and also a single ordinary derivation with X the root. In the latter case the root is treated as described below. No minimality of X is needed.

At a rigid occurrence P use a skeleton receiver y. The permitted ends are any two distinct actual vertices in the physical \(D_y(P)\) of the single-opening theorem. For an occurrence with a real exterior connection between the two ports, use the maximum b and spread h of **all** simple paths between those ends in \(X-y\). When the occurrence has no exterior connection, allow just its surviving port pair with all paths in \(D_y(P)\). In a 2-connected X, only a whole root without an exterior needs this convention. An isolated extra vertex outside P with neighbors at both ports already supplies such a connection.

Call the observation narrow if
\[
                      b\ge b_*, \qquad h\le\epsilon b
\]
for a sufficiently large absolute cutoff \(b_*\) and sufficiently small fixed \(\epsilon>0\). All prices in this note count physical edges.

**Conclusion.** All rigid occurrences admitting narrow observations are on a **single chain by inclusion**. At each such occurrence there is only one possible receiver. Every later occurrence on the chain lies in a slot incident to the receiver at each earlier one. For some absolute \(c_*>0\), observations at earlier P and later Q always satisfy
\[
         c_* b_P\ \le\ |A_Q|-1\ \le\ h_Q\ \le\epsilon b_Q,      \tag{1}
\]
where \(A_Q\) is the actual price set of the chosen pair after deleting its own receiver. This holds for **any** choice of the observations at these two occurrences. In particular one may require growth by a factor at least two by fixing \(\epsilon<c_*/2\). If a sequence of narrow tests has relative spreads tending uniformly to zero, successive scales separate by a diverging factor.

The sum of one selected b per occurrence (for example the largest) is \(O(\operatorname{circ}(X))\), and the number of such occurrences is logarithmic in the physical circumference. There is no sum over different pairs at one occurrence in this statement.

## 2. Visibility from the exterior

For a body Q with ports a and d take its exterior T by discarding its open interior and **all** its own edges, keeping the ports. When there is an exterior connection, every remaining edge lies on some simple a,d path in T. Indeed adding an a,d edge for connectivity makes it 2-connected, allowing the one-edge case separately. This follows by replacing excursions through Q after deletion of any exterior vertex. If a port is deleted, excursions can only return at the same remaining port and can be dropped. Equivalently take a cycle of X through the indicated exterior edge and an edge of Q. It uses just one exterior a,d passage, since there are only two contacts. This latter proof also works if a real port edge is already present.

A narrow receiver at Q is not a port. By [narrow supply and the through-core transfer](exceptional_deleted_receiver.md#2-from-a-narrow-pair-to-many-expensive-y-slots), it has at least \(\rho b_Q\) genuine incident slots of maximum at least \(\rho b_Q\). A port has just two real incidences in the opening. Take \(b_*\) large enough throughout. In particular this receiver is absent from T.

In \(D_y(Q)\) with any one real exterior path adjoined, a path between the prescribed ends can be taken through that exterior. This follows by the common-edge path argument in the 2-connected expansion. The prescribed ends are not open exterior sites. Keeping the inside portion fixed, **every** exterior price can now be used in the Q observation. Thus a translate of the entire exterior menu is present. There is no extra assumption on its price spread. If \(|X|\le N\) and X has z sites of degree below three, [linear terminal counting](linear_terminal_unbounded.md#1-statement) applied to T, with at most \(z+2\) deficient sites, even bounds its actual maximum by \(C(|A_Q|+z+2)\).

In particular suppose a full slot of another occurrence lies in T with neither port of Q in its open interior. Choose an exterior path through one of its edges. The slot is private off its anchors, so the resulting path takes a complete transit. This exposes a translate of the slot's entire menu in \(A_Q\). We only need one such slot at a time.

## 3. Comparing the nodes

For each narrow observation reserve its supplied \(\rho b\) slots. Each has at least \(c_*b+1\) through prices and a unit step by the ordinary comparison as in [the different-deletion transfer](exceptional_deleted_receiver.md#3-transfer-a-full-menu-through-a-different-deletion). Decrease \(c_*\) and increase \(b_*\) if necessary. Make \(\epsilon<c_*/2\) small enough also for the single-opening theorem.

For incomparable P and Q, the supplied slots of P lie in the exterior of Q, and conversely. The ports of one body cannot occur in the open interiors of the other's slots. Thus §2 gives \(h_Q\ge c_* b_P\) and \(h_P\ge c_* b_Q\), impossible. This proves comparability. The single-opening theorem gives uniqueness of the receiver within each occurrence.

For Q strictly inside P, omit the single slot of P containing Q. All the other supplied slots of P lie wholly in the exterior of Q and can be used as above. This proves (1). If the containing slot does not touch the earlier receiver, **all** the supplied slots of Q survive its deletion. They are within the physical opening of P. Disregard at most two containing one of the earlier observation's ends internally. A surviving one can be traversed completely between those ends by 2-connectivity with an exterior connection or by port-to-port traversal at the exceptional root. Substitution gives \(h_P\ge c_*b_Q\), contradicting (1). This proves the incidence requirement. It is not legitimate to use this reverse transfer when the containing slot disappears on deleting the earlier receiver.

Every supplied slot lies on a real logical circuit of its own opening. Removing a marker from a 3-connected graph leaves a 2-connected graph. Lift one circuit with that slot at its maximum, giving \(\operatorname{circ}(X)\ge\rho b\). Thus (1) gives the sum and depth assertions by geometric growth. In particular any antichain of proper bodies produced by [private descent](dense_private_descent.md) contains at most one such narrow occurrence, irrespective of the orders or the actual prices of the siblings.

## 4. A stronger restriction at a physical minimum

At a genuine one-defect minimum take X to be the whole graph. Its exterior T in §2 has at most three low sites. If \(h_Q=o(b_Q)\) for a growing family of such observations, the entire exterior maximum is \(o(b_Q)\). Every exterior cycle has length at most twice that maximum, by using the chain block containing it and the longer arc between disjoint approaches from its chain ends. Every cycle using both the interior and the exterior has only one exterior portion. Consequently every cycle in X of length at least \(\lambda b_Q\) for fixed positive \(\lambda\) must spend all but \(o(b_Q)\) of its edges in Q. The number of simultaneous such cycles is not bounded by this assertion.

This concentration applies only to actual families with the stated through access. A narrow pair selected inside a pendant block after deleting additional donors, or whose menu forbids exterior excursions, does not automatically qualify. A bound on the length spread from above is different from a bound on the largest **consecutive interval**. Neither a bound on the entire circumference nor an obstruction to a single exceptional receiver is proved here.

[Finite checks](check_nested_deleted_receivers.py) and [output](check_nested_deleted_receivers.txt) exercise the transfer of exterior and nested slot choices on synthetic actual graphs, independently of the narrow-supply hypotheses.
