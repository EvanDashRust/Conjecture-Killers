# Deletions with both two-edge and three-edge arrivals

**Written theorem with a finite menu check, 27 December 2026.** Use the unrestricted minimum, assignment and costs in [ShortDeficits](../incidence/ShortDeficits.md). Among its tight unexceptional singles write $H_A$ for AAVVAXVD and AAAAAVVAXVD, $H_D$ for DAXVVAAV, $N$ for the seventeen-site count and $P$ for DAAD and $V$ for VAAVVAAV. Leave the tight five-site singles out of this count. Among the acyclic clean singles of cost one write $L,L'$ as in [RealStars](RealStars.md), and $A$ for all the others. Write $A_2$ for the clean singles of $T=r=2,\ f\ge K$. On the exceptional set $\mathcal R$ keep the designations $\eta_i$ and blockers $p_i$ of ShortDeficits. Then

$$
 \boxed{P+V+H_D+A+A_2+L+L'
              \le E_y-j-2\varepsilon +\sum_{\mathcal R}(X_i-\eta_i+p_i).}   \tag{1}
$$

In fact the sum on the right may omit all cost-one clean singles and all $A_2$. This is a single all-high four-edge comparison with the eligible owners removed. No charge to $E_x$, and no restriction on the unselected groups' interior lengths, is needed. The main point is to include the supplier of an **interior** X site in the same conflict graph as the suppliers at path ends. The arithmetic misses a particular triangle. A choice of which owners to keep makes those triangles harmless.

## 1. Cheap conflicts on an eight-site path

Take the owners of the groups counted in $P,V,H_D,A,A_2$ as vertices of a directed graph. At heads of the following types draw the indicated arcs from any other vertex of this graph supplying the indicated high contact.

|Head|Receiving sites|
|---|---|
|VAAVVAAV|1,8|
|DAXVVAAV|3,8|
|DAAVVAAV|8|
|DAAVVXAD|6|

A receiving V is at an end and the contact is the foreign owner there. A receiving X is an interior site and the contact is its unique high neighbor. The owner of the row has contacts $1,4,5,8$. Other vertices in the graph can supply these rows but have no incoming arcs unless themselves listed. The arguments below apply to any subfamily of these arcs.

Use the following four menus of passages. These lengths refer to actual paths in the original graph.

|Type|Passage|Menu|
|---|---|---|
|0|X supplier to owner|3,4,7|
|1|V supplier to owner|2,5,6,9|
|2|X and V suppliers at the same head|5,6,7,8,9,10|
|3|Two V suppliers at the same head|4,7,8,9,10|

For sites $i<j$ a direct passage has length $2+j-i$. With owner contacts $a,b$ and $\max(i,a)<\min(j,b)$ the two disjoint intervals through the owner give $4+|i-a|+|j-b|$. A single supplier at $i$ has a passage to the owner of length $2+|i-a|$ at any contact $a$. These give the table, reversing the row at 6 for the single X. The type 2 or 3 menu shows two arrivals have distinct suppliers, since an equality closes an octagon.

Now traverse a simple undirected cycle, provisionally allowing opposite arcs on two vertices. A vertex with a single arrival on the cycle uses its type 0 or 1 menu. At a sink use one passage of type 2 or 3 between the tails. At a source concatenate at the common terminal. Each head uses a private site set and can occur just once, even if a two-tail path uses its owner internally. Thus **every** sum in the selected menus is realized by a simple physical cycle. This is the directed incidence lift of [ContactCycles](../incidence/ContactCycles.md), with additional menus.

Any nonempty multiset of these four menus admits a dyadic sum except exactly three copies of type 0 alone. The [check](check_active_owners.py) enumerates all multisets at sizes one through six. Every six admit a full integer interval $[x,2x]$. Each successive menu has gaps at most three and maximum at least twice its minimum, so this interval property persists. The [receipt](check_active_owners.txt) includes both the local routes and the missed triple. In particular opposite arcs are impossible and every simple undirected cycle is a directed triangle of X arcs. Each head has at most one X arrival, so the triangles are vertex-disjoint.

