# A signed power saving and a prohibition of long almost isometric circuits at polynomial order

31 December 2026 UTC. Written argument. The induction uses the [two contact cores](polynomial_marker.md#3-the-part-between-the-two-contact-cores), [inherited cuts](cheap_terminal_marker.md#3-joints-carrying-the-original-color), [true unit change on a large core](physical_tile_cut.md), [linear terminal counting](linear_terminal_unbounded.md), [the damaged margin](damaged_margin.md) and [uneven interpolation](uneven_sumsets.md), with their comparison hypotheses. All distances and prices in this note count physical edges. A short path to an actual occupied site is distinguished from an appearance of that site by identification.

## 1. Statement

There is an absolute \(\lambda>0\) with the following property. For each fixed \(D\ge1\) there is \(r>0\), depending only on D. Let \(p\to\infty\) be an upper scale. Let X be a connected simple dyadic-free graph of order below the one-defect minimum N and at most \(p^D\). Allow up to \(p^{.001}\) sites of degree below three.

1. Suppose two terminals have distance \(d\ge p^{1-r}\) and maximum path length at most p. Their actual integer price menu A satisfies
   \[
             E(A)=\max_{[l,u]\subseteq A}(u-2l)\ \ge\lambda d .       \tag{1}
   \]
2. If X has circumference at most p, there is no cycle P of length \(d\ge p^{1-r}\) satisfying
   \[
        {\rm dist}_X(x,y)\ge {\rm dist}_P(x,y)-p^{1-.0001}
                                 \qquad(x,y\in V(P)).               \tag{2}
   \]

The constants are unevaluated except for the exponent recipes below. In particular this is not a uniform statement for growing order exponents. The second result controls genuinely long circuits relative to their *shorter* arcs. No assumption on the longest arbitrary simple path is required.

## 2. The common induction

Fix \(b=\lceil1000(D+1)\rceil\), \(r=10^{-6}100^{-b}\), and at depth j put \(a=100^j r\), \(0\le j\le b\). Assume either (1) fails or there is a cycle as in (2). In the first case take P a geodesic between the specified terminals. In the second take that cycle. Write d for its length and use its ordinary linear or circular metric. Write \(\Delta=0\) on the line and \(\Delta=p^{1-.0001}\) on the circle. Thus P has no ambient shortcut of saving above \(\Delta\) relative to the P metric.

At each nonterminal stage the induction task has \(p^{1-a}\le d\le p\) and the above data. All children are of the **line** type, with new terminals, at most three deficient sites, maximum at most p, and
\[
                           E(A)<\lambda d_{\rm child}.
\]
The child bases are chosen at the new geodesic length. We will get at least \(p^{.004}\) children whose site sets are private except possibly for **one common site**. Constants depending on D, the fixed degree and menu estimates or other fixed choices are harmless. They are independent of the graph and of the step in this finite tree.

Every simultaneous substitution on disjoint closed spans of the line gives a simple terminal path. On disjoint ordinary arcs of the circle it gives a cycle. We only use replacements by proper ears, with open supports off P, pairwise disjoint when used together. Thus the total cost in either case is at most p. Also every simple cycle meeting P in at least two distinct sites costs at most \(2p\). For the line, approach it at the first and last visits along P and use the longer arc as part of a genuine terminal path. This check permits arbitrary graph parts outside the terminal core.

Use a sufficiently small fixed \(\lambda>0\), specified in Section 7, and \(0<\eta<\min(\lambda/100,1/1000)\). At this stage use the lengths
\[
                H=p^{1-8a},\quad F=p^{1-6a},\quad B=p^{1-4a},
                   \quad U=p^{1-2a}.
\]
Lengths used as integers can be rounded down. We have
\[
 \Delta=o(H),\quad H=o(F),\quad F=o(B),\quad B=o(U),\quad U=o(d),
 \quad pB/U=o(d),\qquad p/H=p^{8a}.
\]
All statements with these orders are uniform across the fixed depth bound. For a site z of X choose a nearest P site \(\pi(z)\), in the actual metric of X. For \(i\in P\),
\[
             {\rm dist}_P(i,\pi(z))\le 2{\rm dist}_X(i,z)+\Delta.       \tag{3}
\]
This allows a circular base without giving its two directions different external labels.

## 3. Many returns of large span

A proper P-ear has distinct tips on P, open interior off P and no P edge. Suppose a family of at least \(p^{.02}\) such ears with disjoint vertices including tips has P-metric spans at least H. Every one costs at least \(H-\Delta\). Open a circular order anywhere for interval arguments, keeping all vertices in their order. At most \(O(p/H)\) ear spans can be pairwise disjoint intervals in that order by substitution. Stab the intervals with at most that many points by the earliest-right-end algorithm. Among ears across a common point select a monotone sublist of size \(\gtrsim p^{.01-4a}\) by Erdős–Szekeres. Omit a possible hit at a tip.

Write \(x_i\) for the earlier and \(y_i\) the later tips with the \(x_i\) increasing. If the \(y_i\) also increase, any odd sublist fits in one terminal route or cycle, by following the rail to the first \(x_i\), crossing and turning on the y rail to the next \(y_i\), crossing back and turning on the x rail, and continuing until the final y tip. On a circle close around the unused exterior. This would permit only \(O(p/H)\) members. Thus the retained list is nested.

We give the privacy details for this case. With m rungs the tip order is
\[
                         x_1<\cdots<x_m<y_m<\cdots<y_1.
\]
Give both tips of a rung and its interior its index i, and interpolate monotonically between tips on each rail, assigning adjacent gaps the smaller index. Use index m in the middle, and 1 on the two exterior tails or the exterior closing arc. An extra path off P and the open rungs between two points of this layout has index span at most
\[
                        K=10+\lceil 2p/(H-\Delta)\rceil
\]
for the connections from an open rung that we use. Otherwise go across the intervening rungs in order, starting on a rail by a part of the starting rung, and ending by part of the last rung if needed. Omit at most one intervening rung for the final rail. With endpoints in gaps one can use at least the index difference less three whole rungs. The alternating rail intervals are disjoint. Closing with the extra path gives a cycle meeting P twice, too long. This includes a direct extra edge. For a hit on a tail use its adjacent rail, and for a hit on the exterior circle arc one can use either adjacent end.

All but \(O(Kp/H)\) of the open rungs are in components of \(X-P\) containing no other open rung of the list. In fact from any rung in a shared component take a connector, from its last visit on that rung to its first hit on another, off the layout otherwise. The two rungs have index difference at most K. Take the connector and the two partial rungs to the x tips, or instead to the y tips. One such same-rail proper return has length at least \(H-\Delta\), by adding the two lengths. With starting indices spaced by \(4K+10\), these returns have disjoint spans and interiors. Intersecting connectors would give an extra connection of forbidden index span between the two starting rungs. This proves the count by simultaneous substitution and greedy spacing.

Skip the first and last \(K+2\) rungs. Every P contact of each remaining isolated component lies within K indices of its own rung by the same extra-connection test. Retain indices spaced by \(4K+10\). Their two contact intervals are disjoint across components. The opposite intervals of any one are at P distance at least H: they lie between the corresponding earlier and later tips near that rung. In the linear order the separation is bounded below by the innermost span there, and around the other direction by the complement of the outermost span, also at least H in the circle case. Omit components containing any low site. Finally omit every component offering a same-rail proper return of length at least \(\eta H\). One such return per component could be used simultaneously, so this costs \(O_\eta(p/H)\) more. These losses and the spacing leave more than \(p^{.008}\) components for large p, since \(a\le10^{-6}\).

For each retained component take the two contact cores of [the two-core argument](geodesic_slots.md#components-where-neither-rail-has-a-long-return), including singleton classes. Each core is within \(\eta H\) of its own rail contacts along genuine paths in that core. The two cores are disjoint with no edge between them by the metric lower bound \(H-\Delta\). A component outside a core has a single joint in it. Thus we may take an open part between these cores with just two outside contacts x,y and a passage between them through it. For detail, when both classes are nonsingletons the parts of the two cores off P are connected, and one connecting component exists along a crossing in the original component. For one singleton use the component off the other core touched by that crossing on departure from the singleton. With two singletons take the whole component. Retain only the edges meeting the selected open part. Every site there is full, with only x,y possibly deficient. Via the two short core accesses, each simple x,y passage is substitutable on P, so its maximum is at most p and its minimum at least \(H-\Delta-2\eta H>H/2\).

Keep fixed those two accesses, and group these records by bins of the two P contact positions of length \(\eta H\). There are \(O_\eta((1+p/H)^2)\) bin pairs. In each pair at most one child can have interval excess at least \(\lambda\) times its own minimum. Two of them, used with the four accesses and the intervening short intervals on the two rails, have independently additive choices on a simple cycle. The extra cost is at most \(6\eta H\), less than the sum of their two asserted excesses. The lifted interval contains a dyadic. This would be a genuine cycle of X even when one of the two access types is trivial. Dropping these exceptions gives the required children, with the next lower bound on d since \(H/2\ge p^{1-100a}\) eventually.

## 4. Localizing the contacts and remembering original labels

Suppose no matching from Section 3 exists. Cut P into vertex bins of length at most \(H/10\), using line or circle order. For each pair of bins of P distance at least H apply vertex Menger to proper P-ears between them, counting tips. Use the graph off P with the two terminal sets and their incident edges to the open part, and any direct connections between the two sets. Trim to last and first visits. The cut costs at most \(p^{.02}\) per pair. Add every low site. The initial cut \(Z_0\) has order
\[
                  O(p^{.001}+p^{.02}(1+p/H)^2)\le p^{.021}.
\]
No surviving proper P-ear has span above \(2H\).

For an increasing cut \(Z\supseteq Z_0\), let \(A=V(P)-Z\) and T be the induced return core in \(X-Z\) of A, containing A and all sites on paths between distinct A sites. Write \(T_0\) for the initial core. Each component of \(X-Z\) outside T touching T has a single joint there, by the [return-core lemma](r2.md#the-return-core-and-a-separator-lemma). The cuts only shrink T. All sites cut after the initial stage will be in the preceding core.

Every component of \(T_0-P\) has its P contacts in an interval of length at most \(4H\), since any two give a proper P-ear and we may use a P ball of radius \(2H\) about any one. Each has contacts by definition of the core. To every site x of that component assign one common coordinate \(i(x)\in P\) from its contacts. A P site has itself as coordinate. Keep these coordinates in each later core. Along any path in \(T_0\) with no P site internally the two endpoint coordinates have P distance at most \(4H\), including the case of a direct chord.

An arm at joint x consists of a component W of \((X-Z)-T\) attached at x and all edges meeting W, including the edges to Z. Each direct edge from T to Z is also an arm with empty W. At the initial stage tag each label edge of an arm at x whose actual end \(z\in Z_0\) satisfies
\[
                            {\rm dist}_P(i(x),\pi(z))>F .
\]
At every stage an arm is far if it contains such an original tagged edge. Write Y for the set of joints with far arms.

At rounds \(j=0,1,2\) we use two assertions.
* Every far arm has at least \(j+1\) actual edges to Z.
* It has a simple path from its joint x to an original tagged z with interior in W, and
\[
                           {\rm dist}_P(i(x),\pi(z))>F-4H.       \tag{4}
\]

The initial statement is immediate. Before the next stage we will have put every old Y site off the new core, not necessarily into the cut. To check inheritance, a tagged edge in a later arm came from an old far arm whose old joint survives outside the cut. Otherwise that component could not touch the new core, even through an enlarged arm. The old joint lies inside the new open part, and all its old label edges in that arm remain incident to the cut. In particular no new direct tagged arm arises. The old path to its original label can now be preceded by a path from the new joint through the old core, since excursions to an old hanging component could only return at the same site. Tracing back to the original joint, that connection in \(T_0\) has no internal P visit. All P sites are either cut or in the new core. Thus the coordinate error in (4) is not accumulated.

For the additional incidence, in the old core take a path through the old joint between two distinct old A sites. A surviving old A site cannot itself be the old joint since it stays in the new core. Each direction reaches a new cut site or the new core. Only one direction can leave the new open component through its single joint on the new core. The other must leave by an edge to a newly cut site, since this path misses the old cut. This proves the increase.

Call x exceptional if one of its far arms has at least three label edges. There are
\[
                          O_D(|Z|\log(2p))                       \tag{5}
\]
such joints by [the physical projection](cheap_terminal_marker.md#3-joints-carrying-the-original-color). For clarity choose one such arm per distinct joint and merge its label ends. A duplicate opens distance two. Otherwise the merged vertex is full, and W sites have full stars. Keep the joint, pruning it if a leaf. A dyadic is compulsory by strict one-defect comparison. It opens between distinct actual labels. The paths are private outside Z, since neither a chosen joint nor a component is repeated. At each power the projection on Z is simple and dyadic-free by true lifting, hence has at most \(2|Z|\) edges by strict comparison. All prices are at most \(p^D\).

## 5. Short approaches or another cut

At round 0 or 1 seek \(q=\lceil p^{.05}\rceil\) vertex-disjoint paths in T from A to nonexceptional sites of Y, each of length at most \(p^{.94}\). Zero paths are permitted. Trim to the last A visit. If successful, assign each joint its indicated arm and original z from (4). The start i on P and its joint x have \({\rm dist}_P(i,i(x))\le4H\). Every x,z path on the arm has length at least
\[
                          (F-8H-\Delta)/2-p^{.94}>F/3             \tag{6}
\]
by (3) and (4). No direct arm can serve. Make the child by retaining W with x,z and all edges meeting W except those going to other cut labels. There are at most three possible low sites, since at most one label incidence is lost.

Fix a common z and common start bin of length \(\eta F\) for a largest subclass. There are \(O_\eta(|Z_0|(1+p/F))\) classes. Keep at least \(p^{.025}\) members for large p. If z lies on P it is outside this bin by (4). Any one child passage can be used with its approach as a replacement between the start and z. On a circle leave an actual cycle. If z is off P, use the two arms and approaches of any two children through z between their starts. Thus all child maxima are at most p in either geometry. The two children and their approaches with the short intervening P interval form a simple cycle also when z lies on P. The extra cost is at most \(2p^{.94}+\eta F\). As in Section 3, at most one child can have excess at least \(\lambda\) times its own minimum. The others meet every inductive condition and are disjoint except for z.

If no such system exists and rank is below \(2q\), remove a vertex separator of fewer than \(2q\) sites. Otherwise minimum-cost integral flow at rank \(2q\) costs at least \(q p^{.94}\). The [path dual](cheap_terminal_marker.md#4-two-cuts-force-many-short-approaches) gives nonnegative vertex tolls and a number l such that every A-to-target path (including a zero path) has length plus tolls at least l, with
\[
                l\ge p^{.94}/2,\qquad \sum_v\theta_v\le 2ql .
\]
Remove sites of toll above \(l/p^{.90}\), costing \(O(p^{.95})\) sites. Each remaining approach of length h satisfies \(h+(h+1)l/p^{.90}\ge l\). Thus its length is \(\gtrsim p^{.90}\). No remaining target is in A.

We need a transversal for paths joining distinct surviving A sites and visiting a target, with no internal visit to A. These are proper P-ears in the old T since no other P sites are there. Their length is at least \(h_0=c p^{.90}\). The packing estimate uses actual far arms without requiring a price cap on a far arm at a single label.

For each such ear in a vertex-disjoint family choose one target and an arm path from that target to the corresponding original z. At one fixed z, at most \(p/h_0\) such spans can be disjoint intervals in a linear order on P. On the circle first group the ears by which of four equal arcs contains one designated tip, and open each class opposite that arc. The span of each is short since the P distance of the tips is at most \(2H\). For every span across one point the two tips and that point are within \(O(H)\) of the chosen target coordinate, since the ear lies in \(T_0\). A z on P is outside this neighborhood by (4).

Within this group of spans across a point, take a monotone sublist of r ears as in Section 3. Start at z, go to the target on the first rung and then to one tip on that rung. Use all the intermediate rungs of the sublist in succession by alternating rail turns. Reach the appropriate tip of the last rung and follow its own part and its private arm back to z. Either tip works for each of the two outside rungs. This is a simple cycle of length at least \((r-2)h_0\), and for \(r\ge3\) it meets P twice. The two arm interiors are outside T and disjoint, also when there are other arms to the same actual label. Thus \(r=O(1+p/h_0)\). Stabbing and Erdős–Szekeres now bound the packing over all original labels by
\[
                        O\big(|Z_0|(1+p/h_0)^3\big)=O(p^{.321}).
\]

Use [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3), marking the targets, to cut all such ears at most twice this cost. In the lower-rank case the initial separator suffices. Enlarge Z by the new cuts and all exceptional joints from (5). In the recomputed core no old Y site survives, by splitting paths at their successive visits to surviving A sites. The new size at each step is
\[
                        O_D((1+|Z|)\log(2p)+p^{.95}).
\]
All newly cut sites were in the old T. Thus even after two recuts \(|Z|\le p^{.96}\) eventually. In round 2 every far joint is exceptional by Section 4. If the short-approach alternative never applied, the resulting number of far joints is at most \(p^{.97}\).

## 6. Restoring the genuinely local stars

Use the last T and Z. Put a coordinate on every cut site y. Use \(\pi(y)\) for the original \(Z_0\) and its old \(i(y)\) for any later deletion in \(T_0\). A P site always has itself as coordinate. We claim that every label y of a nonfar arm at x lies within \(F+8H\) on P of \(i(x)\).

To see this when y is an old label, its final edge was either a direct incidence of \(T_0\) or a label incidence in one of the original hanging components. In that second case the component can have been reached only at its original joint, since the arm misses \(Z_0\) internally. Its original joint could not have been cut. In either case we have a connection in \(T_0\) from x to the site of that original arm, with no P site internally. Its endpoints' coordinates are within \(4H\). Since the edge is not tagged this costs at most \(F+4H\) in total. For a label y cut later, the whole connecting path from x to y lies in \(T_0\), as it cannot go through an old hanging component. Again the coordinate cost is at most \(4H\). This argument includes direct edges to the cut.

Use consecutive sections of \(\lfloor B\rfloor\) edges on P, with a possible shorter remainder. For every complete section keep its P path and build a physical tile as follows.

* Include every component of \(T-P\) with all its P contacts on the section at distance at least \(3F\) from the two boundaries along it. Keep their T edges including the contact edges. The contacts of any one such component are within a P arc of length \(4H\). Their assigned coordinates, including positions of off-P joints in the component, lie within \(4H\) of each contact.
* At each retained off-P joint and at each surviving P site in T at least \(3F\) from the boundaries, except for the far joints, include all its arms with all their genuine label incidences and their actual label sites. If the joint has no hanging components still include all direct edges to the cut. The preceding coordinate test puts every such label strictly inside the same section in the coordinate assignment. When on P it is the original P site. If several incidences reach one label, it is counted as just one actual vertex.
* Keep T chords whose ends are retained well inside the section. More precisely direct T edges between P sites have span at most \(2H\), so keep them when both ends are in this section, assigning a common P boundary edge only to its actual section. No non-P edge is needed twice.

The graph of a tile is connected, and distinct tiles have no common sites except possible successive P ends. This includes labels, by strict interior assignment. These graphs need not be induced. Use independent arbitrary simple passages between the two ends of every tile, leaving untouched portions of P in their actual places. This gives a true simple terminal path or cycle. In the cycle case there are many sections, so the lift has length at least three.

All retained open component sites and all P sites deeper than \(5F\) have full stars except possibly for the far joints and Z itself. Indeed a component excluded at a section boundary cannot meet such a deep P site. Nonboundary incidences at uncut sites are exactly the T edges and the restored arms. Interior sites of a hanging component have no omitted incidences. Thus counting endpoints too, the total z of possibly low sites over the tiles satisfies
\[
                  z=O\big(dF/B+|Z|+p^{.97}\big)=o(d).             \tag{7}
\]
No estimate on the degree of a label is used. It is the original coordinate test on the **last** cut, rather than a charge for all neighbors of each new label, that gives (7).

## 7. Summing the tile menus

For each tile let m be its maximum actual through price and k its possible low-site count including the two ends. We have \(m\ge\lfloor B\rfloor\) and \(\sum m\le p\). Discard from the variable list tiles of \(m>U\). On those use only the original P portions, of total cost at most \(pB/U=o(d)\). Also discard those with \(k>\zeta B\), for a sufficiently small fixed absolute \(\zeta>0\). This costs only \(o(d)\) more by (7). Keep the remainder segment fixed too.

On every retained tile the menu \(A_i\) has a unit pair, \(|A_i|-1\ge c_0m_i\), and
\[
                         m_i-2\min A_i\ge c_1m_i
\]
for absolute \(c_0,c_1>0\). Indeed apply [the physical tile criterion](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) since the through core has at least \(m_i+1\) sites, [the linear count](linear_terminal_unbounded.md), and [the damaged margin](damaged_margin.md) with total deficit at most \(3k\). Choose \(\zeta\) small enough for all three. For the margin, \(m_i\ge(2+\delta)\min A_i-O(k)\) suffices by rearranging.

Translate each variable menu by its minimum. The summed width is \(\Omega(d)\), all widths are at most U, and the excess cardinalities sum to at least a fixed fraction of total width. [Uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) provides the integer hull of the sum except for endpoint losses \(O(U)=o(d)\). After adding the fixed P portions the available interval thus has excess at least
\[
                       c_1\sum_{\rm retained}m_i-o(d)
                                  \ \ge c_1d-o(d).
\]
Take \(\lambda=\min(c_1/4,1/10)\). This contradicts the line hypothesis and is impossible on a circle by dyadic exclusion.

## 8. Order contradiction

Each test must therefore give at least \(p^{.004}\) child tests of the line type. All the bounds are uniform for a fixed finite number of levels. At depth b each leaf has order at least \(p^{1-10^{-6}}\). Removing from each leaf at most the b possible shared sites of its ancestors leaves mutually disjoint sets: any two leaves first diverge at children sharing at most one site. Their total order exceeds \(p^D\) for sufficiently large p. This proves both assertions.

No modulus, interval property on a child, or upper bound on the number of neighbors per damaged site was assumed. The core activation and sum bounds remain written dependencies. The geometric reductions are not formal verifications.

[Finite controls](check_geodesic_power_growth.py) and [receipt](check_geodesic_power_growth.txt) test the short-ear metric, original versus re-cut label coordinates and exponent accounting. The [earlier local controls](check_cheap_terminal_marker.py) address the associated two-core and ladder geometry. They do not certify the recursive proof or its comparison inputs.

## 9. A slowly increasing order exponent

One can allow
\[
                |X|\le p^{.0001\log\log p}
\]
if the distance threshold \(p^{1-r}\) in both results is replaced by \(p\exp(-\sqrt{\log p})\), using natural logarithms. The permitted number of low sites and the cyclic additive error in (2) do not change.

Indeed take \(r=(\log p)^{-1/2}\) and \(b=\lfloor\log\log p/(3\log 100)\rfloor\). Then \(100^b r\le(\log p)^{-1/6}\), eventually at most \(10^{-6}\), and every scale comparison relying on \(p^{-a}\to0\) is uniform by \(p^{-a}\le\exp(-\sqrt{\log p})\). The only explicit use of the order exponent before the leaf count is (5), where \(O(\log p\log\log p)\) possible powers still gives the stated relaxed bounds \(p^{.96}\) and \(p^{.97}\). All other constants in one step can be fixed independently of b. In particular each child has the very same upper scale, the very same failure inequality at its own distance, and at most three possible low sites in its own graph. There is no accumulated loss in those quantities. Deleting the b possible shared sites per leaf still leaves at least half its order. Finally \(.004/(3\log 100)>.0001\), so the leaf count exceeds the new order bound. This extension concerns the geodesic argument itself. It does not automatically transfer to the multi-level short-price construction in the companion note.
