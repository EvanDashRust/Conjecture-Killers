# A mixed four-terminal tree bounds the vacated degree

This is a sufficient condition for finding a local signed change of two. It holds for a **single** finite vacated component. It does not invoke a comparison that depends on its size.

**Extension.** With [the supplementary argument](no_shortest_tracks.md) the tracks need not minimize length among pairs avoiding v. In that version the 32 below is replaced by 34 and the bound 160 by 162. Shortestness enters this note only via the paired-tree bound.

## Setting

Use the local two-track hypotheses in [paired vacated trees](paired_vacated_trees.md) and the [rooted block test](rooted_track_test.md), with the latter available at every root and body used below. In particular all tested changes stay inside the allowed window. P and Q are the two tracks, W is a connected clean component off them, and \(v\in W\) is avoided by the original pair. The original pair minimizes total logical length among systems avoiding v. A success is a length difference of one or two, or a bounded signed sum of layout-price differences equal to two. Use a bound at least that in the rooted block test and at least two. All equations proved directly below use at most two roles. Each layout is an actual two-track alternative. No simultaneous use of alternatives in the same module is assumed.

A *mixed tree* T inside W consists of two vertex-disjoint P-to-Q paths internally in W, with distinct ends \(p_1,p_2\) on P and \(q_1,q_2\) on Q, joined by a path internally disjoint from both and lying in W. The joining path ends at internal sites \(h_1,h_2\) of the two respective paths. The tree is a selected subgraph. Additional edges between its sites do not enter its definition. Use \(T^\circ\) for its vertices in W.

**Theorem.** If some mixed tree avoids v and there is no success then
\[
                             \deg(v)\le 160.
\]
This degree is in the simple logical graph. The test applies whenever some component of \(W-v\) admits two disjoint P-to-Q paths with distinct rail ends. Indeed the connector can then be a shortest path between their interiors in that component.

### What the rooted block test gives

For every component U of \(W-T^\circ\), and every site \(x\in T^\circ\) touching U, the graph on U and x is a tree. To see this, take the actual edge(s) from x into U as root edges. Each exit from U to a rail site admits a test against a different site of that rail reached through T from x, since T sees two sites on each rail. Each exit to some \(y\ne x\) in \(T^\circ\) admits a test by two disjoint tails in T from x and y to distinct sites of one rail. Indeed the two paths in T joining \(p_1,p_2\) and joining \(q_1,q_2\) together cover all its edges. An edge of the tree path between x and y therefore separates the ends of one of these two same-rail paths. In the two components on removing that edge, use the disjoint tails to those ends. Each test uses its own fixed tails, which need not work for a different exit. This verifies the testability hypothesis, and a nonbridge block would yield success. Connectedness gives the stated tree.

In detail, the remaining condition of the rooted block test holds because every component of \((U+x)-c\) missing x must have an exit. Otherwise deleting c would isolate it in the logical completion, since every incidence of U is real and retained or counted as an exit. Thus U itself is a tree, and **each** site of \(T^\circ\) has at most one edge into U. Apply this to the component U containing v.

## The signed comparison

Delete \(h_1,h_2\) and the four rail ends from T. There are at most five nonempty open arms, four outer arms and the open connector. For brevity in this proof an arm denotes its ordered set of remaining sites.

Let j be a branch of \(U-v\) attached at \(vu\). Suppose that inside j there are two routes from u to two exits, disjoint except at u, called the left and right routes. Suppose also that v has a left route by another branch i and a right route by a third branch k. All four routes end at their first contact with T or a rail. Suppose each left route can be continued to a fixed rail site L and each right route to a fixed different site R of the same rail, so that **any** left continuation is disjoint from **any** right continuation. These continuations use only T. The two continuations on the same side need not be disjoint.

Use prices A,B for the completed left and right routes out of u, and C,D for the completed left and right routes out of v, respectively. Write r for the price of \(vu\). Compare the four L-to-R replacements of the same rail segment with prices
\[
                    C+r+B,\quad A+r+D,\quad C+D,\quad A+B .
\]
Each is a simple path. In the first two use just one of the two routes on each side of the root edge. In the last two the branches or the splitting directions are disjoint. The opposite rail stays fixed. The first two full layout prices minus the last two sum to \(2r\). A nonbare slot traversed in one layout already gives a unit change, so a bare root edge supplies the required signed comparison.

