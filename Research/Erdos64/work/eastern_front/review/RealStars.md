# Real centers inside the all-high four-edge projection

**Written theorem with finite path certificates, 27 December 2026.** In an unrestricted minimum, retain every ordinary four-edge link outside the regions being changed. For the assignment and quantities of [ProtectedSupply](../parity/ProtectedSupply.md) and [ShortMenus](ShortMenus.md), one has

$$
 \boxed{E_y\ge 2\varepsilon+j+H_A+2N+L+L'+L_D.}                    \tag{1}
$$

Here $H_A$ counts the tight singles AAVVAXVD and AAAAAVVAXVD, $N$ counts the tight seventeen-site group, $L$ counts the five types of clean acyclic singles of cost one with $g=2$, $L'$ the two of these with $f=1$ and a five-leaf star, and $L_D$ the type DAAAVVAXVVAAVD. In particular the two types counted in $H_A$ cannot use up the old four-edge capacity without paying an extra unit each. The same method gives a family of inequalities on arbitrary intervals, with a gain of asymptotically one unit per six sites on one periodic family. The remaining rigid links need no flexibility.

## 1. A real center may itself occur inside a turn

Fix a terminal set and one common dyadic scale $D\ge2$. Give a region a center $o$ in the terminal set and distinct leaves $z_i$ there, all different from $o$. Require the following passages.

* The passage $o,z_i$ has length $D$ with all internal vertices private to this region and outside the terminal set.
* The passage $z_i,z_j$ has length $2D$. All internal vertices of this path, **except possibly $o$ itself**, are private to this region and outside the terminal set.

Add one formal edge $oz_i$ per leaf. Each formal edge has a single-edge realization when taken alone. Two formal edges in one region can share their interior vertices extensively. The second passage may go through the center using different arms, or avoid the center altogether. This relaxes the real-center rule of [Passage, Section 4](../menus/Passage.md#4-virtual-stars-inside-uniform-projections).

In a simple projected cycle, two edges of the same region must appear consecutively at $o$. Replace both by **one** second passage, and drop the join at $o$. This consumes both incidences of the cycle at $o$. If the replacement uses $o$ internally, it cannot be used by another passage. Indeed each occurrence of an actual terminal on a replacement is either a retained join or the center of a dropped join, all distinct. This reasoning also permits several regions with the same center, and a center can be a leaf elsewhere. If only one edge from this region occurs, use a first passage. The other interiors are private. Thus the result is simple, with length $D$ times the projected length. Two parallel edges in distinct regions would contradict square or longer dyadic exclusion by their first passages. Loops are absent.

These edges contribute their full number to the [binary endpoint projection](../parity/Configurations.md). For each edge use an independent binary switch at its two incidences. The empty and active states have order one. In every product state the resulting graph has exactly the prescribed degrees and avoids dyadic cycles by the preceding proof. The degree polynomial uses just this consequence. It does not ask for a choice of simultaneous disjoint routes for all edges of the graph. Ordinary labels, including those at zero vertices, retain their original simultaneous realizations in that state. This proves the weight bound $2m-2$ on $m$ terminals when $1\le m\le n/2$. At $m=0$ the weight is zero. No smaller defect minimum is used.

The permission to use the center on a turn matters even in the first row below. There, $o,3,2,1$ and $o,3,4,5$ intersect beyond $o$, but the pair of leaves uses $1,2,3,o,7,6,5$. One high-contact edge at each leaf site is implicit. No eight-edge route along the rail alone joins those two leaves.

## 2. The simultaneous substitution

Read site numbers from one in the indicated orientation of each word. The owner is $o$. Its contacts are the D and V sites. Use a fixed high contact other than the owner at each indicated leaf, including the X sites. Use the free contact where available. All leaves are A or X. The entries in the triple column give three additional sites supplying a disjoint ordinary four-edge link between free contacts. Neither endpoint of that link needs to differ from a leaf of the star.

|Word|Leaf sites|Triple|Extra above $K$|
|---|---|---|---|
|AAVVAXVD|1,5,6| |1|
|AAAAAVVAXVD|4,8,9|1,2,3|1|
|DAAAVVAAVVXXVVAAD|3,4,7,8,11,12,15| |2|
|AAVVAAVVAAD|1,5,6,9| |1|
|AVVAAVVAAAD|1,4,5,8,9| |2|
|AVVAAVVAAVD|1,4,5,8,9| |2|
|AAAAAVVAAVVAAD|4,8,9,12|1,2,3|1|
|DAAAVVAXVVAAVD|3,4,7,8,11,12| |2|

Every leaf position $i$ has an owner contact two places away. Therefore there is a four-edge first passage. For two leaves $i<j$ one can use their direct segment if $j-i=6$, or owner contacts $a,b$ such that

$$
 \max(i,a)<\min(j,b),\qquad |i-a|+|j-b|=4 .
$$

Use the interval from $i$ to $a$, the center, then the interval from $b$ to $j$. This gives the eight-edge second passage. Coincidence of the leaf contacts would close an octagon. The [receipt](check_real_stars.txt) gives one explicit witness per pair, with 0 for the owner and the leaf contact edges implicit. The [checker](check_real_stars.py) also verifies agreement between these formulas and independent enumeration of simple paths. When a triple is used, all star passages avoid sites one through three. The gains in the last column are the leaf count plus the number of additional triples minus $K$, the integer part of the order divided by three.

Apply the all-high four-edge comparison with the usual double deletions and $j$ extra ones of [Clean, Section 3](../parity/Clean.md#3-double-groups). None of the new terminals can be a deleted double. Each center is a single owner and every X at issue is an interior site with a foreign supplier, necessarily a single owner because doubles have no exterior contacts. All remaining chosen leaf contacts and triple contacts are free. Different selected groups have private site sets, and their centers are retained high terminals. Every other original label survives unchanged, including the additional links using deleted double owners internally. The terminal count is at most $h\le n/3$ and all free terminals remain. Hence the budget bound of Section 1 adds up all the gains, proving (1).

## 3. A simultaneous free-terminal comparison

The new stars also let the owners **stay available as suppliers**. Define the following sets of groups, still at the original prices.

* $\mathcal A$ consists of all the rows in Section 2.
* $\mathcal D$ consists of the tight singles DAXVVAAV.
* $\mathcal P$ is any subset of the remaining groups with $f=M-2$, except that DAAVVXAD of cost one is reserved for the improvement of [ShortMenus, Section 1](ShortMenus.md#1-clean-singles-at-cost-one).

Write $R$ for the number of those reserved groups. Denote the set of promoted owners by $P$. Take every owner of $\mathcal A$ and $\mathcal P$ in $P$, together with the owners of any chosen subset of $\mathcal D$. Let $s_A(P)$ be the number of X sites among the listed leaves whose suppliers lie in $P$, and let $s_D(P)$ count groups in $\mathcal D$ whose owner is outside $P$ and whose X supplier belongs to $P$. Then

$$
 \boxed{F\ge 2\varepsilon + N+L+L'+R+s_A(P)+s_D(P).}                \tag{2}
$$

Use the stars at the promoted owners in $\mathcal A$. Simply drop every X spoke whose supplier was not promoted. Relative to the old $f$, the free leaves and extra triple alone after paying two for the owner give the respective gains $0,0,1,1,2,2,1,1$. Each retained X then adds one. In $\mathcal P$ the marked packing uses only free terminals and its promoted owner, so incurs no loss after the charge. A promoted group in $\mathcal D$ has two such triples at $2,3,4$ and $5,6,7$ and zero net weight, equal to its original $f$. A group counted by $s_D(P)$ uses the one triple at $1,2,3$ between its dual's free contact and the promoted supplier, gaining one. Use the free-terminal gain on the reserved rows and keep the other old choices. An owner used internally in any unchanged choice is private to its own group and is not in $P$. Additional promotions required by unchanged choices are costed as usual. The same disjointness and terminal-count arguments apply as before, establishing (2).

In particular taking all of $\mathcal D$ gives full weight for every X in the star table supplied by any of these promoted classes. The two X sites of one seventeen-site path can gain **simultaneously**, including when their suppliers are also star centers. In (1) and (2) the tests are separate.

## 4. Intervals of arbitrary length

The phenomenon does not depend on the assignment of components to owners. On any interval of sites let $o$ be **any** high terminal having the indicated contacts, with other contacts permitted. Any leaf site at distance two from an indicated contact cannot itself touch $o$, by square avoidance. It always has another high contact. In the full projection on $H$ the resulting terminals are available. The same witnesses prove the small interval rules below.

|Order|Required contacts|Leaves|
|---|---|---|
|7|1,5,6|3,4,7|
|8|1,2,6|3,4,8|
|8|2,3,6|1,4,8|
|8|2,3,7|1,4,5|
|9|2,3,7|1,4,5,9|
|9|2,3,6,7|1,4,5,8|

For an unbounded family, take $l\ge2$ consecutive blocks of four sites each. Suppose the same terminal $o$ contacts both inner sites of every block. Take both outer sites in every block as leaves. They give a real star of weight $2l$. Indeed in any block each leaf site has a contact two places away inside that block. Two leaves in different blocks use their separate four-edge arms as an eight-edge route through $o$. For two leaves in the same block and with another block following, number the two blocks $1,\ldots,8$. For sites 1 and 4, choose $a=2,\ b=7$ in Section 2. For the last block use reversal. This proves the rule for every $l$.

For example one may fill out a chosen interval of order $s$ with ordinary triples or these stars on disjoint subintervals, discarding any leftover sites. Maximize their total weight $W$ by the usual prefix recurrence, either leaving the last site unused or taking any eligible final subinterval and adding the best preceding weight. This requires no choice of routes in advance. On a clean component use a linear ordering of the whole path or the cycle broken at any edge. The ordinary full packing gives $W\ge\lfloor s/3\rfloor$ there. At touching pieces use only the sites remaining after the chosen extra packets at zero vertices, or keep the original packing. Consequently the all-high slack $y=2h-\sum(K+u)$, **before** double deletions, always satisfies

$$
                 y\ge 2\mathbf1_{h>0}
                       +\sum_{\rm clean}(W-\lfloor s/3\rfloor).       \tag{3}
$$

For a periodic clean component of $4l$ sites as above the summand is at least $\lceil2l/3\rceil$. More generally each disjoint two-block run of eight such sites supplies four units. Ordinary triples on the gaps and on the prefix and suffix may be used alongside every run. Thus $b$ disjoint eight-site runs in a single clean component give a gain of at least $\lfloor 2b/3\rfloor$ over its ordinary packing. Indeed if the residual gaps have lengths $s_i$, there are at most $b+1$ of them and
$$
 4b+\sum\lfloor s_i/3\rfloor
 \ \ge\ 4b+(s-8b-2b-2)/3=(s+2b-2)/3 .
$$

Taking integer parts gives the stated gain. Tests on arbitrary centers in (3) avoid any presumption about the availability of a high vertex after deleting doubles. The specific centers and leaves in (1) survive the deletions.

## 5. A separate substitution on five-site paths

For any clean five-site single with both end sites adjacent to its owner $o$, let $x,y$ be the other high contacts at 1 and 5 and $z$ the high contact at 3. Square avoidance excludes $z=o$. The three terminals $x,y,z$ are pairwise distinct by the following three four-edge routes, with the terminal edges at both ends implicit.

$$
              1,o,5\qquad 1,2,3\qquad 3,4,5 .
$$

The three choices form one binary label of weight two with $o$ removed as a terminal. Its single ordinary triple previously supplied one unit. Thus removing the owner saves two units of budget and gains one local unit of packing. Even losing one unit at each of its two exterior contacts would still save one. In particular this works on VAAVV, DAXVV, DVXAV. At two of these words the central site is an X and one must include the foreign high contact to obtain the third leaf.

Let $P_5$ count all such five-site singles, without any tightness requirement. Then

$$
      \boxed{E_y\ge j+2\varepsilon+H_A+2N+L+L'+L_D+P_5.}             \tag{4}
$$

Delete all these owners in addition to the original double deletions and $j$ deletions. First allow each of the three incidences in each new label. Use the real stars of Section 2 elsewhere. Drop an incidence whenever its selected high neighbor no longer survives. A three-terminal label reduces to a pair on losing one incidence, or to the empty choice if it loses more. Its weight loss is at most the number of unavailable incidences. Each real star loses only the spoke of an unavailable leaf, since its center still survives. At every other group retain the original choice at each ordinary triple or spoke, again dropping any lost outer sites. The extra links through deleted doubles have the same property, since they were taken with unused ends.

Every such loss is at a different exterior contact of a newly deleted owner. Indeed these labels, including all the extra stars, use distinct leaf sites, each picking only one high contact. The removed owners were never the centers of the real stars, and none of their own contacts on the five-site paths are needed as terminals. There are at most two such exterior contacts per removed owner, even if the loss occurs on a different five-site path in the same family. Thus the gains of three pay at most two per owner and (4) follows. The simultaneous two-length argument in [TwoLayers](../menus/TwoLayers.md) independently uses the same three choices to include paths with fewer owner contacts at the ends.

### Replay

~~~sh
python3 -B check_real_stars.py | diff -u check_real_stars.txt -
~~~

These graph statements are written proofs with explicit route witnesses. The replay includes the small windows and checks the periodic construction at finitely many sizes in addition to its general argument above.
