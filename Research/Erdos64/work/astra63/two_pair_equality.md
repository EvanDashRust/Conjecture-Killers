# The last two-region equality is impossible

Continue with the [near-doubling theorem](near_cover_tails.md). Here we rule out **two** regions each having just two contacts. There is a separate one-region, two-contact equality. We do not exclude that one by this argument.

We first give a finite metric lemma for four distinct sites in a full block, and then show why equality forces its hypotheses. The only order inputs are the [site-deficit estimate](site_deficit.md) with its stated dependencies and the comparison in the preceding theorem. All path lengths in the core count real unit edges.

## Four equal cross distances

Let K be a finite simple 2-connected dyadic-free graph below N. Fix two disjoint pairs \(a,b\) and \(c,d\), and suppose every other site has degree at least three in K. Denote shortest and longest simple path lengths by \(d_{ij},b_{ij}\), respectively. It is impossible to have all three conditions
\[
 \begin{split}
  d_{ac}=d_{ad}=d_{bc}=d_{bd}&=h,\\
                     b_{ab}=b_{cd}&=2h,\\
                     d_{ab}+d_{cd}&>2h.                          \tag{1}
 \end{split}
\]
In particular there can be no simple path between one pair visiting both sites of the other. Its beginning and ending portions would cost at least h each with a positive separation between.

### All four on a cycle

The order must alternate, say \(a,c,b,d\). Each of the four sectors has length at least h, and each two consecutive sectors together have length at most \(2h\). So all have length h.

Every ear on the cycle, including any chord, has both ends on a common closed sector. Otherwise consider the following cases up to symmetry. Write e for the ear length.

* An end at a and another on the arc from c through b to d, different from c,d, give a path between c,d longer than \(2h\). Use the sector from c to a, the ear and the portion from its end via b to d if that end is on cb. Reverse the roles of c,d if it is on bd.
* If both ends are interior to adjacent sectors, say at distances x,y from c on ca,cb respectively, use a path from c to d taking the first portion, the ear and the continuation via b, or taking the other portion, the reversed ear and the continuation via a. The lengths are \(2h+e+x-y\) and \(2h+e+y-x\).
* If they are interior to opposite sectors ac,bd, take a through d to the second end, the ear to the first end, then continue via c to b. This also exceeds \(2h\).

Each component off the cycle has two or more attachments by 2-connectivity. Every two of its attachments can be joined by an ear. Hence all attachments are in one closed sector. Indeed an interior point determines that sector, and among just corner sites no three are pairwise consecutive. Assign each component and each chord to its sector.

Every terminal path in one sector enlarged by these assignments has length exactly h. It has length at least h by the cross distance, and can be followed by the next untouched sector to bound it above. All sites other than the sector ends have full stars in that sector. The terminal deficits are at most one each. By site deficit, \(h\ge2h-2\), so \(h\le2\). If \(h=2\), every interior vertex would have to be a common neighbor of the ends, and there is just one such site by square exclusion. Indeed every interior vertex lies on a terminal path, by taking its two disjoint approaches to the ends. These can be taken within the enlarged sector since it has no other exits. This violates fullness. At \(h=1\) the cycle is a square, also impossible.

### Some triple, but no four, on a cycle

Use a two-fan from the fourth site to the cycle, meeting it only at its two tips. The resulting theta has one or more marked sites in each open arm. An arm with none would leave all four on the other two arms. Thus two of the arms have one interior mark each and the remaining arm contains two marks, allowing one of those two to be a pole.

If the two on that arm are paired, join the two singleton marks using the whole double arm, visiting the other pair. Otherwise take an interior mark x of the double arm. Choose a pole so that going from it to x on that arm visits its other mark, possibly at the pole. From the mate of x go to the opposite pole along its singleton arm. Traverse the third arm to the chosen pole and continue to x. Again the path visits the full opposite pair, impossible.

### No triple on a cycle

