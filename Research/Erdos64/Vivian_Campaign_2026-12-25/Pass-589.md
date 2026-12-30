# Pass 589 — Parity visibility through real ordinary passages; localization of the remaining bare prices

30 December 2026 UTC. Mabel has supplied four new written results since the previous checkpoint: [linear ordinary parity count](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/linear_raw_parity.md), [linear omission](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/linear_omission.md), [absolute deletion count](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/absolute_deletion_count.md), and [sparse spine](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/sparse_spine.md). The first is decisive for the transfer below: every proper ordinary raw body and nonbare ordinary slot chain has \(\ge c p\) distinct actual transit prices of **each** parity, where \(p\) is its unrestricted maximum. Its proof uses the same chosen root parity at every advancement, and the cap-reflection test eliminates the predominantly plain descent without assuming the largest length already has the chosen parity. We use this as a written theorem with the named comparison dependencies, not as an independently formalized proof.

The sparse-spine result independently strengthens Pass 588's relative-count transfer to a global circumference criterion for ordinary (unrestricted-parity) counts of nonport observations; the absolute deletion theorem also treats the internal port-pair case without a fictitious exterior. The new argument below transfers to a **chosen parity**, isolating the physical configurations that could defeat such a transfer.

## 1. Interval-hull coverage without simultaneous routing

Let a family of actual simple paths between fixed physical ends, actual simple cycles, or actual disjoint track linkages have its ordinary length set \(A\). In the linkage case use total physical edge count. All paths and cycles are in a dyadic-free graph with the appropriate order comparisons for the ordinary bodies used below.

Call a length \(a\in A\) covered if it has *at least one* actual realization making a full passage through an ordinary nonbare private network \(B\) with price set \(T_B\). Here \(B\) may be a raw body or a nonbare ordinary slot chain as in the new parity theorem; its open interior must have no other incidences in the actual graph under discussion, and after fixing the rest of this realization **every** member of \(T_B\) may be substituted. This explicitly excludes a path meeting only a portion of a network, a deleted site inside the network, an endpoint of the price test in its interior, or a fictitious marker. The criterion can use different physical networks and routes at different realized lengths, even if they are nested, or their routes overlap each other.

For each covered length choose such a witness. Write \(a=t+b\) for its actual length, with \(b\in T_B\), and set
\[
             I_a=t+[\min T_B,\max T_B]\cap\mathbb Z .
\]
The outside part stays fixed as the passage varies. In particular \(a\in I_a\), and \(t+T_B\subset A\). For each desired final parity \(r\) the new parity theorem gives at least \(c p_B\) lengths of that parity in this translated set, with \(p_B=\max T_B\). Also \(|I_a|\le p_B+1\le2p_B\). Thus
\[
                |\{a'\in A\cap I_a:a'\equiv r\pmod2\}|
                               \ge (c/2)|I_a|.                 \tag{1}
\]

Take a greedily decreasing-length disjoint collection of these integer intervals. Every rejected interval meets a selected interval at least as long, so is contained in the selected interval enlarged on both sides by its length minus one. Consequently the union of all intervals has size at most three times the summed sizes of the selected intervals. The actual parity prices counted in the selected intervals are disjoint. With \(k_r\) the number of ordinary lengths of the specified parity, this yields
\[
        \boxed{\quad |\bigcup_{a\ {\rm covered}} I_a|
                       \le (6/c) k_r .
                  \quad}                                      \tag{2}
\]
In particular the number of distinct lengths which **can** be realized through any such private body is \(O(k_r)\), uniformly in the number, prices, overlap, or containment of the separate witnesses. No simultaneous selection of different witnessing routes is made. This also bounds the entire union of their interval hulls, not just those hull points that happen to be attainable.

The same argument applies with all eligible route/network combinations represented in the union, not merely one per covered length: every individual translate has (1), and greedy selection is finite.

