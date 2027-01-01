# A one-third ceiling on the degree deficit behind a sparse vertex boundary

1 January 2027 UTC. This strengthens the service estimates of [Vivian Pass 730](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-730.md) and [Pass 731](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-731.md). The estimate uses no degree cap or triangle restriction. In particular the same boundary site cannot pay for many different regions without spending physical volume on its side of the boundary.

## 1. Actual regions

Let n be the least order of a simple graph of minimum degree at least three with no cycle of length a power of two at least four. Allow infinity. Let G be any simple dyadic-free graph on at most n vertices. For \(U\subseteq V(G)\), put \(u=|U|\), \(B=N_G(U)\setminus U\), \(b=|B|\), and \(d=|\{v\in U:\deg_G(v)<3\}|\). Degrees inside U refer to the actual induced subgraph. Put
\[
 D(U)=\sum_{v\in U}(3-d_U(v))_+,\qquad
 S(U)=\sum_{v\in U}(d_U(v)-3)_+ .
\]
Then
\[
 \boxed{\quad 3D(U)\le u+4780b+96d ,\qquad
     e(U)\ge \tfrac43u+\tfrac12 S(U)-\tfrac{2390}{3}b-16d .\quad}       \tag{1}
\]
The second inequality follows from \(2e(U)=3u+S(U)-D(U)\). This is a fixed positive expansion estimate whenever \(d=o(u)\) and \(e(U)-S(U)/2\le(4/3-\epsilon)u\), for any fixed \(\epsilon>0\). It applies also at the one-defect minimum \(N\le n\).

In an actual unrestricted order minimum, edge-minimized second, take any set H of sites of degree at least four. Write \(h=|H|\). Then
\[
                \boxed{\quad 3\sum_{v\in H}\deg_G(v)
                          \le n+4779h .\quad}                    \tag{2}
\]
Indeed H is independent by edge deletion, and all neighbors of H are cubic. Use \(U=V(G)-H\), where \(D(U)\) counts every incidence into H exactly once, even when a cubic vertex loses more than one edge. More locally, (1) counts all incidences from cubic sites of U to B. In particular for **any union** of components of \(G-H\) this cost uses the distinct H names only once. One may treat some boundary sites as the repeated high receivers and the rest as additional damage. There is no sum over the components on the right side.

## 2. One deletion to make the short path exclusions literal

For any fixed power \(P=2,4,8\) or 16, take a family of paths of P edges with ends in a set Z, distinct ends per path and mutually disjoint interiors off Z. The graph of their endpoint pairs is simple by doubling the price at a repeated pair. Any dyadic in that projection would lift simply with multiplier P. A nonempty projection omits at least one actual vertex of G, so has order strictly below n and is 2-degenerate. The family has size at most \(2|Z|\). A simple route returning to the same label at price at least four would already be forbidden.

Use L for all U sites of internal degree at most one or of ambient degree below three, and \(l=|L|\). Each of the former outside the latter supplies a two-edge path between different B labels. Thus \(l\le2b+d\). Mark each internal degree-two site outside L, choosing one actual B neighbor there. In \(G[U]\) take a maximal family of vertex-disjoint simple paths of exactly two edges between different marks. Repeat separately at lengths six and fourteen. Appending both chosen B edges gives the projection just verified, since the chosen labels have to be different. Let A consist of L and all vertices of these three families. Thus
\[
       |A|\le l+2b(3+7+15)\le52b+d.
\]
In \(G[U-A]\) there is **no** simple path of length two, six or fourteen between different remaining marks. In particular the marked sites induce isolated sites and pairs, and no two of them have a common neighbor.

Delete any such marked singleton or pair in which a mark has lost a neighbor to A. The number of marks with such a loss is at most \(2(b+|A|)\), by projecting a two-edge path through each from its chosen B site to a chosen lost neighbor. We have deleted at most \(4(b+|A|)\) further sites. Let Z consist of B and all deleted sites. Then
\[
                         z=|Z|\le265b+5d .                       \tag{3}
\]
In the remaining graph J every remaining mark has its two original internal neighbors. At every unmarked site of J a degree loss below three implies a real missing edge to Z. These statements also hold at high degrees. No incidence at a deleted site was bounded by its degree.

## 3. Four local restrictions

Let Y be the graph obtained from J by omitting its marks. Split its vertices into three sets.

* P consists of neighbors of marked pairs. Each pair joins two **different** P sites by an actual three-edge path through its two marks. Its two P sites are called mates.
* Q consists of neighbors of single marks. Each single mark joins two different Q mates by an actual two-edge path.
* R consists of the remaining sites.

The P and Q sites are called served. They have exactly one mark neighbor each, by the length-two prohibition. Write \(p,q,r\) for the three orders. Then \(J\) has \(p+q/2\) marks and \(2p+3q/2+r\) total sites. For \(v\in P\cup Q\) write \(v^*\) for its mate and \(t_v\) for its own mark. Each P site has a price-two and a price-three route to B, through its own mark or through both marks in order. Each Q site has a price-two route. In all the following rules only the real sites in J before those final B edges are needed.

