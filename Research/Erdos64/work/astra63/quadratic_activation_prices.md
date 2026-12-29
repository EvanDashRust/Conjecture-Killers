# Quadratic control of true physical maxima at a first failure

29 December 2026 UTC. Written argument using [linear absolute gaps](linear_activation.md), [the two-unit version](linear_activation_two.md), [embedded loss](embedded_loss.md), and the [directed-step inputs](exceptional_price_bound.md#low-advances-with-two-compatible-caps). The constants are absolute but unevaluated. No optimality of this exponent is claimed.

## Statement

Use the genuine ordinary derivation below N and logical circumference bound \(M\ge3\) as in [linear activation](linear_activation.md). Suppose every proper raw body supplies \([l,2l+2]\), in particular the usual (W) hypothesis suffices. Then the maximum true price of any simple logical circuit is \(O(M^2)\), and so is every slot maximum and every proper raw maximum. If the root fails (W) then its maximum is \(O(M^2)\) also.

A circuit may be in any opening of the derivation. We do not assert this bound on an unrelated pair of physical vertices in the root. We use the elementary binary cycle and root tests with actual physical prices. No relative gap bound or finite order cap on a component is added.

Set \(K=\lceil257M/\gamma\rceil\) with the absolute charged margin \(\gamma\) of the cited proof. Use one low interval at each proper occurrence as there. We have

* every activated circuit has weight at most K, so every slot's activated weight is at most K;
* every raw and slot price menu has consecutive gaps at most K;
* every proper raw body at its chosen lower l offers the adjacent prices \(l,l+1\), with \(l\le K\).

The fixed activation weight of a slot means its actual units and the chosen lower of each raw child within it. A bare edge weighs one. Every opening is rigid, since at a parallel node even the two alternatives together would already give an interval of excess at least minus two, impossible on a simple cycle. Here even a nonbare alternative has excess at least zero because it contains at least one child and at most one more paid unit than children. Two bare alternatives are excluded by simplicity.

## 1. Opposite parities at bounded distance

Every raw price has a price of the other parity at distance at most \(K+1\). To see this, represent its realizing route down through all the children that it actually uses. Choose a deepest used body, with a logical route R made entirely of bare edges. A change inside this body transfers to the original route through the same two poles with all other choices fixed.

If the opening has an active edge, take a logical cycle through that edge and an edge of R, possible by 2-connectivity. The active edge lies in a proper R-ear between two visits. The ear and its replaced R segment are a circuit of activated cost at most K. On the ear we can make one unit change from activation at the active edge, so choose the opposite parity. The absolute change is at most \(K+1\).

If the entire opening is bare, some proper R-ear has price of different parity from its span. Otherwise every terminal path has the same parity, by splitting at R contacts and summing the coordinate changes modulo two. This contradicts the [ordinary unit step](spare_unit.md). The ear and the replaced segment again cost at most K together. This proves the assertion. It extends immediately to any nonempty independent sum of raw menus.

## 2. A low unit or two-unit move at a unary step

We use a bound on the cost of a short route with given slots. In the opened rigid atom the distance between any two sites in activation weights is at most K by a cycle through them. On a terminal route with r marked slots, repeatedly replace a portion missing the marks by a strictly cheaper proper ear whenever possible. This preserves the marked slots, allowing either orientation. At termination each unmarked section has weight at most \(8K\). Otherwise take a site inside it at distance at least \(3K\) along the route from both ends of this section, using that each step is at most K. Any route ear has span at most K in these weights, by closing it with the span. So from this site take a path of weight at most K to a terminal and split at successive visits to the original route. As long as the current visit remains within K along the route of the chosen site, the next span lies in the unmarked section. The passage costs at least that span by the stopping rule. Thus all the visits remain within K, impossible. We obtain total activated weight at most \(8K(r+1)+Kr\).

Consider a route using just one raw child, traversed inside a slot g. We require two parent passages through that child with fixed outside prices \(u,u+\delta\), \(\delta\in\{1,2\}\), both outside prices \(O(K)\). Either outside can carry any child price. If a different nonbare slot can be on a terminal route with g, retain both on a short route as above and use a unit change in the other slot. At g keep the actual units. A nonbare slot supplies a unit change at the activation by changing one of its terms.

Otherwise use the [two-mark comparison](exceptional_price_bound.md#low-advances-with-two-compatible-caps). There is at most one other nonbare slot h, since a slot incompatible with g lies in a three-edge cut with the marker and g, unique by symmetric difference. Here we use the [three-edge criterion](zigzag_choices.md#the-branching-nodes-at-a-fixed-count), including the common-vertex case. Delete the marker, g and that h if present, retaining the other edges. The remainder is a genuine bare dyadic-free subgraph, with at most six sites losing a host incidence. By [embedded loss](embedded_loss.md) its order, including the endpoints, is bounded by an absolute constant. The two-mark comparison supplies the required change of one or two using bare edges outside g, and these costs are now bounded absolutely, allowing the actual two exterior joins on g. This use of embedded loss is one reason the bound here is not numerical.

## 3. Local unit changes along bare sections

There is an absolute integer \(C\ge10\) such that, writing \(J=CK\), every segment of J consecutive bare edges on a logical terminal route contains the tips of a proper ear using at least one active slot. It suffices to use open windows of J edges separated only by their endpoints. The ears found in disjoint such windows can be chosen with pairwise disjoint interiors and disjoint closed spans, also when the windows meet at an endpoint.

Here is the proof. Keep the whole route R in mind. Seek an ear from any site in the middle of the window, leaving a guard of \(2K+2\) edges on either side. Every proper route ear lies within K coordinate steps of either of its tips, in the sense that its two tips are separated by at most K, since it closes with their R span. This uses activation on the ear **and** on that span.

If there is no desired ear, all off-route components touching this middle, including all their contact edges to R, are entirely bare. Indeed in such a component any edge among these can occur on an ear from the chosen middle contact x. To see this identify all contacts other than x in a single vertex y and add a formal \(xy\). The graph on the component and the two sites remains connected after one vertex deletion. Deleting x or y uses the open component's connectivity and the existence of contacts at both sites. Any deletion within the component leaves every remaining part reaching a contact, by 2-connectivity of the opening. A common circuit of the tested edge with \(xy\) gives the required ear after unfolding. Parallel contact edges are individual choices in this connectivity argument.

Take the bare graph of the window, those components and all their contacts, and the chords from the middle. Every such chord is bare for the same reason. The contact sites are within the window, by the span bound. Only the two guards and possibly the original marker ends need be marked for [embedded loss](embedded_loss.md): every other vertex retains its full star from the simple 3-connected atom. All retained edges are real unit edges. Embedded loss bounds the order by an absolute constant times \(K+1\), impossible for C large enough.

Each ear thus found gives replacements at two consecutive prices at most \(K+1\) by activating it and varying a term by one. They cost at most \(K+1\) above the original span. Tips are beyond the guard from window ends. If ears from different windows met off the route, connecting their middle tips up to a meeting would give a proper R-ear with span greater than K, impossible. Thus the replacements are simultaneous. In different opened occurrences they are also private: they use only the unselected slots off those routes, and no marked child is cut away.

## 4. Reserving before costs grow

Use either a logical simple circuit, or the terminal route of a root failing (W), and choose its maximum realization. In every child traversed there choose a maximizing route in turn. All occurrences are physical. Write p for the selected maximum. A fully exposed node v contributes a fixed cost \(u_v\) of units plus the independent raw maxima of its \(k_v\) used children. There can be many children in one slot. A synthetic root standing for the first circuit is allowed and is counted once. Put \(T=K^2\). We have
\[
                       u_v\le T .
\]
For a circuit this follows immediately from its activation. For a logical terminal route take a shortest path in activation weights between the same ends, of cost at most K. Between successive hits of this short path on the route, the coordinate displacement along the route is at most K, by a common edge or by a cycle with that route span. Summing over at most K steps gives the claimed bound even on the route's full activation weight.

Open the initial node. Maintain the frontier of unexpanded raw bodies, its cardinality f, the number h of expanded **ordinary** unary nodes, and \(U=\sum u_v\) over expanded nodes. Expand nonleaf frontier nodes first, and only when there are none left expand the leaves. Stop when there is no frontier or when
\[
                       f\ge4K,\quad h\ge4K+4,\quad
                   \text{or}\quad U\ge100KJ .
\]
A nonleaf means \(k_v\ge1\) on its chosen maximizing route. Each expansion increases U by at most T. Thus always \(U=O(K^2)\) and
\[
                           p=U+\sum_{i=1}^f p_i ,
\]
where \(d_i,p_i\) are the actual raw extremes on the frontier. The sum of any choices there, with the exposed units, is genuine. In all cases any interval obtained on the original circuit or root must have upper price minus twice lower at most two, by physical dyadic exclusion or by failure of (W), respectively.

There is nothing more to do if \(f=0\). Otherwise use the following cases in order.

**Many frontier terms.** For \(f\ge4K\) take two disjoint reserves of K terms each. Use the first at their low unit pairs, hence on an interval of width K. Add all other frontier terms in full by their gap bound. The reserve costs at most \(K^2\) at its lower end. By (1) of linear activation the other terms have
\[
                           \gamma\sum_{\rm other}p_i
                               \le 2+U+K^2 .
\]
Repeat with the second reserve. Each term is covered in one of the two bounds.

**Many unary steps.** For \(h\ge4K+4\) use the variations from Section 2 at \(4K+4\) of them. Keep all other exposed costs as they were and put \(U'\) for the modified total at the lower choices. Since each such change replaces a nonnegative cost by \(O(K)\), \(U'=O(K^2)\). The movement choices are independent with the full remaining frontier. A selected unary passage uses its one marked child, permitting either continuation in the next layer. The other slots it may visit have no selected descendants there. This includes nested changed steps with reversal of a child's orientation.

The increments include every even integer from zero through \(4K+4\), by pairing the ones. Put \(D=\sum d_i,\ B=\sum p_i\). For each integer
\(D+2K+2\le m\le B\), take a sum price at most \(m-(K+1)\) and within K below it, by the sum gap bound. If necessary change its parity at cost displacement at most \(K+1\), using Section 1. The resulting sum price is at most m and within \(3K+2\) below it. Its difference from m is even. Thus the actual interval includes
\[
                          [U'+D+2K+2,\ U'+B] .
\]
We have \(B-2D\le U'+4K+6\) even if the displayed interval is empty. This pays for every frontier maximum by the charged margin.

**Many exposed units.** In the remaining case we have \(U\ge100KJ\), \(f<4K,\ h<4K+4\). The number of all expanded nodes is at most \(16K\). Indeed until expanding leaves, each ordinary branching node increases the frontier by at least one, so there have been at most \(4K\) such nodes. There are at most \(4K\) leaves to expand once all current members are leaves. Count also the initial node and the unary nodes. Thus
\[
                        \sum_{\rm expanded}k_v\le20K
\]
by the number of edges in this partial tree. The synthetic circuit, if present, costs at most K. In each expanded terminal route the units on nonbare slots cost at most \(2k_v\), and the remaining bare sections number at most \(k_v+1\). Therefore there are at least
\[
                      (U-41K)/J-36K\ \ge\ K
\]
whole windows from Section 3, just by taking floors on each bare section. Use K of their independent changes for an interval of width K, modifying the fixed cost U to a lower baseline of at most \(U+K(K+1)\). As in the first case add the entire frontier in full. This proves the required bound also here.

In every case \(p=O(K^2)\) with absolute constants. Since \(K=O(M)\), this proves the claim for all indicated circuits and the failing root. Every actual slot is on a logical simple circuit, and each raw term within a slot contributes its maximum there. Thus no additional exponent is needed at a proper occurrence.

This argument uses embedded loss and is not an effective replacement for an explicit larger pricing bound. [Finite controls](check_quadratic_activation.py) and [receipt](check_quadratic_activation.txt) exercise the shortening, window and parity steps. No graph comparison is inferred from a synthetic price system.
