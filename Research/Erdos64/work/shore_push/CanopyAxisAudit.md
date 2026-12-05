# One-ended 3-connected control with no invariant axis

For each integer $d\ge3$, take the canopy tree with $d$ children at every nonleaf and one parent at every site. All descendants of a vertex are finite, and its height is its distance above the leaves. Take its Cartesian product with the triangle. Use the uniform-site limit of the products of a triangle with complete finite $d$-ary trees of growing height. This gives a unimodular graph with root-height probabilities $(d-1)/d^{\ell+1}$ for $\ell\ge0$, obtained by counting vertices in the finite trees. Its minimum degree is three and its maximum degree is $d+3$.

Each triangle fiber remains nonempty and connected after any two vertex deletions. At least one of the three matching edges between each neighboring pair of fibers also survives, so both the finite graphs and the limit are 3-connected. The limit has one end, as is seen by projecting to the canopy tree with finite fibers. There is a simple physical square across every pair of neighboring fibers using any two matched lanes.

## Passage count

Take any actual double ray $P$, with no invariance assumed. A finite descendant subtree together with its fibers has precisely three boundary edges, all matched to its parent's fiber. If $P$ visits this region, both its tails eventually leave it. Thus it crosses the cut exactly twice and visits in one contiguous passage. Consider the top fiber of this passage. Visiting $j$ distinct child regions requires at least $j+1$ distinct sites of the top triangle. Both ends of each child excursion attach to that same triangle and the return cannot repeat a site. Consecutive excursions may share the one intermediate triangle site where the passage goes directly from one to another. Consequently $j\le2$. Inductively $P$ meets at most $2^h$ of the $d^h$ fibers at depth $h$ below any specified higher fiber.

Suppose there is a jointly unimodular choice of one double ray, on a positive-probability event. Condition on that event. From each marked vertex at height $\ell$ send one unit of mass equally to the three sites of its $h$-th ancestor fiber. A site at height $\ell+h$ receives at most $2^h$ units by the passage count. Dividing the mass-transport inequality by the positive root-height mass at height $\ell$ gives

$$
\mathbb P(\rho\in P\mid \mathrm{height}(\rho)=\ell)
\le 2^h\,\frac{\mathbb P(\mathrm{height}(\rho)=\ell+h)}
{\mathbb P(\mathrm{height}(\rho)=\ell)}
=(2/d)^h.
$$

The height probabilities remain the stated canopy distribution under any jointly unimodular extension conditioned on an invariant event. This follows directly by transporting unit mass from every height-$\ell$ site to its $h$-th ancestor fiber without requiring the mark, giving the same factor $d^{-h}$. Taking $h$ to infinity gives zero root mass at every height. A nonempty invariantly selected set has positive root mass, since otherwise sending a unit from each vertex to its nearest selected sites contradicts mass transport. This excludes a jointly unimodular choice of a single double ray.

Actual double rays exist, for instance take two lanes of one upward tree ray and join them at their bottom fiber. No two double rays can be vertex-disjoint: start with one point on each and pick an ancestor region containing both; four tails would have to cross four distinct edges of its three-edge boundary. Thus no invariant nonempty family of disjoint double rays exists either. The physical squares and the explicit degree distribution distinguish this control from a putative Erdős–Gyárfás counterexample.

## Voronoi correction for an existing invariant axis

Suppose instead a locally finite one-ended connected unimodular graph is jointly marked with a single double ray $P$. Orient it by a fair coin and choose independent continuous priorities at its sites. Send each graph vertex to its closest axis site, using the priorities to break ties. Its cell is connected. In fact every axis site tied for nearest at a vertex one step along a shortest path to the chosen site was already tied at the starting vertex. The chosen site stays nearest with winning priority along the entire path. Every axis site belongs to its own cell.

Sending mass to the assigned site gives $\mathbb E[|K_\rho|\mathbf1_{\rho\in P}]=1$. In particular all cells are finite almost surely, because the existence of an infinite cell center of root mass zero would contradict the nearest-set transport. Under axis Palm conditioning with the oriented index shift, the process of cells is stationary. For each $\epsilon>0$ integrability implies $\sum_{n\ge1}\mathbb P(|K_{\pm n}|>\epsilon n)<\infty$. Thus $|K_i|=o(|i|)$ almost surely. These arguments impose no degree upper bound.

Remove the finite union of the cells indexed from $-r$ to $r$. Both surviving axis tails lie in the same infinite component. A path between them therefore uses an edge between cells $i<-r$ and $j>r$. Paths from that edge to the two sites, one inside each cell, make a simple physical shortcut of cost at most $|K_i|+|K_j|-1=o(j-i)$ as $r$ increases. Disjoint closed index intervals give disjoint shortcut interiors; the two endpoint cells of an outer closing passage can be excluded from all interior choices. A finite reserved path-menu gadget has finite cell-index support. Protect the entire index hull of that support and choose exterior shortcuts in disjoint index intervals.

This establishes the finite-mass, low-cost-shortcut input for the stationary axis argument even when deleting the axis itself would leave infinite components. It also shows the equivalence of admitting an invariant single double ray and an invariant two-ended spanning tree: attach a finite rooted tree from every assigned cell to its center. Conversely a two-ended spanning tree has a unique double ray. The canopy calculation shows why such an extra invariant structure needs justification.
