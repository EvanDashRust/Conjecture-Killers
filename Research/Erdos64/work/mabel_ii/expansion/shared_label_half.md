# Half-dense menus force different real labels at a cost measured by the deficit

2 January 2027 UTC. This combines the [five-station test](shared_five_stations.md) and [whole-menu calculation](shared_whole_half.md) with the projection of [Vivian 842–843](https://github.com/EvanDashRust/Conjecture-Killers/blob/200ff6cb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-843.md). No full interval in any one menu is needed. We can use sparse coverage of the rail, different prices at all stations and even a different actual label for each offered price at one station.

## 1. Setting and finite bounds

Use a simple dyadic-free graph with a rail Q on n vertices and a set Y of y real labels. At m different rail sites outside Y take actual arms to Y, each with open part off Q and Y. At different stations require disjoint open supports. At one station let \(A_i\) be all offered positive prices and keep at least one real witness with its own actual label for each. No disjointness among choices at one station is needed.

Assume each simple dyadic-free graph on Y has at most \(c y\) edges. We can take \(c=2\) when \(y<N\) by 2-degeneracy, with the numerical one-defect comparison. At \(y\le2N\) an absolute c still suffices by [partition into five classes](radial_cut_power.md#2-a-family-induction). The two estimates below have no other order hypothesis.

**Prefix estimate.** Fix a dyadic \(D\ge4\), put \(l=\lfloor D/4\rfloor\), and suppose
\[
             |A_i\cap[1,t]|\ge t/2-E
       \qquad (D-1-l\le t\le D-1),\qquad E\ge0 .
\]
Then
\[
 \boxed{\displaystyle
           m\le c y+(20E+4)
                    \left(\left\lceil\frac{n}{l+1}\right\rceil
                                                    +(1+c)y\right).}       \tag{1}
\]
In particular at fixed positive density and \(D/(E+1)\to\infty\) we need \(y\gtrsim n/(E+1)\). There is no assumption about the phase of a consecutive run, individual powers, or upper bounds on the arm prices. A fixed additive deficit from half at increasingly large tests forces linearly many different labels.

**Whole-menu estimate.** Let R be dyadic at least 4, with
\[
       3R/4\le p_i=\max A_i\le3R/2,\qquad |A_i|\ge p_i/2-E .
\]
Then
\[
 \boxed{\displaystyle
 m\ll_c (n/R+y)\left((1+E)\ln^2(2+R/(1+E))
                                           +\sqrt R\ln(2R)\right).}           \tag{2}
\]
For \(E=o(R)\), \(R\to\infty\) and fixed positive station density, this forces
\[
          y\gtrsim_c \frac{n}{(1+E)\ln^2(2+R/(1+E))+
                                           \sqrt R\ln(2R)} ,
\]
where the constant can also depend on the density. Neither common fixed terminal prices nor simultaneous use of all alternatives at a station is required.

## 2. Hitting every complementary pair

Work separately on each maximal Q portion missing Y, but use one packing count. At a dyadic D call \(i<j\) a hit when they lie on the same such portion and
\[
                        D\in A_i+A_j+j-i .
\]
Choose a maximum family of pairwise disjoint closed rail intervals of hits, using one pair of station prices per interval. A hit with equal true labels would give a simple forbidden cycle. Every other hit gives a proper simple D-path between two different labels. The chosen paths are disjoint except for possible common labels, since their rail intervals are disjoint and avoid Y. There are no repeated label pairs, by the forbidden length \(2D\). Any simple dyadic cycle on this same-price projection lifts to a simple dyadic cycle, since its true labels are distinct on the circuit, the open parts miss Y and each actual path is used once. Hence the entire family has size at most \(c y\).

The greedy earliest-right-endpoint algorithm thus hits **all** such intervals at at most \(c y\) positions including endpoints. Delete those positions for D. Within any piece of the remaining rail away from Y there are no hits at D. For (1), divide the original rail first into intervals of \(l+1\) positions and split at Y and these deleted points. There are at most \(\lceil n/(l+1)\rceil+(1+c)y\) resulting nonempty pieces, and at most \(c y\) deleted stations. Each piece has at most \(20E+4\) stations by [the prefix calculation](shared_five_stations.md#2-only-prefixes-are-needed) with \(2R\) there equal to D. This proves (1).

## 3. Whole menus with the same rate on the label term

Use just the whole-menu data. Set \(H=n/R+y\). At each i mark every price x with a partner \(D-x\in A_i\) for at least one dyadic \(4\le D\le3R\). Let \(C_i\) be the number of these prices. Assign each marked price one such D. We claim
\[
                             \sum_i C_i\ll_c n+yR .             \tag{3}
\]
Here even the term in n has **no** logarithm.

In each original Y-free portion, consider the images \(i+x\) of all marked prices at once. Count the last occurrence of each image, meaning its greatest station coordinate. This costs at most the portion length plus \(3R/2\). Summing over portions costs \(O(n+yR)\) as long as \(y\ge1\), automatic for \(m>0\).

For every other record \((i,x)\) there is a later occurrence \(j+x'=i+x\) in the same portion. The D assigned to this earlier record gives a hit at \((i,j)\), using \(D-x\) at i and \(x'\) at j. Charge the earlier record to the **first** D-hitting position u at or after i. It exists with \(i\le u\le j\). Each such record satisfies
\[
                              u<i+x<u+D
\]
because \(x'\ge1\) and \(x<D\). Among the records charged to this same u at D with \(i<u\), all images are different. Indeed at two distinct stations with an equal image the same D comparison would give a hit between them, earlier than u. A fixed station cannot repeat its image either. The records with \(i=u\) cost at most D separately. Thus u is charged fewer than \(2D\) times. Summing over the at most \(cy\) hitting positions per D and then over dyadics up to \(3R\) proves (3).

Assume \(m>0\). Retain at least half the stations with \(C_i\le B\) where \(B=C_c(n+yR)/m\) for a suitable constant. Split the rail at Y, at the hit points for R and \(2R\), and into intervals of \(\lfloor R/8\rfloor+1\) positions. This costs \(O_c(y)\) stations and gives \(O_c(H)\) pieces. As only these two distinct-station targets are needed in [the whole count §§2–4](shared_whole_half.md#2-paying-for-the-reflection-at-any-cap), we obtain
\[
          m\ll_c H K\ln^2(2+R/K),\qquad K=1+E+B .
\]
If \(B\le1+E\), this gives the first term of (2). Otherwise
\[
          m^2\ll_c H(n+yR)\ln^2(2R)
                                      = H^2 R\, O_c(\ln^2(2R)).
\]
This proves (2). At fixed positive density and \(E=o(R)\), both terms of (2) independent of y are \(o(n)\), proving the lower bound in §1.

## 4. Arithmetic and physical scope

The one-position counts in this note refer to the union of different offered prices, not a multiplicity of spokes. In particular two different true labels can supply disjoint halves of one menu. The only actual selections are one price at each of two different positions of a hit, and one path per disjoint hit in the projection. Labels on Q are removed before the comparison. While further powers occur in (3), the global argument never combines different generator prices into one projected cycle.

[Finite checks](shared_label_images_check.py) and [receipt](shared_label_images_check.txt) cover 120,348 interval hits, 38,130 same-sign losses and 8,844 mixed losses. The arbitrary finite price lists test the charging argument independent of any physical interpretation.
