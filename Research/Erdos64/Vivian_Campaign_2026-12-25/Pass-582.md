# Pass 582 — common-source width, dense narrow clusters, and rigid-receiver localization

30 December 2026 UTC. Extends the approximate exterior argument of [Pass 578](Pass-578.md) and the physical good-slot bank of [Pass 576](Pass-576.md). A new common-source inequality in one actual 2-connected block is substantially sharper than the earlier three-pair triangle obstruction: two narrow pairs sharing a source force their two other ends to be physically close, without restricting the menu between those ends. This yields dense-cluster and signed-interval consequences. We also localize the whole exterior of a bank in one rigid opening after deleting its common receiver: one narrow pair forces *every surviving slot* and every cycle of that opening to have small true price variation. The latter transfer includes the actual marker return, not a fictitious edge. No global finite ceiling yet.

## 1. A common-source width theorem in an actual block

Let B be any finite simple 2-connected physical graph. For distinct sites u,v let d_uv,p_uv denote its minimum and maximum actual simple u,v path length and w_uv=p_uv-d_uv. Then for every three distinct x,y,z,
~~~
                     d_yz <= w_xy+w_xz.                 (1)
~~~
Unlike [Pass 578 §1](Pass-578.md#1-the-three-projection-width-theorem), no upper bound at all is required on the third spread w_yz. There is no degree, square-exclusion or order assumption.

Proof. Write w_1=w_xy,w_2=w_xz, and choose any actual cycle C through x,y, of length c. Parameterize its circular coordinate from x in either direction. Because the two x-y arcs differ by at most w_1, y is within w_1/2 of the antipodal coordinate c/2. Also
~~~
                       p_xy <= c/2+w_1                  (2)
~~~
since d_xy<=the shorter x-y arc<=c/2.

If z lies on C, its two x-z arcs differ by at most w_2, so z is within w_2/2 of the antipodal coordinate. The arc between y and z avoiding x has length at most (w_1+w_2)/2, proving (1).

Otherwise use vertex Menger from z to C for two internally disjoint physical approaches, with distinct first-hit contacts u,v on C and lengths A,B. If a contact is not x, following its approach and either C arc to x gives two actual z-x paths. Consequently that contact is within w_2/2 of the antipodal coordinate. Every such contact lies at distance along C-x at most
~~~
                            K=(w_1+w_2)/2
~~~
from y.

First suppose neither contact is x. We can order u,v so as to make a simple x-y path consisting of an x-to-u arc, the actual connector u-z-v, and a v-to-y arc. If they are on the same open x-y arc take their order from x to y; if on different arcs use the appropriate initial and final portions on separate arcs. If a contact equals y put it at the end. The initial arc has length at least c/2-w_2/2, because its end is near the antipodal coordinate. By (2),
~~~
                 A+B <= w_1+w_2/2.
~~~
Join the shorter approach from z to its first contact to the arc from that contact to y avoiding x. This proves d_yz<=min(A,B)+K<=w_1+3w_2/4<=w_1+w_2.

Second suppose u=x, v≠x. The path from z directly to x has length A; the path via v followed by the longer v-x arc has length at least B+c/2. Since both are actual z-x paths, A>=B+c/2-w_2. Let delta be the arc length from v to y avoiding x (or zero if v=y), so delta<=K. The real path x-z-v-y has length A+B+delta. Inequality (2) gives
~~~
                  2B+delta <= w_1+w_2.
~~~
Thus d_yz<=B+delta<=(w_1+w_2+delta)/2<=w_1+w_2. This completes the proof, including trivial coincidences of a contact with y. No numeric distance was substituted for a path whose existence required a fan.

In particular no vertex of a 2-connected block can have two different other sites with exact simple-pair menus to it. More quantitatively, the set of neighbors of any x in the relation w_xy<=W has actual metric diameter at most 2W, even if their mutual menus contain arbitrarily long paths. For a bank with all pair minima greater than 2W, this narrow relation is a matching. This replaces the earlier Mantel half-density estimate by a matching bound in the separated regime.

## 2. Dense narrow power relations collapse into two physical clusters

In one actual block B take a set A of k marked sites, and fix H,W with H>3W, W>=0. Put an edge in a simple graph T on A if that actual pair has spread at most W and its full menu contains a power P>=H. The power is unique in that large range; the actual minimum differs from P by at most W. Label each edge by that power.

If xy,xz are two incident edges, (1) gives d_yz<=2W, hence |d_xy-d_xz|<=2W by the metric triangle inequality. The two power witnesses differ by at most 3W (each power exceeds its own minimum by a number in [0,W]). Distinct powers at least H differ by at least H; therefore the edge labels coincide. Every connected component of T has a single power P. Each two-step walk collapses to a physical metric distance at most 2W between its ends, even if the exact same endpoint recurs. Along an even walk of length 2r the endpoint distance is at most 2rW.

On any odd cycle of T of length 2r+1, the endpoints of one edge are also joined by the complementary even walk. Their minimum distance is at least P-W from the edge, hence
~~~
                         P <= (2r+1)W.                   (3)
~~~
If W=0, all components are isolated vertices or edges by (1). Otherwise the odd girth of each nontrivial component is at least P/W. These are constraints on actual endpoint distance and a *relation graph*, not a claim that an odd relation walk is a real cycle in B.

Suppose now T has at least eta k^2 edges for fixed eta>0. Repeatedly discard vertices of degree below eta k. A nonempty subgraph remains with minimum degree at least eta k (otherwise the discarded edge count would be strictly less than eta k^2). Each connected component has diameter less than 3/eta: on a shortest walk choose the vertices spaced by three steps; their closed neighborhoods are disjoint, each of size at least eta k+1. If H>(6/eta+1)W, a breadth-first coloring of any such component cannot have an edge within a BFS parity class, since its two root paths plus that edge would give an odd closed walk of length at most twice the component diameter plus one, containing a shorter odd cycle contrary to (3). Each component is bipartite. Both color classes have at least eta k vertices by the minimum-degree condition, and within each class the physical metric diameter is at most 3W/eta, by the even shortest walk collapse.

Thus *dense* widely scaled narrow pair evidence on one actual block is not an arbitrary tangle. It contains two large close groups with the same pair power across the selected relation, and physical distance at least P-W on those cross edges. If each pair in the old good bank also admits a power >=H (an additional large-power premise), the pairs within either color class must have
~~~
                 w_uv >= H - 3W/eta.                    (4)
~~~
If that premise is absent, they are either short-power or large-spread pairs. Nothing in (4) asserts a simultaneously private exterior path bank.

## 3. Signed intervals on actual original slots at a common receiver

Return to the setting of Pass 576 in the true minimum. Let A_i be the actual menus of the selected disjoint private slots to the common y, with unshared bases x_i. For an original slot write
~~~
                 e_i=max_{[l,h] subset A_i} (h-2l).
~~~
These are attained consecutive integer intervals, possibly singletons, and not merely extremal differences. The fixed graph J is obtained by deleting the selected slot interiors and edges and y. For bases lying in an actual block B of J, every physical shortest path in B avoids the slot interiors and y. Appending the original two slots to such a path of length d_ij gives real simple cycles in a consecutive interval of excess e_i+e_j-d_ij. A nonnegative excess yields a power (the actual simple cycle interval starts at least three). Therefore
~~~
                         e_i+e_j < d_ij.                (5)
~~~
This is the familiar actual pair signed test, now combined with (1).

For a narrow power star xy,xz, equation (1) and (5) at the other pair imply
~~~
                               e_y+e_z<2W.               (6)
~~~
Thus a narrow relation vertex can have **at most one neighbor of excess >=W**, regardless of the spacing of bases or the third pair menu. In the whole relation graph at most k edges meet the set of slots of excess >=W: count directed incidences ending at such a slot. A dense relation of at least eta k^2 edges therefore retains at least eta k^2-k edges on slots of excess <W. If these slots have large true maxima p_i>=cH with W=o(H), this is a large bank of genuine weak relative excess slots, directly meeting the weak-price premise for [Mabel's private rigid descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/private_rigid.md) when its actual ordinary geometry and order license hold. In particular for large k it requires linearly many weak *actual* slots (at least the square root of twice the number of such edges). No uniform lower bound on the fractions from her asymptotic test is needed for this counting step.

There is a separate stronger negative-charge consequence. If one neighbor y' of x has excess >=2W+T_0, then every other neighbor z of x has e_z<-T_0 by (6). If x has high narrow degree, one high positive interval charges many actual distinct negative slots. The strong negative descent criterion of that theorem can be applied only after its separate quantitative W-vs-price guard is checked. This does not assume all large-price slots exhibit a positive interval.

In particular the previously identified narrow pair metric branch cannot coexist with a dense narrow relation and uniformly strong intervals on the actual original arms. It must spend the weakness, or the wide-pair branch cannot be avoided.

## 4. Localize a same-receiver bank in a true rigid opening

Here is a physical special case that resolves part of the exterior localization gap in Pass 576.

Let P be an actual private two-contact raw body embedded in H_N, with real ports a,b. Require every exterior incidence of its open interior to stay in P, as in the [ordinary rigid-body decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/general_pole_geometry.md#physical-bodies-and-decomposition). Its skeleton R including the incoming marker ab is a simple 3-connected graph. Every other edge is a genuine full private slot through which each interior vertex lies on a simple terminal path. Let y be a skeleton site, and select a bank of its incident slots to distinct skeleton bases, using the actual degree guards of Pass 576 when invoking the good-base power test. We derive the localization independently of those guards.

Delete the selected open slot interiors and edges and delete y in the actual H_N, as usual. In particular the nonselected slots formerly incident y each now attach at only their surviving other base and cannot provide a simple path between two distinct surviving bases. If y is a marker port, the marker disappears together with y. If y differs from both marker ports, retain an actual exterior a-b path outside P. Such a path exists because P is a proper physical two-contact body in the 2-connected H_N: any component outside P touching one port must touch both or there would be a cutvertex. It avoids y and every selected internal slot. The same transfer works more generally if the actual enclosure supplies this outside path explicitly. All exterior marker price choices below are actual paths between a,b outside the interior of P, not an assumed unit edge.

The remaining skeleton R-y (with the marker represented by that actual exterior path if present) is 2-connected. Expanding every surviving edge into its true through slot preserves 2-connectivity. To check this, deleting a skeleton site leaves the other skeleton sites connected; every surviving vertex in a slot incident to the deleted site can still reach the surviving other contact, by a through path. Deleting an open vertex in a slot leaves its two skeleton contacts connected via other slots since the corresponding edge is not a bridge; each surviving vertex of the broken slot can reach at least one contact by a subpath of a through route. Thus the whole expanded deletion skeleton lies in a single actual 2-connected block B of J. All the selected marked bases are in B. A simple path between any two of them in J cannot leave that block and return, by the block-incidence tree. The common-source inequality and narrow relation consequences above therefore apply in the one actual block, even when some pair paths use the real outside marker return.

This argument requires the actual enclosing raw-body interface or an audited marker path; it does not put arbitrary deeply stopped types with different logical atoms in one block. No smaller-body two-defect comparison is incorrectly licensed: the good-bank tests still use the original H_N or their separate physical degree license.

## 5. One narrow pair forces narrow variation on the whole surviving skeleton

Continue in §4, and assume any one pair of distinct surviving skeleton sites x,z has an actual simple x,z menu spread W in J. There need be no power in this particular menu for the following statements.

Every edge of the simple 2-connected skeleton R-y belongs to a simple x,z path: use two disjoint approaches from the endpoints {x,z} to its two ends, permitting trivial approaches, and join across it. Thus for every surviving real slot e, all its true path options can be inserted in one fixed actual x,z path, with other slots fixed. In particular its entire price spread w_e satisfies
~~~
                              w_e <= W.                  (7)
~~~
The same applies to the exterior marker menu if the marker survives and every such option stays outside P. So an ordinary exterior marker with spread >W rules out *every* such narrow pair. One cannot discard the marker to fake a narrow pair.

For any simple skeletal x,z route, independent physical choices on its actual slots give
~~~
                         sum_route w_e <= W.             (8)
~~~
For any simple skeletal cycle C, use two disjoint actual skeletal approaches from the pair x,z to distinct contacts on C (possibly trivial), then its arc having at least half of the nonnegative total slot spread. This yields a simple skeletal pair route, with independent genuine physical choices, so
~~~
                           sum_C w_e <= 2W.              (9)
~~~
The argument is not a claim about vertex-disjoint pair witnesses from different pairs; it uses one pair and one cycle at a time. The marker, if present, counts by its true width.

Finally ordinary physical slots satisfy the elementary near-unit bound
~~~
                            p_e <= 2w_e+1.               (10)
~~~
Indeed unpack a nonbare slot as an actual unit count u<=k+1 and k raw body menus L_j with maxima p_j and spreads w_j. The [ordinary charged-margin law](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/general_pole_geometry.md#physical-bodies-and-decomposition), equation (2), gives w_j>=(p_j+1)/2 (only its half-diameter consequence is used here). The true slot sum gives w_e=sum w_j and p_e=u+sum p_j<=1+sum(p_j+1)<=1+2w_e. Bare unit edges satisfy equality. This step uses the written ordinary margin result with its stated dependencies; (7)–(9) themselves are purely path geometry. No price bound is claimed for an arbitrary outside marker not known to be an ordinary slot.

Consequently every actual non-y slot of that rigid opening has true maximum <=2W+1, and every actual simple logical circuit avoiding the deleted receiver and outside marker satisfies
~~~
                  sum_C p_e <= |C|+4W.                  (11)
~~~
Similarly each x,z skeletal route avoiding the marker has total maximum <=its logical edge count+2W. Every nonbare ordinary slot contributes at least one integer unit of spread, hence a real such cycle has at most 2W nonbare slots. For W bounded, the entire surviving non-y slot palette is finite independently of the maximum logical degree; use the physical bounded-price order theorem of [Pass 581](Pass-581.md) or the prior ordinary type bound. For W=o(M), every long survivor circuit of logical length comparable to M is nearly unit-priced, losing only o(M) in total extra true maximum. This constrains the high-degree case by isolating expensive slots at **the actual receiver** whenever a narrow pair exists. It does not yet exclude that remaining hub.

## 6. Independent controls and remaining task

[check_pass_582.js](check_pass_582.js) and [receipt](check_pass_582.txt) contain independent finite synthetic tests. In 650 simple 2-connected graphs all 67,932 common-source triples obey (1), including 2,536 with a zero width in one of the two source pairs. Thirty-one long cycle families with powers near their antipodes exercise 5,270 actual narrow stars and 80 odd-cycle instances of (3). A further 195 abstract dense-cluster controls test the metric diameter arithmetic. In 140 expanded receiver-deleted wheel skeletons (including actual marker expansions when retained), all expansions pass the one-deletion connectivity test; 1,195 enumerated actual pair menus match the logical independent substitutions, 16,480 real slot-width checks (1,462 marker checks) and 14,588 cycle-width checks agree. In 154 eligible synthetic signed matrices, all 880 strong-neighbor degree checks pass. These controls do not assert dyadic avoidance of the synthetic hosts or certify a particular minimum. They complement rather than replace the physical proof.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. The next decisive step is to use the nearly bare surviving skeleton of (11), with the actual receiver carrying all large-price slots, in the maximizing-rim and marked-region comparisons, or invoke the sign/weak-descent consequences on a dense narrow bank. If pair menus are instead broad, the earlier good/variation route remains. No unrestricted vertex ceiling, full proof, verified counterexample or new Lean closure.
