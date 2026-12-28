# One- or two-step changes on every feasible pairing

**Theorem.** Let K be finite, simple and 2-connected, with four distinct bivalent ports and all other vertices cubic. Exclude squares and octagons. Assume that at least three edges leave every nonempty vertex set avoiding all ports. Prescribe **any feasible pairing** of the four ports. Among linkages consisting of two vertex-disjoint simple paths joining exactly those pairs there are two total lengths differing by one or two.

There is no order bound and no assumption about any other pairing. In particular a pairing may remain unavailable. We do not claim one of the two lengths is the minimum.

Use the bivalent lemma, the cyclic component argument, and the same-rail part of the tree calculation of [minimum steps](minimum_steps.md). We keep every endpoint fixed throughout. The earlier proof used a shorter route with a different pairing in one case at a fork and when comparing rungs. Here we give the replacements for both uses. In the new part one needs just the minimum over this pairing, together with a minimum component count at that price.

## Rails and the last fork

Suppose there is no step for the specified pairing. Choose rails P,Q minimizing total length for that pairing and then **minimizing the number of components left after deleting both rails**. Orient the rails independently. Every rail site has one extra incidence, including each port. The signed gains of all single-rail ear replacements are nonnegative. Together with zero they have no two distinct values at distance one or two. For a single-rail ear of cost h spanning a gap x this gives a gain \(h-x\), and \(h+x\) is neither four nor eight. Thus there is no same-rail chord or outside site with two neighbors on one rail. For two disjoint P,Q rungs the total of their two lengths and the two absolute rail gaps is neither four nor eight, by their actual cycle. No order condition on two rungs is used.