There is a complementary simultaneous statement for a **single** actual route which traverses \(m\ge1\) qualifying private nonbare networks with disjoint traversal interiors and independent full menus. Prescribe a parity for each transit so the final parity is \(r\), possible because both parities are available at each. Integer sumset addition within those prescribed parity classes gives \(k_r-1\ge \sum_i(k_i-1)\), with \(k_i\ge c p_i\) the cardinalities for the chosen local parities. Independently, using one actual unit pair in every network produces \(m+1\) consecutive possible total prices, so \(k_r\ge\lfloor(m+1)/2\rfloor\). It follows that
\[
                           \sum_i p_i\le C k_r.               \tag{3}
\]
The fixed outside part never enters a chosen network internally. The result holds for either final parity even if the original maximizing realization has the other parity.

## 2. Consequence for a real rigid deletion and the exterior

Consider the actual full skeleton-pair observation at \(P,y\) used in Pass 588 and Mabel's sparse-spine theorem. Every simple physical realization projects to a simple skeletal route in the surviving opening; an ordinary nonbare real slot used by it admits the full passage substitution. Thus if one parity has count \(k_r\), all length classes admitting a realization through some surviving ordinary nonbare real slot, plus their price hulls, have total size \(O(k_r)\), irrespective of how many different slots witness them.

Let \(u\) count the remaining length classes (those with **no** eligible full-body realization). Then the unrestricted ordinary cardinality \(k\) satisfies
\[
                              k\le C k_r+u.                    \tag{4}
\]
For the solely internal port-pair observation of the marker-free body, or any allowed surviving pair at a deleted port, every such remaining class is realized by a genuine all-bare route. Its length is at most the longest path in the actual bare skeleton after deletion. If the bare subgraph has no path between the prescribed sites, \(u=0\). With a true exterior, uncovered routes may traverse that exterior; do not count it as a fictitious unit. They may still be covered by real ordinary bodies inside the exterior.

In particular Mabel's absolute deletion theorem gives, apart from its single exceptional receiver on a long logical opening of scale \(M\), the following quantitative alternative in the **internal** setting: either the specified parity has \(\Omega(M)\) lengths, or there are \(\Omega(M)\) distinct genuine all-bare path lengths with no nonbare realization, with an actual all-bare path of length \(\Omega(M)\). Indeed \(k\ge c_1M\) and (4) force \(u\ge c_1M-Ck_r\). The alternative works for each permitted pair, with the common exception from the ordinary theorem. It does not infer that the large bare menu is an interval. In the full exterior setting the same ordinary bound gives the alternative (4) with uncovered real exterior routes left explicit.

For any full exterior return visible in a nonport observation, choose a maximum real return path and a collection of mutually disjoint ordinary bodies which it traverses wholly while they lie completely in that exterior. The real in-body linkage witnessing exterior visibility can be held fixed. Thus by (3) the summed maxima of all these actual exterior body passages are \(O(k_r)\). For example use maximal ordinary raw bodies off the ancestor chain of the observation, with no interior overlap; each traversed body is used only between its two ports. If the whole exterior price is macroscopically larger than \(k_r\), every maximum return has to obtain almost all of its length outside those independently variable ordinary bodies. An arbitrary enormous exterior is not silently treated as an ordinary two-deficient body: it can contain the genuine defect and the exposed ancestors.

More generally Mabel's global sparse-spine theorem applies to tests for which \(k_r+u+d+1\) is small on the relevant scale by (4). The new information is the precise nature of the uncovered prices that could prevent applying it to a single chosen parity.

## 3. Visibility of large ordinary bodies in either chosen parity

Use the same actual ordinary hierarchy as Pass 588, with proper rigid observations having a genuine exterior and **nonport** receiver. Suppose a proper ordinary raw body \(B\) of through maximum \(U_B\) is visible in either of the following ways:

* it is incomparable with the observing body \(P\), hence lies wholly in its actual exterior, sharing at most ports; or
* it lies in an actual slot of \(P\) not incident to the deleted receiver.

