# The short completion of a prescribed family of long paths

The [full-edge formula](full_partition.md) gives a parity on every actual cubic minimum. Here is a finite reduction of that count to long paths with **two simultaneous restrictions on the remainder**. One restriction gives private routes from their exposed ends, and the other detects cancellations even when such routes exist. The argument needs no asymptotic extraction.

## Three exact evaluations of the short part

Let W be a finite simple graph of maximum degree three. Ignore isolated vertices. Mark **all** degree-two sites as roots R. Let S(W) be the parity of partitions of all its edges into simple paths of lengths one, two or three, subject to exactly one endpoint at each site of odd degree and none at the roots. This is an uncolored count. At degree two we require a through use, even though two different colors could otherwise have ended there.

The following give S(W).

1. Count matchings M such that \(F=W-M\) is a forest with at most one root per tree and each rootless tree has even order.
2. At a primitive cube root \(\omega\) over the binary field, sum the [two-color port responses](port_response.md) of W at \(t=\omega\) over disjoint \(A,B\subseteq R\), with multipliers \(\omega^{|A|+2|B|}\).
3. Count vertex-disjoint families of simple cycles and simple paths in W. The cycles have lengths prime to three. The paths pair a subset of R, using distinct ends, and have lengths **not** congruent to one modulo three. A path may pass through another unused root. The empty family is included. No spanning condition is imposed in this third count.

The identity is of parities, including for disconnected W. The second sum is binary by the third interpretation.

### The forest proof

A length-three path has a unique middle edge. Those edges form a matching M because two different internal visits would need degree at least four. Direct every other edge from the endpoint of its path toward the interior, using both directions on each singleton. Thus each odd site sends once and each root sends zero times.

In an F component with v sites, e edges and b roots the number of singletons is \(v-b-e\). The component can only be a tree with at most one root or a unicyclic component with none. The latter has two orientations, reversing its directed cycle, and cancels. A tree with one root must be directed toward it. In a rootless tree choose the unique bidirectional edge and direct all other edges toward it. The number of choices is \(v-1\).

These conditions are sufficient. At a matched site there is exactly one incoming singly directed edge. At an unmatched site of degree two or three there are two, giving a turn of length two. At a leaf there are none. The tips at a middle edge cannot coincide, since this would require one site to send twice. Nor can a tip be its opposite matched vertex by simplicity of W. This proves the first evaluation.

### The boundary and route proofs

