# Directional power prices at two-vertex seams

These are finite tests at the **actual two-defect minimum** M of [minimal cap](minimal_cap.md). They use the physical two-vertex description of [Vivian 267](https://github.com/EvanDashRust/Conjecture-Killers/blob/1c98f00e034d71b37bd707dd85471c47cc79bfa9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-267.md) and the exact cycle issue in [268](https://github.com/EvanDashRust/Conjecture-Killers/blob/1c98f00e034d71b37bd707dd85471c47cc79bfa9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-268.md). No growing sequence, girth assumption, maximum degree or numerical threshold is used.

Suppose such a finite dyadic-free graph K exists, minimized by order M and then by number of edges among graphs of minimum degree at least two with at most two bivalents. Write s,t for its two bivalents. Here dyadic cycles have lengths in \(\mathcal D=\{4,8,16,\ldots\}\). For path offers use \(\mathcal P=\{2,4,8,\ldots\}\), with 2 allowed **only** as a short actual path or as the charge on a unit edge. A path of length 2 is not a cycle of length 2.

## The price of a two-terminal test with losses

We will repeatedly use the following elementary rule. In a simple dyadic-free physical subgraph F with \(|F|<M\), choose distinct vertices u,v each of degree at least one. Require that the graph obtained by adding uv, when absent, has total deficit at most two, and that the truncated deficit away from the two roots is at most two. In the uses below in which both roots are deleted from the count altogether, their degrees will be at least two.

* There is a simple u,v path in F of length \(P-1\), \(P\in\mathcal P\). If adjacent take that edge. Otherwise add it. Any dyadic must use the new edge.
* If u,v are nonadjacent and have degree sum at least three, there is also a path of length \(P'\in\mathcal P\). A common neighbor gives length two. In its absence identify u,v. The merger is simple of degree at least three. All other degrees are unchanged. A forced dyadic switches between the two old neighborhoods and opens to a path at exactly its own length.
* More generally the identification works whenever its actual deficit is at most two. For adjacent roots with no common neighbor delete the loop and check the merged degree \(d(u)+d(v)-2\). Both degrees equal to two with two further bivalents do **not** meet the test.

The deficit test permits a leaf because one may remove it, decreasing the total deficit by at least one. Pruning cannot exhaust a nonempty graph under this bound, since the final singleton would have deficit three. In the applications where pruning occurs, a dyadic in the pruned graph is still in the comparison. No correction of an odd or even price by changing the exponent is assumed.

## The two caps

At a two-vertex separator with both sides nonsingleton, denote the paid caps by A,B, with ports \(s,a_1,a_2\) and \(t,b_1,b_2\). Use disjoint copies before making any indicated identifications. Each cap has minimum degree two with exactly its three ports bivalent. All remaining sites have degree at least three. The three-port apex completion is 3-connected. The actual crossing is one of the following, up to order.

| Total c | Two connector lengths | Other incidence |
|---|---|---|
| 0 | 0,0 | none |
| 1 | 0,1 | none |
| 2 | 1,1 | none |
| 4 | 2,2 | one edge joining the two connector interiors |

A zero connector identifies its endpoints. Denote the internal a-pair and b-pair path menus by X,Y. Then
\[
        |A|+|B|+c-2=M,\qquad (X+Y+c)\cap\mathcal D=\varnothing.       \tag{1}
\]
For \(c=4\), also \(X+3\) and \(Y+3\) miss every dyadic. The identities follow by taking the indicated simple paths with the two connectors, or with the two attaching edges and the internal cross-edge. The cap paths in (1) have disjoint interiors, including when both pairs of ends are identified.

### Free changes of the matching

For each permutation \(\pi\) of the two B endpoints, join \(a_i\) to \(b_{\pi(i)}\) with the indicated lengths. At total one assign the zero connector to **either** position. Every resulting graph is dyadic-free of order M, with the same edge count and exactly s,t bivalent.

For zero total the two seam vertices were nonadjacent, so neither cap has a direct edge between them. There is no duplicate in the identifications. The mixed case has only one identification. For totals below four every crossing cycle uses the two connectors once each. With one common site and one link a cycle must use the link and pass through the common site. With two common sites it must pass once between them in each side. In the ladder at total four a cycle meeting both caps uses two through paths between the two connector sites and cannot also use their joining edge. A cycle meeting just one cap and the connector sites requires the extra three-edge return. These are exactly the excluded lengths. No use of the virtual apex is involved.

At M the two bivalents are nonadjacent with cubic neighbors, and no two high sites can be adjacent, by edge deletion. These properties apply anew after every matching change. In particular for \(c=0,1\) neither s nor t is adjacent to an own seam port. Each seam port can be made shared, hence of degree four. Every neighbor other than the other seam port must be cubic within its own cap. The next comparison will exclude even adjacency of the two seam ports.

### Additional individual cap prices

For either cap C, every port pair has a \(P-1\) path and a \(P'\) path, possibly at different powers in \(\mathcal P\). In the adjacent case the merger with no common neighbor has degree two, still leaving only one further bivalent. A common neighbor already gives price two. For each pair there is also a \(D-2\) path with \(D\in\mathcal D\), by adding a new bivalent at the pair. There is one other bivalent after this addition. The order is strictly below M. Indeed at \(c\ge1\) the opposite cap has at least three sites, giving at least two sites of room. At \(c=0\) the opposite cap cannot be a triangle by nonadjacency of its seam ports.

For \(c=1\) the two seam ports cannot be adjacent in either cap. If one cap had a unit turn, use a \(D-2\) turn in the other cap to close (1). For \(c=0\) they cannot have a common neighbor either, by exactly the same \(D-2\) test with a two-edge turn instead. These arguments use only the two actual caps.

For \(c=4\) the seam turns X,Y separately also contain \(D-4\) for some dyadic D. Join two vertices of a fresh triangle to the two tested ports by one edge each, leaving the third new vertex and the cap's old spare bivalent. There is room since the opposite cap contributes at least three and \(c-2=2\). A forced dyadic must use both attaching edges. The possible new return prices are three and four and three is already forbidden by (1).

In any cap other than a triangle, no port can have two port neighbors. Otherwise deleting the three ports leaves a nonempty proper set of deficit at most two, since at most two edges from these three vertices go to the rest. A triangle of ports already fills the whole connected cap. Consequently for an arbitrary port x in a nontriangle cap one can delete x and prune any new leaf. For example, if neither of its two neighbors is a port, deleting x alone leaves at most four deficits. The other two ports u,v then still have a \(P-1\) path avoiding x and, if nonadjacent, a \(P'\) path avoiding x. This follows by the first rule without needing a new bivalent.

## Two prescribed directions at the old defects

Fix \(u\in N_A(s)\) and \(v\in N_B(t)\). First assume both lie strictly off the seam ports. They are distinct and nonadjacent in **all** of the matching changes. In every resulting graph delete s,t. The neighbors of the two deleted sites are four distinct cubic sites, each now bivalent. In particular s and t cannot have a common neighbor. At zero or one total neither can see a shared port. At two or four the old defects have neighbors in the two disjoint caps.

Apply the first rule to u,v in this deletion. Both of the other two exposed sites may remain bivalent. Appending the two prescribed edges yields actual s,t prices
\[
                            P+1,\qquad P'+2 .                  \tag{2}
\]
These are independent existence statements, with both first and last edges prescribed. For the second, a common neighbor yields \(P'=2\), while for the first \(P\ge4\) under nonadjacency.

Here is a consequence that retains **which seam position** is used. For each \(i,j\in\{1,2\}\), let \(U_i\) be the internal s,\(a_i\) prices in A beginning with su, and \(V_j\) the t,\(b_j\) prices in B beginning with tv. A visit to the other seam port inside the cap is allowed, subject to the no-repeat condition at a shared vertex. For an ordered pair \((i,j)\) and price w assigned to that crossing, restrict \(U_i+V_j\) to realizations for which the two paths do not both visit the unused seam port if the other connector is zero. Call this set \(C_{ij}(w)\). Otherwise all sums are allowed. For \(c=4\) and a cross-edge transit use all sums.

For \(c=0,1,2\), and each \(k=1,2\), every permutation \(\pi\) and allowed vector w satisfies
\[
  \exists i\quad
  \big(C_{i,\pi(i)}(w_i)+w_i-k\big)\cap\mathcal P\ne\varnothing .       \tag{3}
\]
Indeed the prescribed s,t paths in (2) cross between the caps exactly once. With disjoint caps the number of crossings is odd and cannot exceed two. In a zero connector count a change of side at the shared vertex as a crossing. Switching twice would end in A again and no third switch is possible. A shared vertex can also be visited inside just one cap without switching, which explains the stated exclusion. Conversely each eligible sum gives a simple path. The matching changes use the same two port roles and price sets, so (3) holds for all of them.

For the even cases \(c=0,2\), each of the two \(2\times2\) Boolean matrices
\[
              \left[\big(C_{ij}(c/2)+c/2-k\big)\cap\mathcal P
                     \ne\varnothing\right]_{i,j=1}^2
\]
has a full row or a full column. Indeed it must hit both permutations. For \(c=1\), on each diagonal pair of cells, a miss at w zero forces a hit at w one in the other cell, and a miss at w one forces a hit at w zero there. A hit in one cell at w zero and k one is also the same price test as at w one and k two, except that the latter requires privacy at a shared vertex. It is the latter test that implies the former.

At \(c=4\), use \(C_{ij}=U_i+V_j\). An s,t path uses either one of the interior connector sites for a transit of price two, or both together with the cross-edge for a transit of price three. For each permutation one of the cells \((i,\pi(i))\) must hit at w two or an off-permutation cell must hit at w three, for each k separately. The same paths need not supply the two hits.

These tests also apply when one or both prescribed neighbors are seam ports if those neighbors remain distinct and nonadjacent for the permutations considered. Adjacency can arise for a direct matched seam at \(c=2\). The \(P+1\) test then still holds with \(P=2\). No blanket \(P'+2\) assertion is made for such a choice. With \(c=0,1\) all four choices of the two prescribed directions are available. With \(c=4\) they are available too since the caps are disjoint without a direct join. With \(c=2\) each nontriangle cap has a nonseam neighbor of its spare. Both caps cannot be triangles, since then (1) would give four.

## Deleted connectors and preserved prices

Let \(U_i^*,V_j^*\) be the s,\(a_i\) and t,\(b_j\) menus in their caps **without** first-edge restrictions. The following comparison uses the spare contacts together, leaving a budget for further deletions.

In the original K or any matching change, identify s,t. Their disjoint neighborhoods give a new site of degree four, every other vertex has degree at least three, and the order is \(M-1\). Delete any one edge, or any two edges whose deletion costs at most two units of truncated deficit. A dyadic still exists. It must use the identification with one incidence on each side and hence opens to a physical s,t path of dyadic length avoiding the deleted edges. Likewise one can delete any collection of vertices and edges away from the identification whose resulting deficit is at most two, provided the result is nonempty. The same comparison and opening apply. In particular the following conclusions hold.

* At \(c=2\) remove the unused direct seam. Every cell \(U_i^*+V_j^*+1\) contains a dyadic, by choosing the matching. At \(c=1\) remove the direct seam, giving a dyadic in \(U_i^*+V_j^*\) for every possible shared pair.
* At \(c=0\) delete any one incident edge at each of the two different shared sites, choosing distinct deleted edges. The degree-four sites stay at least cubic and the other ends cost at most one each. Thus a physical dyadic s,t passage exists against **each prescribed pair of blocked incidences**. This applies to the actual occurrences, including at a repeated choice of portal roles.
* At \(c=4\) delete the edge joining the two interior connector sites, or either one of the four attaching edges. Every such deletion still leaves an s,t dyadic path. When deleting the cross-edge this path must use a direct two-edge transit of the ladder.

The last argument uses the original seam costs, including any paid zero. It does not turn a folded walk into a simple cycle without the two actual preimages at the identification.

## Two different prices avoiding a specified site

Let v be any cubic neighbor of a high vertex in K, other than s,t. Both a price \(D\) and a price \(D'-1\), \(D,D'\in\mathcal D\), occur between s,t avoiding v. For the first use the identification above and delete v. Its degree is three since no common neighbor of s,t exists, and at least one of its three neighbors still has degree at least three after deletion. For the second add st instead of identifying, then delete v. The order is \(M-1\) and the total deficit is at most two since at most two of the three neighbors lose a necessary incidence. A forced dyadic must use st. Neither proof needs paths for the two exponents to coincide. The same argument works for any set of deleted sites off s,t if the respective graph after deletion has actual deficit at most two.

For \(c=0\) fix any internal vertex of a cap adjacent to a seam port. It is cubic and has a high neighbor in every matching change. In (3) omit the first-edge restrictions, require both paths to avoid this site, and take \(k=0,-1\), using \(\mathcal D\) instead of \(\mathcal P\). Both matrices must again contain a full row or a full column. For \(c=1\) fix which port in that cap is shared before applying the same test to one of its internal neighbors. Both choices of the opposite shared port still have to pass. This allows avoidance of an actual site rather than just one of its incident edges.

## Passing demands to other port pairs

The unused ports in the following construction need not be s,t. Choose any two of the three ports on each cap, with respective path sets U,V. Then
\[
          (U+V+j)\cap\mathcal D\ne\varnothing
              \qquad (j\in\{0,1,2\},\ j<c).                   \tag{4}
\]
Use j single edges and \(2-j\) identifications to join the chosen pairs across disjoint copies. The order is \(M-c+j\) and there are just two bivalents. A direct edge doubled in the double identification is kept once. Its two ends still have degree at least three, and a cycle containing that edge would stay within one cap. All other crossing cycles use one genuine path from each cap and the stated cost.

There is a different test at **three** joined pairs. Match all three ports by any permutation. Assign the three links lengths \(\lambda_i\in\{0,1,2\}\), with at most two links of length two and total \(w\le c\). Give every length-two link its own fresh internal vertex. The new graph has order
\[
                      |A|+|B|-3+w=M-1-c+w .
\]
A zero link merges two ports and a unit link uses a real new edge. Duplicate edges between zero links are suppressed. At most one incidence can be lost at any merged vertex. A duplicate on both incident edges would give one port two port neighbors in each cap, requiring both to be triangles. At total four a triangle would already close with the three-edge return, and the other totals have excluded the double triangle. Hence only the length-two links introduce bivalents. This graph is simple and strictly smaller than K.

Every forced dyadic switches sides exactly twice. A cycle cannot switch three times, and revisiting a shared vertex or link is forbidden. A duplicate retained edge between two shared sites may be assigned to either cap and any resulting one-side cycle would be old. Thus for some two matched pairs i,j the corresponding cap-to-cap turn prices have a sum in
\[
                              \mathcal D-\lambda_i-\lambda_j .      \tag{5}
\]
If the omitted third link is a zero link, the two turns cannot both visit its shared vertex internally. In particular at \(c=0\), (4) is empty but (5) applies to every permutation with all three costs zero. Index an array by the omitted port on each side and mark a cell if it has a zero-shift dyadic sum with the prescribed shared-site restriction. Every permutation of its three columns must hit the marked array. Equivalently it contains a full row, a full column or a full two-by-two rectangle, by the three-element matching test on the unmarked cells. The actual original turn cell fails at zero shift by (1). This is a constraint on turns involving the old defects.

## What this does not prove

Nothing here aligns the dyadic exponents of two separate marker or direction tests. Sums of cap menu elements are used only across disjoint physical interiors or with the explicit shared-site condition. The price and blocked-incidence conditions are necessary at a finite M. They are not established for a mere inclusion-minimal induced low-deficit set if it lacks the order comparison with M.


### Arithmetic control

Separate price tests on X,Y alone still allow complete scale separation. For \(r=16,128\) put \(L(r)=\{r-4,r-2,r-1,r,r+1,2r+2\}\). Take \(X=L(16)\) and \(Y=L(128)\cup\{116-j:0\le j\le2,\ j<c\}\). These abstract menus give each individual price type above, meet (4) for the seam turns and miss (1) at the actual shift for each \(c=0,1,2,4\). At four they also avoid the individual three-edge returns. Indeed the added prices force 128 at each lower tested shift using 12 in X. At the actual shift every sum with the lower Y prices lies strictly between 128 and 256 and those with 258 lie strictly between 256 and 512. These are arithmetic examples only. They do not test the prescribed directions, old-defect turns or the possibility of realizing either menu as a cap.

The companion check_seam_prices.py compares path and cycle formulas with independent simple enumerations on two small synthetic cap shapes. The checks include shared-port privacy, orientation of both prescribed edges, the fourth-cost cross-edge and three joined pairs. Test graphs are permitted to contain dyadic cycles. They test local identities and carry no claim of counterexamples.
