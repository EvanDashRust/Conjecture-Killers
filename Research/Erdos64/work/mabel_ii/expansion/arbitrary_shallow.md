# Linear damage in every shallow block

1 January 2027 UTC. This removes both triangle and degree-excess charges under the independence of high vertices. It uses [bivalent-entrance geometry](shallow_pole.md) and the observation from the independent radial audit that a binary split with one clean side must see a defect nearby.

## 1. The bound

Let P be finite, simple and 2-connected with no C4 or C8. Require high vertices (degree at least four) to be independent. This holds in every subgraph of a global order-then-edge minimum by the edge deletion test. Root P anywhere. Suppose there is no long merger or deep horizontal edge with the definitions of [the pole lemma](shallow_pole.md#1-statement). If z sites have degree below three in P, then
\[
                    \boxed{|P|\le 1000+7100z.}                    \tag{1}
\]
The proof is finite. It needs no order comparison or catalogue.

## 2. The binary splits that continue

Use [the exit rules](shallow_pole.md#2-exit-rules). A merger has no child and has at least three inward neighbors unless bivalent. A site of q one has only a leaf for its ordinary child. The root has at least two ordinary children. A defect is a vertex of degree two.

The proofs of [§§3–4 of the pole lemma](shallow_pole.md#3-when-the-descendants-have-at-most-two-ordinary-children) are local. They require the indicated descendants to be free of defects, and no defect merger rooted at the top's parent when its incidences are tested. Everywhere t was excluded in these proofs exclude every defect in the same location. The only uses are the absence of binary mergers there and full degrees. In §4 the parent p must have q at most two, automatic for a high center with nonroot parent. In particular if v is a child of p with \(q(p)=2\), the D subtree of v has no defect and there is no binary merger rooted at p, then \(q(v)\le2\). Indeed every deeper high split has nonroot parent and the deepest-split argument of §4 applies. Section 3 then forces the ordinary children of v to be leaves.

Call p continuing if \(q(p)=2\) and it has an ordinary grandchild. Their number satisfies
\[
                                   M_2\le5z.                      \tag{2}
\]
The ones with defects in **both** ordinary child subtrees cost at most z by counting branch vertices in the tree joining the root to the defects. Otherwise suppose no defect is a D descendant within the first four actual depth steps below p. Name a child with a defect-free subtree b, and the other a.

Both a and b have ordinary children. Indeed if just one did, its proper descendants could exit to the rest only past it. Neither a cross nor a short merger rooted at p could provide an escape with just one participating branch. This contradicts 2-connectivity. By the preceding local argument and the first rule of [§3](shallow_pole.md#3-when-the-descendants-have-at-most-two-ordinary-children), b has two ordinary children, both leaves. They must be siblings joined by an edge, with cross neighbors c,d in the a branch. No merger rooted at p is possible.

Use [the two local octagons](shallow_pole.md#5-the-two-neighbors-of-the-bivalent-root), with p in place of s. At \(q(a)=2\) no cross or merger can connect the descendants of c,d across the two branches. The two c,d returns through the b side cost five and four, respectively. This forces c,d to have no descendants and only two incidences each. At \(q(a)\ge3\) both c,d are cubic and cannot both have sibling edges. One has a single ordinary child w, itself a leaf. Its horizontal edge would close an octagon through the b side. Two merger incidences at w would both be binary, giving defects in the fourth layer below p. Thus w is deficient in layer three. Every case contradicts the absence of a nearby defect. A defect has at most four D ancestors at those measured heights, proving (2).

## 3. A large split, with arbitrary damage in its last layer

Consider all high sites a with \(q(a)\ge3\). Write U for the ordinary children and W for the ordinary grandchildren of each such a. Every U site has degree at most three, so each branch in W has at most two sites. Within each level of this accounting the sets for distinct a are disjoint because parents are unique.

First mark the W sites that are deficient or have an ordinary child. In the second case their U parent must have q two by the exit rule for a single child. That U site is a continuing binary split. Thus the number of these first marks is at most
\[
                                l=z+2M_2\le11z .
\]
Also mark every W site feeding a merger rooted at a. Binary mergers add at most \(2z\) such incidences over the whole graph. Every group of at least three W parents is disjoint on W from all others. This is the four-step and square test of [the large split](shallow_pole.md#4-a-large-split-needs-a-defect-or-a-binary-exit).

In each such group **at most two** W sites have horizontal neighbors. For three of them the proof of §4 there applies to those three alone. If any two are adjacent, a neighbor of the third gives two four-step paths requiring different branch labels for the same endpoint. Otherwise the three chosen horizontal neighbors have to be distinct and in one branch. All other sites of the group were first marks, since they have just two incidences without ordinary children. Thus there are at most l such groups and they add at most \(2l\) new marks. There are at most
\[
                                  3l+2z\le35z                   \tag{3}
\]
marked W sites in total.

For every a the horizontal graph on W contains all horizontal edges at its sites. As in §4 of the pole lemma it has no six-edge path, and its only possible cycles are triangles, at most one per component. This part of the proof used only the capacity of two per branch, the short-layer distances and the forbidden cycles. Every horizontal leaf or isolated site is marked by (3).

## 4. Incidences paid above a

Define exceptions among U sites in three steps.

1. Include all deficient U sites.
2. Include U sites feeding any merger. Such a merger must be rooted at the parent p of a, unavailable if a is the root. For a nonroot p the high site a forces p to have degree at most three, so \(q(p)\le2\). At a root p of degree at most three there can also be a ternary merger, but at most one. Indeed two such groups would share a W site or give two disjoint four-step paths between the same two branch labels. The former is impossible by the group-intersection rule. Thus this step costs at most \(2z+3\).
3. Include any U site with at least two cross neighbors. This can happen only when p is a cubic root. It occurs at most once under each of its at most three high children, since a different U site of the same a with a cross incidence would violate the cross-edge rule. A high root p cannot have a high child at all.

This costs at most \(R=3z+6\) exceptions over all a. Among the remaining U sites for one a every cross goes to the **same opposite branch** under p. Different cross targets there are distinct by square exclusion. Each of these U sites has at most one sibling edge, at most one cross and no merger cost.

Count next the W components without any mark of (3). Each is an isolated triangle, with three distinct U parents. If any such u has a second W child w, then w has no horizontal edge. Its sibling lies in the isolated triangle, and any cross at w is forbidden by the two different cross targets of its sibling. Thus w is isolated and marked. Assign this triangle to that w. No w can be assigned twice.

In every remaining triangle all three U parents have just one ordinary child each. One of the parents must be exceptional in §4. Otherwise at most one of the three could use a sibling edge and at most one a cross, since a pair of either kind gives a four-step path between the parents, disjoint from the four-step path through their three children. Here sibling edges between the three parents are already excluded by squares, and their cross edges use one opposite branch. Thus at most R further triangles occur.

A horizontal component containing k marks, \(k\ge1\), has at most \(8k\) sites. A tree is covered by paths of at most five edges from a chosen vertex to its leaves. With one triangle use the triangle and paths of at most five edges from it to leaves. A marked isolated site with a triangle assigned to it still costs only four. Therefore
\[
                             \sum_a |W|\le 8(35z)+3R
                                            =289z+18.           \tag{4}
\]

Every nonexceptional U site with q zero requires both a sibling edge and a cross edge. All these sites under a lie on a **single sibling edge** if present. Indeed with two different sibling edges use one such cross on each to the same opposite branch. The last octagon of [§4 of the pole lemma](shallow_pole.md#4-a-large-split-needs-a-defect-or-a-binary-exit) applies. Thus \(|U|\le |W|+\#\text{exceptions under a}+2\). Since \(|U|\ge3\), this gives \(|U|\le3(|W|+\#\text{exceptions under a})\).

## 5. Complete order

The only site with q at least three omitted from §3 can be the cubic root. Consequently
\[
               H:=\sum_{q(a)\ge3}q(a)\le 3(289z+18+R)+3
                                                  \le876z+75.
\]
A noncontinuing q-two site can be the root or an ordinary child of a site counted by H or of a continuing binary split. Thus there are at most \(1+H+2M_2\) of them. In particular
\[
               Q:=\sum_{q(a)\ge2}q(a)\le 2+3H+6M_2
                                              \le227+2658z .
\]
Every q-one site is a child of a site of q at least two, so the ordinary count is at most \(2Q\). The total number of mergers is at most z for the binary ones plus one third the ordinary count for the rest by disjointness of their parent sets. Add the original root. The bound \(1+z+8Q/3\) proves (1).

The assertion allows unbounded degree in the ambient graph. In particular a single site of unbounded q does not get the whole count of its children as a free error term. The proof does use high-vertex independence at the two indicated generations.
