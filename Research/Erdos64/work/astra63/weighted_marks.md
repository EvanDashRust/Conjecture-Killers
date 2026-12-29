# A weighted packing and a cut for arbitrary marked ears

Here is a way to avoid taking a monotone subsequence of an entire ear family at once. The price is that the reference object is a packing which may use many rims. The first result is topological. Its application uses [the original-core bound](core_rims.md), including the prior analytic and computational dependencies. It does not give an unrestricted ceiling.

## The topological assertion

Let G be a finite simple graph made 3-connected by one missing edge st, and mark an arbitrary set T of vertices. Take \(u\ge 2\), \(D=u^8\), \(F=u^9\), with u an even integer. Give an edge xy weight
\[
                    1+\tfrac D2({\bf1}_T(x)+{\bf1}_T(y)).
\]
A cycle C thus has weight \(|C|+D|T\cap V(C)|\). Among families of simple cycles of weight at least F, allowing repeated use of vertices, maximize
\[
        S-2F\sum_x(\mu_x-1)_+,\qquad
        S=\sum_C w(C),\quad \mu_x=\#\{C:x\in V(C)\}.
\]
Break ties by fewer members. Repeated copies cannot improve the objective, since \(1+D<2F\). Suppose the optimum is nonempty. Let B contain all sites used at least twice and s,t. Let A consist of the remaining used sites.

