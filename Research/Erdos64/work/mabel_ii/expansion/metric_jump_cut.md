# All intermediate price bands connect the actual labels

2 January 2027 UTC. We prescribe a **cut of the labels** rather than just looking at the union of proper prices. A terminal of the first color can replace the initial pole. A terminal of the other color can replace the final pole. Different colors make these two changes compatible. The consequence is a connected graph on the original label names at **each** eligible price band, even when their number and degrees are unrestricted.

## 1. Statement

Use a simple dyadic-free 2-connected physical graph X of order \(n\le2N\), z sites below degree three, the strict numerical one-defect comparison below N and the assumptions of [the mesh result](metric_jump_mesh.md#1-price-bound-and-assumptions). Put
\[
             D=(1+z)n^c\quad (c>0\text{ fixed}),\qquad
             D=(1+z)\exp(C\ln^{3/4}(3n))
\]
on its respective inputs. Let U be a connected open set with at least two distinct true exterior vertices, all in one component H of \(X-U\). Only connectivity of this exterior is required. Partition the true exterior vertices into two nonempty classes A and B in **any** prescribed way. Use simple paths from A to B with nonempty open part entirely in U. Call their prices transverse.

For every fixed \(\eta>0\), if all transverse prices are at most a or at least \(b>a\), \(a\ge0\), and a high price occurs, then
\[
                       \boxed{b\le (1+\eta)a+C_\eta D.}         \tag{1}
\]
Coefficients may depend on the fixed inputs, including c where relevant, and are uniform over U, A and B. We allow \(a=0\). The metric and rank inputs are in X, before any sites or incidences have been removed.

## 2. The two assignments

We give the changes to the [one-end proof](shared_jump_proper.md). In a denial sequence choose P from \(p_0\in A\) to \(p_b\in B\) at the least high price, increasing b to this value. Normalize all its positions by \(g=b-a\), passing to \(b/g\to L<\infty\), \(D=o(g)\). Use the compact set S of limit jumps as there. These are real P ears missing all labels internally, with no direct edge from one label to another. Replacing one portion on P by such a jump still gives a transverse path. Take the two sets of limit exits from P to **other** labels separately by color. Exits have open sites off P inside U. Their prices divided by g tend to zero. As with S take a common subsequence so every member has approximants throughout, and all subsequential limits of eligible tests are present.

* At \(p_i\) a true exit of length q to a label of A can replace the initial i steps. Keep exits with \(i\ge g+q\) in this list. Let \(D_A\) be their normalized positions in the limit at vanishing relative price.
* At \(p_i\) an exit to B can replace the last \(b-i\) steps. Keep exits with \(b-i\ge g+q\), giving \(D_B\) in the same manner.

All starts before passing to limits are strictly internal. Every exit with \(q=o(g)\) from a position limiting strictly inside \((0,L)\) qualifies eventually. Indeed the indicated replacement has different labels of opposite colors, uses no other label and costs strictly below b, so is at most a. Consequently
\[
       \mathcal C=S\cup\{(0,t):t\in D_A\}
                         \cup\{(t,L):t\in D_B\}
\]
is compact and all its spans are at least one. Every virtual contact touches one of the two true extreme positions.
There can be no strict two-contact reversal saving in \((0,1)\) in this normalization. For two real contacts use the original reversal. With just one virtual contact compare \((0,t),(u,v)\) with \(0<u<t<v\) and \(u+v-t<1\), or the reflection. An open meeting would give a shortcut between the t and v tips, since their separation is in \((0,1)\). Thus the orientation from the new A site to the old final site is legal, retaining a positive reversed middle. This proves the one-virtual case with the new color rule. With two virtual contacts the only possible failure has the form
\[
                 (0,t),\ (u,L),\qquad 0<u<t<L,\qquad
                                    u+L-t<1 .
\]
If the open approaches meet, the u tip can take their portions to the first-color label by a walk of cost \(o(g)\) missing P after departure and avoiding any other label. Loop erasure gives an exit at \(u<1\) to A, impossible. Hence the two actual approaches are private. Start at the new A label, reverse down P from the t tip to the u tip, and end at the new B label. This is a genuine simple transverse path saving the displayed forbidden amount.

## 3. Coverage, collapse and interior switches

Apply the [clean-arc proof](shared_jump_proper.md#2-full-coverage-without-a-short-closure). Every first hit on an outside label from a central portion at cost \(o(g)\) would give a P contact or an exit of one of the two colors. Thus a missing open interval supplies an actual clean geodesic section, whose middle stays far from both outside labels and the other parts of P. Bisection using the two P flanks and a true path in H gives the same contradiction. Hence \(\mathcal C\) covers the whole line by its tips.
Select \([u,v]\) by the shortest uncrossed contact rule on \(\mathcal C\), using the entire line if needed. If \(u>0\) and \(v<L\), there is no virtual contact from its strict interior by uncrossedness, and the two ends of the selected interval are joined by a real limit jump. Use distance from the u position. Otherwise use distance to **all of H**. Both endpoints have height zero in the limit, since every virtual contact has a true approach to H and a real jump from an old extreme gives one as well. This covers the case where a virtual contact is the whole interval.

The [height proof](shared_jump_proper.md#3-height-above-the-whole-exterior) now applies. At a positive regular level no internal position has an exit of either kind, by positive distance to H or uncrossedness. Each of the two comparisons at strictly positive levels, including the four-jump test at a repeated visit, therefore uses only real contacts. All connections witnessing equivalence at such a level can be taken without hitting labels by the same first-hit argument. This proves collapse to zero height on the selected interval.

For the [finite partition](../../astra63/finite_strips.md#statement), first use real contacts alone, adding both types of virtual contacts as stars at their respective terminal checkpoints. The geometric division into the finite closed rectangles does not require the real contacts to cover the line, as it uses only their order in the original bins. It is the resulting list with both sets of stars that must cover. No virtual contact is used as a rung.
On an isolated trim any short approach directly from an interior rail position to a label would contradict isolation, whether to an actual P pole or to an exit of either type. The crossing required by [the two collars](metric_jump_crossing.md#2-the-two-forbidden-ends) can be real, or a virtual entry to the left or right. In either virtual case its middle tip has an actual short exit to a label of H. Join it in H to the corresponding exterior flank. This route need not be short, but it is used only to connect the collars in the ambient bisection argument. The first short crossing of the paired ends comes from collapse by first arrival at H or the off-rail P sites as in [the proper proof](shared_jump_proper.md#4-a-paired-trim-admits-no-short-third-exit). Apply [the bounded route and one-scale charging](shared_jump_proper.md#5-the-short-route-bound-and-interior-increments) unchanged. Every rung and every activated window used in the resulting traverse is in U except for any legal terminal pole.

## 4. Physical endpoint check

Use [the paired assignment and simultaneous choice](metric_jump_mesh.md#4-one-simple-physical-path). On an occurrence where a virtual contact is selected, use the actual approach to its label. At each extreme checkpoint there is at most **one** such request by its endpoint degree. An active one gives the actual endpoint instead of the old label, omitting that extreme joining neighborhood. Otherwise keep the old endpoint. The left physical label is in A and the right one in B, so in all four cases the endpoints differ. This uses a partition of actual labels, and would need another argument for a partition of incidences through the same label.
For disjointness the choice is made after fixing the endpoint assignment, always with many candidate starts in a small interval and the same **formal** destination. A fixed previously chosen link, real or virtual, cannot meet the open parts of two candidates on such a list. Otherwise the two starts would connect off P via those open portions inside U, at vanishing scaled cost. This yields a prohibited single shortening on P, since the limiting starts are close but distinct. This also works when the labels of the two candidates coincide. A meeting with a longitudinal crossing open rung gives a prohibited exit at that trim. Thus the greedy choice works even for the second of two virtual requests. Keep the original candidate spacing in the mixed-end rule. The assembled transverse path has a nonempty interior since its scaled length exceeds one. Its price lies strictly between a and b by the same savings. This proves (1).

## 5. The price graph of all labels

Put \(M=\max {\cal L}\) on all proper paths in U without the color restriction. For \(0<\epsilon<1/2\), at each real scale
\[
                             C_\epsilon D\le m\le M/2
\]
make an undirected graph on the actual exterior names, joining two whenever their proper prices in U meet \([(1-\epsilon)m,m]\). This graph is **connected**.

Indeed for every cut the transverse maximum is at least \(M/2\). For a path of price M having both ends on the same side, take a third label in the opposite side and connect it through U to a first interior hit on the path. This costs one or more and permits either continuation. At least one is long enough. If the cut is missed at the indicated scale there is thus a high transverse price above m, and all transverse prices are below \((1-\epsilon)m\) or above m. Using (1) at \(a=(1-\epsilon)m\), \(b\) the first high price and \(\eta=\epsilon/4\) contradicts this for large enough coefficient. This proves connectivity, with no factor for the number of labels.
More generally the identical band hits any prescribed cut whose own maximum reaches m, whether or not \(2m\le M\). No conclusion is intended that a spanning tree of such prices has simultaneous realizations.

## 6. A direct obstruction on the exterior

Suppose a nonempty cut has for **every** pair across it genuine exterior prices off U containing the same integer interval \([l,u]\), with \(u-l\ge\gamma u\), \(0<\gamma<1\). If \(u\ge C_\gamma D\), then
\[
                              M<8u .
\]
In fact take a power \(P\in[2u,4u)\), put \(m=P-l\), and apply §5 at tolerance \(\gamma/4\). If \(M\ge8u\), one real transverse price lies in
\[
                       [(1-\gamma/4)m,m]\subseteq[P-u,P-l].
\]
At **that** pair, use the complementary genuine exterior path. The interior and exterior meet only at these two different labels and the result is one simple dyadic cycle. The same argument requires only a transverse maximum of at least \(4u\). It also works at any supplied dyadic P for which the price interval after reflection contains a band of §5. This gives a test for a receiver with many real contacts and a common exterior bank, without a bound on its individual orders of detour.

The [finite controls](metric_jump_check.py) include all two-color cuts on small open tests and actual complements through the common exterior. The mesh itself uses the separate written proofs above.
