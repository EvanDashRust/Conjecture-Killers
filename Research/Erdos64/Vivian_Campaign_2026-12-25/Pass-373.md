# Pass 373 — Close the complete hard-collar K4 switch by matching its power bands

28 December 2026 UTC. **New exact exclusion of a complete near-dyadic-free switch, including the hard-collar case left in Pass 371.** Rather than assume the six chosen price branches satisfy a triangle inequality, compare all seven logical K4 circuits using their genuine turn menus. An actual alternate path through the spare collar selects a turn whose price determines the same preceding power on both its triangle and its quadrilateral. Three such selections must use different triangles and quadrilaterals, contradicting their equal total powers. The unresolved marker-containing direction is kept separate.

## 1. Physical scope

Take a K4 assembly of four disjoint physical regions. A region is either a singleton with three actual incident links, or a genuine 2-connected three-contact region with distinct contacts of degree at least two, all other sites full, and ordinary smaller-body comparison available as in [Pass 371](Pass-371.md). A contact triangle is permitted. The nontrivial regions are strictly below the comparison order and satisfy the required smaller ordinary-body weak-interval license; the full assembly need not be below the minimum N. Each of the six crossing links is an actual independent private slot. Two opposite links are nonbare with available intervals [a,2a+c], c>=1, and the other four are true unit edges. Simplicity and privacy are required throughout. Each simple quotient triangle or quadrilateral visits each region only once, and there its actual turn is any simple path between the two prescribed contacts, possibly visiting the unused third. All crossing-length choices and the turns in different regions are independent.

**Claim.** The assembly contains a genuine dyadic cycle, or at least one of its nontrivial regions contains a real simple cycle of length D+1 or D+2, D a dyadic >=4.

This covers the complete hard-collar fallback of Pass 371, including the v-singleton switch from Pass 370 when its other directions really have the three-contact degree conditions. It is stated more generally for a physical assembly, not as a proof that all directions of the original marked root are complete. A cut direction carrying the omitted marker may have additional degree losses, which are not admitted under these hypotheses.

## 2. Choose effective menus once, independently of the circuit

Suppose neither asserted alternative holds. At any nontrivial three-contact region and any turn, the spare removal in Pass 371 cannot create a dyadic, since its lift would be D+1 or D+2 in the region. If there is no spare, the ordinary comparison applies directly (a below-N region with fewer than two bivalents is already impossible). Every modified ordinary body is smaller than the licensed first failure. The critical raw interval [l,2l+3] is real.

Fix such an interval separately for each turn. Take the actual shorter lifts, and in the hard-smoothing type also longer lifts via the spare triangle wherever the compressed edge is used. Call the resulting finite actual turn menu A, of lower and upper endpoints m and M, and effective excess E=M-2m. These choices are fixed once for all circuits, not optimized separately for inconsistent arithmetic sums.

* If a turn required no smoothing or nonhard smoothing, it has an effective menu of gap at most two and excess at least one, or an entire ordinary raw interval of excess three. The shorter lift of each raw price adds zero or one.
* In the hard type (the spare z and its two ordinary cubic triangle neighbors are removed and their external neighbors joined by one edge), every raw price q in [l,2l+3] either lifts unchanged (a path avoiding the new edge) or lifts to both q+2 and q+3 (a path using it). Both may occur. The offered menu has gaps at most three and E>=-1.
* A singleton has turn {0}, and a region which is the contact triangle has turn {1,2}, both of excess zero. Here no artificial length is attached to the singleton.

Every quotient triangle contains exactly one of the two opposite nonbare links. Its genuine interval has a seed width at least two from the crossing link, so all these turn menus are absorbed and its lower and upper prices are the sums of their actual extrema. Its crossing excess is at least -1. If any chosen turn had E>=1, the other two pay at least -1 each, producing total excess >=-2, which necessarily hits a dyadic at the actual physical lower length. Every turn belongs to one triangle. Thus **all nontrivial nontriangle directions have three hard-collar contacts and E in {-1,0} on every turn.** There can be at most one trivial region (singleton or contact triangle): a triangle containing two trivial regions would have turn excesses zero,zero,>=-1 and crossing excess >=-1, again giving a physical hit.

In a hard region the three port triangles are vertex-disjoint. A triangle of a spare of degree two has two ordinary cubic neighbors, neither another root. Two such triangles cannot share an edge (that would give a square), and cannot meet only at a cubic neighbor (four distinct incident edges would be required). Each triangle has two outgoing incidences, one at each neighbor of its port.

## 3. The worst hard menu has two full fringes

For a hard turn, with E<=0, the least offered physical price must be l+2. Indeed the upper price is >=2l+3; a least price at most l+1 would give excess >=1, already excluded. It follows that the raw prices l,l+1 use the compressed edge (no path avoiding it can have either price), giving the full lower fringe [l+2,l+4].

