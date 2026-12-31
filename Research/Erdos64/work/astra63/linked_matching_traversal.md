# A path through half an exterior matching at well-linked sites

31 December 2026 UTC. Finite graph lemma. No degree, price, girth or minimum-order assumptions. The transfer matrix in the argument is used solely to certify ordinary disjoint paths in the given graph. The consequence for [the short terminal cut](short_terminal_rank.md) concerns returns lying on the opposite side of a well-linked boundary.

## 1. Statement

Let B be a finite undirected graph. Let M consist of m pairwise vertex-disjoint paths with their two distinct ends each in B and their open interiors off B. Use only B and these chosen exterior paths, regarding a direct path as an additional distinguished edge if necessary. Let X be the \(2m\) tips. Assume X is node-well-linked in B, meaning any two disjoint equal-sized subsets can be joined there by as many mutually vertex-disjoint paths, with unspecified pairing. Then some simple path in \(B\cup M\), with **unspecified endpoints**, traverses at least
\[
                          \lfloor m/2\rfloor+1
\]
whole paths of M when \(m>0\).

More precisely, for \(S\subseteq M\) denote its tips by \(X_S\). Call S realizable if a simple path traverses every member of S and no other member of M, using only B besides the prescribed whole traversals. If a nonempty realizable S cannot be enlarged to any realizable \(S\cup\{j\}\), then
\[
 \text{a cut of at most } 2|S|-2 \text{ vertices in B separates }
               X_S\ \text{from}\ X_{M-S}.                     \tag{1}
\]
The cut can use tips. For an extension it therefore suffices to have \(2|S|-1\) vertex-disjoint paths in B from the used tips to the unused tips, even when full node-well-linkedness is unavailable. No particular order of the previous traversals is preserved.

## 2. A symbolic simple-path test

Compress each prescribed path to a distinguished edge. This keeps the tests equivalent, since the desired paths will use only the chosen edges on each open interior. Over the field of rational functions of independent commuting variables in characteristic two, give B a symmetric matrix K with an independent diagonal variable at each site and an independent edge variable in the two off-diagonal positions of each B edge. We can ignore multiple old edges. Invertibility follows from the diagonal monomial. Write \(Y=K^{-1}\). For a marked pair i write \(J_i\) for the matrix with just two ones, between its tips in both directions. Work with new commuting variables \(z_i\) subject to \(z_i^2=0\) and set
\[
                     W=K+\sum_{i\in M} z_i J_i .
\]
Then \(\det W=\det K\). Indeed terms with a permutation cycle of length at least three cancel against its reverse, and reciprocal edge products are squares, unaffected by the z variables. This applies to every principal submatrix.

For nonempty S the coefficient matrix of \(z_S=\prod_{i\in S} z_i\) in \(W^{-1}\) is nonzero exactly if S is realizable. To see this use an off-diagonal cofactor between u and v. Its terms consist of a simple directed u-to-v path and a permutation of the remaining sites, with the cofactor sign irrelevant. The latter part has no z contribution by the principal determinant rule. The diagonal cofactors have none either. Every simple u-to-v path using precisely the designated marked edges gives a monomial by taking all other sites as diagonal entries. This monomial cannot cancel. The ordinary path edges and the marked pairs determine its edge set, and squared ordinary-edge factors from the remaining determinant cannot appear in it. The path orientation is prescribed at u. This proves both directions, including when B already has an ordinary edge joining a designated pair.

By the finite expansion of the inverse, the same coefficient is \(Y P_S Y\), where
\[
    P_S=\sum_{(i_1,\ldots,i_s)}
           J_{i_1}Y J_{i_2}Y\cdots Y J_{i_s}
\]
sums over all orders of \(S\), \(s=|S|\). The matrix \(P_S\) is supported on \(X_S\) in both coordinates. It is symmetric by reversal. It has zero diagonal since for \(s\ge2\) the first and last factors concern disjoint pairs, and for \(s=1\) the single factor already has zero diagonal. Hence for realizable S its rank is at least two, as witnessed by a nonzero off-diagonal entry and its transpose.

## 3. An extension by one marked path

If \(j\notin S\), only orders beginning at j contribute to the row set \(X_j\) of \(P_{S\cup\{j\}}\). On the columns \(X_S\) this is just
\[
          J_j[X_j,X_j]\ Y[X_j,X_S]\ P_S[X_S,X_S].
\]
If no extension works, the left-hand coefficient matrix vanishes for every j. The leading two-by-two matrix is invertible. Thus \(Y[X_{M-S},X_S]\) has a kernel of dimension at least two. Its rank is at most \(2s-2\).

