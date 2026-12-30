# Activating many unequal bare returns at a common prefix length

30 December 2026 UTC. This replaces the dyadic summation over bare lengths in [logical localization](mixed_rim_localization.md). It is useful when a degree tail tends to zero without any summable rate. Its geometric step works in an arbitrary graph with a specified set of edges called active.

## 1. Keeping one activating path per prefix

Let C be a simple circuit. Choose k vertex-disjoint bare C-ears of logical length at least \(2h\), where bare means avoiding the set of active edges. Orient each, and take the first h off-rim sites as its prefix. Thus these sites are at distances \(1,\ldots,h\) along the ear from its initial C site. Let \(1\le d<h\). Let A be the union of the sites at positions \(d,\ldots,h\) in the prefixes. Delete C and all prefix sites before d. In the remaining graph let t be the maximum number of pairwise vertex-disjoint paths between different A sites, open interiors off A, each containing an active edge. The two ends are allowed on the same prefix.

Then there are at least
\[
                              \frac{t}{100h}                    \tag{1}
\]
pairwise vertex-disjoint C-ears of at least d edges each containing an active edge, allowing different tips and lengths. The undeleted tails of the old ears can be arbitrarily long. Simply extending along all those tails at once could hit other activation paths.

From the t paths select greedily at least \(t/(2h)\) using pairwise disjoint sets of prefix indices. An index occurs at most h times. If at least half connect two different prefixes, extend those paths back to C at both starts. Their interiors miss **all** initial prefixes and the result follows. Otherwise keep at least \(t/(4h)\) same-prefix paths. Name them \(U_i\), with both ends on the prefix of their own ear \(R_i\). Each \(U_i\) meets the union of all old prefixes just at its two ends.

Follow \(R_i\) from its later \(U_i\) end toward the final C tip. Stop at its first hit on another retained \(U_j\), or at the final tip if no such hit occurs. Before stopping, take the **last** hit on its own \(U_i\), allowing the starting site. Call this hit w. From w at least one of the two directions on \(U_i\) gives an active edge. Go from C along the initial part of \(R_i\) to the corresponding \(U_i\) end, follow that part of \(U_i\) to w, then the stopped portion of \(R_i\) from w onward. This is simple. Even if the later prefix contact was chosen for arrival, the other contact is not revisited on the used part of \(U_i\). When w is the later prefix contact, arrival uses the earlier contact. The outgoing portion has no hit on \(U_i\) after w and no hit on a foreign \(U_j\) before the stop. Every route now contains an active edge and at least d edges.

The no-foreign-hit routes work simultaneously among themselves. For the others, orient a request \(i\to j\) by its first foreign hit. Keep a quarter by independent two-coloring from red sources to blue receivers. At each blue receiver \(U_j\) pair consecutive arrivals along it, dropping at most one when there are at least two. Join each pair by the intervening \(U_j\) portion, giving a C-ear with two red initial tips. For a single arrival, go to one end of \(U_j\), then to C along its own prefix. These new paths are disjoint.

Indeed the source pieces can use just their own prefix, their own \(U_i\), and a subpath of the old bare ear after its later prefix contact. That subpath avoids all the retained U paths except at its agreed endpoints. Receiver intervals are mutually disjoint and only a single arrival at a receiver ever uses its prefix. All initial tips were distinct. Repeated blue arrivals therefore need no assumption on a degree or on the length of a receiver. At least one third of the requests after coloring give C-ears. Keeping the larger of the two lists before the foreign-hit test gives (1).

## 2. A finite consequence when only a few active ears survive

Return to the [mixed score setting](mixed_score_ladders.md#1-mixed-score-and-statement) below N, and use as active the nonbare slots. Let \(a(d)\) be the largest matching of C-ears with a nonbare slot and at least d logical edges. In the preceding test, cut at most \(2t\le200h a(d)\) additional sites to hit the tested paths, by the same subdivision and [marked-path transversal](two_rail_tails.md#3-a-long-bare-family-pays-by-activation-or-damage). Put these sites, both marker ends, C and the removed initial portions into Z. Thus
\[
                        |Z|\le M+kd+2+200h a(d).
\]
The return core on \(A-Z\) is bare and has order at least \(k(h-d)-200h a(d)-2\). By the identical [joint and embedded charge](two_rail_tails.md#3-a-long-bare-family-pays-by-activation-or-damage),
\[
                   k(h-d)\le 200h a(d)+2+C(1+|\partial Z|).    \tag{2}
\]
The true physical prices on removed slots are irrelevant to this inequality.

In particular, if every set S satisfies \(|\partial S|\le B(|S|+M)\) with a fixed B, choose \(d=\lfloor\theta h\rfloor\) for sufficiently small fixed \(\theta>0\) depending on B. For all sufficiently large h,
\[
                     k=O_B(M/h+a(d)).
\]
This is one estimate across all lengths from \(2h\) upwards. No sum of degree tails or rates of decay of \(a(d)/M\) are required. The much stronger claim of a small neighborhood for every small S is separate.

[Local checks](check_unequal_prefixes.py) and [receipt](check_unequal_prefixes.txt) test the restoration at the last hit, pairing requests in receiver order and the finite loss constants.
