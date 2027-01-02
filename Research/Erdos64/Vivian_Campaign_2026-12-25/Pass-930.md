# Pass 930 — Leviathan: two-triangle cells are rare and signed cell contractions have exact spacing and lift constraints

Pass929 isolated the diagonal five-to-seven-site cells, with a legal contraction and hub-deletion operation. Here the full two-triangle case is essentially eliminated, leaving only five- and six-site cells. We derive a concrete short-connector matrix and a controlled set of possible dyadic witnesses in the remaining signed contractions.

## 1. At most one doubly collared cell

A diagonal pentagon with **both** triangle tips has a real length-eight s-y path
```
s -- v -- p -- u -- w -- z -- c -- b -- y.
```
Two such cells have disjoint interiors by Pass929, so their length-eight paths form C16. Hence at most one of the doubly collared (seven-site) cells exists in the entire bank. Leave it unchanged. Leave three other original arms uncontracted to preserve the hub degree quotas. For every other selected cell choose these legitimate hub deletions of Pass929:

* bare pentagon: delete both hub edges;
* one p-w triangle: delete the y edge at b;
* one c-w triangle: delete the s edge at v.

A single-triangle cell has exactly one pair of roots at internal distance three, namely opposite tip and opposite central endpoint (u,b for the p-w triangle, or z,v for the c-w triangle). The indicated hub deletion removes that root from all retained exterior incidences. This follows from the literal cell's full-star and internal adjacency description (v,b have no other exterior neighbors). Thus every distinct-root turn in any contracted cell now has internal minimum at most two, with no exception.

## 2. Exact short connectors between different cells

Use Pass929's minimal contact-to-hub path menus. For two endpoint contact types x and x', add those menu prices on a common hub, or opposite hub prices together with a third original length-three s-y arm. This gives an explicit physical exterior set E_{xx'}. For every genuine connector between two different cells that meets no endpoint-cell site internally and misses s,y, of length d<=10, choose the spare arm disjoint from that connector when needed. If the original cleaned list has at least fourteen arms this is possible: the connector has at most eleven sites, each can meet at most one original arm interior, and omit also the two endpoint indices. The same-hub connectors require no spare. Thus d+E_{xx'} cannot contain any power of two. The following is the full list of allowed short prices by this **necessary** test (not a claim of attainability); u denotes the p-w tip, z the c-w tip:
```
             p        c        w        u        z
p           {3}      {4}       —        —        —
c           {4}      {3}       —        —        —
w            —        —      {3,4}      —        —
u            —        —        —        —       {10}
z            —        —        —       {10}      —
```
The calculation uses only powers 4,8,16,32, exact integer sums and the physically established minimal menus; additional routes within a particular expanded cell may only shrink the allowed lists. A connector may pass through sites of other uncontracted cells, provided it avoids the two endpoint cells, the hubs, and the chosen spare arm. In particular tip-to-other-contact connectors must have price at least eleven except a possible opposite-tip price ten. This is stronger than the no-intercell-edge/no-common-neighbor conclusion.

## 3. Full finite menus in the signed contractions

A bare cell has exactly the internal path menu {1,4} for adjacent distinct roots or {2,3} for the others. A singly collared cell has one of the menus
```
{1,4,5}, {2,3}, {2,3,4}, {2,3,4,5}, {1,2,4}, {1,2,5}, {3,4}.
```
The final {3,4} case is the forbidden root pair removed in §1. The lists, including their root-pair distribution, are exhaustively enumerated on the literal five- and six-site graphs in the finite control. All remaining menus have maximum adjacent gap three and minimum one or two. Every menu other than the bare adjacent-root {1,4} contains two consecutive prices. Call that bare adjacent-root menu rigid; all the others flexible. The only flexible menu without an interval beginning at its minimum is the late menu {1,4,5}. The other flexible menus are early (min and min+1 attained).

Take a forced dyadic quotient cycle T from the signed contraction. It visits k_0 contracted cells, including k distinct-root turns. If k=0 it already lifts to the old power, impossible. It visits each cell at most once; their interiors are disjoint and every outside incidence has a unique actual root. Its old lifts are exactly the sums obtained by inserting, independently at each distinct-root turn, an actual internal cell path. Same-root turns insert zero. In particular if the minimum sum is L and maximum sum U, old prices include the exact min and max T+L, T+U. There is no cross-cell edge, so k<=k_0<=T/2; since each distinct minimum <=2, L<=T. More sharply if k_0>=2, the cyclic gaps between consecutive contracted visits have length at least three except for at most two gaps through s or y of length two. Thus T>=3k_0-2, and k<=k_0. This uses only the real no-common-ordinary-neighbor conclusion of Pass929; it does not assume the stronger short-connector matrix holds for a gap through a hub.

For T=4 there can be at most one contracted visit, since two cells on a C4 would have two common outside neighbors; the only possible shared two hubs are also excluded by the selected hub deletions. The one turn must be distinct-root, and its menu cannot contain four (otherwise lift to old C8). Thus any such forced C4 has one of the explicitly listed menus {2,3} or {1,2,5}; it is not the old automatic two-cell hub C4.

## 4. Exact near-dyadic reserve exclusion for many flexible turns

The following elementary integer interval rule applies to actual independent menu addition. If a full integer interval has width at least two and the sorted appended menu has maximum gap at most three, their Minkowski sum contains the whole interval from the sum of the lower endpoints to the sum of upper endpoints (overlap or touch). This holds under successive additions.

Assume k>=7 and at least two flexible turns. Choose two of them as interval seeds. If there are at least two early menus, use their first unit intervals; relative to the total minimum these cost zero, and lose at most three above per seed. Otherwise at most one is early, and two flexible seeds can be taken using late intervals [4,5] where needed. Every late seed costs three relative to that menu minimum and loses nothing above. Since all non-early turns have minimum one, the number of minimum-one turns is at least k-1>=6. And since T>=2k, this gives T-L>=6, sufficient for the extra two late-start costs. The two chosen unit intervals add to width two. Appending every other entire independent menu then supplies a full old lift interval
```
           [T+L+e, T+U-f],   0<=e<=6, 0<=f<=6, L+e<=T.
```
Consequently U>=T+6 is impossible under these hypotheses: the actual interval would contain 2T. In particular because all menus have maximum at least three, sufficiently many large-price turns cannot witness a power if their aggregate maxima cross that threshold. The sharper spacing T>=3k_0-2 often matters; one cannot infer from distinct-turn count alone that U>=T+6. For many rigid turns with max four or many triangle menus with max five the inequality is a substantive extra restriction.

If all turns are rigid, the actual lift lengths are precisely T+k+3j, 0<=j<=k. Dyadic exclusion then requires that for k>=T/4 the exact residues k and T modulo three differ (since k<=T/2). This is an exact remaining modular escape; it is not removed by calling the bank large. For one flexible turn the corresponding finite menu plus this three-step set can be used directly, without assuming a full interval.

The resulting constraints apply to every admissible choice of signed contraction from §1. No conclusion that a witness must visit a sufficiently large proportion of contracted cells, or have two flexible turns, follows yet. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass930.js) and [receipt](check_pass930.txt) exhaust the small literal cell menus, the 25 short-connector table entries, integer seed interval rules and exact rigid residue conditions.
