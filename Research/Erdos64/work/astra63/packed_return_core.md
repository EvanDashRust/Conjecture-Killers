# Long chains in a return core and an order bound for packed paths

This is an application of [collecting menus on one path](path_menu_cut.md) and [small terminal menus](small_price_menus.md). It gives a quantitative alternative to a growing step-two progression. It is a written implication with the earlier structural and computer-assisted inputs. The first part, on actually traversing a chain, uses only paths and vertex disjointness.

## Crossing a chain in one return

Let P be a path in X, C a set of deleted vertices, and D the return core of \(X-C\) on the surviving P sites as in the preceding note. A return meets P only at two distinct ends. In \(D-P\) suppose a chain joins distinct successive joints \(v_0,\ldots,v_k\). Each link between successive joints is a union of simple paths between them, possibly a single edge. Different links share only the indicated consecutive joints. Allow the following additional incidences:

* The two end joints are unrestricted.
* At every other site of the chain, neighbors off it in D are on P or in private components, each joined to the chain at just one site and having no further exits in D except to P. These components do not include either end joint. No other edges within the chain are needed or allowed at internal sites.

Suppose each link has a passage menu of the indicated type, allowing a link to be a series of blocks carrying a menu only in total. Then **some return uses at least \((k-3)/2\) entire links** with their options independent. The bound only needs proof for \(k\ge3\). We also allow an interior vertex of the chain to have no additional incidences.

First seek an exterior path between \(v_0,v_k\) missing P, the open chain and all its private components. The path must be outside the chain edges. If one exists, add it as the closing link. From two different vertices of the resulting ring take disjoint links to distinct P sites in D, trimming back from P to the first hits of the **whole** ring, including all choices. They exist by the return-core property and Menger. If the hits lie in different links of the ring, keep the longer side in number of whole chain links, losing at most the two hit links before halving. Use portions of ordinary passages for the two approaches. Hits at joints require no loss at that site. If both hits lie in one link, join them toward its two different poles by disjoint paths there, and take the entire complement. Indeed completion at the poles is 2-connected by the through-path property, and disjoint links to the poles do not need the added edge. This also works for a closing path or bare edge. No retained menu loses an internal site to the approaches.

Otherwise consider reaching P from \(v_1\) on the left through the first link or its outside, and from \(v_{k-1}\) on the right through the last link or its outside. There is at least one such approach at each end. For the left, use a return through \(v_0\). One of its two portions to P avoids \(v_1\). It cannot reach the right end through the exterior and cannot leave the first link into the interior of the chain without \(v_1\). Prepend a path to \(v_0\) inside the first link and simplify, allowing the approach to use a private component at a site of that link. The right side follows in reverse. The two approaches cannot meet off P, since a common exterior portion would link the two ends outside the chain.

If the approaches can have different P ends, join them via the middle links. Otherwise both sets of possible ends consist of the same single P site z. There is an exit to a different P site through the middle, since a return visits \(v_1\) and has distinct P ends. More explicitly the route to this different P site can use neither of the end parts as its final departure from the chain. Any departure there could also be reached on that side from its inner joint. Therefore the exit is a direct edge or uses one of the private components in the middle. Use this exit and go to z from whichever end retains more whole links. For an exit at a joint this retains at least \((k-2)/2\). For an exit in a link it retains at least \((k-3)/2\), since one middle link may be lost. Thus in all cases the return uses
\[
                   \text{at least }(k-3)/2\text{ whole links}.       \tag{1}
\]
Reach the exit along part of a passage within that link. The private component cannot interfere with any of the retained choices. This proves (1).

In a longer chain, if k **consecutive groups** of links each have a menu between their own ends, treat each group as a link, restricting the chain to those groups. The exterior remains unrestricted at the ends. Splice the resulting return into the original P in X. Even if the return runs past a site of C in P order, that site need not be used on the return itself. Under failure of r independent menus between the original ends, the number of consecutive groups is at most \(2r+2\).


## Quantitative statement

Let X be a finite simple dyadic-free subgraph of a finite simple 3-connected graph H, in the [one-defect comparison setting](terminal_comparison.md), \(|X|\le N\). Use a growing upper bound T for the length of **every simple path in X**. As in the small-menu proof, in an unbounded-order contradiction we have \(N=\infty\) and use its finite comparisons. Write \(L=\lceil\log_2(2T+4)\rceil\). Take any s,t path P with p vertices, \(p\ge3\). Let Z contain s,t and every site with an incidence of H missing from X. Fix any \(a\ge1\).

There is a constant \(c=c(a)\) such that at least one of the following holds for large T.

