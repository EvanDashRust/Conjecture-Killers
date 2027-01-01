# A shallow obstruction with at most one bivalent, at every root

1 January 2027 UTC. This removes the comparison with \(N>15200\) for blocks having zero or one defect in [the two-event argument](two_events.md#3-why-a-serial-string-cannot-consume-the-estimate). The case of two defects with a bivalent entrance is [the separate hand proof](radial_pole.md). Both results use only the small forbidden lengths and local degree hypotheses.

## 1. Statement and common rules

Let P be a finite simple 2-connected graph avoiding C4 and C8, with no adjacent vertices of degree at least four. Suppose at most one vertex t has degree two. At **every** root o there is a mandatory jump of length at least five or a horizontal edge with mandatory LCA more than two layers back.

Suppose otherwise. Use the [exit rules](shallow_pole.md#2-exit-rules) throughout. Let D be the shortest-path dominator tree rooted at o. An ordinary vertex has one inward edge. Write q for the number of ordinary children. Every merger has only its inward edges, uses at least two different branches at its jump root and lies three layers below it. Only t can be a binary merger. At a vertex p let U be its ordinary children, the branch labels, and W its ordinary grandchildren. The sites in W with the same parent form one branch. An edge of the horizontal graph on W is either a sibling edge or a cross between branches. All horizontal incidences at these sites are included. Call the sets of W sites feeding a single merger rooted at p groups.

Recall these tests from [the large split argument](shallow_pole.md#4-a-large-split-needs-a-defect-or-a-binary-exit).

* A simple two-step path between W sites in W and its mergers requires different branches. Four steps require the same branch. In particular sibling edges form a matching. Cross edges from two different sites of a branch must go to the same opposite branch, to different targets.
* Groups are disjoint. Two common sites give a square. With one common site the four-step test would force both groups binary. Two groups cannot even use the same two branch labels, since their separate four-step paths between those parents would give an octagon. Thus at \(q(p)=3\) there is at most one group.
* When each branch in W has at most two sites, a group has at most two horizontally active members. Otherwise among three active members, an adjacent pair and a horizontal neighbor of the third violate the four-step test in one of the two orders. With an independent triple, their three chosen neighbors are distinct by square exclusion and forced into one branch. In this branch-size regime each horizontal component on W is a tree or has just one cycle, a triangle. It has no six-edge path. These purely local statements are proved [there](shallow_pole.md#4-a-large-split-needs-a-defect-or-a-binary-exit).
* A W triangle has three different parents. At most one of those parents uses a sibling. Sibling edges within the three give a square, and two to outside sites give a four-step path between the parents through p, closing with the four-step path through all three triangle corners. For the same reason at most one of the three parents can use a cross, since distinct parents taking crosses go to the same opposite branch above p.

A site of q one has just a leaf for its ordinary child. A full W site with no ordinary children and no merger incidence needs at least two horizontal edges. Having no ordinary children at a site also precludes any merger rooted there.

## 2. The only possible binary split that continues

Suppose \(q(p)=2\) and p has an ordinary grandchild. Write u,v for its two ordinary children. They both have children, since otherwise the proper descendants on the only continuing branch could exit only past their parent. Use [the exit rules](shallow_pole.md#2-exit-rules) here. In particular there is a cross or a group joining the two W branches, or the same cutvertex obstruction applies.

First suppose \(q(u),q(v)\ge2\). Restrict to p and its D descendants, with the induced edges, rooted at p. Every site other than p,u,v retains its entire star. Indeed the short sibling, cross and merger rules for any such site keep every incidence in this subtree. Its distances from p are the old depths minus the depth of p. Every shortest path to p extends to one to o, and the same is true at u,v. Thus the short orientation is inherited. There is no edge down from p in this subgraph other than to u,v. A merger using p as an inward predecessor would have its jump root above p and another arm bypassing p. Consequently p becomes bivalent and u,v have degree at least three.

This restricted graph is 2-connected. Deleting p leaves the two branches connected by the cross or group above. All remaining sites can reach one of u,v by their inward paths. On deleting any other vertex, p and the surviving first-level sites remain connected. A component missing all those sites could not escape in P either. With one additional bivalent this contradicts [the bivalent entrance theorem](radial_pole.md). With none, both child subtrees are free of defects and there is no binary merger. [Sections 3–4 of the pole proof](shallow_pole.md#3-when-the-descendants-have-at-most-two-ordinary-children) force two leaves on each side, all needing sibling and cross edges, giving a square.

We may therefore take \(q(u)=1\). Its child i is a leaf. Unless a binary merger is rooted at p, i itself must be t, since it has at most one cross, no sibling and no available merger. Then the v subtree is defect-free. By the same local §§3–4, v has at most two children and they are leaves. They cannot achieve full degree with only one available cross in total.

Hence t is the binary merger rooted at p. Its parents are i and some k under v, and i also needs a cross. If v has two children they are leaves by the same §§3–4 applied below v. The cross and the merger must pay different children under v and those two must be siblings. That gives a square through i and t. If \(q(v)\ge3\), use the leaf assertion at the start of [the hand closure, §2](radial_pole.md#2-if-t-is-the-merger-rooted-at-s). Its proof uses no bivalence of p, only the two branches at p, a single binary merger there and no defects in the v subtree. All v children are leaves. There are too few incidences, as all but k need crosses. This leaves \(q(v)=1\).

The only possible continuing split has therefore the following literal paths between u and v,
\[
                     u-p-v,\qquad u-i-k-v,\qquad u-i-t-k-v.
\]
There is at most one such split. Any exterior u,v path missing p,i,k,t internally has length outside
\[
                              \{1,2,4,5,6\},                         \tag{1}
\]
by completing with one of the displayed paths.

A bivalent root would be the only defect, so could not continue. Without any grandchild its two neighbors could have degree at most two. Thus the root has at least three children. No site at depth at least two can have q at least three. Indeed its ordinary parent would have at least two children by the one-child rule, and at most two by high independence. The split just analyzed cannot have such a child.

## 3. A cubic root

Now take U,W at the root. Suppose \(|U|=3\). There is at most one group J. A branch is called clean if the D subtree at its parent contains no defect. At least two branches are clean. A binary J would make all three clean.

In every clean branch all W sites are leaves. For a branch parent a of q at most two use [the small split rule](shallow_pole.md#3-when-the-descendants-have-at-most-two-ordinary-children) and the depth bound of §2. If \(q(a)\ge3\), its children are cubic and its ordinary grandchildren are leaves by the same rules. As in [the proof for a high branch](radial_pole.md#2-if-t-is-the-merger-rooted-at-s), there is no merger rooted at a. All components on its ordinary grandchildren would be isolated triangles, since each is a leaf needing two horizontal edges. A parent of one of these triangles' corners has just one ordinary child, since a second child would need a cross whereas the first uses two different target branches. The three parents need one more incidence each, with at most one sibling and at most one parent taking crosses by §1. Thus one uses J and there can be only one such triangle. Write f for the parent using a sibling z, and g for the one using a cross to \(g'\). The site z has no child and does not feed J. Hence z also takes a cross, to \(z'\), with \(g',z'\) distinct children of a common b by §1. Writing \(f_1,g_1\) for the triangle corners under f,g, the cycle
\[
                            z-f-f_1-g_1-g-g'-b-z'-z
\]
has length eight. This proves the leaf assertion. Each clean branch is nonempty since its parent needs full degree. Each has a cross, since without one every site would need both a sibling and J, and only one could use J.

Suppose some two branches have at least two crosses between them. These use distinct sites on each side by square exclusion. No cross can then meet the third branch by §1. The two matched branches are therefore clean. If J meets both, use [the two matching argument](radial_pole.md#2-if-t-is-the-merger-rooted-at-s) there after the leaf assertion. The two sides have size at least two, J supplies a two-edge path between the two designated sites, and the only horizontal edges at these sides are their own siblings and their mutual crosses. Every square or octagon in that argument still exists, regardless of any third parent of the merger or third neighbor of the root.

Otherwise, on a side missing J each site needs both a sibling and a cross. At most one sibling pair can have both ends crossing by the octagon in that same argument. Thus there are exactly two sites and two crosses. On the other side any additional site beyond the two matched ones would need J and a sibling, leaving all three sites in need of a sibling matching. With only the two matched sites at least one still needs a sibling, and we get a square. This eliminates multiple crosses between a pair of branches.

Hence each branch with crosses uses a **single** active site. Indeed two active sites would require two crosses to the same opposite branch by §1. A clean branch either consists of that site x alone, in which case its parent needs a sibling among the root children, or else consists of x and one inactive site \(x'\). In the second case \(xx'\) is present and \(x'\) uses J. In the first case x needs J when it has just one cross.

* If the three active sites form a triangle, a clean singleton branch is impossible by a square via its parent's sibling. Two clean branches of size two would give adjacent high active sites.
* Let the crosses form a path \(x-y-z\). If the middle branch is clean it has size two by the same square. Take x to be a clean endpoint. For size one we have a square \(x-J-y'-y-x\), writing J also for the merger. For size two the path \(x'-J-y'-y-z\) violates the four-step test. If the middle branch is not clean, both endpoints are clean. Two singletons give a square through J. Two doubletons give \(x'-x-y-z-z'\) in violation of the four-step test. With x a singleton and z in a doubleton, use \(x-J-z'-z-y\).
* With just one cross \(xy\), these two branches are clean. Two singletons need two parent siblings. They cannot pair with each other by a square and cannot both use the third parent. One singleton and a doubleton give \(x-J-y'-y-x\) as before. Two doubletons need J at \(x',y'\). A third member w of J gives \(w-J-x'-x-y\) violating the four-step test. A binary J makes the third branch clean, needing another cross.

There must be a cross since two branches are clean. This settles the cubic root even when two or three of its children are high.

## 4. A high root, no continuing binary split

Now \(|U|\ge4\). Every U site is cubic except possibly t, so each branch has at most two W sites. First assume there is no continuing split. All W sites are leaves. Denote by F their horizontal graph.

Every group of size at least three must contain an F-isolated site by §1. Such a site must be t, since it has just a parent and the one merger. There is therefore at most one group. It is either binary with merger t, or ternary with members t,x,y where t is F-isolated. In the binary case denote its two members by x,y. If a group exists then every U site is cubic and has at least one W child. Hence \(|W|\ge4\).

There is no triangle in F. Indeed a second child at any of its three parents could have no cross because the first child already uses two different target branches. This second child must be t or use a group. In the ternary case, if this child is x or y, a sibling edge to the triangle corner is required. From t via the merger, this child and its sibling one reaches each of the two remaining corners in four steps, impossible. In the binary case use the other group member in place of t for this four-step test. That member cannot be the sibling by the distinct branches, nor a remaining corner by a square. Thus at most one triangle parent can have a second child, necessarily t. Counting also the possibility that t itself is a U site, at least two triangle parents are cubic with a single child and require sibling edges. This violates §1.

Consequently F is a forest. It is nonempty as a vertex set, since all but at most one U site need children. With no group, all but at most one W site require horizontal degree at least two. A singleton component would also be impossible as it would give a site of total degree one. With a group, discard the isolated t if present. The remaining forest is a single x,y path, since these are the only possible leaves and neither can be isolated. Write k for its number of edges. We have \(2\le k\le5\), using \(|W|\ge4\) and the six-edge path exclusion. Length two gives a square with the merger and four violates the branch test.

In the ternary case and for \(k=3,5\), take two steps along the path from either end. Both resulting sites are in t's branch by four steps through the merger. They are distinct, impossible. In the binary case \(k=3\) gives a five-cycle with the merger. Each of the three consecutive W edges has a complementary four-step arc, putting all four W sites in one branch. For \(k=5\) write the path as \(x-a-b-c-d-y\). Its first four steps put d in x's branch, and \(x-t-y-d-c\) puts c there too. This is again impossible.

## 5. A high root with a continuing binary split

The split must be at a U site p, since the child of a site of q one is a leaf and any higher continuing split would be unique by §2. Call its W children x,y, so (1) applies with x,y as endpoints. All other W sites are full leaves. The sole defect is the binary merger below p. In F there is no edge \(xy\), and x,y cannot both have crosses. Two such crosses would go to different children of a common other U parent, giving an exterior four-step path. Take x isolated in F. It needs a group J for its third incidence.

Each group at the root has at least three members and by §1 requires an F-isolated member, which must be x or y. They cannot use one group together, being in the same branch. Thus J has just three members \(x,a,b\). Both a and b require horizontal neighbors. The only possible further group is \(J'\) with \(y,c,d\) when y is F-isolated.

In fact a,b form a two-vertex component of F. For any horizontal neighbor v of a outside \(\{b,y\}\), membership in \(J'\) would give the exterior path \(x-J-a-v-J'-y\) forbidden by (1). Otherwise v needs another horizontal neighbor w. Then \(x-J-a-v-w\) puts w in x's branch, forcing \(w=y\), again violating (1). This applies also at b. If a meets y, then b meeting y gives a square through J, while b meeting a gives \(x-J-b-a-y\). Thus a,b meet only each other, as claimed. The same proof applies to c,d if present.

No triangle can occur in the rest of F. A triangle parent's second child could have no cross. If outside the branch of x,y it cannot be a group member by the two-vertex components just proved, so could not have full degree. Hence at least two triangle parents have only one child and need siblings, violating §1. Outside the isolated x and the two-vertex components, all W sites except possibly y need horizontal degree at least two. A forest under these conditions can have only y as an isolated vertex, with no other sites. Thus y is isolated and needs \(J'\).

We now have precisely the six W sites \(x,y,a,b,c,d\). The parents of the last four are all distinct. Indeed J and \(J'\) already use the common branch p and cannot share another. Denote the four parents by A,B,C,D respectively. Each needs a sibling and p has no capacity. Sibling edges AB or CD give a square. Pairing across, say AC and BD after relabeling, gives
\[
                             A-a-b-B-D-d-c-C-A .
\]
This final octagon proves the theorem.

## 6. Consequence for retained blocks

In the retained incidence forest in [the two-event argument](two_events.md#2-retaining-the-right-part-of-a-shortest-path-tree), every nonbridge block P inherits a shallow orientation at its entrance s. If there are at most two incidences then P has at most two bivalents. With at most one, the present theorem applies directly. With two, s is one of them and [the bivalent entrance hand proof](radial_pole.md) applies. Thus the incidence lower bound of three needs neither an order threshold nor any cycle exclusion beyond C4 and C8. This removes the \(N>15200\) restriction for the local incidence estimates there. Passage to a charge per distinct damaged vertex via the finite boundary program still uses its own comparison guard.

The [local mask checks](radial_pole_check.py) and [receipt](radial_pole_check.txt) use actual simple cycles to test the two-side matching, cubic crossing and high-root path cases after the reductions. The script omits the unseen branches and leaves their contact degrees unconstrained. For a dirty third branch in the cubic case, two displayed W sites suffice to carry the possible cross and a separate group contact. The proof does not depend on this finite control.
