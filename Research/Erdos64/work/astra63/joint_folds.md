# Joint folds across a whole physical class at an arbitrary earlier cut

30 December 2026 UTC. Written argument extending the [direct six-step test](direct_split.md) to arbitrary private restorations, all scales of power openings and cycles that can meet a prescribed initial set S. Each source contributes one representative per **original class component**. Indexing by individual witnesses would not give this proof.

## 1. Data

Let G be simple, 2-connected, dyadic-free and of order at most N with the [one-defect convention](terminal_comparison.md). Take sets \(S\subseteq H\), of sizes s and h, with H nonempty and containing all bivalents. Suppose \(G-S\) has no cycle of length in \([L,K]\), \(L\ge4\) and \(K\) a sufficiently large polynomial in L. We impose no analogous condition on cycles meeting S. Let \(X=G-H\) have maximum degree at most \(D\ge2\).

Use **original** short classes in \(G-S\), current ones in X, and take the physical core Y in X as in [the band argument](absolute_polynomial_band.md#2-the-physical-core-and-its-monotonicity). A group consists of an original class B and a connected component of \(B-H\). Each current nonsingleton core class C is contained in one group. Its ports are the actual vertices on its incidences in the incidence 2-core.

At each C-bivalent that is not a port, retain either one direct H edge or a connected hanging side including all its incidences at the base and H. Use a direct edge if present. This is possible since the site has degree two in Y and is full in G. The sides are private off H and do not meet Y beyond their own bases. Fold all the final H ends in **one** such class to a common vertex, keeping C and its specified decorations. If no ends are used leave out the vertex. Assume the individual one-contact folds succeed, except for bases already charged by [pendant restoration](pendant_unit.md#failure-count-including-openings-through-the-base). A joint failure is a duplicate or dyadic in the folded graph.

The number of groups with a joint failure satisfies
\[
                     m\le L^{O(1)} (h\log(2D)+Ds).             \tag{1}
\]
All constants are independent of the orders of the private decorations. Failure-free folds are strictly below N. Indeed a core class has at least two core ports and omits sites of other core classes even with its hanging components present.

## 2. Records and what can be spliced

Choose one failure per group. An individual failure, including a duplicate, can be counted separately at cost \(O(h\log(2L))\) by the cited one-contact result. The base belongs to just one core class. For the rest every selected witness consists of

* an actual simple subpath in its current class C, between two different decorated nonports, of length at most \(P=L^2\), and
* the two chosen arms from its ends to two distinct H sites.

Indeed the new cycle uses the merged vertex once and the open sides hang at single bases. If both arms came from the same decoration its fold already failed. Equal labels would be an old dyadic. Different records have different current classes, intersecting in X at most once, in a **port on both of their class paths**. Their arm sites including their two bases are private outside H.

Keep the true last edge of each arm. At that edge let p be the maximum and E the best excess of an actual interval. By [prescribed exit pricing](terminal_omission.md#recovering-the-arm-and-prescribing-a-label)
\[
                          E\ge c p-C_0 L\log(2L).              \tag{2}
\]
Increase \(C_0\) to include a direct edge. This estimate applies since the pendant interior has circumference below L, and each individual fold is successful.

Choose a polynomial \(T\ge10(P+C_0L\log(2L))/c\), increasing K so \(2T+2P<K\). Call an arm large when \(p>T\). Whenever one arm is large, even if chosen from a different record than the other arm, the two intervals can pay any connector of at most \(2P\) edges with strictly positive excess, provided the pieces are private as required.

**Shared sites.** If two records meet, their legs from that site to **any common label outside S** would make a physical simple cycle. For a large arm this is impossible by (2). Otherwise this cycle lies in \(G-S\) and has length less than K. It must be short, hence in one original class. Each leg uses a current class edge, since the meeting site is not a base. Both current classes therefore belong to the same original class and, by their meeting site, to the same component of it off H. This contradicts the choice of records. In particular the labels outside S on two intersecting records are all distinct. No such assertion is needed for labels in S.

Divide the remaining records into types as follows. Pick a center site on the class path of each record, to be specified in §3. Split the opening at this site into a left and a right leg.
* If at least one arm is large, put one such arm on the left. Use one type for all these records.
* Otherwise keep the actual witnessed paths to the labels. Classify by the two leg lengths, with either orientation fixed before sampling. Both are at most \(P+T\) and their sum is a power of at least four.

Thus there are at most \(A=1+(P+T)^2\) types. For two records of one type at the same center one can combine the left leg of either with the right leg of the other. The same-record choice is also allowed. The two legs are private except for their center and any common final label. A common final label would already close a physical dyadic by the fixed price or the interval test. Thus the resulting path has two different labels.

For any family of these combinations at distinct centers in a single type, disjoint outside a set of final labels of size b, there are at most \(2b\) combined paths. At fixed price project to the labels, using the [power projection](direct_split.md#two-elementary-counts). With a large left arm the projection is a forest, since every projected simple circuit, including a parallel pair, closes an independent positive-excess interval. Each combined path has internal sites, so there is no issue of a projected parallel pair of bare units.

## 3. Center at the largest load

Write M for the number of records under consideration after individual failures. Define the load of a site to be the number of the M **class paths** using it. Their lengths are at most P, so the sum of the loads is at most \((P+1)M\). Every load is at most D since the current classes are edge-disjoint and every visit uses an edge of the class. Pick a site of largest load on each class path as its center, breaking ties arbitrarily.

Use the types just defined. At a center of load in \([d,2d)\), with d a power of two, in each type drop its list of assigned records if the list contains fewer than \(d/U\) members, where \(U=4A(P+1)\). These deletions cost at most a quarter of M. Indeed, summing over centers and types costs at most A times the sum of the loads divided by U. In particular a further factor counting the load scales is unnecessary in this deletion.

Fix one type at one scale d and let k be the number of remaining centers there. Use \(\lambda=\min(1,U/d)\). Sample each label outside S independently with probability \(\lambda\) and keep the legs at that label when sampled. Retain every label in S, but sample the **legs** ending there independently with probability \(\lambda\). The two parts of this experiment are independent. At one center the leg events are all independent, by the shared-site test, including the two different labels of one record. Thus each center has a retained leg of each kind with probability at least \((1-e^{-1})^2>1/4\).

Charge conflicts between two legs at different centers when they have a common site outside H, including either center. For large arms allow every possible interior of their chosen decorations. All intersections across records are still on their original class paths. Thus each site where a conflict occurs is on at most \(4d\) legs in this group by maximal load at the chosen centers. Counting the center in both of a record's partial paths, their summed class-site counts are at most \(P+2\). There are at most \(2dk\) records. Consequently there are at most \(8(P+2)d^2 k\) conflict pairs. The two leg events in a conflict have joint probability \(\lambda^2\). This uses separate sampling of S legs even when the S labels agree.

Independently keep each center with probability
\[
                          \theta=1/(128(P+2)U^2).
\]
Among kept centers having both kinds of sampled leg delete one center for each remaining conflict until none remain. The expected surviving count is at least
\[
            \theta k/4-8(P+2)U^2\theta^2 k\ \ge\ \theta k/8 .
\]
No pair of passages from different classes needs to be superimposed on a shared port in this calculation. The surviving centers use their own sites once each.

Choose a surviving left and right leg at each such center. Their combined paths have at most the sampled ordinary labels plus all of S as terminals. Thus §2 gives
\[
                  \theta k/8\le2(s+\lambda h),\qquad
                     2dk\le32\theta^{-1}(ds+Uh).
\]
Sum over d, using \(\sum d\le2D\), and over the A types. This bounds M by the right side of (1), including the initial quarter absorbed. Each count is at its own group of records on physically valid choices. The earlier individual failures obey the same upper bound. This proves (1).

## Scope

A common successful fold licenses a simultaneous local comparison with the folded apex. A power arm and a unit-change arm chosen separately in that comparison need not reach the same actual label on unfolding. The proof here controls failures of the comparison. It does not by itself authorize any such simultaneous endpoint choice. The [finite control](check_joint_folds.py) and [receipt](check_joint_folds.txt) check the sampling and combination bookkeeping, not the graph-theoretic comparisons.
