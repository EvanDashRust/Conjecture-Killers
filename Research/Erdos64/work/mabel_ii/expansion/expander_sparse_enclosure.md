# One sparse connected exterior for all the remaining physical components

2 January 2027 UTC. A bound on the ambient diameter of a level part alone does not provide an outside path between the contacts of a component. Such a path might go straight through the component. Here we install the short paths and the [integral separators](expander_integral_routes.md) in one connected subgraph before taking the components. This gives an exterior that is entirely available to each open region. The labels and paths can be shared arbitrarily often between separate regions.

## 1. Statement

Take X simple, 2-connected, dyadic-free of order \(n\le 2N\) with z sites of degree below three. Use the strict numerical test below N, the fixed \(2<Q<3\) and the hypotheses of [the integral separators](expander_integral_routes.md#1-statement), with global logarithms. In the size bound use also the [uniform path estimate](radial_uniform_all.md#1-statement-and-order-convention) at fixed \(0<\delta\le 1/4\). Set
\[
              p=1/(1-\delta)>1,\qquad L=\lceil\log_2(2n)\rceil .
\]
Take any set Y of b prescribed vertices, possibly empty. For any fixed \(0<\epsilon<1\), some \(C_\epsilon,A\) give the following at every integer D with
\[
                  D\ge C_\epsilon(1+z+n^{1/Q})L^A .
\]
There is a connected induced subgraph S containing Y, with
\[
 \boxed{\displaystyle
       |S|\ll (1+z+b)D+n D^{1-p},\qquad
        d_S(c,d)\le(1+\epsilon)d_X(c,d)+O(D)
                                  \quad(c,d\in S).}             \tag{1}
\]
Every component U of \(X-V(S)\), with **all** its actual exterior labels \(M=N_X(U)\setminus U\), satisfies
\[
 \boxed{\displaystyle
      \operatorname{diam}_X(U\cup M)\ll D,\qquad
      \max_{c,d\in M}d_S(c,d)\ll D .}                           \tag{2}
\]
In particular every pair of its different labels has one true external connection of price \(O(D)\) independent of the entire proper price set in U. We can require \(|S|\ge2\), so \(|M|\ge2\) by 2-connectivity when there is a remaining component. Both terms of (2) are important: the first does **not** bound distances inside U. The second supplies an actual path for making cycles. The same exterior S also works after deleting any other collection of remaining components in full.

All constants are uniform at the fixed inputs. For \(z=O(1)\) and \(bD=o(n)\), taking \(D=\lceil n^a\rceil\) at any fixed \(1/Q<a<1\) makes \(|S|=o(n)\). For instance for arbitrarily small fixed \(\sigma>0\) we can take \(a=1/3+\sigma\) under [the difference-count assumptions](price_difference_seed.md#3-iteration-consequence). Every vertex outside S keeps its whole X star in its component together with S.

## 2. Sampling the actual level tree

Fix an arbitrary root o. At height i take one node for the level-i sites of each component of \(X[f\ge i]\), where f is X-distance from o. Join each node to its unique parent by component inclusion. The resulting tree T is the [tree of parts](radial_thin.md#4-layers-and-arbitrary-connected-pieces). Map a real site x to its node \(\pi(x)\). This is nonexpanding on every edge. A geodesic from o to x projects to the root path ending at \(\pi(x)\). Let W be the greatest **ambient** diameter of a node. Then
\[
              d_T(\pi(x),\pi(y))\le d_X(x,y)
                           \le d_T(\pi(x),\pi(y))+W .            \tag{3}
\]
For the second inequality ascend to the common ancestor on two physical geodesics and use the width of that node.

Use the [width estimate](radial_thin_packing.md#5-width-over-many-levels-and-many-roots), choosing A and \(C_\epsilon\) large enough for \(W\le\epsilon D\). For \(r=\max(r_0,\lceil n^{1/Q}\rceil)\) with the fixed minimum allowed \(r_0\), the same choice ensures that on **every** prescribed geodesic from o the conclusion of [the integral route proof](expander_integral_routes.md#1-statement) has no bad interval of length \(\ge D/3\). Indeed both \(C_0 r L\) and the bound in (2) there are smaller than \(D/3\) by increasing A and then the coefficient. These are separate universal applications, with no need to sum their failures. We may also assume \(D\ge100r\) when \(D\le n\).

Keep the root node of T. At depths \(jD\) for positive integers j also keep every node v with some descendant at depth \((j+1)D\). These kept nodes form a tree by joining each nonroot node to its ancestor exactly D levels above it, which is kept as well. Every projected site has a kept ancestor within \(2D\) levels: if the first lower multiple rounded down is not kept, go up another D steps unless already at the root.

Write t for the number of nonroot kept nodes. For each select a downward path of D vertices in X, at levels \(jD,\ldots,(j+1)D-1\), by taking the corresponding portion of one physical geodesic from o to a witnessing descendant. These paths are pairwise disjoint. At equal j they belong to different high components, and different j use disjoint levels. Thus
\[
     tD\ll n \left(\frac{1+z+t}{n}\right)^\delta,\qquad
                        t\ll 1+z+nD^{-p}.                       \tag{4}
\]
Here \(1/N\le 2/n\) in the uniform path estimate, and if \(t<1+z\) the last bound is immediate. The disjoint downward paths count the kept nodes only. The paths used to build S now run **upward** and may overlap.

## 3. The installed pieces

For each kept node v choose one representative \(x_v\) in that level part, with root representative o. At depth \(m=jD>0\), write u for its kept parent. Take the last D steps of an o-geodesic P ending at \(x_v\). The first site of those steps lies in node u. Join it by a shortest physical path of length at most W to \(x_u\). This puts the two representatives at distance at most \(D+W\) in the graph being built. No path within a single part is required.

Use the support of [the integral proof](expander_integral_routes.md#1-statement) on this **whole** P, with the above r. For the interval
\[
          [a,b]=[m-D+\lceil D/4\rceil,\ m-\lceil D/4\rceil]
\]
include all supporting paths of its r-windows meeting the interval. These windows lie wholly in the last D steps by \(r\le D/100\) and the margins, and there is no final incomplete window there. The selected subgraph therefore contains the whole separating set in \(a<g<b\), where the branch projection for this P is
\[
           g(x)=\text{depth of the common ancestor of }\pi(x)
                        \text{ and v farthest from the root}.
\]
Indeed the branch projection is the greatest level where the two high components agree. Every open supporting path lies strictly inside the g-levels of its own window, by the geodesic argument. The separating set has total installed cost \(O(D)\), and every site installed at this step has a path in the installed subgraph to \(x_v\) of length \(O(D)\).

For each prescribed site of Y choose a kept ancestor within \(2D\) levels, use a corresponding shortest ascent, and join its end to that ancestor's representative by a physical path of length at most W. Include a neighbor of o if necessary to have at least two sites. The graph is connected. Induce S on the sites used. Formula (4) proves the order bound of (1).

Every site c of S can be assigned a kept node v at intrinsic distance \(O(D)\) from its representative. For two assigned nodes v,w, the distance between them in the kept tree is at most
\[
                       d_T(v,w)/D+2 .
\]
The deepest common kept ancestor may lose fewer than D levels from their true common ancestor. By the assignment and the first inequality of (3), \(d_T(v,w)\le d_X(c,d)+O(D)\) for the respective sites c,d. Each kept edge costs at most \((1+\epsilon)D\) intrinsically. Joining along the kept tree proves the distance bound in (1).

## 4. No remaining component can traverse a long tree segment

Take any two sites x,y of U. If the distance in T between their projections exceeded \(8D\), one side from the common ancestor down to an end would have length greater than \(4D\). Say that end is \(\pi(y)\). On the side take a node v at a multiple of D at least D steps below the common ancestor and at least D steps above \(\pi(y)\). It is kept by the descendant rule. Its projection g in §3 has \(g(y)=m\) and \(g(x)\le m-D\). A path in U joins these levels without meeting the installed separator. This contradicts §3, with **no restriction** on the length or ordering of that path.

Thus \(\operatorname{diam}_T\pi(U)\le 8D\). By (3) its ambient diameter is at most \(8D+W\), and the contacts add at most two steps. Applying (1) to those contacts proves (2). No shortening inside X through U was used to assert an exterior path after deletion.

In particular if \(c,d\) are different labels of U, fix an S path of cost h between them at the bound of (2). Every proper path from c to d with nonempty open portion in U has price outside \(\{2^j-h:j\ge2\}\). A whole integer interval \([l,u]\) of its prices has \(u-2l<h\). Each claim uses one true cycle whose two portions have only their designated ends in common.

## 5. Preserve the paths while enforcing 2-connectivity

There is an induced 2-connected enlargement A of S with
\[
                         |A|\ll n^{1-\delta}(1+z+|S|)^\delta .  \tag{5}
\]
One can require
\[
 d_A(x,y)\le(1+\epsilon)d_X(x,y)+O(D)\quad(x,y\in A),
 \qquad \max_{x\in A}d_A(x,S)\ll D.                              \tag{6}
\]
The same (6), at only a constant factor in extra order, can be imposed on **any** given induced 2-connected enlargement of S. The constants do not grow with the number of applications. Every remaining component with its current contacts still satisfies (2), using A in place of S and the same O(D) scale.

First take a cycle through two sites of S, then at most one ear for each still missing site of S. Two paths from that site to different sites in the current graph, stopped at first hits there, give the ear by 2-connectivity. The cycle opened at one edge and the open parts of added ears are disjoint paths in X, so their total order satisfies (5) by the uniform path estimate. Induce on their sites and call the result H. This step can be omitted if H is already given.

Every X site has X-distance \(O(D)\) to S by (2), since every open component has a label. When \(|H|\le D\) the intrinsic distance bound to S is immediate. Otherwise take an inclusion-maximal list of H sites mutually at H-distance greater than D. There are \(O(|H|/D)\) sites on the list, since their disjoint H balls of radius \(\lfloor D/2\rfloor\) each contain at least \(\lfloor D/2\rfloor+1\) sites. From each selected site add a shortest X path to S. This costs \(O(|H|)\) in all. Each nontrivial such path starts and ends in H at different sites. Splitting at consecutive H visits gives ordinary ears, so the union remains 2-connected even when the added paths overlap one another. Indeed after deleting one vertex every surviving portion of each ear still reaches the surviving connected H. Induce on this union to get A.

Every site of H is within D of a selected one in H. Each added path has length \(O(D)\). Thus all A sites lie within intrinsic A-distance \(O(D)\) of S. The triangle inequality and (1) now give (6). A remaining component lies in one original U, so its contacts are at X-distance at most one from U. This proves both bounds in (2) for the new contacts, using (6) for the second. In particular, one can demand any further list of sites in forming H and pay (5) with its cardinality added to \(|S|\). The metric estimates are always taken back to the **original** S, which prevents repeated accumulation of a multiplicative coefficient.

## 6. All fixed powers and a 2-connected graph at the original size

At the additional inputs of [the multi-scale restart](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), the upper bound \(Q<3\) in §§1–5 can be replaced by **any fixed \(Q>2\)**, with all constants allowed to depend on Q. Here are the checks for that use.

* In [the compact path supports](expander_binary_intervals.md) use the packet construction of the multi-scale price count at its fixed exponent below one. The packet size, buffers and price constants are fixed. With \(\alpha<1\) the term \(\ln m\) in the two-point schedule is absorbed as before by \(m^{1-\alpha}\). No number of metric amplification steps grows with n.
* For the required [width profile](radial_thin_packing.md#2-one-type-of-failure-is-entirely-local) at parameter R, put the ball cutoff there at \(R^Q\) in place of \(R^3\). Its large-ball count is at most \(n/R^Q\). The bisection needs at most \(Q\log_2 R+1\) levels, so decrease the fixed coefficient in the activation length by a fixed factor depending on Q. The common support calculation needs only (3) of the compact proof at the same Q, regardless of the exponent in the ball cutoff. Global logs suffice everywhere here.
* All covering, detour and tree assertions now use the same input at a fixed finite Q. In particular there is no uniformity claim as \(Q\to\infty\).

Suppose henceforth that \(z\le1\). Use also the input of [the all-scale cyclic covers](expander_all_scale_returns.md#2-genuine-covers-including-after-adding-marks). At every D in §1 up to \(n^{1/p}\), the set S there can be chosen **induced and 2-connected** at the original cost
\[
                    \boxed{|S|\ll (1+b)D+n D^{1-p}.}            \tag{7}
\]
Moreover we have a list of \(O(n/D^p)\) edges inside S. Every edge in X outside this list has a simple cycle of price at most D containing it and one edge of the list. In particular, through **every** edge meeting a remaining component U there is a proper passage of price at most D between two distinct actual contacts of U. Every such passage can be closed between its own terminals inside S with price \(O(D)\) by (2), even when the initial covering cycle for it took a different exterior route.

To see this, start with the 2-connected connected cover C of [the all-scale construction](expander_all_scale_returns.md#2-genuine-covers-including-after-adding-marks) at D. It has order \(O(nD^{1-p})\). If D is not dyadic, round down for that construction only. Construct separately the connected graph of §§2–3 here. Before taking its induced closure it is the union of \(O(1+b+n/D^p)\) simple paths, each of length \(O(D)\). For the sampled geodesic edges this count really is a bounded number **per selected node**, by aligning the bounded lists on the windows and using the original geodesic elsewhere between the fixed ends. Include an extra single site when appropriate.

For each end of each path, if not already in C, add one proper C-return through that site at price at most D by using the cover on one incident edge. Add them all. Their union with C is 2-connected by the ordinary ear property, even with common interiors, and has order within (7). The indicated paths of §§2–3 now have both ends present. Split at consecutive visits and add them as ears too. The result is 2-connected and still satisfies (7). Apply the constant-factor augmentation of §5 to this H and the original connected graph of §3 to restore (1) and (2). This proves the claim.

## 7. One nested system, with the same power

Put \(b=0\) and use the assumptions of §6. A single family of induced 2-connected graphs \(S_D\), increasing as the price D decreases, satisfies (1), (2) and (7) **simultaneously** over all integers D in the stated range, with the physical passage bound D and the same uniform constants. To see this first use a geometric grid with a fixed large integer ratio B. For this construction decrease the first scale by a factor B if necessary, increasing the constant of the final threshold instead. Process grid points from largest to smallest.

At scale D add the preceding graph to H of §6 before the final augmentation. Ensure the two 2-connected graphs share at least two vertices by prescribing two of the preceding graph's vertices as Y at this step. Their union is then 2-connected. The augmentation gives the recurrence
\[
                   |S_D|\le C_4 n D^{1-p}+C_5 |S_{BD}|
\]
with absolute constants at the fixed inputs and no prior term at the initial point. Indeed D itself is at most \(nD^{1-p}\) here. Choose B so large that \(C_5B^{1-p}\le1/2\), which pays the whole recurrence by a convergent geometric sum. The metric argument applies independently at each new scale using its own §3 graph, so the coefficient in (1) does not compound. For every intervening D use the largest grid point at most D. This changes the size and the number of centers by fixed factors, preserves the advertised upper price cap, and gives the claimed nesting.

For example for any fixed small \(\sigma>0\) this works at **all integer scales from \(n^\sigma\) to \(n^{1/p}\)** at sufficiently large n, by choosing a fixed \(Q>1/\sigma\). At every level the total order of the installed graph is \(O(nD^{1-p})\). Through the smallest scale the sum of these orders on the grid is \(O(n^{1-\sigma(p-1)})\). Consequently all but this many physical vertices simultaneously lie in nested open components with actual returns of cost at most D and exterior contact distances \(O(D)\) at each level. For each residual component U its entire original label set is used. This is compatible with a large component of small ambient diameter, or many proper paths with highly repeated contacts. A bound on the volume obtainable under these simultaneous restrictions is still missing.

The [finite checks](expander_hub_checks.py) exercise the sampled level tree and the required exterior paths on 288 residual components and 2,015 label occurrences. [Receipt](expander_hub_checks.txt). The fixture uses prescribed narrow level cuts to test the sampling step. For physical production of a separator see [the separate route checks](expander_route_checks.py).
