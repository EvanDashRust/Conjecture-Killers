# A hand closure of the shallow bivalent entrance with only C4 and C8

1 January 2027 UTC. This closes [the bivalent entrance](shallow_pole.md) analytically, avoiding both the spare-radius computation and C16. Use only §§2–5 there before the invocation of that computation.

## 1. Statement

Let P be a finite simple 2-connected graph with two degree-two sites s,t and all other degrees at least three. Suppose no two sites of degree at least four are adjacent. From root s, if every inward merger has jump at most three and every horizontal edge has mandatory LCA height at most two, then P has a simple C4 or C8. In particular every pole under those degree and connectivity hypotheses avoiding those two cycle lengths has a long merger or a deep horizontal edge. No order comparison is needed.

Assume P has neither cycle. Keep the notation of [the bivalent-root analysis](shallow_pole.md#5-the-two-neighbors-of-the-bivalent-root). In particular a,b are the two neighbors of s. Denote by C and D their respective sets of ordinary children. All sites at depth two are of this kind. An edge within C or within D is a sibling edge, and those between C,D are cross edges. Each of the three edge families is a matching by square exclusion. Every merger is a leaf of the dominator tree with only its actual inward incidences. A two-parent merger must be t. Every other merger uses at least three branches at its jump root.

## 2. If t is the merger rooted at s

Write c,d for its two actual inward parents in C,D. We first show that **every** site in C,D is an ordinary leaf. We give the argument on the a side.

If \(q(a)\le2\), all its ordinary children are leaves by [the small-branch rule](shallow_pole.md#3-when-the-descendants-have-at-most-two-ordinary-children) and [§4 there](shallow_pole.md#4-a-large-split-needs-a-defect-or-a-binary-exit), as t is not a proper descendant of a and cannot qualify as a merger rooted farther down. Otherwise a is high. Its ordinary children are all cubic. Its ordinary grandchildren W are leaves by the same rules. As in [the large-split proof](shallow_pole.md#4-a-large-split-needs-a-defect-or-a-binary-exit), there is no merger rooted at a. Every such merger would have at least three parents in W, each needing a horizontal neighbor, which the four-step rule prevents. The horizontal graph on W is then a union of triangles, each using three different parents in C. These conclusions use no exclusion at the upper root s.

The three parents of one W triangle each have just one child. A second child would need cross edges whereas the first already meets two different branches. For their spare incidences [the same octagon test](shallow_pole.md#4-a-large-split-needs-a-defect-or-a-binary-exit) permits at most one sibling edge and at most one cross edge among the three parents, with no sibling edge between these three. Thus one of the parents has to be c, using its edge into t. There can be at most one W triangle. If there is one, let f be the parent using a sibling edge to \(z\in C\), and g the parent using a cross edge to \(g'\in D\). The site z is outside those three parents, so has no child and is different from c. It must use a cross to some \(z'\in D\), distinct from \(g'\). With the respective W children \(f',g''\) of f,g, we get the simple eight-cycle
\[
                          z-f-f'-g''-g-g'-b-z'-z .
\]
This proves the leaf assertion on both sides.

If ab is present, no cross is possible by square exclusion. Each of \(C-\{c\}\) and \(D-\{d\}\) would then consist of sites of degree at most two. Thus C and D are singletons, but c and d themselves now have degree two, impossible. Hence ab is absent and \(|C|,|D|\ge2\).

Every site other than c,d on these two sides needs both a sibling and a cross. Each of c,d needs at least one. They cannot both have sibling edges, since with their two siblings u,v the cycle \(s-a-u-c-t-d-v-b-s\) has length eight. If both have cross edges going to sites other than each other, write those edges as \(cv,du\). Now \(s-a-u-d-t-c-v-b-s\) has length eight.

On either side there is at most one sibling pair whose two sites both have a cross. Indeed two such pairs \(u_1u_2,u_3u_4\) in C with cross neighbors \(v_2,v_3\) of \(u_2,u_3\) would give \(a-u_1-u_2-v_2-b-v_3-u_3-u_4-a\). The opposite side is symmetric.

* If cd is itself a cross, every site has a cross and both sides have equal size. The common parity forces c and d either both to have a sibling or neither to have one. Only the latter is possible. Each side has odd size at least three, hence exactly three by the preceding bound. The two remaining sibling pairs together with their crosses give a square.
* Otherwise, up to exchange of sides, c has only a sibling and d only a cross in addition to their parent and t. The matching gives \(|D|=|C|-1\). The D side has odd size at least three, so exactly three, and C has four sites. Write \(cu,vw\) for the two sibling pairs in C and \(yz\) for the one pair in D. Exactly one of v,w is matched to d, or \(vw,yz\) would give a square with the crosses. Name this one w, and label y,z so \(uy,vz\) are crosses. The cycle
\[
                          c-t-d-w-v-z-y-u-c
\]
has length eight.

This eliminates the case of t rooted at s.

## 3. If t lies in one of the ordinary branches

By [the two-neighbor proof](shallow_pole.md#5-the-two-neighbors-of-the-bivalent-root), relabel so that \(q(a)\ge3\), \(D=\{u,v\}\), with \(uv\) and the two crosses \(uc,vd\) for distinct c,d in C. There is no further cross at depth two. The ordinary grandchildren W of a are leaves. Either \(t=c\) (after relabeling) or c has exactly one ordinary child \(w=t\) with no horizontal neighbor. No merger is rooted at s.

If \(t=c\), there is no deficient W site. The W analysis from §2 gives no merger at a, and no W triangle is possible since no parent in C needs fewer than three incidences except c, which has no child. Three parents of a triangle cannot be paid with just the one sibling and one cross allowances. Thus W is empty. Every site in C other than c and d would have at most the edge to a and one sibling edge, contradicting \(|C|\ge3\).

Suppose now \(t=w\). The other edge of w besides cw goes to a merger j rooted at a, using at least three parents. Each W site is in at most one such merger by the [four-step restriction](shallow_pole.md#4-a-large-split-needs-a-defect-or-a-binary-exit). All sites other than w therefore need a horizontal edge. Every merger at a has at most two horizontally active parents. Indeed, among three such parents, if two are adjacent then a horizontal neighbor of the third is different from both by square exclusion through the merger. The two four-step paths in opposite orders through the adjacent pair force that neighbor into two distinct branches. If three are independent, three chosen horizontal neighbors are distinct by square exclusion. Taking four-step paths through the merger places all neighbors in the same branch, impossible since a is high and its children have at most two children each. Thus j is the only merger, with exactly three parents w,x,y.

The only possible horizontal neighbor of x is y. Otherwise a horizontal neighbor \(x'\ne y\) has no merger, so has a further horizontal neighbor \(x''\ne x\). The four-step path
\[
                               w-j-x-x'-x''
\]
puts \(x''\) in the same branch as w. But c has just the one child w and w has no horizontal incidence. This is impossible. By symmetry x,y are joined only to each other in the horizontal graph. The remaining W sites would give horizontal components of minimum degree two, hence triangles as in §2. This use of the three-parent payment deserves one extra check. A triangle parent cannot have x or y as a second child, since that second child has a cross to another branch, conflicting with the two different cross branches at the first child. It cannot have w as a second child, since c has only one. Thus the three parents have one child each and would need three more incidences just as before. No merger is rooted at s, excluding those triangles.

It follows that \(W=\{w,x,y\}\). The other cross recipient d has no child. Indeed it cannot have x or y as a child, since a path \(c-w-j-x-d\) or its version with y would close with \(d-v-b-u-c\) to eight. Name the two parents of x,y in C as f,g. They are distinct from each other and from c,d. Each of d,f,g now needs one sibling edge. Every further C site has neither a cross, a child nor an incidence into a merger and is impossible. Finally c is already cubic via a,u,w, since it is adjacent to the high vertex a. Hence just the three sites d,f,g need a sibling matching, a parity contradiction. This finishes the proof.

The argument uses actual inward predecessors throughout. In particular it does not use the bivalent-root conclusion for an induced branch without having first checked its shortest-path orientation.

The [arbitrary-root proof](radial_no_spare.md) separately handles graphs with at most one bivalent. [Independent local tests](radial_pole_check.py) and [receipt](radial_pole_check.txt) include the matching case above among 10,857 masks. These controls allow unsupplied exterior stars at the stated interfaces. Neither hand proof relies on the enumeration.
