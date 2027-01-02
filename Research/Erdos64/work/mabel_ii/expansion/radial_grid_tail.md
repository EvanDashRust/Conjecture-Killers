# A two-thirds lower bound at the upper end of any terminal gap

2 January 2027 UTC. This sharpens the leading coefficient of [the central test](radial_central.md). It uses the finite detour inputs of that test. No LP, order-dependent exponent, bound on degrees or alignment of different receiver witnesses is required.

## 1. Result

Use any finite simple dyadic-free graph G of order strictly below the one-defect comparison N with distinct terminals. Adding an edge between the terminals if necessary gives a 2-connected graph. All nonterminal sites have degree at least three, apart from at most one possible bivalent. Take two consecutive attained simple terminal prices \(a<b\). Let P be the maximum terminal price and put \(H=P-a,\ W=P-b\). Then
\[
                  \boxed{\displaystyle H<P/3+64(W+1).}         \tag{1}
\]
Thus \(a>2P/3-64(P-b+1)\). In particular the second largest distinct price exceeds \(2P/3-64\). For the highest pair the [bound \(P\le2a+e\)](central_gap.md#2-a-top-gap-costs-at-most-the-lower-price-up-to-one-defect) can still be better at small prices. For a large tail use also [the linear bound with smaller additive coefficient](radial_central.md#6-a-coefficient-below-three-from-two-opposite-crossing-ears).

This is a statement about actual **terminal** paths, including in a receiver whose terminal completion is the only 2-connected graph used for the initial fan property. The completing edge is never used for prices. The following discrete obstruction permits a grid of arbitrary size.

## 2. A contracting integer interval

Fix an integer m at least two and color \(0,\ldots,m\) with letters R,L, with 0 colored R and m colored L. At each L index i take an integer \(u_i\) with \(0\le u_i<m\). At each R index j take \(0\le v_j<m\). The following rules cannot all hold:
\[
  \boxed{\displaystyle
       u_i<m-j,\quad v_j<i\quad\Longrightarrow\quad
                              u_i+v_j\le i-j-2.}                 \tag{2}
\]
Define \(a_i=i-u_i-1\) at L and \(b_j=j+v_j+1\) at R, just for this lemma. The conclusion in (2) is \(b_j\le a_i\). Apply it at \(m,0\). Then \([l,r]=[b_0,a_m]\) is a nonempty integer interval in \([1,m-1]\). For each L site i in it, \(a_i\ge l\) by comparison to index 0. For each R site j in it, \(b_j\le r\) by comparison to index m.

Maintain these two properties. The leftmost l must be R since \(a_l<l\) at an L site, and the rightmost r must be L. A singleton is already impossible. Compare \(r,l\) in (2). Indeed \(u_r\le r-l-1<m-l\) and \(v_l\le r-l-1<r\). Thus
\[
                         [b_l,a_r]\subseteq[l+1,r-1]
\]
is nonempty. Each L index i in this new interval still has \(u_i\le i-l-1<m-l\), and \(v_l=b_l-l-1<i\), giving \(a_i\ge b_l\). Each R index j in it has \(v_j\le r-j-1<r\), and \(u_r=r-a_r-1<m-j\), giving \(b_j\le a_r\). This preserves the properties and strictly decreases the interval until a contradiction.

## 3. Choosing many independent physical ears

Suppose (1) fails. Set \(E=W+1,\ D=8E\), so \(H\ge P/3+8D\). The bound \(P\le2a+3W+2e\), \(e\le1\), of [the block proof](radial_central.md#5-removing-the-additive-two-with-the-block-estimates) gives
\[
           H\le P/2+3W/2+e,\qquad P>40D,\qquad H>2W .
\]
Take
\[
        m=\lfloor P/(9D)\rfloor,\quad T=P/(3m+2),\qquad
                       \Delta=H-(m+1)T.
\]
Then \(m\ge2,\ 2D<T<4D\) by the two bounds on the floor. Also \((m+1)T=P/3+T/3\), so \(\Delta>6D\).

Fix a longest terminal path Q on physical positions \(0,\ldots,P\). A crossing ear has saving at least H, and can be a chord. In each of the disjoint **closed** windows
\[
                    [jT-D,jT+D],\qquad 1\le j\le3m+1,
\]
choose one start of a crossing ear, with the chosen open vertices pairwise disjoint. Here is the selection argument. At most \(9E\) sites on **all** of Q lack such an ear by [the individual contact theorem](radial_central.md#7-individual-contacts-along-the-entire-longest-path), since \(H-W>P/3\). Each window contains at least \(2D\) integer sites. Give each eligible site one ear, recording its off-Q component, or its individual chord as a record in the chord case. A component can contribute at most \(3(\lfloor W/2\rfloor+2)\le6E\) sites over **all windows together**. Indeed split the \(P+1\) path positions into three nearly equal consecutive groups. Their individual spans are below H. In each group the [contact bound](central_gap.md#3-only-linearly-many-contacts-in-each-noncrossing-component) applies to this component's contacts there, since no extreme pair in that group can have a crossing ear between them. A chord contributes at most two starts.

Every list of k windows therefore has at least \(7Ek/(6E)\) distinct records. Hall's theorem gives a different record at every window, as required. Far ends may coincide or even be other starts. Strict order is checked in each subsequent use. This use of a **total** contact bound avoids a factor of m in the error.

## 4. The only price comparison

Say a right-going ear starts at distance x from the left end, ends at distance p from the right end and has length r. Set \(A=p+r\). A left-going ear starts at distance y from the right end, ends at distance q from the left end and has length s. Set \(B=q+s\). Their individual crossing conditions give
\[
                 A\le P-H-x,\qquad B\le P-H-y .                 \tag{3}
\]
Whenever \(x+y<P,\ A\le y-D,\ B\le x-D\), the endpoints are strictly ordered
\[
                          q<x<P-y<P-p .
\]
Take Q to q, use the left-going ear backwards to \(P-y\), reverse on Q to x, traverse the right-going ear to \(P-p\), then use Q to its end. The path is simple because its two open ears are disjoint off Q. Its saving is \(x+y-A-B\ge2D>W\). Therefore
\[
                             A+B\le x+y-H .                    \tag{4}
\]
All comparisons use just two ears, each at the actual ends fixed in §3.

If the two starts have nominal indices from their respective ends summing to \(2m+1\), then (4) applies automatically provided the orientations are as indicated. Indeed \(x+y<P\) and \(x+y-(P-H)\ge\Delta-2D>D\), so (3) gives the required inequalities. Both costs are then at most
\[
                         mT+2D-\Delta<mT-4D .                  \tag{5}
\]

## 5. A color for every index

The starts with indices \(1,\ldots,m+1\) measured from either named end must point away from that end, since their distance from it is less than H. For \(1\le i\le m\) denote the costs of these right-going ears measured from the left by \(A_i\). For \(0\le j\le m-1\) denote the cost of the left-going ear of index \(m-j\) measured from the right by \(B_j\).

At index 0 give the color R and at m give L. Inequality (5) holds for \(B_0\) and \(A_m\) by using their opposite starts at index \(m+1\). For each \(1\le i\le m-1\), take the central start of index \(m+1+i\) from the left. It is at index \(2m+1-i\) from the right.

* If this ear goes left, pair it with the right-going ear of index i from the left. The indices sum to \(2m+1\), so (5) holds for \(A_i\). Color i with L.
* If it goes right, pair it with the left-going ear of index \(m-i\) from the right. Again the indices sum to \(2m+1\), so (5) holds for \(B_i\). Color i with R.

At an L index i and an R index j respectively put
\[
                   u_i=\left\lfloor\frac{A_i+2D}{T}\right\rfloor,
         \qquad    v_j=\left\lfloor\frac{B_j+2D}{T}\right\rfloor .
\]
These are nonnegative and smaller than m by (5). Suppose \(u_i<m-j\) and \(v_j<i\). For the corresponding two arms,
\[
        A_i+2D<(m-j)T,\qquad B_j+2D<iT .
\]
Their actual start coordinates x,y from the left and right therefore satisfy \(A_i<y-D,\ B_j<x-D\), and their sum is below P. Using (4),
\[
         (u_i+v_j)T\le A_i+B_j+4D
              \le(i-j-1)T+6D-\Delta
              < (i-j-1)T .
\]
This is precisely (2), impossible by §2. It proves (1) for every P. No price comparison used a formal terminal edge, and no two edges out of one chosen off-path component had to be combined.

[Deterministic checks](radial_grid_check.py) and [receipt](radial_grid_check.txt) cover all 258,532 indexed assignments at \(2\le m\le5\), 33,762 interval contractions through \(m=257\), 8,000 exact rounded bounds, finite record matchings and 3,000 physical two-ear reversals. These verify the local geometry and arithmetic separately from the inherited comparison results. The [seven-start argument](radial_seven.md) is a shorter demonstration with the weaker leading fraction \(3/8\).
