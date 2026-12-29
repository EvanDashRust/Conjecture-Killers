# A degree-free cut for simultaneous three-start tests

This is a finite topological alternative to the [bounded-degree separator calculation](patch_fans.md#the-finite-separator-calculation). The cut is made in the graph and the linkage test is then recomputed. The result does not say the outside boundary of the entire union of all old near-minimizers is small. Those assertions are different at a high vertex.

## Statement

In a finite graph G let A be a set of targets. Write \(\lambda_G(W)\) for the maximum number of pairwise vertex-disjoint simple paths from distinct members of W to distinct members of A. Trivial paths and cuts meeting endpoints are allowed. Let X be any jointly linkable set of d starts, so \(\lambda_G(X)=d=|X|\).

There is **one set S of at most \(5d\) vertices** such that
\[
     \lambda_G(X\cup W)\le d+2
     \quad\Longrightarrow\quad
     \lambda_{G-S}(W-S)\le2                                    \tag{1}
\]
simultaneously for every W. The new targets are \(A-S\). No maximum degree, order comparison, graph connectivity or price condition is assumed. The finite construction below is given by unions of sets satisfying explicit inequalities.

Consequently for any family of sets \(W_i\), either one can choose k distinct indices, three starts per chosen set and disjoint links from all \(3k\) starts to A, or after setting aside fewer than k indices, a single cut of at most \(15(k-1)\) sites reduces every other start set to linkage at most two. Indeed choose a maximal subfamily of t jointly linkable triples and use their starts for X. For any unchosen set the left side of (1) holds by the [flow augmentation test](patch_fans.md#what-a-maximal-packing-covers). If the larger source set allowed \(d+3\) units, augment from the old X-flow three times, keeping every old source arc saturated. Thus all new starts come from the proposed set. One can include the chosen demands also by applying the same reasoning with a second copy of any index if repetitions are allowed. Without repetitions, one can instead delete a prescribed single center for each chosen demand in the centered application below. For **arbitrary** chosen sets the guarantee only concerns unchosen indices unless their sizes are also bounded and one separately pays to remove them.

## Normalization

For sets U disjoint from A put
\[
            f(U)=|N_G[U]\cup X|-|U|,\qquad
            f(U)-d=|\partial_G U-X|-|U\cap X|.
\]
Here \(\partial\) is the outside vertex boundary. This function is submodular and its minimum is d, by vertex Menger as in the cited calculation. The formula also permits sources in A. The boundary and \(X-N_G[U]\) separate X from A. Conversely for a separator, take the components of its complement meeting surviving starts. Their union avoids A and both charged sets lie in the separator.

Let \(R_0\) be the union of the minimizers. It too is a minimizer. Put
\[
               J=G-R_0,\qquad Y=(\partial_G R_0)\cup(X-R_0).
\]
Then \(|Y|=d\). In J write
\[
                 g(U)=|\partial_J U-Y|-|U\cap Y|
                      =f(R_0\cup U)-d
\]
for \(U\subseteq V(J)-A\). Every nonempty U has \(g(U)\ge1\) by maximality of \(R_0\). The function g is submodular, with \(g(\varnothing)=0\). The set \(R_0\) cannot reach a surviving target once Y has been deleted.

For a proposed W in (1) there is a U disjoint from A in J such that
\[
              g(U)+|W-(R_0\cup Y\cup N_J[U])|\le2.              \tag{2}
\]
Indeed take a minimizing side for \(X\cup W\) in G and enlarge it by \(R_0\). This cannot increase f by submodularity, nor can it increase the count of W outside the closed neighborhood and X. Remove \(R_0\) from the enlarged side to get U.

## Only a bounded number of relevant boundary sites

Take all inclusion-maximal sets \(B_i\) of cost \(g=1\) meeting Y. They are disjoint: intersecting ones have nonempty intersection of cost at least one, so their union has cost one. Write \(b=\#\{B_i\},\,\beta=\sum_i|B_i\cap Y|\), so \(b\le\beta\le d\). For each i put
\[
                    Z_i=\partial_J B_i-Y,\qquad
                    |Z_i|=1+|B_i\cap Y|.
\]
The \(Z_i\) are disjoint and miss the other \(B_j\). In fact a shared boundary vertex outside Y, or an outside-Y boundary vertex in another bag, would give \(g(B_i\cup B_j)\le1\) by the displayed cost formula, again contradicting maximality. This is where a high vertex in Y is treated differently from a high vertex outside Y.

Take the following further unions, omitting a union with no contributing set.

* For each \(y\in Y-\bigcup_i B_i\), take the union of all sets of cost at most two containing y.
* For each i and each \(z\in Z_i\), take the union of all sets of cost at most two containing \(B_i\cup\{z\}\).

In the first case no set containing y has cost one. In the second no set containing \(B_i\cup\{z\}\) has cost one. Thus in either case the intersection of two contributing sets has cost at least two, and submodularity gives cost two for the entire union. Let C be the union of all \(B_i\) and all these further unions. Start its construction with the bags. Adding a union in the second class increases g by at most one since the intersection already contains a nonempty bag. A union in the first class increases g by at most two. Hence
\[
                 g(C)\le b+(b+\beta)+2(d-\beta)
                         =2b+2d-\beta\le3d .
\]
Take \(S=Y\cup\partial_J C\). Then
\[
                 |S|\le d+g(C)+|C\cap Y|\le5d .
\]
Neither C nor \(R_0\) can reach a surviving target after this deletion. Every \(Z_i\) is in C or its boundary, so none of these sites can lie on a surviving path to a target.

## Verifying the residual test

Use (2). Enlarge U by every \(B_i\) it meets. Each enlargement cannot increase g since the intersection has cost at least one. The uncovered W count cannot increase either. If this U contains a Y site outside the bags, U lies in C by the first class of unions. If U contains \(B_i\) and any site of \(Z_i\), U lies in C by the second class. In either case \(N_J[U]\) is inaccessible or deleted, proving (1) by (2).

Otherwise all Y sites of U lie in its included bags, indexed by I. Its boundary outside Y contains the disjoint \(Z_i\) for \(i\in I\). Thus the number of boundary sites outside Y which can still reach A is at most
\[
              g(U)+|U\cap Y|-\sum_{i\in I}|Z_i|
                               =g(U)-|I|\le g(U).
\]
Every path starting in the closed neighborhood of U and reaching A uses one of these sites. Paths starting at the uncovered W sites cost at most the other summand in (2). This proves (1), including \(U=\varnothing\). The original \(R_0\) causes no shortcut because its whole boundary lies in Y.

## Centered tripods

Let T be any set of designated vertices outside A. A centered tripod has center \(v\in T\), three arms disjoint except at v, distinct feet in A and no other A visit. If there are at most p pairwise vertex-disjoint centered tripods, there is a set of at most \(48p\) vertices whose removal leaves **no** centered tripod. This is a marked-center variant of [the unprescribed tripod alternative in Pass 400](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-400.md).

Indeed use the sets \(W_v=N_G[v]\) and take a maximal jointly linkable family of triples on t distinct indices. Trim the links at their first A sites. For one triple, if a path contains v trim it to start there. Join the other starts to v by their edges. This is a true centered tripod. Across triples the only potential conflict is that the center of one lies on a link assigned to another. Each center points to at most one such other triple, so every induced conflict graph has at most as many edges as vertices. It is 2-degenerate, giving at least \(t/3\) triples with no such conflict. Therefore \(t\le3p\). Apply (1) with \(d=3t\), and delete also the t chosen centers. The total is at most \(16t\le48p\). A surviving centered tripod gives three links from its neighbors to A and would violate (1). An arbitrary path visiting a specified high site is not by itself a centered tripod.

## Scope

A vertex without a centered tripod can still belong to a two-contact component of arbitrarily large order. Each individual remaining off-A center can be separated from A by at most two **other** sites by the rooted fan version of Menger. The cut set S here may contain sites of A. One must recompute the return core after deletion before measuring residual degrees. The argument supplies neither arithmetic adjustments on the tripod arms nor an order bound on all the two-contact components.

The [finite check](check_three_start_cut.py) and [receipt](check_three_start_cut.txt) use independent exhaustive separator tests. No formal proof assistant result is asserted.
