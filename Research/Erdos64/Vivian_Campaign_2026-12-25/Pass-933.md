# Pass 933 — Leviathan: remove the multi-cell C8 witnesses by the unique opposite-hub two-edge leg

Pass932 eliminated every C4 from a large signed contraction. We now show that on an unbounded diagonal-bank sequence one can choose an unbounded subset of contractions such that **every forced C8 visits just one contracted cell**. This uses a physically unique short leg and the extra hub price of a spare collared cell, not generic absence of triangles. The singleton C8 remains open.

## 1. A globally unique opposite-hub two-edge leg

As before the vertices p_i and c_i are the roots on the two sides of an actual diagonal cell. An exterior length-two route from p_i to s would close C4 with p_i-v_i-s; similarly c_i to y. The remaining possibilities, an actual outside path p_i-a-y or c_i-a-s, will be called an opposite leg (its ordinary interior a is outside that cell). Each gives a genuine length-four s-y route:
```
s -- v_i -- p_i -- a -- y,
s -- a -- c_i -- b_i -- y.
```
Two opposite legs belonging to different cells have disjoint interiors, because cells do not touch or share ordinary external neighbors (Pass929). Their ordinary sites a cannot lie in another diagonal cell. Two legs at the same cell of different types are also disjoint inside the cell, and their two ordinary sites cannot coincide, by the one-incidence-per-outside-neighbor property. Repetition of the same type at one root would itself give C4 by two length-two paths between that root and the hub. Thus **at most one opposite leg exists among all the diagonal cells**, or two of these length-four routes would make C8. Leave its cell unchanged.

## 2. Exact lower bound on exterior root-to-hub approach prices

In the signed contractions of Pass930 a new cell vertex retains either no hub (bare pentagon) or exactly one (s for a p-w collar, y for a c-w collar). The only direct actual edge to a hub at a retained root is the v-s or b-y edge accordingly. A proper exterior path between another root and a hub, with its interior avoiding the endpoint cell and other hub, has price at least three once the exceptional opposite-leg cell is omitted. Indeed for p,c the near-hub price-two closure is C4 and the opposite length-two path was just removed. For w,u,z the actual route to either hub of length six is available by the real cell-to-hub menus and a spare original three-edge arm, so a length-two exterior path would give C8. Direct edges for these roots are absent by the cell saturation and original cleanup. Root v,b have only their own direct exterior incidence, no other route admissible with interior avoiding their cell. The spare arm can be kept disjoint from these short paths by the many-cell hypothesis.

A further exact restriction applies to a singly collared cell. For a p-w collar, all other retained roots p,c,w,u have an actual five-edge path to the hub **y** whose incidence was discarded. The chosen paths to y are
```
p-u-w-c-b-y,
c-w-p-v-b-y,
w-u-p-v-b-y,
u-w-p-v-b-y.
```
All have five edges, are simple, and stay in the actual cell up to y. Reverse the cell for a c-w collar. Thus an exterior price-three path from a root of a singly collared cell to its discarded hub would give C8. After omitting opposite-leg exceptions, every exterior leg to that discarded hub has price at least four, unless it is an inadmissible traversal through the cell itself.

## 3. Growing bare-cell family

Suppose there are arbitrarily many bare diagonal cells. Leave all collared cells uncontracted, as well as the exceptional cell of Pass932, the opposite-leg exception, and three original arms. Contract any nonempty subset of the remaining bare cells and drop both hub incidences. This is admissible and has no quotient C4 by Pass932.

Take a quotient C8 that visits at least two contracted cells. Split it into cyclic gaps between consecutive contracted visits. Each actual gap avoiding s,y has price exactly three, if its price is at most eight, by Pass931 with the actual price-six spare reserve (the only allowed short connectors are p-p or c-c of price three). Every gap through a hub has price at least six: both endpoint legs must have length at least three, since bare cells retain no direct hub edge and opposite length-two contacts are omitted. A gap using both hubs is no cheaper. The cycle has at least two gaps; any remaining gap has price at least three. If a hub gap occurs the total is at least nine, not eight. Otherwise the total is a multiple of three, also not eight. Contradiction.

Therefore every quotient C8 in these comparisons has at most one contracted cell, and cannot avoid them altogether since H was dyadic-free.

## 4. Growing singly collared family

If the diagonal list is unbounded but the bare sublist is not, there are arbitrarily many singly collared cells (the doubly collared case has at most one). Choose an arbitrarily large subset of the singly collared cells, leaving the exceptional cells and three original arms as before. In particular take enough original collars to have a price-seven spare cell disjoint from every actual gap of an eight-edge cycle; any fixed threshold >=14 in the original collar list suffices. No need to assume a common orientation of the collars. Use Pass930's prescribed hub deletion, so each contracted cell retains exactly one original hub edge.

A quotient C8 with at least two contracted visits cannot have a gap avoiding both hubs: the price-three/six/seven matrix of Pass931 forbids every such gap through length eight (only opposite-tip ten survives through ten). Thus it has exactly two gaps and each passes through just one of the two hubs. They cannot both use the same hub because the cycle is simple, nor can one use both. Each gap is a sum of two exterior hub-leg prices.

If a gap uses direct hub edges at both ends, it has price two, and both cells retain that same hub. The other gap through their discarded hub costs at least eight by §2 (every surviving approach at least four). Total at least ten. Otherwise each gap costs at least four, since it uses at most one direct hub leg and every nondirect leg costs at least three. Total eight would require two gaps of four, each with one direct leg and one price-three nondirect leg. The two cells must retain different hubs, since the two gaps use different hubs and each needs a direct leg. The nondirect leg at either cell would then be to its discarded hub, where price three was just excluded. Contradiction.

Therefore these arbitrarily large signed comparisons also are C4-free and have no C8 with multiple contracted visits.

## 5. The actual remaining witness

In both alternatives the remaining dyadic witness is of length >=16 or else a C8 with exactly one contracted cell. This is a structural restriction on every qualifying choice of contraction of the selected sublist, not an average density argument. Eliminating the singleton octagon requires controlling a true exterior price-eight path back to one small cell; the earlier two-cell connector matrices cannot simply be used for that same-index path. One could also directly tackle the larger witness via compatible intervals and residue constraints of Pass930. No unrestricted series-class ceiling has yet been obtained. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass933.js) and [receipt](check_pass933.txt) exhaust a conservative finite inventory of mixed C8 gap possibilities at two or three contracted cells using only the actual path menus. The main homogeneous-bank exclusions above follow directly from the proved leg bounds and are also checked by the finite inventory with the appropriate exclusions.
