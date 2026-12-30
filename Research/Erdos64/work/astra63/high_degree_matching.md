# Saturating adjacent high-degree vertices in a smaller graph

30 December 2026 UTC. A finite consequence of the two-step selection argument. The graph need not be a minimum, subcubic, or equipped with a polygon decomposition.

## Statement

Let F be a finite simple graph with no dyadic simple cycle and \(2|V(F)|<N_3\), where \(N_3\) is the least order of a dyadic-free graph of minimum degree three. Then F has a matching covering **every vertex of degree at least four**. More generally one may add to that target set any degree-three vertices provided each added vertex has at most one neighbor in the total target set.

In a dyadic-free triangle–pentagon assembly of order at most \(N_3\), this applies to the graph F of direct seams on the pentagons, by [the direct two-scale lift](pentagon_supplies.md#2-an-explicit-family-without-a-preassigned-certificate). The high sites are allowed to be adjacent in F. The order hypothesis for the general statement can equivalently be replaced by the absence of a smaller witness in each of the specific comparisons below.

## 1. A hereditary count on a cut

For \(X\subseteq V(F)\), write \(d_X(y)\) for the number of neighbors of y in X. Then
\[
              \sum_{y\notin X} \min\{2,(d_X(y)-1)_+\}\le 2|X|.
                                                               \tag{1}
\]
For each y with two neighbors in X keep both incidences. For each with more, choose any three. On its kept incidences impose even parity, giving respectively one and two independent binary variables. These groups of variables are disjoint. Take the product over the sites of X of
\[
               1+\sum_i z_i+\sum_{i<j}z_i z_j ,
\]
where the \(z_i\) are the corresponding local incidence bits. This has degree at most \(2|X|\). If (1) fails, every monomial misses a free variable, and summing over the cube gives zero in the binary field. The empty assignment contributed one, so there is a nonempty assignment with value one. The local polynomial excludes weights one and two.

At each used y pair its two selected incidences to make one edge on X. These have different ends. Two edges with the same ends would give a four-cycle of F because their interiors are distinct. Thus the new graph after dropping isolates is simple of minimum degree at least three and order at most \(|V(F)|\). By comparison it has a dyadic. Expansion along the selected two-step paths gives a simple dyadic cycle in F, impossible. This is a version of the [two-step Hall test](six_types.md#4-optional-choices-and-the-hall-condition) allowing both pairs and triples.

## 2. Many components cannot demand the same neighbors

No nonempty subgraph of F can have minimum degree two and at most one bivalent. If all vertices were full this follows by comparison directly. With one bivalent, join two disjoint copies at the bivalents by one bridge. The resulting full graph is still below \(N_3\). As a consequence any connected subgraph of order at least two has at least two sites of internal degree at most two. Indeed if there is just one and it is a leaf, deleting it leaves at most one bivalent and all other sites full. The other cases already violate the comparison.

Write U for the stated target set and fix any X. A component of \(F-X\) lying entirely in U contributes at least two to (1). A singleton has at least three X-neighbors. Otherwise use two distinct sites of internal degree at most two as just proved. At a high site at least two neighbors then lie in X. At one of the chosen degree-three targets there is at most one internal neighbor by the hypothesis on U, again leaving at least two in X. Thus
\[
                \#\{\text{components of }F-X\text{ inside U}\}
                               \ \le\ |X|.                         \tag{2}
\]
This counts components of both parities.

## 3. Completing the matching

To see explicitly why (2) suffices, adjoin a clique of \(|V(F)|+2\) new vertices, each adjacent to every vertex of F outside U and to no vertex in U. The total order is even. For a deletion of X from F and t auxiliary vertices, if the whole clique is deleted there are trivially at most \(|X|+t\) odd components. Otherwise all surviving clique vertices and every component of \(F-X\) meeting the nontarget sites are in one component. By (2) the number of odd components is at most \(|X|+1\). This suffices if \(t\ge1\). If \(t=0\), parity of the even total order reduces this bound to \(|X|\). [Tutte's theorem](https://iuuk.mff.cuni.cz/~ipenev/KGLectureNotes.pdf#page=156) now gives a perfect matching of the augmented graph. Its original edges cover U. The clique is used only in this matching argument and has no role in any dyadic lift.

In particular if F has maximum degree five, two successive applications to F and to the graph after removing the first matching give two disjoint matchings whose deletion leaves maximum degree at most three. This last fact alone does not give a physical comparison after removing two incidences at a pentagon. The required payment of the remaining turns is a separate issue.