1. P mates cannot be adjacent, and Q mates cannot share a neighbor in Y, by square exclusion.
2. The two P ends of any two-edge Y path must be mates. Otherwise prepend the two marks of one pair and append those of the other, obtaining six edges between distinct marks.
3. A three-edge Y path from P to a served site must end at its mate. Otherwise use the two marks at the P end and the one own mark at the other.
4. A four-edge Y path between served sites must have Q mates as ends. Otherwise append the two different own marks. This rule also works for a four-edge J path whose internal sites avoid the two endpoint marks and whose ends have distinct own marks.

A Q site g with a P neighbor is active. Its mate h has **no served neighbor in Y other than possibly g**. Indeed with \(a\in P\) adjacent to g and \(w\ne g\) a served neighbor of h, equality \(a=w\) gives a square. Otherwise \(a,g,t_g,h,w\) violates rule 4. In particular h is inactive.

## 4. Charging the paired sites

We prove
\[
                              p\le r+16z .                        \tag{4}
\]
Each P site asks one unit. Pay it by R sites below or report a missing incidence from §5. We specify the exclusions permitting these payments in detail. Each neighbor or path here is in Y unless indicated otherwise.

**Pairs and triples inside P.** By rules 1–3, \(Y[P]\) consists of isolated sites, edges and three-site paths, the two ends of each such path mates. Indeed P-degree at least three would require three neighbors pairwise mated. A triangle contradicts rules 1–2, and a four-site path would force its first and third sites and its first and fourth sites to be mates.

At any endpoint a of a nontrivial P component choose a neighbor v outside P. If it is absent, a has a missing incidence. The only served neighbor of v is a. To see this take the P neighbor c of a. A different P neighbor of v would be \(a^*\) by rule 2, and cannot be c. But \(c,a,v,a^*\) contradicts rule 3. A Q neighbor of v is also excluded by \(c,a,v\) and rule 3.

If \(v\in R\), pay a from v. If \(v\in Q\), choose a neighbor w of v other than a, necessarily in R, or report a missing incidence at v. Pay a from w. Only v can be a served neighbor of w. A second one distinct from a must be \(a^*\) by rule 3 on \(a,v,w,a^*\), but this contradicts rule 4 on prepending c. An edge to a itself contradicts rule 3 on \(c,a,w,v\).

At a three-site P component the exit v of either endpoint a cannot be in Q by rule 3 starting at the other endpoint. Use a direct R payment at both endpoints as above. To pay the middle site use one additional neighbor w of one such v, other than a. This is an R site. Its only possible served neighbor is a. Indeed by rule 3 starting at a any other served neighbor would be \(a^*\), contrary to rule 4 starting at c. When w has no served neighbor, it cannot also be available as such an extra site for another endpoint: if two endpoints used it via different v sites, the two intervening edges on each side yield a forbidden four-edge path. The v sites themselves have only their own endpoint as served neighbor. A missing exit or missing extra site can instead leave the middle unpaid, charged to the same report as an endpoint if necessary.

**Isolated P with a common neighbor.** Let a be isolated in \(Y[P]\). If one neighbor v of a also meets another P site, that site is \(a^*\). Choose another neighbor w of a or report a missing incidence at a. By rule 3 on \(a^*,v,a,w\), w lies in R. Its only P neighbor is a by rule 2 and square exclusion, and by rule 4 starting at \(a^*\) its only possible Q neighbor is v. Such a Q site v has **two** P neighbors.

Henceforth every neighbor of an untreated P site a has just one P neighbor, namely a.

**A three-edge passage to the mate.** Suppose \(a,g,h,a^*\) is a path with \(g,h\in Q\). Take any other neighbor w of a, or report a missing incidence there. It cannot be h by the unique-P-neighbor condition. Rule 4 starting at \(a^*\) puts w in R. Its only P neighbor is a. Any Q neighbor of w is \(h^*\), by rule 4 on \(h,g,a,w\) with that neighbor appended, ruling out h itself by a square. Since h is active, \(h^*\) is inactive. Moreover h cannot be the active corner of a triangle with a P site and two Q sites. Its only P neighbor is \(a^*\) by rule 3 on \(a,g,h\) extended to any P neighbor, since it is not adjacent to a. Its only Q neighbor is g by the same rule, and g cannot meet \(a^*\) by the unique-P-neighbor condition on g. Pay a from w.

**Triangles.** For every remaining a with a triangle \(a,g_1,g_2\), both \(g_j\in Q\), choose one such triangle. Write \(h_j=g_j^*\). These two sites are different, not equal to either chosen g, since Q mates cannot share a neighbor. They are inactive. Neither is adjacent to its own g, by rule 3 starting at a through the other g. Hence all Y neighbors of the two h sites are in R. Pick two different such neighbors for each h, charging a quarter each, or report a missing incidence at h. These h sites are distinct across triangles, since the active g sites have a unique P neighbor.

