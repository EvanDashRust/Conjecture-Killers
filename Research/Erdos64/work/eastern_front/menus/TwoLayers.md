# Simultaneous deletion at two lengths

**Written theorem.** Use unrestricted minimum order and then minimum size. With the assignment, two- and four-edge capacities and double-owner savings of [WholeComponents](../WholeComponents.md), let $N_s$ count single owners whose assigned component is a path of $s$ consecutive sites, with two high contacts at each end. Let $N'_4$ omit the owners meeting both ends. There is **no local-cost restriction**, nor any constraint on where the exterior contacts of these owners go. Then
$$
 \boxed{N_2+N_3+N'_4+N_5+4\varepsilon+j
      \ \le\ E_x+E_y+\sum_{\rm doubles}\min(p_i,\beta_i).}          \tag{1}
$$
Here $j$ can be zero or the additional saving of [Transfer](../parity/Transfer.md), $p_i$ is a possible obstruction count defined below, and $\beta_i=(b_i-2)_+$ for the number $b_i$ of contacts of this double owner with two-contact sites. In particular all six tight five-site words have a joint cost. A foreign contact at **any** group is allowed, even a different member of the family under deletion. An owner with exactly two contacts outside its path pays the full worst-case price in this proof. An owner with fewer exterior contacts gives a larger saving.

