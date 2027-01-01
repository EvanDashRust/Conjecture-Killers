# A forced height-three site whose whole descending part has just one destination

1 January 2027 UTC. This is a written consequence of [the eleven simultaneous arrangements](sixth_fan.md), at the remaining five-site minimum of a putative radius-six failure. It removes a choice of parent tree from one of the restrictions: the special site below is the same for **every** assignment outside its presented support.

## 1. Data and conclusion

Use exactly the support S at the end of [the first two query stages](sixth_fan.md#1-the-first-two-levels-of-choices). Its four height-three sources are \(X=\{9,19,15,21\}\). For \(x\in X\) write \(p_x\) for its own height-four parent, z for site 17 at height five and o for the center. For a site outside S its possible destinations are first hits of S on strictly ascending paths. Every outside site has at least one. For an old site use just itself. Put
\[
            U_x=\{u\notin S:\ x\text{ is a possible destination of }u\}.
\]
Thus \(U_x\) is the whole descending part below x, independently of the particular parents chosen. Use the four types from the table in the cited result. A possible type needs a literal new valley path from x to another site in S, with open interior off S. All assertions use this fixed S.

1. At most one x has **any** possible valley to o.
2. Some x has **only** type 1, of length nine to z. For every such x the set \(U_x\) is nonempty. Each of its sites has just x as possible destination. Every edge from \(U_x\) to the exterior except for edges to x goes between two sites of height zero; its exterior end has z as its **only** possible destination. At least one such edge exists.
3. For two such sources, the sets \(U_x\) are disjoint and the ascents to z of their respective exterior ends can never meet before z, even if chosen separately.

## 2. A simultaneous choice by priority

If \(u\in U_x\) also reaches another destination w, take two increasing paths from u to x and w. From their last common site forward they are disjoint. They give a valley with a **single** lowest vertex at some height \(j\ge0\), of length \(3+h(w)-2j\), where \(h(w)\) denotes height. Checking the four possibilities, only type 3 fits, with \(w=o,\ j=0\). Thus u itself must have height zero. In particular the four descending parts are disjoint, and their positive-height sites reach just the indicated x.

Give o highest priority, then the four \(p_x\) in any order, then all other old sites in any order. Assign every outside site the highest-priority destination it can reach. This assignment can be realized by simultaneous ascending parents. Take the first step on any ascent to that destination. At the next site no better destination is possible because the starting site could then reach it too. Choices made independently in this way agree after meetings.

If a type 2 path is possible then it has a horizontal edge at height one, joining a site which can reach x to one which can reach o. Their assigned destinations are necessarily x and o. If type 3 is possible, its height-zero bottom can reach both and is assigned o, while the height-one site next to it on the x side must be assigned x. Thus in either case the priority assignment supplies an actual x-to-o extension using the indicated crossing, despite possible changes elsewhere along the two chosen paths.

Suppose x has no o option but does have type 0. The horizontal crossing at height zero goes from a site assigned x to one which can reach \(p_x\). If this latter site can reach x as well it has two destinations other than o, which was excluded. An ascent from the latter site to o or to another priority parent \(p_{x'}\) would give a prohibited valley from x. The two ascending parts cannot intersect: a meeting would give a site of positive height reaching x and another destination. Thus the latter site is assigned \(p_x\), giving a type 0 extension in this same assignment.

Choose the supplied crossing at each of these sources, and any available one at the others. Existence follows by the same full-star argument used in [the simultaneous proof](sixth_fan.md#2-which-extensions-can-coincide). This is one genuine simultaneous choice with all shared tails counted. Every listed word has at most one occurrence of type 2 or 3 in total and at least one occurrence of type 1. This proves the first assertion and forces a source with neither an o option nor a type 0 option, as claimed.

## 3. The whole descending part

At such an x every site in \(U_x\) has only x as destination by the first paragraph of §2. A crossing to z of type 1 exists, so the part is nonempty and has a horizontal exit. Consider any edge from this part to a site v outside it other than x. If v is lower and outside S it too would reach x. If it is higher it supplies another destination to the inside end. When v is in S these arguments use that the five zero sites have no unlisted edges, and that an increasing step into S may stop immediately there. In detail a lower site already in S would instead give a descending path from x terminating at v. Its length is \(3-h(v)\), excluded by the four-type test. Equally high ends give a horizontal crossing to **each** possible destination of v. Such an ascent cannot intersect the one toward x because the latter has only x as destination. Only the crossing at height zero toward z is allowed. This proves the asserted full boundary property.

Finally take two different such x and choose any one horizontal exit at each. If the two chosen ascents to z meet before z, keep them until first meeting and use the same suffix afterward. All sites on the new z-side arms reach only z because their initial sites do. Choose parents to realize those paths and paths to the two sources, then complete arbitrarily. The two selected extensions now have a shared open vertex. This contradicts the disjointness of all eleven surviving arrangements. In particular the conclusion also prohibits a common exterior end.

## 4. Arithmetic at the horizontal boundary

At two different horizontal exits of one such part, choose coherent ascents for the inside ends to x and for the outside ends to z. Let i and j be the heights of the first meetings, respectively, using zero for identical ends. The tree paths have lengths \(2i,2j\) and are disjoint from one another since their destination classes differ. Together with the horizontal edges they form a simple cycle, including when just one of the paths is trivial. Hence
\[
                   0\le i\le3,\quad 0\le j\le5,\quad
                          i+j\notin\{1,3,7\}.
\]
All restrictions apply to an actual horizontal boundary, not to arbitrary equal-height contacts in another component. It remains to exclude such a boundary or otherwise eliminate the final arrangements.
