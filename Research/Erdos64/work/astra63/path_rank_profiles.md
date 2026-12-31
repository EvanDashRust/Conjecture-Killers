# Local certificates using internal paths, unrestricted fields and actual projection ranks

31 December 2026 UTC. This is a stronger local obstruction than the full-length series version of [simultaneous cycle blocks](simultaneous_cycle_blocks.md). Its rank calculation uses arbitrary-degree graphs; the extra factors at internal turns need a restriction at high vertices. No order license is imposed. This is a necessary obstruction on a bounded block, not a proof of Erdős–Gyárfás.

## 1. A potential witness of low rank

On a finite simple graph G write
\[
        \lambda_G(T)=r(G)-r(G-E(T)),
             \qquad r(G)=|E|-|V|+c(G).
\]
For a family of edges this is the rank of the coordinate projection on the binary cycle space. Deletions retain isolated vertices. In particular the value on a fixed edge set cannot increase when the ambient graph is restricted to a subgraph still containing it.

Choose **any field of characteristic two**, and put \(u=1+t\). At every nonempty undirected simple path T with all **internal** sites of G-degree at most three allow an independent series
\[
                        f_T\in 1+u^{\lambda_G(T)}\, k[[u]] .
\]
Use 1 if \(\lambda_G(T)=0\), which cannot affect a path on a cycle. The endpoints need no degree condition. Length-one paths are the edge factors. On a simple cycle C define
\[
              V_C=\prod_{T\subset C} f_T,
          \qquad P_C(t)\equiv V_C\bmod u^{\lambda_G(C)},\quad
          \deg_t P_C\le\lambda_G(C),\quad P_C(0)=0.             \tag{1}
\]
The product uses proper paths, not the whole closed cycle. The polynomial exists uniquely by the truncation and single last coefficient of [the series proof](absolute_series_quota.md#1-formal-data). For a forbidden alternative call G **feasible** if some choice has
\[
                               2\deg P_C< |C|
                                        \quad\text{for all simple cycles C}. \tag{2}
\]
A finite test over a given field uses only finitely many coefficients, though the field itself has not been bounded.

Feasibility passes to subgraphs. If a path becomes newly eligible, or its rank becomes zero, use the constant 1 there. Every old factor affecting a surviving cycle still obeys the new rank condition. For the cycle itself, reducing precision cannot increase the degree, since the previous polynomial still fits the congruence and the new polynomial has minimum possible degree among all representatives with constant term zero.

## 2. The rank argument

For any edge-disjoint family of simple cycles, a permitted path lies entirely in one member or does not have all of its edges in their union. Indeed consecutive edges in that path meet where four selected incidences are impossible. Hence the initial product of the \(V_C\)'s on a family depends only on its even union U and equals \(\prod_{T\subseteq U} f_T\). This is why internal sites above degree three were not freely allowed.

Use [odd decomposition and the deletion identity](dyadic_slack_rank.md#2-the-deletion-identity). On a retained graph H obtained by deleting edges, use only the original permitted factors whose paths are still present. In summing over its even supports, expand \(f_T=1+(f_T-1)\). The term for any selection of paths can contribute only if requiring all their edges to be active cuts out an odd affine fiber of the binary cycle space. Thus the rank in H of the union of the chosen edge coordinates must be \(r(H)\). By subadditivity of rank and restriction from G,
\[
                     \sum_{\text{chosen }T}\lambda_G(T)\ge r(H).
\]
Therefore the series sum vanishes to order at least \(r(H)\). Replacing a cycle C by \(P_C\) costs at least \(\lambda_G(C)\) in vanishing order by (1). For simultaneous replacements in a family their summed costs cover the rank lost in deleting that family, again by subadditivity. Consequently
\[
                           (1+t)^{r(G)}\mid
               \sum_{\mathcal F}\prod_{C\in\mathcal F}P_C(t) ,
\]
where the sum is over edge-disjoint families. Under (2) this gives
\[
                     2r(G)\le\sum_v\lfloor d(v)/2\rfloor-1
\]
whenever G contains a cycle, by polynomial degree and the nonzero constant term. The same argument works on every subgraph. In particular no connected graph of minimum degree two with at most two bivalents is feasible.

Every feasible **dyadic-free** G satisfies \(|G|\le C d\), uniformly over fields, where d is its count of sites below degree three. Use the high-degree deletion and three-neighbor argument of [third window §3](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere), with the just-proved rank bound and exclusion of two-bivalent subgraphs in place of the corresponding window tests.

## 3. Actual ranks on the repeated supports

Consider a finite simple 2-connected U with distinct marked sites \(A'\subseteq V(U)\), \(|A'|\ge2\), and let H be U with a fresh site z adjacent just to those marks. Take a map \(\phi\) from \(A'\) onto a fixed nonempty set Y of exterior sites. Construct X with q disjoint copies of U, adding at each mark in every copy its edge to the specified \(\phi\)-image. This is just the physical repeated configuration from [the projection argument](simultaneous_cycle_blocks.md#3-repeating-the-entire-map-to-the-deleted-sites). All other edges are omitted. When \(|Y|=1\), H already occurs in X. Otherwise take \(q\ge4\), so every site of Y has degree above three and X is 2-connected.

For any edge set T in H remove the corresponding edges of one copy in X, treating the old z edges as its specified edges to Y. Every site of Y remains connected to all the others through a fresh copy. The components severed from Y in the altered copy are precisely the components of \(H-T\) missing z. Thus the rank loss is exactly \(\lambda_H(T)\). With deletions in two copies at once and any third copy unused, the corresponding losses add. In particular a doubled p-cycle made from the same z-cycle in two copies, using different image sites, has rank loss exactly **twice** that of the formal cycle in H. This assertion need not hold in an arbitrary union without the spare copy.

## 4. The transfer for paths

For every fixed U as above, if H is infeasible then X is infeasible for all sufficiently large q depending only on \(|U|\), **uniformly in the field and the image map**.

Suppose X has a feasible assignment. At each copy i give H its own induced assignment as follows. Use the corresponding factors on paths with z absent or one endpoint, and set all paths with z internal to have factor one. Every path of the former kinds still has valid internal degrees, since in U the degree at a site counting its possible selected exterior edge is unchanged. In addition the rank condition for its series agrees exactly by §3. This is a legitimate assignment on H.

If a violating simple cycle lies in U it gives the same violation in X. A z-cycle whose two marked tips have the same actual image also gives a true cycle there with the same product, since no eligible path can use this common image internally. Ranks again agree. So in every copy a violation must use a z-cycle with mark images distinct. Put \(\lambda=\lambda_H(C)\) and \(p=|C|\) for such an abstract cycle C. By (1), violation means
\[
                  [u^j]\frac{V_C}{1+u}\ne0
                 \quad\text{for some }\ \lfloor(p-1)/2\rfloor\le j<\lambda .       \tag{3}
\]
Indeed the quotient \(P_C/t\) has degree one less than \(P_C\). We use the power series expansion at u equal to zero, where t is a unit.

There are boundedly many cycle and index choices. Take q large enough to obtain more than \(2(|U|+1)\) copies with the same C and j. For such a copy let \(A_i\) be the product of all factors on permitted paths contained in its true lifted path from one image site to the other. This is congruent to the product used in H modulo \(u^\lambda\). All proper subpaths correspond to formal subpaths avoiding z internally. The only possible extra factor is on the **entire** path between different images, which would not be a simple path after identifying the images to z. Its own rank loss is exactly \(\lambda\) by §3, so it too preserves (3).

On two distinct such copies the double passage is a simple cycle with product \(A_iA_l\). No path in the product passes through an image site internally since those sites have degree above three. By §3 the required precision is \(2\lambda\). Thus in the matrix
\[
                   M_{il}=[u^{2j+1}]\,\frac{A_iA_l}{1+u}
\]
all off-diagonal entries are zero, since \(2j+1\ge p-1\), \(2j+1<2\lambda\), and the doubled cycle has degree below p under (2). Every diagonal entry is nonzero. It is the square of (3) since \(A_i^2/(1+u)=(1+u)(A_i/(1+u))^2\). The matrix has rank at most \(2j+2\), as its entries are one bilinear form on the first \(2j+2\) coefficients. This contradicts its size with nonzero diagonal, proving the transfer.

## 5. Bounded obstructions and a path incidence consequence

Use the [simultaneous block proof](simultaneous_cycle_blocks.md). Require the two physical windows of that note and infeasibility of (2) over **every** field of characteristic two in a single 2-connected subgraph. Then there are absolute \(B,C\) such that any finite simple dyadic-free graph G satisfies
\[
                    |G|\le C(d+|T|)
\]
if the edge set T meets every such subgraph of order at most B. In particular an edge-disjoint packing of bounded infeasible blocks is necessary at negligible low-site count, with no assumption that their primes, witnesses or fields are fixed in advance.

Here are the changes in full. A finite block missing an obstruction condition has order bounded by a constant times its low count, either by a window estimate or by §2. Each such block has at least three bivalents. Thus the same block tree calculation works. In the transfer at a fixed marked U, first take many copies with the identical map by all-pair projection. A window cycle in H becomes one actual window cycle in X with either the same length or double length. Infeasibility transfers by §§3–4, taking q sufficiently large. Thus if H had all the required properties, so would this bounded X. At a one-ended marked component, each finite subgraph after adding z lies in one such H, enlarging its finite base inside the original 2-connected component as in the simultaneous proof. If H lacks a window then its subgraph lacks that window. If it is feasible, every subgraph is feasible by restriction, including the change in ranks. This still gives the uniform low-site bound for each finite component of the exhaustion with z. No ambient labels need be transported. The unmarked proof uses only the block tree calculation and the exclusion of nonbridge blocks with at most two bivalents. This proves the stated consequence.

Here is a purely physical necessary configuration in each infeasible graph, independent of the limit arguments. There are an integer \(j\ge1\) and a nonempty family of **different** simple cycles C such that
\[
       j<\lambda_G(C),\qquad j<|C|\le2j+1,
\]
and every allowed path T with \(\lambda_G(T)\le j\) is contained in an even number of members of the family. In particular in a subcubic graph this includes every contiguous path of at most j edges.

Indeed work even just over the binary field. The constraints requesting (2) are
\[
                 [u^i]V_C/(1+u)=0,\qquad
             \lfloor(|C|-1)/2\rfloor\le i<\lambda_G(C).
\]
Assign the allowed coefficients of all \(f_T\) in increasing order. At step j all the new conditions are affine linear in the degree-j coefficients. A coefficient is free precisely from order \(\lambda_G(T)\) onward on the relevant paths. Its incidence in a row is just whether T lies in C, because the other constant terms are all one. An infeasible graph must encounter some inconsistent step. A nonempty set of rows summing to zero in the coefficient columns gives the asserted parity condition, with the length bound by \(\lambda_G(C)\le |C|\). There is no suggestion that the condition alone is sufficient to refute a proposed assignment at any given step.

For a dyadic-free graph of maximum degree three, steps one and two in this last conclusion are impossible. At one, any two distinct triangles sharing an edge give a square. At two the only lengths are three and five. A triangle and pentagon sharing a two-edge section would give a square from the remaining three-edge arc with the direct edge. In a pentagon indexed cyclically, the other pentagon required through the section from i to \(i+2\) must return by a three-edge path internally outside the first pentagon. There is no chord by square exclusion, and an additional edge shared at either end would give a square. Thus if \(y_i\) is the third neighbor of each pentagon site i, all edges \(y_i y_{i+2}\) are required. At distance two among the original sites any equal \(y\)'s would give a square. An equality \(y_i=y_{i+1}\) would require this same site to see the two original neighbors and both \(y_{i+2}\) and \(y_{i-1}\), distinct because the latter two indices are at circular distance two. With all \(y_i\) different the two five-cycles and five spokes give the octagon
\[
                       0,1,2,3,4,y_4,y_2,y_0,0.
\]
Thus \(j\ge3\).

## 6. A larger class of allowed factors, valid also at high vertices

There is a useful strengthening of the whole argument. Allow a nonempty set T of edges of a cycle whenever it has the following property in G:

> In every edge-disjoint family of simple cycles covering all of T, one member contains all of T.

This includes every earlier allowed path on a cycle. It can include disconnected subsets too. Impose the same order \(\lambda_G(T)\) on its series, and take in (1) the product over **all** these allowed sets in C. A factor on the entire circuit is harmless since its required order is already the precision. Admissibility persists under restriction. Section 2 is unchanged, since in every decomposition every selected T necessarily lies in a single member, independent of which cycle decomposition is used.

The transfer argument in §§3–4 also holds. We detail the modifications. Take q at least \(4+|E(H)|\) before making its later increase. If a set T on an abstract cycle of H has an allowed image in one copy of X, then T is allowed in H. Otherwise an edge-disjoint family in H separates its parts. Every member avoiding z or using z with two ends having the same image remains a cycle in this copy. Each remaining member using z gives a path between different image labels. Close that path using the same passage in a **fresh copy reserved for this member alone**. Every resulting cycle is simple, they are edge-disjoint, and they still separate T in X. This contradicts the assumed allowance there.

Thus on each allowed T of H use the factor from its image if allowed in X, and otherwise 1. For any cycle of H every allowed subset of its lifted edge list in one copy is now included in the product. The rank costs agree exactly by §3, and here even an entire lifted path can be treated by using the whole abstract cycle.

An allowed subset on the true doubled cycle between copies i and l cannot use edges from both copies. Indeed close the i passage with a third copy and the l passage with a fourth. These two physical cycles are edge-disjoint and would separate any such subset. It follows that the product on the doubled cycle is exactly \(A_i A_l\) as before. This time no degree restriction or precision loss at the image labels was needed. The same diagonal matrix proves the transfer. Consequently the bounded-obstruction conclusion of §5 holds for this larger factor class. Its necessary parity family now gives even occurrence of **every** allowed subset of rank at most j.

The need for edge-disjointness here is intentional. Two helper cycles using different copies are allowed to have a label site in common. They are used to test the definition of an allowed factor, not to claim one simple traversal through that label twice.

[Finite controls](check_path_rank_profiles.py) and [receipt](check_path_rank_profiles.txt) test rank addition on the repeated image construction, admissible factors and polynomial vanishing after deletions, as well as the diagonal coefficient identity in binary examples. The full field argument and the asymptotic projection are written proofs.
