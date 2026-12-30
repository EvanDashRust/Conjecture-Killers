# Removing the degree term from the polynomial cycle band

30 December 2026 UTC. Written proof using the earlier finite comparison, cut and graph-theoretic results linked here. All sizes are physical except those of the incidence graphs explicitly introduced below. No raw interval condition or maximum degree restriction is imposed.

## Statement

There are absolute constants C and a such that in any finite simple 2-connected dyadic-free graph G of order \(n\le N\), where N is the [one-defect order minimum](terminal_comparison.md), the following holds. Put z equal to the number of bivalents. If for some integer \(L\ge4\) G has no cycle of length in \([L,C L^a]\), then
\[
                          n\le 2^{C L^a}(1+z).                 \tag{1}
\]
Here the cutoff on cycles is **polynomial**. The order coefficient is exponential in a polynomial.

For the **actual gap** assertion with at most two bivalents, if the circumference is at least L then some cycle has length in \([L,C L^a]\). This last step uses the [degree-dependent theorem](polynomial_band.md), not (1) in isolation. The constants have not been evaluated. Neither assertion excludes a fixed finite first obstruction.

## 1. Why the cut has to be enlarged in rounds

Set \(P=L^2\). By monotonicity of the thresholds and enlargement of constants we can work at all sufficiently large L. For the bounded initial range use the result at one fixed large threshold, enlarging the upper cutoff and the order constant. In this proof polynomial means bounded by \(C' L^{a'}\) with absolute constants, for the fixed exponents chosen below.