If E=-1, the offered upper price is 2l+3, so raw prices 2l+1,2l+2,2l+3 must have lifts avoiding the edge; otherwise the longer lift produces a price above 2l+3. They give the full upper fringe [2l+1,2l+3]. If E=0, the upper price is 2l+4. The last two raw prices must avoid, and the upper value 2l+4 requires a longer lift from raw price 2l+1. Its two lifts, plus the last two unchanged prices, give the full upper fringe [2l+2,2l+4].

Thus every hard menu in the avoiding case has both endpoint fringes of width two and gaps at most three. As in the fringe sum argument of Pass 372, the sum of any two such menus fills its entire extremal interval: use each full fringe of the smaller-width menu to fill its sum with the larger-width one, and the two intervals overlap. Additional hard, triangle or singleton turn menus are then absorbed.

In particular the unique all-bare quadrilateral also realizes a whole interval of sums of the same chosen extrema. It contains at least three hard turns (at most one region is trivial). All other circuits had a nonbare crossing interval as their seed already. Thus each of the seven simple quotient circuits now has one actual contiguous interval [L_C,U_C] of prices, with the same fixed extrema assigned throughout. There was no simultaneous use of two different turns at a region.

## 4. The seven power bands and the lower-gap witness

For each of the four triangles and three quadrilaterals take the preceding dyadic D_C and write L_C=D_C+r_C. In the avoiding case, for any interval of excess E_C=U_C-2L_C we have

    1<=r_C,  2r_C+E_C<=-1.

Every triangle uses a nonbare link and hence has excess >=-4 (one active and two bare crossings, and at most three turns of loss one). Thus r_C=1. The two quadrilaterals containing both opposite nonbare links also have excess >=-4, so r_C=1. The remaining wholly bare quadrilateral has excess >=-8, so its remainder is at most three.

Each crossing link appears twice among the four triangles and twice among the three quadrilaterals. At each vertex the three unordered pairs of incidences occur exactly once among the triangles and exactly once among the quadrilaterals. Therefore the sums of the L_C over triangles and quadrilaterals agree, **even though the turn menus depend on the pair**. It follows that

    sum_triangle D - sum_quadrilateral D = r_Q0 - 2.

Every D is even: the physical cycle lower prices are at least three, and in the present nontrivial case well above that. The right side is -1,0 or1, so the all-bare quadrilateral remainder is exactly two and

    sum_triangle D = sum_quadrilateral D.                   (1)

We next need a real lower-gap witness in each hard region. Choose its turn of smallest offered lower price m=l+2. As above, its raw lowest path uses the compressed spare-triangle edge. The longer lift is therefore an actual path of price m+1 **visiting the third contact**. Splitting at that contact gives genuine paths for the other two turns, with sum of prices m+1. Both prices are at least three: the two terminal collars of each pair are disjoint triangles, so a path cannot connect the two contacts in one or two edges. Thus m>=5. If m>=6, at least one split price p is at most floor((m+1)/2)<=m-3, which is at most that other turn's offered lower price minus three.

If m=5, both split prices are three. If either other offered lower price is >=6, choose that turn and again p<=its lower minus three. If all three offered lowers are five, the same argument at each hard turn supplies actual paths of length three between all three pairs of port contacts. Each such path uses an external edge between the corresponding two hard collars. Each collar's two cubic neighbors have just two external incidences in total, so the three pairwise links use different exit sites in every collar. Using those three edges and the one- or two-edge transits inside the three triangles gives a genuine interval [6,9], including eight. This is a direct dyadic contradiction. Otherwise we have proved that every hard region supplies one selected turn of lower price ell and an actual additional price p with

    3 <= p <= ell-3.                                        (2)

This uses full actual collar geometry; a statement about the formal hull alone could not supply it.

## 5. Matching triangles to quadrilaterals by domination

Each selected turn occurs in one triangle and one quadrilateral. Consider either circuit. The other turns and crossing links admit a real complete interval [L_0,U_0] independent of the selected turn. For an active circuit the crossing interval(s) absorb the other turn menus. For the all-bare circuit the other menus include at least two hard fringed menus (there are at least three hard regions in total), so they too sum to a complete interval before any remaining trivial menu or bare crossing cost is added.

Write ell,u for the selected turn's extrema, E_i=u-2ell, and L_C=D+r, U_C=2L_C+E_C. Then L_0=L_C-ell and U_0=U_C-u. By (2), p+L_0<=D because every r<=3. The independent physical interval p+[L_0,U_0] misses D only if p+U_0<=D-1. Rearranging gives

    D <= 2ell - p - 2r - 1 + (E_i - E_C).                   (3)

For an active circuit r=1 and E_i-E_C<=3: a triangle's crossing excess is at least -1 and two other turns at least -1 each; an active quadrilateral's crossing excess is nonnegative and its three other turns at least -1 each. Hence (3) gives D<=2ell-p<2ell. Also D>ell since the other crossing and turn prices contribute more than r. Thus D is the **unique** dyadic strictly between ell and 2ell.