**Claim.** In \(G-B\), every family of vertex-disjoint A-ears with at least one marked vertex in the open interior of each ear has size
\[
                             O(S/u^5).                          \tag{1}
\]
The constant is absolute. Each ear must have two distinct tips in A and otherwise miss A. In fact after deleting \(O(S/u^5)\) sites from G, including B, the return core on the surviving A sites misses T. This follows from (1) and [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3) for paths visiting a designated set, as in [the earlier transfer](marker_free_centers.md#one-actual-cycle-from-a-persistent-return-core). Delete the transversal and also \(A\cap T\), of size at most \(S/D\). A surviving return visiting T would contain such an ear.

Only large u needs proof since the total number of tips is at most S. The number of rims is at most \(S/F\). Total occurrences at repeated sites are at most \(S/F\) since \(\mu\le2(\mu-1)\) there and the optimum is positive. Thus \(|B|=O(S/F)\).

## Accounting for splitting

In every operation below keep old occurrences formally separate until all modifications have been specified. Their identification can split a resulting closed walk at repeated old sites into simple cycles, or a digon along two copies of an edge. Every piece after a nontrivial split meets an originally repeated site. A short piece of weight below F meeting an originally repeated site can be discarded for free in the comparison. Indeed losing a of the original \(\mu\ge2\) occurrences at one site saves \(2F\min(a,\mu-1)\ge Fa\). Each discarded piece needs just one such lost occurrence, and the parts have disjoint occurrence sets. Digons have weight at most \(2(1+D)<F\) for large u. Any newly added occurrence at a possibly occupied site will be charged \(2F\) separately. This is conservative even if some old occurrences at that site are removed. We never allow a new digon off the repeated sites.

## Nonlocal ears

Call an ear nonlocal if its tips lie on different rims, or on one rim at shorter cyclic weight distance greater than \(3F\). Any disjoint collection of such marked ears has size
\[
                         O(S F/D^2).                            \tag{2}
\]
Partition the rims into disjoint consecutive bins of weight diameter at most \(D/8\), charging a step which would overflow once and starting the next bin after it. There are \(O(S/D)\) bins. The number of bins within cyclic distance F of any one on its rim is \(O(F/D)\), by the same rejected-step count on the two arcs. This also holds when a single large edge forces a break. Distance between bins is minimum distance over their sites.

Sample each bin independently with probability \(cD/F\) for a sufficiently small absolute c. Keep sampled bins with no other sampled bin at distance less than F on their rim. The ends of every nonlocal ear have simultaneous survival probability at least \((cD/F)^2/2\) by the union bound, since their bins are not in conflict. The expected number of retained bins is \(O(S/F)\).

The multigraph on surviving bins from the retained ears must be a forest. A circuit, including a parallel pair, would permit deleting one short tip interval per visited bin and inserting its ears. Retained arcs and new ears close into cycles before identification. A new ear contributes at least D since its marked vertex is internal. Every complementary arc between different visited bins has weight at least F. On a rim with only one visited bin the complementary arc has weight at least \(F-D/8\). Thus every changed cycle before identification has weight at least F and the total weight strictly increases. No new repeated use is required. The accounting above resolves all later splits. Taking expectations proves (2).

## Local windows and separation

Assign each remaining ear to a window on its own rim. Rims of weight at most \(100F\) form one window each. For larger rims use consecutive start intervals of diameter at most F, assigning to the interval containing the first tip along a shorter oriented arc of weight at most \(3F\). Orient the rim once and choose the first tip accordingly. Enlarge each start interval by \(8F\) on each side to give its window. Every assigned tip is at distance greater than \(3F\) from every site of that rim outside its window. The total number of windows is \(O(S/F)\). A bounded number of colors suffices to make same-color windows disjoint, since the start intervals can be formed by the same greedy cut and at most a constant number then meet any arc of weight \(40F\). We prove the count for one such class at a time.

Contract the open interior of each assigned ear in this class to one site \(z_i\), used for separation only. These interiors are nonempty, connected and disjoint. Remove B and all rim edges. Treat every remaining A site and every \(z_i\) as terminals. The window name of an A site is the unique window containing it, or an extra name 0 if outside all windows. Each \(z_i\) has its own assigned window name. Consider paths between different names with at least one end \(z_i\) and open interiors free of terminals.

A disjoint packing of these paths has size \(O(SF/D^2)\). For an end \(z_i\) lift to the corresponding contact, then follow the ear to one of its tips so as to pass through the marked vertex. A contact equal to the mark permits either tip. At an ordinary terminal end keep that A site. The lifted paths are nonlocal marked ears. A tip chosen by the extension could coincide with an A endpoint of another path. Each lifted path has at most two such introduced tips and at most one ordinary endpoint; each tip and each ordinary endpoint occur only once in their respective lists. Thinning the conflict graph therefore loses at most a factor four. Apply (2).

There is also a vertex transversal of order \(O(SF/D^2)\) for these paths in the contracted graph. Here are details since only one of the endpoints has to be in the distinguished class. Give each vertex capacity one and fractionally pack the paths. Independently divide the names into two sides by fair bits, retaining paths oriented from a distinguished site on the first side to a terminal of the second. Each has probability at least \(1/4\). At fixed sides these are source-to-sink paths with no internal terminal, so their fractional value is bounded by the preceding integral packing bound by vertex-capacitated flow. Direct all edges out of the sources and into the sinks, deleting the other terminals and using both directions only at internal sites. Consequently fractional covers of the same order exist by finite linear programming duality.

To round a cover c delete sites of value at least \(1/12\). On surviving nonterminals let \(\delta(x)\) be the least sum of c along a path from a surviving \(z_i\) with no other terminal, including both endpoints. Use infinity if absent. At a uniform real radius \(r\in[1/8,1/4]\) delete each nonterminal with \(\delta(x)-c(x)<r\le\delta(x)\). This costs at most eight times the cover weight in expectation. Along any surviving nonterminal path from a distinguished site the distances stay below r, since a first crossing would have been removed. Moreover all nearest source names there equal the original name. Two different names meeting at a site or edge with distances below r would give a path of weight below one between those names by concatenating and simplifying. The same argument covers the first or last edge to a terminal, whose weight is below \(1/12\). Direct terminal edges of incompatible names are impossible after the first deletion. This proves the transversal.

Keep each cut A site or ordinary cut vertex as a separate label. A cut \(z_i\) represents a **single connected label group**, namely that ear's open interior. Retain B as singleton labels too. Delete ears meeting the cut at an endpoint or their contracted interior from the list being counted, losing \(O(SF/D^2)\) ears. In the original graph, a path from a surviving listed interior to A, missing labels and A internally, must end in that window. Also a path between two different windows' listed interiors with no label or A visit is impossible. Indeed project such a path and split at all intermediate distinguished terminals. Every successive pair must have equal names. Removed ears' open interiors are retained as ordinary resources if their contracted site was not cut. The total number of label groups is \(O(SF/D^2)\), and the groups are pairwise disjoint.

## One nested chain per window

Work inside one window, in its linear order (cut an entire short rim arbitrarily). The number of marked ears in an increasing subsequence of right ends ordered by left ends is \(O(F/D)\). Indeed [the overlapping-cluster construction of Pass 400](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-400.md) replaces disjoint intervals of that window and uses at least a quarter of the subsequence. The total weight removed is at most \(100F\). If more than \(100F/D\) marks are inserted this improves the objective on the one rim, without increasing any repeated occupancy. The argument also works when the entire short rim is one window.

Writing \(p_W\) for the number still listed in this window, take a decreasing subsequence of size \(r_W\ge c(D/F)p_W\) by the elementary increasing/decreasing rank bound. These are the nested rungs with orders
\[
                a_1,\ldots,a_{r_W},b_{r_W},\ldots,b_1 .
\]
Only this chain per window is used below. Small windows with at most two rungs in the selected chain can be dropped at a cost \(O(F/D)\) ears each. Put the **open interior** of each outermost rung into one additional connected label group. Reindex the remaining rungs \(1,\ldots,r\). Their tips are not labels. Their interiors are disjoint from every label group. The number of groups remains \(O(SF/D^2)\).

Each window has at most \(O(F/D)\) exceptional indices after which the remaining rungs have private access to the label groups, in the following precise sense. There is a selection of at least \((r-O(F/D))/13\) indices with an access from the a-tip to one label per index. Each access uses only its own rung and vertices off all rims and all other selected rungs until its final label contact. Open supports are disjoint from one another, even across the windows of this class.

Here is a verification with the [nested-rung construction](marker_free_centers.md#nested-ears-with-marked-interiors). Retain the rim and chain in this window. The outer cap is the complement of \([a_1,b_1]\) on the rim, the inner cap the open interval between the tips of the last rung. Use the same coordinates on rungs, rails and caps as in that construction. For resources use the components off all rim sites, all retained rung sites in all windows and all label groups. Also allow single extra edges between sites of the retained structure. Only resources incident to a retained **open rung** are needed. For these, ignore label contacts in forming the coordinate interval. Every other contact on a rim lies on the same rim inside this window. Contacts on retained rungs in other windows are impossible by the preceding separation. Thus these resources are private between windows. A singleton contact coordinate can be included as a short interval.

For resource intervals of size at least eight, greedily select longest disjoint integer intervals. Their total size covers at least a third of the union by the standard enlargement argument. For all selected intervals strictly interior to the index range, apply the two-track construction simultaneously. On each, one track uses the extreme resource contacts and the other switches through at least the interval size minus three of its marked rungs. Joining the unchanged portions gives one simple rim, even for swapped pairings. The total weight removed is at most \(100F\). Hence the total size of such intervals is \(O(F/D)\).

At most two selected intervals are not strictly interior. For each, an interval of size k yields at least \(k-5\) marked internal rungs by switching along a rail between the two extreme contacts, omitting one switch if parity requires. Two details ensure that the cost is still local.

* If an extreme contact lies on the outer cap, it lies **in this window**. Join it through the resource to the other contact, then switch back toward the outer tips. End at \(b_1\) if the outer contact precedes \(a_1\) in the window order, and at \(a_1\) if it follows \(b_1\). A contact in the inner cap may first use its end portion to the last rung. A contact inside a rung uses just one side of that rung. The entire replaced old arc is in the window and contains all rail sites used in the replacement. Choosing the parity of the number of intermediate switches ensures the indicated final side. This gives a single-rim improvement if \((k-5)D>100F\).
* Otherwise close the resource by the switching path inside \([a_1,b_1]\). If \((k-5)D>102F\), this gives an eligible extra cycle. Bypass the entire inner region on the old rim using the **reserved outermost rung**. Its open interior is a label group, so was unavailable to the new cycle. All old rim sites used in the new cycle disappear from the bypassed arc. At most \(100F\) weight is removed and at most F further weight is lost if the old repaired rim is now too short. Thus this too would improve the objective.

Consequently \(O(F/D)\) indices meet any large resource interval. Also omit six indices at each end.

At every remaining marked interior vertex apply the three-fan argument of [short resources](marker_free_centers.md#short-resources), stopping at all rim sites, the other retained rungs and all labels. Demand the two original tips as ends by starting with both half-rungs and augmenting a vertex-capacitated flow by one. No arm uses the added marker, since both marker ends are stopping sites. If the third foot is a label, obtain an access from the a-tip by following the rung and the final part of that arm after its last hit of the rung. No other retained rung or rim site is used. Otherwise the third foot lies on a rail or a nearby rung, since every nonlabel resource leaving that rung has its other nonlabel contacts within six index positions. As in the quoted proof, extend to the corresponding rail tip if necessary and make a same-rail ear through the marked vertex. Every thirteenth such index in a common residue class can be used simultaneously with disjoint windows, with no extra repeated site. This inserts the marks into a single rim at total removed weight at most \(100F\). Therefore only \(O(F/D)\) indices can have this second outcome. Select a largest residue class modulo 13 of the label-access indices. The same short-resource bound gives the required disjointness. For a resource ending at a label this uses just its contacts **before** the label. A second use of that resource by a different surviving index would put both rung coordinates in the same short interval.

## Simultaneous label exchange

In each selected access list group consecutive entries in blocks of \(\lceil200F/D\rceil\), leaving one short remainder. Discard any block whose closed rail spans on either side contain an original label vertex. This costs \(O(SF/D^2)\) blocks in all. The spans are disjoint in each rim order and windows of this class are disjoint. The total number of repeated occurrences in B is already \(O(S/F)\), and every other singleton label has at most one occurrence. The nonsingleton label groups have no rim site.

In one remaining block reserve the first and last rung. Use the accesses at the second and penultimate indices. Between them weave an even number of all remaining rungs in order, losing at most one to parity. The two bin turns are now simply rail subpaths in this block. This gives an actual connection between label groups with weight at least \((\lceil200F/D\rceil-5)D\) from the internal marked rungs alone. Its open part avoids every label group. All the selected connections are disjoint off the groups, including when they use different blocks in the same window.

There can be no circuit in their multigraph on the groups. Otherwise take one, including a loop or parallel pair if present. At each visited group join the two actual contacts by a simple internal path, trivial at a shared contact. Each group is used once. The result is a genuine simple cycle, with any extra repeated occupancy confined to the singleton labels. The group interiors which came from contracted or reserved rungs are genuine, disjoint and off the old rims. They need not be contracted in this exchange.

Repair the old rims simultaneously by removing the two tip intervals of each participating block and inserting its two reserved rungs. Splitting at original repeated sites is legitimate as before. Each affected old component before splitting uses a reserved rung. Thus per participating block at most \(2F\) can be lost to uncharged short components, at most \(100F\) could be lost to removed rim weight **per affected window**, and at most \(4F\) pays for additional label occurrences. Even one participating block contributes weight exceeding \(106F\) for sufficiently large u. This contradicts maximality. The number of complete surviving blocks is therefore at most the number of label groups.

Summing including the remainders and omitted indices gives
\[
               \sum_W r_W=O\big((F/D)\,S F/D^2\big),\qquad
               \sum_W p_W=O\big((F/D)^2 S F/D^2\big)
                             =O(S/u^5).
\]
The bounded number of window colors, the nonlocal ears and cut losses obey the same bound. This proves (1).

## Application to high logical degree

Use an opening at the maximum logical circumference M, in the ordinary comparison setting of [the original-core theorem](core_rims.md). Fix \(\Delta\) and mark the vertices of degree above \(\Delta\) in the opening. Put \(L=\lceil\log_2(2M)\rceil\). For every even
\[
                           L^{9000}\le u\le M^{1/9}               \tag{3}
\]
and all sufficiently large M there is an actual simple logical cycle with j sites, b of them marked, such that
\[
                 b\ge j/u^4,\qquad j+u^8 b\ge u^9 .
\]
In particular \(b\ge u/2\). The upper size of the cycle is only \(j\le M\). There is no claim here that these high sites have already produced a dense bank in the specific two-rail geometry.

To verify the use of the original-core argument, the following many-rim version of its **starting comparison** is enough. Suppose there are actual simple cycles of total logical length m, sharing sites only in a set H containing the two marker ends, with
\[
       |H|+\text{total visits to H}=o(m/L^{8192}).
\]
Suppose each cycle has length at least \(L^{4096}\), and that the return core on their sites outside H in \(G-H\) has maximum degree at most \(\Delta\). These conditions are impossible along a sequence with \(M\to\infty\). Indeed use this family in the initial comparison instead of C. The charged score is at least \(m-o(m)\): there are at most two external edges per H visit. Every segment between H visits is direct or runs through the specified core. Every H-free starting cycle is eligible. The new optimizing packing therefore has total length \(m'\gtrsim m\) by the score estimate. The remaining uses of the old starting length are the bounds \(Z=1+|H|L\) for power openings, the negligible short-test damage and \(m'/(D'(\log_2 D')^6)\gg |H|\) for ladders at dyadic scales \(D'\le L^{4096}\). They all hold since \(m'\gtrsim m\) and \(m\ge L^{4096}\) with \(m/L^{8192}\to\infty\) from the two markers. All logical paths and physical prices are still capped relative to the **original M**, never relative to \(m'\). No upper bound on the number of original cycles is needed. The folding tests omit the other surviving packed sites and therefore remain strictly smaller in order. This is a change only to the initialization of [the proof](core_rims.md#optimize-against-the-original-core).

If the displayed conclusion fails, apply the topological result with \(D=u^8,F=u^9\). The longest logical cycle is eligible by (3). On its maximizing family of total length m, absence of the asserted conclusion gives \(S\le(1+u^4)m\). Each rim therefore has length at least \(u^9/(1+u^4)\ge u^5/2\), individually using the same inequality. By (1) and the hitting set conclusion remove a set H of \(O(m/u)\) vertices including all repeated sites, the markers, the marked A sites and the transversal. The total number of visits to H is \(O(m/u)\) as well since only previously repeated sites can incur an additional cost. Every remaining site in the return core on the surviving packing has degree at most \(\Delta\) even in G. This is precisely the excluded many-rim initial comparison. The proof by contrary sequences is uniform in (3).

The two bounds on b allow a trade-off absent from a one-time monotone subsequence. For instance the smallest u in (3), rounded up to an even integer, gives a cycle of inverse-logarithmic marked density relative to M with at least order \(L^{9000}\) marks. Such a cycle could itself be only polylogarithmic in M. The simultaneous much larger order of marks \(M/\log^c M\) has not been proved.

## Verification boundary

Run `python -B check_weighted_marks.py` and compare [the control receipt](check_weighted_marks.txt). The finite controls cover the signs of the repeated-site charge, the color-cut separation, the marked-interval order tests and the growth exponents. These controls do not certify the asymptotic dependencies or settle the unrestricted problem.
