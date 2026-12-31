# A uniform additive tree approximation from physical cuts

31 December 2026 UTC. At arbitrary degree the **entire physical graph metric** admits an additive tree approximation at the square-root scale up to a logarithm, including after arbitrary sparse edge deletions. A stronger intermediate fact controls the separate *intrinsic* distances within the two sides of a thin cut. This uses [the signed physical charge](true_nested.md#1-a-local-distance-charge-beyond-the-comparison) and is independent of the qualitative [metric limit of a gap path](gap_tree.md).

## 1. Two-sided distance at a cut

Let G be a finite simple connected dyadic-free graph on n vertices with \(n\le2N\), N the minimum one-defect order, possibly infinite. Put
\[
                      H=z+\sqrt{n\log(2+n)}
\]
where z is the number of vertices of degree below three. Constants below are absolute and unevaluated. All distances count physical edges.

Split the vertices into two nonempty sets A,B with the induced graph on A connected. Take any component X of the induced graph on B. Write \(b_A\) for the number of vertices in A meeting B and \(b_X\) for the number in X meeting A. Given any two different crossing edges \(x a,y b\) from X to A, we claim
\[
              d_X(x,y)+d_A(a,b)
                              \ll H+b_A+b_X .                    \tag{1}
\]
Here and below use a trivial path if the two ends on one side agree. The other pair is then distinct. All simultaneous choices of the two simple paths close a single simple cycle with these edges, since the sides are disjoint. Their signed interval excesses therefore sum to less than two. Their low-site counts total at most \(z+b_A+b_X\). Apply the signed charge on the two sides. Its proof up to twice N permits this also if a side itself has order above N.

When both induced sides are connected, the projection of the entire cut on **each side** thus has small intrinsic diameter, with a cost per contact vertex, independent of how many edges meet it.

## 2. All breadth-first clusters have small diameter

Choose **any** root o and set \(f(v)=d_G(o,v)\). At level i use one cluster for each component of \(G[f\ge i]\), consisting of that component's vertices at level i. Every such component has a vertex at level i, by following a shortest path to the root. Put \(R=\lceil\sqrt n\rceil\).

For \(i\ge R\) choose an integer \(i-R<j\le i\) with
\[
                  |f^{-1}(j-1)|+|f^{-1}(j)|\le 2n/R .
\]
There is one by summation. The initial ball \(A=\{f<j\}\) is connected, and every edge leaving it joins these two levels. From any two sites in the same cluster at i follow shortest paths toward o to level j and take the next edge. Their two upper sites are in the same component X at the j cut by nesting of superlevel components. By (1) their distance **in X** is \(O(H)\), since the total boundary count is \(O(\sqrt n)\). If the two edges coincide no comparison is needed. The two original sites are each within R further steps inside X. For \(i<R\) just use paths through o.

Consequently all clusters have diameter \(O(H)\) even when measured using paths confined to their own component at the relaxed level \(\max(0,i-R)\). The root and i were arbitrary.

## 3. The tree and its accuracy

Make a rooted tree T with one node per cluster. Each node above level zero has one parent at the preceding level, given by the unique containing superlevel component. Let \(\pi\) send a vertex to its own cluster. Every edge is sent into one node or onto one tree edge. For all vertices u,v,
\[
                  d_T(\pi u,\pi v)\le d_G(u,v)
                              \le d_T(\pi u,\pi v)+C H .        \tag{2}
\]
Indeed any shortest path from u toward o follows the ancestors in order. Stop at the level of the least common ancestor with v, and likewise from v. The stopped sites are in a single cluster, so join them by §2. This also proves the upper bound with the final join confined above the relaxed level. Root distances are exact.

In particular if the four-point sums of G on four sites are arranged in decreasing order, the largest two differ by at most \(2CH\). This follows by applying (2) to the two distance terms in each sum, since on a tree the two largest sums agree. Each geodesic triangle is \(O(H)\)-thin as well. For any point v on a geodesic from a to b, its tree image is at distance at most \(CH/2\) from the tree segment between their images, by adding the two distances via v in the tree. That segment is covered by the images of the other two sides as a walk connecting the same nodes, so v is within \(3CH/2\) in G of one of them.

An arbitrary deletion of d edges increases z by at most \(2d\). All these assertions therefore hold again on every residual connected component with uniform error \(O(H+d)\), **choosing a new tree in that component**.

## 4. Long cycles split with small total overhead

Put \(B=10(CH+2)\), increasing C if necessary. Every genuine simple cycle of length m has a pair of sites at cyclic separation at least \(m/3-2\) and graph distance at most \(CH+2\). To see this map the metric circle to T, linearly on edges, with collapses allowed. The images of three equally spaced points have a median in T. Each of the three intervening closed arcs must hit that median. Taking one hit per arc, two are at shorter circular distance at least \(m/3\). Indeed if all three pair distances were smaller, the points would lie in an open arc of length less than \(m/3\) (use the three cyclic gaps), impossible with a point on each of the three arcs. Round each chosen hit to an adjacent cycle vertex, costing at most two on both comparisons, then apply (2).

For \(m>B\) split a shortest connecting route at consecutive hits on the cycle. The sum of the shorter cyclic separations of its pieces is at least \(m/3-2\). Some piece, of separation x and cost r, therefore satisfies
\[
                       1\le r\le Bx/m<x,\qquad x\le m/2 .
\]
It cannot be a reused cycle edge. The two new cycles of lengths \(x+r,m-x+r\) are simple and strictly shorter. This is a quantitative form of [short generation](short_generators.md), using physical order for the error.

For any \(L\ge16B\), split until all lengths are at most L. If the starting cycle has length a, the final cycles have summed length at most
\[
                              a(1+16B/L).                      \tag{3}
\]

To prove (3) give each original edge occurrence a distinct token. On a split the inherited tokens go to their respective child and \(2r\) new tokens are introduced, separate even on the two copies of the same path. Write X for all introductions. Pay \(2r\) from the x old tokens on the shorter arc, each paying at most \(2B/m\). At such a charge a token moves to a child of length at most \(17m/32\). At uncharged steps its containing length never increases. Hence in each band \([2^j L,2^{j+1}L)\) with \(j\ge0\) it is charged at most twice, since \(2(17/32)^2<1\). Thus \(X\le (8B/L)(a+X)\), proving (3). The construction works with oriented cycles by closing the two arcs in opposite directions on each splitting path, and gives exact generation in the integer cycle lattice.

## 5. Scope

No root alignment, upper degree, or order-versus-circumference assumption enters. An additive tree approximation still permits large clusters and long chains. For example if a counterexample has a high-volume region of diameter much smaller than H, the trivial point map would suffice on that region. Neither the tree map nor the cycle splitting treats a sum of circuit lengths as a simple physical cycle length.

[Finite controls](check_physical_tree.txt) check both intrinsic sides of the cuts, the additive quotient, the antipodal separation and the split accounting on synthetic examples. They do not check the signed escape input.