* X has s,t paths whose lengths include \(\lceil L^a\rceil+1\) successive terms of a progression of step two.
* There is \(C\supseteq Z\) with \(|C|\le (1+|Z|)L^c\). In the return core D after deleting C, the total number of sites on **any h disjoint paths in \(D-P\)** is bounded by
  \[
                           (p+|C|+h)L^c.                         \tag{2}
  \]
  In fact this bounds the order of the entire union of paths between the specified endpoints, with arbitrary pairings of those endpoints allowed. Include isolated one-site paths as endpoints too.

The same C works for all h and endpoint choices. In particular every path in D has order \(O((p+|C|)L^c)\), by breaking it at its P visits. This does not control the lengths attainable after reentering C.

Suppose the first alternative fails. Set
\[
 w=L^{50000},\quad r=\lceil L^{100010+\lceil a\rceil}\rceil,\quad
 R=L^{100100+\lceil a\rceil},\quad K=R^{2500}.
\]
There are no r independent menus of diameter at most w on an s,t path, or even an abstract translate of their sum in the spectrum. Indeed at least half have the same difference gcd, one or two. The [uneven sums estimate](variable_projection.md#the-grid) produces consecutive even steps over width at least \(r/2-48w^2-O(1)\) with the other choices fixed. Apply [the path cut](path_menu_cut.md) at K,w to get C as required, with no all-pairs patch of order at most K in \(D-P\). The three-neighbor condition holds off Z since all H stars there are intact.

## Keeping all relevant blocks

Given h disjoint paths in \(D-P\), let F be induced by their endpoints and the vertices on all simple paths between any two different endpoints in \(D-P\), with endpoints marked. There are at most \(2h\) initial marks. Put \(Y=V(P)\cup C\). In \(X-Y\) every component outside F touching it is attached at just one site. To verify this, the original return-core reduction loses only components behind one site. In \(D-P\), two F sites in the same component have disjoint links to distinct endpoints in F, by the one-deletion test on their defining paths. A component with two attachments would therefore be traversable between two endpoints. A component of F consisting of one marked site also poses no problem.

Thus we have the full bare stars at F together with Y and all its private components, where full refers to H. Every portion used below retains this property at unmarked sites. In particular an attached component at an unmarked bivalent in the bare graph has at least two distinct Y neighbors, since its only other exit is that bivalent and further bare sites survive in H. Call \(n=|F|\). We need only handle growing n, since p is positive. In particular the case \(N<\infty\) cannot give an unbounded violation of the estimate.

## Cutting into pieces without a price assumption on F

We give the details of the partition input to make explicit which part of [the small-menu proof](small_price_menus.md) is used. The cost b of this operation counts marks **with multiplicities across pieces**. The resulting bare pieces have order at most K. Every unmarked occurrence has its entire original F star and appears only once. All original or added marks at a copy are marked at every copy. One can arrange
\[
           b=O\left((h+|Y|+n/T^3+nL/R^2+nR^{500}/K)L^3\right).      \tag{3}
\]
There is no restriction on the terminal prices of F in this step.

First cut the depth-first forest into preorder windows of size at most \(T^4\), adding the ancestors of the first site of a window. Mark the added sites at all occurrences and the last vertex **and** its ancestors in that window. As in [the splitting argument](small_price_menus.md#getting-down-to-polynomial-order-and-cutting-by-expansion), depth at most T and ancestor-related ends of edges give \(O(h+n/T^3)\) marks in total, treating each nontrivial component with more than \(T^4\) sites separately. For each larger-than-K part failing vertex expansion \(R^{-2}\), split at a witnessing set S and its boundary, copying that boundary into both children with marks. Over the splits \(\sum |S|=O(nL)\) by following each copied occurrence as a new lineage. Thus total order is \(O(n)\), mark count \(d=O(h+n/T^3+nL/R^2)\). Each part has order at most \(2T^4\).

Every remaining larger-than-K part is an expander meeting [the stable theorem](stable_expander.md). It is physically dyadic-free. Thus in its central frame E from that proof the modulus has an odd factor greater than one by [the cycle consequence](outside_residues.md#fixed-returns-and-the-cycle-spectrum). In particular every slot has all prices in one residue modulo an integer greater than two, with no unit passage. Each slot with its branches has order \(O(R^2)\), as does each individual anchor with all components attached just there. The total exception count over these frames is
\[
                      q_0=\sum |Q|\le O(nR^{325}/K),
\]
where Q is the omitted set in each part. The large parts are disjoint except at copied marks.

Apply the [frame anchor count](small_price_menus.md#how-many-anchors-and-links-can-remain) with \(b_0=d+q_0+|Y|\), counting the marks, all Q sites and Y as common exceptions. This count uses only the slots' price property just proved. In brief, mark the poles of every internally damaged slot. Each other slot is complete at interior sites including its private branches and contacts to Q and Y. A successful common fold of its exterior labels forces the through core to be a path of length two or three by the [finite congruence result](unbounded_group_strands.md#a-finite-congruent-piece-is-a-short-path). A failed one yields a physical opening. Take a maximal matching of failures off the exceptional sites and then fold the covered end in each remaining failure to count the other ends. As in the cited count this costs \(O(b_0L^2)\) anchors in total. A remaining anchor with three successful stretches supplies a failing star by the three-neighbor rule, charged using a disjoint subfamily of constant fraction. This bounds all anchor occurrences by \(O(b_0L^2)\), and all links by \(O(b_0L^3)\) using the same projection of the successful short links. The opening lengths use T as upper bound before the final contacts. Unmarked sites across the family have private attachments. None of these tests uses poverty of a prescribed pair in the larger part.

Make the slot and anchor batches of [the small-piece construction](small_price_menus.md#back-to-small-pieces), of total order at most \(K/2\) before restoring the local Q, marking all anchor copies. Since each item is \(O(R^2)\), all except a last batch per part can be made of order at least \(K/3\) counting copies. Restoring Q with marks in every batch costs \(O(q_0+(n+b_0L^3)R^{325}/K)\). This gives (3) with room. This construction treats all private components as exterior attachments, with no need to bound their orders.


## Counting the pieces

An isolated site of a piece must be marked. In every other component, each end block has a mark away from its joint, or in the single-block case there must be some mark. Otherwise a nonempty portion with no original endpoint and no lost incidence would be behind at most one joint in F. Such a portion cannot occur on a simple path between original endpoints. The same reasoning rules out a whole unmarked component. Thus the number of block-tree leaves is \(O(b)\). Designate each leaf, node of degree other than two, marked joint, and block containing a marked nonjoint. Count an isolated block as designated. The number and total tree degrees of designated nodes are \(O(b)\), by summing excesses at branching nodes in the block forest.

Take each designated block separately. Split the rest at designated joints and blocks into \(O(b)\) serial strings of undesignated blocks. Both ends of each string are actual cut vertices (including the joints adjacent to designated blocks). Between them there are no marked sites. A string is a chain as in the first part in D. Indeed unmarked sites have their full F stars in this piece. At an internal site any incident part of D outside F is in one of its private components in \(X-Y\), or reached by a direct edge to P. The deleted set C is absent. Thus such a part reaches no other site of the string or other F sites before P. This verifies the private exit condition even when a component hanging outside F reaches many P sites.

Call a terminal pair poor if there is no translated menu at width w for it. On one string take the shortest nonempty prefix in **whole blocks** whose endpoint pair is not poor, remove it and repeat. A final remaining poor string is allowed. There are at most \(2r+2\) removed prefixes by the traversal argument. Each such prefix, without its last block, is empty or poor at the joints. Keep its last block separately.

For every individual nonbridge block kept separately, whether designated or last in a prefix, take **some** poor pair. It exists because the block has order at most K and lies in \(D-P\), which has no eligible patch. Every site of a 2-connected block lies on a simple path between any specified pair. On a retained string we have its poor pair of joints, whose terminal core is the whole string. Thus, apart from single edges and isolated marked sites costing \(O(rb)\), we have a family of poor terminal cores. Mark all their ends, old marks and all sites shared at splits. The number of these incidences counted with multiplicity is \(O(rb)\), including copies at designated cut vertices of unbounded degree. Each unmarked site has all required incidence data to Y and its private components. The same Y pays for all subcores together. In particular no copy of an unmarked site is used by another one.

Applying [the small-menu estimate](small_price_menus.md#statement) gives
\[
                  n=O\big((rb+|Y|)L^{12}\big).
\]
Indeed the physical path bound before adjoining Y stays T, even with the original private components. With (3) the terms proportional to n can be absorbed, since
\[
                r L^{15}(T^{-3}+L/R^2+R^{500}/K)=o(1).
\]
This proves (2) after increasing c. The case of bounded T can instead be left out of the asymptotic assertion.

## Further deletion or a progression of larger step

There is another alternative for any fixed positive integer j. Either X already has \(\lceil L^a\rceil+1\) terms in arithmetic progression among its s,t prices, of a positive step at most \(L^{c'}\), or one can add at most \((p+|C|)/L^j\) sites to C so that **every** simple path in the new return core off P has at most \(L^{c'}\) sites. Here \(c'=c'(a,j)\) is fixed. In the second case all surviving P returns have price at most \(1+L^{c'}\).

We first justify the expander test for arbitrary access. Take an induced expander on \(n'\) sites in \(D-P\), with parameter \(R'^{-2}\), \(R'\ge\lceil\log_2(2n')\rceil\) sufficiently large and \(n'\ge(R')^{1000}\). In its [stable graph](stable_expander.md) the central block contains a cycle of length \(\gtrsim n'/(R')^{14}\). Indeed the [cycle interval](outside_residues.md#fixed-returns-and-the-cycle-spectrum) supplies a multiple of the modulus \(H'\le40(R')^2\) this large. It uses links of the central block. This block has disjoint approaches in D from distinct P sites, by the return-core property. Stop at the first block hits. Every pair of distinct block sites has a path in it of length at least half the indicated cycle, by disjoint links to the cycle. Hence the arbitrary-pair assertion in the same [cycle note](outside_residues.md#fixed-returns-and-the-cycle-spectrum) gives an entire progression of step \(H'\) between the two hits over \([2(R')^{40},n'/(R')^{14}]\), up to residue rounding. A simple path in the stable graph between those block sites stays in their block. Therefore the two external approaches are disjoint from every choice. Replacing the intervening part of P proves the required progression at s,t whenever these parameters suffice.

We now prove the deletion assertion. Increase c in (2) to a positive integer if needed. Take
\[
          R'=L^{3c+3j+\lceil a\rceil+100},\quad
          S=(R')^{1100},\quad B=S^2 .
\]
In the block forest of \(D-P\), take all blocks of order above S. For each choose two distinct sites as terminals. Apply (2) with one singleton path per distinct chosen site. The union F of paths between the endpoints includes every such block. If there are z blocks, their union has order at least \(z(S-1)\), by the tree structure. Hence
\[
                z(S-1)\le |F|\le(p+|C|+2z)L^c.
\]
In particular \(|F|=O((p+|C|)L^c)\).

In F perform just the depth-first and failed-expansion splits used in (3) down to order S with parameter \(R'\). Mark the originally chosen endpoints. This marks at most
\[
                    O(z+|F|/T^3+|F|L/(R')^2)
                          =o((p+|C|)/L^j)
\]
sites counting multiplicities. Every expander where this stops above S has order at most \(2T^4\), so the preceding expander test applies, with more than enough terms at step \(\le40(R')^2\). Unless the progression already exists, delete the marked sites. Every remaining component within F has order at most S.

In the resulting graph off P every block has order at most S. A nonbridge block is contained in an old block by 2-connectivity, and every old large block was entirely in F. Take a maximum packing of disjoint paths in the new block and cut-vertex forest each consisting of B **tree nodes**. A tree path on B nodes gives a physical path with at least \(\lfloor B/2\rfloor\) sites, by joining the cut vertices consecutively inside the intervening blocks. In different tree paths the listed cut vertices are distinct, although the physical paths themselves could meet at further cut vertices. Take just the two extreme cut vertices of each tree path as singleton paths in (2). For t tree paths the union of terminal paths counts **all** the listed cut vertices. Thus
\[
               t\lfloor B/2\rfloor\le(p+|C|+2t)L^c.
\]

In a forest the minimum number of nodes meeting a family of subtrees equals the maximum number of pairwise disjoint members. Root each tree, choose a remaining subtree with its topmost site as deep as possible, keep this site and discard all subtrees through it. Any subtree meeting the chosen one goes through that site by the depth choice, proving the assertion inductively. Apply this directly to the B-node paths. For each of t covering nodes delete the physical vertex if a cut node, and the entire block if a block node. This costs
\[
                     tS=O((p+|C|)L^c/S)=o((p+|C|)/L^j).
\]
Any remaining physical path visits blocks along a tree path, moving between them only at the intervening cut sites. It cannot use any deleted block edge or pass through any deleted cut node, so has at most \(BS+1\) sites. The return core only shrinks under the extra deletion. Taking \(c'\) large enough proves the stated alternative.

[Checks of the local constructions](check_path_menu_cut.py) cover the nested and increasing routes, three-tip ranks, chain counts and the forest packing and cover step. [Receipt](check_path_menu_cut.txt). These are finite controls. No Lean verification of the graph statements is claimed.

**Limitations.** The second progression here can have an odd divisor in its step. It is not an interval of consecutive integers. Neither the order of the components left behind a single joint nor a compatible price at a prescribed location follows from (2). In particular the further deletion need not avoid an externally prescribed path. The full embedded hypotheses are used in (3) and in the poor-pair bound.
