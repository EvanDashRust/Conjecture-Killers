# Leaf ears joined by a physical tree outside a shortest rail

Let `P` be a simple path of unit edges in a finite undirected simple graph. Suppose it is isometric in an ambient subgraph containing `P` and all the edges below. For example, either arc of a shortest simple cycle through two given terminals is isometric after deleting the interior of its other arc. Suppose `T` is a physical tree disjoint from `P`, and `m` distinct leaves of `T` each have edges to both sites of a unit edge of `P`. Count distinct unit edges for these ears. In a square-free host two leaves cannot share a unit edge. There may be other edges in the host.

**Leaf-ear theorem (written proof).** Fix a finite number `A` and an integer `L`. There is a finite `m₀(A,L)` such that if `m≥m₀(A,L)` and `|V(T)|≤Am`, the configuration contains a simple cycle whose length is a power of two greater than `L`. More generally, in a sequence with the same ratio bound and `m→∞`, the finite-array limit in the following proof realizes every sufficiently large cycle length. No numerical `m₀` is asserted.

Thin by the parity of the starting physical coordinate of the chosen unit edges, retaining at least half of them; the retained edges have no shared vertices. Relabel their number `m`, absorbing a factor of two in `A`. Give the tree any cyclic contour traversal traversing each edge twice. The retained leaves occur once each in this cyclic order. Write `x_i` for these leaves, `r_i` for the starting coordinate of the corresponding `P` edge, and `D(i,j)` for the number of edges in the tree path between leaves `x_i,x_j`. Then

    Σ_i D(i,i+1) ≤ 2(|V(T)|−1),
    |r_i−r_{i+1}| ≤ D(i,i+1)+2.

The first inequality follows by comparing successive tree distances to the corresponding contour segments, including the wrap-around. The second uses a physical path via the two leaf edges and isometry of `P`.

Suppose a sequence with `m→∞` violates the theorem. Root each finite cyclic sequence at a uniform leaf index. Record all signed consecutive `r` differences and all pair distances `D(i,j)`, indexing relative to the root. The expected absolute consecutive coordinate jump and the expected consecutive tree distance are bounded uniformly. Every fixed pair distance is tight by summing intervening jumps. A diagonal subsequence gives a shift-stationary law on these integer arrays indexed by `ℤ`. One construction takes a diagonal limit of all finite-window distributions, whose tightness preserves their total mass, and then takes the associated law on consistent windows. With probability one every finite window occurring in a sample is attained in some actual configuration along the sequence. The relative coordinates in any such window are distinct, and the pair distances satisfy the triangle inequality.

Set `r₀=0` in a typical limiting sample. Birkhoff's theorem for the integrable signed increment gives `r_j=vj+o(j)` as `j→+∞`, with `v` allowed to depend on the invariant component. It is nonzero: if `v=0`, all `j+1` distinct integer coordinates up to index `j` would fit in an interval of length `o(j)`. Reverse the coordinate signs in the argument if necessary, reflecting the underlying rail, to take `v>0`. The lower-coordinate convention for a unit ear may shift by a common unit under reflection; coordinate differences and retained interior edges are unaffected. Also

    Y_j = |r_{j+1}−r_j|+D(j,j+1) = o(j)

almost surely by the tail sum bound for a stationary integrable sequence and the first Borel–Cantelli lemma.

For a given `j>0` take the `P` arc from site `r₀` to `r_j`, the two attachment edges to `x₀,x_j`, and the unique tree path between these two leaves. This is one simple cycle of length

    B_j = |r_j−r₀|+D(0,j)+2.

No other leaf is internal to the tree path. For all large `j`, every `k` with `j/4≤k≤j/2` has its unit ear edge strictly inside the rail arc, by `r_k=vk+o(k)`. Each such edge may independently be replaced by its two-edge route through `x_k`. The selected rail edges are vertex-disjoint, and the new interior vertices are distinct leaves off the rail and off the chosen tree path. Thus all lengths from `B_j` to `B_j+⌊j/4⌋−2` are physically realized in every finite host reproducing this window.

