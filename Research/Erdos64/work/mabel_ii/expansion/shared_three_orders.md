# A polynomial path lower bound from a tree of three-contact regions

2 January 2027 UTC. This is a finite statement about **one** simple 3-connected graph F. It has no degree bound, incidence bound or minimum hypothesis. In particular it handles very uneven branching by orders, including long runs of a single large child. The gain comes from adding the median prices of **any two** specified deep regions in separate branches on one passage several levels up. The enclosing regions exclude the three-edge-cut exception.

## 1. The statement

A region R is a nonempty connected open vertex set with exactly three distinct outside neighbors, called contacts. A proper passage in R has two different contacts as ends and a nonempty interior wholly in R. For a contact pair take the largest length of such a passage. Write \(b(R)\) for the **median** of its three pair maxima. Every edge may be given a real weight at least one and length means total weight. All three maxima exist by connectivity. In particular \(b(R)\ge2\).

Take any finite rooted tree of regions in which

* a child D of R satisfies \(D\cup N_{\rm out}(D)\subseteq R\),
* the open sets of siblings are disjoint.

Sibling contact sets can intersect and there is no assumption about edges between siblings. There is no restriction on contact incidence multiplicities. Let \(k\ge2\) bound the number of children, \(d=\log_2 k\), and \(L=\max_R b(R)\) over tree nodes. For t nodes we have
\[
                   \boxed{\quad t\ \le\ 2k L^{4d}.\quad}             \tag{1}
\]
In particular a binary tree, however unbalanced, gives a simple path of length at least \((t/4)^{1/4}\). This path is a proper passage of an actual region. Furthermore the witnessing node for L has passages of length at least L at two different pairs, with the choices understood separately.

For example, if a tree covers m sites at its root with at most s sites of each region left outside all its children, then \(m\le2ks L^{4d}\). For k bounded this includes shells of subpower size in m. More generally, k can vary in (1). Applied to a genuine rigid skeleton, each link weight may be a true achievable price of a private expansion in the original graph. A simple skeleton passage lifts by independent substitution, so the same path lower bound holds physically.

## 2. Compressing a child even with arbitrary repeated incidences

Here is the only compression we will use. Suppose that A is a region and the exterior beyond its three contacts has at least three vertices. Contract A to a center a, reducing repeated edges to single edges. Suppress each contact having exactly one neighbor outside A, replacing the path from a through this contact to that neighbor by an edge. The resulting graph is simple and 3-connected.

For detail, any component of \(F-A\) containing a vertex other than a contact must contain all three contacts. Otherwise deleting at most two contacts isolates its noncontacts from A. Thus \(F-A\) is connected. A contact with exactly one neighbor outside A has that neighbor **off the contact list**. Otherwise deleting the other two contacts would separate A and this contact from the exterior. Two such singly attached contacts cannot have the same outside neighbor, since deleting it and the third contact would separate them and A from surviving exterior vertices. Thus all suppressions are unambiguous and leave three different neighbors of a. In particular the three edges at a still correspond to the three different original contacts.

For deletions of at most two surviving vertices avoiding a, use connectivity in F followed by contraction and suppression. A suppressed vertex on a connecting simple path after contraction must have both its neighbors present if it is used internally. If a is deleted, also allow deletion of one other surviving vertex v. In \(F-A-v\) each component with a noncontact contains at least two contacts, by deleting v and otherwise the single available contact. Thus there is exactly one such component. Any other component consists of a single contact whose only neighbor outside A was v, and this contact has already been suppressed. Suppressed contacts are leaves in \(F-A\), so their removal cannot break the surviving noncontact component. With just a deleted use connectivity of \(F-A\). This proves the claim.

For a passage traversing a between two of its neighbors, restore the indicated two contacts, their unique outside edges if suppressed and **any** proper passage on this pair in A. Unused unsuppressed contacts may occur elsewhere on the path. The restoration does not meet them. Unused suppressed contacts occur nowhere.

