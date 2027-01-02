# A growing width from the diameter of the actual price path

2 January 2027 UTC. An activated matching can be large even when a path already carries many unit changes. Instead of excluding every activation near a target we test at an upper price only. If we fail to attain a long interval, a small set of short marked approaches must see many **distinct** vertices, or the reference path itself must have large diameter in the original metric.

## 1. Statement

Use the original X, the m-edge path P and genuine working graph of [the local wave](shared_anchor_local.md#1-path-and-price-data), with its frontier and bounded private inputs at **one fixed unit change**. In particular X is simple, 2-connected and dyadic-free, of order \(n\le2N\), with strict numerical comparison below N and z original sites of degree below three. Use ordinary terminals, a specified edge to be avoided, or proper passage through a true two-contact opening. Write
\[
         R=\lceil C s\ln(2n)\rceil\ge 3,\qquad \tau=\tau_s(X),
                      \qquad d=\operatorname{diam}_X V(P),
\]
at the wave's fixed sufficiently large coefficient. Let \(\Delta\) be the maximum working degree of a site at working distance at most \(2R\) from P. Write \(w\) for the largest width of an integer interval among prices **at most \(2m\)**, with the specified edge not yet added back. In fact we only need to count widths furnished by simultaneously installable independent unit changes.

When \(1+z+\tau=o(m)\), the following holds at large m:
\[
                   \boxed{\displaystyle
                     w+1\ \gtrsim\
          \left(\frac{m}{R^2(1+\Delta)d}\right)^{1/3}.}          \tag{1}
\]
Thus for polynomial m at subpower z with the [short-rank inputs](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) choose \(R=m^{o(1)}\) by diagonalizing fixed powers. Whenever \((1+\Delta)d\le m^{1-\epsilon}\), there is a consecutive interval of width \(m^{\epsilon/3-o(1)}\) through \(2m\). This is a conditional power width on the same physical pair. It does not locate that interval inside a narrow relative band.

The more local conclusion under any failure to reach width \(t\ge2\), with \(10(t+1)R\le m\), is a set Z on the union of \(O(t^3d)\) activated ears with
\[
             |Z|\ll R t^3d,\qquad
             \boxed{\quad m\ll 1+z+\tau+t+
                     R\,|N_{\rm work}[Z]|.\quad}                \tag{2}
\]
Here \(N_{\rm work}[Z]\) is the closed neighborhood of Z in the working graph. This form does not assume a degree bound, or charge all incidences separately.

## 2. Actual active matching and the neighborhood of a blocker

A short active ear below is a simple permitted link with different P tips, otherwise off P, carrying one private unit change of the bounded type. Include the whole variable support in its off-P cost in sites. A matching must use disjoint closed supports including both tips. Choose an inclusion-maximal matching with price bound and open support order at most \(2R\) on each offer and put its closed supports into Z. We prove the second bound of (2) when the test lacks t independent unit changes through \(2m\).

First take a maximal list of private networks, disjoint except for possible shared contacts, of the bounded type already visited by P at their open sites, with their two true contacts and no poles in their open interiors. Each is traversed fully between the contacts on P. There are fewer than t, or installing the t changes at bounded cost per network gives the conclusion. Mark their whole union \(B_0\), of size \(O(t)\), for the purposes of excluding new open private sets. A further private set with open part missing \(B_0\) cannot meet the open part of an old network even at one of its new contacts. All neighbors of each old open site are in \(B_0\). Thus if the new open part meets P internally it could be added to the list, allowing the harmless possibility of a shared contact. The size bound includes this convention since these are disjoint open subpaths of P with their exact same joins, so the unit choices concatenate independently.

Write \(H=N_{\rm work}[Z]\), and put \(Y=H-(Z\cup V(P))\). Exclude all P starts in H and at the true ends. Make each member of Y a separate group. Initially forbid every site of Z off P and all group sites as internal witnesses. As activation arms are found, also exclude their starts and adjoin their open supports to the corresponding groups.

Use the [localized wave calculation](shared_anchor_local.md#2-the-localized-wave) from all still allowed P sites. Stop at a further P site or any blocked ordinary site. For the local private test mark \(B_0\) and Z and the current groups as well as the ordinary missing and low sites, ensuring that the open variable set avoids all these extra marks. The modified test has no immediate occurrence on P by the preceding paragraph. The growth therefore gives an active arm of cost and support through R if
\[
       m>C_0\big(1+z+\tau+t+|H|+jR\big),                       \tag{3}
\]
where j is the number of earlier steps. Indeed only \(O(1+|H|+j)\) P sites were excluded, bounding both the boundary term and number of initial components. The number of blocked or additionally marked sites is \(O(|H|+t+jR)\). The first-hit growth and its short mixed turns then apply with these costs. No stars of X have first been removed in the rank argument.

This arm cannot hit Z, including a P tip in Z. Its initial site is outside H and the predecessor of a first Z hit must be in Y or already on P. Neither is available internally. If the arm ends on P, its entire closed support misses Z and it contradicts maximality. Internal sites on its additional variable options avoid Z by the marking convention. Thus the arm ends at one of the groups.

Each group accepts at most one such arm. On a second arrival, join its endpoint to the first arm's original start within that first support and its initial group site. This added passage costs at most R and has no P visit before that start. The second arm misses the first support except at the hit. The two starts differ. The result is a genuine off-P ear whose change on the second arm survives, and whose closed support still misses Z. Counting the two arms with the hit once gives at most \(2R\) open sites and cost through \(2R\). This again contradicts maximality. Hence (3) cannot hold throughout the first \(|Y|+1\) steps, proving the second estimate in (2).

In particular, unless the immediate list already supplied the desired interval, the size \(\lambda\) of the maximal matching satisfies
\[
                m\ll 1+z+\tau+t+R^2(1+\Delta)\lambda .         \tag{4}
\]
Every site of Z lies within working distance \(2R\) of P since each connected support has at most \(2R\) open sites. The use of Y **outside** Z ensured disjointness of the recovered activation at a second arrival. Using Z itself for the groups would not give that property.

## 3. Rank in the original X

The remaining step uses the [nested ear calculation](radial_nested_volume.md#1-rank-on-any-nested-matching), here directly in the physical graph. We give the price and working-domain checks. If t matched ears have disjoint closed tip spans, simultaneous substitution supplies t independent changes through \(m+2tR\). Otherwise at most \(t-1\) hits meet all spans by the earliest-ending greedy rule. At some hit at least \(\lambda/(t-1)-1\) spans cross it strictly, since the matching has distinct tips.

Within this list in increasing order of the left tips, a subsequence of \(2t+1\) increasing right tips gives a single terminal route zigzagging through those ears. From the leftmost tip use the first ear, join pairs of successive right tips, using the intervening ears and joining successive left tips after every second ear. Exit from the last right tip. The two sets of rail joins are disjoint on the two sides of the hit and avoid the two outer flanks. The price is at most \(m+2(2t+1)R\le2m\), impossible. Group by lengths of longest increasing subsequences ending at the respective entries. We obtain a strictly decreasing list with
\[
                         l\ \ge\
                 \frac{\lambda/(t-1)-1}{2t}                     \tag{5}
\]
members. A nonpositive lower bound requires no list.

Write its tips as \(a_1<\cdots<a_l<b_l<\cdots<b_1\) on P. At x on P put \(r(x)=\#\{i:a_i<x<b_i\}\). An ordinary ear of cost h and tips x,y changes rank by at most \(h+2t\). For \(h>m/2\) this holds since \(l\le(m+1)/2\). Otherwise read P so that x comes first and \(r(x)<r(y)\), interchanging the roles of x,y and reversing P if required. Equal ranks need no test. At least \(r(y)-r(x)\) indices have \(x\le a_i<y<b_i\). Drop the one possible equality at x and any open support meeting the new ear internally, at most \(h-1\) additional losses.

If \(2t\) remain, take them from innermost to outermost. Follow P to x, take the new ear to y, then visit all \(2t\) selected ears, starting on the right. On the right the joins run forward on P, on the left backward. After the last ear use the right suffix. All joins on the left lie strictly between x,y; those on the right lie on the other side of y. Thus this is one simple path with all the choices and price at most \(m+h+4tR\le 2m\), a contradiction. This gives the claimed rank bound.

Split a shortest X path from the first end of P to the selected hit of rank l at successive P visits. A P step changes rank by at most one. A leg not in the working graph can only be between the **two terminal ends** by the full two-contact or prescribed-edge rule. These have equal rank zero. All other legs satisfy the bound just proved. Hence
\[
                            l\le (2t+1)d .
\]
With (5) this gives \(\lambda\ll t^3d\), completing (2). Notice that the diameter uses X distances, including the marker when present. The short replacement paths used to price the ear comparisons do not use that marker.

## 4. Width and application scale

Take \(t=\max(2,w+1)\). If \(10(t+1)R>m\), then (1) already holds up to an absolute constant for \(d\ge1\). Otherwise insert \(\lambda\ll t^3d\) into (4), using \(1+z+\tau=o(m)\). This proves (1). In particular a family with \(m\ge n^a\), \(a>0\) fixed, and largest interval width at most \(m^{o(1)}\) through \(2m\) has a closed support on \(m^{o(1)}d\) sites with a neighborhood of order at least \(m^{1-o(1)}\), provided the low and short-rank assumptions permit \(R=m^{o(1)}\).

For instance, a uniform bound \(\operatorname{diam}(X)\le D_0\) and \(\max\deg(X)\le\Delta_0\) may replace the two path parameters. At an upper cap U one may test a known attained \(m\le U/2\). At subpower z with the [price mesh inputs](expander_mesh.md), if the maximum is at least \(U/2\), the minimum at most \(U/4\), and U polynomial in n, there is such an m with \(m\asymp U\). Use the gap immediately straddling \(U/2\) if necessary. For a proper two-contact opening take the actual connected exterior guard of that mesh. This conclusion is about **some** interval below the cap. A path losing a long central part can be used in (5), so there is no claim that (1) holds within a small relative band.

[Finite checks](expander_width_diameter_check.py) test the disjointness of fresh arms, threshold loss, price accounting and rank reversal. [Receipt](expander_width_diameter_check.txt).

## 5. A localized consequence on a large rigid opening

Under the [affordable rigid occurrence](radial_affordable_rigid.md#1-statement), use also [the compact two-loss comparison](radial_geodesic_marks.md#1-statement) with its hypotheses, \(\chi=q^2/(2q-1)\). Assume bounded original z and \(D\ge n^a\) for fixed \(a>0\), with all the indicated subpower rank inputs. Suppose an actual open two-contact piece has maximum at least D but no interval of width \(k=n^{o(1)}\) through D. Fix a small \(\epsilon>0\) and take the resulting rigid occurrence at exponent loss \(\epsilon\), with \(Q=\lfloor D^{1-\epsilon}\rfloor\). Write v for its physical order.

There is a set Z in this occurrence of at most
\[
                D^{o(1)}(1+vD^{-\chi})
\]
actual sites with a working closed neighborhood there of at least \(D^{1-\epsilon-o(1)}\) sites. In particular for the maximum physical degree \(\Delta_*\) **inside this occurrence**,
\[
                 (1+\Delta_*)(1+vD^{-\chi})
                          \ \ge\ D^{1-\epsilon-o(1)} .         \tag{6}
\]
For \(\Delta_*\le D^{\lambda}\) at any fixed \(\lambda<1-\epsilon\) this yields \(v\ge D^{1+\chi-\epsilon-\lambda-o(1)}\). This implication needs neither a lower bound on a preselected ear matching nor a hypothesis that the private-arm alternative is absent.

Indeed take the exhibited logical route of length in \([Q/200,Q]\), lifting all links at their actual minima. These count at most \(s=n^{o(1)}\) per link. The route is shorter than the cutoff \(U/20\) in [the geodesic mark estimate](radial_geodesic_marks.md#5-the-price-is-paid-inside-the-occurrence), and its lift has length \(Q/200\le m\le Qs=o(D)\). Its diameter in X is at most \(D^{o(1)}(1+vD^{-\chi})\) by that estimate, including the additive s for partially visited links. Use (2) directly in X with this lift as P in the two-contact case. The physical opening has its full internal stars, and its two exterior poles are retained with the working incidences only. The short-rank scale for (2) can be increased if needed, still subpower, since the original z is bounded. Every permitted substitute through \(2m\) extends along the fixed exterior from the affordable occurrence with total price at most \(2m+o(D)<D\). Thus width \(t=\max(2,k)\) is excluded there. Substitution in (2) proves the assertion. This uses the original host for the localized wave and the smaller occurrence's order only in the separate diameter estimate, without asserting a zero-rank threshold after clipping.
