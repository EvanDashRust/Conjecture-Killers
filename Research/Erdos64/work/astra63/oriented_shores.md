# Private unit switches with a specified outside incidence

29 December 2026 UTC. Written consequence of [embedded loss and its minimal shores](embedded_loss.md), [one-spare unit variation](spare_unit.md) and the physical order test. It complements [Vivian 446](https://github.com/EvanDashRust/Conjecture-Killers/blob/37d5cdf5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-446.md) by keeping track of actual contacts. The stronger order comparison here applies even to the pieces we construct afresh. This is separate from the [previous bounded physical witness theorem](physical_three.md).

## Statement

Let X be finite simple dyadic-free of order \(n\le N\) for the [one-defect minimum](terminal_comparison.md). It can have cutvertices and be disconnected. Let Z contain all vertices of degree below three and any additional forbidden sites. There are absolute \(A,K\) for which we can pack t vertex-disjoint induced 2-connected graphs J in \(X-Z\), with
\[
                        n\le A(1+|Z|+t),                       \tag{1}
\]
satisfying all the following conditions.

* Each J has order and total **X-degree** at most K. It has a specified vertex y of degree two in J with a neighbor outside it. All other incidences from J to the exterior, apart from those at y, are precisely two edges \(ux,vx\), with distinct ends u and v in \(J-y\), to the **same actual vertex** x outside J. The sites x,y are not adjacent. Every vertex of J has degree at least three in X.
* At least one of u,v is bivalent in J. Thus J has either two or three bivalents, all in \(\{u,v,y\}\). For **every pair** of bivalents it offers a unit change on genuine simple paths. For a pair consisting of y and a bivalent u, the two direct exits go to distinct actual neighbors, namely x and any exterior neighbor of y.
* For this latter pair the length menu contains a number \(P-1\) with P a power of two, allowing two. Hence the arm from x to y starting with **that specified edge** \(xu\) has both a power option and a unit change. These options need not coincide.

Moreover we may require all the x sites and one chosen exterior neighbor w of each y to be outside **all** the selected J's, with disjoint sets of x and w sites. The arms from x to w via u and y are then private except for possible repetitions within the x list and within the w list. Neither list is asserted to have linear distinct cardinality. The x or w sites may belong to Z.

## Orient the minimal shores

Enlarge Z to have at least four sites, ignoring bounded n. Let V range over inclusion-minimal nonempty subsets of \(X-Z\) having at most two outside neighbors in X. By [the shore argument](embedded_loss.md#a-finite-localization-of-the-missing-case) these are disjoint, each has two outside neighbors, neither in any other open shore. Both have exactly two incidences into V and they are nonadjacent. The induced graph P on V and its two contacts has both contacts bivalent, all other vertices full, and is simple 3-connected upon adjoining the contact edge. Its order is bounded by an absolute \(K_0\). If there are m shores then
\[
                        n\le C(1+|Z|+m)
\]
for an absolute C. These are actual vertex cuts, without an upper degree bound on the contacts.

Represent each shore by an edge on its two contacts. If this multigraph has a circuit (including a parallel pair), the union of just its represented P's is a subgraph of minimum degree at least three. The interiors are private and at each shared pole there are four distinct incidences. This is impossible below N. In the possible equality case, such a union uses **every** site of X. No further shore can exist since its nonempty interior misses the entire union. Thus the contact graph is a forest or a single circuit with possible isolated vertices. Orient each tree away from a root or orient the circuit consistently. Each contact is the head y of at most one edge. Write x for its tail.

Delete the tail x from its represented P. The graph left is \(J=X[V\cup\{y\}]\). It is 2-connected because it is obtained by deleting one vertex from the **completed** 3-connected graph, and that deletion removes the added edge. The J's are vertex-disjoint. Only y and the two original V-neighbors u,v of x can be low, and their degrees are at least two. If both u,v were full, J would contradict N. The unit assertion now follows from [one spare](spare_unit.md). If u and y are adjacent, take \(P_0=2\) for the power claim. Otherwise insert the absent edge \(uy\) in J. Only the third possible bivalent is left, and the order is strictly less than N. A forced dyadic uses the new edge. Its removal gives the claimed \(P_0-1\) passage, allowing the same power \(P_0\) starting at x via u. This use of the inserted edge is a separate comparison for each choice of u.

## Preserve the outside contacts

We may suppose \(1+|Z|\le n/(8C)\), enlarging A in the other case and using the original Z when applying (1). There are then at least \(n/(2C)\) shores even after discarding those with y in Z. Since the y sites are distinct, remove also heads of degree greater than \(32C\). The sum of degrees in X is at most \(6n\) by deleting one site and using 2-degeneracy below N. Hence a linear bank remains. All other sites of J have total X-degree bounded in terms of \(K_0\), since their only possible endpoint outside J is x.

Choose one available exterior neighbor w at each remaining y. We have \(w\ne x\). Color all vertices independently with three colors and retain the triples \(x,y,w\) having the three colors in this order. Keep a choice retaining at least \(1/27\) of the bank. No retained x or w is the head of a retained edge. No x belongs to any open shore. A retained w cannot be inside the open shore of another retained edge either, since y would then be a contact of that edge, hence its head or tail. This contradicts head uniqueness or the coloring. All possible collisions are therefore as asserted. This proves (1) after adjusting A for the initial padding.

## Three independently valid shifts at the outside tips

For each selected x,w the **whole** x–w channel has prices
\[
                             D_0+1,\quad D_1,\quad D_2-1
\]
with \(D_i\) powers of two, allowing \(D_0=2\). The first comes from the power at y already proved. For the second insert \(xy\) in P. For the third insert a fresh two-edge path from x to y. In either case we have a simple graph with at most one bivalent, strictly smaller than N since P omits at least two of the four initially marked sites. A forced dyadic uses the inserted path. Replace it by leaving y along the real edge \(yw\) in the open-channel test. The last two tests can change the entrance at x. In particular one cannot demand every shift on a fixed entrance or claim all three powers are equal.

[Further spacing](oriented_spacing.md) sharpens the first test to a power of at least four when the entrance is unrestricted, and uses it with the other two tests. The middle choice is bounded by \(K+2\), so one price occurs on a linear subfamily whenever the bank is linear. The choices are private off their two sets of endpoints. A physical circuit in the corresponding simple projection lifts at that common multiplier. Parallel pairs there already give a dyadic. No residual minimum degree on this projection is asserted.

## A restriction on repeated outside sites

Use the colored arm family as a bipartite multigraph on the actual x and w sites, one edge per retained arm. For every subfamily with \(m'\) edges and sets of tails and other ends of sizes \(h_x,h_w\),
\[
                              m'\le h_x+2h_w+1.                 \tag{2}
\]
Indeed peel vertices of degree at most one on the x side and at most two on the w side. Any residual edges give an actual full graph by restoring \(P=J+x\) and its one chosen edge \(yw\) per arm. Every remaining x has at least four incidences, every remaining w at least three, and all the J sites are full. Here the coloring and the exclusion of **both kinds** of outside sites from all J's justify these degrees. If \(n=N\), delete one selected edge before peeling, leaving its whole private J outside the comparison. This proves (2). Similarly a parallel pair is impossible below N, since just two arms leave one bivalent w. At equality a pair would need to use all of X.

In particular there is a linear subfamily with one outside list injective, and for a bank with a sublinear maximum matching there is a choice of one designated outside end per arm from a common \(o(n)\)-site set, with opposite ends injective after constant-factor thinning. Indeed endpoints of a maximum matching cover all edges. The double hits cost \(o(n)\) by (2). Choose the larger orientation among single hits and use (2) once more. In the latter conclusion the designated small set can occur on either side. Only x has the guaranteed power at distance measured from y.

## The qualifying core

If X is an induced inclusion-minimal qualifying W of [Vivian 259](https://github.com/EvanDashRust/Conjecture-Killers/blob/e7e1c37b2148ca10e5896acec9bce9e3c7d84e0c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-259.md), then its deficient set has size \(o(n)\) as n grows. Every P here has deficit exactly two and is proper by the original four marks, so also \(|P|/(100\log_2(2|P|))<2\). The two exits from J are genuine and have distinct neighbors. Obtaining two disjoint simultaneous links avoiding every previously occupied vertex does not follow merely from (2).

At the order comparison used here a large qualifying-core exclusion is already available by [the arbitrary-degree transfer](truncated_transfer.md) and [explicit cutoff](explicit_core_cutoff.md). In their small-witness alternative the comparison is through order 2811, automatic for \(n>2811,\ n\le N\). This observation is about the written proof with its own dependencies and does not extend the Lean scope of the cubic argument. The obstruction from **small** cores remains.
