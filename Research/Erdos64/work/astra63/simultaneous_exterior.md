# One exterior that defeats every smaller replacement of a prescribed tree

This is a finite obstruction to an exterior-independent descent in [the exact one-defect reduction](terminal_comparison.md). It also tests arguments using only bounded terminal prices, even if the bound is chosen after the local patch. The two versions deliberately separate the full degree condition from global dyadic avoidance.

A dyadic is \(4,8,16,\ldots\). A one-defect graph is finite nonempty simple with minimum degree at least two and at most one bivalent. Let \(N\) be the least order of a dyadic-free one-defect graph, possibly infinity. No other minimum, numerical classification or limiting assumption is used.

## Statement

Choose a forest T of any positive finite number of trees, each with at least three leaves. Its leaves are distinct labeled contacts and its other sites are interior. Interior degrees are three, except for an optional single bivalent q. Let m be the total number of interior sites and k the total number of labels. Fix any integer \(W\ge m+k\). One example is the entire radius-r binary tree around a bivalent q with the next layer as labels, for arbitrary fixed \(r\ge1\). Other components can model any fixed number of separate cubic neighborhoods.

There is **one** finite simple exterior X for which \(T\cup X\) has no dyadic cycle and is 2-connected, the labels are bivalent in X and cubic in the union, and all other sites off T have degree two or three. The following statements hold together.

1. For each unordered pair of different labels \(i,j\) and each integer \(-W\le w\le W\) there is a simple path in X with
   \[
                         |P|+w=D
   \]
   for some dyadic D **if and only if** \(w\ne d_T(i,j)\). For different trees put \(d_T(i,j)=\infty\). The realizing path is private from every label other than its ends, though paths from different tests need not be disjoint. The exponent is unique for each allowed triple. For each fixed pair one may prescribe **any partition of its allowed shifts**. Shifts in a part use the same D and different parts over all pairs use distinct D's, which can be made arbitrarily large.
2. For any two or more vertex-disjoint paths in X joining pairs of distinct labels, **no** addition in \([-W,W]\) to the sum of their lengths makes a dyadic.
3. Replace T by an arbitrary simple graph F on **fewer than m interior sites** meeting X only at the labels. Allow any number of incidences at the labels, edges joining them, and omitted labels. Require the interior sites to have degree at least two, and the total number of interior bivalents and omitted labels to be at most one. Then the replacement **always** has a dyadic cycle via a single exterior route, with no assumption on N. Identifying any two labels also makes a dyadic, even if other labels are identified too.
4. Alternatively one can make **every site cubic** except precisely the designated q if present. If q is present, suppressing q gives a simple 3-connected cubic graph. Without q the full graph is 3-connected. Given any requested finite threshold M, the graph can be made free of dyadics through a finite threshold \(L\ge M\) encompassing **all** the tested prices. All smaller replacements still create dyadics at most L. Statements 1 and 2 then concern dyadic hits through L. This full-degree version deliberately has a dyadic above L.

These statements do not exhibit a counterexample to Erdős–Gyárfás. The first version allows extra bivalents in X. The second satisfies the degree condition but only local dyadic avoidance. In either case the comparisons are simultaneous over **every** smaller patch on this same boundary, including a patch chosen in response to the actual exterior. Neither an exterior containing no extra bivalents and no dyadic anywhere nor an actual one-defect minimum is ruled out.

## A single reservoir of exact returns

List all allowed triples, and let b be their number. For each pair partition its allowed shifts as prescribed. Call each part a group. At each label i grow a rooted binary tree of branching two, with one final leaf for each group involving i. The root is i. There are at least two groups there, one for each other label. A full binary tree with any specified number of leaves is obtained by repeatedly splitting a leaf.

A group on i,j has one assigned leaf at each of i,j. From each assigned leaf run a fresh path of length \(2W+2\) to a new root. At the two new roots use **identical** rooted binary trees, with one leaf per shift of this group, in the same positions in the two trees. A single leaf is allowed and then is the new root itself. The union of all these trees and T is a forest A of order n. Each label now has exactly three incidences. The final leaves are currently of degree one.

