# Pass 932 — Leviathan: eliminate every C4 witness from a large signed diagonal-bank contraction

The signed contraction of Pass930 removed the automatic two-cell C4 but still permitted several single-cell C4 lift menus. With the actual spare diagonal price-six reserve from Pass931 we can now eliminate all but at most one **original cell capable of a C4 witness**, independent of the selected contractions. Leaving this exceptional cell uncontracted gives an arbitrarily large degree-preserving smaller comparison with **no C4 at all**. This forces the next dyadic scale, not just the trivial quotient square.

## 1. Setup and the only relevant C4 root pairs

Require at least sixteen actual cleaned diagonal cells of Pass929 (larger thresholds are harmless). They need not cover the original graph. Leave the at most one doubly collared cell unchanged. For every selected bare cell discard both hub edges before contracting; for a cell with one p-w collar discard its y-edge at b, for a c-w collar discard its s-edge at v. Reserve three untouched original arms to meet the hub degree quotas; see Pass930.

A quotient C4 can visit at most one contracted cell. Indeed contracted cells have no intercell edges or common ordinary neighbors, and none keeps both hub edges. Two cells on a square would need two common outside neighbors, impossible. A C4 avoiding contracted cells would already be in H. A same-root turn at its unique contracted cell would also lift a real old square. If its two distinct actual roots had an internal path of length four, substituting this would create an old C8. Thus the exact table of Pass930 leaves only these root pairs (as well as their reversals):
```
bare cell: p,c              menu {2,3}
p-w one-triangle cell:
    p,c                     menu {2,3}
    v,w                     menu {2,3}
    p,u                     menu {1,2,5}
    w,u                     menu {1,2,5}
c-w one-triangle cell: mirror (swap p,c; v,b; s,y; u,z).
```
Each hypothetical C4 supplies an actual exterior path Q of length four between its root pair, internally outside this cell, not using a removed incidence. This follows from the unique contracted visit, even if there are other uncontracted cells. We now examine these outside paths in the *original* graph H, not only in one contracted comparison.

## 2. Two pair types are impossible

For the nonhub pairs p,c; p,u; w,u and their mirrors, neither endpoint has an original edge to a hub (Pass925 and Pass928). If an exterior path Q of length four met a hub, that hub must occur at its midpoint. For p,c this is impossible because one of the two length-two portions would join p to s or c to y, where the corresponding actual length-two path within its own cell creates C4. For a pair involving u or w, a length-two portion joining that tip or diagonal foot to either hub is likewise impossible: there is a true exterior length-six route from it to the hub (for w use its price-three path to the opposite hub plus a spare original arm; for u use its price-three path to s plus spare for y, and its actual price-six path to s; reverse for z). The length-two outside portion closes a C8. Choose the spare arm avoiding Q; the bank is large. Thus all these nonhub-pair witnesses miss both hubs.

They also miss every other diagonal cell. Otherwise the subpaths from their first and last endpoints to the first and last entry into another cell each have length at least three: there are no direct edges or common ordinary neighbors between cells by Pass929. With no hubs on Q, this is impossible in a four-edge path. This argument does not require the other cell to be selected for contraction.

Now for p,u a true s-y path of length ten would result by joining p to s by p-v-s (two edges) and u to y by u-w-c-b-y (four edges), with the exterior four-edge path Q between p and u. The two routes in the cell have disjoint interiors and endpoints other than their respective Q endpoints. For w,u the analogous two routes w-c-b-y and u-p-v-s have lengths three and three; again the combined exterior path yields an actual s-y path of length ten. A separate untouched diagonal cell supplies six edges between s and y, making C16. Thus p,u and w,u, and their mirror cases, cannot occur.

## 3. Every remaining square witness has a real length-eight hub path

Only p,c (bare or one-collar) and v,w (one p-w collar) or b,w (mirror) remain.

For p,c the exterior price-four path misses all hubs and other diagonal cells by §2. Join to s along s-v-p (two) and to y along c-b-y (two). This is one real s-y path of price eight, with its variable outside portion off every diagonal cell.

For v,w the outside path must start at v with its unique exterior incidence v-s, then use a simple three-edge s-w path off this cell. It cannot use y internally: s-y is absent, and w-y is absent. Its two internal ordinary sites cannot lie in any different diagonal cell, because that would produce a path of length at most two from w to that other cell, missing hubs, contrary to Pass929. Now the actual route
```
w -- u -- p -- v -- b -- y
```
has length five. Appending it to the three-edge s-w part makes a simple s-y path of price eight. The new route uses v only on this final cell leg, not on the exterior three-edge portion. The mirror case gives the same price-eight witness with reversed hub roles. Thus every potential original square witness at a cell surviving §2 produces such a genuine eight-edge route.

## 4. At most one original cell supports a potential square witness

Take any two of the above potential witnesses from different cells, allowing one to be of the p,c type and the other of the hub-w type. The chosen exterior portions avoid all diagonal cells and, except for a possible starting hub in the latter case, avoid both hubs. We claim these portions cannot share any ordinary interior vertex.

* Two p-c portions: concatenate the flank from p_i to a meeting site and the opposite c_j flank from it. After loop erasure this is a real p_i-c_j connector of price at most six. Its interior misses the hubs and endpoint cells. The strengthened price-three/six matrix of Pass931 forbids all such cross-type prices through ten.
* A p-c portion and a hub-w portion: join a p_i (or c_i) flank to the w_j flank. The resulting connector has price at most five, again impossible by that same matrix.
* Two hub-w portions: join their w flanks; the connector has price at most four, impossible for w-w by the spare-six matrix.

These uses of the matrix are literal: all flanks are off diagonal cell interiors other than the endpoint roots, and miss both hubs; spare actual arms and diagonal cells avoiding the connecting paths exist. In fact the outside portions avoid all diagonal cells, so choosing a spare different from the endpoint indices is immediate. The other hub is never internal to a flank. If both hub-w paths start at the same hub they may of course share that endpoint; it is not an ordinary interior meeting.

Consequently the two real eight-edge s-y witnesses from §3 are internally vertex-disjoint, since their endpoint-cell pieces are in distinct cells and all outside portions avoid the other cells. Their combination produces C16, a contradiction. There is therefore at most **one** original cell for which a potential C4 witness of the permitted type exists in H, independent of any choice of which cells were contracted. This proof covers multiple paths from one cell too: the assertion concerns the number of different supporting indices.

## 5. Actual smaller C4-free comparisons

Leave this at most one exceptional cell unchanged, also leave the at most one doubly collared cell unchanged, and reserve at least three original arms to protect both hub degrees (the already excluded cells can be used toward this reserve). Contract any nonempty subset of the remaining cells with the designated hub deletions. This is a simple, degree-admissible, strictly smaller graph by Pass929–930. It contains no C4: an unchanged one would contradict H, two contracted visits are geometrically impossible, and the one-visit cases were exhausted above in actual original H. The number of eligible cells tends to infinity if the diagonal bank does.

By true minimum some dyadic cycle must now have length at least eight. Its true cell-turn choices satisfy Pass930's interval and residue inequalities. This does not yet exclude C8 or higher powers or bound the bank; their outside path systems can involve more visits or longer paths. However, the smallest dyadic witness is ruled out uniformly without losing the original degree constraints or requiring a bound on receiver size. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass932.js) and [receipt](check_pass932.txt) independently enumerate the literal root-pair menus with the prescribed hub deletions, verify the actual price-eight and price-ten routes and test the exact connector exclusions used to separate witness supports.
