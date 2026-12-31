# A cubic penalty for sparse signed terminal prices at one apex

31 December 2026 UTC. This uses [positive ladders](apex_positive_ladders.md) in the subquadratic-order regime. The inner estimate follows [the use of separate longest paths](automatic_service.md#7-separate-components-and-a-sparse-menu-without-deletion) and the fixed-price charging idea of the apex-tile rank argument. At the potential stopping case of many exact passages, the key here is to **join the new paths across the two old rails before counting images**.

## 1. The theorem

Take the setting of [positive ladders §1](apex_positive_ladders.md#1-setting-and-output), with \(V<N\) actual sites, deleted apex y, terminal maximum b, z low sites outside y measured before deletion, K the actual terminal savings, \(k=|K|-1,\ q=|3K-K|-1\). Suppose
\[
                        b\to\infty,\qquad z=o(b),\quad V=o(b^2).
\]
Then
\[
                q\ \gtrsim\
                     \frac{b^{4/3}}{V^{1/3}\log^{40}(2+b)} .     \tag{1}
\]
This is a signed cardinality bound, not an assertion about a single positive menu.

Suppose (1) fails along a sequence. Put \(L=\lceil\log_2(4+V)\rceil\), comparable to \(\log(2+b)\), and \(T=b/\max(1,q)\). Since \(V=o(b^2)\), the right side of (1) diverges, so the added unit is harmless. We have
\[
                  V=o(bT^3/L^{120}),\qquad T/L^{40}\to\infty   \tag{2}
\]
by \(V\ge b\). Take the ladders of the preceding result, with
\[
       D\ge T/(2L^{10}),\quad r\ge b/L^{16},\quad
       |H|\ll bL/T,\quad
       J\ll b/D+|H|\ll bL^{10}/T,                               \tag{3}
\]
where H is the label set including y, r counts the retained components W and J counts the ordered lists. The lists use disjoint physical rail subpaths, containing no H sites.

## 2. One inner problem per rung

Read the two rails in each list in their given common list order, one increasing along the original P and the other decreasing. Use the records W in alternation from the first rail to the second and back. At each use choose the **first** foot x on the incoming rail and the **last** foot u on the outgoing rail. Take a longest proper x,u path \(P_i\) through its W. Its length \(b_i\) is between \(D-2L^{10}\) and \(2D\). The terminal problem here consists of W and just its incidences to x and u, with no direct rail edge. Thus the path is longest for its prescribed ends there, and all its competing prices are proper. Write \(k_i\) for their excess cardinality.

We claim
\[
                        \sum_i k_i\ll D k .                     \tag{4}
\]
Indeed for each integer price at most \(2D\), keep one realizing passage per record if the price differs from its original P span. The selected passages are private off P, the left tips are distinct, and each costs this same price. Thus the [bounded-change count](short_path_changes.md#1-bounded-changes-at-distinct-positions) pays \(O(k)\) such passages. There was at most one excluded price per menu, as required. In particular we have not permitted a variable passage to visit other P contacts internally, irrespective of whether those sites would have been skipped in the original P traversal.

In each inner problem use its successful H fold, with all H ends at a single temporary apex but with fresh contacts distinct. Keep that apex for degrees and offers only. We now discard the incidences at all fresh feet other than x,u. In doing this also discard every component off \(P_i\) inside W having an incidence at such an extra foot. The cost on \(P_i\) is at most \(O(1+L^{10})\) marked sites, including x,u. Indeed any internal site of \(P_i\) with such an incidence or touching such a component has a route to an extra foot, internally in W and missing \(P_i\) otherwise. Prepend the segment to it from the chosen foot on the same side as that extra foot. This is a proper same-side passage of the original W and costs at most \(L^{10}\). Hence the site lies within \(L^{10}\) steps of that end. No remaining off-path site lost an incidence. All these are subgraphs of an already checked fold. In the final uses of the arms it is essential to undo each of these folds.

## 3. Long returns in the inner problems

Put
\[
                         A=\lfloor T/L^{25}\rfloor .
\]
In each retained inner problem, work without its apex. Let \(f_i\) count the distinct \(P_i\) sites touched by components off \(P_i\) having some proper \(P_i\)-return of cost greater than A. A proper return here has distinct \(P_i\) endpoints, with nonempty open part in that component. For every sufficiently small fixed \(\epsilon>0\) we show
\[
                             \sum f_i<\epsilon rD                 \tag{5}
\]
eventually.

Otherwise assign each counted site to one of the indicated components. By the [tree estimate](tree_normalization.md#an-ordinary-terminal-count) on \(P_i\), the assignments number at most four times the number of used components plus \(O(k_i)\). The total of these last errors is \(O(Dk)=o(rD)\) by (2)–(4). Keep one assignment per used component. At the assigned site there is a proper passage of price at least \(A/2\) by first hit on a long passage and taking its longer portion. Use a maximum such route starting at the assigned site, and fix the other end as well.

All these maxima are at most \(2D\) by longestness on \(P_i\). Select a dyadic class \([B,2B)\) with at least
\[
                            s\gtrsim_\epsilon rD/L
                                  \ge bD/L^{17}
\]
records, so \(B\ge A/4\). Let \(k_{ij}\) be the excess cardinality of the proper price menu at the two fixed \(P_i\) contacts in the selected component j. Applying (4)'s fixed-price argument **on each \(P_i\)**, separating the two orientations of the distinct assigned tips, gives
\[
                      \sum_{ij} k_{ij}\ll B\sum_i k_i\ll BDk .   \tag{6}
\]
Every inner substitution is an actual alternative in the corresponding proper x,u problem. We are not combining independent substitutions of different i on P.

Return to the original physical graph. Delete the set Z of all sites of P, y, all initial low sites and all sites of the \(P_i\). Its size is \(O(b+rD)=O(rD)\). The selected inner components are **different components** after this deletion. Indeed the W had no external contacts except P and y and no original marks. We omitted entire components off \(P_i\) if they saw extra fresh feet, never part of one. Each selected component therefore retains all its actual internal edges. On each selected maximum path remove its two end edges. The result is a longest path between its two new ends in this deleted component, having at least \(B-1\) sites for large instances. Its excess cardinality is at most \(k_{ij}\) by restoring the end edges.

Use [automatic service §7](automatic_service.md#7-separate-components-and-a-sparse-menu-without-deletion) on these separate longest paths, taking the fixed short-cycle threshold four. Its packing number is at most V by vertex disjointness. With \(A'=\lfloor T/L^{30}\rfloor\), this gives
\[
                 sB\ll A'(BDk+rD L)+V/A'.                     \tag{7}
\]
Here \(A'\to\infty\), and the first term divided by \(sB\) is
\[
                  O_\epsilon\left(A'L(k/r+L/B)\right)
                      =O_\epsilon\left(A'L^{27}/T\right)=o(1)
\]
by (2)–(3) and \(B\ge A/4\). Consequently
\[
                V\gtrsim_\epsilon A's B
                  \gtrsim_\epsilon b T^3/L^{82},
\]
contrary to (2). This proves (5).

## 4. Exact alternatives along the ordered lists

In each inner problem discard these long-return components and mark their \(f_i\) sites. Discard each chord of \(P_i\) and each remaining off-path component having any proper return of length different from its span on \(P_i\). This costs \(O(Ak_i)\) further sites on \(P_i\) by [the short-change argument](automatic_service.md#3-remove-short-changes). To recall it, components of foot span at most \(2A\) admit a greedy disjoint selection with a strict change each, so their feet cost \(O(Ak_i)\) by enlargement. On the rest assign sites and use a passage to the farther extreme from each assigned site. It costs at most A and strictly less than its span. Take one per used component, separating the two orientations of the assignment, and apply bounded changes for the A possible prices. The tree estimate covers the remaining assignments. Chords are paid directly at price one.

All remaining through lengths equal \(b_i\). Indeed on splitting at visits to \(P_i\), each step costs its coordinate displacement, so any through length is at least \(b_i\), and no larger by longestness. Retain the former folded-apex incidences of all surviving sites. All possible losses are at marked sites of \(P_i\). Writing a for the summed mark count on these paths, including their endpoints, gives
\[
           a\le \sum_i f_i+O(rL^{10}+A\textstyle\sum_i k_i)
                     =o(rD)
\]
by (2)–(5), since \(A k/r\ll L^{-9}\). Here (5) held for every fixed sufficiently small \(\epsilon\).

Apply [exact service](automatic_service.md#5-a-successful-window-supplies-a-rail-possibly-a-different-one) to each such exact system with its already successful apex fold. It uses just the full stars except at these marks on the original path, the constant through length and the order below N. We obtain a through route \(Q_i\) of length \(b_i\), possibly different from \(P_i\), with power arms to the apex from all but \(O(a)\) sites in aggregate. We may omit both ends from service at cost \(2r=o(rD)\). These arms miss their route except at their own starts. They are private off the apex except for a matching of possible pair conflicts. Restore the final endpoint of every arm to its actual H label. In particular those labels are not other fresh feet: their incidences were removed in §2. The open parts of the routes and arms are entirely inside the appropriate W.

## 5. Charging the full length after concatenation

For each ordered list start on the first rail at its first incoming foot. Use \(Q_i\) to cross, proceed forward on the other rail to the next incoming foot, cross back on its \(Q_j\), and so on. This is a simple path. The rail portions between successive hulls are disjoint, and the interior of every crossing avoids both rails. Neither the equality witness nor the service replacement can travel through a discarded fresh foot. All the resulting paths are mutually disjoint, since the working rails are globally disjoint and all their W are different. They miss H. All assigned arms meet this union only at their starting positions and preserve the matching of possible conflicts after restoring the labels.

Let t be the total number of sites on the J resulting paths. Then \(t\asymp rD\) and the \(O(b)\) extra sites on the joining portions cost \(o(t)\), by (2)–(3). Thus \(t-o(t)\) sites on these paths have service. No through path is being extended to a longer traversal of the original P.

Put
\[
                  S=\lfloor T^2/L^{40}\rfloor .
\]
By (2)–(3) we have
\[
             t\gtrsim bT/L^{26},\qquad
             V/S=o(t),\qquad
             JS+|H|\,S\log(2S)=o(t).                           \tag{8}
\]
In fact \(JS\ll bT/L^{30}\), \(|H|\,S\log(2S)\ll bT/L^{38}\), and \(V/S=o(bT/L^{80})\). The summed arm prices cost \(O(V+t)\) by private interiors with multiplicity at most two. So all but \(o(t)\) offers have price at most S.

Choose a dyadic \(4S<U\le8S\). On each new path separately put images
\[
                              j+p,\qquad j-p+U
\]
at the remaining positions j of power price p. A collision between two different groups of arms gives a power opening between labels of H by the intervening subpath. Their prices and the arm privacy give a simple cycle if the labels coincide, impossible. For like signs the power is twice the larger arm price and for opposite signs it is U. The collision span has length at most U. Take a maximum disjoint list of these closed collision spans on all paths. Thin by at most a factor of three to remove arm conflicts, since each span uses two arms with at most one possible conflict per arm elsewhere. The true openings in the resulting list have disjoint interiors off H. At each of \(O(\log(2S))\) prices their number is at most \(2|H|\) by projection.

Remove every origin within U on its own path of one of the originally selected spans. This loses \(O(|H|S\log(2S))=o(t)\) origins and eliminates all collisions between groups by maximality. Within a conflicting pair at most one image can be lost, as both images determine their common position by their sum. Thus on the different axes, taken separately, at least \(3(t-o(t))/2\) distinct images fit into at most \(t+J U=t+o(t)\) positions. This contradiction proves (1).

The projection used here involves only real terminal labels after all their folds have been undone. A ladder is used once through its interior list, without requiring it to be a legal shortcut from one exterior endpoint of P to the other. The price count (4) used each individual proper passage separately.
