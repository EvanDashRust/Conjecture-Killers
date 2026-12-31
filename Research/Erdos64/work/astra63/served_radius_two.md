# Coverage by actual marks and an explicit radius-two bound

31 December 2026 UTC. This removes the width assumption in the [full-coverage test](bivalent_full_coverage.md) and gives a finite radius-two count without a maximum-degree restriction, using only a few short lengths and a linear density bound on actual power projections. In particular the graph order in [the radius theorem](radius_N.md) is unnecessary at radius two, when one uses the general hereditary edge bound. We do not make that assertion at arbitrary radius.

## 1. The marked statement

Let F be a finite simple graph with no square or octagon, with some sites marked. Require that no simple path of length two or six joins different marks. Let

* M be the mark set, with no degree bound,
* S be the unmarked sites of degree at least three adjacent to at least one mark,
* U comprise all other unmarked sites,
* b count marked sites of degree less than two.

There is no order or projection assumption for this first result. We have
\[
        |S|\le 9.5 |U|+1.5b,\qquad |F|\le18|U|+4b .             \tag{1}
\]

In particular every nonempty simple graph of minimum degree two whose sites of degree above two each have a bivalent neighbor has a square, an octagon, or a path of length two or six joining distinct bivalents. Take as marks all the bivalents. No connectivity assumption is needed. The same assertion holds for arbitrary marks of degree at least two if all unmarked sites have degree at least three and see at least one mark.

## 2. Short chains among the served sites

Every site has at most one marked neighbor. For a site v in S let \(p(v)\) be this unique mark. Two S sites at the ends of a two-edge path on unmarked sites have different p-values, by the square. At the ends of a four-edge path on unmarked sites, they have the **same** p-value, by the six-edge test. We first record two consequences.

There is no simple path \(v_0,\ldots,v_5\) in S. To see this write \(p_i=p(v_i)\). Then \(p_0=p_4=A_0,\ p_1=p_5\), and \(p_2=B_0\ne A_0\). The labels at \(v_1,v_3\) are different. One must equal \(A_0\), since otherwise
\[
                  p_1,v_1,v_0,A_0,v_4,v_3,p_3
\]
is a forbidden path. If \(p_1=A_0\), then \(p_3=B_0\) by the test on
\[
                  p_2,v_2,v_1,A_0,v_4,v_3,p_3 .
\]
If \(p_3=A_0\) the reversed argument gives \(p_1=B_0\). Hence \(p_3,p_5\) are \(A_0,B_0\) in some order. Now the two disjoint triples \(v_0,v_1,v_2\) and \(v_3,v_4,v_5\), each with its two marks appended, give two internally disjoint four-edge paths between \(A_0,B_0\), a forbidden octagon.

Every cycle on S is a triangle. A pentagon is impossible since the equality at separation four around it makes all its labels identical, contradicting the separation-two rule. Longer cycles were excluded above. No site outside a triangle of S has two neighbors on it, by the square. Nor can a path of two edges out of that triangle have two new sites of S: proceeding two more edges around the triangle in its two directions would force equal marks on two different corners. Thus a component containing a triangle consists of the triangle and pendant leaves. A tree component has diameter at most four. With l leaves and at least two sites, such a tree has at most \(1+2l\) sites, by rooting at a center.

Write I for the isolated vertices of \(F[S]\), L for its degree-one vertices, and t for the number of components containing triangles. It follows that
\[
                         |S|\le |I|+2.5|L|+3t .                     \tag{2}
\]

The bipartite incidence graph of S against U is a forest. Indeed on an alternating cycle with k S vertices, the marks of every S vertex and the S vertex two positions later in the list of S vertices agree by the four-edge rule when \(k\ge3\). At odd k this contradicts the separation-two rule. At even \(k\ge4\), write \(a,b,c,d\) for consecutive S sites. Then \(p(a)=p(c)\), \(p(b)=p(d)\), and these two marks are different. The two disjoint two-edge paths from a to b and c to d, with the corresponding marks added at either end, give an octagon. The case \(k=2\) would be a square. Every site of I sees at least two sites of U. Hence
\[
                                 |I|\le |U|.                    \tag{3}
\]

## 3. Paying for leaves and triangles

