# One high receiver inside an arm with two different last labels

2 January 2027 UTC. This applies [the common clock](shared_rank_clock.md) to the genuine private pieces of [the final angular alternative](radial_angle_threshold.md). The terminal prices can have **different actual last labels**. We need a width upper bound only on each individual label list. Their union could contain a long interval.

## 1. Physical statement

Take a 2-connected simple dyadic-free X on n sites, \(n\le 2N\), with the strict order comparison, the fixed-power generation and bisection inputs and the other hypotheses of [the single receiver proof](shared_rank_clock.md#1-statement). Use those same numerical results also for actual ordinary 2-connected blocks of strict order with two low sites. The rank and bisection for such blocks follow from [the global power bound](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) and [metric damage](metric_damage.md#4-application-to-damage), on their stated inputs.

Let W be a nonempty connected induced open set with all X stars restored at its sites, all full, and distinct exterior labels
\[
                            x,\quad y_1,\ldots,y_t,\qquad t\ge1.
\]
Suppose x has some incidence outside W. Keep just the edges meeting W and identify the last labels into one vertex y. Assume this individual fold is simple, dyadic-free and of strict order \(|W|+2<N\). Each edge entering y remembers its true last label.

Write \(A_j\) for prices of actual simple \(x,y_j\) paths with nonempty open part entirely in W. Suppose for fixed \(a>0\),
\[
    D\ge n^a,\qquad \max_j\max A_j\ge D,\qquad
    A_j\cap[1,D]\text{ contains no interval of width }k=n^{o(1)}
                         \quad\text{for every }j.               \tag{1}
\]
Then at each fixed positive h there is an actual receiver inside W with at least
\[
                       \boxed{D^{1-o(1)}}
\]
short arms from different sites on one simple physical path inside W, with all the conclusions of [the arm theorem](shared_rank_clock.md#1-statement). In particular each arm has h independent changes in a bounded private network. The supports, of order \(n^{o(1)}\), stay in W and miss one another off that receiver. Thus it has at least \(D^{1-o(1)}\) different actual neighbors in W. When X is edge-minimized in either minimum class, all but possibly one of these neighbors are cubic.

## 2. A single ordinary block and the two ending colors

Write G for the folded graph. Both x and y have degree one or two there. If one had degree at least three, the full interior stars and strict order give a one-defect contradiction, pruning the other end first if a leaf. In particular \(t\le2\), with one incidence apiece if there are two true last labels. The case of one true label follows from the original two-contact theorem. For its exterior requirement, when there is no actual connection outside W the complement components at x and at the last label would be disjoint. Since x has an exterior incidence this would make x a cut site in X.

Use two ending colors henceforth. A folded terminal route is exactly a route in one of the two true lists, with its color determined by its last edge. There is a route of price through \(s=n^{o(1)}\), for s the original short generator scale in X. Indeed incidence parity at x into W is nonzero on some cycle of X by 2-connectivity and the availability of another incidence at x. A short generator witnessing odd parity has a portion from x through W to a true last label.

The block tree of G is a chain between x and y. Neither pole is a cut site since W is connected. A leaf block away from the poles would give a strict one-joint comparison after restoring its joint and pruning a possible leaf. Each nonbridge block has its two chain poles bivalent there by the same strict test, with full internal sites. Thus on the chain there are at most s blocks including bridges, since a shortest route costs at most s. Take a nonbridge block A whose maximum price between its chain poles u,v is at least \(D/s\). Fix shortest passages through all other blocks at total cost at most s. Here and below the entire route on an individual block is allowed to change. Its two pole incidences are not artificially prescribed.

If A precedes the last block, the choice at the last block is fixed. In A choose a connected open component between u,v carrying the maximum. It has just those two actual contacts and all open stars full, with a true exterior path. For the latter, both poles have incidences outside this component, since a different component supplies them, or the chain connections do, with the previous hypothesis at x if it is an original terminal. Two different complement components through the individual poles would contradict 2-connectivity of X. Thus the original arm theorem applies on this open component at cap \(D/(2s)\), rounding down. All prices through that cap extend with one fixed color by the short chain choices. This gives the claim.

It remains to take A last, with \(v=y\). Then A is a genuine 2-connected simple dyadic-free graph of order at least \(D/s\) with just the two possible low sites u,y, of degree two. Every fixed last incidence of a proper u,y path in A gives a fixed true color for its extension to G. In particular each color separately still has no k-wide run through \(D/2\). If deleting u,y leaves several components or if there is a direct uy edge, the component carrying the large price has only one incidence at y. It has a genuine two-contact interpretation with a single true last label, and again has an exterior connection. At that label its one incidence into the component cannot be its entire X star, by 2-connectivity. At u the other alternative is available. We are done by the same theorem.

## 3. The upper rigid case

Use the [ordinary decomposition](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) of A at u,y. A parallel root has the separate alternatives already handled. Otherwise write T for the completed simple 3-connected skeleton with marker e between u,y. Since the terminal y has degree two and T has at least two nonmarker incidences at y, **each of those links has a single real incidence at y**, including when it is a bare edge. Therefore, on any one fixed logical terminal route all true changes on the used slots preserve the last color. In particular no interval of the union of the two colors will be tested.

Every nonbare slot has a genuine pair of unit-separated prices through \(R=n^{o(1)}\). Indeed in A each of its nonempty open components has full internal stars and a real bypass since \(T-e\) is 2-connected. Apply [the cheap ordinary test](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece) using A as the 2-connected numerical host, with its subpower rank input. Increase R to cover the original s above as well. A logical route through \(J=\lfloor D/(8R)\rfloor\) edges therefore has fewer than k marked links, meaning nonbare links other than e. Otherwise the k independent unit choices, with every other link minimized, have total cost at most \(JR\) and give a k-wide interval in one fixed color.

Take a fixed \(0<\eta<1/4\). If the circumference of T is below \(D^{1-\eta}\), project a maximizing u,y path of A to T, closing with the marker. This route has fewer than J edges. Its at most k marked links must supply some individual maximum at least \(D/(2sk)\), since all bare costs together are below \(D^{1-\eta}\). Pick an attaining open component of this slot. Any such component has two true exterior labels and a genuine bypass in X. Indeed a pole at y uses its one actual label and is a leaf there within the slot, so has a second incidence outside. Any other pole has exterior incidences toward other links or earlier chain edges. Both contacts having exterior incidences suffices by 2-connectivity as above. Minimize the rest of the chosen logical route, at cost at most \(RD^{1-\eta}\). Changing the slot still leaves the final color fixed. Apply the ordinary arm theorem at cap \(D/(4sk)\) on that component.

In the other case T has a logical route P at the marker with length \(m\asymp D^{1-\eta}\). To see this, project the cycle generators of A into \(T-e\) via one incidence parity per slot. This is surjective on cycle spaces by actual individual lifts. Simple cycles of A project to a simple cycle or zero by splitting at T visits. Add one logical cycle through e using the projection of a shortest u,y path of A, of cost at most s. These are generators of T through subpower length. Use the [single-edge threshold](expander_rich_class.md#1-crossing-a-price-threshold-while-keeping-one-edge) exactly as in [the logical selection](radial_affordable_rigid.md#5-transferring-the-rank-and-the-short-route-charge).

We can now use the two branches of [the clock proof](shared_rank_clock.md#2-the-two-bin-outcomes), with J as just chosen. In the sparse branch the wave uses **A** as its true host with the two poles marked. It never needs an actual marker return. All but at most four arms miss the poles, since a terminal pole has degree two and no other pole visit is permitted on an arm. Discard those arms. Their starts remain on one internal piece of the lifted terminal route. All supports are now inside W, retaining the original X stars at their internal sites. The dense branch needs a check for its marker.

## 4. A marker used only for connectivity and time

Use \(A^+=A+uy\) with **one formal edge** e, of unit weight. The two poles are not adjacent in A in the rigid case. All minimum disjoint path and temporal calculations in [the clock proof §§2–5](shared_rank_clock.md#3-a-common-clock-on-both-linkages) use T with minimum link prices and this weight on e. They are graph-theoretic calculations. In particular every logical path lifts to a path in \(A^+\), the potential extends by minimum duration there, and the longest of the three new paths, say Q of length M, is geodesic in \(A^+-S\) after deleting the positive-delay sites off Q. We have
\[
               M\ge D^{1-o(1)},\qquad
               |S|\le m_2\le D^{1-2\eta+o(1)}
\]
where \(m_2\) is the total price of the two cheaper paths. These use the marker at most once apiece. There is no dyadic test in \(A^+\).

We verify the short-arm step on A alone. Put \(Y=S\cup\{u,y\}\) for this paragraph. Omit the two pole sites from Q and take a longest remaining section, of length \(\gtrsim M\). It is geodesic in \(A-Y\). Apart from \(O((1+m_2+s)(T_0+1))=o(M)\) of its positions, every site is within \(10(T_0+1)\) of Y in A, where \(T_0=n^{o(1)}\) is bisection in A. Here is the check.

* Form a competing walk around a centered subarc using both flanks of the entire Q and one of the two old paths. Replace each use of e in this walk by one shortest u,y path in A, of price at most s. Write C for the sites of the old path and this shortest path. Thus \(|C|\le m_2+s+2\).
* Far from Y and the section ends the centered subarc of radius \(2\lceil T_0\rceil\) is geodesic in A, since a shorter path could not meet Y. A comparison from its middle to a flank through \(T_0\) in A would survive in \(A^+-S\), contradicting geodesicity of Q. Hence a site farther than \(10(T_0+1)\) from Y is within \(T_0\) of C in the deletion, by bisection in A. Each C site accounts for positions of diameter at most \(2T_0\) along the section, giving the bound.

In [the forest sampling and activity argument](shared_port_forest.md#2-sampling-the-branches) take that one section and this Y. The possible extra skipped samples caused by C cost at most \(|C|\) samples at spacing \(n^{\epsilon/2}\) for \(0<\epsilon<a\eta\). The two end margins, skipped chunks and all other losses are \(o(M)\). Thus [the activated exit proof](shared_rank_three.md#1-a-physical-angular-test-allowing-an-arbitrary-short-competitor) in A supplies \(\gtrsim_h M/r_0\) disjoint short-arm supports off Y with the stated changes. The ends u,y have degree two in A, so at most four arms use either as a final site. Drop them. Every remaining arm avoids both poles and is real in X, as are all its options. It cannot meet another part of Q before its terminal in S. Indeed its start is farther than \(r_0\) along Q from either section end by sampling and the margins. A meeting elsewhere would contradict geodesicity of Q in \(A^+-S\). This check also applies to unused network sites, since the bounded open set is connected, included in the support bound and disjoint from Y.

Now [the two simultaneous gates and the third return](shared_rank_clock.md#4-at-a-typical-start-both-other-paths-are-at-old-gates) work in \(A^+\), with these arms lying in A. To see that an arm carries a marked edge, the mixed-loss argument deleting its two network contacts projects into T with its marker still available in \(A^+\). The open network misses both poles, so this formal edge adds no new incidence on an open site. The resulting alternating cycle is used **only** to obtain a simple logical terminal path in \(T-e\) with too many marks. If the cycle uses e the opening removes e. Otherwise the original support and flanks give that terminal path. It is this one logical path which is then realized in A, with every choice preserving its own last color, as in §3. No fictitious cycle supplied a power length.

The bound on the number of occupied gates per time band now gives a single actual internal receiver and all the arms of the dense case. The sparse and dense estimates hold for each fixed \(\eta\), giving \(D^{1-o(1)}\) by the same fixed-tolerance reasoning. The near-linear degree and supports in (1) are thus conclusions in X itself.

## 5. Application at a terminal angular rail

In the [private family of the threshold alternative](radial_angle_threshold.md#3-charging-one-part-per-station), let m be the final rail scale and \(P_*\ge n^\lambda\) its positive power threshold at fixed \(\lambda\). Use the stated alternative with \(\Omega(m)\) true hanging components with different bases, and their successful individual folds. Each base has an exterior incidence along the old core. For each component take \(D=\lfloor c P_*\rfloor\) at a fixed sufficiently small c. The proper maximum reaches D at some actual final label. The width bounds hold for **each actual last label** through the earlier price cap, hence through D, using \(P_*\ll m_{\rm first}\) by a power. All inputs are those of the present theorem and that angular test.

Consequently there are \(\Omega(m)\) distinct internal sites, each with at least \(P_*^{1-o(1)}\) separate short activated arms. All the paid neighbors differ even across pieces, since their open parts are disjoint. This gives
\[
 \#\{v:\deg_X v\ge P_*^{1-\delta}\}\ \gtrsim m,\qquad
         n\ge m P_*^{1-o(1)}
\]
for any fixed \(\delta>0\), and also a degree-moment charge of \(m P_*^{q-o(1)}\) at every fixed positive moment q. Use a common n across this list. Any failure of the uniform losses would give a sequence of individual tests at the same lower power, already excluded.

A stronger price threshold in some subfamily feeds through unchanged. This charge is additional to the common external receiver which started the angular argument. It does not establish that the large private family is the only alternative.

[Finite checks](shared_rank_colors_check.py) and [receipt](shared_rank_colors_check.txt) test logical route colors including an alternating union, physical deletion away from one marker, and projection on the added edge. The [timing tests](shared_rank_clock_check.txt) exercise the clock used after this step.