Then the entire terminal menu of \(B\) can be substituted in a path of the observation. In the exterior, take a real port-to-port exterior return using a full \(B\) passage, possible by the exterior through property and privacy; fix the linkage from the observation ends through this return. In the surviving slot case take a real path through that slot in the actual common block of \(X-y\) and a real through transit of the slot through \(B\). The path uses the whole \(B\). Ancestor/descendant inclusions and actual contacts are precisely those already required in Pass 588. Mabel's linear raw parity theorem therefore implies **both**
\[
                             k_{P,r}\ge c U_B                   \tag{5}
\]
for \(r=0,1\), regardless of the price elsewhere on the witnessing path. The same bound holds for the full menu of an ordinary nonbare slot chain of maximum \(U_B\) visible in these ways. No interval is inferred.

This gives a global localization that does **not** require the unrestricted ordinary cardinality to be small. Fix \(D>0\) and two incomparable ordinary raw bodies \(B_1,B_2\) each of maximum at least \(D\). Every nonport observation with
\[
                                k_{P,r}<cD
\]
must lie at a **common strict ancestor** of both bodies. Indeed it cannot be incomparable with either, and it cannot be equal to or below one body because it would then be incomparable with the other. At an ancestor the real slot containing each body must be incident to the deleted receiver. Hence all such parity-poor observations are on the common ancestor chain, even if their unrestricted ordinary counts are huge, and even if different observations prescribe different parities. If the two bodies belong to separate top trees with no common ancestor, no such nonport observation exists. If the bodies lie in different slots at a shared rigid ancestor there is at most one possible receiver there, the common anchor of those two slots, if any. If there is no common anchor none is possible.

There is a version using two different ordinary nonbare slot chains in one rigid atom \(R\), with maxima at least \(D\). Any qualifying parity-poor observation lies at \(R\) itself or at an ancestor of \(R\). Every strict descendant is in only one slot of \(R\), so sees at least one of the two large slots in its exterior. Any incomparable observation sees both in its exterior. At \(R\) the receiver must meet **both** slots; at a strict proper ancestor its containing slot must be incident to the receiver. One need not find a single large individual raw body in a slot chain: the new parity theorem for the entire ordinary chain provides its own price transfer. The local claim at a marker-free root itself also works for the allowed internal port-pair deletion test, where the surviving full slots lie on actual port-to-port chain paths; it does not purport to give an arbitrary endpoint theorem at that root.

In particular Mabel's stronger [linear omission narrow-decoration consequence](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b056266156753fd92264fa840cbdc1043c03f90/Research/Erdos64/work/astra63/linear_omission.md#3-across-an-opening-and-inside-a-narrow-through-graph) strengthens the narrow-supply theorem to give \(\Omega(b)\) private internal cycles of length \(\Omega(b)\), in addition to the existing \(\Omega(b)\) actual incident slots of maximum \(\Omega(b)\), at an actual narrow-deletion receiver of maximum \(b\), under its stipulated whole-opening narrow-supply hypotheses. Choose two of those ordinary nonbare incident slots for sufficiently large \(b\). All nonport observations lacking \(\Omega(b)\) prices of *either* chosen parity are then confined to that occurrence and its ancestors, pointed toward it by the incident-slot condition. At the narrow node itself only the original common receiver can qualify. Thus a single such macroscopic, highly decorated narrow observation gives a parity-sparse spine at its own scale even if other observations have wide ranges or many lengths of the opposite parity. The statement localizes a substantial regime; it does not assert the existence of that narrow decorated node, or two macroscopic slots, in every minimum.

## 4. Parity visibility of a power fan with genuine variable passages

