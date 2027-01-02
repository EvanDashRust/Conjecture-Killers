# How many separated sites can a cheap exposed path have?

2 January 2027 UTC. On a weighted geodesic in a completed skeleton we can collect marks at subpower distances. Even if the geodesic does not return directly to the reference path, a cheap connected support carrying these marks must be expensive to repair. We use [the compact two-loss bound](radial_private_bypass.md) with
\[
                              \chi=q^2/(2q-1).
\]
This estimate holds without any premise on the number of short marked ears or on their disjointness. Its limitation is that the separation is measured in the **original physical metric**.

## 1. Statement

Use [the affordable rigid occurrence](radial_affordable_rigid.md#1-statement) and the assumptions of [the bypass argument](radial_private_bypass.md#1-the-cost-at-compact-parts), at \(D\ge n^a\), fixed \(a>0\). Write T for the completed 3-connected skeleton and e for its marker. Use the true minimum weights throughout, including the least true bypass weight on e. The nonbare links other than e are marked. Suppose every simple logical path between the ends of e missing e and having at most U edges uses fewer than k marks, with \(U=D^{1-o(1)},\ k=n^{o(1)}\). Take any such path P of length \(m\le U/20\).

There exists \(L_*=n^{o(1)}\) such that any set of j sites on P at pairwise X distances greater than \(L_*\) satisfies
\[
                       \boxed{ j\le1+nD^{-\chi+o(1)}.}         \tag{1}
\]
Thus P is covered by that many balls in X of subpower radius. In particular
\[
      \operatorname{diam}_X V(P)
                  \le D^{o(1)}\big(1+nD^{-\chi}\big).
\]
For this last assertion use the ordered P coordinates by X distance from a chosen start, taking sites at first crossings of successive levels spaced \(2(L_*+s)\). Each P edge causes an X-distance change of at most s. We measure distances between skeleton sites. The minimum-weight P lift lies within s of them.

The same cost holds **in sum** over several exposed occurrences at the same D and uniform subpower inputs, whenever the measured sites are also separated between tests and each contributing site admits an X-distant second skeleton site in its own occurrence as in §3. The bound then has no additive one.

## 2. A geodesic collects marks

Let \(L=C s^2\lceil\ln(2n)\rceil\) with sufficiently large fixed C. On any weighted T geodesic of length at least \(100(k+1)L\), one initial part, of price at most \(100(k+1)L\), can be changed into a simple logical path with at least \(6k\) marks and total price at most \(200(k+1)L\). All costs here are the weights, even before physical lifting.

Take \(6k+1\) windows, each with endpoint sites of the geodesic, of prices between \(8L\) and \(8L+s\) and separated by at least L. Use first crossings for the window ends and gaps, which is possible since a step costs at most s. In each take a central segment with at least \(10A_0+20\) edges and price at most L, at distance at least \(3L\) from both window ends. Here \(A_0\) is the [embedded loss coefficient](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound).

Grow an edge wave in T starting on this central part, adding all logical cycles of at most s edges overlapping a current edge in each round. Unless a mark or e has appeared, the current graph H is literal bare. Mark all its sites missing a T incidence, together with three further sites if needed. Every unmarked site has its entire T star in the test. All unmarked nonempty sets have three outside neighbors, by 3-connectivity with the three sites held in the complement. Its order is strictly below N. Consequently
\[
            |V(H)|\le A_0\big(4+\#\text{sites missing a T incidence}\big).
\]
At least a fixed fraction of H sites therefore have a missing incidence. At each one some short cycle makes a mixed turn by the [projected rank](radial_affordable_rigid.md#5-transferring-the-rank-and-the-short-route-charge). Indeed the parity on its present incidences is nonzero on the cycle space by 2-connectivity. The new edges are counted at most twice. The bare H has at most twice its order in edges by strict comparison, giving geometric growth while it stays bare. Thus within \(O(\ln(2n))\) rounds a mark or e occurs.

Each new cycle has price at most \(s^2\), so choose C with the sum along any such chain at most L. Its support is within L of the central segment. This excludes any other window's support and every original geodesic vertex outside this window by the weighted metric. Add a formal edge between the window ends and carry this edge to the reached mark along the chain, as in [the marker transfer](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices). At each overlap, keep the portion containing the formal edge between consecutive contacts and the arc carrying the next specified edge. Opening at the formal edge gives a simple change of the window at extra cost at most L. An already marked central edge needs no change. The supports are disjoint, so at most one window encounters e. Omit that change and keep its original segment. The remaining windows can all be changed simultaneously, proving the assertion. The resulting logical path is allowed to use e outside the changed windows.

## 3. A compact connected part that cannot be repaired

Take a site p of P with some other site in T at X distance at least \(100(k+1)L\). These distances equal weighted T distances. Apply §2 to a weighted geodesic starting at p. Retain the resulting marked simple path, including its starting point p, and one actual adjacent P edge at p. This connected part F has at most
\[
                      Z=\lceil 201(k+1)L\rceil
\]
edges and has at least four vertices. Every site of F is within Z of p in X by the weight convention.

Suppose a connected subgraph J of T of cost at most \(U/2\) retains F and connects all surviving F sites after arbitrary deletion of at most two sites. As in [the torso proof](radial_affordable_ears.md#2-a-short-2-connected-part-with-many-marked-ears), remove components away from F at a cutvertex. At a separating pair in a remaining 2-connected graph retain the side containing the surviving F sites and replace the discarded side by a single bypass edge if missing. This preserves all F edges and the required inseparability by projection. There remain at least four sites throughout. In the final 3-connected torso use the [ten-cycle path cover](expander_cut_torso.md#3-an-actual-price-cap-inside-one-block) on our marked path. One simple cycle has at least \(4(6k)/10>2k\) of its marked edges.

Take two disjoint approaches in this torso from the two ends of the retained P edge to distinct sites of that cycle, stopping at first hits and allowing trivial paths. Lift the cycle and both approaches **together** into J. This preserves their intersections. At each reversal of a suppression there is just one new edge available, used at most once in their union, and its bypass misses the retained graph internally. Write C for the lifted cycle.

* If C uses e, open it there.
* With two or more C contacts on P use its extreme contacts in P order, retain the two P flanks and take the more heavily marked C arc.
* With fewer than two C contacts on P, if there is one use it and an approach not touching that site. Otherwise use both approaches. Trim each from C to its first P contact. It cannot use e since both ends of e are on P. The two P contacts are distinct. Their approaches and the heavier C arc replace the one P segment between the contacts.

Each construction gives one simple terminal path in \(T-e\) with at least k marks, using at most \(m+|E(J)|\le U\) edges. This is impossible. In particular the compact part F fails the two-loss repair test at budget \(U/2\). No overlapping path sum in an auxiliary graph has been taken as a cycle length.

Take \(L_*\) larger than \(100(k+1)L\) and larger than \(2Z+C'(r+sZ+1)\), with \(C'\) the constant for [compact part separation](radial_private_bypass.md#1-the-cost-at-compact-parts). For \(j\ge2\) every selected p has its required distant site by another selection. The corresponding F are separated as required. The price budget is \(D^{1-o(1)}\), so (2) there proves (1). In the summed version each p has its own distant site by the extra assumption. At most one site in each occurrence needs to be set aside if that assumption is not known.

## 4. When every link is reachable

A higher volume threshold controls the global reach of these short paths. Under exactly the assumptions of §1, if even one nonmarker edge is on **no** terminal path through \(\lfloor U/20\rfloor\) logical edges, then
\[
                  \boxed{\displaystyle
                   n\ge D^{\,1+\beta\chi-o(1)},\qquad
                     1+\beta\chi=1+\frac{q(q-1)}{2q-1}.}        \tag{3}
\]
For instance the exponent approaches \(5/3\) as q decreases to two. If the volume is below this test by a fixed exponent, every single slot has an extension with true physical external cost at most \(s U/20\) within the occurrence, by using the other links at minima. This statement is individual to each link.

To prove (3), first note that (1) applies to the **union** of the sites on all these paths. Indeed at a chosen p use whichever of the short paths contains it in §3. The compact parts are still separated and all other inputs are unchanged. The union is connected since all the paths have the same ends. It thus has X diameter at most \(D^{o(1)}(1+nD^{-\chi})\) by the same level count.

At a T site v write \(a_v\) for the largest weighted \(T-v\) distance between two of its neighbors. On any weighted T geodesic Q with l vertices,
\[
                           \sum_{v\in Q} a_v
                              \le D^{o(1)} n^{1/q} l^\beta .      \tag{4}
\]
For each v take the two maximizing incident links at minima. These give an actual connected support of price at most \(2s\) with the required distance after deleting v. On Q we can partition the v into at most \(2s+2\) classes with mutually disjoint supports in each, by their indices modulo \(2s+2\). Indeed their weighted separation is at least that many and equals the X distance. Use the [connected moving charge](radial_moving_hubs.md#1-the-count) at thresholds \(a\ge C(r+2s+1)\ln(2n)\). The number exceeding a is at most
\[
            \min\{l,\ D^{o(1)}(1/a+n/a^q)\}.
\]
Summing over dyadic scales, with the smaller values paid directly and \(a_v\le n\), gives (4). For the second term use \(\min(la,n/a^{q-1})\le n^{1/q}l^\beta\); the logarithmic loss is subpower.

Start on a logical cycle through e of at most s edges by the projected rank. To reach a specified edge f travel from one marker end to one end of f along a weighted geodesic, then take f. Maintain a simple cycle through e and the current site v. For a next step vw, if this is e or already used by the cycle, the step is immediate. If w is elsewhere on the cycle, use vw with the arc between v and w containing e. Otherwise join w in \(T-v\) to a neighbor of v on the cycle at cost at most \(a_v\), stopping on first hitting the cycle. This gives a simple ear starting with vw. Keep the arc between its ends containing e. The new cycle contains e and vw and its logical edge count increased by at most \(1+a_v\). This is a sequence of individual physical reach tests upon lifting.

For an unreachable f this process must first go above \(\lfloor U/20\rfloor\) edges. Every site of the geodesic prefix through the last v used for this step is already in the short-path union. Thus the prefix has at most
\[
                       l\le D^{o(1)}(1+nD^{-\chi})
\]
vertices, by its geodesicity and the union diameter. The accumulated charges through this step, including a possible last request f at the last vertex, give by (4)
\[
                       U\le D^{o(1)}n^{1/q}(1+nD^{-\chi})^\beta.
\]
If \(n\le D^\chi\) this is impossible since \(\chi/q<1\). Otherwise (3) follows by \(1/q+\beta=1\). This does not combine the individual reach tests into a common marked path.

## 5. The price is paid inside the occurrence

When \(m\ge n^\epsilon\) at some fixed \(\epsilon>0\), both volume comparisons above hold with **the actual physical order of the occurrence** in place of n on their right or left volume sides. Use the same protected and metric inputs at subpower damage. To see this, rebuild the host using just the entire physical occurrence and one least true exterior bypass. This is an actual subgraph of X and has order at most \(2N\). It is 2-connected. Indeed the occurrence is a full 2-connected body, and adding the real bypass preserves this property. Its only possible low sites are the two poles and internal sites of the bypass. Their count is at most \(s+2\). This new host has order at least m, so all these subpower costs remain subpower at its own order.

All minimum edge weights in T are unchanged, including the exterior price. All weighted deletion distance identities follow directly inside the new host with that bypass. The projected rank \(\tau_s(T)=0\) **already holds on T** from the old host. No fresh full-rank claim on a host of growing damage is required in [the compact proof](radial_private_bypass.md) or in §2, since these inherited weights and this logical rank are the only uses there of the original short generators. The metric and protected inputs at \(z\le s+2\) give subpower r by [the power hierarchy](restart_power.md#4-physical-implications-and-remaining-gap). All moving estimates absorb this subpower z at a polynomial cutoff. The embedded-loss test and the literal bare stars of §2 are unchanged. Thus the comparisons apply at the new host order, which differs from the occurrence order by at most s.

For example h separate openings at the same scale, each meeting the hypothesis of (3) and of polynomial path length, cost at least \(hD^{1+\beta\chi-o(1)}\) original sites if their open interiors are pairwise disjoint. Their chosen exterior bypasses need not be disjoint. The deduction sums the lower bounds on the open interiors alone.

## Finite controls

[The regression script](radial_private_bypass_check.py) and its [receipt](radial_private_bypass_check.txt) check minimum interval covers, the separation of physical bypass middles, geodesic changes and the two matching exponents. They are controls on finite operations, without any dyadic inference on the synthetic graphs.

[The nested matching controls](radial_nested_check.py) and their [receipt](radial_nested_check.txt) test the simple zigzags after deleting all ears meeting the auxiliary crossing, and the marker-preserving edge extension, separately on finite graph fixtures.
