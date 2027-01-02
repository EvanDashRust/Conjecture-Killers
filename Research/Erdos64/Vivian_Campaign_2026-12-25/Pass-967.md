# Pass 967 — Leviathan: a complete-star or disjoint-pair dichotomy for expensive returns

Pass966's linear pendant spread bound used the *maximum* excess of prices involving a leaf x. But an actual private two-contact arm at x can use a proper continuation to **every other contact**, not just one attaining its old minimum. Consequently the entire private-arm spread is bounded by the **minimum** pairwise maximum excess incident with x. This rules out a large class of concentrated, single-expensive-pair numerical escapes in the true physical owner. The proof uses the genuine connected remainder of the owner and the earlier finite site-deficit theorem, not a minimum claimed for a proper test.

## 1. The full private-arm menu is available at every incident pair

Use the genuine original two-pole owner and access tree of Pass966. Let M be the actual contact set, |M|>=3, m its first adjusted price, D=m-a, H_xy=tau_xy+P_xy-m its true pairwise maximum adjusted excess. For x in M put

    H0_x = max H_yz over distinct y,z!=x,
    Hmin_x = min H_xy over y!=x.

Let h_x be its restricted tree pendant length or the lower full-tree pendant bound. Suppose h_x>1+H0_x/2, giving the private-arm decomposition of Euclid PrivateLeaf. Take any actual arm U at x with sole other ordinary joint v, as in Pass963, and real proper x,v minimum and maximum d_U,P_U.

For **every** actual other contact y!=x there is a simple v,y continuation through the ordinary region Z-U, with no label internally. Indeed U attaches internally to the rest of the connected ordinary Z only at v; deleting that pendant ordinary component leaves Z-U connected. No other contact y has a neighbor inside U (its full contact list is precisely x,v), so choose an actual ordinary route from v to one of y's outside-U neighbors, and then the real y incidence. This route can be fixed independently for each y. It lies in the return core K: if it left K through another component attached at one joint, it would have to revisit that joint or hit an old label before its final label y. Even the connected-complement argument alone is sufficient.

Now every actual U price q concatenates with this **same** real continuation and with actual disjoint old opposite-pole approaches for x,y. Let the total continuation and access cost be f_y. The resulting adjusted old price q+f_y is realized by a genuine simple old terminal path. In particular

    d_U+f_y >= m,      P_U+f_y <= m+H_xy,
    P_U-d_U <= H_xy                   for every y!=x.

So we have the improved single-arm bound

    P_U-d_U <= Hmin_x.                                         (1)

No simultaneous choices of continuations for different y are needed, and the continua are not used together on one old path. This strengthening applies also when the joint v is not near other contacts in the original physical graph; only its actual connectivity outside U matters. When multiple arms at x exist, the same bound applies to **each** arm separately.

## 2. Linear min-excess inequality

Use Astra's strict finite site-deficit comparison as in Pass966. The private arm has at most three actual deficit units (two possible terminal degree-one deficits and the original possible bivalent in the ordinary interior). Its proper maximum satisfies P_U>=2d_U-3. The private leaf condition gives d_U>=h_x-H0_x/2, so (1) yields Hmin_x>=h_x-H0_x/2-3. When the private-leaf condition fails, H0_x>=2h_x-2 already. In both cases

    2 Hmin_x + H0_x >= 2h_x - 6.                              (2)

In particular for the original bank gap with D=m-a, and for an ordinary private lock with actual age mu(x), respectively,

    2 Hmin_x + H0_x >= D-6,
    2 Hmin_x + H0_x >= m-mu(x)-6.

The exact degree scope and finite computer-assisted dependency are those of Pass966, not an unbounded-detour analytic theorem. If the owner has no original defect, the constant 6 may be replaced by 4 using the finite site-deficit bound with at most two units; in the pruned ordinary donor case Pass964 gives the stronger actual arm spread >=d_U+1 when its inward degrees and price meet the pruning guard.

This is strictly stronger than the previous maximum-incident-spread test. A single expensive pair incident to x can no longer fund the private arm width when **any other pair incident to x is genuinely inexpensive**. In a multiple-arm private leaf the same finite lower width holds for all the actual arm menus via every other contact separately.

## 3. Complete star, disjoint expensive pairs, or triangle

Let H=max H_xy. For D>6 choose any fixed or adaptive real threshold theta satisfying

    0<theta<=(D-6)/3.

Build a simple graph J on the actual contacts M, joining a pair when its maximum adjusted excess H_xy is at least theta. This graph is nonempty: otherwise (2) with every spread <theta is impossible. If every expensive edge is incident to one contact x, then H0_x<theta. If additionally some y!=x has no expensive x,y edge, Hmin_x<theta as well, contradicting (2). Thus any expensive-edge star is **complete**: its center has expensive pairs to every other actual contact. A partial star, including a lone high pair when |M|>=3, is impossible at this threshold.

Consequently at every such threshold one has a genuine exhaustive trichotomy:

* Two expensive edges use four distinct true contact endpoints.
* Every expensive edge belongs to a complete star about one true contact x, and all other pairs have excess <theta.
* The expensive graph is a triangle on three actual contacts, with any additional contacts isolated.

The combinatorial fact is elementary: if all edges of a nonempty family pairwise intersect, take two different intersecting edges xy,xz. An edge not containing x must be yz. If it occurs, no additional edge beyond these three meets all of them; otherwise the graph is a star. The single-edge case is also a star. The tree's private-leaf and all-incident pair constraints force its completeness in the physical setting.

In the complete-star case H0_x<theta<= (D-6)/3 and h_x>=D/2, so h_x>1+H0_x/2. Every actual neighbor of x inside the owner therefore lies in one of the actual private two-contact arms of Pass963. Its minimum is at least h_x-H0_x/2, and **every** such arm has spread at most Hmin_x by (1), not merely the largest star-edge excess. If there are multiple arms, true minimality supplies their distinct private core joints and q-free interiors as established there. The actual donor substitution test of Pass964 applies to them under its own guards. Thus this branch has been physically decomposed; the other two alternatives contain costly pairs with more varied terminal support.

For the disjoint-pair branch the two long attaining proper passages need not be disjoint in the owner just because their contact endpoints differ. The triangle branch likewise does not assert simultaneous use of the three costly passages. The numerical trichotomy is a filter on actual maxima, and any further incompatible-cycle argument must use real interiors (for instance a genuine separated access-tree tube test), not merely this graph of pairs.

## 4. Scope and validation

This eliminates the specific widespread one-exceptional-pair and incomplete concentrated-star escape at a genuine growing access deficit. It does not assert that the remaining complete star can be made inexpensive; every incident pair must itself be high, and that high spread can still be fragmented. No signed asymptotics have been added. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass967.js), [receipt](check_pass967.txt) enumerate real private-arm fixtures with actual continuations to each other contact, verify the entire arm menu can use all those continuations, and test the exhaustive pair-graph alternatives on every nonempty graph of six named vertices. The examples do not verify a true-minimum condition or the cited finite detour theorem.