## 2. Retaining one owner on selected triangles

In any finite graph on $m$ vertices in which the only simple cycles are vertex-disjoint triangles, one can select a vertex set $D$ with

$$
                           2|D|-e(D)\ge m .                           \tag{2}
$$

Here $e(D)$ counts edges induced by $D$. On a connected component with $l$ vertices and $b$ triangles there are $l-1+b$ edges, since removing one edge per triangle gives a tree. If $b=0$ take all vertices. Otherwise shrink each triangle to a vertex, obtaining a tree since any remaining nonbridge edge would belong to a different cycle. Root the tree at a triangle. In every **nonroot** triangle omit the vertex meeting its edge towards the root. The $b-1$ omissions remove two triangle edges and at least one further edge each, all these counted edges distinct by the rooting. Thus the selected value is at least
$$
                2(l-b+1)-(l-1+b-3(b-1))=l .
$$
This proves (2). In the present application every omitted owner is a head with an X arrival. If it owns DAXVVAAV, use its triples at $2,3,4$ and $5,6,7$. If it owns DAAVVXAD, use the same triples. In either case both triples use just free contacts and the retained owner, with X placed in a middle. Hence the full $K=2$ is retained under arbitrary deletions at the other vertices.

## 3. Simultaneous weights

Use the four-edge comparison with the original double deletions and the $j$ additional ones. Remove the owners selected in $D$. At each selected head in Section 1 take the triples $1,2,3$ and $6,7,8$. Use the free contact at every A and D end site. The unavailable incidences number at most $e(D)$ in total, since each loss is a selected supplier at an indicated site of a selected head. Double owners have no exterior contacts. Every remaining triple contributes a unit.

At DAAD take the triple $1,2,3$ using free contacts. At all the other selected nonheads the original $f$ satisfies $f\ge K$ and $M=K$, by [ShortMenus, Section 1](ShortMenus.md#1-clean-singles-at-cost-one) and [ProtectedSupply, Section 2](../parity/ProtectedSupply.md#2-exceptional-singles). The free-terminal choice, possibly using the deleted owner internally, therefore supplies at least the original $K$ without losses. Together with Section 2 we have gained at least $2|D|-e(D)$. The $A_2$ groups are nonheads and can only be suppliers, so the basic estimate so far gives one unit per group, including each such group.

Keep the owner at each tight five-site single. Every one retains a whole triple using only free contacts or its owner. At AAVVA use $1,2,3$. At the other five words use $2,3,4$. The X site, if present, is a middle.

Use all the real stars of [RealStars, Section 2](RealStars.md#2-the-simultaneous-substitution), dropping every X spoke whose supplier is deleted. The guaranteed extra weight is still $L+L'$, since each of the first two rows loses at most one spoke, the third at most two, and the final row at most one. All centers are kept, and all other leaves are free.

On the remaining exceptional groups, protect the designated X whenever its supplier is deleted, as in [ShortDeficits, Section 1](../incidence/ShortDeficits.md#1-protect-an-additional-site). There is at most one designated site in each such group and no protection changes a group undergoing a double deletion. The further losses are at most $X_i-\eta_i+p_i$ there. Indeed a lost exterior contact at a site with one high neighbor must be an unprotected X. A site with two high neighbors can use either one and can lose both only at an X or at a double blocker. Each ordinary label loses at most one unit per unavailable outer site. This argument includes the extra links at doubles through unused outer sites. The remaining unexceptional double groups use no X and no blocker. Every region in the comparison uses private sites and only its own deleted owner internally, except for retained real centers as justified in RealStars. All free terminals stay available.

This proves (1) with one unit per $A_2$. For the counting argument it is not valid in general to claim a further unit from such a source, since its two supplier contacts could enter heads. The gains at sources already pay for the arcs leaving them in (2).

### Replay

~~~sh
python3 -B check_active_owners.py | diff -u check_active_owners.txt -
~~~
