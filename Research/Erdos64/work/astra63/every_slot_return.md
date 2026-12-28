# An outside interval and a long geodesic from every nonbare slot

No large-gap assumption appears in the statement. The width initiating the argument survives on the **outside** of the returned geodesic. The conclusion also controls the actual upper cost when the starting width is maximal.

## Statement

Take a [least-order failure](bounded_gap_singleton.md) of the additive test \(E(2+L)\ge1\), if one exists. Work at **any** atom of its actual derivation, with marker st omitted. Use the physical and smaller-body licenses of [the wide-slot lemma](wide_return_slot.md). Write \(R=10^9,\ A=10^6(2R+2)\) and \(C=16(A+1)\).

Choose any nonbare slot g supplying an interval \([a,2a+1]\) of width \(w=a+1\). Then inside the opened physical body is a real 2-connected block B, with distinct sites x,y, and an interval of physical simple x,y paths meeting B only at x,y. With \(b=\operatorname{dist}_B(x,y)\), the returned data satisfy
\[
 \boxed{\
     b\ge w/C,\quad [\alpha,\beta]\text{ outside B},\quad
     \beta-\alpha\ge w,\quad 2\alpha-\beta\le 500(2R+2)b .
 }                                                               \tag{1}
\]
The exterior uses the actual g in every choice. In particular \([\alpha+b,\beta+b]\) avoids every dyadic, and **all** simple x,y lengths in B do so on adding any member of this interval.

If w is the largest such width on any nonbare slot throughout the derivation, one can also arrange
\[
                \beta\le 10^4(R+1)C b .                          \tag{2}
\]
This bounds the actual physical cost relative to b. No uniform lower bound on \(w/b\) is asserted. B is a block of a genuine remaining graph. The identification of the sites as exits is relative to that graph. Some third incidences of internal sites may leave B.

## A small block chain after two edge omissions

Let F be the simple 3-connected skeleton, e the formal incoming edge st, and \(g=uv\) also the name of the indicated logical edge. In \(K=F-\{e,g\}\) there are at most two nonbridge blocks and at most one bridge. At least one nonbridge block occurs. Every block lies on the chain from u to v.

Indeed \(F-e\) is 2-connected and K is connected. At any cut vertex z of K, \(F-z\) is 2-connected, so removing at most one further edge cannot disconnect it. Thus neither e nor g touches z. The two omitted edges give a two-edge cut of \(F-z\) and there are exactly two sides, crossed by both. Consequently every cut vertex separates u,v and separates s,t. All blocks lie on the indicated chain, with s and t at its opposite extremities when there is more than one block. An intermediate block cannot have a site besides its two chain articulations, since deleting those two articulations in F would separate that site. Thus every intermediate block is a bridge. Two consecutive bridges would give their common cut vertex degree two even in F. A first or last bridge requires its free end to be incident to both e and g by degree, possible at just one vertex by simplicity. This proves the counts, since a tree with at least two sites needs two leaves.

Restore the real private slots of K. Each nonbridge block becomes 2-connected by the usual bypass test. Every replaced edge has a bypass, each part of its serial expansion after one deletion can reach a surviving end, and after deleting an anchor the other original sites stay connected. Let \(b_i\) be the intrinsic distance between the two distinct chain sites of each expanded nonbridge block. A bare bridge costs one. A nonbare bridge f supplies an interval \([a_f,2a_f+1]\) by the smaller-body test and real joins. Put
\[
        h=\sum_i b_i+\#\{\text{bare bridges}\},\qquad
        W=w+\sum_{\text{nonbare bridges }f}(a_f+1).
\]

## Either construction retains g

If \(W\le (2A+2)h\), take the expanded block B with largest \(b_i=b\). Since \(b\ge1\), we have \(h\le2b+1\le3b\). Return around the chain using g, the indicated bridge interval if present, and a shortest turn in the other expanded block if present. This is simple and independent of all internal choices in B. Its width is W and its fixed cost at most \(h-b\le b+1\). These estimates imply (1). Here every site of B off x,y other than possible s,t retains its full star.

Otherwise take g **and any nonbare bridge** for [the collective test](collective_slot_returns.md). Its quotient is a single loop or a parallel pair, since removing a bridge gives the two components on the chain and g closes the chain. The shortest turn total is h and the width sum W. Thus that theorem yields (1), since \((W-2h)/(2A)\ge w/C\). The single quotient circuit necessarily includes g. A block supplied by the two marked levels may have other boundary sites as indicated there.

This proves (1) in both cases. The second case accounts in particular for a very expensive bridge slot between otherwise close terminal regions. Charging just its logical length on the outside would not have been valid.

## Which intervals must be paid at full cost