Now `B_j→∞`, while `|B_{j+1}−B_j|≤Y_j=o(j)`. The consecutive intervals overlap eventually, so their union contains every sufficiently large integer. In particular one fixed finite window gives an actual power of two above `L`, contrary to the assumed sequence. This proof uses Birkhoff for scalar increments only. It requires neither bounded host degree nor a limit of the full graphs.

## A cubic exterior tree on a single rail has bounded order

Suppose `C=P∪Q` is a shortest cycle through two given nonadjacent terminals. Let the finite host be cubic and dyadic-free. Consider a component `T` of the induced graph outside `C` which is a tree, with **every** edge from it to `C` ending on `P`. Each leaf of a tree with at least two vertices has two different `P` neighbors. By isometry their separation is at most two, and distance two would make a square. Each leaf is therefore a triangle ear. A singleton component cannot have its three distinct `P` feet all within distance one. Since every vertex of `C` has just one off-cycle incidence available, distinct attachment edges to the tree have distinct `P` sites.

There are at most **four consecutive degree-two vertices** on any path in this tree. Let `x_i` be a run of such vertices, and `r_i` their distinct sole `P` neighbors. For every pair,

    |r_i−r_j| ≤ |i−j|+2,

because the tree segment and the two attachment edges provide a competing physical path. In particular adjacent increments have absolute value two or three; a unit increment makes a square. Two consecutive increments of the same sign would sum in absolute value to at least four. The displayed distance bound for a two-step pair forces sum four, making a cycle of length `2+4+2=8`. Thus signs alternate. Adjacent magnitudes must differ since coordinates cannot repeat; the magnitudes alternate two and three. After four increments the net absolute displacement is two. The resulting cycle has length `4+2+2=8`. In both cases the cycle uses the tree segment, its two attachment edges and the `P` segment, hence is simple.

A subcubic tree with `l≥2` leaves has `l−2` vertices of degree three. Suppressing its degree-two vertices gives a tree on `2l−2` sites with `2l−3` edges, including the path case `l=2`. Consequently

    |V(T)| ≤ (2l−2)+4(2l−3) = 10l−14.

The leaf-ear theorem with `A=10` applies to all these trees before thinning. It follows that such components have **uniformly bounded order**. This bound is qualitative. A finite upper bound on their size does not dispose of arbitrarily many disjoint small components or components containing cycles. No reduction of arbitrary minimum-degree-three graphs to cubic ones is used.

In fact **no such one-sided cubic exterior tree is possible**, already in the absence of squares. For `n=|V(T)|`, the degree sum gives `n+2` edges from `T` to `P`, at distinct sites. The extreme sites therefore have coordinate gap at least `n+1`. The tree distance between the corresponding outside vertices is at most `n−1`, so the gap is also at most `n+1` by isometry, with equality throughout. The tree must be the path `x₀,…,x_{n−1}` with the extrema at its two ends, and all rail sites `0,…,n+1` occur. A singleton cannot see three consecutive sites without a square. For `n≥2`, `x₀` sees `0,1`, and `x_{n−1}` sees `n,n+1`. Every foot `r` at `x_i` satisfies `i≤r≤i+2`, by comparison to both extremes. For `n=2` the feet `1,2` and edge `x₀x₁` give a square. For `n≥3` the foot at `x₁` is `2` or `3`. A foot of `2` makes a square with `x₀` and site `1`. A foot of `3` leaves site `2` attached to `x₂`, making a square with `x₁`. This also proves the same one-sided assertion if the tree vertices have total degree at least three and distinct edges to the rail still have distinct sites: the lower bound becomes at least `n+2`, forcing the same equalities and all tree vertices cubic.

The short chain obstruction has an independent finite arithmetic replay in [contour_leaf_chain.py](contour_leaf_chain.py). The general contour theorem and graph applications are written arguments, with no new Lean verification.