For a triple \(h=(i,j,w_h)\), join its assigned leaves by a path with fresh interior of length
\[
           D_h-w_h-r_{ih}-r_{jh},
\]
where the r's are distances from the original labels i,j to the assigned leaves, including the full stems. Take one power per group, so each \(D_h\) is the power of its group. Take successive group powers at least eight times the previous one. Make the first greater than
\[
                8\big(b(W+2n)+n+W+10\big).
\]
Use each leaf once. All added lengths are positive, indeed greater than two. Let X comprise the rooted trees and these private paths, with the edges of T omitted. Constructions of separated prices in [the exterior test](finite_descent.md) and [the two-row obstruction](terminal_comparison.md#a-uniform-obstruction-to-bounded-switches) motivated this choice. The indices here include all pairs and all allowed shifts at once.

The network between the two new roots of a group is a parallel pair of smaller such networks with one edge at each end, recursively down to single private paths. Thus any route from one of these roots to the other takes exactly one private path. A cycle entirely within this network uses exactly two. This follows by induction because the two branches meet only at their ends. For the cycle with shifts u and v the length is
\[
                 2D-u-v-2(h_i+h_j),
\]
where \(h_i,h_j\) are the distances from the two labels to the last common ancestors of the respective pair of leaves. Both are at least \(2W+2\). Thus the length is strictly below \(2D\), and it exceeds D by the size choice.

Any other simple cycle or system of disjoint label-to-label paths uses at most one private path per group, since using a group requires both of its roots. When at least two groups are used, the resulting total length, even after a change bounded in magnitude by W, lies strictly between the largest used \(D_h\) and twice that power. Indeed the other principal powers sum to at most \(D_h/7\) and at least the smallest power, and the total absolute error is at most \(b(W+2n)+n+W\). This also handles paths that traverse unused labels.

The graph A has no cycle. With just one private path, a cycle is possible only when both labels lie in one old component, and then has length \(D_h-w_h+d_T(i,j)\). This is different from \(D_h\) and between its half and its double. In X any single label path needs at least one private path. With just one it must use precisely the two assigned root-to-leaf paths, giving \(D_h-w_h\). Another shift in the tested range cannot hit any other dyadic. A disjoint system joining at least two pairs needs at least two private paths, giving the second conclusion.

For connectivity, first represent each group by a single edge between the originally assigned leaves at i and j, ignoring the added stems and the two identical trees. Deleting a site of T other than a label leaves each resulting part with an intact label. These are mutually connected by group edges. If the deletion is at label i or within its rooted tree, all other rooted trees are still mutually connected by their group edges. Every detached branch descending from the deletion has a group edge leading to a different rooted tree. The part toward i, if present, remains attached through the old tree to another label. This proves 2-connectivity of this first representation. Each replacement for a group edge has every site on a simple path between its two attachments. Replacing an edge this way preserves 2-connectivity. On deleting a new site, the old ends remain connected by a path avoiding that edge, and each surviving new site reaches at least one end. On deleting an old end, every new site reaches the other end.

## Why the same exterior defeats every smaller patch

Every simple path in F between distinct labels has length \(h\le m+k-2\). If this differs from the old distance, including when the old labels were disconnected, take the prescribed exterior path with \(w=h\). There is no issue with the F path using another label, since the prescribed exterior route does not visit that label. The two paths meet exactly at their endpoints, giving a physical dyadic. Identifying labels is defeated by the corresponding route at \(w=0\), with its two ends now equal and all internal sites distinct. No two labels have a common neighbor in X.

The [tree distance lemma](tree_rigidity.md#every-smaller-trivalent-tree-replacement-shortens-a-distance) guarantees a **shorter** path between some two labels, even for replacements with internal cycles and arbitrarily high degrees. This gives the claimed witness. A change of pairing in a cycle with several passages cannot remedy the failure at this single passage.

As a separate short check for the three-site defect patch \(s,q,t\) with the four contacts at the cubic sites \(s,t\), even the alternative block proof needs no hypothesis on N. Here \(m+k-1=6\). A simple square-free graph of order \(j\le6\) with minimum degree two and at most one bivalent would have
\[
          3j-2\ \le\ \sum_v\binom{\deg v}{2}\ \le\ \binom j2,
\]
impossible. The upper bound holds because no two vertices can have two common neighbors. Thus every eligible smaller replacement of this patch makes a tested dyadic. In particular the conclusion applies to every replacement of its three internal sites by zero, one or two sites, with no degree ceiling at those sites or at the four labels.

## Exact terminal consequence

In this three-site case let \(B=(T\cup X)-q\). Prescribe **both** the first edge from s, leading to i, and the last edge to t, from j. For \(|a|\le W-2\), the path test
\[
                         |P_{s,t}|=D+a
\]
succeeds exactly when \(a\ne-2\). In fact remove the prescribed first and last edges, giving an i,j path in X. Its required shift is \(2-a\) and the forbidden shift is four. For each such test the realizing exponent is unique. With singleton groups all the exponents differ. With one group per pair, **each prescribed pair of directions gives a full interval around one power with precisely the missing offset removed**. In particular both a predecessor and a successor of the missing length are present at that same scale. Thus arbitrarily many positive and negative offsets, with complete freedom on both incidences, coexist with the single missing offset. This is stronger than requiring several of those offsets separately with possible mismatches of exponent.

More generally in a single larger tree patch, for any two distinct interior sites x,y choose a leaf i in a direction at x away from y and one j at y away from x. These directions can be prescribed. Their two paths to the leaves are disjoint. Write c for their total length. For \(|a|\le W-c\), choose the exterior shift \(w=c-a\). Whenever \(a\ne-d_T(x,y)\), the corresponding single return gives an x,y path of length \(D+a\) entering and leaving in the specified directions. This statement gives witnesses, with no claim that every other path between arbitrary interior sites is excluded.

## Keeping the additional bivalents far away

In the globally dyadic-free version they may all be made farther than any prescribed distance R from the entire old patch, **without changing T or duplicating any tested exponent**. This also permits taking a large neighborhood before choosing which smaller patch to try.

To see this, append many extra singleton groups on each pair of labels, so that at each label the first binary tree has at least \(2^{R+1}\) leaves. Make that tree with every leaf at depth greater than R by starting with a complete binary tree of the required depth and splitting leaves as needed. Recompute b and n including these groups. For a new group of principal dyadic D, give its single complete label-to-label return price \(3D\) instead of \(D-w\), still subtracting the assigned root distances from its private path length. Use one ordering of all groups with consecutive powers growing by a factor of at least sixteen and the same first-power lower bound. These extra groups have no internal cycles.

With a largest ordinary group of power D the lower groups now contribute at most \(3D/15\), so the previous conclusions hold. With a largest extra group, even after the total error bound the result lies strictly between \(2D\) and \(4D\), which gives no new witness. All sites within radius R of T, except possibly q, are cubic. The roots of the first binary trees are the only attachments to T, and every initial route from those roots to any additional bivalent takes more than R steps.

## Restoring all degrees through any fixed threshold

Here are details to keep the finite and global conclusions separate. Let d be the number of bivalents in the construction other than q. By the path sizes \(d\ge5\). Take L greater than M, \(m+k\) and all \(D_h\). We need a finite simple d-regular 3-connected graph R of girth exceeding \(L+W\).

Take the finite ball of words in d involutory letters of reduced length at most \(L+W\), with no equal consecutive letters. For each letter pair a word with the reduction of appending that letter whenever both belong to the ball. Complete this partial involution by fixing all remaining points. In the finite permutation group generated by these d involutions, no nonempty reduced word of length at most \(L+W\) is the identity, by applying it in order at the empty word. The Cayley graph is simple, connected, d-regular, vertex-transitive and has the required girth.

Here is an elementary connectivity check. A connected finite vertex-transitive graph of this degree has no cutvertex, since some site is not a cutvertex. Suppose it has a two-vertex cut. Take a smallest nonempty A with two external neighbors and nonempty exterior C outside the closed neighborhood. Both separating sites have neighbors in C and A by 2-connectivity. Thus C also has exactly those two external neighbors, and \(|C|\ge|A|\ge d-1>2\).

For an automorphic copy B of A with exterior E, suppose A and B overlap. If C and E overlap, submodularity of \(f(S)=|N[S]|-|S|\) applied to A and B gives \(f(A\cap B)=2\). Indeed the intersection and union are both nonempty with nonempty exterior, hence have f at least two. Minimality gives \(A=B\). Submodularity follows from inclusion for the closed neighborhood of an intersection and equality for a union. If C and E are disjoint, A meets E and B meets C, since E and C each contain more than two sites. Apply the same argument to A and E. Their exteriors are C and B, so \(f(A\cap E)=2\). This time the intersection is proper in A because A meets B. This is impossible. Thus distinct copies of A are disjoint and by transitivity partition the vertices. Every vertex has the same positive number u of neighbors outside its own part. The \(u|A|\) incidences leaving A all reach its two external neighbors, which together can receive at most \(2u\), a contradiction. This proves the check.

Choose a shortest cycle of R of length g and a vertex z off it. Such a vertex exists because the cycle has no chord and \(d>2\). At z place the constructed graph \(T\cup X\) and assign its d bivalents other than q one incident R edge each. At every other vertex place a path on \(d-2\) sites, assigning two R edges to each endpoint and one to each internal site. Realize each R edge as a single link at its assigned sites. This is simple with the desired degrees.

A cycle using links projects to a nonempty closed trail of R, so has length at least g. The same holds for a path with ends in the z expansion using links, because all base edges in the trail are distinct. Hence even subtracting W cannot produce a dyadic at most L. The prescribed short witnesses and the degree-restored comparison conclusions all survive. The same argument works after deleting q when considering terminal paths. On the chosen shortest cycle of R one may assign its two incidences at any expanded site to the same endpoint or to consecutive sites. These independent choices realize any selected length from g to \(2g\) as one physical cycle. Choose a power of two. Thus the full-degree version explicitly contains a longer dyadic.

Finally, if q is present, suppress it in the z expansion for the connectivity check. Its neighbors were distinct and nonadjacent and this suppression preserves 2-connectivity. For example, deleting any other vertex leaves the contraction of a connected graph, and deleting a neighbor only removes a pendant q as well. In either version the sites of the z expansion without a link form a forest, all cubic there counting their neighbors that do have links. Each site with a link has at most one neighbor in this forest. Indeed the stems and private paths have more than two edges, and every old leaf where a stem starts now has degree two in the z expansion.

Delete at most two physical sites. The unaffected expansions are connected together by 3-connectivity of R. If two deletions are in the same path expansion, each surviving part has a link to the unaffected set. The same is true in the z expansion. A remaining component there without a link would be a tree on h cubic sites with \(h+2\) lost incidences. No deleted site can receive two of them, by acyclicity of the forest and the one-neighbor property for sites with links. This exceeds the two deletions. If there is just one deletion in each affected expansion, each surviving piece of a path has an old endpoint with two links. The z expansion stays connected with at least \(d-1\) links. At most one of these links per expansion can go to another affected expansion because R is simple. This proves 3-connectivity.

## Scope of the obstruction

This is a barrier to **all** comparisons confined to the selected tree sites with unchanged exterior and the stated label interface. It does not obstruct a move that uses the full exterior degrees and global dyadic avoidance together, a comparison on a nonlocal cyclic region, or a direct argument that never makes a smaller patch. In particular it cannot be used to infer that the missing \(D-2\) price fails at an actual one-defect minimum.


## Small verification

Run `python -B check_simultaneous_exterior.py` to check the exact route-length inequalities on the four-label patch with \(W=7\), using singleton, mixed and single-group-per-pair choices. The private paths are represented by their exact integer lengths. The script also checks every simple replacement on four labels and at most two fresh sites, allowing arbitrary label degrees. Among the 18,569 degree-eligible labeled graphs all have a shorter single passage. Of them 17,016 also have an internal square. The six label fusions are checked separately. This is a local identity check, with no attempt to search for an unrestricted counterexample.

For a small additional check, index the four labels as \(0,1\) on the first side and \(2,3\) on the second. On the 1,553 square-free replacements record all triples \((i,j,w)\) of label pairs with a simple passage w strictly shorter than the original. There are 39 inclusion-minimal lists. A minimum set of triples meeting each list has size nine, with four possible minimum sets. One is the six pairs at price one except \(1,3\), together with prices two and three at both \(0,2\) and \(1,3\). Each such triple can be answered by a private route of length \(D-w\). This calculation only minimizes the number of **shorter single-passage records** in this auxiliary covering test. Actual exteriors can also answer with longer or simultaneous passages. It does not give a lower bound on the number of such short prices in an actual minimum.

The [general test](universal_exterior.md) allows arbitrary cyclic patches and realizes all otherwise forbidden multi-passage tests simultaneously.