For (2), w is maximal in the actual derivation, with each candidate width taken on a true full interval of the form \([a,2a+1]\). This controls each initiating link immediately. We check carefully why it also controls the variable flank chains of the low-hull constructions. The argument concerns the width of a **chosen** interval, regardless of the other prices on that chain.

A compacted nonbare chain C has two boundary sites, all other stars full and no other contacts. Every edge is on a through passage. The interior misses both original markers and the ends of the initiating links. These assertions follow at the first level by the real-contact and formal-leaf rules. At the next level a lost incidence inside the parent center is either at an accessible exit on the low hull or at a marked site entered into the new augmented tree if off that hull. An internal site of C can be neither. Thus the statements apply back in the original expansion, including when a contact happens to be a cut vertex. Choose the chain interval by adding raw intervals of excess at least three on its actual nonbridge blocks, adding all ordinary joins, and truncating above to obtain \([\ell,2\ell+1]\).

We claim \(\ell+1\le w\). At the initial atom no internal site of C is a skeleton anchor by the mixed deletion argument of [the marked count](wide_return_count.md#the-graph-to-be-priced). A through passage thus lies in one slot, and all passages lie in the same slot. Indeed otherwise both boundary sites would be anchors and distinct slots would join the same two anchors. So C lies in one real series slot.

There are two possibilities inside that slot.

* C is a consecutive segment of its chain of blocks, with optional end leads. Take the same through intervals on the children in this segment, and the raw excess-three intervals on all other children. Restoring all ordinary joins of the containing slot, the resulting excess is at least \(3k-(k+1)\ge1\) for k children. Its lower endpoint is at least \(\ell\), so maximality gives the claim. Here it is important to use the raw intervals **before** truncation, since two restored end leads can consume two units.
* C is contained in one child. If C is the entire child the preceding argument applies. Otherwise descend into that child's opening.

For this dichotomy, if C spans more than one block of the slot, any end in the interior of a nonbridge block it enters would separate its continuation from the omitted part of that block upon deletion of this end alone. More explicitly the exit of that block along C is internal to C, and every site of the block other than the proposed interior end is reachable from the exit without that end. It must therefore be in C by privacy. This includes the opposite chain end of the block, whose other direction must also be in C unless the path boundary is there. If that opposite chain end is an outer anchor, its outside stars preclude it being internal. This proves the consecutive-segment assertion. If both endpoints are in one block a simple passage cannot leave that block, by the chain structure.

On descent the child's two roots cannot be internal sites of C by degree two inside the child. If at least one root is outside C, the mixed deletion test again excludes any internal anchor of its opening. If both roots are the boundary pair of C, deletion of the roots leaves a connected interior by the rigid opening rule. Since C is nonbare with all internal stars intact, it must be that entire child. Thus the procedure terminates by strict decrease of physical order, and the claim follows. No hereditary assertion on a selected sub-menu of a body is used.

## Bounding the actual upper endpoint

In the first construction the return has at most two variable intervals and fixed cost at most \(b+1\). In the second it has at most two initiating intervals and at most \(2R+1\) chain intervals per level, over at most two levels. Its fixed cost is at most \(2(2R+1)b+14K\), with \(K\le2(2R+2)b\) in [the return selection](collective_slot_returns.md#keeping-a-wide-outside-return). Each variable interval costs at most \(2w\) at its upper endpoint by the preceding argument. Adding and using \(w\le Cb\) proves (2).

There is still a logical distinction between increasing slot widths and increasing circumference. For example, this statement does not exclude all slots having bounded qualifying widths and very large other passage prices. A cap on the b in (1) would cap the qualifying widths. It would not by itself supply a logical-order cutoff or eliminate an entirely bare atom. The theorem uses no asymptotic sequence, numerical detour margin, or proportional interval hypothesis.

## Review and reproducibility

The [first review](wide_return_review.md) checks the anchor cuts and the marking of the retained regions. The [joint review](joint_return_review.md#every-slot-return) checks the quotient, outside independence and the cost bound. The [private refinement](private_refinement.md) explains how to use the tests on proper two-direction blocks at a V-minimum without assuming all smaller bodies in the universe pass. At the initial marked chamber of the present construction, a lost star of a slot end is already on the base and any other lost star off it is marked. This is the same invariant.

Run `python -B check_every_slot_return.py` and compare the [receipt](check_every_slot_return.txt). Independent depth-first block enumeration covers all 198,360 ordered omissions in the 1,795 labelled 3-connected simple graphs of orders four through six. All four possible combinations of one or two nonbridge blocks and zero or one bridge occur. The arithmetic controls test occupied price bands, the cutoff inequalities, and 1,029 power triples. These verify finite subcalculations. No model of a full dyadic-free expansion is asserted by the test, and the general proof has not been formalized in Lean.