Use commuting letters \(X_i,Y_i\) with squares one and the proof of [the matching interpretation](port_response.md#a-matching-interpretation). Apply the identity-coefficient functional at ordinary sites. At each root assign values \(1,t,1+t,0\) respectively to \(1,X_i,Y_i,X_iY_i\). On the whole product
\[
              \prod_{ij\in E(W)}(1+tX_iX_j+(1+t)Y_iY_j)
\]
this gives exactly the second evaluation. Put \(P_i=tX_i+(1+t)Y_i,\ L_i=X_i+Y_i\). At a root each of \(1,P_i,L_i,P_iL_i\) evaluates to one. At an ordinary site the two single letters evaluate to zero, the other two to one. As \(t=\omega\), \(t(1+t)=1\) and the edge factor is \(1+P_iP_j+L_iL_j\).

The last terms can be selected only on a matching M. On the remaining edges the sum vanishes if there is a cycle, by toggling it. On a forest F the boundary of an edge subset can be prescribed exactly up to the even-total condition on each tree, with one solution for each feasible boundary. In this calculation its boundary must be the matched sites away from the roots and is free at the roots. A tree with at least two roots therefore cancels. A tree with one root contributes one. On a rootless tree the matched-site parity equals its order parity, since every original site is odd in W and the sum of its F degrees is even. This proves the second evaluation.

On expanding into the original colors, every component of the selected union is a monochromatic cycle or a monochromatic path. Ordinary sites have zero or two incidences, and an allowed nonzero boundary at a bivalent root uses one incidence. A cycle of length d sums to \(t^d+(1+t)^d=[3\nmid d]\). A path of length d gets the extra root factors and sums to \(t^{d+2}+(1+t)^{d+2}=[3\nmid d+2]\). This proves the third evaluation, with actual avoidance between different routes.

## Application in a cubic graph

Call a path long if its length is in
\[
                         6,7,14,15,30,31,\ldots .
\]
Use a family of such paths with disjoint edges, with each vertex used as an endpoint at most once. There is no requirement that it avoid internal visits of another path. Let L be its edge union and \(W=G-L\). For any actual cubic G, its full partition parity is
\[
                              \sum_{\mathcal L} S(G-L),           \tag{1}
\]
where \(\mathcal L\) denotes the actual family, not just the edge set. Indeed a long endpoint is now at degree two or zero and must not be used as a further endpoint. Each other site has odd degree in W and must be an endpoint once. This is exactly the short completion. A subcubic graph with some original bivalents would require a separate endpoint test there.

In a cubic graph the empty long family has S equal to zero, either by the earlier cycle reversal or by the matching bound, since the cycle rank exceeds half the order in any component. In a graph without dyadics there is therefore an odd number of **nonempty** long families for which S is one. Fix such a family.

### Private routes and the effects of sparse cuts

Call a long endpoint **exposed** if it does not occur internally on another long path. These are the roots R. The leaves of W are exactly the long internal sites not used as a further endpoint. In a matching from the first evaluation every tree containing a root contains at least one leaf of W. Indeed no root is isolated after deleting a matching edge, and every nonroot of original degree three retains degree at least two. Different roots lie in different trees. Thus there are simultaneously vertex-disjoint routes from all exposed ends to different long internal sites. Each route can be taken with strict interior outside every long path, by stopping at its first leaf. The leaf may belong to the same long path as the starting point. Each rootless nontrivial tree has at least two leaves of W. An isolated site in F of W degree one cannot occur since its tree would have odd order and no root.

For any nonempty vertex set Y of the nonisolated W, put \(b=|R\cap Y|\), let x be the number of W leaves in Y, and let g count crossing W edges. Then
\[
   b\le x+g,\qquad
   |E(W[Y])|\le |Y|-\max(1,b)+\lfloor(|Y|-x)/2\rfloor .         \tag{2}
\]
The first follows from the private routes. For the second, no W leaf can be matched as observed above, and \(F[Y]\) is a forest in which the b roots are in different components. If Y contains isolates in W one may first discard them when applying the claim.

There is also a cancellation test on **every** connected subgraph K of W. If all two-color responses of K vanish, so does S(W). Indeed partition the edges in the product into those of K and the rest. The factor on K would be the zero element of the letter algebra by [the port bound](port_response.md#arbitrary-boundary-conditions). Hence for the selected family
\[
                       2|E(K)|\le3|V(K)|-3 .                   \tag{3}
\]
In particular, for every physical shore Y in G,
\[
         |\partial_G Y|+2|L\cap E(G[Y])|\ \ge\
                                      3c(W[Y]),                 \tag{4}
\]
where \(\partial_G Y\) here counts edges crossing Y and \(c\) includes isolated sites. This follows by applying (3) to the components separately and using cubic degrees in G. Consequently a long family with S equal to one must meet internally **every** whole shore with two outgoing edges.

The equality case also has physical content. Let Y have just three outgoing edges and suppose no long edge is used internally there. Assume \(G[Y]\) has three distinct bivalent contacts, all other sites cubic. It is connected by (4). Then \(G[Y]\) has an **odd number of Hamiltonian cycles** and at most one contact sends an edge of L out of Y.

For the first claim apply the [three-port response](port_response.md#consequences-for-actual-ports). Its disjoint boundary states all vanish unless that parity is odd. In this use the only external possibilities are single edges at the three contacts, so no other state matters. For the second claim, if two of the contacts have lost their exterior edges to L they have W degree two. Thus M inside Y would need \(F[Y]\) to have at least two components. But \(|E(W[Y])|=(3|Y|-3)/2\) and at most \(\lfloor |Y|/2\rfloor\) edges can be matched, leaving \(|Y|-1\) or more in \(F[Y]\). This is impossible. The two claims require neither a new marker nor rerouting in an unpriced exterior.

These conditions apply simultaneously to the same chosen long family. They neither force two of its long paths to meet nor ensure a compatible joining price equal to a particular power. The remaining task is to rule out odd total in (1) under all the physical dyadic exclusions.

## Checks

See [the checker](check_short_completion.py) and [receipt](check_short_completion.txt). The computations compare partition counts, matching choices and disjoint pack counts, use an actual nonzero cubic example with dyadics, and check the restrictions on every shore and every retained family there. They test finite identities rather than a minimum-order search.
