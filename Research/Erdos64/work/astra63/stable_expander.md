# A stable modulus for paths in a vertex expander

All graphs below are finite, simple and undirected. Paths and cycles are simple, their prices in edges. Expansion \(\nu\) means that any vertex set of size at most half the order has at least \(\nu\) times its size in distinct outside neighbors.

This note and [the routing proof](prescribed_anchors.md) give an exact prescribed-length statement. It applies without any hypothesis about dyadics, minimum degree, a larger host or the order of a least counterexample. This is a written proof. It uses the standard block and SPQR decomposition, Menger's theorem, and the elementary estimates specified below. No numerical classification of graphs enters. The reservoirs and short weighted thetas come from [core routing](core_routing.md) and [one-use corrections](fresh_core_closure.md), with the credits there, including Ra Fangtang and Vivian. For background on using adjustable pieces to prescribe a length see also [Liu and Montgomery, §4](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf). We do not invoke an exact-length theorem at high minimum degree.

## Statement

Take a sufficiently large integer \(R\ge\lceil\log_2(2n)\rceil\) and an n-vertex graph J with
\[
                n\ge R^{1000},\qquad \nu(J)\ge R^{-2}.
\]
There is an induced subgraph E of J missing at most \(R^{325}\) sites, with expansion at least \(1/(2R^2)\). It has a central 3-connected skeleton T as described below. Call its vertices **anchors**. There is a positive integer \(H\le40R^2\) and a function \(\phi\) on the anchors, valued modulo H with \(2\phi=0\), such that:

1. Every path in E between distinct anchors x and y has price \(\phi(x)+\phi(y)\) modulo H.
2. For **any** two distinct anchors x and y, **every** integer in
   \[
                            [R^{40},\ n/R^{14}]                 \tag{1}
   \]
   having that residue is a price of an x,y path in E.
3. In item 2 we may also forbid a set D of at most \(R^{10}\) vertices of E off x,y, under the following test. In \(E-D\), even after deleting any one further vertex (possibly an endpoint), some surviving endpoint must be in the component of size larger than half of \(|E|\). Require this also without a further deletion. It suffices to know of **one** x,y path of length at least \(R^{16}\) in \(E-D\).

The same E, T, H and \(\phi\) work for all queries. One path is asserted per query, without disjointness across queries. In particular a compatible outside return closes exactly whenever the required inside length falls in (1). See [the consequences](outside_residues.md) for the meaning of compatible, an application to cycles and the restrictions for Erdős #64.

## Pruning

Here a graph of expansion \(\nu=\Omega(R^{-2})\) has diameter \(O(R^3)\) by growth of two balls beyond half order. We repeatedly use the following elementary pruning. Given an initial deletion of size b, repeatedly discard a set of size at most half of what remains with fewer than \((1-\epsilon)\nu\) times its size in remaining outside neighbors. For the union U of sets discarded after the initial deletion, as long as its size is at most half of the starting order,
\[
              \nu |U|\le b+(1-\epsilon)\nu|U|,
              \qquad |U|\le b/(\epsilon\nu).
\]
The next set S alone has original boundary at most \(b+|U|+(1-\epsilon)\nu |S|\). Thus \(|S|\le (b+|U|)/(\epsilon\nu)\). In particular the procedure cannot cross the half-order threshold when \(b/(\epsilon\nu)^2=o(\text{starting order})\) and \(0<\epsilon\nu\le1\). These conditions hold at every use below, also for the prunings used in the long extension. One may always take the lower bound as the working expansion parameter. Usually \(\epsilon=1/2\). In the selection of E and its immediate descendants we use \(\epsilon=1/R\).

## The physical graph and its skeleton

