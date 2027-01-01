# An explicit expansion estimate away from edges outside triangles and pentagons

1 January 2027 UTC. This uses the unrestricted [short-class geometry](radial_five_classes.md) and a second incidence graph on actual high sites. All high sites may have arbitrary degrees. For comparison, [Vivian Pass 247](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-247.md) treated the cubic overlap partition and gave several restrictions for assemblies of those components.

## 1. A physical edge requirement

Let G be finite and simple with no simple dyadic cycle, and suppose no two vertices of degree at least four are adjacent. Write \(z=\sum_v(3-d(v))_+\) and let F consist of every edge in **neither a triangle nor a pentagon**. Then
\[
                        \boxed{|G|\le23z+46|F|.}                   \tag{1}
\]
At the ordinary order-then-edge minimum, fix a nonempty vertex set U. Write B for its actual vertex boundary and D for the vertices of U incident with at least one edge in the ambient F. Then
\[
                         \boxed{|U|\le69|B|+23|D|.}              \tag{2}
\]
In particular F must be present on every side of expansion below \(1/69\), paying in actual different U sites. The categories are defined without any root. We also get a vertex-cover version in §5. Edges on a six-cycle can still belong to F.

## 2. Graphs made entirely of triangles and pentagons

Let H be a simple dyadic-free graph with independent high sites in which **every edge** lies in a triangle or pentagon. Ignore isolates. All degrees are at least two. We prove \(|H|\le23z_H\) where \(z_H\) counts its bivalents. Construct the pieces K of [the short-class proof](radial_five_classes.md#2-recording-the-triangles), across all edge classes. Include an isolated triangle class as a K also. A seam between two pieces is exactly as defined there. Different K have disjoint edges and can only meet at high sites. In particular the bivalents of H belong to unique K. Use degrees in all of H for the local high and low tests of that proof. They are valid with this convention, since the argument that an uncovered degree-two site is either low or high only uses the fact that any further piece contributes at least two incidences. A seam's third edge has nonhigh ends each lying in the corresponding unique piece, exactly as before.

Call a K full if it has no site of H-degree two. We need the following local descriptions.

* A full K has at most seven sites and exactly three high sites, which are its only possible contacts with other K. **Each** of the three belongs to at least one other K.
* For every two of those sites its simple path lengths in K contain \([2,4]\) or \([3,6]\), with at most one pair requiring the second alternative.
* A K containing \(z_K>0\) sites of H-degree two has \(|K|\le8z_K\), and contains at most \(3z_K\) sites high in H.

Here are the checks. A triangle class has at most one high corner, so is never full. For a full K at a seam use [the local list](radial_five_classes.md#4-reach-from-one-seam). Its high sites are the seam center and its two demands. They must occur in other K, and all have mutual paths of lengths 2,3,4. Without a seam, every untouched bivalent of K must be high. For a pentagon this requires two disjoint triangular edges, since otherwise two adjacent sites are untouched. For a single shared path without a chord, one return would still have adjacent untouched internal sites. At three or more returns or two shared paths there are always low sites by [the degree tests](radial_five_classes.md#3-local-lists). With two returns and a chord the three remaining bivalents can be high. No extra triangle can attach, since it would make one end high and its new tip also high. Indeed at every possible attachment at least one end was cubic already. This is again impossible.

For explicit path checks, strings denote physical paths with successive digits adjacent. A closed string includes its repeated end. The triples in the right column are the high sites in their order for the following price table. The structural argument leaves only these rows.

| Edges of K as unions of paths | High sites | Length sets for pairs 12,13,23 of the triple |
|---|---|---|
| 012340, 051, 263 | 456 | 23456, 23456, 3456 |
| 012340, 354 | 025 | 234, 2345, 2345 |
| 012, 0342, 0562, 35 | 146 | 23456, 23456, 23456 |
| 012, 0342, 0562, 35 | 046 | 23456, 23456, 23456 |
| 012, 0342, 0562, 35 | 136 | 23456, 23456, 23456 |

Each digit in a length set is one available edge count. They can be checked by extending a simple path one unvisited neighbor at a time. No price for a seam's third edge is included. In each row the three displayed high sites leave every other site adjacent to at least one high site. Each displayed site is either bivalent in K or a seam center, so each is a genuine shared site.

For \(z_K>0\), use (3) of the same short-class argument and its local counts. Only the one-shared-path case at two returns and two new triangle tips needs a refinement to obtain \(|K|\le8z_K\). There is no chord. One tip uses an edge of the shared path. The end u or v of that edge becomes high, so its tip must be low. A return with no triangular edge has a vertex next to that same high site which must also be low. Hence order nine costs at least two low sites.

On a pentagon there are at most two high sites. If both outside triangle tips are high, all their incident edge ends are nonhigh. The two edges cannot be adjacent, since the common site would be high. Thus the total is at most three. With two returns at a shared path the core has independence number at most three by one pentagon and the remaining adjacent pair. A new tip can be high only on an internal return edge between bivalents. There is at most one such tip, and it then leaves only the other pentagon available for high sites. At three or more returns both ends are high and all other core sites are nonhigh. Again at most one new tip can be high. With two shared paths, in the notation of that proof, the high sites can only be u, at most one of a,b and at most the \(t=m+l\) internal sites not adjacent to u. Any outside tip is adjacent to an end made high by that triangle. Since \(z_K\ge t\ge2\), the stated bound follows.

## 3. A forest through the high contacts

Take the bipartite incidence graph on the full K and their actual high sites. It is a forest. First two K cannot have all three sites in common. There is a pair admitting a length-two path on both sides, since each side excludes at most one pair. This gives a square. Now take a shortest incidence cycle, visiting k full pieces, allowing \(k=2\). Inside each visited piece use a path between the two indicated contacts. There are no unintended intersections, **even if the chosen path uses the third high site**. An extra intersection between consecutive pieces would give a four-cycle in the incidence graph, a strict shortening unless \(k=2\), in which case a third contact was excluded already. A common site at nonconsecutive pieces also shortens the cycle, by a chord or by the two edges through that extra site. Thus the entire price choice on this one cycle is independent. Its lengths include \([a,2a]\) by addition of the intervals in §2, with \(a\ge4\). This forces a dyadic.

Let f be the number of full pieces. With \(f>0\), let c count components of the incidence forest. There are \(2f+c\) different high labels, since the edge count is \(3f\). At most \(f-c\) of them have degree at least two, by summing their degrees minus one. Thus at least \(f+2c\) labels need another incidence in a nonfull K. The same conclusion with c zero is trivial for \(f=0\). The last local bound of §2 gives \(f\le3z_H\). Count all vertices of the nonfull K, the at most four nonhigh vertices per full K and the at most f remaining high sites. Hence
\[
                         |H|\le8z_H+5f\le23z_H .
\]

## 4. The actual cut

Delete F in G to obtain an H as above, since every remaining edge retains its entire triangle or pentagon. The new degree deficit is at most \(z+2|F|\) and covers isolates separately. This gives (1).

For (2), use the edge union H of **all** triangles and pentagons containing some internal edge of U. Any new site outside \(U\cup B\) on one of these cycles has two different B neighbors on it, since at most four steps remain to get back between the two U ends. There are at most \(2|B|\) sites anywhere with two such B neighbors and lying off B. Indeed project one two-edge path per such site to a pair of B labels. These pairs are distinct by square exclusion. The projection is simple and dyadic-free by private lifting at multiplier two. If nonempty it is strictly smaller than the ordinary minimum, hence 2-degenerate. Denote by Y the sites of U having at least two B neighbors. These sites are also counted in the same projection. Thus \(|Y|+|V(H)-(U\cup B)|\le2|B|\).

Every site in \(U-(D\cup Y)\) keeps its entire star in H. In particular for its edge to a sole B neighbor, any covering triangle or pentagon must have an internal U edge at that site too. Thus at most \(|D|+|Y|\) of the U sites are omitted or low in H. Adding all sites of H outside U brings the cost to at most \(|D|+3|B|\). Using (1) on H without isolates, paying each omitted U site within the same budget, gives (2).

## 5. Distinct labels

[The explicit matching proof](radial_labels.md) now gives an evaluated coefficient at every order. The earlier conclusion here uses the finite boundary program independently.

Use the [boundary certificate](../../astra63/boundary_certificate.md#result) at \(1/70\), sparsity parameter 2, and denote its computable outputs by C,k. At an ordinary order-then-edge minimum G with \(n>2k-1\), for every region A one has
\[
                 |A|\le C\big(|\partial_G A|+\tau(F[A])\big)
\]
where \(\tau\) here denotes vertex cover size. In \(G[A\cup\partial_G A]\), mark the exterior and a minimum vertex cover of the indicated internal edges. Every nonempty set with its whole closed neighborhood off the marks has no incident F edge in G, and has its true boundary. Thus (2) gives the strict rate. The projection and one-defect guard are exactly those of [the two-event application](two_events.md#5-a-vertex-charge-at-every-weak-cut). On the whole graph F is nonempty by (1). Consequently every sufficiently weak side has a linear matching of edges in no triangle or pentagon, under the written inputs to that program. Neither numerical evaluation of C,k nor a restriction on six-cycles follows here.

[The local path enumeration](radial_marked_check.py) and [receipt](radial_marked_check.txt) include all five named clean rows above. A separate [marked extension](radial_marked.md) allows arbitrarily many bivalents under four specified prohibitions on paths between them.