The same test works if the right routes end directly on the chosen rail at sites \(R_j,R_k\) **on the same strict side of L**, without continuations on the right. Replace R by the appropriate one in each layout. Each right endpoint occurs once on either side of the equation, canceling the corresponding deleted rail lengths. In fact, since L is fixed this cancellation works on either side, though we retain the sign classification for the count.

## Counting

Suppose there is no success.

* There are at most four direct neighbors of v on the two tracks in total. Three on a single track give the usual three-spoke comparison. In detail, for sites in order and gains \(g_{12},g_{23},g_{13}\) against the unchanged track, \(g_{12}+g_{23}-g_{13}\) is twice the middle spoke price. There are also at most two neighbors of v on each open arm of T. That arm lies in a same-rail terminal path in T, itself a valid replacement avoiding v. The same three-spoke comparison applies along the replacement, keeping the rest fixed. Add at most two neighbors \(h_1,h_2\). Thus at most 16 neighbors lie outside U.
* At most 32 branches of \(U-v\) have no attachment to \(T^\circ\). Each is a component of \(W-v\) attached by one edge and is a tree. Apply [paired vacated trees](paired_vacated_trees.md). At most two other branches hit \(h_1\) or \(h_2\) by the one-edge property above.
* In every remaining branch select one route from u to a site on an open arm. There is a second route in a different direction from u to another open arm site or directly to a rail, disjoint from the first except at u. Indeed the degree at u is at least three including the root edge, and in a finite rooted tree every child direction reaches a leaf needing exterior incidences. Distinct T contacts in U are at distinct sites, even for different branches, by the one-edge property. Classify the branch by this selected pair.
* For two **distinct** open arms X,Y, at most two branches have that pair. Use any three with one as j, one as i for X and one as k for Y in the signed comparison. Here there are fixed L,R and disjoint continuations. If both are outer arms, take L the rail end of X, and R the other T end on that rail. From X go outward to L. From Y go to R without visiting the open X arm, possible even when Y has a different color from X. If one arm is the connector, use its route toward the end opposite the other arm, then continue to the same rail as the outer arm's tip. This accounts for at most \(2\binom52=20\) branches.
* For two sites on the **same** open arm, again at most two branches have that pair of types. Otherwise orient the arm along a fixed same-rail path in T, from L to R. Sort three selected branches by the earlier site of each pair. Use the middle branch as j with its earlier site on the left and its later one on the right. Use the first branch's earlier site on the left and the last branch's earlier site on the right. Both left sites precede both right sites, so the four needed continuations work. This accounts for at most 10 branches.
* For a site on one open arm X and a direct exit to one of the two rails, choose a terminal L of T on this rail different from the direct exit's site. Classify by X, the rail, which L, and which of the two strict sides of L the direct exit is on. Three branches of the same type give the direct-exit version of the signed comparison. Indeed use X as the left type and continue to L in T. This accounts for at most \(2\cdot5\cdot2\cdot2\cdot2=80\) branches.

Adding gives \(16+32+2+20+10+80=160\). No attempt is made to optimize it.

## Remaining case

In a failed module above that degree, in **each** component of \(W-v\) the P-to-Q linkage number, counting rail endpoints as vertices, is at most one. For this statement keep the component and its incidence edges to its rail contacts, with no rail edges. Two paths with disjoint sites could be trimmed to distinct contacts with their interiors in the component, giving the forbidden mixed tree. Menger therefore gives a blocking site per component having both colors. The blocker can be a rail site if only a single label of that color occurs. With two distinct labels per color on a component, the blocker must be internal, because after deleting any one rail site the connected interior still joins the two colors.

This conclusion concerns trees avoiding v. It does not rule out a mixed tree through v, or a monochrome separation after v and one further site are removed. It also says nothing about how cheaply the different layouts can be placed on a physical closing cycle.

The case of an internal blocking site with two labels of each color is addressed in [the internal bottleneck argument](internal_bottleneck.md).