Mabel's ordinary power-fan lemma takes a rail and mutually private power-length spokes from its hub, allowing repeated feet. In the actual 2-connected block containing the prescribed surviving pair its ordinary length count is linear in the number of spokes. There is a parity version for **variable** spokes: designate those containing a full qualifying ordinary nonbare transit, with all its options available in the real graph. If there are \(f\) such spokes, then
\[
                                k_r\ge c_2 \max(0,f-2)           \tag{6}
\]
for either final parity, even when every original variable transit is small compared with the overall fan scale.

Here is the proof, which does not assume a unit change close to the actual power. In the ordinary visibility argument take the two disjoint approaches from the prescribed ends to the rail together with the hub. If either hits a spoke interior, trim at the union and extend to the indicated hub or rail endpoint, discarding the at most two spokes touched; this is the original argument. If arrivals are at the hub and a rail site, split the remaining variable spokes by the direction from that site. In either one direction all the resulting path prices are distinct, because equality from different feet produces a cycle of twice the larger power; equality at one foot also contradicts dyadic avoidance or simplicity. Keep the direction with more variable spokes, assigning feet exactly at the arrival to just one group.

If the arrivals are two rail sites \(l<r\), partition the remaining spokes into feet at or left of \(l\), strictly between, and at or right of \(r\). The outer groups are nonempty after the standard rail trimming (when there were no discarded spokes; the interior-hit case is already the hub-arrival case). Keep the largest group of variable spokes. For the left group fix one opposite right spoke and vary the left one; for the right group reverse. For the middle group fix a left spoke while varying the middle spoke reached from \(r\) in the leftward direction. These are actual simple paths with distinct prices by the same directional test, each using one of the designated variable spokes in full. The fixed opposite portion and the incoming approaches are outside that spoke except for its prescribed endpoints, by the original privacy and first-hit conditions. The full path has skeleton endpoints and takes any chosen ordinary body along the variable spoke in a single visit; full private substitution is therefore still legitimate. We have obtained at least \((f-2)/3\) distinct actual route lengths with a covered realization. Applying (2) proves (6). This is not a count of possible projected parity assignments with no actual path.

In Pass 588 a relative count-poor node gives a linear private power fan. The clearance proof can select the heavier remaining rail portion weighted only by the variable spokes. Consequently, if a positive fraction of that genuine bank has a full ordinary nonbare transit, the same transfer to later observations or incomparable exterior observations gives a linear number of prices in **each** parity on the earlier bank's scale. At most two spokes are lost at either boundary clearance, and at most a factor two in selecting each portion. A bank consisting mainly of wholly bare power paths is not covered by (6); neither does a variable spoke that would traverse the subsequently deleted receiver qualify. At two unrelated skeleton deletions repeated feet at the second deleted vertex require the separate exceptional-foot treatment, so no new blanket two-deletion parity count is asserted.

## 5. Verification and remaining frontier

Independent finite checks [integer covering and directional-power controls](CheckParityCover589.js) tested 5,000 interval families with 155,340 intervals and 2,500 pairwise-admissible synthetic power fans. [Actual topology controls](CheckParitySpine589.js) checked 42,804 full-body substitutions and 249,804 full-slot substitutions by vertex-disjoint unit-flow on 70 nested physical expansions; 235,254 incomparable-body branch checks and 502,620 same-atom slot pair/incident checks. The controls certify the interval selection, direction-price distinctness and the real visibility geometry on their test instances, not dyadic freedom of the synthetic expansions or the asymptotic parity input.

The two relevant new restrictions are the small covered-price hull (independent of congestion or nested choices) and the parity-sparse localization from two macroscopic independent ordinary networks. The stubborn branches are actual bare-only length classes, large exterior prices not covered by full ordinary passages, and one dominant hierarchy branch with no separated large bodies. A natural next test is to transport the new single-parity descent theorem in the opposite direction along a real exterior hierarchy, splitting a maximum exterior traversal into actual nonplain advances, plain cap movements and its genuine terminal starting graph; the base graph may have additional deficient sites and must be checked, not simply declared an ordinary body. No full ceiling, proof, or counterexample is claimed.
