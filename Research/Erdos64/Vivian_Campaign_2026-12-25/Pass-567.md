# Pass 567 — short exit pairs, spacer packing, and concentration inside the true slots

30 December 2026 UTC. General-ceiling occupied-side branch. Incorporates the independent background tree-pairing refinement of Pass 566 and adds two physical spacer/interval charges and a raw-constituent localization. No unconditional ceiling or Lean closure.

## 1. Current source and scope

[Mabel's prefix-scale isolation](https://github.com/EvanDashRust/Conjecture-Killers/blob/31cdc6d57b49e2dc27df3b5e84aede81b735a56f/Research/Erdos64/work/astra63/prefix_scale_isolation.md) now uses the score f_i of the designated old arm **before its final edge**, not its whole score, in the relative-core cut. If f_i diverges, either there are genuine simultaneous rim forks with third contacts at score distance at least sqrt(f_i)/40 from their corresponding starts, or almost every side in a linear subfamily is isolated as in the preceding result. There is a segment of the old bare path of at least 3 f_i/(4(b+1)) vertices inside each such E_i. The source's separate block mark theorem forces two exclusive y contacts per nonbridge block. A bounded prefix remains another outcome. This is a refinement in the unrestricted ceiling setting, not the narrow ratio matching.

Use the isolated case with E=E_i connected and entirely bare, its actual occupied receiver y, and the notation of [Pass 566](Pass-566.md). There are h distinct bases of nonbare y-slots in E and n=|E|; after its density charge n<2Ch for the absolute unevaluated C from embedded_loss, with h diverging. The slots have private interiors, separate actual base vertices, and the same actual terminal y. All their whole physical menus may be used. There are no arbitrary paths through other slots in the bare connectors below. Work in the qualified opening strictly below the one-defect minimum N, with the ordinary smaller-body and order licenses. The conclusions concern each actual side, not a fictitious union of multiple visits to y.

## 2. Pairing the bases without assuming they lie on the old long path

The independent background audit gives the following elementary extraction. Take any real bare spanning tree of E and mark the h bases. Root the tree arbitrarily. Bottom up at each vertex receive at most one unpaired marked endpoint from each child subtree and include a zero-length stub if the vertex itself is marked. Pair these stubs in any order at this vertex and send at most one further unpaired stub to the parent. The resulting floor(h/2) paired paths have distinct endpoints and disjoint **edges**, with at most one leftover mark in the entire tree. Their sum of lengths is at most n-1. Marks can also occur internally on another connector; we have not asserted vertex disjointness.

Put D=ceil(16C). Fewer than h/8 paired paths have length greater than D, because their sum is less than 2Ch. Retain at least 3h/8-1 pairs of distinct actual y-slot bases connected by bare paths of length at most D. At both ends retain the entire original physical slot. Each pair is thus an actual simple cycle menu through y, with its two slot choices independent and bounded connector charge. No use of two competing options on the same slot is necessary.

For any integer fan threshold f>=2, if at least f retained paths meet at a real tree vertex v, two such paths intersect only at v (sharing two vertices in a tree would share an edge). Split each at v and retain its two endpoint slots. These are 2f simple actual v-y paths private except exactly v,y, each with a bare prefix of length at most D. A zero prefix if v is a marked endpoint is allowed.

Otherwise order connectors by increasing depth of their closest vertex to the tree root. Every earlier connector intersecting a given connector contains the latter's closest vertex: the two closest vertices lie on the root-to-intersection path in depth order. Each connector therefore intersects fewer than f-1 earlier ones, and greedy coloring needs at most f-1 colors. The largest color gives Omega(h/f) vertex-private connectors, their full paired cycle menus private apart from the common y. Choosing f of order sqrt(h) gives either Omega(sqrt(h)) such cycle menus or that many real short-prefix branches at one common junction. At bounded physical tree degree, any f larger than that degree suppresses the high-load outcome, giving a linear collection. The paired-tree choice treats the nonbare marks even if none were on the old prefinal path.

The same proof pairs a selected class of at least epsilon*n marked bases with connector bound ceil(8/epsilon), retaining at least 3/8 of that class minus one. Across different isolated sides the full pair supports are private except their respective y labels and possible repetitions of those labels. A family of cycles through a common y does not lift as one simple cycle through repeated visits to y.

## 3. A true spacer bill on every connector, not merely the short selected pairs

For any nonbare y-slot i write its genuine ordinary decomposition as k_i>=1 raw bodies, with altogether u_i unit leads or joins (including its outer interfaces), and let P_i denote the sum of the raw terminal menus. In [ordinary physical geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/31cdc6d57b49e2dc27df3b5e84aede81b735a56f/Research/Erdos64/work/astra63/general_pole_geometry.md#physical-bodies-and-decomposition) its menu is A_i=P_i+u_i and u_i<=k_i+1. Define the **identification saving**
```
                       s_i=k_i+1-u_i>=0 .
```
This counts the interfaces that are identifications instead of one unit edge, including outer interfaces. It is not a measured price reduction between arbitrary paths when other choices are changed.

For any two distinct bases i,j in E and any simple bare connector of length q between them, the two whole slots and that connector form a true cycle menu. Set k=k_i+k_j>=2 and t=u_i+u_j+q. If the raw body orders are n_1,...,n_k, the size of this cycle support (including all the bodies, not just one selected traversal of each) is exactly
```
                         sum n_l - k + t.                   (1)
```
Indeed a slot with k_i constituents and u_i units has order sum n_l-(k_i-1)+u_i. The two slots meet at y and the bare connector adds q-1 sites. The support lies strictly below N.

Suppose t<=k+1. Take fresh disjoint copies of these actual raw bodies and arrange them cyclically with t unit connector edges in total: identify interfaces for zero, connect by single edges for one, and when t=k+1 put length two on just one interface. Since q>=1, t>=1. Even for k=2 there cannot be two shared direct port edges (at least one interface is a genuine edge connector); for k>=3 the joints are all distinct and each pair of pieces shares at most one site. Thus the comparison is simple. All old terminal degrees have become at least three, and there is at most one new bivalent spacer. Its order is exactly (1), since the number of connector vertices/identifications is t-k. This proves the required strict order license, rather than assuming sum of unmerged orders is below N.

The forced dyadic cannot lie in a constituent. Every mixed cycle in this ring goes all the way around, with exactly one real terminal transit in each body and all connector prices. Hence its length lies in the original two-slot cycle menu, a contradiction. This is the cyclic spacer comparison of [folded_spacers](https://github.com/EvanDashRust/Conjecture-Killers/blob/31cdc6d57b49e2dc27df3b5e84aede81b735a56f/Research/Erdos64/work/astra63/folded_spacers.md#four-exact-offsets), using the exact order rather than an unnecessary upper bound on unmerged body orders. It proves
```
             t>=k+2,      hence       s_i+s_j<=q.           (2)
```
No relative maximum, unit-price donor or raw width assumption is required.

A tight case supplies a further price witness. If s_i+s_j=q, then t=k+2. In the comparison put length two on the interface at each boundary of the group of k_i bodies; put length one on every other interface. Join the two new spacer midpoints by an edge. All degrees are at least three and order still equals (1). A forced dyadic avoiding the new chord would be in the old cycle menu; one using it traverses exactly one body group between midpoints. The resulting prices belong to
```
                      A_i+s_i+1   or   A_j+s_j+1.         (3)
```
Indeed a group of k_i bodies has k_i-1 unit joins, one edge at each boundary and the new chord, total k_i+2. Thus one of the two genuine slot menus in a tight pair offers a price Q-s_i-1 (or Q-s_j-1) for a power Q. These are actual slot-price offers, not an assertion of a physical chord in the original side. On a short connector q<=D, the shifts are at most D+1. This generalizes the next-offset case of folded_spacers to any number of constituent bodies.

These estimates can be summed over the **entire** side without first producing private connector pairs. Fix a bare spanning tree of E. By (2) every two marked bases have tree distance at least s_i+s_j. If h>=2, for each base choose a path toward any other mark and take its first s_i edges, possible by (2). Such chosen segments cannot share an edge: a point in its interior would belong to both open-radius balls, at tree distances strictly less than s_i and s_j, contradicting the separation. Segment endpoints may coincide. Therefore
```
                        sum_i s_i <= n-1 < 2Ch.            (4)
```
For example at least half the slots have s_i<=4C. In a 2f-branch fan from §2 with prefix lengths d_i<=D, inequality (2) separately gives s_i+s_j<=d_i+d_j for any different branches. At most one branch can have s_i>d_i. These are real interface counts, not a bound on how many raw constituents a slot can contain. Two-lead single-body slots (s_i=0) remain an important escape, consistent with the arithmetic obstruction in [no_raw_fan](https://github.com/EvanDashRust/Conjecture-Killers/blob/31cdc6d57b49e2dc27df3b5e84aede81b735a56f/Research/Erdos64/work/astra63/no_raw_fan.md).

## 4. A second geometric budget: interval surplus in the actual slot menus

For each slot i let e_i be its largest interval surplus h'-2l' over all intervals [l',h'] of **actual consecutive prices** in A_i. Retain positive e_i for this test. For a pair i,j with bare connector q the sum of two attaining intervals shifted by q is an actual consecutive integer interval of surplus e_i+e_j-q. If nonnegative, that interval contains a dyadic (cycle lower endpoint at least three). Thus
```
                     e_i+e_j < q                          (5)
```
for each pair of slots with positive surplus. Whenever there are at least two positive sites, the same tree-segment argument as §3 gives sum of their e_i at most n-1. If there is just one positive site, do not use this sum bound. In all cases the number of slots with e_i>=T is at most
```
                       1 + (n-1)/T.                       (6)
```
This does not require the witness cycles to coexist or y to be usable repeatedly. One tests each actual pair as its own simple cycle. Equations (4) and (6) are separate budgets; a mixed s_i+e_j estimate is not asserted.

## 5. Large surviving slot prices are concentrated in a tight finite list of raw bodies

The interval budget permits a further no-rate conclusion about the actual physical decomposition. Use the ordinary inputs in [cardinality prices §§1–2](https://github.com/EvanDashRust/Conjecture-Killers/blob/31cdc6d57b49e2dc27df3b5e84aede81b735a56f/Research/Erdos64/work/astra63/cardinality_prices.md): fixed beta,gamma>0 so each raw body menu B_l of maximum p_l and minimum a_l has a consecutive pair,
```
                 |B_l|-1 >= beta p_l,
                 p_l-2a_l >= 2+gamma p_l.
```
Also use [vanishing gaps](https://github.com/EvanDashRust/Conjecture-Killers/blob/31cdc6d57b49e2dc27df3b5e84aede81b735a56f/Research/Erdos64/work/astra63/vanishing_gaps.md) with its two actual bivalent roots. For any tolerance eta>0, the largest gap of a raw menu is at most eta p_l+3K_eta. These are uniform physical comparison statements; no assumed raw interval is needed.

For one slot put P=sum_l p_l, p=P+u its maximum. The charged margin gives
```
 p-2 min(A_i) >= 2k+gamma P-u >= gamma P,
 p <= 2P+1.
```
(The second inequality uses p_l>=1.) Fix any epsilon>0. Choose an integer K large in terms of epsilon,beta,gamma. Suppose the raw constituents **other than the K largest** have total maxima P_tail>=epsilon P. Each of these remaining constituent maxima is at most P/(K+1). Their normalized menus all have gcd one. Their summed width is at least P_tail/2 and at most P_tail; their summed cardinality mass is at least beta P_tail. The [uneven sumset theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/31cdc6d57b49e2dc27df3b5e84aede81b735a56f/Research/Erdos64/work/astra63/uneven_sumsets.md) therefore gives an interval in their actual independent sum with endpoint loss at most
```
                          12P/(beta(K+1)) + 1              (7)
```
from each extreme. Take K sufficiently large that 12/(beta(K+1))<=min(epsilon/16,gamma/12) (and the theorem's nonempty-interval condition holds). At large P the resulting width is at least epsilon P/4.

For every omitted (largest) body the largest internal gap is at most eta P+3K_eta, which is below epsilon P/4 uniformly for sufficiently large P, taking eta fixed smaller than epsilon/8. Adding its full menu to the constructed interval therefore fills every integer between the new extremes: consecutive translates overlap or abut. Do this for **all** largest constituents, then add the true u units. No price or endpoint was chosen in a different physical realization. The slot now has a consecutive interval with endpoint losses still bounded by (7). Its surplus is at least gamma P-3(12P/(beta(K+1))+1), hence at least gamma P/2 for sufficiently large P. In particular
```
                            e_i >= gamma p/8.              (8)
```
Thus if a large slot does **not** have such an interval surplus, for every fixed epsilon its largest K(epsilon,beta,gamma) raw maxima must carry more than (1-epsilon) of its total raw price. This tightness of the finite heavy list does not require a power rate for the normalized gaps.

Combining with (6), for any sufficiently large price threshold P0, each actual dense side has at most
```
                       1 + 8(n-1)/(gamma P0)
```
slots of maximum at least P0 failing the K-constituent concentration test. Since h>n/(2C), this is a fraction at most 1/h+16C/(gamma P0) of all marked nonbare bases. In particular on growing sides and growing P0, a positive fraction of genuinely high slots cannot all be diffuse sums of ever more relatively small raw terms. Their physical price is concentrated in a bounded number of genuine raw bodies (with bound depending on the tolerance). This is useful for descent: one can target the actual dominant body or small list, rather than the possibly long serial word. It does not bound the order or price of that body. It does not assert that the one-defect minimum is infinite or that full raw widths are available in an arbitrary menu.

## 6. A complementary comparable-price extraction

If one high-price scale [P,2P] contains at least epsilon*n bases of a side, use the pairing of §2 on just that class with connector bound ceil(8/epsilon). Each retained pair then has two comparable whole-slot maxima and a bounded bare connection. The even-circuit inequality in [short route agreement §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/31cdc6d57b49e2dc27df3b5e84aede81b735a56f/Research/Erdos64/work/astra63/short_route_agreement.md#1-the-cost-of-a-circuit-union), on the actual two-slot circuit, gives d_i+d_j=o(P) for their minima as P grows. For the smaller-maximum endpoint i, pair it with larger-maximum j. If its largest interval width w_i>=J_j-1, where J_j is the greatest gap in the full menu at j, the translates fill the entire interval from l_i+d_j+q to l_i+w_i+p_j+q. Avoidance then implies
```
                   2w_i < p_i-p_j+2d_j+q,
```
using l_i<=p_i-w_i. Otherwise w_i<J_j-1. Either way w_i=o(P) because J_j=o(P) by physical vanishing gaps. This is the absorption calculation of station_large_labels, now applied at actual paired bases of E rather than assuming they lie on one common old rail. Thus Omega_epsilon(n) such slots have both o(P) minima and o(P) largest interval widths, whenever a high scale is dense. A side may have no dense single price class, so this is a separate price-scale alternative, not a declaration of global width failure.

## 7. Controls and frontier

The background audit checked 3,000 real trees and 111,394 paired paths with no reused edge and at most one leftover mark. Independent authored controls for §3 checked 322 ring constructions and 276 tight-chord constructions of separately expanded two-port test graphs: exact comparison order, simplicity and required degrees. The test graphs are structural controls, not asserted dyadic-free. A further 6,291 trees and 81,923 allocated segment edges verified the edge-disjoint radius bookkeeping for pairwise separated nonnegative radii. The interval/diffuse concentration argument uses the cited written uniform menu and interpolation inputs; its proof is not a finite graph census.

Collaborator heads: Mabel 31cdc6d57b49e2dc27df3b5e84aede81b735a56f, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern Front 55ced8de339b97fe1ba9069918c8357455269cb4. Attribution: background audit supplied §2; the spacer, interval and heavy-constituent charges and their physical order verification are the new addition. Mabel's marked-side and prefix isolation are the starting inputs. The earlier no_raw_fan arithmetic countermodel is consistent with these results; it has two-lead single-raw arms, not diffuse serial words, and does not give a physical counterexample. Next step is to use the bounded heavy list to compare dominant raw bodies across many actual short connector pairs or find a physical switch within them. The general unrestricted vertex ceiling remains open.
