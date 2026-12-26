# Finite components and pendant sides in the retained law

Use the [uniform-site law](pendant_rules.md) of J, the [small successful branches](small_branches.md), [block faces](block_faces.md) and their hypotheses. This is a written argument. The folds in this proof concern finite transfers of finite marked configurations, with no assignment of infinite prices to a formal graph.

**Claim.** The component is infinite almost surely. Every finite nonempty side at a single site x, meaning a finite component of \(J-x\) with its edges back to x, has one of the following descriptions.

* A small successful W of [the asserted physical form](small_branches.md#the-pieces), with or without its single lead.
* A tree starting with a bridge from x, with D and W decorations including possible small successful branches and original failed trees. Before the W bodies it admits the [failed-tree state reduction](stretched_branches.md#the-finite-calculation). From x there is a finite path in J into this side to a sensitive J site.

Small means finite in the limit. Only the indicated marks and branches are counted in a state. There is no uniform order bound on a small successful W.

## Root a finite side

Record all direct marks, and one old component wherever present, including at sites of higher degree or with a direct mark. Retain the [old bridge description](pendant_rules.md#the-uniform-law-and-decorations) of a chosen failure. In particular the absence of direct marks and an old component certifies that all H incidences are present. Each side at x starts with one block containing x, possibly a bridge. At every other vertex of the block classify the sides going away from x first. We allow stopping at a [rooted obstruction of type I or II](block_faces.md#two-rooted-alternatives-that-cannot-face-each-other). A side containing a stopped test is left unclassified. The obstruction is oriented with its specified point on the way back to x. Its open footprint lies on the far side of that point.

At a nonbridge block a nonroot site with a failed direction, or a direct mark together with an old W, is flagged. At every unflagged nonroot bivalent in the block an additional incidence is required by its H star. An old W alone there uses a true G bivalent. A direct contact alone uses an old D or the sole extra G edge to Y. A small W alone there has no further G exit at its base after its whole branch is restored. Indeed all outward J branches have been classified, all G exits to Y recorded, and a second W or a direct edge at a small W is excluded. Retain the extra entry tests via the small W sockets, and test all branching positions as possible entries. These are precisely the block-face hypotheses; higher-degree sites can also bear flags. An old failed tree at a site makes that J site itself sensitive.

## The bridge step

Suppose the first edge is \(xv\). Count at v each direct mark as D, each old successful decoration or small successful child as W, and each old failed direction or tree child as one failed child. A failed child starts with a bridge and can be reduced, retaining the forbidden distances. There is at most one D and one W. The [joint state calculation](joint_degree.md#the-finite-bound-on-degree-and-size) uses only the D,D distances \(2,6,14\), W adjacency and multiplicity, and the prohibition of three W neighbors:

1. At most two failed children occur.
2. With two, neither D nor W is possible at v.
3. With one, D and W cannot both occur there.

Thus at most two directions besides the parent remain in this count. At least two are needed unless the sole direction is a small W child with two edges at v. A single old component and no other direction would leave only the parent in G, impossible at a nonterminal. A direct incidence alone or a single child reached through a single G edge cannot supply the two additional H incidences without another recorded direction. With just the two-edge small W, pass it on at x by the single lead xv. Its spare v has no additional G edge out of the heart except this lead.

With two directions and no failed child there must be D and W. This W cannot be small or of bounded old maximum by the fixed-price offset test. Hence v itself is sensitive and gives a D,W leaf. With one failed child retain the other direction, and with two retain both children. For an old failed child the sensitive site is already v. Otherwise continue in J into a failed child to its certified site. This proves the state assertion and the path to sensitivity without using any old off-G bridge in the J approach. Additional degree inside a W at a retained site does not invalidate a reduced state.

## The nonbridge step

Let B be the first block, of order at least three, with all child sides at \(B-x\) classified. A flag there gives type I. Without a flag, an old W of infinite maximum there gives type II. A continuing test therefore has only D, small W and old W of finite maximum in the open part.

Keep all of the side, with x and the edges back to it, and the chosen old W bodies at the nonroot sites. Fold all the represented label ends to one fresh point r. This is simple and dyadic-free: a duplicate or a cycle through two different label edges opens at a fixed price on \(Y\cup C\), or already closes physically at a common label. A cycle within one fold is excluded by its success. Fix the finite side in J and all the finite maximum tags before this test. Every site except x,r has degree at least three.

There is an edge to Y since the side cannot have just x as its sole exit in G. There are at least two label edges in total: otherwise there would be just this Y edge, no old components selected and all H stars retained apart from exits to x and one label. A finite transfer is impossible by host 3-connectivity, since the side misses the many other packing sites. Now x and r each have degree at least two, so the one-defect comparison forces **exactly two incidences at each**.

An old W would alone use two edges to C in addition to the Y contact. Thus there is no such old component. At a small child attached to \(z\in B-x\), the child's two label edges would exhaust the budget. Then all sites of \(B-\{x,z\}\) have their whole H stars in B since there are no other children, marks or old components there. This nonempty portion behind at most two sites is impossible. The side is therefore exactly the open block with two distinct D sites away from x. It is a small successful W of the required form, with only the two indicated possible extra G edges at the open sites. No iteration through the interiors of the old W's was used.

## No central site or block

Suppose first a vertex has every side there classified. There are at most two directions counting its own old decorations and direct contacts, by the same state calculation. This is impossible without a parent unless one is a small W with two incident edges. An old component and one direct incidence or one single-edge child alone give at most one G edge, only one old component was chosen, and without any old component the entire degree requirement comes from the counted G edges and direct contacts.

A second W or a direct edge together with this small W is impossible. With just one further failed child, consider the first site z on its bridge from the proposed center. A D at z would close by the bounded offset-two test using its label edge and the bridge back to the spare. A W at z gives adjacent W's. Thus z has two failed children in the retained tree. But the small W at the center supplies a W at z using the single lead along that bridge. This violates the two-child rule. The lead here may be an old failed bridge outside J. Every W,W opening involving the moved W uses the original small W and this additional connector edge, allowed by [the mixed test](small_branches.md#mixed-openings). The third-neighbor comparison uses exactly that lead. Without even the one extra direction the small W cannot supply degree three at its own spare.

Now suppose every side coming into a nonbridge block is classified. The [unrooted block test](block_faces.md#a-block-without-an-exempt-position) permits at most one flagged position v, with no large W elsewhere. With such a flag root the block at v, disregarding all its decorations. The nonbridge step gives a small two-edge W at v. Every side there is now classified, impossible by the vertex argument. Without a flag, there is no large W on the block. Fold all labels as in the nonbridge step. This entire finite component requires at least two Y incidences by the two-exit rule in G. There is no root exception, so at most r can be bivalent, impossible. A central bridge with both vertex sides classified is itself classifiable in either direction, giving a central vertex.

## No finite component

In the block-vertex incidence tree, with nodes for bridges too, an unclassified direction at a vertex contains a rooted obstruction encountered by the recursion. There cannot be two such directions at the same vertex, or pointing away from the same block at different vertices. Their obstructions could be joined through the intervening portion of the tree at their specified points, forbidden by the pair tests.

If no vertex is central, start at any vertex and follow its unclassified direction to a block. Unless that block is central, a different vertex of it has an unclassified direction away from the block. Continue from there. This cannot backtrack since there cannot be two unclassified directions at a vertex. Finiteness gives a contradiction. A singleton was included in the central vertex count.

## The trunk

In an infinite component consider a rooted obstruction arising with every child already classified in a finite side of a vertex. The infinite portion is beyond its specified point. Two such occurrences have disjoint open sides, since a strictly nested obstruction would have prevented classification of a child of the other. Two different root orientations of the same block cannot both have the infinite portion on their root side. Thus two occurrences could be joined at their specified points, also when these agree. At most one such block occurs. Its specified point would be a unique equivariantly distinguished vertex of an infinite unimodular component. Sending one unit per vertex there excludes that event. The classification works on finite patterns with their marks, taking the first applicable type in the stated order. Consequently every finite side is classified.

An infinite strictly increasing chain of nested finite sides is impossible. A classified side has bounded depth of bridges before its terminal pieces, each consisting of one 2-connected block with at most one lead. This bounds depth in the block tree without bounding physical diameter. Thus there are sites lying in no finite side. Otherwise move from inside a finite side to its joint, then to the joint of a finite side containing the first joint, and so on. Each new side contains the previous one, since an infinite direction beyond the first joint cannot be cut off by a vertex inside the previous side.

Call the remaining set the trunk. It is connected: a simple path between its sites cannot enter a one-joint finite side. Every off-trunk component is a finite side at a trunk site, by taking an outermost finite side containing any given vertex. No nonempty finite part of the trunk is behind one vertex there, since restoring the finitely many finite branches at its sites would give a finite side in J. The trunk is infinite by local finiteness. It has positive root probability on every positive-probability invariant restriction, by sending a unit to a nearest trunk vertex. Restricting the root to the trunk retains unimodularity by restricting transports. Its sites can have very large finite branches.

The argument is local. One must still transfer the large-scale geometry of the trunk and recover actual private paths in the original return core.