For completeness, any system of k mutually vertex-disjoint paths in B between these two tip sets gives rank at least k. Let U,V be their two k-site end sets. The complementary minor identity gives
\[
             \det Y[U,V]=\det K[\overline V,\overline U]/\det K .
\]
Alternatively this follows by solving for k coordinate right-hand sides in K and expanding determinants. The numerator is nonzero: use exactly the k paths in their prescribed direction and loops at all remaining vertices. This term uses ordinary edge variables only once. Its ordinary edge set forces the same paths and orientation between U and V, so it cannot cancel. By vertex Menger we obtain (1).

Start with any one designated edge and keep extending the set, changing the witnessing path whenever necessary. For \(s\le m/2\) full node-well-linkedness gives \(2s\) disjoint paths to the other tips. Hence the process cannot stop at such s. This proves §1.

## 4. Long outside paths at a well-linked boundary

Suppose the entire graph G has no simple path with more than \(C n\) edges. For any X node-well-linked in B, any vertex-disjoint list of proper X paths whose open interiors lie outside B and with lengths at least D has size at most \(2 C n/D\). Indeed apply §1 to their own tips. The disjointness of the entire marked paths and of the linking side from their interiors is required. In particular this is a genuine **order-free** restriction and allows all relative positions of the contacts in B.

For a separation of G into sides A and B meeting in X, suppose \(n=|X|=\Theta(M)\) in a qualified opening, and X is node-well-linked in B. Then there exists an \(o(n)\)-site separator of **A** which leaves every component with \(o(n)\) sites of X. The sites removed may include members of X. Take [the bounded path cut](short_terminal_rank.md) for X with sufficiently slowly diverging cutoff D and small parts. In A off that cut, group any collection of those parts into two sides. A disjoint linkage between the sides can be trimmed to proper X paths crossing the grouping. Each is of length greater than D and misses B on its open interior. The cardinality is \(o(n)\) by the preceding bound and the logical longest-path estimate. By Menger a cut of that order separates the grouping in A. Use binary strings to distinguish the parts and one such cut per bit. To avoid a growing logarithmic loss, for each fixed \(\epsilon>0\) first combine the small parts arbitrarily into \(O(1/\epsilon)\) supersets of size at most \(\epsilon n\). Use those fixed many bits, and only then let \(\epsilon\) decrease sufficiently slowly. This gives the claimed separator. Thus a linear boundary cannot be node-well-linked on one side and require linear cost even to balance on the other.

## 5. Scope of the test

Node-well-linkedness of X **in the whole graph** is not enough for the first statement if the marked interiors themselves are needed for the linkage. A fixed positive fractional rate on the B side alone is also insufficient without another condition. For instance take a clique on m centers. At each center put two private leaf neighbors, pair those two leaves by an exterior link, and let X consist of the leaves. In the graph before adding the links any terminal split has disjoint linkage at a fixed positive fraction: discard at most one of every two required leaves at a given center, or use an internal pair at a split center. Explicitly pair opposite leaves arbitrarily, route each through its one or two centers, and greedily retain a third since another chosen pair can conflict at each of its at most two centers. But a simple path after adding the exterior links can use at most two of them, since each belongs to a separate region behind one joint. This example is a control for the graph lemma and makes no claim on the qualified opening.

## 6. Sharpness of the cut and finite controls

The cut bound \(2s-2\) in (1) cannot generally be reduced. For \(s\ge2\) take the \(2s\) positions of a path carrying s marked edges at alternating steps, beginning and ending marked. At each of the \(2s-2\) internal positions add an ordinary edge to a private tip of one further private marked edge. Use no further edges. The original s marked edges can occur together only by traversing the path between its two leaves, so the set is not extendable. In the ordinary base the \(2s-2\) additional ordinary edges give disjoint linkage of exactly the indicated size, with the internal positions serving as a cut.

[Independent checks](check_linked_matching_traversal.py) and [output](check_linked_matching_traversal.txt) use actual simple paths and vertex cuts rather than matrix coefficients. The base graph runs exhaust all graphs on four sites with two marked pairs, five with two pairs, and six with three pairs, up to fixing the pair names. Sampled tests go through twelve sites. Open marked interiors may be suppressed, while an old edge at the same pair is kept separate. These checks and the series of tight examples do not certify the general theorem.