Suppose there is no cycle in \([L,K]\) for a sufficiently large polynomial K fixed below. Keep the [original short classes](polynomial_band.md#1-the-incidence-graph) of G for the **entire** proof. These are the equivalence classes of edges for lying on one common cycle shorter than L, with single edges also allowed. Every simple cycle of length at most K is in one original class. Every class has circumference below L and simple paths of at most P edges. In particular every component of any part of a class has an elimination tree of height at most \(P+1\), by ordinary undirected depth-first search. Edges join comparable vertices. Fix such a tree for each original class.

At a changing set H of h real vertices containing all deficient sites, call
\[
                          (B,F),\quad B\text{ an original class},
                   \quad F\text{ a component of }B-H
\]
a group. Deleting the shallowest site of F in the fixed tree strictly increases the minimum depth of every surviving subcomponent of F. Indeed on a connected subgraph the shallowest site is unique and an ancestor of all others, by following paths. Thus an edge in a fixed original class cannot survive more than P such payments on groups containing it, even if other vertices are deleted too. We will use this *only* on the original classes. Recomputing classes after deleting vertices is needed elsewhere.

Assume for the argument
\[
                 n>(1+z)2^{L^{12}},\quad D=2^{L^{10}},
                     \quad n_* = n\,2^{-L^{16}} .               \tag{2}
\]
No rounding up of \(n_*\) is required. Put into the initial H every deficient site, one arbitrary vertex, and every site of degree greater than D. The degree sum is at most \(6n\), since deleting one vertex first gives a 2-degenerate graph by comparison below N. Thus initially \(1\le h\le 8n/D\).

In one round we add at most
\[
                          L^{C_0}(h+n_*)                      \tag{3}
\]
vertices to H for a fixed absolute \(C_0\). This can be repeated \(O(L^4)\) times, leaving \(h\le n2^{-L^{9}}\) throughout. We will need no more rounds. In particular every test on the induced graph off H is at strict smaller order.

## 2. The physical core and its monotonicity

For this round recompute short classes in \(X=G-H\). Call them current classes. Every nonsingleton current class lies in a single original class and in one group, since all the witnessing cycles remain short in G. The same holds for each single edge. Use the bipartite incidence graph with a center for every current class and one node per real site of X, joining each center to all its members. Including real leaves changes nothing in the 2-core I obtained by peeling vertices of degree at most one. Call a real node of I a core port. Put Y equal to the union of the **whole current classes** whose centers survive in I, including their sites even if not themselves core ports.

Then Y has minimum degree at least two when nonempty. Each bare edge in it has two core ports. Each nonsingleton class is 2-connected. Two classes meeting at a site make it a core port when both centers survive. Every component outside Y meeting it attaches just once, and has circumference below L. Its incidence graph, with that attachment adjoined, lies in an omitted tree. A cycle using several current classes would give a nonempty closed incidence trail, changing classes at distinct physical sites and never using a membership twice, which cannot occur in that tree. For the same reason every long cycle of X lies in Y. Also **any** simple physical path in X between distinct Y sites lies entirely in Y. In particular there is no extra edge of X between Y sites.

When H increases the new physical union is a subgraph of the old Y. To see this, the new classes refine the old ones, since all witnesses for equivalence were already present. Inside a single old class the new incidence graph is a forest, for a shortest incidence cycle there would give a physical mixed cycle of length at least L inside the old class. Thus a tree of old classes attached through at most one site cannot contribute to a later 2-core. Replacing each of its centers by a forest with its different old joints retained only as individual vertices leaves a forest, with at most that one site of attachment. This proves the asserted monotonicity, including classes lying on bridges between cycles of I. See also the [closed-walk projection](core_ancestry.md) for the port checks through the later suppressions.

The [polynomial cut order estimate](polynomial_cut.md#6-from-priced-components-to-arbitrary-path-families) with \(H\cup V(Y)\) gives
\[
                |V(Y)|\ge n/(C_1 L^{C_1}9^L)-h .              \tag{4}
\]
All remaining components have circumference below L. This lower bound is positive and at least \(n2^{-O(L)}\) throughout. An order estimate exponential in L is entirely adequate here.

## 3. Retaining a priced graph for this round

Use the [surviving incidence lemma](healthy_core.md). Suppress the degree-two runs of I to Q of minimum degree three, with all-degree-two cycle components separate. We also use the [pendant and corridor test](pendant_unit.md). Call a site of Y a pendant site when its degree in Y is two and it has **no direct edge to H**. All such sites have a nonempty hanging side, since they are full in G. Choose one per site. They are disjoint off their distinct bases and H.

At \(O(h\log(2L))\) exceptional sites we may have failure in the one-joint comparison. Add those sites to the next cut. At each remaining pendant site x we have a genuine path to a chosen label in H, with its menu containing a unit change, and with maximum at most a polynomial in L or offering an interval of excess at least c times its maximum, c absolute and positive. This is **one actual label per site**, chosen before the projection.

In Q use the good whole-link windows from the surviving incidence lemma. Declare bad also the \(O(h\log(2L))\) strings in the pendant test having active sites too far apart. We may discard the first and last bounded portions for that test. On every remaining Q string the sites with the stated offers can be exposed by retaining at most a polynomial number of whole current classes as actual trees, with only a bounded number of residual strings. Each retained string or residual string is either polynomial in maximum or has interval excess at least a fixed positive fraction of its maximum. An end of a retained region can split a good window. The two partial windows cost only a polynomial at that residual string.

Apply the deletion and bounded resuppression of that lemma after including these extra bad edges. The final graph J of minimum degree three has girth at least \(K/L^{C_2}\), and each edge uses at most ten good Q edges. In total \(O(h\log(2L))\) Q edges were discarded, and there were at most that many separate cycle components. Add to the next cut one actual port on every discarded Q edge and separate cycle component. As in [the projection of suppressed edges](core_ancestry.md), the expansion of J back into I specifies the **retained** classes for the round.

In the next round and thereafter every physical core edge lies in a currently retained class. Indeed cutting at one port breaks an entire suppressed chain into two parts each attached to the rest at most once, and breaks a separate incidence cycle as well. Each remaining part of a broken string has the same tree exclusion as in §2 after refining its classes. This includes a chosen port at a branch end, where other directions may be lost as well. For a zero-cost identification use the shared real site. A branch center with any lost Q edge is counted as damaged, even if it remains present with other directions. There are \(O(h\log(2L))\) such centers. Tag the group of each for the elimination payment of §1. A branch center of Q dropping to degree two has such a loss.

In this round only, we keep the physical graph **before** making these additional deletions for our price and density tests. In particular a Q node still has its original full class for testing while we count the charges.

## 4. Grouping the private approaches to H

Take all successful pendant sites on the retained union, using those that have at least one incident retained edge. For each such x, let \(B_x\) be the original class of the first edge of a fixed reference passage using its already selected last edge to H and let \(F_x\) contain x in \(B_x-H\). We prove
\[
                      \#\{(B_x,F_x)\}\le L^{C_3}(h+n_*).       \tag{5}
\]
The definition uses the original first edge of **one fixed choice**. If a different passage is used below we return to this original choice to identify the group.

Choose one x per different group. In the retained expansion use a physical spanning tree in each retained original Q branch center, including those now internal to J edges, and in each exposed current class of §3, including its real sites. Use the residual strings as single slots between their true ends. Keep bare edges of exposed parts, and make **all** real port identifications even if the corresponding incidence was not retained in J. Different tree edges belong to their own disjoint classes, and the open interiors of the slots meet no other retained piece. This follows from the two core ports at each internal center in such a string. Empty strings identify just the original site. All chosen x are explicit sites in this graph T of at most n sites. Nontrivial hanging arms meet T only at x and miss one another outside H.

Each J step can be followed inside T at polynomial cost \(U=L^{O(1)}\) in steps, counting a slot as one and each tree edge as one. In fact at most ten Q edges are used and every individual class tree has diameter at most P. Every T site is within U steps of a representative of a node of J, increasing U if necessary. A representative is a tree site or the real port in question. The multiplicity is at most \(1+D\) by the maximum degree of X. Thus for \(r=\lceil L^{19}\rceil\) and \(K\) sufficiently large polynomial, every T ball of radius \(R=U(r+1)\) has at least
\[
                         2^r/(1+D)
\]
sites, by using the tree ball in J from such a representative. A walk suffices here, since a distance is being bounded.

Partition T by nearest centers in a maximal family at mutual distances above \(2R\), with ties in a common order. Each part has a spanning tree of radius at most \(2R\) and includes the center's R-ball. Thus the number of trees is at most \(n_*\). No maximum physical length for positive slots within them is presumed.

Project the chosen approaches as edges from their tree parts to their true final sites of H. Every circuit, including a possible parallel pair, lifts through one actual turn in each visited tree. If a j-circuit uses positive slots or positive arms (interval excess at least a fixed fraction of maximum), activate **all** their intervals. All other choices together cost at most \(A_0 j\) for a polynomial \(A_0\), because each turn takes at most \(4R\) steps. A positive total signed excess on a cycle is impossible, so the total of the maxima even at full price is at most \(A j\) for a polynomial A. This is true irrespective of which particular choices will be needed, including the original first edges.

A parallel pair would therefore realize an actual cycle of length at most \(2A<K\) on the fixed choices. It is short, so every edge belongs to the same original short class. In particular \(B_x=B_y\) at the two starts. The tree path misses H and lies in that class, so \(F_x=F_y\). This contradicts selection by different groups. This is the step for which only a count of groups is claimed.

Apply the [tree price refinement](polynomial_band.md#6-price-control-before-lifting-a-balanced-subdivision) on the tree side of this simple bipartite graph, with the H sites as singleton parts. Explicitly, discard arms of maximum above \(4A\), which form a forest by the j-circuit bound. In each tree choose a maximal set of remaining tips at pairwise distances greater than \(4A\) in the path metric of **full slot maxima** (unit tree edges cost one). Each tip belongs to just one arm. These chosen tips project to a forest for the same reason, since every tree turn on a projected circuit would cost more than \(4A\). Thus they number at most \(n_*+h\). Partition by nearest chosen tips with consistent ties, skipping trees with no remaining arms. Within a part, each turn costs at most \(8A\). All the choices are still physical and private, using separate vertex sets for separate refined parts.

The refined graph still has at most \(2(n_*+h)\) parts. Every edge has a pair of prices differing by one with both prices bounded by \(4A\), and all needed tree turns cost at most \(8A\). Its average degree is polynomially bounded, by the same balanced subdivision proof at the end of [the band theorem](polynomial_band.md#6-price-control-before-lifting-a-balanced-subdivision), with \(F=8A\) and unit changes. A higher degree would produce an actual dyadic cycle. Adding back discarded arms proves (5).

Tag every group in (5). If there was only one successful pendant site on the retained union in that group, also add that one site itself to the next cut. The following observation is essential for groups with repeated sites. If distinct x and y in the group lie in Y, there is a simple x,y path inside \(B_x-H\). It stays in Y by §2. Its first edge is an actual Y edge at x in the original class \(B_x\). Thus **at least one** of the two Y edges at x belongs to the tagged original class, and if x is internal to a nonsingleton current core class, **both** do. Apply the same test at each site of that group. For any individual site added to the cut because of a pendant failure or singleton, also tag the groups of its at most two incident Y edges. This still costs only (3).

## 5. Every surviving nontrivial class pays depth

Consider any currently retained nonsingleton center, with actual current class B'. We will either tag its group or ensure its loss before the next core, with total charges for this section at most (3). The damaged branch centers from §3 already are. Others have at least two different true core ports, with all their core incidences retained. For an internal degree-two center on a J edge, this refers to its two original ports in I.

Every bivalent of B' outside its core ports has degree two in Y. If any is a pendant site, §4 tagged the group of B'. Indeed its two Y incidences are retained and are both in B'. Otherwise every such bivalent has a direct H edge. Choose one at each. Tag groups where two such bivalents are linked within B' at distance two or six **on some simple path**. By [the direct mark split](direct_split.md), taking one witness per group, this costs \(O(h\log(2D))\) groups, again within (3). This test does not treat different actual H labels as an already valid apex.

For every class still under consideration the [mixed movable theorem](mixed_movable.md) therefore gives a pair of real core ports whose actual within-class price menu is nonconstant with difference gcd one or two. Here all the remaining bivalents are among the direct marks just tested. Only existence of some pair is used. If there are fewer than two bivalent ports, take a pair of ports including any such one and use [the no-exception case](clean_strands.md) instead.

By [conditional activation in the surviving graph](healthy_core.md#conditional-activation-after-the-reduction), fewer than \(n_*\) branch centers of J can supply these pairs. Tag their groups. Also fewer than \(n_*\) J edges can contain one of the indicated internal centers of I. For each such J edge add a real port on each of its at most ten Q edges to the next cut, as in §3. This last action breaks the full chain of that edge. Its interior has only degree two in the retained incidence graph and all discarded directions have been cut already. No claim is needed about the number of qualifying classes in that chain.

Consequently every currently retained nonsingleton class whose edges can still occur in the next core has its group tagged. Every other one is lost entirely to that core. The number of added vertices and tags satisfies (3).

Enlarge H by all the specified sites and by the one shallowest site for each tagged group. All operations are simultaneous **deletions for the next round**. The physical comparisons made within the round were alternatives tested before deletion, never combined as a new graph of order N.

If a nonsingleton current class remained on the physical core after \(P+1\) rounds, take one real edge in it. In every earlier round it belonged to a nonsingleton core class by monotonicity and refinement. At every transition the group of the original class containing that edge had its shallowest remaining site removed, impossible by §1. Thus after \(P+1\) rounds every remaining core consists solely of bare current classes. Its physical girth is greater than K.

## 6. Bare core and exhaustion of the rounds

Continue the same rounds. Write \(v_i=|V(Y_i)|\) for the successive bare core orders and \(b_i\) for the number of pendant sites in a round. Retain the physical core with its direct edges to H and those H sites. In that real subgraph the only core vertices having degree below three are the pendant sites. By [large-girth expansion](explicit_girth.md) with boundary contained in H, for a fixed absolute A,
\[
                v_i\le A(h_i+b_i).
\]
This comparison needs no global large girth, only that of the induced region in this chosen graph. By (3),(4), \(b_i\ge v_i/(2A)\) eventually.

Each fixed vertex contributes at most \(2P+3\) times to these \(b_i\). Once counted, it has just two incident bare edges in the physical core. If it survives to the next core, both still occur there, by monotonicity and minimum degree. Therefore the site was represented in the retained union, since no unretained edge survives. A failure or singleton in §4 would delete it. Otherwise at least one of these two incident edges received the elimination payment. At most P such payments are possible on each fixed edge. A final disappearance costs one more count.

Set \(s=\lceil 4A(2P+3)\rceil\). In any s successive transitions beginning at i,
\[
        s v_{i+s}/(2A)\le \sum_{j=i}^{i+s-1} b_j\le (2P+3)v_i .
\]
Thus the order halves in each such group of rounds. Taking \(L^2\) groups contradicts (4), since all rounds together number \(O(L^4)\). This proves (1).

## 7. Constants and the actual interval

All polynomial exponents are chosen before K. The window size, the price alternative on its partial strings, the ranges for the active sites and the exponent in the order estimate use absolute inputs. With D and \(n_*\) as in (2), the surviving-graph activation uses fixed exponents 10 and 16, and the physical projection in §4 uses radius \(U(L^{19}+1)\) with U an earlier polynomial. The required lower bounds on K are therefore a finite collection of fixed polynomials. Choose K to dominate them all. The number of rounds only enlarges H by a factor \(2^{O(L^4\log L)}\) after adding \(n_*\), as claimed in §1.

If \(z\le2\) and a cycle of length at least L exists, take the first such length. Either it is at most this K or (1) bounds \(\log(2+\Delta)\le\log(2+n)\) by a polynomial in L. In the latter case the [degree-dependent band](polynomial_band.md) supplies the asserted polynomial upper bound for the first such length as well. Enlarge C and a to include both conclusions.

One boundary variant of (1) is useful. If all cycles in the band merely meet S, one may pay \(|S|+|N_G(S)\setminus S|\) **in addition** to \(z+1\) on the right. Use \(G-S\) for the fixed original classes and all the round arguments, putting every remaining neighbor of S among the initial low sites. For (4) alone apply the physical order estimate in the original 2-connected G after adding S to the cut, so the same lower bound holds with an additional subtraction \(|S|\). In this version each component hanging at one core site must see H even without 2-connectivity after deleting S. Otherwise it has all interior degrees full, and restoring the joint then pruning it if necessary gives a smaller one-defect example. This supplies the only use of the old connectivity in selecting pendant arms. The comparison at (4) also gives the surviving edge volume if needed, by using the enlarged cut from the surviving incidence lemma together with S. This does not remove the charge for neighbors of S.

[Arithmetic and topology controls](check_absolute_polynomial_band.py) and [receipt](check_absolute_polynomial_band.txt) are separate from the written inputs. This is a scale restriction. A polynomial range still contains many lengths other than powers of two, and (1) is not an absolute vertex or circumference bound.
