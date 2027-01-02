# A minimum two-path clock fills a dyadic deficit in a distant rigid skeleton

2 January 2027 UTC. We use a local form of [the two-cap operation](expander_ladder_slab.md#4-opening-a-cycle-through-both-caps). At a minimum pair of paths the durations of **all** stations are short when near pairs survive one deletion cheaply. This permits the two-track replacement on small disjoint time intervals. The two new local paths may exchange tracks. Their union still belongs to a single cycle through the two prescribed sites. Minimality then gives nonnegative changes at every interval.

## 1. The geometric price test

Consider simple 3-connected graphs T of order at most n. Each link has a positive integer weight through \(n^{o(1)}\). Use the corresponding weighted distance. We allow one omitted marker e with its ends at subpower distance, giving it weight one. All assertions below are along a sequence as \(n\to\infty\). Assume the following.

* The nonmarker links have true physical realizations of their weights, private off the actual T sites. Choices for different links on a simple cycle avoiding e lift simultaneously to one true simple cycle. On each **marked** link there are also two genuine options of consecutive prices at most \(n^{o(1)}\), with the same privacy. Each price is at least its link weight. Every such lifted cycle is dyadic-free.
* A subpath of a fixed sufficiently large number of links of any simple T cycle can reach a marked link or e along a chain of simple T cycles overlapping successively at edges, the first overlapping the subpath, with subpower total weight. The cost can be zero if the subpath already meets a mark or e. Uniform bounds are understood. This is the [local marking property](shared_rigid_marks.md#3-marks-within-short-distance), using only generation and embedded loss there.
* After deleting up to two T sites, any two surviving sites originally at weighted distance \(n^{o(1)}\) have new weighted distance \(n^{o(1)}\) when both were originally at least \(n^\alpha\) from the ends of e, for any fixed \(\alpha>0\). If there is no marker omit the last qualification. This condition concerns every such sequence, equivalently a uniform subpower bound at each prescribed subpower initial allowance and fixed \(\alpha\).

Then
\[
                    \boxed{\operatorname{diam}_T T=n^{o(1)}}.    \tag{1}
\]
This does **not** assume an upper bound on the maximum degree. Section 7 applies the local distance condition to ordinary bodies of subpower degree. Prices, weights and clock times are different throughout. In particular every physical option, even an unused one, is subject to the stated privacy of slot interiors.

## 2. Reaching a price just below a power

Suppose instead that the diameter reaches \(n^\beta\) on a subsequence, with \(0<\beta\le1\) fixed. Choose a site u with distance at least \(n^\beta/3\) from both marker ends, using a diameter pair. With no marker use one end of a diameter. From u follow a weighted geodesic of length at least \(n^\beta/3\). Fix a power of two
\[
                             D\in[n^{\beta/2},2n^{\beta/2}).
\]
Use just the initial portion through first passage of distance D. Every site within \(10D\) of u has distance at least \(n^\beta/4\) from the marker ends at large n.

For each successive site v on this portion after u let \(m(v)\) be the least weight of a simple T cycle through u and v. The first value is subpower. Indeed the first edge has a bypass of subpower cost by starting from a different neighbor of u and joining to v after deleting u. At the next step to \(v'\),
\[
                            m(v')\le m(v)+n^{o(1)}.              \tag{2}
\]
Use an optimal cycle at v. If \(v'\) is not on it, connect \(v'\) to a cycle neighbor of v in \(T-v\) at subpower cost, stopping at the first cycle hit w. The original distance to that neighbor was subpower via v. The ear from v via \(v'\) to w and the complementary one of the two arcs retaining u give a genuine cycle. If w is u either arc suffices. This proves (2). The last value is at least \(2D\), since both sides of a cycle must bridge the endpoint distance.

Take v at the last step before the **first** value at least \(D-\lceil\sqrt D\rceil\). By (2) the chosen value m satisfies
\[
                       \sqrt D\le D-m\le2\sqrt D               \tag{3}
\]
eventually. The sites u,v are nonadjacent, since adjacent sites here are on a subpower cycle by the first-edge argument. All cycles and paths of weight through \(3D\) containing u avoid e. No weight estimate on a prescribed long exterior is needed.

## 3. Short waits on a minimum pair

Take a shortest u,v path B of original weight d. Use a shortest residual augmentation to rank two, with the original positive link costs, internal vertex gates of capacity one and cost zero, and unlimited ordinary arcs. We work just in T. Since u,v are nonadjacent, an optimum integral pair consists of two simple internally disjoint paths, forming a cycle C of weight m. By [the marginal-price certificate](shared_rank_three.md#2-a-path-equal-to-its-own-distance), nonnegative integral delays \(\lambda_z\) can be added at the internal sites of B so that all u,v paths have augmented weight at least
\[
                                 H=m-d\ge m/2
\]
and each new path has augmented weight H. These delays vanish off B. Moreover B itself has augmented weight H. For example in the residual proof the positive gate increases occur on both flows, and ordinary arcs of B and all its used gates are tight after adding the delays. Equivalently, summing the two new path costs gives \(\sum_z\lambda_z=2H-m=H-d\), since every positive gate is retained exactly once and B contains them all.

Every \(\lambda_z\) is subpower. In \(T-z\) join the two B neighbors of z at subpower cost by the local distance premise. On this route take a section from the B portion strictly before z to the portion strictly after it, with no other B site internally. It can replace the corresponding B section in order. Its interior has zero delays. All outside terms and the two contact costs cancel against B in the augmented comparison, proving \(\lambda_z\) is at most the price of the section. This is the particular use of rank **two**. With more than one previous path, the same bypass could meet another positive clock.

Set \(\lambda_u=\lambda_v=0\). Give each site \(z\) of T the time \(\pi(z)\) of cheapest augmented arrival from u, omitting its own delay. On any link ij,
\[
                    |\pi(i)-\pi(j)|
                        \le w(ij)+\lambda_i+\lambda_j
                        \le n^{o(1)} .                            \tag{4}
\]
On each of the two paths of C oriented from u to v the times increase strictly from zero to H. The increase across a link is its weight plus the delay at departure, since these paths are augmented shortest. In particular a portion of one track whose two end times differ by t has original weight at most t. Every subpower-weight support at a site has subpower time range by (4). All these bounds are uniform over this one physical-optimum calculation in T.

## 4. Local marked choices

Use the two u,v paths of C as the tracks. We claim that around each integer time t in the central third there is a modification with the following properties, for one uniform \(Z=n^{o(1)}\).

1. On each track it uses only an interval between two sites at times in \([t-Z,t+Z]\), in increasing time order. It changes the tracks between the two earlier and two later sites to two disjoint paths in either pairing. The untouched portions of C are avoided apart from those four sites.
2. The new support has subpower weight and uses only T sites with times in \([t-Z,t+Z]\). It avoids e and contains a marked link. One of the tracks can simply remain unchanged. The old and new linkage can even be identical if that mark was already present.

Start near t on the first track. There is a site within subpower time of t by (4), with room for a constant subpath by the same bound and the central margins. Use the local marking property. The whole test has subpower original cost and subpower time radius, and cannot reach e. As in [the local edge calculation](shared_rigid_marks.md#3-marks-within-short-distance), either there is a marked C link there, or a genuine C-ear containing a marked link and of subpower cost. To see the latter, carry the original overlapping edge to the final mark along the chain using [the single-edge operation](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices). The cycle obtained meets C in at least the original edge. At a mark off C take the section through that mark between consecutive C hits.

A mark on C works directly. An ear with both tips on the same track replaces its own interval there, preserving the other track, and its tips are close in time. We may use the original portions of both tracks to extend these choices to common outer time margins. The remaining case gives one marked rung joining the tracks, with open interior off C.

Use \(Z_0=n^{o(1)}\) bounding the time radii and weights of all these first tests and the one-step bound (4), increasing it to at least ten. Apply the same test at \(t+10Z_0\), rounding \(Z_0\) up to an integer. There is still the same room on both tracks. If this gives a direct change, it suffices within the enlarged time margin. Otherwise the two marked rungs are disjoint including their ends, by the separation in time. We handle this case in §5. An isolated cross-track ear alone would not license a simultaneous local replacement.

## 5. Two formal caps on a small connected support

At times near \(t-5Z_0\) choose one inner anchor on each track, and at times near \(t+15Z_0\) one further inner anchor on each, within \(Z_0\) of the indicated times. They lie strictly before and strictly after both rungs. Put in S the four anchors and the four distinct endpoints of the two marked links, one on each rung. They have mutual distance \(n^{o(1)}\) in T by the corresponding track portions and the rungs. They all lie far from the marker by §2.

Take a single support connecting every surviving pair in S after any two vertex losses. For each pair take a short path, one short backup for each internal vertex, and a further short backup for each possible second loss on that first backup. All paths can be taken at subpower cost by the local distance hypothesis on T. Their number is subpower, so their union has subpower weight. Adjoin both marked links. This support can meet either track many times. By (4) its whole time range is still within \([t-Z_1,t+Z_1]\) for \(Z_1=n^{o(1)}\) chosen uniformly and above \(30Z_0\).

Now choose **outer** contacts on both tracks near \(t-2Z_1\) and \(t+2Z_1\), within \(Z_0\) of these times. Keep both whole track portions between the corresponding outer contacts. Add two formal caps joining the two early outer contacts to one another and the two late ones to one another, subdividing each cap once with a new site. The two track portions with the caps form a cycle. We have four disjoint specified paths with ends in S.

* The two early outer extensions from the early inner anchors, with the first cap between them, form one path. Use the late extensions and late cap as a second path.
* Each selected marked link is a one-edge path. These two links miss both specified cap paths by their times.

All S sites lie in one 2-connected block by the protection after one loss. Each specified path lies in that block because its two ends do. The protection after two losses persists there since a simple path between sites of this block cannot use a hanging part.

Apply [the cap and marked-link reduction](expander_ladder_slab.md#4-opening-a-cycle-through-both-caps) in this block. More explicitly retain the side with every surviving S site away from a separating pair, suppressing a discarded component by an edge. The sides retain 2-connectivity and protection of S by projection. A specified path across the removed portion has to use the whole cut pair, since its ends are in S. Choose that passage in preference to any other parallel realization, including when the required passage is itself the old cut-pair edge. At most one of the specified paths involves that pair. The four projections remain disjoint and every projected edge has a private expansion. At termination the simple 3-connected torso retains the two marked links, and on each cap projection one edge contains its cap, since the new degree-two site cannot survive. We have four independent edges.

At least one of the two triples formed by the cap edges and a marked link lies on a simple cycle by [the three-edge criterion](../path_packing.md#the-prescribed-edge-fact). Otherwise the two distinct three-edge cuts give a two-edge cut by symmetric difference. Lift just the chosen simple cycle. It contains both caps and a marked link. Delete the caps to obtain two actual vertex-disjoint paths from the early pair to the late pair in some pairing, using no formal site. They meet the outside parts of C only at their required ends, since the support was inside the outer margins. Their total original weight is at most that of the support and the two track portions, hence subpower. This proves the claim in §4 with a common enlarged Z. In particular the caps contained no assumed physical adjustability.

## 6. Nonnegative price changes and the missing power

Take \(\gtrsim H/(Z+1)\) times in the central third with disjoint enlarged time intervals. All supports are disjoint by (4) and the proved time bounds. For any chosen subset of the modifications, join consecutive sections by the unchanged track portions. In each section the two pieces run between the two boundary pairs. Their through composition consists of exactly two simple paths from u to v disjoint off u,v, regardless of any local permutations. Together they form one simple T cycle avoiding e. This applies in particular to any **single** replacement.

At each section keep the original pieces at their weights as option zero. Use the two new paths at weights except for the unit pair on their indicated marked link. Subtract the cost of the original section from the two prices. Both changes are nonnegative because even using just the minimum link weights on the replacement would give a cycle through u,v of weight at least m by its choice. Thus the three options give a set \(A_i\) containing zero and two consecutive nonnegative integers, with maximum at most a common \(b=n^{o(1)}\). Every sum across sections gives a genuine simple physical cycle of price m plus that sum, by the link privacy and the two-track composition. No prices of opposite orientations have to be realized together.

Write \(W=\sum_i\max A_i\), \(K=\sum_i(|A_i|-1)\). Then
\[
               W\ge K\ge D n^{-o(1)},\qquad
                            12b W/K\le 12 b^2=n^{o(1)} .
\]
By [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) every integer from the indicated loss through W minus that loss is available. In particular (3) gives the change \(D-m\). This is a true dyadic cycle, proving (1).

## 7. Applying this to genuine ordinary bodies

Use the physical hypotheses of [the ordinary rigid setting](shared_rigid_marks.md#2-setting-for-a-rigid-occurrence), including generation, cheap unit changes and the degree and cycle-diameter inputs, with the additional [distance after actual losses](radial_distance_damage.md#1-result). The weighted skeleton of **every** occurrence there satisfies §1. All price and wave hypotheses were checked in [the local marking proof](shared_rigid_marks.md#3-marks-within-short-distance). Here are the details for finite distances. In particular a root marker need not have an exterior bypass.

Work in the original ordinary body G at \(\Delta(G)=n^{o(1)}\), with its two low sites. After any two site losses the actual low count is still subpower. Thus for any surviving pair originally at subpower G-distance every finite new G-distance is subpower. Let two T sites originally close in T be at least \(n^\alpha\) from the marker ends in T. Their original G-distance is subpower by the minimum lifts, also allowing a short internal transit between the poles in place of the marker. Every actual G path between T sites projects by reading successive visits to a T walk of no greater weight. A genuine exterior transit projects to the marker at cost one. This observation still works after deleting T sites.

Consider up to two deleted T vertices. On any candidate violating sequence pass to a subsequence for each loss. Its original T-distance from the first endpoint is then either subpower or at least a fixed positive power of n. First delete only the near losses. The ends of e remain and have a true subpower connecting route avoiding those losses. Indeed a true short transit between them **inside** the occurrence has projected T length subpower, so cannot meet a near loss by the clearance from e. A path joining our tested sites in T after the near losses exists by 3-connectivity. Its other edges can be lifted independently, and any marker use can be replaced by that pole transit, allowing repetitions for connectivity. Thus the finite-distance comparison in G applies to the near losses. Project the resulting short path back to T. The projection cannot hit a far loss by its subpower cost. Consequently the required local two-loss distances are subpower as asserted.

We obtain subpower weighted diameter. By (1) of [the rigid occurrence argument](shared_rigid_marks.md#2-setting-for-a-rigid-occurrence) the logical circumference is therefore also subpower. A denial at any occurrence can use that occurrence along a subsequence, so these conclusions are uniform over the whole derivation. This last use of cycle diameter is separate from the two-clock proof, which itself used only local distance control and the marking wave.

[Checks](shared_two_track_clock_check.py) and [receipt](shared_two_track_clock_check.txt) concern the terminal cost, gate bound, protected caps and track composition. The proof uses the cited physical and structural inputs. No explicit upper order threshold is given.