We shall compress at most two A's. Each lies at least two steps below its own region C in the tree, so A, its contacts and all neighbors of those contacts lie in C. Each compression changes only edges within its own C. The C's are disjoint, so the operations can be done successively. Connectivity of each modified C, its three contacts and all edges exiting C are preserved. In the uses below there are ample outside vertices, including the three contacts of C.

## 3. Exposing two chosen edges at an arbitrary first contact

Take tree steps \(U\supset W\supset C_1,C_2\) as in §1, with \(C_1,C_2\) siblings. Let x be any contact of U and call the others y,z. Mark one edge \(f_i\) **inside each** \(C_i\). We claim that some proper passage from x through U to y or z uses both edges. This is a purely unweighted assertion. It applies also **after** the compressions in §2, using the modified open sets.

First, all of W lies together in a nonbridge block B of
\[
                              J=F[U\cup\{x\}].
\]
Indeed W has at least two vertices since it includes both children. No vertex deletion in J can leave surviving vertices of W in two different components. For a deletion off W use connectivity of W. For a deletion h in W every component of \(F[W]-h\) must see at least two of the three contacts of W. Otherwise deleting h and at most one contact separates that component from the rest of F. Two components therefore share an available contact, and all contacts of W are in U. Consequently any two nonadjacent W sites have two internally disjoint paths in J by Menger. Also any W edge lies on a cycle in J. For the latter, if the edge is a bridge even in W, the two sides of W after the edge deletion each have to touch at least two contacts. Otherwise deleting the edge and one contact disconnects F, impossible since F minus a vertex is 2-connected. Use a common contact to bypass the edge. This covers the order-two case as well. The usual block tree now places W in a single nonbridge block, since different blocks along any connecting chain have a separating joint. Keep all induced edges there.

If x is in B take \(h=x\). Otherwise the component of \(J-B\) containing x attaches at a single site h of B. Call a vertex of B an exit if it is h, has a neighbor in \(\{y,z\}\), or has a neighbor in \(J-B\). Each exit other than h has an actual path to y or z with interior off B in U and avoiding the x component. In fact an attached component other than the x component has to see y or z, since otherwise deleting its unique joint separates it from F. Different components of \(J-B\) have separate interiors.

Add one fresh vertex v to B with one edge to each different exit. The resulting simple graph D is 3-connected. For deletions containing v use 2-connectivity of B. For two or fewer deletions in B each surviving component of B must contain a surviving exit or it would already be isolated in F. There is a surviving vertex off B, for example y. This proves the assertion. Neither \(C_i\) contains an exit, as all neighbors of its vertices lie in W, and \(x\notin W\).