Each R site receives **at most two** such quarter charges, as follows. If it were used through both h sites of one triangle, their six-edge path
\[
                 h_1,t_{g_1},g_1,a,g_2,t_{g_2},h_2
\]
would close an eight-cycle. For two issuing sites \(a,a'\) that are not mates, use one seven-edge route from each h to B, with the beginning through its own mark, both g corners, the P site, both P marks and then the B edge. The connecting path of length two between the h sites gives fourteen edges **between distinct marks** after dropping the B edges. All interiors of the two seven-edge routes are disjoint by the choice of different triangles and different P-mate pairs. This violates §2. Thus any two issuers at a common receiver must be mates, giving the claim.

**Other isolated P sites.** At any remaining a take two different neighbors, or report a missing incidence at a. Each chosen neighbor requires half a unit.

* For an R neighbor use it directly.
* For a Q neighbor g with a neighbor w in R, take that w. It cannot have any Q neighbor other than g, by rule 3 starting at a. It has at most one P neighbor, since two such neighbors would have to be mates, and by rule 3 on \(a,g,w\) extended to either one it would have to be a and \(a^*\). But \(a^*,w,a,g\) violates rule 3.
* If g has no R neighbor, choose a neighbor j of g other than a or report a missing incidence at g. This j is in Q. It is not adjacent to a by the triangle case. Rule 3 starting at a shows that its only possible further served neighbor is \(a^*\), excluded by the three-edge-passage case. Thus take an R neighbor w of j or report a missing incidence at j. The only served neighbor of w is j. Indeed w cannot meet a by square exclusion, cannot meet g by choice, and any other served neighbor violates rule 4 starting at a. Moreover j has no other served neighbor than g and cannot be a triangle's inactive h, since such h sites have none.

Here is the disjoint accounting. In the nontrivial P components the paid R sites have just their own P neighbor, just their active Q neighbor, or no served neighbor at an extra site. The extra sites with no served neighbor were already checked. The two exceptional isolated cases use a direct R site adjacent to just their own P site and possibly a Q site. That Q site is either active with two P neighbors or inactive and ineligible for any triangle charge. None can be the last Q site j of the last case, since its receiver w has no P neighbor. These full-unit payments therefore do not overlap one another or any later charge. A last-case payment through j is itself private by the uniqueness of j's served neighbor g and of g's P neighbor. A half charge via a single active g can be accompanied by at most one direct half charge and no quarter charges. A remaining direct half charge uses a site with just one P neighbor and can be accompanied by at most two quarters. So every R site pays at most one, at arbitrary degree.

## 5. Projections for all the reported losses

It suffices to report one loss per failed P site, dropping its entire charge if convenient. A three-site component can also lose its middle payment at a report made for an endpoint. Each failure below uses a real edge into Z because the reporting site had internal degree at least three in U and its surviving degree in J is smaller. The following paths run from the appropriate site of Z to B. Use the chosen mark edge to B at the end in each case.

* A missing exit at a gives length four through \(a,t_a,t_{a^*}\).
* A missing continuation at an active Q neighbor g of a gives length four through \(g,a,t_a\).
* A missing extra neighbor at the direct R site v of a three-site endpoint a gives length four through \(v,a,t_a\).
* A missing continuation at j in the final case gives length four through \(j,g,t_g\).
* A missing neighbor at a triangle's inactive h gives length eight through \(h,t_g,g,g',a,t_a,t_{a^*}\), with \(g'\) the other Q corner.

Every listed interior is in J. Among different reporting P sites retain at most one per mate pair. There are no further interior conflicts. Indeed each active Q used has only the indicated P neighbor, its mate is unique, and the j site has no P neighbor and just its own g as a served neighbor. In particular j cannot be an inactive h of the triangle test, which has no served neighbor. The two-step single-mark labels \(t_g\) in the fourth or fifth path have different owners across reports since a Q mate of an active Q is inactive. A reported R site v has just its own P neighbor. Thus the two price classes cost at most \(4z\) retained reports by projection. At most \(8z\) P sites reported before this thinning, and at most \(16z\) units are lost, proving (4).

Finally \(D(U)\le p+q/2+(z-b)+2l\) since every deleted U vertex outside L originally had degree at least two. Hence
\[
  3D(U)\le u+(p-r)+2(z-b)+6l
             \le u+18z-2b+6l\le u+4780b+96d
\]
by (3)–(4). This proves (1).

## 6. Scope

This is an explicit cost on all real incidences from cubic sites to a shared boundary. For instance a union of many separated regions in the ordinary minimum with at least a fraction \(1/3+\epsilon\) of its sites cubic and seeing the common boundary necessarily spends at least \(3\epsilon u/4780\) **different** labels. The estimate cannot count a sparse family of such incidences as the whole volume. It still allows dense interiors with small boundary and does not establish an absolute ceiling.
