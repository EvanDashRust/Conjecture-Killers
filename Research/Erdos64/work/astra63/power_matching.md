# A linear single-spectrum bound for arbitrary power ears with disjoint tips

30 December 2026 UTC. This proof combines the [unequal-power cut estimate](power_rail_count.md), the [nested-return switch](tripod_normalization.md#a-chain-through-two-nested-returns) and the impossibility of losing an enclosing power price inside its own interval. It requires neither upper prices nor endpoint hypotheses on any absent arm.

## 1. Statement

Let P be a longest simple path between its two specified ends in a finite simple graph with no cycle of dyadic length. Take n ears on P, all \(2n\) tips different, with private open interiors off P. Each has price a power of two, allowing one and two. At price one it is a genuine chord. Let K be the set of distinct savings from P realized by simple paths between the original ends using P and these ears, including zero. Write \(q=|K|-1\). Then
\[
                                 n\le 10^{18} q .                \tag{1}
\]
In particular no single price or single dyadic class is prescribed. No comparison order is needed.

At a longest path in an arbitrary host take one power ear through each desired full component, under the [merger license](power_ear_count.md#2-a-physical-application-including-arbitrary-two-contact-sides). Then \(O(q)\) P sites meet **every chosen pair**. Indeed take the endpoints of a maximal matching. Even if a different power witness in one component is of interest, greedily select witnesses with disjoint tip pairs **and** different components. With \(O(q)\) components excepted and \(O(q)\) sites deleted on P, every remaining component has **all** of its proper power ears meeting the deleted sites. This does not give an estimate on the number of components meeting any one site.

## 2. Laminar and modular reductions

For an ear i on \(x_i<y_i\) write \(p_i\) for its price and \(s_i=y_i-x_i-p_i\) for its saving. Longestness gives \(s_i\ge0\), and equality closes a forbidden \(2p_i\)-cycle except for the excluded duplicated edge. Hence all \(s_i>0\).

In a subfamily of noncrossing intervals, the number of ears is at most q. Indeed use the inclusion forest. The immediate children of i have disjoint closed spans. All choices on these spans add in the local savings set from \(x_i\) to \(y_i\). The new single saving \(s_i\) is absent from this entire sum, because otherwise closing the corresponding simple path by ear i gives \(2p_i\). At price one a span of more than one edge cannot be crossed in a single edge by paths confined to the children, since both outer tips are missed. Thus by elementary integer addition every node increases the local cardinality minus one by at least one. Sum again over the disjoint roots. In particular any triangle-free subfamily in the chord crossing graph has at most \(5q\) members by [Kostochka's five-color theorem as stated by Kostochka and Milans, p. 400](https://kostochk.web.illinois.edu/docs/2016/book13-m.pdf#page=2). All chord tips are distinct, so strict crossings give a circle graph directly.

Suppose the collection is nonempty. Let \(M=\max K,\ g=\gcd K,\ g_0=g/\gcd(g,2)\). We show
\[
                              n\le10^8 M/g .                    \tag{2}
\]
In particular \(q\le M/g\). For two ears ordered \(x_i<x_j<y_i<y_j\) their reversed-middle route has saving
\[
                       s_i+s_j-2(y_i-x_j)\in K.                 \tag{3}
\]
Hence \(y_i\equiv x_j\pmod {g_0}\). In a crossing triangle the middle ear in order of left tips has \(x_j\equiv y_j\pmod {g_0}\), hence \(g_0\mid p_j\). Thus at most \(5q\) ears have \(g_0\nmid p_i\). Set them aside.

In each connected component of the remaining crossing graph, all tips have one residue modulo \(g_0\), using (3) and \(g\mid s_i\). There are at most q components, as one ear from each gives a noncrossing family. Remove the ears containing the two extreme tips in each component, costing at most \(2q\).

The remaining tips have **global separation** at least \(g_0\). Here all comparisons of components refer to the partition before dropping the extremes. For clarity, between any two distinct crossing components the linear hulls of the tips are disjoint or nested, and an inner hull contains no outer tip. Indeed any chord of the second component has all first-component endpoints on just one of its two circular sides. No chord of the first can cross it, and chords living on opposite sides could not be connected by crossings within that first component. Thus the two ends of each second-component chord are in one circular gap of the first component's endpoints. Connectedness by crossings puts the entire second component in that same gap. This gives the asserted hull relation, using both directions in the wraparound case. Any remaining inner tip has a tip of its own original component on either side at distance at least \(g_0\). A remaining outer tip is outside this range. The same reasoning at each retained tip covers disjoint hulls as well.

## 3. Endpoints covered by shorter spans

Write t for the number of ears left, and B for the ordered list of their \(2t\) tips. If \(t=0\) we are done. Use \(r(I)\) for the number of list positions in a real interval I, and \(r_i=r([x_i,y_i])\). On P take the nonnegative integer measure \(\mu\) whose cumulative value at a site v is the maximum total \(s_i/g\) of a family of disjoint closed spans in the prefix ending at v. Their substitutions are simultaneous on P. Thus
\[
                 \mu(P)\le M/g,\qquad
                 \mu([x_i,y_i])\ge s_i/g .
\]
Use \(\epsilon=10^{-6}\) and \(D_0=2^{18}\). Call a tip good if \(\mu(I)\le\epsilon r(I)\) in every closed interval of P containing it. At most \(2M/(g\epsilon)\) tips are bad. Indeed choose a violating interval per bad tip and take an inclusion-minimal cover of those tips from this family. Its depth is at most two since among three intervals at a site one is covered by the union of the other two. Call an ear good when both its tips are good. For a good ear let its scale D be the dyadic floor of \(r_i\). Then \(D\ge D_0\), as \(1\le s_i/g\le\epsilon r_i\).

We bound the good ears whose **left** tip is covered by the span of any good ear of scale at most \(D/64\). Run six sweeps, one per residue of \(\log_2 D\) modulo six. Start each sweep with the empty union of intervals. In increasing scale D in the specified residue perform these operations.

1. Adjoin every as yet uninserted good span of scale at most \(D/64\), from any residue. Retain the earlier union. Every earlier span is of this size too. In particular each has rank count below \(D/32\).
2. Inspect the left tips of good ears at scale D that lie in this union. Use bins of \(D/256\) successive positions of B and a possible shorter last bin.
3. Adjoin all the good spans at scale D.

At step 2 no two inspected tips in one bin belong to the same connected component of the union. To verify this let \(x_i<x_j\) be such tips. We must have \(y_i>y_j\). Otherwise the two ears cross and their overlap contains at least \(D-D/256\) list positions. Its doubled length is at least \(g(D-D/256-1)\), contradicting (3) since \(s_i+s_j\le4\epsilon Dg\).

If the two tips were in one component, choose a shortest chain of previously inserted spans connecting them. Its hull has fewer than \(D/32+D/256+D/32<D\) list positions. In fact the first span contains \(x_i\), the last contains \(x_j\), and the right ends advance strictly. Its last endpoint precedes \(y_j\). The entire chain has depth at most two. All endpoints are distinct and none belongs to either current ear.

The [nested-return switch](tripod_normalization.md#a-chain-through-two-nested-returns) on those helper spans and the two current ears now gives
\[
                  2(y_j-x_i)\le s_i+s_j+\sum_{\rm chain}s_e . \tag{4}
\]
The switch uses only the two tested returns and the helper routes, so has the same hypotheses here. More explicitly take the ordered list of all their tips. Omit P between the first and second, third and fourth, and so on. Insert all chosen ears. The odd helpers in order, the j return, the even helpers in reverse order and the i return form one simple terminal path, by strict overlap of consecutive helpers and separation of nonconsecutive ones. Its comparison with P is (4). The chain hull contains \(x_i\), so its measure is at most \(\epsilon D\). Consequently (4) has right side at most \(6\epsilon Dg\), whereas its left side is at least \((D-1)g\), impossible.

Hence if r inspected tips are in one bin, at least \(r-1\) old component gaps close at step 3. The earliest inserted right span in that bin among the inspected tips covers them all since its count is at least D. The gaps charged in different bins are different, by picking one separating gap between each two consecutive inspected tips within the bin. Mergers over the whole sweep number at most its births, and each new component when born covers at least \(D_0\) previously uncovered tips. There are at most \(2t/D_0\) births in one sweep. The total number of bins across all scales in all sweeps is at most
\[
         \sum_{D\ge D_0,\ D\le2t}\left(512t/D+1\right)
                                \le1028t/D_0 ,
\]
summing over powers of two. Thus at most \(1040t/D_0\) good ears have this left coverage. Reflection gives the same estimate for right coverage.

## 4. Only comparable scales survive together

Keep only good ears with neither tip covered in the preceding test. Every crossing of survivors is between scales of ratio less than 64. Indeed the smaller span of a strict crossing contains one tip of the larger ear. For crossing orders
\[
                         x_i<x_j<x_k<y_i<y_j<y_k,
\]
the two consecutive inequalities in (3) imply
\[
                       2p_j< s_i+s_k.
\]
In fact the sum of the two overlaps equals \((y_j-x_j)+(y_i-x_k)>p_j+s_j\). Yet \(s_i+s_k\le256\epsilon g r_j\) by comparable scales, whereas \(p_j\ge (r_j-1)g/2-\epsilon g r_j\). Thus the remaining crossing graph is triangle-free and has at most \(5q\) ears. Counting all losses,
\[
          n\le7q+2M/(g\epsilon)+2080t/D_0+5q ,
\]
which proves (2).

Finally apply the [mark induction](volume_spectrum.md#an-induction-on-marked-positions) to the ears, marking each left tip. Every nonempty subfamily has (2) for its own savings and own gcd. At any cut, the crossing ears give at most \(10^{14}(q+1)\) marks in that subsystem by [power rail count](power_rail_count.md#1-statement-and-the-only-pair-test), taking the two P segments as the rails. Here \(q\ge1\) and the pricing condition follows from the dyadic exclusion. Thus \(F=2\cdot10^{14}\) suffices in the induction, giving (1) with room.

The proof needs all tips distinct in the merging step. Two ears ending at the same site cannot simply be used in the two-return path in (4). The matching and hitting consequences in §1 preserve this distinction. No formal verification is asserted.

[Finite controls](check_power_matching.py) and [receipt](check_power_matching.txt) test the modular separation, crossing-triple inequality, laminar count and the route in (4). They enumerate small matched diagrams on equally spaced tips with power weights in \(\{1,2,4,8,16\}\), expanding positive edge lengths by private subdivisions. The helper-chain control checks each gap coordinate independently. The asymptotic counting constants do not come from these tests.
