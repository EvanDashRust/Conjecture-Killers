# Private windows and arms to a shared list on the same path

2 January 2027 UTC. An interval with many short arms to off-path labels can be useful even if all its labels are also used elsewhere. At intermediate scales the middle occurrences give a two-label correction. Failing that, most of the contacts can be used on smaller disjoint windows with the labels made private. We use three successive edit scales, always retaining actual cycle portions.

## 1. Setup

Take H polynomial in the ambient order n, and \(P=H^\xi\) with fixed \(0<\xi<10^{-10}\). Write \(B=10^6\). Thus all host subpower errors are \(P^{o(1)}\), and \(\ln n=O(\ln P)\). Use the [tunable edit](edit_target.md#1-a-tunable-edit) in a simple dyadic-free X with subpower bisection. The large fixed numbers just separate scales. In particular \(H>P^{10^{10}}\).

There is no sequence of simple paths of length at least \(H/P\) and at most \(H P^{o(1)}\), at subpower X distance between the ends, with the following property. All but a vanishing fraction of the path edges are in edge-disjoint windows of positive lengths \(l\le H/P^{180B}\), each of one of two types.

* **Private.** Actual simple options between its tips include the old portion, a unit pair and excess cardinality at least \(l/P^{6B}\). The maximum price is through \(lP^{o(1)}\). Use the [independence convention](edit_prices.md#1-a-test-on-a-cycle).
* **Arms.** There are at least \(l/P^2\) distinct internal positions with arms to labels off the path. Each arm gives two consecutive prices to its label, through \(R=P^{o(1)}\). It misses the path elsewhere. There are at most \(H/P^{500000}\) labels in total, none with more than \(H/P^{10^9}\) arms.

All open arm supports are disjoint, avoid the label set, and avoid all private option supports. The labels also miss the private options. The same vertex can be the end of many arms.

Close as in [the cheap return](edit_prices.md#2-one-path-with-a-cheap-return) using a shortest path, splitting at the visits and taking a minimal interval cover. Pay all windows cut at the ends of the selected intervals and all private windows hit by the corresponding open legs. This costs \(O(P^{o(1)} H/P^{180B})\) old edges in the sum. Delete arms hit in their open support or label by these legs, at cost at most \(P^{o(1)}(1+H/P^{10^9})\) arms summing the charges per leg. Drop any affected arm window falling below half its density requirement, losing at most \(2P^2\) edges per removed arm. Short intervals of length below \(H/P^2\) have negligible total length. As in that proof some longer interval makes a genuine cycle with a vanishing uncovered fraction, retaining at least \(l/(2P^2)\) arms in each arm window.

Maximize the private windows on this cycle simultaneously. Write M for the resulting length, so
\[
                    H/P^2\le M\le H P^{o(1)} .
\]
A private window now of length \(l'\) has excess at least \(l'/P^{7B}\). All savings families there contain zero. The two types together still cover \((1-o(1))M\) edges.

## 2. Three stopping distances

Let D be the largest dyadic through \(4M/5\). For any of
\[
                  a=50,\quad 3000,\quad 10B,\qquad
                       G_a=\lceil M/P^a\rceil
\]
we can shorten until the first length m at most \(D+3G_a\), starting at M or at a previous coarser stop. Then \(2G_a<m-D\le3G_a\), and the edge insertions in this stage cost at most \(2P^{3a+1}\). Indeed take the current order as comparison scale and \(G_a\) as edit cap. Choose the fixed parameter \(\nu>0\) sufficiently small that \(M^\nu\le P\). The order always exceeds \(2M/5\), so the cap exceeds the required lower threshold and the ratio is at least \(M/P^{3a+1}\). Sum the insertions as in [the coarse edit calculation](edit_prices.md#1-a-test-on-a-cycle).

At the first stop \(a=50\), at least \(0.39M\) edges are in whole retained windows. Use the boundary count there with at most \(2P^{151}\) insertions and maximum window length through \(H/P^{180B-o(1)}\). Discard also private windows with any option hit by a new site. That additional charge has the same bound. Either there is at least \(0.18M\) intact private length or at least \(0.18M\) whole arm length.

In the private case go straight to \(a=10B\). The extra drop is \(O(G_{50})=o(M)\), and all insertions together cost at most \(3P^{30B+1}\). So at least \(0.17M\) intact private length survives, with all options. On these families the total excess K is at least \(0.17M/P^{7B}\), and maximum individual width is at most \(H/P^{180B-o(1)}\). The [uneven sum test](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) pays \(m-D\), as its endpoint loss is \(o(G_{10B})\) and total width is at least \(K\gg G_{10B}\). This is forbidden.

In the arm case stay at the first stop. Delete all arms whose open support or label is on a newly occupied site. This costs at most \(2P^{151}(1+H/P^{10^9})\) arms. There are still at least \(M/P^3\) arms from distinct sites of **this** cycle with all their alternatives usable. A whole window retained in reverse has the very same arms. From here on use just the new order around the cycle.

## 3. The successive middle tests

Cut the cycle at an arbitrary starting point into full panels of \(W_0=\lfloor M/P^{1000}\rfloor\) edges with a possible shorter remainder. Discard arms on the remainder. For \(0\le t<100000\) split each current panel into \(\lceil P\rceil\) full subpanels of length \(W_{t+1}=\lfloor W_t/\lceil P\rceil\rfloor\), losing a final piece shorter than \(\lceil P\rceil\) each time. Throughout delete arms at division points. These losses together cost at most \(W_0+P^{101002}=o(M/P^3)\) arms. Uniformly at \(u=1000+t\),
\[
                          W_t\sim M/P^u.
\]
Only a fixed number of levels is used.

Within each current panel call a surviving position middle if its label occurs in earlier **and** later subpanels of that same panel. Write \(T=m-D\) at the first stop. If the total number of middle positions at this level is at least \(M/P^4\), at least \(\frac12 M/(P^4 W_t)\) current panels have at least \(4W_t/P^5\) middle positions. This follows by bounding the total number of panels by \(M/W_t\).

In each such panel, after excluding any \(P^{300000}\) labels we lose at most \(P^{300000}H/P^{10^9}=o(W_t/P^5)\) positions, including all middle positions of excluded labels. All other middle positions stay middle. We can use a bound \(2 W_t/P^6\) in one subpanel by pigeonhole. Thus the [two-label construction](colored_savings.md#4-obtaining-the-offers-from-interior-occurrences) applies, with \(W=W_t\) and \(R=P^{o(1)}\). We have
\[
                   2G_{50}<T\le3G_{50},\qquad
                       T/W_t\asymp P^{u-50}.
\]
In particular the ratio is between \(P^{100}\) and \(P^{110000}\). The supply of panels exceeds \(\lceil(T/W_t)P^{13}\rceil\), so [the integer batches](colored_savings.md#3-the-integer-batches) give T. The panel paths meet at most at adjacent endpoints, with disjoint arm interiors and no repeated label. This shortens the actual cycle to D, a contradiction.

Thus there are fewer than \(M/P^4\) middle positions per level. Remove them before going to the next level. At each step all remaining positions of any one label in a panel are now in at most two subpanels. After all levels we have at least \(M/(2P^3)\) positions left. Each label occurs in at most
\[
                  2^{100000}\lceil M/W_0\rceil\le P^{1001}
\]
final panels, regardless of its number of original arms. This multiplicity is counted **before** any choice of a private destination for a label.

## 4. The finer stop after little branching

Go to \(a=3000\). The extra decrease is \(O(M/P^{50})\) and there are at most \(2P^{9001}\) extra insertions. Keep only whole final panels retained on this cycle, dropping all arms hit at their labels or off-cycle sites. This loses at most
\[
        O\big(M/P^{50} + P^{9001}(1+W_{100000}+H/P^{10^9})\big)
                     =o(M/P^3)
\]
arms. Thus at least \(M/(3P^3)\) remain. Assign each label to a retained panel where its count is largest, dropping it in all others. At least \(M/(3P^{1004})\) arms remain. In each panel retain at least a \(1/(\lceil4R\rceil+2)\) fraction of its tips with coordinate separation greater than \(4R\), using one residue. There are still at least \(M/P^{1006}\) retained tips.

Use both prices at each retained arm. At one fixed choice of price per arm both signed maps \(i\mapsto i\pm p_i\) are injective on each label by spacing. The [ordinary star count](../../astra63/signed_star_count.md#1-statement) bounds the count of tips in each panel by \(O(K_i+h_i)\), where \(h_i\) counts its remaining labels and \(K_i\) counts the excess of ordinary panel-end prices. Moreover every such path is no longer than the old panel. Each used label gives one turn costing at most \(2R\). Its two tips each omit one incident panel edge. No tip allows a second turn, and both panel ends use their original edge. Thus for j turns the omitted edges form j intervals, each between distinct tips separated by more than \(4R\). This holds for both price choices, and a single turn using either price supplies a unit pair. Include the unchanged panel.

The total label count is at most \(H/P^{500000}\), negligible compared with the tip count. Hence \(K=\sum K_i\ge M/P^{1007}\) eventually, using just panels supporting a turn. Their savings families have gcd one, maximum individual width at most \(W_{100000}\), and aggregate width between K and M. They can all be varied independently since each remaining label belongs to only one panel. The endpoint loss in uneven filling is at most \(12W_{100000}M/K=o(G_{3000})\), and \(G_{3000}=o(K)\). We again obtain exactly \(m-D\) in savings on the current cycle. This proves §1.

[Checks](mixed_savings_check.py) and [receipt](mixed_savings_check.txt) test the hierarchy, the last label assignment and the exponent separations. No whole-arm result presumes that a small graph with these hypotheses exists.
