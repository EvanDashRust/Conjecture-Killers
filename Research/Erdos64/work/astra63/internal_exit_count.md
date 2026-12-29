# Long returns with a third exit from the open interior

29 December 2026 UTC. This gives the quantitative cost of cutting the middle of a family of approaches to a paired rail. It requires the [two physical templates](finite_strips.md#the-two-real-templates-on-an-isolated-paired-region), with the same avoidance for **all** the paths used in the estimates. The endpoint-exit version with further rail visits is treated by [the separate last-step argument](long_same_rail.md).

## Estimate

Use disjoint rails A,B on P, of joint length less than the gap g, oriented oppositely. The terminal maximum is p and the circumference at most \(2p\). Use the inversion test (1) of [guided activations](guided_activations.md). Each record consists of a proper P-ear on A of length \(q_i\ge T\), from \(x_i\) to \(v_i\), and a third path from an **internal** site of the ear to \(y_i\) on B of length at most \(C q_i\). This third path meets the ear only at the first site and P only at the last site. Records are mutually disjoint except at the \(y_i\), and avoid all other parts of the two templates.

There is a guide rung of cost at most \(Cq_i\) with A tip within \(Cq_i\) of \(x_i\), and the list of different guides has multiplicity at most two at each B site. They can be used for order tests without any further disjointness. Let \(C\ge1\) be fixed.

The number of records is
\[
                             O_C(p T^{-1/10}).                   \tag{1}
\]

Use a scale \(D\le q_i<2D\), \(D=2^jT\), taking T large. We have \(D\le p\) by insertion of a single ear on P. The A span is at most \(q_i\), by the gap. For spans below \(D^{9/10}\), take a maximal subfamily with disjoint closed spans. They all install on P, so number at most \(p/D\). Each covers \(O(D^{9/10})\) starts of rejected or selected records by intersection with its span. This proves the desired bill at the scale for these records.

Bin both tips of every remaining ear by consecutive A intervals of \(\lfloor D^{9/10}/4\rfloor\) sites, taking the earlier tip first. Each bin meets \(O(D^{1/10})\) possible partner bins since the span is at most \(2D\). There are \(O(pD^{-4/5})\) ordered bin pairs. Pairs with fewer than \(D^{1/2}\) records in each account for \(O(pD^{-3/10})\) records.

## Travelling from either side of a large group

In a larger group choose at least \(D^{1/4}\) records in monotone order between the two bins by Erdős–Szekeres. Use a middle record j of this list, and let y denote its actual third exit. It offers a short rung of price \(O_C(D)\) by a part of its own ear and the third path, with a guide of the required cost and proximity.

The group offers a passage from A to y of price \(\Omega(D^{5/4})\), with **all** its A visits in its bin pair. Its initial A site can be the least of the A visits or the greatest, as needed. To start at the least, take the monotone list from the smallest tip in the first bin up to j in that order. Travel the first ear across, then use the second bin to reach the next ear, return on that ear, continue on the first bin to the third and so on. All bin segments on the first bin run in increasing order. The second bin segments all follow the same direction within that bin, even if decreasing. There is no repeated vertex. At ear j continue only to its third path and follow that to y. Every A visit is at least the initial position. To start at the greatest, order instead from the largest tip in the second bin up to j. This works since j is a middle record in either tip order. In both constructions we use \(\Omega(D^{1/4})\) full ears before j.

Group centers at the short A tips are within \(O_C(D)\) of every contact in their respective groups. Select greedily, excluding all other groups with centers at distance at most \(1000(C+1)D\) from each selected center. Each exclusion neighborhood costs \(O_C(D)\) records, by distinctness of their starts. By inversion on the short rungs the selected y's are weakly increasing. They have multiplicity at most four. Indeed among five at one y the three middle guides are different by the separation. One differs in B tip from y, contradicting the inversion test against one of the two extreme short rungs. This is [the guided order proof](guided_activations.md#selecting-costly-alternatives-with-moving-scales).

Split into four lists with strict y order and in each pair consecutive groups. On the A-only template enter the first passage of a pair from the least side of its A visits and emerge from the other passage at the greatest side of its A visits, joining on B between the two y sites. The support windows on A of different selected groups are disjoint, as are the B turns of different pairs. All individual passages are private away from the two rails. Thus this is one simple installation in each list, bounding the total number of paired groups by \(O(p D^{-5/4})\).

A leftover group's passage individually costs at most \(2p\). Indeed use its least-side version. If that is the outside end of A in P, approach there from the corresponding terminal and from y continue along B toward the other terminal. If it is the inside end of A, close through the middle P interval between the rails, using the portion of B on its inside and approaching the least-side start along A. These are a terminal path and a simple cycle, respectively. No unwanted visit to A occurs before the specified tip. Thus even with leftover groups the count is \(O(pD^{-5/4})\), paying \(O_C(pD^{-1/4})\) records. This proves (1) by the geometric sums over D.

The estimate uses neither the ratio of q to the price of a longest path in a containing component nor a bound on the number of third paths at one B site. The circumstance that the last exit is in an ear interior permits the two orientations of the long passage. No simultaneous use of those two orientations is implied.
