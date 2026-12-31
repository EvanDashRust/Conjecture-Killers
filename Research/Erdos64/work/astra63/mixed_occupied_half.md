# A half bound including bare edges to occupied receivers

31 December 2026 UTC. This combines [occupied nonbare tightness](occupied_tightness.md), [off-path tightness](offpath_tightness.md), [bare stations with an external unit](bare_bookend_stations.md#1-the-path-test) and the [simultaneous power test](receiver_power_scales.md). The new issue is an unbounded number of **occupied bare** destinations alongside nonbare slots of unbounded prices. We will not require a unit change on a bare arm.

## 1. Result

Use an ordinary derivation strictly below the one-defect minimum N, with maximum opened logical circumference M tending to infinity and original menu width \(w=o(M)\). In a simple rigid opening take a logical terminal path P of \(n=\Theta(M)\) sites, omitting its incoming marker. At distinct sites x of P select one logical edge not on P to a receiving label y from a set Y of \(h=o(n)\) actual sites, disjoint from all the starts. Labels can lie either on or off P. Bare edges of price one are allowed. Assume each nonbare edge offers a power price at most \(o(n)\) uniformly. Then
\[
                          \#\{\text{selected stations}\}
                                        \le n/2+o(n).              \tag{1}
\]
The extra price condition holds after \(o(n)\) omissions at the [lowest macroscopic opening](arm_access_consequences.md#1-uniformly-small-nonbare-bills). The same bound holds on a subinterval of linear size with that interval's site count on the right. For the latter, keep the original terminal path and simply restrict the starts throughout. All fixed exterior alterations still give genuine terminal paths.

Only the half bound is claimed here. The proof does not assert that all but a negligible share of the bare stations use a bounded number of labels.

## 2. Two tests with a fixed exterior

A piece of P will always have a fixed lift. Split at every P slot of maximum larger than w when needed. These are boundedly many by [width rank](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root), and the remaining physical pieces, counted in sites, have total size \(n+O(w)\). The constant number of possible large steps **outside** a tested piece does not matter.

The first test is the following application of [bare stations with an external unit](bare_bookend_stations.md#1-the-path-test). If a replacement of P keeps an interval of old starts on one contiguous held portion, possibly in reverse order, while their labels are off the new path, and a fixed exterior nonbare slot can vary through a unit pair, then those bare starts number \(o(n)\) whenever their receiving loads are uniformly \(o(n)\). Indeed a contrary linear list has a linear portion after the bounded splits. Its held physical length is \(O(n)\). Arbitrary simple substitutions on the portion by the station edges and the off-path labels extend with either exterior cost, because the labels miss the entire new path and the used supports are private. All such prices lift to the initial menu at a common translation. In using a chosen pivot station as part of the new path, remove all stations at its label from this test. The removal costs \(o(n)\) for a diffuse pivot label, meaning one of a list with uniformly \(o(n)\) loads.

The second test is local to an interval I preserved with an **independent exterior consecutive run of diverging width**. Suppose we have a list of bare station edges with both endpoints in I whose logical spans are uniformly \(o(n)\). Then the list has size \(o(n)\). This test does not require small loads.

For a proof, remove straddlers at the bounded splits above, losing \(o(n)\) starts by the span bound. In physical coordinates every remaining span is \(o(n)\) too, since the total nonbare price on the held pieces is \(O(w)\). Split into bins of \(B=o(n)\) physical sites with B tending to infinity much faster than the largest remaining span. A random shift of the bin boundaries discards \(o(n)\) starts whose edges leave their bins. One can trim the bins to logical endpoints without losing any edge whose two ends are in the same bin.

The ordinary price menu of the paths in a bin, including the original path and using only the indicated bare chords, has excess cardinality at least c times its number of starts. This is [the fixed-price change bound](short_path_changes.md#1-bounded-changes-at-distinct-positions) after separating directions. Indeed a station edge not on P cannot join consecutive logical sites of P in a simple skeleton, so its price one differs from the span. The bin diameter is at most its number of physical sites, since no new vertex is used. The sum of those diameters is \(O(n)\). All the bin choices concatenate independently with the exterior run.

For any fixed G the starts in bins with difference gcd above G therefore total \(O(n/G)\), ignoring empty bins. If the list were linear, for G sufficiently large some single \(g\le G\) would account for linearly many starts along a subsequence. Translate each of these menus to minimum zero and divide by g. The summed excess is linear and their individual diameters are \(O(B)=o(n)\). By [uneven addition](uneven_sumsets.md#an-uneven-sumset-test) their sum contains a consecutive interval of linear width. Multiplying back gives a progression of step g. The independent exterior run supplies the missing residues and gives width \(\Omega(n)\) in the original menu, a contradiction. Thus the second test holds, including when the common gcd is greater than two.

## 3. A bracket and an exposed set

Fix one label v away from an interval X of P, possibly off P itself. Suppose four or more nonbare stations into v occur in X. Take their first two and last two positions in order,
\[
                            a_1<a_2<b_2<b_1 .
\]
Consider any diffuse bare list with starts strictly between \(a_2,b_2\) whose labels are different from v. We show that the starts in this list whose labels are **outside X** have size \(o(n)\).

First, off-P labels cost \(o(n)\) starts by the first test of §2. If v is off P, replace the gap from \(a_1\) to \(a_2\) by their two arms via v. If v is on P before X, replace the interval from v to \(a_2\) by the single slot. If after X, use the single slot from \(b_2\) to v. These changes leave the whole interior of the bracket intact and a real exterior unit free.

Reflecting as needed, the remaining contrary case has linearly many starts targeting sites after X. Use the following tests. All orders in them are in original P order.

* If v is on P after X, its substitution from \(b_2\) exposes every such start with target strictly before v. By §2 the number is \(o(n)\). In this case keep only targets strictly after v.
* Choose a remaining station x with median target y, so linearly many other tested targets are strictly before y by diffuseness. They all lie after X and, in the case just treated, strictly after v. We expose the ones before x and those after x in separate layouts.

For the earlier starts use the single bare pivot \(x\to y\). If v is off P or after X, go first to \(a_1\), take the two slots via v to \(a_2\) and continue to x. The possible on-path v was in the omitted open interval from x to y, so it is not visited twice. If v is before X, take the prefix to v and its slot to \(a_2\) instead. Continue after y along P. All these earlier starts remain on the section from \(a_2\) to x. Their labels strictly between X and y are off the new path, and none equals v.

For the later starts, if v is off P go to \(a_1\) and over v to \(b_2\). If v is before X, go to v and over its slot to \(b_2\). In either case go backward from \(b_2\) to x and take the bare pivot to y, then finish on P. If v is after X, go instead to \(a_1\), take its slot to v, return backward along P to x, and take the bare pivot to y. This last route is simple because \(a_1<x<v<y\). All tested later starts lie on the reversed portion, and their labels are skipped, in the last case because they lie strictly between v and y. The forward and backward tests each leave a nonbare exterior unit independent of the held portion. The first test of §2 contradicts a linear size on either, proving the assertion. No monotonicity of the diffuse labels was assumed.

## 4. Separating finitely many labels from a diffuse list

Suppose (1) fails by a fixed positive fraction on a sequence. We allow arbitrarily small fixed fractional losses, smaller in total than that excess. Rank the receiver loads of the entire list in decreasing order. Pass to a subsequence so every fixed rank divided by n has a limit. The limiting series has sum at most one. Choose a fixed index l with small limiting tail. Up to an arbitrarily small further fractional loss, the stations now split into those at the first l labels, called the fixed list, and a diffuse list using none of those labels. Indeed discard ranks between l and a sufficiently slowly diverging index to which the partial sums are still approximated by their limits. The later loads are uniformly sublinear. By [occupied tightness](occupied_tightness.md#1-statement-and-the-independent-menu-test) and [off-path tightness](offpath_tightness.md#1-statement), the diffuse nonbare stations number \(o(n)\). Discard them. All diffuse stations are now bare.

Fix a slowly diverging threshold \(D\ge2\) with \(hD=o(n)\). A station is called large for this argument when it is nonbare of true maximum above D. These stations are all in the fixed list. Their actual menus contain consecutive runs of uniformly diverging widths by [the fixed-run theorem](linear_consecutive.md). The runs can have arbitrary initial costs. We will use just one at a time on a real exterior. The other stations all have power prices at most D, taking price one for a bare edge.

Cut the original path at the boundedly many fixed labels on it, omitting those sites as starts. In each resulting interval and for each of the l fixed labels, if there are at least four large stations at that label, take the closed bracket between its second and penultimate such starts. Otherwise omit all its large stations there. Outside its own bracket omit the first and last large stations of that label there. These omissions cost only \(O_l(1)\).

Each such bracket has an exterior run available independently, as in the first substitutions of §3. For v before the interval use \(v\to a_2\), for v after it use \(b_2\to v\), and for v off P use the slots from \(a_1\) and \(a_2\) to v as a turn. Vary one large station slot in this exterior. No diffuse bare chord with both ends in the bracket uses a fixed label. Thus by the second test of §2 a uniformly sublinear span list of such chords is negligible. Since there are boundedly many brackets, for any fixed tolerance there is a \(\delta>0\) such that **in all these brackets together**, chords from the diffuse list having both ends in any one bracket and logical span below \(\delta n\) cost at most that tolerance times n for all sufficiently large graphs. Otherwise diagonalize to a contrary list of uniformly sublinear spans. Discard those short chords.

Now cut P into a bounded number of smaller intervals of logical length below \(\delta n\), respecting the preceding bracket boundaries and the fixed-label cuts. Boundary sites can be omitted at bounded cost. In each small interval X, for each fixed label with four or more large starts in X, take again the bracket between its second and penultimate large starts there. Drop the remaining large starts outside their own new brackets at a bounded total cost. Every new bracket lies in its corresponding old bracket. If a diffuse station lies in such a new bracket, its target must be outside X: otherwise both ends lie in the old bracket and the discarded short-span case applies. By §3 these diffuse stations have total size \(o(n)\). We may drop all of them. The four stations used to define a bracket always remain available in the graph regardless of their omission from the final count.

The union of the new brackets and its complement have boundedly many intervals. Within the union **only the fixed list** remains. Outside it **every station has power price at most D**. These are separate assertions; no large price has been assigned as the common budget for the entire diffuse set.

## 5. The half estimate

Split these intervals at the boundedly many above-w path slots as in §2, keeping one physical realization of the remaining portions. For fixed-list intervals use the same bound \(D_*=o(n)\) for the chosen powers of every fixed label. With at most l labels there the summed budget is \(o(n)\). On every complementary interval use D for all labels, again with summed budget \(hD=o(n)\). Apply [the simultaneous power test](receiver_power_scales.md#2-density-at-every-price-scale) separately on each interval, with parameter four. In particular this permits labels that occur on the interval itself. Each count is at most half the number of physical sites plus \(o(n)\). Only boundedly many intervals are used, and their physical site counts sum to at most \(n+O(w)\). The result contradicts the supposed excess after choosing the fixed losses sufficiently small. This proves (1).

[Small checks](check_mixed_half.py) and [receipt](check_mixed_half.txt) test finite parts of the argument. The limiting statements and graph comparisons are written arguments.
