# Bare stations at many off-path receivers under sublinear interval width

31 December 2026 UTC. This uses the [interpolation with bookends](bookend_interpolation.md) and [shared power rails](shared_power_rails.md#a-crossing-lemma-for-groups). The bare turns have price two. They need not give a unit difference, so the physical location of one independent unit is retained throughout.

## 1. The path test

Let \(n\to\infty\). Take a physical unit path P of length \(O(n)\). At distinct stations choose one bare edge each to an off-path label; all edges are distinct and outside P. There are \(h=o(n)\) such labels and each occurs at \(o(n)\) stations uniformly. A turn through one label visits it just once to connect two stations there. Suppose the possible lengths between the ends of P using the path and those edges, added to either of **two fixed consecutive external costs**, are contained in one integer menu of longest consecutive width \(w=o(n)\). This requires a real simultaneous extension for both costs for every tested traversal. Then there are \(o(n)\) stations.

All statements below apply if a transversal of cut slots splits P into a bounded number of segments with \(O(n)\) total physical length, using one segment with linear many stations, allowing an external unit with the rest held fixed. Requiring this input only on the particular segment used in the proof is sufficient.

## 2. Group counting inside an interval

Take a physical interval of P of length b. Assign some labels to it and keep just their stations there. The menu A of simple paths between its ends using this subsystem, including the unchanged path, is contained in \([0,3b+2]\): it uses at most b rail edges and the visits to labels consume distinct station incidences. With t stations assigned and a labels, we have
\[
                       |A|-1\ \ge\ c(t-4a).                    \tag{1}
\]
In a group with stations \(x_1<x_2<x_3\), the individual savings are \(s_{ij}=x_j-x_i-2\), giving \(s_{12}+s_{23}-s_{13}=-2\). Thus any menu with at least one group of three has difference gcd one or two.

Here are details for (1), without needing the initial rail to be longest in its ambient graph. Keep one parity of station coordinates with at least t/2 occurrences, then omit each retained group with fewer than three sites. At least \(t/2-2a\) remain. Any same-hub tree distance is two and hence no greater than the gap between these retained tips. Use the [all-bare full-arm argument](shared_power_rails.md#full-arms-at-a-center) on these groups, as follows.

For any collection of the groups mark all their sites. At a cut between consecutive positions, keep each group meeting both sides. Use one site on its smaller side as anchor and all stations on its larger side as the counted ends. Separate the two orientations. These joins have the same power price two, disjoint supports across groups, and the star tree at a group has the required distances among its counted tips. Thus the [grouped crossing estimate](shared_power_rails.md#a-crossing-lemma-for-groups) charges all marks of straddling groups to a constant times the subproblem price count. These are ordinary traversals of the interval between its two ends.

In any nonempty such subsystem the difference gcd is at most two by the identity above. The diameter is at least a fixed multiple of its number of marks: for a group of span d use the saving \(d-2\ge d/2\) since \(d\ge4\), then take disjoint closed spans greedily in decreasing order. Their triple enlargements cover every mark, and the selections can be substituted together. Thus the diameter divided by any common divisor of differences bounds the number of marks up to a fixed constant. Apply the [median and residue argument](power_ear_count.md#the-two-halves) cutting at a median marked position. Indeed the straddling groups are removed whole, the remaining groups on the two sides then add with independent owners, and the cut charge is negligible in a supposed first violation with small enough coefficient. In that proof the possible inclusion of one side inside the stabilizer is excluded by the just-proved normalized diameter bound, and otherwise the Kneser calculation is unchanged. The nonempty excess is at least one. This gives (1). All mark choices in this argument bound the full menu as well.

For any disjoint intervals on the path of lengths at most B, assign each label to at most one interval. Their menus add on a genuine path with the other portions held fixed. Omit groups of at most two sites in their assigned interval and keep the rest; these omissions lose at most \(2h\) stations. The remaining interval menus with at least one retained label each have gcd one or two. Separately for each gcd, translate to minimum zero, divide by that gcd and apply [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test). Their summed excess cardinality is \(O(B+w+1)\). Indeed if this sum K were a sufficiently large multiple of \(B+w+1\), the normalized hull width W is at least K, each normalized summand has width at most \(3B+2\), and the interval loss at either end is at most \(12(3B+2)W/K+1\). On multiplying back, the genuine progression so obtained gives a whole consecutive interval of width above w with the one external unit, even in the step-two case. Equation (1) proves the uniform bound
\[
                  \#\{\text{assigned stations}\}=O(B+w+h+1).    \tag{2}
\]


## 3. Producing bin menus with independent choices

Suppose there are at least \(\delta n\) stations for fixed \(\delta>0\). Fix a sufficiently large integer L in terms of \(\delta\) and the path-length bound. Let k be a sufficiently large fixed integer after L. Partition the sites of P consecutively into bins of \(B=\lceil n/k\rceil\) sites each, allowing a last shorter one. Each bin has L subbins in order, of sizes at most \(\lceil B/L\rceil\). Empty ones can be ignored. There are \(O(k)\) bins.

For each label take its highest subbin load anywhere. The sum of these loads is \(O(B/L+w+h+1)\) by (2), since each label may be assigned separately to such a subbin. In every bin individually omit, for each label, its stations in its first occupied subbin and its last two occupied subbins in that bin. Over all bins this costs
\[
                          O(k)(B/L+w+h+1).
\]
For fixed L sufficiently large and then fixed k this loses at most half the stations for all large n.

Consequently \(\Omega_\delta(k)\) bins retain \(\Omega_\delta(B)\) stations each, with constants also allowed to depend on the path bound. In each such bin one can fix four subbins in increasing order such that at least \(\xi B\) retained stations x in the second have their label also in the first, third and fourth of these four subbins. Use pigeonhole on the at most \(L^4\) choices, referring back to the full original station list for their companions. Here \(\xi>0\) is independent of k. Choose one label per rich bin as a guard, distinct over the bins. This is possible since loads are \(o(n)=o(B)\), and there are only boundedly many bins at fixed k. Reserve one occurrence a in the first subbin and one b in the third of its bin for each guard, then remove every guard label from **all other roles** everywhere. Every rich bin still has at least \(\xi B/2\) candidate x's.

For each label occurring at candidates in a rich bin choose one common anchor y in its fourth subbin. When the label is available to this bin we can take either the direct turn from x to y, or a turn from a to b, followed by the rail back to x and then the turn from x to y. Both give paths between the bin ends with straight flanks, because \(a<x<b<y\) and the labels are distinct. If the fixed bin length is l, these prices are
\[
                 l+x-y+2,\qquad l+a+b-x-y+4 .
\]
In particular their difference is \(2x-a-b-2\). If A denotes the bin's actual price menu after designation of its labels, then for any two available candidates x and x' there,
\[
                             2(x-x')\in 2(A-A).                 \tag{3}
\]
Only separate choices of the two paths are used. The guard label is unchanged. The two candidates may use the same receiver.

Choose four rich bins as possible bookends. Independently for every non-guard label, assign it with probability \(1/8\) to each of these four, and distribute the remaining half uniformly over the other rich bins. Thus every bin gets a positive probability depending only on k and the fixed data. We assume enough rich bins; k may be taken as large as needed. In any rich bin choose one class of labels assigned there and include the reserved guard there.

With probability \(1-o(1)\) each possible bookend keeps \(\Omega_\xi(B)\) candidates. Its expected count is at least \(\xi B/16\); its variance is at most the sum of squared loads, \(o(B^2)\). For each such bin the [grouped crossing estimate](shared_power_rails.md#a-crossing-lemma-for-groups) across the cut between the second and fourth chosen subbins gives \(\Omega_\xi(B)\) ordinary prices. Thin the x sites to one parity, use the fixed fourth-subbin anchor per label and keep the guard out of this particular test. The y sites used are different across the labels. There is no requirement for two labels to be separated by more than one rail edge.


In every other rich bin at least \(\theta B\) integer differences of original candidate coordinates each have at least \(\theta B\) ordered representations for some \(\theta>0\) depending only on \(\xi\). Indeed there are at least \((\xi B/2)^2\) pairs, fewer than \(2B\) differences, and at most B representations per difference. For a fixed popular difference, each label is in \(o(B)\) of these pairs by the load bound. Thus one can greedily keep a diverging number of pairs with mutually disjoint label sets. Each pair survives assignment with at least the square of the bin probability, even if its two sites use the same label. This gives survival probability \(1-o(1)\) per difference, uniformly. The expected number lost is \(o(B)\), so with probability \(1-o(1)\) a positive fraction of all these differences survive. This does not require every single difference to survive. Choose a joint assignment working for every rich bin, of which there are only boundedly many at fixed k. By (3), each ordinary rich bin has
\[
                          |2(A-A)|\ge\theta B/2                 \tag{4}
\]
with the coefficient independent of k. It also has a group with at least three stations, since one surviving label supplies its four original occurrences. Its difference gcd is one or two.

## 4. Interpolation

From the ordinary rich bins keep at least half with one common gcd g. Choose two of the possible bookends, retaining a largest residue class modulo g from each of their actual ordinary menus. Fixed choices suffice everywhere else. Translate all used menus to minimum zero and divide by g. Each is bounded by \(3B+2\), the two end menus are dense with a fixed coefficient by §3, and the interior menus have gcd one with (4) unchanged. Apply [bookend interpolation §2](bookend_interpolation.md#2-full-central-interval) with scale B. The number of selected interior bins grows at least linearly in k, and the width of each normalized menu is at least a fixed positive fraction of B by (4). The endpoint losses are \(O_{\delta,L}(B)\) with coefficient independent of k. Thus for sufficiently large fixed k the normalized sum contains an integer interval of width at least B. These designated end and interior menus need not occur in this order on P: all their actual choices add independently. On multiplying back, using the fixed exterior unit gives a consecutive interval longer than w for sufficiently large n. This contradiction proves §1.

## 5. Application with a nonbare reserve

In the [sparse terminal setting](receiver_escalation.md#1-statement) consider the combined station problem, allowing each station a single chosen bare or nonbare slot into one off-path label. Retain a positive fraction of the original path with total cost \(O(n)\) by cutting at the bounded number of large slots as in that note. Suppose there are \(\Omega(n)\) nonbare stations, with a set of \(o(n)\) actual off-path labels overall. Then the bare stations cannot include a linear subfamily whose maximum individual label load is \(o(n)\).

Indeed, from the original nonbare list find two stations at distance \(o(n)\) in logical coordinates with the same label. This holds by adding consecutive gaps for each label separately, with total \(o(n^2)\) over all labels. Their turn gives a fixed reserve with two consecutive prices, by using the unit change of a genuine nonbare slot. It replaces only \(o(n)\) stations of the original path. Drop all uses of its one off-path label from the diffuse bare family, a loss \(o(n)\). Outside the skipped interval one of the two sides has a linear number of the remaining bare stations. Split there at slots above w and retain one linear part. A fixed physical realization on it has length \(O(n)\) by [the path charge](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root). All its simple substitutions under §1 can use either exterior realization separately. One may fix every exterior slot not touched by this operation, even a large slot. Thus §1 gives the assertion. This step requires neither that the reserve's price is small nor that the nonbare arms are themselves diffuse.


Together with [the diffuse nonbare exclusion](offpath_tightness.md), this gives an upper bound \(n/2+o(n)\) on the combined number of stations whenever all the surviving station slot maxima are \(o(n)\) uniformly and there are n logical path sites. To see the concentration step, pass to a subsequence where the nonbare count is either \(o(n)\) or \(\Omega(n)\). In the former case the bare two-image estimate alone applies to all but \(o(n)\) stations. In the latter, both types admit no linear diffuse list. Hence for every fixed \(\epsilon>0\) a bounded number of labels carry all but at most \(\epsilon n\) stations, by retaining successively the highest-load labels. Indeed if not, a diverging number of leading labels can be removed on a subsequence leaving at least \(\epsilon n\) stations, now at \(o(n)\) maximum load. Keep these boundedly many labels. Apply [the all-power comparison](receiver_power_scales.md#2-density-at-every-price-scale) separately on the boundedly many paths cut at large slots, assigning **every** kept label the same bound equal to the highest retained slot maximum, or one. Their summed budgets are \(o(n)\), and each slot offers a power by the pole comparison there. It gives \(n/2+o(n)\) on this list; the full physical site count of the held paths is \(n+o(n)\). Send \(\epsilon\) to zero.

The conclusion uses off-path receivers. The interpolation does not legalize approaching a label through a site already used on the exterior of that same template.