Prescribe \(e=hv\) and \(f_1,f_2\). They are independent in D. Apply [the three independent edge criterion used in Astra](../../astra63/three_contact_marks.md#2-the-prescribed-edge-test). The possible exception, an edge cut of size three, cannot occur. Indeed in a 3-connected simple graph such a cut is minimal, so its edges cross a bipartition. Restrict the bipartition to \(C_1\) and its contacts, all in W. Only \(f_1\) can cross **among edges touching \(C_1\)**, since neither e nor \(f_2\) touches it. Both sides contain vertices of \(C_1\) by the endpoints of \(f_1\). Each must contain at least two different contacts of \(C_1\). Otherwise deleting the one available contact there and \(f_1\) separates its internal vertices from the opposite side in F. Again a vertex and an edge cannot disconnect F. This is impossible on three contacts.

Open the resulting simple cycle at v. It goes from h through B to one different exit and uses both marked edges. Prepend the actual x approach to h and append the exit path to y or z. Their interiors are disjoint from B and from each other. This is one simple proper passage with the prescribed start.

We also need the case of one marked edge \(f_1\) and an arbitrary marked vertex in \(C_2\). In D there is a cycle through two edges e and \(f_1\) and any vertex by [the two-edge and vertex lemma](../../astra63/three_contact_vertices.md#2-the-needed-skeleton-cycle). The same lift proves this case. With an edge in only one child and no second child required, the block proof still works when W contains that child and its contacts. Use any common cycle through e and \(f_1\).

## 4. Pair weights and the four-level accounting

Put
\[
 w(U)=\max\{b(R): R\text{ is U or below U}\},\qquad
 a(C)=\max\big(\{1\}\cup\{b(A): A\text{ is at least two steps below C}\}\big).
\]
For any nonroot W with parent U and different children \(C_i,C_j\),
\[
                        w(U)\ge b(U)\ge a(C_i)+a(C_j).            \tag{2}
\]
For a single child the same bound holds with the missing summand replaced by one.

To see this, for a summand above one choose its maximizing A and compress by §2. Among its three contact pairs at least two have price at least \(b(A)\). These two pairs have a common contact. Mark the center edge corresponding to this contact, inside the modified C. **Either** traversal through the marked edge at the center therefore restores at price at least \(b(A)\). Apply §3 at any chosen x. When a second summand is just one, use a marked vertex in that C, or omit this second mark in the single-child case. There is at least one edge outside the restored passage even with the second mark omitted, since x is outside U and the compression was wholly interior. If both summands are one, a proper passage always costs at least two. The simultaneous restorations in §2 are private. Thus for **each** input x one of its two proper pair maxima is at least the sum. The graph of qualifying pairs on three contacts has no isolated vertex and hence at least two edges. This gives (2).

For counting only, append a dummy leaf to each unary node, with \(a=1\). The enlarged tree has no unary nodes and still has at most k children at any node. At a nonroot internal node W with parent U give each child C the factor \(q_C=(a(C)/w(U))^d\). We have
\[
                                \sum_C q_C\le1 .                 \tag{3}
\]
Indeed the unpowered ratios sum to at most one on every pair by (2). If each is at most \(1/2\), use \(k=2^d\). If their largest is \(r\ge1/2\), use \(r^d+(k-1)(1-r)^d\le1\) by convexity on \([1/2,1]\). At the root give each child factor \(1/k\). The sum over leaves of the products of factors on their root paths is at most one by (3).

Consider a root path \(W_0,\ldots,W_s\) ending at a leaf. Write \(w_i=w(W_i)\) for real nodes, and put \(w_i=1\) on a dummy or beyond the path. Then
\[
       \prod_{j=1}^{s-1} \frac{a(W_{j+1})}{w(W_{j-1})}
            \ \ge\ \prod_{j=1}^{s-1}\frac{w_{j+3}}{w_{j-1}}
            \ \ge\ L^{-4}.
\]
The first inequality uses two additional steps below the chosen child if they are available. The second cancels all but four starting weights, each at most L. Thus every leaf has product at least \(1/(k L^{4d})\), also in the one-node tree. There are at most \(k L^{4d}\) leaves and fewer than twice that many total nodes. This proves (1).

## 5. Scope for a possible minimum

Use the guarded [subpower path conclusion](shared_damaged_paths.md) for a 2-connected X of true order \(u\le2N\) with \(u^{o(1)}\) actual low sites. In **any** one genuine rigid node of X, every bounded-branching hierarchy in §1 has \(u^{o(1)}\) nodes. Choose real minimum passages on all expanded edges, or any larger achievable individual prices. They have private interiors and no other skeleton sites, so the simple passage witnessing L lifts to a simple path in X. This use of (1) does not assume 3-connectivity of the physical ambient graph or minimality at a logical node. For example, at a rigid node of order at least \(u^\epsilon\), a hierarchy rooted on all but a subpower number of its sites must have some shell of order \(u^{\epsilon-o(1)}\) if branching is bounded.

There is no assertion that the graph admits such a decomposition. Large shells, unbounded branching and successive regions inheriting contact sites of their parents require other arguments. The proof does not price arbitrary passages through a two-cut outside a rigid node, and it does not give an absolute ceiling.

[Finite checks](shared_three_orders_check.py) and [receipt](shared_three_orders_check.txt) test the contractions, prescribed pairs, mixed-cut protection and tree estimate independently of the arithmetic inputs.