A site u of U has at most two neighbors that belong to nontrivial S components. In fact suppose v, w and z are three. Their marks are distinct by the square. If two of them, say v,w, are adjacent, take a further S neighbor q of z. It cannot be v or w, by the square through u. The four-edge paths \(v,w,u,z,q\) and \(w,v,u,z,q\) give the same mark at v and w, a contradiction. Otherwise choose an S neighbor of each, writing \(v',w',z'\). They are distinct by the square. The four-edge paths through u force all three to have one common mark m. At least two of v,w,z have marks different from m. If they are v and w the simple path
\[
                     p(v),v,v',m,w',w,p(w)
\]
gives six. This proves the claim.

At each site of I choose two U neighbors and on U put an edge labelled by that site between them. The resulting graph J is a simple forest by §2. Assign each member of L to one U neighbor, giving an additional label at that vertex. The assignment exists since each leaf has one marked neighbor and just one S neighbor. By the preceding paragraph there are at most two assignments at a single U vertex. Across an edge of J, if each end has another label (an assigned leaf or another edge label), those two labels have equal marks by the four-edge rule: go through the two U sites and the edge label. Since different labels at a single U site have different marks, each end can then have only one other label.

Thus each tree of J carries at most two assigned leaves. If any site has at least three labels, its neighbors have just the connecting edges, and only that site can carry assignments. Otherwise the edge labels already use twice the tree order minus two of the available positions. Consequently
\[
                               |I|+|L|/2\le|U| .                    \tag{4}
\]

On each triangle of S the three corner marks are distinct by the square. None can serve a corner of a second triangle. Indeed if a common mark m sees x and y on the two triangles, take a neighbor a of x on its triangle and a neighbor c of y on the other, with \(p(a)\ne p(c)\). This gives the forbidden path \(p(a),a,x,m,y,c,p(c)\). At most one of the three corner marks on a triangle has a further marked neighbor. Two such corner marks cannot be adjacent, by the square through their triangle edge, and cannot share a marked neighbor. With their two different further marks use the length-two arc of the triangle and the two two-step arms, giving six.

Consequently at least \(2t-b\) distinct corner marks have degree at least two and have no marked neighbor. Each such m at x has another unmarked neighbor y, outside the triangle. If \(y\in S\) and lies in the same S component it is already a pendant. If \(y\in S\) and lies in another component, every S neighbor c of y must have mark m as well. Otherwise use \(p(a),a,x,m,y,c,p(c)\) again, choosing a on the triangle with \(p(a)\ne p(c)\). At most one such c with mark m can be adjacent to y, by the square. Thus y is in I, L or U. These chosen sites y are different for different marks. We get
\[
                            2t\le b+|I|+|L|+|U| .                 \tag{5}
\]
Equations (2), (4), (5) imply the first bound of (1). Every mark of degree at least two has an unmarked neighbor, and each of the \(2t-b\) or more corner marks just counted has at least two. Since each unmarked site sees at most one mark, we obtain \(|M|\le|S|+|U|-2t+2b\). This remains valid if \(2t-b\) is negative. Substituting in
\[
 |F|\le2|S|+2|U|-2t+2b
        \le2|I|+5|L|+4t+2|U|+2b
        \le4|I|+7|L|+4|U|+4b
\]
proves the second bound of (1) by (4).

## 4. An arbitrary radius-two boundary

Let G now be any finite simple dyadic-free graph of order n. Let d count its sites of degree below three. Choose any boundary Y of y sites. Let f count the sites of G at distance more than two from Y, including unreachable sites. For each of the prices \(2,4,8\) assume an A bound on the edge-to-order ratio of the projections in G by equal-length paths with disjoint open interiors off the whole label set. One may take an absolute A by [the linear density bound](hub_links.md#packing-paths-of-a-given-number-of-links). Each projection is simple by doubling, and a cycle of dyadic length there would lift to a physical dyadic. At either true minimum order \(A=2\) suffices because each nonempty projection uses fewer vertices than that minimum.

With \(C=18\) and \(r=36\),
\[
      \boxed{\quad n\le2C(d+f)+
          \big(2C(1+A)+2(1+4A)\big)(1+11A)^r y .\quad}             \tag{6}
\]
For \(A=2\) this gives \(36(d+f)+126\cdot23^{36} y\). This deliberately loose finite bound imposes no independence or neighbor-degree condition on Y.

To prove it begin with \(Y_0=Y\). For \(i=0,\ldots,r-1\) take, separately at each price \(2,4,8\), a maximal collection of paths at that price between distinct members of \(Y_i\) private off the label set. Let \(T_i\) be the union of their open interiors, and set \(Y_{i+1}=Y_i\cup T_i\). Then
\[
                     |T_i|\le11A|Y_i|,\qquad
                     |Y_r|\le(1+11A)^r y .
\]
In \(F_i=G-Y_{i+1}\), mark every site adjacent in G to \(Y_i\). A two- or six-edge path there between different marks cannot exist: append one label incidence at each end. Equal labels give a real dyadic and different labels violate maximality at the indicated price.

In the notation of (1), an unmarked site failing membership in S either was originally low, was among the f far sites or has a neighbor in \(T_i\). Indeed a lost edge of an unmarked site can go only to \(T_i\), and a two-step approach to Y has either a surviving marked middle site or a middle site in \(Y_{i+1}\). A marked site counted by b is either originally low or has at least two neighbors in \(Y_{i+1}\), the latter costing at most \(A|Y_{i+1}|\) by projection at two. The originally low sites in these two counts are disjoint, and \(C\ge4\). Hence
\[
            n\le C(d+f+|N_G(T_i)|)+(1+4A)|Y_{i+1}| ,
\]
where \(N_G(T_i)\) denotes all sites seeing the indicated set.

No estimate of the degree of a site in \(T_i\) has been used. Over all rounds, every site outside \(Y_r\) touched by two of the neighborhoods has at least two different neighbors in \(Y_r\), since the \(T_i\) are disjoint. Again at most \(A|Y_r|\) such sites occur. It follows that
\[
                    \sum_i|N_G(T_i)|\le n+r(1+A)|Y_r|.
\]
Sum, divide by r and absorb \(Cn/r\) to prove (6).

## 5. Small controls

The [shared finite control](check_served.py), run with Python assertions enabled, checks every marking on every labelled graph of orders one through six passing the stated filters, then additional actual marked fixtures. The [receipt](check_served.txt) covers 173,037 admissible marked cases in total. The small cases do not replace the proof at arbitrary orders.

An attempted exception to the local bound on neighbors in nontrivial S components was to join unmarked centers by paths of length three and put a common mark at all first positions measured from the opposite center. It passes the naive repeated-label check at a single center. In the explicit double-star instance in the control, the six-edge path \(8,17,16,9,25,24,13\) joins distinct marks through a third mark. The failure illustrates why the last path of the first paragraph in §3 must be allowed to have a mark internally.