The proof in [minimum rails and their cyclic attachments](minimum_steps.md#minimum-rails-and-their-cyclic-attachments) uses only single-rail changes and excludes all cyclic off-rail components. It applies at **every** minimum of this specified pairing, regardless of the tie-break. A remaining component is a tree. It cannot be a singleton. A leaf contacts both rails, each degree-two tree site contacts one rail, and a fork of degree three has no contact.

We record exactly what is used from [the tree calculation](minimum_steps.md#tree-verification-without-congruences). Along an initial path from a leaf, three successive unary sites cannot have contacts in order P,Q,P or Q,P,Q. Indeed put the leaf at zero on each rail. The first P contact has absolute coordinate 3, the second Q contact absolute coordinate 1. A further P contact must have absolute coordinate 2, giving an octagon by using the leaf rung and the rung between the last two contacts. Four successive unary sites are impossible. A path component can only be a single edge. In a tree with a fork choose a final fork u with two pendant branches. For the numbers of unary sites \(r\ge s\) along those branches, all cases were excluded by single-rail gains and the cycle tests except \(r=1,s=0\). In that case the only remaining positions, after translating and reflecting, are
\[
  \text{leaf }a:(P_0,Q_0),\qquad
  \text{unary }w:P_3,\qquad
  \text{leaf }b:(P_2,Q_{\pm5})
\]
with tree edges \(aw,wu,ub\). The signs no longer matter. The local verification in [the checker](check_every_feasible_steps.py) also tests these assertions directly, omitting every comparison that changes the pairing.

Replace the segment \(P_0P_1P_2P_3\) by \(P_0awP_3\). This retains the price and the pairing. The residual tree at u is nonempty, containing b and the third branch. It is joined to the former \(P_1,P_2\) by the edge \(P_2b\). If the remaining incidence at old \(P_1\) enters the residual tree it makes an off-rail cycle, impossible. If it enters another old component, that component merges with the residual tree, contradicting the tie-break. Thus the incidence must have been a direct rung to Q. But now old \(P_1\) is a leaf followed by unary sites old \(P_2,b,u\) contacting the new P, then Q, then the new P, a forbidden prefix. Hence every off-rail component is a single edge. The conclusion holds again at every tie-minimum.

## Four direct rungs

We use a direct rung to mean an actual edge between the rails. For any four such edges with their P ends in increasing order, the two middle ones cannot have the two extreme Q ends. Equivalently the four permutations \(2143,2413,3142,3412\) are forbidden.

Indeed remove the intervals between ranks 1 and 2 and between ranks 3 and 4 on each rail. Keep the two tails and the middle interval on each. The direct rungs join the two P tails via the Q middle interval, and the two Q tails via the P middle interval. Both paths are simple and disjoint and the pairing is unchanged. Each removed interval costs at least one. If the total exceeds four we shortened. In equality the four removed edges and four rungs form a simple 2-regular graph alternating between the two edge types. It consists of a square pair or an octagon.

## A two-leaf edge and its immediate neighbors

Suppose an off-rail edge uv remains. The P sites contacting u and v have gap three by the same-rail test at \(h=3\), and so do the Q sites. Choose independent directions and origins so that u contacts \(P_0,Q_0\) and v contacts \(P_3,Q_3\). Negative indices mean earlier sites when present.

The following operation will be called a flip. Replace \(P_0P_1P_2P_3\) by \(P_0uvP_3\), or use the analogous Q replacement. Both \(P_1,P_2\) must have had direct rungs. Otherwise at least one of them attaches to a different old off-rail component. The flip loses uv while the two old middle sites, which are adjacent, join a surviving component. This decreases the number of off-rail components. Thus the flip replaces uv by the single off-rail edge between old \(P_1,P_2\), preserving both minima. In particular the Q images of \(P_1,P_2\) have gap three. Applying the other flip separately, both \(Q_1,Q_2\) have direct rungs and their P images have gap three. This entire argument can be used after any sequence of flips.

**Local rule.** In the above aligned directions the Q images of \(P_1,P_2\) and the P images of \(Q_1,Q_2\) occupy respectively
\[
                  [q,q+3],\qquad [p,p+3]
\]
at the two ends of each interval. Both intervals are disjoint from their own \([0,3]\), both are on the same side of \([0,3]\), and both pairs of images are in **decreasing** order.

To check disjointness, any overlap means that one of \(P_1,P_2\) reaches one of \(Q_1,Q_2\), since 0 and 3 are occupied by the two leaves. Edge \(P_1Q_2\) makes an octagon via \(P_3,v,u,Q_0\) and the two intervals of cost two. Likewise \(P_2Q_1\) by reflection. Thus by reflecting both rails if needed we have \(P_1Q_1\). Let \(P_2Q_y\) and \(P_xQ_2\) be the other direct edges. Each of x,y is \(-2\) or 4. Opposite choices give an octagon using those two direct edges.

If both equal 4, replace the two segments from 0 through 4 by
\[
             P_0P_1Q_1Q_2P_4,\qquad Q_0uvP_3P_2Q_4 .
\]
Their total is nine in place of eight, a step. If both equal \(-2\), flip P. The new off-rail edge has Q contacts \(-2,1\). Its Q middle sites \(-1,0\) must reach P positions at gap three. The image of \(Q_0\) is now P position 1, namely u. The image of \(Q_{-1}\) must therefore be 4, since \(P_{-2}\) still contacts \(Q_2\). This edge \(Q_{-1}P_4\) was present on the original rails. The separate Q flip gives \(P_{-1}Q_4\). Now the original P positions \(-2,-1,2,4\) have images \(2,4,-2,-1\), a forbidden pattern.

Thus each image interval has initial coordinate at least 4 or at most \(-4\). Suppose \(p\ge4,\ q\le-4\), using simultaneous reversal or exchange of rails if needed. Choose \(i,j\in\{1,2\}\) with direct edges \(Q_iP_{p+3},P_jQ_q\). Use the two replacements
\[
       P_0uQ_0\ldots Q_iP_{p+3},\qquad
       Q_qP_j\ldots P_3vQ_3.
\]
Each has length at most five. The old segments together have length at least fourteen. The two new paths are disjoint and join the same ends on each rail.

We can now assume \(p,q\ge4\) by simultaneous reversal. If either direct pair is increasing, exchange P,Q to take \(Q_1P_p,Q_2P_{p+3}\). Choose \(j\in\{1,2\}\) with \(P_jQ_{q+3}\). Use
\[
       P_0uvQ_3Q_2P_{p+3},\qquad
       Q_0Q_1P_p\ldots P_jQ_{q+3}.
\]
The first costs five. The second costs \(p+3-j\), traveling backward along P from p to j. Their sum is less than \(p+q+6\), and again the new paths are disjoint with the old pairing. This proves the local rule.

## Three successive flips

Keep the coordinates fixed on the rail positions even as their occupants change. At an off-rail edge whose contacts run in opposite order on the two rails, the local rule is read by reflecting just one rail **for that test**. Thus in the original coordinates the direct pairs are increasing there, and their image intervals lie on opposite sides of the active intervals.

Initially use the aligned directions and choose both image intervals to the right. Denote by b the initial coordinate of the Q image interval. We have original edges
\[
                         P_1Q_{b+3},\quad P_2Q_b,\quad b\ge4 .
\]

1. Flip P on \([0,3]\). The new off-rail edge has contacts \(P_0,Q_{b+3}\) and \(P_3,Q_b\), in opposite order. The P middle positions now lead to \(Q_0,Q_3\), to the left of the active Q interval. By the rule the Q middle positions lead rightward in increasing order. For some \(a\ge4\) this gives
\[
                        P_aQ_{b+1},\qquad P_{a+3}Q_{b+2}.
\]
Neither endpoint of either edge has yet changed occupant.

2. Flip Q on \([b,b+3]\). The new off-rail edge has contacts \(P_a,Q_b\) and \(P_{a+3},Q_{b+3}\), in corresponding order. The new Q middle positions lead to \(P_3,P_0\). Both P middle positions thus lead leftward in decreasing order on Q. For some \(d\le b-4\) we have
\[
                        P_{a+1}Q_{d+3},\qquad P_{a+2}Q_d .
\]
These again are original edges. The P positions did not change in step 1, and the Q positions lie below b.

3. Flip P on \([a,a+3]\). The new off-rail edge has contacts \(P_a,Q_{d+3}\) and \(P_{a+3},Q_d\), in opposite order. Its new P middle positions lead to \(Q_b,Q_{b+3}\), to the right of the active Q interval. Thus \(Q_{d+1},Q_{d+2}\) lead to \(P_c,P_{c+3}\) for some \(c\le a-4\). These cannot be P positions 0 or 3. Both those positions still lead to Q positions \(b+2,b+1\) respectively by step 2, which are above \(d+2\).

Consequently at least one of \(c,c+3\), say z, lies outside \([0,3]\), and \(z\le a-1\). This yields an edge
\[
                    P_z Q_j,\qquad j\in\{d+1,d+2\}.
\]
It belongs to the **original** rails, since neither P flip changed position z and the Q flip changed neither of the indicated positions. This detail allows overlaps of nonconsecutive image intervals. There is no assertion that the six intervals used so far were mutually disjoint.

Now use only the original direct edges above. If \(z<0\) take P positions \(z,1,a+2,a+3\). Their Q images are \(j,b+3,d,b+2\), with the two extremes in the middle since \(d<j<b+2<b+3\). If \(z>3\) take P positions \(2,z,a,a+1\). Their Q images are \(b,j,b+1,d+3\), again with the two extremes in the middle since \(j<d+3<b<b+1\). Each is a forbidden four-rung pattern. This rules out every off-rail edge.

## When all rungs are direct

The rungs now give a bijection between all sites of P and Q. There are at least two positions. No two consecutive positions on one rail can have consecutive images, by square exclusion. We include a short permutation argument to make clear the use of the forbidden patterns.

If neither extreme P position maps to an extreme Q position, take the two P extremes and the two preimages of the Q extremes. The latter are strictly internal. These four direct rungs have the two extreme Q images in the middle, impossible. Otherwise remove the matched pair of extreme positions. The remaining positions form contiguous intervals on both rails. Repeat down to two positions, which give a square. See also the [independent audit and ten-site control](audit_feasible.md).

The contradiction completes the theorem. It requires neither girth above eight nor any minimum graph for the Erdős–Gyárfás question.

## Consequences and controls

In [the independent cycle transfer](fixed_shore_transfer.md), an already visited double passage can now be varied on its actual existing matching. No orientation change at any other shore is necessary. The one- or two-step pair may be located elsewhere in that matching's spectrum, so a shortening at the price of an arbitrary given linkage is still not established.

Run the [independent checker](check_every_feasible_steps.py) with Python and assertions enabled and compare its [receipt](check_every_feasible_steps.txt). It tests the local tree reduction with no reversal inequality, the direct patterns, the overlap and disjoint short substitutions, and the coordinate consequences of the flips. The hand proof does not need an unbounded computation.
