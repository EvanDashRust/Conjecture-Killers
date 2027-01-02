# Every component with closely connected labels has unbounded detour ratio

2 January 2027 UTC. A new **local** alternative at a weak boundary. Its conclusion uses the maximum in the *one open component being tested*. There may be arbitrarily many other components of far greater maximum price. No upper bound for the ambient circumference or any radius, degree, or order-to-price ratio is used. The price input is the guarded [physical detour comparison](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) on 2-connected graphs, with the uniform dependencies there. The path choices below do not use an artificial terminal.

## 1. Statement and price input

Let Z be a nonempty connected open graph, with actual incidences to a set L of at least two different exterior sites, each used. In the graph consisting of Z and these incidences count z low sites **in Z**, those below degree three. Require this graph to be finite, simple, dyadic-free and of order strictly below the one-defect comparison N. Let D and P be the shortest and longest **proper** prices. These are simple paths with distinct ends in L and nonempty open part entirely in Z.

Suppose the exterior provides connections between all pairs in L of lengths at most h, wholly off Z. All these paths and the tested graph must belong to a single actual simple dyadic-free graph. They may share any exterior sites. The order guard is used only on Z with its incidences.

For every fixed \(R<\infty\) there is a constant \(C_R\), independent of N and of the number of labels, such that
\[
             \boxed{\qquad P\le RD\quad\Longrightarrow\quad
                              D\le C_R(1+z+h).\qquad}           \tag{1}
\]
Equivalently, \(P/D\to\infty\) whenever \(D\to\infty,\ z+h=o(D)\). The bound does not supply a numerical \(C_R\). The exterior condition is genuine. A long private chain does not have small minimum by the connected signed bound alone.

Here is the signed bound we use. In a connected physical subgraph of the tested graph with r sites below degree three, between any two distinct terminals of true minimum d and maximum m, there is a full interval \([l,u]\) of prices with, for every fixed \(\eta>0\),
\[
                       u-2l\ge \gamma d-\eta m-C_\eta(1+r),    \tag{2}
\]
where \(\gamma>0\) is absolute and may be taken at most one. In particular, along a denial of (1) at growing D, for \(r=o(D),\ m=O(D)\), the best excess is at least \(\gamma d-o(D)\). This includes small d. A trivial path at coincident ends uses \([0,0]\).

