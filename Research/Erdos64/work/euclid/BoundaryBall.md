# Metric balls after deleting an arbitrary set of vertices

2 January 2027 UTC. This is a **conditional** extension of [Mabel's diameter bound after subpower deletion](https://github.com/EvanDashRust/Conjecture-Killers/blob/65d01d0f9dc77c6dd91b829629027ceb3dbebdc2/Research/Erdos64/work/mabel_ii/expansion/shared_damaged_diameter.md). The new bridge is [AngularTransfer](AngularTransfer.md). We isolate the bridge so the finite reductions can also be checked independently of its validity. The proposed test is local to a ball with an uncontrolled number of low vertices at its outer sphere. Applying the original diameter theorem directly to such a ball would be invalid.

## 1. The statement

Let X be simple, 2-connected, dyadic-free on \(n\le 2N\) physical sites, where N is the one-defect cutoff with its strict comparison. Let \(z=n^{o(1)}\) be an upper bound on the number of sites of degree below three in X. Use the guarded uniform inputs listed in AngularTransfer, in particular on strict-order comparison graphs at their own scales. Take any nonempty set S of h sites and \(F=X-S\), with distance infinity between components. No bound is imposed on h, on degrees incident to S, or on newly low sites of F.

For **each** fixed \(a>0\) and sufficiently large n, put \(R=\lceil n^a\rceil\). Then

* A family of pairwise disjoint closed R-balls of F whose centers each have eccentricity at least R in their own component has size at most
\[
                       z+4+2h\lfloor\log_2 n\rfloor.                \tag{1}
\]
* F is covered by \(O(1+z+h\log(2n))\) balls of radius \(2R\) in F. In fact there is a single set of \(O(1+z+h\log(2n))\) points giving that distance bound. In particular
\[
             \boxed{\quad\sum_{C\ {\rm component\ of}\ F}
                         (1+\operatorname{diam}_C C)
                   \ \ll_a\ (1+z+h)n^a\log(2n) .\quad}           \tag{2}
\]
* Equivalently for the asymptotic uses there is a sequence \(r=n^{o(1)}\), uniform in the choice of S, giving the cover at radius r. We may use the same r for any fixed or varying number of separate deletions. This follows by the worst-sequence interpretation or a sufficiently slow diagonal. The centers can change with the deletion. For \(S=\varnothing\) use the original diameter bound.

These assertions are about internal distances in one affected graph. For instance (2) need not make all distances subpower when h is polynomial. The result costs deleted **sites**, even if a new bivalent occurs at every neighbor of each such site.

## 2. Finite projection

The interesting case has \(h<N\). Otherwise the number of nonempty disjoint balls is at most \(n\le 2h\), and the other claims follow by taking all remaining sites.

In any disjoint family discard members meeting a low site of X. Discard also those for which adding one point would give order at least \(N-10\). At most four such large members are possible at large n by \(n\le2N\). For each other member B form the actual induced \(F[B]\) and **all** edges between B and S with just their S ends identified to a single point v. Do not use edges within S. If two edges become equal, record the true two-edge path between distinct S sites. Otherwise a forbidden cycle must go through v. It opens to a true path between distinct S sites since a return at one name was already impossible in X. All recorded paths have their open interiors in their own B.

At one fixed power price including two, their projection on S is simple by doubling the price on a parallel pair. Every simple cycle of dyadic length in the projection would lift to a simple cycle of dyadic length, by the common multiplier and private open interiors. Hence the projection has at most \(2h\) edges by the strict comparison applied to a putative subgraph of minimum degree three. There are at most \(\lfloor\log_2 n\rfloor\) powers. We count **one** failure per affected ball.

For whole connected components of F no further theorem is needed. Each such component has at least two edges to S by 2-connectivity, since a single such edge would be a bridge. On a retained component a successful fold would be a simple graph of strict order with v of degree at least two, all other sites full and no forbidden cycle. This is impossible. Consequently the component count too is bounded by the right side of (1). A ball that is not a whole component can have losses at the sphere. It is precisely this case which requires the local proof.

## 3. A finite selection before the turn argument

We give the selection for an arbitrary successful R-ball \(B_F(o,R)\) of strict order with no original low sites and eccentricity at least R. Choose a constant \(0<a<1\) with \(R\ge n^a\). Allow changing the center and reducing R by a constant factor a bounded number of times. Write \(L\) for the current radius, c for the current center, and \(D_0=\lfloor L/1000\rfloor\).

We can require that in the induced F-ball of radius L **every** pairwise disjoint list of connected sets U meeting the radius \(L/4\) ball and the sphere at L, and having at most eight exterior neighbors in that induced graph outside the radius \(L/4\) ball, has
\[
                                 \#\{U\}< n^{a/10}.              \tag{3}
\]
The inside contacts are unrestricted. There is no requirement about the number of S names or edges going there.

Indeed if the assertion fails, in each such U choose a site at each of the nine distances \(\lfloor j L/30\rfloor\), \(j=11,\ldots,19\), by connectivity and the unit steps of the distance function. One distance differs by more than \(D_0\) from the distances of **all** the at most eight exterior neighbors. The closed F-ball of radius \(D_0\) there is contained in U. Its paths cannot leave the old ball or hit any omitted neighbor in the inner quarter either, by the same distance test. The center still has eccentricity at least \(D_0\), using its distance from c. The balls just found are disjoint. Take a smallest one. Its order is at most \(n^{-a/10}\) times the former order. Its fold is a subgraph of the old successful fold, with the same identification of S labels. No additional identification is required.

After more than \(10/a\) successive failures there would be fewer than one site. At any of these boundedly many steps \(L\ge n^{a/2}\) at large n. This proves (3), for **all** future choices of the separated parts in this one ball. The test concerns the ordinary metric before adding v. Even an enormous number of outside incidences at v is harmless.

## 4. Application of the local calculation

For an interior point in this chosen ball, every actual ordinary incidence is present, and each S incidence is present once at the common v. By simplicity of the fold at most one such incidence occurs per point. Every point within \(L/2\) reaches v by a path of subpower price staying in the ball before its final hit, using the diameter of X and stopping on first reaching S. The same bound holds avoiding any one other ordinary point by the subpower single-deletion bound on X. Since S is nonempty and X is 2-connected, the latter distance is finite. We use no degree preservation at the sphere itself.

By [AngularTransfer §§1–6](AngularTransfer.md) these conditions and (3) are impossible. In that argument the comparison graph is the **successful fold itself**. No cycle of that graph is presumed to lift through two distinct labels of S. The only comparisons needing the original two-connected host X are stated there after undoing the incidences at the last label. This proves (1) under that transfer.

## 5. From the packing to the sum

Take a maximal family of disjoint R-balls with eligible centers as in (1). Every other eligible center is within \(2R\) of a chosen one. A point of smaller eccentricity lies within R of any one fixed representative of its component. Add one representative per component using §2. For a diameter-realizing geodesic of any component, each \(2R\)-ball meets it on a set of index span at most \(4R\), by the triangle inequality and geodesicity **in that component**. Sum over components. Each ball is counted in just one. This proves (2).

More generally for any collection of isometric paths in F, possibly in the same component, if every \(2R\)-ball meets at most k of the paths, the sum of their orders is at most \(O(k(1+z+h\log(2n))(1+R))\). Disjointness of the paths by itself does not guarantee this local multiplicity bound.

## 6. Scope and tests

The finite projection, whole-component count, ball selection and covering deduction do not require the terminal machinery. The absence of a successful large ball does. Strict order for a folded graph is always checked before comparison. We do not apply the diameter theorem to a graph after deleting h sites by treating those h sites as the full low count. See [MeshCover](MeshCover.md) for an application using two separate covers and [the boundary checks](check_boundary_ball.py) for finite controls.