For the wholly bare quadrilateral, r=2 from Section 4 and E_i-E_C<=7 (four bare crossings and at most three other turns of loss one). Inequality (3) now gives

    D <= 2ell - p + 2 <= 2ell-1.

Again D>ell, because at least the four crossing unit edges are counted in addition to the selected turn, and r=2. This is the same unique next dyadic strictly above the selected lower ell.

It follows that a selected turn equates the preceding power of its triangle and of its quadrilateral. No circuit can contain two selected turns: both lower prices exceed D/2 while the actual lower cycle price is only D+1 or D+2, with at least three additional crossing-edge units. Thus the selected turns give an injective matching of triangle powers to quadrilateral powers, with equality in each pair.

There are at least three hard regions, and one selected turn per hard region. Four selections are already impossible because there are just three quadrilaterals. For exactly three, all three quadrilaterals and three of the four triangles are uniquely matched, leaving one positive triangle power unmatched. This contradicts (1). This completes the claim in Section 1.

The argument is a turn-dependent analogue of the seven-interval comparison; it does **not** posit the triangle inequality on the chosen hull lower prices or apply a branch theorem to nonindependent turn options.

## 6. What transfers to an actual marked switch

In an actual clean trivalent excess-tree switch, one direction may contain the two old marker losses, so the complete four-region theorem must not be applied there with those stars silently restored. There is, however, a local consequence whenever the actual triangle through the central anchor v and the two complete directions is chosen. It has exactly one nonbare crossing slot, either g or h.

Assume there is no near-dyadic D+1 or D+2 in the two complete directions and neither supplies a nonhard/trivial turn that already closes the triangle. The argument of Sections 2–3 at those two turns alone forces crossing excess one and both effective turn excesses -1. Their genuine combined triangle interval has lower D+1 and upper 2D-1.

Hold the crossing slot and the other direction turn variable; their independent real interval is [L_0,U_0] of width W_0, at least the nonbare crossing width. For a chosen effective turn hull [ell,u] with u=2ell-1, we have ell+L_0=D+1 and u+U_0=2D-1. Thus the actual through menu of that direction cannot contain a price in either

    [ell-1-W_0, ell-1]  or  [u+1,u+1+W_0].                 (4)

Any such price would combine with the fixed real complement interval to contain D or 2D. The available hard turn hull may have internal holes, but its endpoints are both attainable. Since the true maximum of that three-contact turn is at least twice its true minimum by the one-spare/site-deficit theorem, it cannot have both true extrema at ell and u=2ell-1. Hence at least one of the exterior forbidden bands (4) gives a consecutive actual gap of size >=W_0+2; its lower endpoint is at most u.

By the [Pass 371 gap transfer](Pass-371.md), this supplies an ordinary smaller body's raw gap of size at least W_0 (or a near-dyadic in the original direction, excluded in the present case). Its lower price is at most u=2ell-1. Thus if w_g is the chosen crossing width and ell_1,ell_2 are the two chosen turn lower values, the smaller one satisfies an explicit alternative:

    a raw ordinary gap ratio >=(w_g+ell_large-1)/(2ell_small-1),
    or a genuine local dyadic or near-dyadic.

Here w_g denotes interval **width**, not the additive excess of the accounting tree. This is an actual-price isolation obligation in the marked switch, unlike an estimate that connects the fake tree coordinates directly. If every relevant smaller ordinary comparison has relative gaps <=R, it yields w_g+ell_large-1 <= R(2ell_small-1). It does not assume that the original bounded-gap hypothesis on its own derivation applies to the modified ordinary body.

The complete K4 exclusion is a new local theorem, but it does not remove the incomplete direction at the actual root. The isolation/distance alternative is applicable on its genuine complete pair. Connecting near-dyadic cycles (rather than overlooking them) and handling the additional marker deficits remain necessary.

## 7. Independent controls

The [standalone control](Pass373Control.js) exhausts 265,356 hard-lift interval assignments in small numerical windows, including 3,276 worst-excess cases and 9,828 fringe checks. It tests 34,515 applicable phase-dominance instances. An independent K4 turn map gives 24 three-turn incidence selections with distinct triangles and quadrilaterals, and zero four-turn selections; of 2,004 sampled equal-sum power vectors (exhaustive over the five stated powers), none realizes a three-pair equality matching. A literal eight-cycle in three mutually adjacent hard triangular collars is also checked. A separating synthetic price vector with active cycle lowers 65 and wholly bare square lower 130 shows the seven avoiding interval phases alone are consistent; the actual lower-split turn condition is the essential extra obstruction.

See [receipt](Pass373Control.json). No unrestricted graph enumeration or new Lean claim. Mabel 7a929b0, Eastern 55ced8d and Clarence 83e9975 are unchanged at the start of this pass. The earlier conditional finite-region work remains unverified. The local complete hard-collar configuration is now excluded unless a near-dyadic already occurs, but the unrestricted graph ceiling is open.

**Unrestricted vertex ceiling open.**