For uniformity, use the [actual block proof](../../astra63/general_signed_distance.md#the-chain) with the [guarded arbitrary-terminal estimate](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) on each nonbridge block, all strictly below N. A hanging part off the chain must cost an original low site by restoring its joint and pruning a possible leaf. Thus at most \(2r\) interior bivalents in the blocks and at most one plus the number of nonbridge blocks plus \(2r\) bridges need payment. At fixed tolerance \(\xi\) the blocks with internal damage, and the clean blocks above a fixed maximum cutoff depending on \(\xi\), together cost at minima with one unit per block at most \(4\xi m+O_\xi(1+r)\) by that estimate. Other nonbridges have two bivalent ends by strict comparison. Each has the [ordinary margin and unit pair](radial_uniform_logical.md#1-a-hereditary-class-with-no-minimum-order-parameter). Reserve a fixed number of these bounded blocks for one interval of unit changes as wide as the cutoff, then add the other full lists, or pay a fixed loss if too few. The interval excess is at least a fixed positive multiple of the sum of their maxima, less the preceding charges, since each margin pays a bridge. The minimum d is at most twice this sum plus those charges. Taking \(\xi\) sufficiently small gives (2).

## 2. A minimal open test, now minimizing sites

Work on a denial sequence at some fixed R, so \(D\to\infty\) and \(z+h=o(D)\). Set
\[
                              B=z+\lceil\sqrt D\rceil .
\]
Take a **smallest by order** connected nonempty induced part U of Z with at least two different original labels and with at most B low open sites, measured retaining all its own incidences to L. Existence uses Z. Write losses for these low sites of U. A retained open site having all its U incidences, including all its label incidences, cannot cost any new loss. Each open site has at most one label since \(D>2\).

Choose a shortest proper path Q in this test, from label s to label t, with length \(d_*\) in \([D,RD]\), indexed from zero. The inner rail of Q (coordinates 1 to \(d_*-1\)) is geodesic in U. Every simple cycle in U meeting the inner rail in at least two sites has length at most \(2P\). Take the first and last sites of that cycle along the rail and insert its longer arc between the two outer portions of Q. These portions are disjoint from that arc off the contacts. This is a proper path. There is no assertion about arbitrary cycles in hanging parts.

We will use two rail facts, proved in §§3–4. For any fixed \(\kappa>0\), take a prefix A and suffix T of the inner rail separated by at least \(\kappa D\) coordinate units, both nonempty. Then
\[
       \text{there are only } O(1)\text{ vertex-disjoint A,T paths in U}.       \tag{3}
\]
Constants may depend on \(\kappa,R\) and the fixed inputs. The paths may start or end anywhere on those rails. In (3) the exterior **is not** added to U.

## 3. Rungs and long returns

Suppose we had unboundedly many disjoint paths in (3). Trim to open parts off both rails. After taking a subsequence and reversing one indexing if necessary, we get a growing number n of disjoint rungs in monotone order, by Erdős–Szekeres. Every rung has length at least \(\kappa D\). The following is the [ordered ladder argument](../../astra63/geodesic_slots.md#ordinary-components) on true edges.

Index each rung constantly and interpolate the indices on both rails, extending constantly at the ends. An additional path between ladder sites, otherwise off the ladder, has index span at most
\[
                            K=10+\lceil 2R/\kappa\rceil .
\]
Otherwise weave across the strictly intermediate rungs in order, dropping up to one to reach the desired last rail. At an end on the interior of a rung use a part of that rung first or last. The additional path closes a simple cycle meeting Q at least twice with cost above \(2P\). The same argument bounds the index span of the neighbors of any one off-ladder component.

For any fixed \(\lambda>0\), only a bounded number of indices can have either of these properties.

* The component W off the two rails containing the open rung also contains another open rung.
* W supplies a passage between distinct sites of one rail, internally in W, costing at least \(\lambda D\).

Indeed in the first case a first connection from this rung to another through W produces two returns, one per rail, of total cost at least \(2\kappa D\). Use the longer. In the second case with this rung alone, each contact on either rail has index within K of this rung, by a path inside W to the first rung hit. Thus the long return exists within the same index bounds on its ladder contacts. Take \(\lambda\le\kappa\) by reduction. Omitting the outer \(2K+2\) indices on either end and spacing chosen indices by more than \(8K\) makes their rail portions disjoint and their open returns disjoint. Indeed shared off-ladder pieces would violate the bounded index span.
Install those returns together on the cycle formed by the two outer rungs and the two rail portions. Its length is at most \(2P\), proving the count.

We may therefore pass to a growing list of **different** W, each with all such same-rail returns of length \(o(D)\) uniformly. For instance use successive thresholds \(1/j\) along a subsequence with at least j remaining at threshold \(1/j\). Omit the one possible W containing the intervening Q portion. No remaining W meets Q.

## 4. The short-return components

In each remaining W choose an open connected bridge region V with just two outside U-neighbors x,y and short separate approaches from A to x and T to y, each of length \(o(D)\), missing V. This follows from the [two rail cores](../../astra63/geodesic_slots.md#components-where-neither-rail-has-a-long-return). Here are details to track the boundary.

For one rail mark its neighbors' contacts on that rail, and in W take all sites on paths between different such contacts with open part in W. The core includes the contacts themselves. If there is a single contact, the core is just that site. Otherwise the interior is connected, as paths in W between neighbors of different contacts may all be used. Any component left in W off this core has just one neighbor in it, including contact vertices. In fact any two different core sites have disjoint routes to distinct contacts within the core. No one vertex can separate both from all contacts, by the two ends of a defining path, so use Menger. An excursion through the omitted component between such sites would enlarge the core. Each core site has a path of length \(o(D)\) in its core to its rail. Hence the two cores are disjoint and nonadjacent by geodesicity.

Use a component of W off both cores joining them, found along a shortest connection between cores. By connectedness of each core interior, or the singleton case, this component has only one contact toward each core. These are x,y. They may be the actual rail sites in the singleton cases. Take that component as V. For different W the approaches and V with x,y are disjoint off the rails, and in a singleton case the rail contact is the corresponding tip of its original rung.

All but at most one of the different V contain at most \(B-2\) U-losses, since \(B\to\infty\) and their open sites are disjoint. On any such V the smaller connected test on \(V\cup\{x,y\}\) would retain every incidence at the open sites of V and at worst charge x and y additionally. It omits almost all of the inner rail. By minimality it has at most **one** true label. There are two cases.

**No label at V.** Use V with x,y and just the edges incident to V. The x,y minimum is at least \(\kappa D-o(D)\), since the short approaches join back to A and T. The maximum is at most P by extending with these approaches and Q to s,t. With at most \(B+2=o(D)\) low sites, (2) gives an actual interval of excess \(\Omega(D)\). If we have unboundedly many such W, choose two with approach feet \(o(D)\) apart on A and also on T by compactness after division by D. These two menus independently close using the approaches and the short rail segments. Equal feet simply use an empty segment. All paths used off the rails are private. This gives an interval of simple cycle lengths of positive excess, containing a power of two, impossible.

**One label r at V.** Keep all edges of V to r as well. If \(r\ne s\), use the menu from x to r, including y as an available site. It has maximum at most P, and minimum at least \(\kappa D-o(D)\). Indeed prepend the approach to x and the Q prefix from s, whose combined cost is at most \(d_*-\kappa D+o(D)\). The resulting proper path must cost at least \(d_*\). The path inside the test cannot hit the approach or this prefix again, since y is either off Q in the opposite core or on T. For \(r=s\) use the y,r menu with the suffix to t instead. These are genuine paths in the minimal open test, with \(B+3\) as a low-site allowance in (2). Each menu thus has an interval of excess \(\Omega(D)\).

Take two such W using the same rail and with feet at distance \(o(D)\). The two chosen intervals can be used together, linking by the approaches and the short intervening rail. Even if both routes use the other core's contact on the opposite rail, those two sites would be distinct singleton contacts by the disjoint rungs. At r close directly if the labels agree, and otherwise use one exterior path of length at most \(h=o(D)\). Thus we again get one simple cycle for every price of an interval of positive excess. At least one of the two cases has an unbounded list on a subsequence, proving (3).

## 5. Retaining the route while dropping the exceptional component

Take a fixed large integer \(q>100/\gamma\). On the inner rail of Q take \(q-1\) prefix-suffix splits about coordinates \(i d_*/q\), \(1\le i<q\), omitting intervals of radius \(d_*/(10q)\), rounding outward by at most two sites. Use (3) and Menger with \(\kappa=1/(10q)\), and let S be the union of the resulting separators. Thus \(|S|=O(1)\) even though the degrees need not be bounded. Every component of \(U-S\) has its Q sites in a span of at most \(2d_*/q\) for large D. Indeed a longer interval contains a whole omitted gap with endpoints on opposite protected rails. At most \(|S|+1\) components meet Q, by following the remaining runs of Q.

For each such component C, restoring its S neighbors gives a connected open test with no new losses except possibly these neighbors. This test omits inner rail sites since C's span is small. Unless C contains more than \(B-|S|\) of the U-losses, it can thus have incidences to **at most one** true label by minimality. There is at most one exceptional component E, since the losses are on distinct actual sites and \(B\to\infty\).

Keep S and all the Q-meeting components except E. Restore their actual label incidences and include s,t, possibly isolated. Call the result H. Each surviving open site off S still has its whole U star.
Only \(O(1)\) true labels occur, including at most one per site of S. There are \(o(D)\) low sites in H. Outside E, no Q sites have been dropped.

No component of H can contain two or more true labels. Otherwise choose a pair among its labels at minimum exterior distance. An exterior shortest route between them, of cost at most h, has no other label of this component inside. Every internal path in H between the pair has length at least D and at most \(O(P)\), by cutting it at its successive true labels. The intervening pieces are proper passages, and a simple route visits only a bounded number of labels. By (2) an interval of excess \(\Omega(D)\) closes with that **same** exterior route to give a dyadic, impossible. This argument allows internal routes using other labels, since these are off the chosen exterior route.

In particular E must occur. Let \(H_s,H_t\) be the distinct components containing s,t. On Q take the first occurrence v of \(H_t\), then the last occurrence u of \(H_s\) preceding it. The connecting segment has no other contact with these two components and has length
\[
                           w\le2d_*/q+2 .
\]
Indeed before the first missing Q site the entire prefix lies in \(H_s\), and after the last the suffix lies in \(H_t\). The missing Q sites lie in the indicated span of E. This use of a single segment permits repeated visits to other retained components before or after deletions.

Use (2) separately from s to u in \(H_s\) and from v to t in \(H_t\), including the trivial case. Every pair of choices joined by this fixed segment is a simple **proper** passage in the open test. There is no label in either retained component other than its own prescribed one. Each maximum is thus at most P. The two minima together are at least \(d_*-w\). Close the resulting paths using a fixed exterior s,t path. The resulting actual interval of simple cycle lengths has excess at least
\[
                        \gamma(d_*-w)-w-h-o(D)>0,
\]
a contradiction. This proves (1).

## 6. Applications at a cut and a price gap

For any connected open side Z of a weak separator with at least two used labels and this strict order test, it suffices to have a connected exterior joining its labels with small **diameter**. Formula (1) says that a bounded detour ratio forces a short crossing relative to that exterior diameter and the actual count of deficient vertices. No factor for the number of exits or their incidence multiplicities is needed. The metric in (1) neither supposes nor implies vertex expansion of Z.

In the [low predecessor application](free_label_crossing.md#4-a-low-predecessor-in-a-terminal-receiver), use \(a=o(b)\), \(b\to\infty\), \(e=o(b)\). The union F of the low paths supplies exterior connections of length at most a. Between two sites on possibly different witnessing paths, the approaches through the first terminal or through the last have combined costs summing to at most \(2a\). Take the cheaper walk and erase repetitions. Each component Z off F has \(D_Z\ge b-a\) and \(z_Z\le e\), with every proper passage extendible by the two-link argument. Consequently, uniformly over all these components,
\[
                 \boxed{\quad P_Z/D_Z\to\infty,\qquad
                            P_Z/b\to\infty .\quad}               \tag{4}
\]
In particular a large maximum elsewhere in the receiver cannot fund even one component of bounded ratio here. These statements hold also for a graph only 2-connected after terminal completion when an unused component exists. The completion forces two actual contacts for every omitted component. No completing edge is priced. The [finite middle test](gap_direction.md#1-finite-statement) forces an omitted site at \(b\ge3a+2\).

This is stronger at small exterior diameter than [the absolute additive loss at factor two](free_label_crossing.md), with heavier uniform dependencies. It does not exclude a proportional predecessor, or a very large maximum in **every** component, and it supplies no absolute vertex bound.
