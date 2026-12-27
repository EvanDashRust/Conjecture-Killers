# Any packing of disjoint hexagons leaves linear loss

**Written consequence of [two missing sockets](hexagon_defects.md) and [bounded-degree linear loss](linear_loss.md).** In any nonempty finite simple dyadic-free subcubic graph G, take **any** vertex-disjoint family of hexagons. Let F be the subgraph induced by their sites. Put \(u=|V(G)\setminus V(F)|\) and \(b(G)=\sum_v(3-d_G(v))\). There is an absolute C such that
\[
                   |V(G)|\le u+C\big(b(G)+3u\big).
\]
This holds regardless of connectivity or how different hexagons are joined. In a cubic graph this forces a positive fraction of vertices off every such family. The constant depends on an earlier noneffective geometric argument. Independently, [sampling the chorded sites](linear_tracks.md) gives a numerical bound in terms of their contacts to the other sites and the outside. No comparison at any counterexample order is used for either statement.

## Even partial sites cannot hide two defects

For any nonempty \(X\subseteq V(F)\) define \(b(X)=3|X|-2|E(F[X])|\). If \(b(X)\le3\) then X is a singleton or a triangle, with the latter inside one hexagon. Here and below a **site** denotes one factor hexagon. The same deficit test holds on any subgraph with the same vertices, since omitting edges only increases the deficit.

Each partially occupied site costs at least two, from the rim edges leaving X. A union of whole sites alone costs at least four by the two-defect theorem and even parity. Thus there must be exactly one partial site P. If it is the only occupied site, the retained proper subset of its rim spans at most \(|X|-1\) edges, and P has at most one chord by square exclusion. This gives \(b(X)\ge|X|\). The stated small list follows by simplicity.

Otherwise let W be the nonempty union of all whole sites in X, let k count edges from W to \(P\cap X\), and let a be the deficit on W vertices measured **in X**. We have \(a\le1\) and \(a+k=b(W)\ge4\). Fill out P and let Y be the resulting union of whole sites. The W vertices cost at most a, and P costs at most \(6-k\), since the k seams use distinct sockets. Hence
\[
                        4\le b(Y)\le a+6-k\le2+2a .
\]
All bounds must be equalities, with \(a=1,\ k=3\). The induced graph on Y is connected. Indeed the graph on W had deficit four and each component, itself a union of whole sites, needs at least four. The new site is attached. The holes in Y are three on P and one elsewhere. This contradicts the [two-site placement restriction](hexagon_defects.md#finding-the-initial-path), which requires at least two holes on each of two defective sites. This proves the claim. For just the exclusion of deficit at most two, one has \(a=0\), so the placement restriction is unnecessary.

## From a missing-incidence site to a 3-connected host

Suppose F nonempty and mark the set Z of vertices of degree two in F. Its cardinal is \(b(F)\ge4\). Every nonempty set U disjoint from Z has at least three distinct outside neighbors in F. Otherwise take U and include every outside neighbor with two or more contacts into U. The included neighbors each cost at most one deficit. Each other neighbor costs just its one lost incidence into U, where all vertices originally had degree three. This gives a nonempty set with deficit at most two, just excluded.

Complete Z to a clique without changing any other incidence. This simple graph is 3-connected. If deletion of at most two vertices disconnected it, some surviving component would miss the surviving clique and give a nonempty U disjoint from Z with at most two original exterior neighbors. Apply [linear loss](linear_loss.md) with maximum degree three **on F**, and all new incidences confined to Z. This gives \(|F|\le C_3(1+|Z|)\le(5C_3/4)b(F)\). Now \(b(F)\le b(G)+3u\) by counting the edges from F to omitted sites. If F is empty the bound is automatic.

For example, in any subcubic 2-factor every hexagonal component contributes to this packing. At a two-defect minimum in the subcubic class, the [integral existence argument of Vivian 271](https://github.com/EvanDashRust/Conjecture-Killers/blob/3492b64156b65db3c586168d87f066f6860e9231/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-271.md) supplies at least one 2-factor. Every choice has at least \((|G|-2C)/(1+3C)\) vertices on the other cycle lengths, and the finite theorem already requires at least one nonhexagon. This does not bound the other lengths or assert that a high-degree minimum has an integral cover.

A further immediate application to arbitrary-degree graphs uses any disjoint hexagons entirely on cubic vertices. On their union the deficit is precisely the number of edges leaving the union. Thus the order of the union is at most C times its edge boundary. A small number of omitted high sites can still have large boundary. No unconditional bound on their number or on the host order follows.