Use the construction of [the four-site comparison](four_point_linkage.md#four-distinct-sites). A cycle through two marks and a two-fan from a third give a theta with one mark on each open arm, and the last site is off this theta. Add an ear through that site. Attachments in two different open arms would give a cycle through three marks by using the remaining arm and choosing the direction that includes the old mark of the first arm. Thus both attachments are on one closed arm. Its old mark is strictly between them, else replacing the intervening part and using a second arm gives a triple.

Call the outer poles P,Q and the inner poles \(P',Q'\) in that order along the affected arm. Let the two unchanged outer arms have lengths C,D and the two inner arms between \(P',Q'\) have lengths A,B. Each open arm of these four now has one mark. Let Z be the sum of the lengths of the stems \(PP',Q'Q\), and \(W=A+B+C+D\).

If the inner marks are paired, connect them using a longest of the two outside arms and both stems. The two orientations give lengths summing to \(A+B+2Z+2\max(C,D)\). Thus \(4h\ge W+2Z\). The two shorter same-pair routes via one or the other of their own poles give \(d_{ab}+d_{cd}\le W/2\), a contradiction.

Otherwise the pairs go from inner to outer. If \(P\ne P'\), start at an inner mark, travel to \(P'\), along the other inner arm to \(Q'\), on to Q, along the outer arm **not** containing its mate to P, then to the mate. This path is simple even when \(Q'=Q\) and visits the opposite pair, impossible. The reflected argument excludes \(Q\ne Q'\). Hence all four arms now have the same two poles. For either pair, using a longer of the other two arms in both orientations gives \(4h\ge W\). Again the sum of the shorter routes via the poles is at most \(W/2\). This proves the metric lemma.

## Project the two links to one block

Let e,f be the two links on S. Write \(b_e,d_e,b_f,d_f\) for their full core extrema, and use (1)–(3) of [the preceding comparison](near_cover_tails.md#arithmetic-and-the-common-comparison). Equality is necessary:
\[
         b_i=2r_i\le2d_i-2\quad(i=e,f),\qquad 2\Lambda=B+2,
                  \qquad B=b_e+b_f .                           \tag{2}
\]
If J is **any** set of core edges making \(J\cup\{e,f\}\) even, decompose this union into edge-disjoint simple cycles. Summing the lower tests on the cycles using links gives
\[
                   2|J|\ge 2(r_e+r_f+1)=B+2 .                  \tag{3}
\]
The auxiliary paths producing J need not be mutually disjoint. We take their symmetric difference first.

The graph \(H=S+e+f\) is 2-connected. A cycle through both links shows that the block routes in S of the two links have a common block K, allowing a bridge. Indeed if the routes in the vertex-block incidence tree meet at most in one vertex node, a vertex separates them and no simple cycle can use both. See [the common-block proof](connected_exterior.md#common-block-in-the-unit-graph).

For each vertex v of K let its branch be the component of \(S-E(K)\) containing v, rooted at v. Place a red token at each occurrence of a link end and grey tokens at s and t. Every site other than the root of a branch has degree there plus tokens at least three. Each link has ends in two distinct branches. Project them to the branch roots, giving pairs \(a,b\) and \(c,d\) in K. A branch has at most two reds. Every nontrivial branch contains a red, since otherwise its root would disconnect H.

We will use this particular consequence of equality in (2):

* Either S has no bridges, or there are exceptional bridges of **both** classes in the [tail proof](near_cover_tails.md#at-most-two-unpaid-bridges).

Indeed a two-mark-deficit block excludes bridges, and otherwise the upper charge is B plus at most one per nonempty class. In the second case take one such bridge on each side. K lies outside both isolated shores. A block inside one of these shores cannot be on the route of the other link, and an exceptional bridge itself cannot be on both routes. Thus each grey token lies in an isolated shore attached towards K, together with at least one red token there. The two shores are disjoint. In particular if a single branch has both grey tokens, it contains two distinct red sites off its root. If those two red sites lie in different components of the branch minus its root, each component containing one of them has its own grey token.

## Two units over all the branches

In a branch rooted at v let \(b_x,d_x\) be the maximum and minimum lengths from v to a red x, and use zeros at v. For one red take a shortest route to v, for two reds a shortest route between them, and for none take the empty set. Write D for its cost and g for the number of greys in the branch. We claim
\[
                      2D-\sum_{x\ {\rm red}} b_x\le g .        \tag{4}
\]
Tokens count with multiplicity. The assertion is trivial with no red. For one or two reds, the [branch comparison](branch_pair_cost.md) bounds the left side by \(\lfloor3g/2\rfloor\), since \(D\le\sum d_x\). This proves (4) for \(g\le1\). Its weaker bound of three for two greys applies also in every rooted descendant with all tokens at its nonroot sites retained. We explain how to save the one unit in the only case still needed.

If the branch is bridgeless and has one red x, use [site deficit](site_deficit.md) on x and v when distinct. Both terminal degrees are at least two, and at most two other sites are deficient, each by one. Thus \(b_x\ge2d_x-2\). The same argument applies if two reds are present with one at v. Coincident red sites give \(D=0\). When S has bridges and both greys are in this branch, the two red sites are distinct and off v by the preceding paragraph.

For two different reds off v use the rooted incidence tree of vertices and blocks. If their paths away from v diverge at a vertex w, including the case one ends there, use the two separate red parts rooted at w. Use the trivial route for a red at w. The through distance is the sum of the two individual distances to w. The maxima to v include those same individual maxima to w, plus the maximum v,w length **twice**. With the respective grey counts \(g_1,g_2\) below w the resulting bound is
\[
                    \lfloor3g_1/2\rfloor+\lfloor3g_2/2\rfloor
                                 -2d(v,w).
\]
This is at most two unless \(w=v\) and both greys occur in one of the two parts. In that case S has no bridges by the isolated-shore observation. The part holding both greys is bridgeless too, since a union of whole nonbridge blocks retains every cycle in those blocks. Apply the improved one-red bound there.

If the divergence is at a block, it has entrance w and two distinct forward sites p,q, and is a nonbridge. Use subscripts J here for distances and maxima within that block. The remaining parts below p and q cost at most three units in total as above. Inside the block
\[
      b_J(w,p)+b_J(w,q)\ge
         2d_J(p,q)+d_J(w,p)+d_J(w,q)\ge2d_J(p,q)+2
\]
by taking a simple path through the third site in each case. The block therefore saves at least two, since only \(d_J(p,q)\) is needed on the shortest pairing. This proves (4) in every case. All additions of maxima here use independent passages in successive blocks of S.

## The projected sites must be distinct

Let \(M_1,M_2\) be the maximum lengths of the two projected pairs in K. Then
\[
                  B=M_1+M_2+\sum_x b_x .
\]
Use the branch routes above in J of (3), and in K connect the projected roots carrying just one red in any pairing by shortest paths. With H' the sum of the latter lengths, (3) and (4) force
\[
             B+2\le2|J|\le\sum_x b_x+2+2H',
             \qquad 2H'\ge M_1+M_2.                             \tag{5}
\]
In particular no two projected pairs can be identical, since then \(H'=0\). This includes K a bridge. If there is one common root a, name the pairs \(a,b\) and \(a,d\). Using a simple a,b path through d and an a,d path through b gives
\[
                     M_1+M_2\ge 2d_K(b,d)+d_K(a,b)+d_K(a,d)
                                     >2H',
\]
impossible. The four projected sites are distinct.

## Final equality

Now take \(H'\) equal to the lesser of
\(d_{ac}+d_{bd}\) and \(d_{ad}+d_{bc}\), all lengths in K. Let Q be the sum of those two quantities. Paths between a,b through each of c,d give \(2M_1\ge Q\), and similarly \(2M_2\ge Q\). Thus (5) gives
\[
                Q\ge2H'\ge M_1+M_2\ge Q.
\]
The two cross sums are equal. Each of the four through bounds is tight, so the two row sums and the two column sums of the cross-distance matrix are all \(Q/2\). Together these equalities force all four entries to have one value h. Thus \(M_1=M_2=2h\).

All the inequalities in (5) are equalities. In particular all grey tokens are in branches having a red, as otherwise (4) would be strict at a branch with no red. Hence every nonprojected site of K has degree at least three in K. Any branch there would have no red and is trivial, and there is no missing degree at that site in H. Also
\[
      2\sum_x d_x-\sum_x b_x=2,
\]
because there is just one red in each occupied branch. On using the minimum lengths in (2), we obtain
\[
     4\le2(d_e+d_f)-B=2(d_{ab}+d_{cd})-4h+2 .
\]
Thus \(d_{ab}+d_{cd}>2h\). These are exactly the forbidden hypotheses (1) on K. This is the contradiction.

We have therefore excluded every near-doubling cover with at least two regions. The argument also works with overlapping original contact lists, since the projection step treated coincident sites explicitly. With the [one-region result](near_cover_tails.md), only a **single pair in a single region** can survive. Its exact equalities must still be checked against any particular physical menu.

## Checks

The [finite checker](check_pair_equality.py) with its [receipt](check_pair_equality.txt) tests 68,831 selections of candidate exceptional bridges on 23,375 ordered families, then all 5,110 connected square-free labelled graphs of orders three through six. It calculates true simple distances and maxima directly. Among 1,632 two-link inputs, the minimum parity-join bill is always below the threshold required in (3), in 732 cases by just one. There are 67,092 rooted branch checks. A bare twelve-cycle exercises the necessity of the degree condition in the metric lemma. The [independent audit](near_cover_audit.md) includes the separate single-pair example with deficient exterior vertices. None of the finite controls proves the general estimates.
