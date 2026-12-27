# Counting simultaneous supplier choices with several colors

**Written refinement of [ProtectedSupply, Sections 3–4](../parity/ProtectedSupply.md#3-deletions-with-two-requests).** Keep its assignment, classes and notation, including eligibility for the five-site groups in $L_*$. With the same physical inputs its equation (9) can be replaced by
$$
 6S\le12 E_x+30(E_y-j)+24F+
       \sum_{\mathcal R}(6p_i+3(\theta_i+X_i)).                   \tag{1}
$$
This improves terms that already have slack. It gives no further numerical multiplicative bound by itself.

## 1. Candidate deletions

Use $I(v),\ell(v),e_0,b,s,m$ of ProtectedSupply. We show
$$
                        R_0+s+m\le2E_x+b+5(E_y-j).               \tag{2}
$$

For the first discarded AAVVA owners with $d_v\in\{0,1\}$ contacts in $L_2$, the two-edge count gives
$$
                      m+\sum_{e_0}(2-d_v)\le E_x.
$$
Each such owner has $I+\ell\le 1+(2-d_v)\le2(2-d_v)$ since every $L_2$ contact is exterior and the targets use $L_1$. The second discards still cost at most $b$.

For the survivors, disregard candidates with $I+\ell=0$. Make one change to the choices of ProtectedSupply. At $I=1,\ell=1$ always request the target. If there is another eligible exterior $L_1$ contact, request that as well. It is necessarily in another group. Give this candidate a gain of two if it meets neither a blocker nor any ineligible exterior $L_1$ site, and one otherwise. This is valid because in the former case it loses no exterior weight and no internal weight. It cannot be a surviving AAVVA, since those have both exterior contacts in $L_2$. At all other candidates keep the old choices, with a gain of two when $I=1,\ell=2$ and one otherwise.

Use the same conflict rules for these requests. For each candidate with gain $g_v$ ask for a set of
$$
                c_v=\left\lceil\frac{I(v)+\ell(v)}{g_v}\right\rceil
$$
colors, disjoint on adjacent vertices. The possible values are one and two. We claim that five colors suffice.

First consider the vertices demanding two. Those supplying two targets have both exterior contacts there. The remaining case has $I=1,\ell=1$, with its other exterior contact at an ineligible $L_1$ site or a blocker in a deleted double group. Thus a demand-two vertex has no exterior contact causing a candidate conflict except a request at a target. The only edges between two such vertices come from two requests at the same target in $N$. These edges form a forest by Section 3, so the vertices can be given two colors each from four, using disjoint pairs on the two sides.

To extend this coloring, take any nonempty subset $L'$ of the vertices demanding one. Among these and all demand-two vertices let $e_1$ count edges internal to $L'$ and $e_2$ edges between the two demands. Each of these edges can be charged to a different exterior contact of a member of $L'$. A shared $L_2$ site takes an exterior incidence, a request to a candidate takes the sending incidence, and two requests at one $N$ can be charged to either requester in $L'$. A demand-two vertex is never required as payer by the preceding paragraph. Consequently
$$
                    e_1+e_2\le 2|L'|.
$$
The total neighbor demand at the vertices of $L'$ is $2e_1+2e_2\le4|L'|$. Some vertex thus has at most four colors forbidden by its neighbors. Remove it, color the rest inductively, and restore it with one color from the five.

Delete the independent set associated to each color in a separate four-edge comparison. Each gives $\sum g_v\le E_y-j$ on that color. Adding these five estimates charges at least $I+\ell$ at each survivor. This proves (2).

## 2. Promotions

For every target with at least one supplier from $H,N,G_0$ fix one such supplier. On the owners in $H$ draw the arrows from chosen $H$ suppliers to their $H$ targets. Each vertex has indegree at most one. Every induced subgraph thus has at most as many edges as vertices and the underlying simple graph is three-colorable.

Promote all owners in $N,G_0$. Pick one of the three colors uniformly to remain outside and promote all other $H$ owners. Each chosen $H$ target gains one unit with probability at least $1/3$, because its supplier is promoted whenever the target itself stays out. Each chosen $N$ target gains with probability at least $2/3$. These gains are simultaneous as in ProtectedSupply. The first supplier count therefore costs at most $3F$. Retain the separate test on $G_1$ to get
$$
                     H+N\le4F+s+m+G_1+2G_2 .
$$
Combining with ProtectedSupply (5) and (2) gives (1).

## 3. A forest on the suppliers of seventeen-site paths

A separate restriction is available. For each $N$ target whose two suppliers are both outside the owner set of $N$, put one edge between the suppliers. The resulting multigraph is a **forest**. The same conclusion applies to any selected subfamily for which none of the involved suppliers owns a selected target.

Indeed the two X sites of $\mathrm{DAAAVVAAVVXXVVAAD}$ are at positions 11 and 12, with owner contacts at 9, 10, 13, 14. The distinct suppliers have route length three via the two adjacent X sites. They have lengths six, seven and eight by going from site 11 to 10 or 9, through the owner to 13 or 14, then to site 12. Each route is simple. Different selected targets have disjoint interiors, and these interiors avoid the supplier set.

A cycle of $k\ge2$ edges, allowing two parallel edges, can use any total length from $3k+3$ through $8k$. Indeed changing exactly $j'$ routes from length three adds any value in $[3j',5j']$, and these intervals for $1\le j'\le k$ have contiguous union. For $k=2$ the top length is sixteen. For $k\ge3$ the top is at least twice the lower endpoint. In either case an attainable length is a power of two. The simple physical cycle uses different suppliers and the chosen disjoint routes once each, which is impossible.

## 4. Remaining local costs

The local inequalities (10) of ProtectedSupply are unchanged. Repeating its Section 6 with (1) gives
$$
 8\Lambda\le38\rho+27E_x+44E_y-22j+11U+38F+18B+9\sum T
$$
and thus
$$
 2(327n-175e)\ge70\rho+63E_x+46E_y+52U+34F+54B+22j .
$$
This strengthens the earlier estimate since $E_y\ge j$. The argument is separate from any theorem using the embedded loss coefficient.

[Lean arithmetic](SupplierColors.lean) checks the numerical implications, with the graph and coloring arguments as written inputs. Replay from this directory.

~~~sh
cd ../Lean
lean ../projection/SupplierColors.lean | diff -u ../projection/SupplierColors.log -
~~~