Here and in the routing proof we use a graph G of order \(n-o(n)\) and expansion at least \(1/(3R^2)\). We detail the structure, as lost incidences at very high-degree vertices need not be rare. See also [the expander deletion argument](expander_path_deletion.md#1-expansion-gives-a-real-skeleton).

In the block and cut-vertex tree use vertex weights counted once, allocating cut vertices to their own nodes. Take a weighted centroid. A cut vertex cannot be the centroid. Each branch would have order at most half and therefore at most \(3R^2\) by its one-site boundary. A union of branches just reaching a quarter would violate the same expansion bound. At the block centroid all hanging components at any one site together have order at most \(3R^2\), by the same union argument. In detail, each separately has at most that order, and a first union exceeding it would have order at most \(6R^2\). Thus the block is large and 2-connected.

Use the reduced SPQR tree of that block, with the mass at each site including its hanging components, allocated once to a bag containing the site. At a weighted centroid, an expansion off the bag has interior with all its hanging components of order at most half. Only the two poles are exits in G, so the order of that interior is at most \(6R^2\). Here we use the usual tree properties: occurrences of a vertex form a connected subtree, the two sides at a tree edge meet only in the poles of the corresponding virtual edge, and substituting the expansions recovers the block. A parallel centroid cannot account for the whole order, since a union of its small interiors just reaching a quarter has boundary at most two. At a polygon centroid the cyclic list of masses at its vertices and in the expansion interiors has items of size at most \(6R^2+1\). Take a consecutive segment of mass between a quarter and half, starting after an omitted vertex and ending before another omitted vertex. Its boundary is at most two. A single edge cannot be central either.

Consequently the centroid skeleton T is simple and 3-connected. Each link is represented in the block by a single edge or a two-terminal expansion, 2-connected upon adding its pole edge. For separation arguments include the hanging components at all interior vertices of the expansion. Call the result the slot. Its two anchors are its poles. There are at most \(20R^2\) sites per slot, including poles, and per anchor with its own hanging components. Distinct slots meet only at common poles. Every simple path in G between anchors is a lift of a simple T path, using one passage between the poles of each visited link. A hanging component cannot contribute a detour back to its sole joint. Conversely any such choice along the skeleton is physically simple. In particular
\[
          |G|\le20R^2\big(|T|+|T|^2\big),\qquad |T|>R^{490}.
\]
The skeleton also has expansion \(\Omega(R^{-2})\). For a set S of at most half its anchors with outside neighbor set Y, enlarge S by all its hanging components and the interiors of all incident slots. This has boundary in Y. If it exceeds half of G, the complement after also removing Y has boundary in Y and has at least \(|T|-|S|-|Y|\ge |S|-|Y|\) sites. Either inequality suffices.

## The integer and its behavior under restriction

For each link e let \(P_e\) be its nonempty set of pole prices and choose a representative \(w_e\). Define \(H(G,T)\) as the positive gcd of

* \(2w_e\) for every link,
* all \(s-w_e\) with \(s\in P_e\),
* sums of representative prices around simple cycles of T.

This integer is at most \(40R^2\). Equivalently, an integer h divides it exactly when the anchors admit labels modulo h satisfying
\[
               2\phi=0,\qquad s=\phi(u)+\phi(v)
               \quad(s\in P_{uv}).                              \tag{2}
\]
Indeed choose a spanning tree, put zero at the root and sum the representatives down it. Each sum has order dividing two, so signs are immaterial. The fundamental cycles give the rule off the tree, and the differences give it on every passage. Conversely (2) kills all three lists. This proves independence of the representatives. Telescoping in the order-two subgroup gives the same rule on every physical path between anchors. In (2) and throughout, congruences on different paths do not assume the paths are disjoint.

Now let \(G'\subseteq G\) have another such large central skeleton \(T'\). **All its anchors belong to T.** Otherwise one lies inside a slot or a component at an anchor of T. There are at most two boundary sites, and some other new anchor is outside this whole side and its boundary by the order bound. The two new anchors have three internally disjoint paths in \(G'\), by 3-connectivity of \(T'\) and the private slot interiors. This contradicts that separation. Thus (2) on T restricts to (2) on \(T'\), by applying it to the actual paths in \(G'\). It follows that
\[
                           H(G,T)\mid H(G',T').                 \tag{3}
\]

Start at J with working expansion \(R^{-2}\). A trial deletes at most \(R^{320}\) sites, prunes with \(\epsilon=1/R\), and takes a central skeleton as above. If **any** trial strictly increases the integer, make that move, reducing the working expansion by the factor \(1-1/R\). Otherwise stop. By (3) every increase at least doubles the integer. During the first \(1+\lceil\log_2(40R^2)\rceil\) trials the working expansion remains above \(1/(2R^2)\), with \(O(R^{323})\) deletions including pruning per trial. Thus the integer bound stays valid, and we must stop with total loss at most \(R^{325}\). At this stopping graph E every such trial has the same integer H. This assertion is for **one more** deletion and pruning from E. Later searches will always take the union of the current exclusions and start again from E.

Finally in E with no extra exclusions the reachability test in item 3 holds for any two anchors. After deleting one site all surviving anchors stay connected by the skeleton, since a lost interior site disables at most one link. This many connected sites cannot be in a component of size at most half, by expansion. More generally after any \(R^{10}+1\) or fewer deletions every component of size at most half of \(|E|\) has at most \(2R^2(R^{10}+1)\) vertices. A given path of length \(R^{16}\) or more in \(E-D\) leaves a piece containing a surviving endpoint of at least half its original order rounded down after one further deletion. This proves the sufficient test.

[Continue with short disjoint choices and the construction of a path.](prescribed_anchors.md)