The idea is to count a lost two-edge path just once even when both ends disappear. Its second deleted incidence can then pay for a loss in the four-edge projection. The same idea on a retained collection of components appears in [CascadeForest, Section 3](../incidence/CascadeForest.md#3-two-projections-on-every-retained-side). Here we **keep** the components even when the owner is removed. It may be used internally for other paths.

## 1. A general test

Let $H$ be the independent high vertices of degree at least four, $h=|H|>0$, and $L_j$ the cubic vertices with $j$ high neighbors. Order minimality excludes $j=3$. Assign each component outside $H$ to an owner leaving at most two contacts outside that component, and group components by owner. Such an assignment exists by deletion. The weaker choice with **zero** exterior contacts is also allowed. A double owner has degree four, uses two contacts on each of two components and has no exterior contact. For each owner $i$ write $b_i$ for the number of its neighbors in $L_2$ within its own group, and $o_i$ for the total number of its contacts outside the group. Put $\varepsilon=\mathbf1_{t>0}$ for $t$ unassigned high vertices.

Use the base projection of [WholeComponents](../WholeComponents.md#3-a-packing-on-all-high-vertices) on all high vertices. Each group contributes $P_i=K_i+u_i$ units at length four. An ordinary label connects two or three terminals, with a simple four-edge path for each pair, and has weight the number of terminals minus one. All interiors are disjoint between labels and avoid the terminals. Each terminal occurrence uses a different outer site on the label. The path for a pair can always be taken with the corresponding sites. Each chosen site can use **any** available high contact. Put
$$
                   x=2h-|L_2|,\qquad y=2h-\sum_i P_i .
$$

Choose any set $S$ of single owners. In each selected owner's own group allow a replacement of weight $P'_i$ on all high vertices except that owner, whose use internally is permitted. Require the same outer-site and interior conditions. Thus a used outer site has an available high contact other than $i$, and one can still choose that contact freely among those other than $i$. There are no shared outer sites between different incidences of a packing. Set
$$
                    \gamma_i=4-b_i-o_i+P'_i-P_i .
$$
I claim
$$
       \sum_{i\in S}\gamma_i+4\varepsilon+j
              \le E_x+E_y+\sum_{\rm doubles}\min(p_i,\beta_i).       \tag{2}
$$
The positive parts can be summed by selecting only the profitable replacements. Different lengths are used in **separate** projections throughout. No mixed-length lifting assertion is needed.

First take no baseline double deletions, so the right side is just $x+y$ and $j=0$. Delete all of $S$ from both terminal sets. Let $o_1,o_2$ count their exterior contacts to $L_1,L_2$ respectively. In the two-edge projection, if $J$ sites have both high contacts deleted then the exact number of lost edges is
$$
                    \sum_{i\in S}b_i+o_2-J .
$$
At length four start with all the replacements, retaining the base packings elsewhere. Each affected exterior contact to an $L_1$ site costs at most one unit. An affected $L_2$ site can lose a unit only if **both** contacts disappear, since otherwise a surviving neighbor can be chosen. This applies also to an outer site of a replacement inside a selected group. Thus the extra loss at length four is at most $o_1+J$. Restrict each label to the surviving incidences, discarding it if fewer than two remain. The drop in weight is at most the number of lost incidences. Choosing the same high neighbor at two ends of one route is impossible by square avoidance. All surviving choices still have private interiors. The two bounds of $2(h-|S|)-2\varepsilon$ from WholeComponents now give
$$
  x+y \ge 4|S|-\sum_{i\in S}(b_i+P_i-P'_i)-o_1-o_2+4\varepsilon,
$$
as claimed. In particular **no independent-set loss** is necessary.

## 2. Keeping the double-owner savings

Recall the changes at the doubles. At length four fix the packings and terminal deletions yielding $\sum\delta_y+j$ from [WholeComponents](../WholeComponents.md#what-double-owners-cost) and optionally [Transfer](../parity/Transfer.md#2-the-groups-at-equality). They use only ordinary labels, sometimes including a new route through two unused $L_2$ sites and the double owner. The double owners removed at this stage form a set $D$. At length two deleting the doubles with $b_i<2$ yields $\sum\delta_x$ where $\delta_x=(2-b_i)_+$. Thus
$$
                   E_x=x-\sum\delta_x,\qquad E_y=y-\sum\delta_y .
$$
For $i\in D$ count in $p_i$ every outer $L_2$ site in its retained length-four choices, including any new route, meeting both this double owner and a different **nonfree** high vertex. These are the blockers of [SupplierShift](../projection/SupplierShift.md#3-which-contacts-can-obstruct-a-deletion). Overcounts are allowed. Put $p_i=0$ off $D$.

At length two delete also any chosen $D'\subseteq D$ with $b_i\ge2$, before removing $S$. The additional cost against the double saving is $\sum_{D'}\beta_i$ since the net saving at such a vertex is $2-b_i$. Two double owners cannot be adjacent in this projection since all their contacts lie in their own disjoint groups. Now remove $S$ from both projections.

Let $J$ count sites in $L_2$ having both contacts deleted at length two, at least one contact in $S$. The additional two-edge loss on removing $S$ is still $\sum_{i\in S}b_i+o_2-J$. In the four-edge projection any further $L_2$ loss outside those $J$ sites must use both a member of $S$ and a double removed at length four only. This double lies in $D\setminus D'$ and has $b_i\ge2$. Its contribution is at most $p_i$. Changes for singles do not affect the earlier double packings since all the interiors used in them belong to the corresponding double's group and may include its owner. The additional four-edge loss, apart from the replacements themselves, is at most $o_1+J+\sum_{i\in D\setminus D',\ b_i\ge2}p_i$. Choosing $D'$ just when $\beta_i\le p_i$ among eligible doubles proves (2).

## 3. Entire families of short paths

For a path of $s$ sites write them in order $1,\ldots,s$. An end site has a high neighbor other than the owner even if it meets the owner. The owner has at least two contacts on this path and cannot meet sites at distance two. The base count is $\lfloor s/3\rfloor$ and $o_i\le2$. In each of the following cases
$$
             P'_i\ge\lfloor s/3\rfloor+b_i-1,
             \qquad \gamma_i\ge 1+(2-o_i).                         \tag{3}
$$

* At $s=2$ the owner meets both ends. Use the four-edge route through the two sites and the owner between their other contacts.
* At $s=3$ the owner cannot meet both ends. The ordinary triple retains both outer contacts.
* At $s=4$ or $5$ and $b_i=0$ it suffices to take the empty packing. If $b_i=1$ orient the path with site 1 meeting the owner. Site 3 cannot meet it. Use the triple beginning at 1.
* At $s=5,\ b_i=2$, site 3 cannot meet the owner. Use the three-terminal label at sites 1,3,5. The pairs use the two ordinary triples or the route through 1, the owner and 5. The three contacts are distinct by the three available four-edge paths. Each pair is used as an **alternative** in this one label. It is unnecessary to use both triples simultaneously.

Summing (3) in (2) proves (1), including the extra saving $2-o_i$ for each indicated single owner. One can also replace $j$ by zero and the obstruction term by $\sum\beta_i$ for a statement independent of all equality classifications. For a single with any number of sites the same test (2) uses the actual attainable weight. In particular a clean path of order $3K+2$ with both ends meeting the owner and $K$ ordinary triples available strictly between them, avoiding owner-only contacts at triple ends, always qualifies. Add the end route through the owner to those $K$ triples. This generalizes the two-site case.

### Scope

The uncounted four-site path with both ends meeting the owner really is different in this argument. For distinct outside contacts the available four-edge pairs on sites $1,\ldots,4$ inside the path and owner are $13,14,24$. No two such routes have disjoint interiors, and there is no triangle. This blocks a replacement of weight two by the stated ordinary-label rule. A path of order eight with owner sites $1,4,5,8$ also has no spare third unit under this rule. Its available pairs are $13,18,68$. These examples explain the need for a different comparison for groups that can saturate (2).
## 4. Adding the active-star gains

Let $G_*$ be the sum $H_A+2N+L+L'+L_D$ of all gains in [RealStars, Section 2](../review/RealStars.md#2-the-simultaneous-substitution). We can add $G_*$ on the left of (1), obtaining
$$
    N_2+N_3+N'_4+N_5+G_*+4\varepsilon+j
                       \le E_x+E_y+\sum_{\rm doubles}\min(p_i,\beta_i).    \tag{4}
$$
Each real center is a single owner outside the short families in (1). Every required leaf site is either retained on a free terminal or is an interior $L_1$ site with a foreign supplier. If that supplier is removed we may drop just that spoke, costing one unit for the exterior contact already counted in $o_1$. The other spoke and turn choices remain available. The ordinary disjoint triples in that construction use free terminals. Thus the changes in Section 1 still cost at most the stated amounts. The binary endpoint comparison of RealStars includes all retained ordinary labels and these stars in one test.

There is a stronger **four-edge-only** bound on the subfamily $N_{5,2}$ of $N_5$ meeting both ends:
$$
                  \boxed{N_2+N_{5,2}+G_*+2\varepsilon+j\le E_y.}     \tag{5}
$$
Indeed delete all these owners at once just at length four. Each saves two units of capacity and adds one unit in its own replacement. Each of its at most two exterior contacts can cost at most one unit **including in another replacement**, since an affected label can always be restricted to its remaining terminals. At a site with two deleted high contacts at least one contact is exterior to its owner's group. If the other is the removed home owner or a removed double owner, the remaining contact is exactly the one charged. If both are exterior a single charge suffices. The costs at the stars were just checked. This proves (5) without coloring the graph of mutual dependencies. It also explains why the stronger factor in (5) needs no extra obstruction term.
