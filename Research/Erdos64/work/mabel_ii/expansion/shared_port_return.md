# Retaining a small cost outside the current incidence block

2 January 2027 UTC. A finite metric lemma for [the repeated removal of expensive cells](shared_port_recursion.md). Restriction to an induced subgraph can destroy the bisection estimate. We keep a few actual connecting paths and part of one forest. The estimate in the resulting graph costs a fixed power of the old metric error, **independent of how many sites were deleted**. The number of outside edges used on any one simple circuit has a separate bound.

## 1. Statement

Let F be a finite simple connected graph with bisection at \(T\ge1\), meaning that each vertex of a geodesic lies within T of every competing path at the same ends. Let K be a nonempty connected induced subgraph. Suppose \(S\subseteq V(F)-V(K)\) has size b, and every component of
\[
                           F-(V(K)\cup S)
\]
sees at most one site of K. There is a connected subgraph \(F_0\subseteq F\) containing K, with
\[
  \boxed{\begin{split}
       &\text{bisection in }F_0\text{ at }O(T^2),\\
       &|E(C)-E(K)|\le O\big((1+b)^2 T^2\big)
                                  \qquad\text{for every simple cycle C in }F_0.
  \end{split}}                                                 \tag{1}
\]
The bound is on any one cycle, not on the order of \(F_0\). In particular neither the number of K sites leading to a given outside label nor its degree needs to be bounded.

## 2. Keep the short connections

Put \(s=\lceil2T+1\rceil\) and \(S'=\{v\in S:d_F(v,K)\le s\}\). Start with K. In \(F-V(K)\) take a shortest-path forest toward \(S'\), giving each member its own root and ignoring components with no root. Equivalently at positive finite distance from this root set choose one neighbor of one smaller distance. The distances strictly decrease toward the roots, so this is a forest. Use the following retained edges.

1. For every edge av with \(a\in V(K)\), \(v\notin V(K)\) and \(d_{F-V(K)}(v,S')\le s\), retain that edge and the chosen forest path from v to its root.
2. For each root adjoin one shortest F path to K. For every two roots at distance at most \(2s\) in \(F-V(K)\), adjoin one shortest path there between them. These extra edges, ignoring any overlap, total at most \(s b+2s\binom b2\). Let E denote this extra edge set.

This defines \(F_0\). Every site of it is at \(F_0\) distance at most \(3s\) from K. In particular \(F_0\) is connected even if some roots have no retained forest edges; at \(S'=\varnothing\) simply use K.

Consider a path between K sites in F, of price at most s. A leg between consecutive K visits is either a K edge or an excursion containing a member of S, hence of \(S'\). The latter assertion uses distinct K sites, the component hypothesis, and that K is induced. For an excursion of length d, from either end keep the first edge and use the forest to reach a root at total cost at most d. From that root the original first root in this direction is at distance at most \(2d\) in the exterior, by walking back to the first outside site and using the original prefix. Thus the two necessary root transfers are available at those costs from step 2. The intervening route between the first and last original roots is also available, at cost at most d. Allow coincident roots and erase loops. The whole excursion can therefore be replaced at cost at most \(7d\). We have proved
\[
       d_{F_0}(x,y)\le7d_F(x,y)
                     \quad(x,y\in V(K),\ d_F(x,y)\le s).       \tag{2}
\]

## 3. Transfer of bisection

For **any** x,y in K, take a geodesic in F and project every site within T to K. This is possible by comparison with a simple K path. At its ends use x,y themselves. Successive projections have F distance at most s, so by (2)
\[
                         d_{F_0}(x,y)\le7s\, d_F(x,y).
\]

For any two sites of \(F_0\) at F distance at most s, use their \(3s\)-approaches to K. Their K ends have F distance at most \(7s\), so these two sites have \(F_0\) distance at most \(6s+49s^2\).

Now take an \(F_0\) geodesic P and a competing \(F_0\) path R at the same two ends. Project an F geodesic at these ends within T in F to both P and R. Consecutive projections on P differ in F distance by at most s, hence in P positions by at most \(6s+49s^2\) by the preceding bound and geodesicity in \(F_0\). Since the projections cover both ends, every P position is within that many P steps of a projected one. The corresponding projection on R has F distance at most \(2T\) from the projected P site, hence also \(F_0\) distance at most \(6s+49s^2\). This proves the first assertion of (1).

## 4. How much a circuit can spend outside

Every simple cycle has at most \(2(b+1)\) edges crossing between K and its exterior. Indeed with at least two K sites every excursion between distinct K sites must use S, and the excursions are disjoint inside the exterior. With just one K site there are two crossing edges.

On the cycle remove its crossing edges and the edges in E. Every remaining run in the exterior lies in the retained forest. It has length at most \(2s\), since every retained forest vertex is within s along the forest of its own root. The number of such runs is at most \(2(b+1)+|E|+1\), and any cycle entirely in the exterior must have some edge of E. This proves the second assertion of (1). All retained edges belong to F. The short walks in §2 were used only for distances, never as simultaneous replacements on a physical circuit.

[Finite checks](shared_port_return_check.py) and [receipt](shared_port_return_check.txt) test this construction, including intersecting extra paths, repeated exits at a core site, and the two different metrics.
