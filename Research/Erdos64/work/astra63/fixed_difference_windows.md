# A single fixed difference below the square-root scale

Use the hypotheses on the host, packing and long three-socket arms of [physical intervals](physical_intervals.md#three-sockets). Write x for a source, z for its long target, U,V for their distinct \(D/128\)-site bins, D the dyadic floor of the long maximum, \(L=\log_2(2D)\). As in [power-scale returns](power_returns.md), each x has a short return to y outside V. The short tips form a matching. All options are simple paths internally off A, private across records off A, allowed to meet **their own** long arm. Targets z need not be private. Let E denote the nonempty set of offered short prices and \(B=\max E\) for a record.

**Theorem.** Fix positive integers \(J,K,f\), put \(a=J+K+100\). Suppose
\[
     B\le \sqrt D/L^{10^{15}a},\qquad f\in E-E
\]
and either x,y are on different packing paths, or
\[
                  \operatorname{dist}_A(x,y)-\min E\ge B/L^K.       \tag{1}
\]
Then the number of these records at D is less than \(m/L^J\) eventually. The bound holds for any fixed finite list of positive differences, on increasing J by one. In particular any fixed power saving below \(\sqrt D\) suffices in place of the displayed logarithmic saving.

There is no restriction on the location of the two short prices, or on f dividing a power of two. The short prices need not be constant across the family. This is a written asymptotic implication, using the earlier comparisons and computational inputs. The constants in this note are deliberately generous. For the case of unit or two-unit changes see also [the two-exit proof](two_exits_full.md).

## Placement of a grid

Apply the [partner test](physical_intervals.md#bringing-the-circumference-down-to-the-arm-scale) to all long arms, losing \(O(mLD^{-4/5})\) records. They now have ordinary successive gaps, including from zero, \(o(D/L^j)\) for every fixed j. Each has f consecutive prices starting at some \(p_i\), by [consecutive lengths](consecutive.md) in its inner piece. This is also valid for \(f=1\). The number of ordered pairs U,V is \(O(mL/D)\).

In a list in one ordered pair, take a common dyadic floor H of \(2D-p_i\), costing \(O(L)\) choices. List by increasing x. Targets z are weakly decreasing by reversal. Use the [65-position selection](off_packing_fold.md#an-unlocated-run-with-a-variable-connector), either the extreme entries if their combined source and target span s is at least \(16H\), or two of the 65 with \(s\le H/4\) otherwise. We keep a positive fraction strictly between them. This applies to any diverging sublist with the same floor.

We use the following slightly more tolerant version. For these end arms it suffices to have a physical connector, **including the target turn**, whose prices have gaps at most f between extremes \(t_0,t_1\) with, for some fixed c and \(W=D/L^c\),
\[
             t_1-t_0\ge W,\qquad t_0\le s+o(W),\qquad t_1\ge s-o(W).
                                                                    \tag{2}
\]
We may take \(c\ge1\). The connector must work with every pair of end prices as a single simple cycle. Write \(b_0,b_1\) for the second arm's extremes. If \(H\le W/8\), then \(t_1\ge W\ge (2D-p_i)+(2D-b_1)\) by the common floor, with i the first arm. Otherwise the small-span selection gives \(t_0+b_0\le H\), and the large-span selection gives \(t_1\ge4H\). In all cases \(t_0+b_0<D\) since \(s\le D/64\). The unlocated-run rule at that link now gives D, \(2D\) or \(4D\). It uses \(b_0=o(W)\) and the second arm's gaps \(o(W)\). In particular one need not compare the initial gap with a very short straight segment.

We shall obtain (2) from sums of independent menus containing zero, by adding gains or subtracting savings from a straight route. For a common difference gcd dividing f, [uneven sums](uneven_sumsets.md) give a grid of step at most f throughout the sum hull except for an end loss \(O_f(M^2)\) when every menu has width at most M. Indeed the total width is at most M times the sum of excess cardinalities. If the total width is \(\gg W\) and the end loss is \(o(W)\), this proves (2). Menus can have negative elements. We can restrict to any one common gcd class, keeping the straight option on all others.

## A window calculation allowing detours through a second region

Here is a local test. In one ordered U,V and one H class suppose at least \(D/L^b\) records, for a fixed integer \(b\ge10\), have assigned detours from their x sites to different sites to the right in U. All detour tips are distinct. Permit detours off U to visit auxiliary regions disjoint from U,V. Require the detours private from one another, from the two bins internally and from all other records' long arms off U,V, across all choices. Only one detour or the long arm of its own record is needed at a time.

Suppose the detour spans lie in \([t,2t)\), with \(1\le t\le D/L^{1000b}\). With \(1\le P\le\sqrt D/L^{10^6 b}\), require maxima in \([P,8P]\), a pair of prices at difference f, and one price \(d_i\) per detour with
\[
                   |s_i-d_i|\ge\max(t,P)/L^b                     \tag{3}
\]
where \(s_i\) is its own span. Then the list is impossible. The assertion works with the order reversed as well.

Use the end selection above, dropping candidates within \(3t\) of either chosen source on the intervening segment. There are still \(\gtrsim D/L^b\) entries. Partition into windows of \(4t\) sites, taking t integral, with the better of two half-window offsets and truncating at the ends. Each assigned detour has both tips in one window for at least one offset. Keep windows with at least \(t/L^{2b}\) such entries each, so there are \(\gtrsim D/(tL^b)\) windows. In each, some cut between consecutive sites is crossed by \(\gtrsim t/L^{2b}\) of them by summing the spans.

Use savings S in a window from just the straight segment, the single detours on this cut with their price alternatives, and the ordinary reversal using two strictly interlacing detours on this cut. The width is \(O(t+P)\), at least \(\max(t,P)/L^b\), and the gcd divides f. This is why auxiliary visits to the packing are harmless here. We never use a nonnegative-savings inference on a detour through a different region. These sets are physically independent across windows.

If \(t\le P\), the direct end loss \(O_f(P^2)\) suffices against total width \(\gtrsim D/L^{2b}\), giving (2) with \(c=10b\). For \(t>P\), order the cut entries by their left tips x and mark successive new right-tip minima. For each unmarked i use an earlier minimum j, writing y for right tips. The two single savings and the reversal saving R at the chosen prices give
\[
       (y_i-x_i-d_i)+(y_j-x_j-d_j)-R=2(y_j-x_i),\quad
       R=x_i-x_j+y_i-y_j-d_i-d_j .
\]
The signatures strictly decrease on the unmarked entries. At the marked entries the spans decrease strictly, so a given single saving has multiplicity at most \(8P\). All these values are counted by \(3S-S\) since \(0\in S\). Thus
\[
                           |3S-S|\gtrsim t/(P L^{2b}).
\]
If unmarked entries are at least half, P can be dropped from the denominator.

When \(tP\le D/L^{30b}\) use the first bound. Otherwise, if every cut list has at least half unmarked, use the second. In either case take the largest gcd class, translate, divide by its gcd and apply the [packet calculation](power_returns.md#two-calculations-about-sums) with width \(O(t)\). The end loss is \(O_f(tP L^{4b})\) or \(O_f(t L^{4b})\), respectively, including the packet logarithms. There are many more windows than the \(O(\log L)\) packet size, and after dropping a last partial packet the width lower bound still totals \(\gtrsim D/L^{2b}\). This gives (2) with \(c=10b\).

Finally take a cut list with more than half marked and \(tP>D/L^{30b}\). **Change the end arms** to the 65-position selection on this marked list. It has size \(\gtrsim t/L^{2b}\), with \(t\gg P L^{10b}\) by the bound on P. Pair consecutive intervening marked entries. Drop pairs with either tip gap exceeding \(L^{4b}\), keeping \(\gtrsim t/L^{2b}\) pairs since the gap sums are at most \(4t\) on either side. Here \(P>L^{970b}\) by the upper bound on t. The straight source path ends on the left of the cut, freeing the right side completely. On each retained left gap use zero gain or the two detours and their right gap. The gains have maximum at least P by taking both maxima, width \(O(P)\), and gcd dividing f. The opposite order makes the right gaps disjoint. The total width on a largest gcd class is \(\gtrsim tP/L^{2b}\), with direct end loss \(O_f(P^2)\). This gives (2) with \(c=40b\). The arguments used only the assigned detours and the two chosen end arms. This proves the local test.

## Separation on the long scale

Suppose there are \(m/L^J\) records. Put \(b_*=10^6a\) and \(R=\lceil L^{10b_*}\rceil\). For \(B\le 10R\) the [fixed-difference test](split_prices.md#fixed-difference-at-a-variable-price) with \(J+2\) already applies. Use the remaining family after the partner discard. Retain a common dyadic floor P of B and a common H, at cost \(O(L^2)\).

For distances at most \(T=D/L^{10^4a}\) on one packing path, discard sources within \(3T\) of an original bin end, losing \(O(mT/D)\) by privacy. If a constant fraction is left in the near case, take one direction and a dyadic span floor t and group by U,V. Some group has at least \(D/L^a\) records for large D. Apply the local test with \(b=a\) to the original short returns. Condition (3) follows from (1) for \(t\le4P\) and from \(\min E<2P\) for larger t.

In the remaining distant case split each original bin into subbins of \(\lfloor D/L^{20000a}\rfloor\) sites with a possible shorter last part. Every record meets three distinct subbins at x,y,z. Color subbins independently red, blue, white and keep a constant fraction with those colors in that order. We have \(\gtrsim m/L^{J+2}\) entries, and the number of ordered red and white pairs is
\[
                        O(mL^{b_*/10}/D)
\]
by subdivision. We need only the white **subbin** for a target turn. Divide each subbin into intervals of \(u=\lfloor D/L^{10^6 b_*}\rfloor\) sites and each of those into tiny bins of R sites, permitting short final parts. All red intervals are inside the red subbins. There are \(O(m/R)\) tiny bins, using \(h=O(m/D)\) as in the original arm count.

## Converting repeated arrivals into near detours

Call a red u-interval and a blue tiny bin heavy if at least three short returns join them. Suppose a constant fraction of the distant records occur in heavy pairs. For each such blue bin choose one heavy pair and three records of that pair. There are at least \(m/L^{11b_*}\) triples eventually, by the matching condition. For a triple write \(x_1<x_2<x_3\) and let \(y_i\) be the corresponding blue tips. Use **actual maxima** \(B_i\) of the short returns. For each \(i<j\) the two returns and the blue turn form one detour from \(x_i\) to \(x_j\). Its maximum minus its span is
\[
             h_{ij}= B_i+B_j+|y_i-y_j|-(x_j-x_i).
\]
By the triangle inequality
\[
                         h_{12}+h_{23}-h_{13}\ge2 B_2\ge2P .
\]
Hence some pair has \(|h_{ij}|\ge 2P/3\). Keep that detour, with its price alternatives, and assign it to the original long record at its **left** tip. Its maximum lies in \([2P,5P]\) since \(R<P\), and it retains a difference f by varying one of its two short returns. If its span is greater than \(10P\), the absolute discrepancy is at least half that span. Thus (3) holds with the same P, its dyadic span floor t and \(b=20b_*\).

Group by red and white subbin pair and t. Some group has at least \(D/L^{20b_*}\) representatives. Use the local test with that b, the red and white subbins as the two intervals, and the blue tiny bins as the auxiliary regions. Here \(t\le u\), and the theorem's upper price bound more than covers \(10^6 b\). All representative sources and detour tips are from separate triples. The blue visits are private, disjoint from the source and target intervals, and occur internally only in the detours. A used long arm never needs either short return of its triple. The contradiction handles heavy pairs.

## Sparse arrivals

Now each blue tiny bin used by the remaining edges has at most two arrivals from any one red u-interval. On the red and blue tiny bins make a simple bipartite graph Z of short returns, losing a factor at most two. Designate one incident record at each occupied red bin and set its edge aside. This costs \(O(m/R)\). All designated long arms miss the remaining short paths off the packing, because an intersection was allowed only at the same record.

Use the [dense-subgraph selection](bounded_remote.md#sparse-pairs-and-the-test-for-a-dense-subgraph) with \(k=\lfloor\sqrt R\rfloor\), choosing a minimum-order induced F at each step while there are at least \(2k\) times the current order in edges. The minimum degree exceeds k, connectivity is at least \(\lfloor k/10\rfloor\), and vertex expansion is \(\gtrsim1/\log^2(2|F|)\).

For \(|F|<D^{3000}\) take any red bin X and two incident edges to distinct blue bins. After deleting the whole red u-interval of X the blue ends have a simple connection of \(O(L^3)\) edges, by [the moderate-order diameter proof](bounded_remote.md#moderate-order-f). It uses at most two lost neighbors per survivor here. Lift that route and the two X edges with the actual turns. Between the two tips on X, use the straight gap or this detour with all its choices. Its gain menu contains zero, has maximum at least P by taking maxima, width \(O(P L^3)\), and gcd dividing f. It visits no white bin and no other site of the red u-interval outside X. Retain this system and X's designated record. Delete just its \(O(L^3)\) bins including X from the available graph, removing \(O(R L^3)\) edges.

For \(|F|\ge D^{3000}\) delete the whole F. We give the details of the cost estimate below. The total such bill is \(o(m/L^{J+2})\). The final remainder also has \(O(km/R)=o(m/L^{J+2})\) edges. Thus there are at least \(m/L^{11b_*}\) moderate systems eventually. Group by red u-interval and white target subbin of the designated record, at most \(O(m L^{b_*/10}/u)\) possibilities. One group has at least \(u/L^{20b_*}\) entries. At its 65-position ends take the designated long arms. Each intervening X is wholly between their sources. All detours for this group use private other bins outside this red interval and off the target turn. Hence all gain menus on a largest gcd class apply independently to the straight segment. Total width is \(\gtrsim uP/L^{20b_*}\) and direct end loss is \(O_f(P^2L^6)\), so (2) holds with \(c=2\cdot10^6 b_*\). In particular there is no need to use every detour at a costly price to reach the grid.

### Cost of very large deletions

Use [the protected-bin construction](unit_bin_core.md#reserves-in-a-putative-large-f) and the [logical two-stem version](split_prices.md#distant-tips) with parameter \(R_*=\max(D,\lceil\log_2(2|F|)\rceil)\). We record why the variable prices cause no difficulty.

* The pruning, protected sites, paths and exclusions are on **logical bins**. The degree cap is R, and a logical step including a turn costs \(O(R_*)\) physically since \(B<2P\le D\). A protected edge with two disjoint logical stems to fresh reserves gives a change f at fixed contacts, at cost \(O(R_*^{15})\) or less. The stems omit that edge. As in the cited construction this supplies \(R_*^{100}\) private systems, leaving all but \(O(R_*^{321})\) bins of F available and protected after deleting reserves and system bins and pruning.
* Two remaining protected red bins with designated long targets in the same white subbin would provide one route with f consecutive prices, using both arms and the actual white turn. This meets the logical graph only at its red end bins and the two designated short edges were set aside. Join those bins to fresh reserves by disjoint logical stems, using the same rank-two test without an edge exclusion. The [single-cycle assembly](bounded_remote.md#very-large-f) with \(M_*=R_*^{20}\) uses \(100M_*\) independent changes of f, the special route and fresh padding. Each padding step costs \(O(R_*^4)\), the initial cost is \(O(M_* R_*^{15})\), and the chosen power is between \(2M_*^3\) and \(4M_*^3\). A deficit between \(28M_*\) and \(30M_*\) is corrected first modulo f using the run, then by the f changes. All reserves visited are distinct apart from the single closure. Thus there is no such repetition.
* Write N' for the total number of bins of the deleted large pieces. In each there are at least \(k|F|/(4R)\) remaining protected red bins. As in [the cluster count](bounded_remote.md#paying-for-all-very-large-deletions-at-once) group each F into disjoint tree clusters of at most \(1+R^6\) bins, \(O(N'/R^5)\) clusters in total. A connector in a cluster now costs \(O(R^6(P+R))=o(D)\). At most one designated arm per cluster and white subbin occurs by the previous step. Every simple cycle in this bipartite graph has length \(O(L)\) by [three-socket amplification](physical_intervals.md#three-sockets), using one connector per cluster and actual white turns. Its number of edges is therefore \(O(L)\) times its order. It follows that
\[
                    kN'/R\lesssim L(N'/R^5+mL^{b_*/10}/D).
\]
Absorb the first term. The deleted-edge bill \(RN'\) is \(o(m/L^{J+2})\), as asserted.

This finishes the theorem. The only place that demanded a quantitative shortfall at nearby tips was (3) in the window test. At distant tips the three-record identity provides the requisite absolute value, even with growing and unrelated prices. A nearly neutral family on the same path and a family with no fixed difference remain separate questions. [Finite controls](check_fixed_difference_windows.py) · [receipt](check_fixed_difference_windows.txt). The integer lemmas `span_total`, `three_detours` and `either_run` in [TwoSpectrumParity.lean](TwoSpectrumParity.lean) passed standalone Lean 4.34.1, 4.33.1 and 4.36.0. The [pinned report](residue_lean.txt) lists their axioms. The first accepts endpoint errors up to a sixty-fourth of W and the second assumes the triangle inequality on the turn costs. The third allows the roles of the two arms to be interchanged when the connector covers twice its lower cost plus both arm minima. No formal graph verification is claimed.
