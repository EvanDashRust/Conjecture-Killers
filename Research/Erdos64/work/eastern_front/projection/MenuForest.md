# A forest from two passages in one region

**Written theorem, 27 December 2026.** This extends the independent-region test of [Passage](../menus/Passage.md#1-the-independence-required). A region may supply **two** edges whose long routes cannot be used simultaneously. The argument substitutes a cross passage on a shorter part of a proposed cycle. The basic menu $\{3,6,7,10\}$ has no dyadic length. For this reason the result counts edges between distinct contacts and keeps cases of equal contacts separate.

In the notation below, valid simultaneously for any selection of the specified groups on $t$ free terminals, put
$$
              m=5N+N_{16}+U_0+n_1+n_2.
$$
For $t>0$ we obtain
$$
                 \boxed{m+\max(n_2,Z_0)\le t-1.}                    \tag{1}
$$
In particular $n_1+2n_2\le t-1$ and, even if both adjacent pairs coincide in every DAXVVAAV group, the number of such groups plus $5N$ is at most $t-1$. Separately [Passage](../menus/Passage.md) gives $6N\le t-1$ when $t>0$. The counts in (1) are simultaneous with the other indicated rows. This is a structural restriction, and does not assume that the adjacent contacts of every group can be made distinct.

## 1. Arithmetic for a cycle and for a shortcut

We use the following menus. An interval denotes every integer in it. A menu may be replaced by any superset.

|Name|Lengths|
|---|---|
|$R$|$3,6,7,10$|
|$P$|$4,6,7,10,11,14,15,18$|
|$W$|$4,5,6,9,10,13,14$|
|$U$|$[5,10]$|
|$Z$|$[3,6]$|
|Broad|Contains $[6,13]$ or $[7,18]$, has gaps at most three between successive entries, and has maximum at least twice its minimum plus four|

Every list of at least two of these menus has a dyadic sum. To see this, call an interval $[l,u]$ sufficient if $u\ge 2l$ and $u-l\ge2$. It contains a power of two, and adding any menu in the table to it yields a sufficient interval. Indeed gaps at most three are filled and the maximum of the menu is at least twice its minimum. Thus $U,Z$, and broad entries can be disposed of immediately. For the others use the following inclusions, by direct addition.

|Sum|Contained interval|
|---|---|
|$R+W$|$[7,17]$|
|$P+P$|$[10,22]$|
|$P+W$|$[8,25]$|
|$W+W$|$[8,20]$|
|$R+R+P$|$[12,32]$|
|$5R$|$[21,44]$|

The only lists left are $R+P,2R,3R,4R$. Each contains 16, using respectively $6+10,6+10,3+6+7,3+3+3+7$.

For the second rule exclude $Z$ and take any **nonempty** list from the rest of the table. Add one of the shortcut menus
$$
                 [6,8]\qquad\text{or}\qquad \{4,7,8,9,10\}.
$$
The sumset again contains a power of two. If any entry other than $U$ occurs, its maximum is at least twice its minimum plus four. This compensates the deficit of four in $[6,8]$ or $[7,10]$, and starting with that interval all gaps are filled. If the list is $sU$, the second shortcut gives the whole interval $[5s+4,10s+10]$ since $s\ge1$. The first gives $[L,2L-4]$ with $L=5s+6$. This hits a power of two because $L-1$ is divisible by five and $L\ge11$. Indeed the largest power of two below $L$ is at most $L-2$, and its double lies in the interval.

## 2. Two edges sharing a region

Take physical terminals and internal regions as in [Passage, Section 1](../menus/Passage.md#1-the-independence-required). All interiors avoid every terminal and different regions have disjoint interiors. Use two types of regions.

* An ordinary region has a port set of at least two distinct terminals. Every pair has a menu from the table other than $Z$.
* A split region has two pairs of ports, all four terminals distinct. Each pair has menu $R$. Every cross pair has one of the two shortcut menus.

Make the bipartite incidence graph of regions and terminals, **splitting** each split region into two nodes of degree two, one for each pair. This graph is a forest. If a simple cycle visits at most one node of each region, Section 1 gives a dyadic sum, with independent choices of paths and distinct terminal junctions. Otherwise, among repeated regions choose a pair of occurrences minimizing the number of intervening region nodes around the cycle in either direction. There must be at least one intervening node since the two pairs are disjoint. The intervening arc has no repeated physical region and avoids the chosen one. Its ends are distinct terminals, one in each pair. Close just that arc by a single cross passage in the chosen region. Section 1 again gives a simple physical dyadic cycle. We never require simultaneous routes from the two nodes sharing a region.

There is a second valid forest if we omit one node of each split region and then admit additional ordinary regions with $Z$ menus. Only the first arithmetic rule is needed in this case. For either forest the sum of the port counts less one per node of region type equals the number of terminal vertices less the number of connected components, isolated terminals included. Both conclusions apply to every subcollection of regions with just the union of its terminals.

## 3. Concrete rows

Use the clean path words of [Clean](../parity/Clean.md) and [ProtectedSupply](../parity/ProtectedSupply.md). Consecutive sites are numbered starting at one. A and D have a free contact, V and D meet the owner. A free terminal is a high vertex owning no cubic component. Select one free contact $u_i$ at each site having one. A region consists of the path sites and the owner. Select at most one row per owner and use distinct owner groups. No unselected owner contact or additional high neighbor is needed.

For $i<j$ we have the direct price $2+j-i$. For owner contacts $p<q$ with $\max(i,p)<\min(j,q)$ we also have
$$
                  4+|i-p|+|j-q|.
$$
The two intervals of sites are disjoint and the path uses the owner once. If $u_i=u_j$ every such price closes a simple physical cycle, so equality is impossible when any price is dyadic. Between distinct terminals represented by several sites one can take the union over the site pairs. The [checker](check_menu_forest.py) computes these menus by interval pairs and independently by simple path enumeration.

**Paired rows.** For each group in the following table choose one indicated left pair and the indicated right pair. A pair is proper when its selected contacts are distinct. Let $n_i$ count groups with exactly $i$ proper pairs.

|Word|Left sites|Right sites|
|---|---|---|
|VAAVVAAV|2,3|6,7|
|DAXVVAAV|1,2|6,7|
|DAAVVAAV|1,2 or 2,3|6,7|
|DAAVVXAD|1,2 or 2,3|7,8|

Every side pair has menu $R$. Every cross pair has $[6,8]$ except sites 1 and 8 in the last word, which have $\{4,7,8,9,10\}$. Thus no selected terminal on one side can equal one on the other. In the last two rows at least one left pair can be made proper, since sites 1 and 3 have the direct price four. Use a split region when both pairs are proper and an ordinary $R$ region when only one is. In DAXVVAAV with no proper pair the cross passage from 1 to 6 still has $U$.

**Other interval rows.** Let $U_0$ count the following groups, including the last case of the preceding paragraph. Use one $U$ pair in each.

|Word|Condition|Sites for the passage|
|---|---|---|
|DAXVVAAV|No proper pair|1 and 6|
|AAVVAXVD|$u_1=u_2$|1 or 2 to 5|
|AAAAAVVAXVD|$u_5=u_i$ for some $1\le i<5$|5 or $i$ to 8|

The last row follows since the menu from $i$ to 8 contains $[10-i,14-i]$. All stated port pairs are distinct since $8\in U$.

Let $Z_0$ count selected DAAD paths with some $u_i=u_{i+1}$. These each supply a $Z$ pair. For a coincidence at 1 and 2 use site 3 as the opposite contact. For one at 2 and 3 use 1. For one at 3 and 4 use 2. These use the union of $\{3,6\}$ and $\{4,5\}$. Distinctness follows from $4\in Z$.

**Long row.** For each of the $N$ groups with word DAAAVVAAVVXXVVAAD take sites
$$
                        2,4,7,8,15,17.
$$
They have pairwise distinct contacts by the available dyadic lengths. When the contact at 16 differs from both those at 15 and 17 include it too, and let $N_{16}$ count these cases. The extra contact is necessarily different from those at 2,4,7,8. Use one ordinary node on all selected contacts of this group. The pair 2,4 has $P$, the pair 15,17 has $W$, and 7,8 and the two possible pairs 15,16 and 16,17 have $R$. Every other pair has a broad menu. This accounts for $5N+N_{16}$ units in both forests.

The first forest now gives $m+n_2\le t-1$ and the second gives $m+Z_0\le t-1$, as claimed. If $t=0$ every listed contribution vanishes.

## 4. Limits and replay

The simultaneous sumset test cannot simply include $Z$ in the shortcut argument, since $[6,8]+Z=[9,14]$. Also, the seventh site 3 in the unconditional long row of [Passage](../menus/Passage.md) has a menu $\{3,7,8,11,12,15,16,19\}$ to 2. Its sum with $R$ misses every power of two. These are arithmetic obstructions to the indicated extensions. Other physical arguments could impose further restrictions.

~~~sh
python3 -B check_menu_forest.py | diff -u check_menu_forest.log -
~~~

The finite checks concern the arithmetic inclusions and the local menus. The two simultaneous forest conclusions use the written cycle and shortcut arguments.

## 5. Cost-one extensions

[ShortMenus](../review/ShortMenus.md) independently obtains the shared-region shortcut and treats more strong menus. The following choices for its cost-one words have the further compatibility required by [MenuQuotient](MenuQuotient.md).

|Word|Sites|Units|
|---|---|---:|
|AAVVAAVVAAD|5,6 and one of 9,10 or 10,11|2|
|AVVAAVVAAVD|4,5 and 8,9|2|
|AAAAAVVAAVVAAD|8,9 and one of 12,13 or 13,14|2|
|DAAAVVAXVVAAVD|11,12|1|
|AVVAAVVAAAD|4,5|1|

The first three rows are split regions with both pairs proper. Where a choice is offered, choose a proper pair, possible by the direct four between sites two steps apart. Each other pair in the table has price eight. The first four rows supply $R$ on each pair. The last supplies
$$
                       Q=\{3,6,7,8,11,12\}.
$$
This may be added to the palette of Section 1. It has gaps at most three and a maximum six above twice its minimum, so the shortcut rule is unchanged. With $R,P,W,Q$ respectively it gives sufficient intervals $[9,19],[9,27],[7,22],[9,20]$. The [local replay](check_menu_forest.py) verifies the price inclusions, shortcuts and these intervals. Thus either forest count may be augmented by the indicated units.
