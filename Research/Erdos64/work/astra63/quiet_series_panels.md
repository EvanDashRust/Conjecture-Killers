# Physical cost of a quiet string of two-vertex separators

31 December 2026 UTC. We need a bound on the **total length of both tracks** in a portion of an actual decomposition. The physical order pays each indicator arm separately. We use the two-power argument from the density agent's stationary-panel work in a slightly different comparison, with arbitrary attachment degrees at the two pairs.

## 1. Panels and units

Use the [skeleton tree](three_path_reduction.md#2-a-tree-of-skeletons) on a 2-connected simple dyadic-free graph. Select a path of bags, and measure the internal bags in order. For the subpath in question require also that every site on a face within it, unless also on one of the two extreme faces, is full in the host. This will be ensured by splitting the list once at an occurrence of each low site. Each bag on the path that has two neighbors has two designated edges, the incoming and outgoing links of the path. Remove both. All real edges and all off-path links with their **actual full expansions** remain. Call this a panel. Its faces are the two pairs of ends of the designated edges. The open vertices are the sites in the panel outside both faces. The order w of a panel counts all its sites, including face sites, once there. Throughout the present argument every panel has order strictly below the one-defect minimum N and all its open vertices have degree at least three with their original stars present. In particular an off-path link is either bare or an ordinary two-pole network with full interiors of order below N. Use [the block-chain comparison](general_pole_geometry.md#physical-bodies-and-decomposition), which also allows one physical incidence at a pole.

On a panel we use a linkage of the two incoming sites to the two outgoing sites by two disjoint paths, allowing either pairing and requiring a trivial path at a common site. Through prices are **sums** of the two lengths. Such linkages concatenate on the path of bags. A site belongs to a consecutive set of bags and every intervening panel through such a site uses the trivial passage there. Thus the two paths obtained are disjoint and simple after collapsing stationary repetitions.

Call a panel quiet in these cases only.

* A bundle. The two stationary tracks stay at the face sites and there is at least one transverse link. The union of the remaining parallel alternatives including every direct edge is used as a single rung between them. If it is just a unit use that price.
* A polygon for which the remaining edges are bare. It contributes one or two actual edges of total length at most two. Indeed a strictly internal vertex between two such edges would be bivalent in the host.
* A rigid skeleton R in which the two marks have a common site u, the stationary site. All links of \(R-u\) are bare. Between the other two marked sites, called the moving ends, the path lengths in \(R-u\) either are constant or have difference gcd greater than 2000. Each internal bivalent of \(R-u\) has a real link to u. The omitted marked edges are not real links here.

For a consecutive string consisting of quiet panels take the moving path of maximum length in each rigid one and the indicated straight portions elsewhere. Let m be the summed length of both tracks and W the sum of the panel orders. We prove
\[
              m+\#\{\text{panels}\}\ll 1+W^{3/4}.                \tag{1}
\]
The graph on the remaining parallel alternatives of a bundle can contain several components off its two contacts. The [ordinary column test](mixed_aligned.md#ordinary-columns-in-arbitrary-degree) needs only positivity at those ends and full interior degrees, so still applies. Choose one power cost per bundle rung including one or two, recording also the optional odd price of a type B arm. Use as bill the largest recorded price there.

## 2. Rigid panels with large gcd

Write l for the length of the maximum moving path P. The other lane is stationary at u. Since the bare graph \(R-u\) is 2-connected, the setting of [large-gcd service](large_gcd_service.md#data-and-conclusion) applies with actual links as decorations. In the nonconstant case \(l>2000\).

At least \(l-1-100l/2000\) internal positions then give paths of power cost to u meeting P just at that position, with private supports off u except for possible pair conflicts. At each position we will place two images. A conflict can lose at most one image among its four, so the nominal supply is at least
\[
                (3/2)(l-1-100l/2000)\ge l+2+l/4 .
\]
Different paths in this count cover different starting sites of P. No simultaneous physical demand is made of two conflicting paths.

## 3. Supplies when the moving price is constant

Here \(R-u\) has two internally disjoint passages between the moving ends, and \(l\ge3\) by simplicity and square exclusion. There is no chord of P by exactness. Each component Z off P in the moving graph attaches to **exactly two** P sites x,y. At least two are needed by 2-connectivity. If three occur, join them by a tree with these three leaves and open sites off P. Each pair distance would have to equal its P gap, failing the strict triangle inequality in that tree. Every open Z sees u since R is 3-connected.

Write A for Z with its incidences to x,y and those two sites. Every vertex and edge is on an x,y passage, since there is no side with a single joint, which together with u would separate R. Every x,y path in A has fixed length equal to the x,y gap, at least three. Every internal bivalent in A has its own link to u. We supply **two** power prices per Z, either proper ones from both x,y, or two different prices at the same contact. Proper here means internally off P, using Z and its incidence links to u.

For detail, in a 2-connected block with constant passage length between its chain contacts, take two internally disjoint such paths. They have no connection between their open parts avoiding the two contacts. Otherwise switching at that connection gives two alternative passages with larger total length. Thus the block contains at least two parallel branches with connected open parts. Each such branch is again a chain of bridges and blocks and has passage length at least three. Apply this argument also to the blocks in these branches. Every branch and A has at least two internal bivalents with actual links to u. For a path use its internal sites. Otherwise descend to a last branching block with two path branches and use their internal sites. No other incidences in the moving graph attach there.

If y has a single incident edge of A, omit y and identify x with u on the resulting network, restoring internal links to u. A duplicate gives a proper power of two edges. Without a duplicate the merger is full, all other sites except possibly the former neighbor of y are full, and that neighbor has at least two incidences. Thus the one-defect comparison gives a dyadic, necessarily opening from x to u. This uses no direct x,u edge in the comparison. In particular if two internal incidences to u are needed at any stage here, the two bivalents just found supply them through different slots.

Suppose x has no such proper power. The last block at y must be nonbridge. Write z,y for its chain ends. Here \(z\ne x\) because A has connected open part and so cannot itself be 2-connected by the preceding parallel-branch observation.

Each separate branch between z and y in this block has just one incidence at z. Otherwise use the full x,z prefix and that branch. If the branch has just one edge at y, omit y and identify x,u as above. The vertex z has at least three incidences, giving the prohibited power at x. If there are at least two at y as well, the branch starts at z with a nonbridge block ending before y, since the branch with connected open part cannot be 2-connected. Retain just that first block along with the x,z prefix, restoring the internal links to u in these retained pieces. Its far end is the only possible deficiency in the same comparison, and it has degree at least two. Again x would have a proper power.

Now take each of at least two separate z,y branches, omit z and merge y,u. This gives a proper power from y without visiting z. They have distinct prices since different branches are private off y,u and an equal price would double to a dyadic. This establishes the two offers.

Every moving vertex incident to a Z is covered in counting by such a component even if both actual offers are at its other end. Select just enough components, for instance one witness per such vertex without repetitions. Each component covers at most two positions and gives three nominal images. Every remaining internal position has an actual link to u and supplies a power through it by [the column test](mixed_aligned.md#ordinary-columns-in-arbitrary-degree). The two moving ends are covered since the graph is 2-connected and has no chord of P. Thus the nominal supply is at least
\[
                          (3/2)(l+1)\ge l+2+l/3 .
\]
The displayed inequality is for the whole nominal supply before discards.

## 4. The price cutoff uses total order

Let b be the number of bundles, \(L\) the total of the rigid moving lengths. Assign a bundle rung the coordinate equal to the sum of the two rail indices at its ends, with both tracks indexed forward. Use the same coordinate for every selected power offer on a moving portion. All are ordered nondecreasingly along both rails since a rigid offer uses its own stationary site.

The sum of the bills of bundle rungs and costs of **all individual** rigid offers is \(O(W)\). In fact different rigid offers use disjoint open interiors outside the rail system except for conflicts within pairs. These interiors cost at most twice their aggregate order. Each price with no interior costs just one and the number of offers is \(O(W)\). Bundle bills likewise count actual individual passages. We may therefore discard all power offers above \(T=\lceil\sqrt W\rceil\), and their conflict mates, at cost \(O(\sqrt W)\) nominal images.

Use an integer dyadic \(2T<D\le4T\). Place two images at each retained offer of price p at coordinate a:
\[
                              a+p,\qquad a-p+D.
\]
Between compatible offers these are all distinct by the power tests. For two prices p,q on different rungs the intervening pieces of the two rails close a simple cycle of length \(p+q+|a-b'|\), where \(b'\) is the other coordinate. One of the portions may be trivial. If both are trivial two distinct unit edges are impossible by simplicity. Equal signs colliding give twice the larger power (for distinct positions the prices would differ), and opposite signs give D. Within a conflicting pair at most one image can coincide. The smaller image of an offer is always its plus image, and the sum of the two gives \(2a+D\). Thus equality of both images would recover the same site pair and price, excluded by the construction.

Consecutive panels have common sites just at their faces and no open conflicts. This applies also if a stationary site persists across many panels. There are \(m+2\) rail sites in the string. Except for at most four end sites each is covered either by a bundle rung or by one of the \(l+2\) sites of a rigid portion including its stationary site. In fact at a site meeting neither, all its incident edges would have to be on the same two unit polygon steps, violating fullness. A site of a face is also covered by this argument, since its only occurrences outside the string would have to pass through an end face.

Let e count repetitions among bundle contacts, counting each occurrence beyond the first at a site. The last paragraph and the two-image bound in \([0,m+D]\) give
\[
  m-2\le 2b-e+\sum_{\rm rigid}(l+2),\qquad
  2b+\sum_{\rm rigid}(l+2)+L/4\le m+O(\sqrt W+1).
\]
Thus \(e+L=O(1+\sqrt W)\).

Remove the rigid panels and every bundle touching a repeated contact. The latter cost at most \(2e\) bundles. In each remaining string, bundles alternate with polygons by the reduced tree rule. Between successive remaining bundles both rail coordinates increase, by just one each since the polygon has at most two edges. Therefore these are ordinary aligned columns on two actual unit paths. For t such consecutive columns their summed bills are at least \(c t^2-O(1)\) by [the quadratic aligned bound](mixed_aligned.md#a-quadratic-consequence-and-a-stationary-consequence). The open interiors are disjoint even with arbitrary attachments at the two poles. Summing over \(O(1+\sqrt W)\) strings and applying Cauchy–Schwarz gives \(O(1+W^{3/4})\) remaining bundles. The number of polygon panels cannot exceed one plus the sum of the other two types, and each costs at most two. This proves (1).
