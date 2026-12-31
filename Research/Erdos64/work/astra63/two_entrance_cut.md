# A cut with two charged exits and independently oriented entrances

31 December 2026 UTC. The application here uses an actual sparse-prefix extremal sequence, including [the exclusion of live slots](extremal_sparse_root.md#4-range-of-the-conclusion). It gives a cut obstruction conditional on cheap access in both directions. The prices used to test the two exits need not be reached from the same terminal or in the same direction.

## 1. Independent entrance directions

Use [geodesic exits](geodesic_exits.md) with \(Y=\{v,w\}\), or with one exit after the other has been deleted at bounded cost. This shorter argument supplies exactly the orientation freedom needed here. At each entrance the protected vertices can include the whole exterior used for that test, apart from the entry and its own exit. Omit the apices themselves from these sets since the other apex is already forbidden by the path test. Use \(\alpha=1/(8\rho)\). The tested segment can be required to cost at most \(\min(1/100,\alpha/4)H\) at minima by reducing its fixed fractional length in the construction below. No deletion of an exceptional slot is needed.

## 2. An elementary chain from one rail to the other

Let R have incoming edge e, reserve edge g with a genuine cheap unit change, and disjoint physical reference tracks P,Q from the ends of e to the ends of g. All rail sites in the following argument are logical. Only the edges e,g are omitted. The two rails with their actual g choice give a simple terminal template in the opening, and every genuine two-path linkage between the pairs of ends of e and g gives such a template in either pairing. The linkage totals up to the needed cutoff are sparse as **ordinary** prices, since the two options in g permit the desired parity with multiplicity at most two.

For definiteness take a sequence on which P and Q have total \(o(H)\) logical and minimizing physical length, and both g options and the outer translation cost \(o(H)\). The same proof works with small fixed fractional costs if the total budget checks below hold. Assume the genuine \(O(H)\) path-maximum and \(o(H)\) short-minimum hypotheses of [two-apex clearance](geodesic_exits.md) on the opening.

Choose rail sites \(v=P_i,\ w=Q_j\). Write
\[
 A=P_{<i}\cup Q_{<j},\qquad B=P_{>i}\cup Q_{>j}.
\]
Here the subscripts refer to strict prefixes and suffixes, respectively, and \(A,B\) are nonempty. We describe the access assumption when both prefixes are nonempty. A chain from w to v has a first crossing from \(Q_l\), \(l<j\), to \(P_{b_0}\), and successive P bypasses from \(P_{a_k}\) to \(P_{b_k}\), with
\[
          a_k<b_{k-1}<b_k,\qquad
          b_{k-1}\le a_{k+1}\quad\text{when defined},\qquad b_m\ge i .
\]
All open supports of the crossing and bypasses are off the two rails and pairwise disjoint. A single crossing with no bypasses is allowed. The reflected definition exchanges P,Q.

This is the usual directed residual augmentation with one P path already available. Start at \(Q_l\) along the first crossing, run P backwards from \(P_{b_0}\) to \(P_{a_1}\), follow the next bypass, and so on. To exit at \(P_k\), \(k<i\), one can stop after the first arrival strictly beyond k and reverse to k. Alternatively at any internal site of a crossing or bypass one can stop immediately. The exit can now continue by an unused simple path to w with interior off both rails and avoiding the earlier crossing or bypass interiors. Include the Q prefix to \(Q_l\) and the Q suffix from w.

For clarity the resulting admissible linkage is obtained by deleting the reversed P portions, keeping every other indication once. At each bypass the paths from the two sources now reach the left and right ends of the next removed P interval, using the complementary untouched pieces. In detail the P prefix to \(a_1\) and the Q prefix and first crossing to \(b_0\) are disjoint. From then on use the bypass from the left endpoint and advance from the right endpoint on P to the next departure, possibly a zero-length advance at equality. Each next arrival is strictly later than the two previous endpoints. At a last departure on P, cut at the requested k instead of the next bypass start. The preceding right endpoint lies at or before k by the choice of the first arrival beyond k. When stopping inside a bypass, retain its prefix and finish the companion from the preceding right endpoint. For a stop inside the first crossing keep the original P unchanged. This proves the linkage assertion even when an apparent backwards walk would visit a rail vertex twice. All price sums are on the two final paths, never on that walk.

## 3. The two-entrance cut theorem

There is a fixed \(\eta>0\), depending on the extremal sequence and the opening's price bounds, for which the following holds.

Suppose when both strict prefixes are nonempty there is an access chain in **each direction** as in §2, each with summed logical length of its off-rail passages at most \(\eta H\). If only one prefix is nonempty there is no chain hypothesis. Then
\[
          \operatorname{dist}_{R-\{e,g,v,w\}}(A,B)=o(H),       \tag{2}
\]
where e,g denote edge deletions and v,w vertex deletions. The assertion holds uniformly for all choices by selection of a contrary sequence.

By 3-connectivity some path exists between the two sets, since e joins only prefix sites and g only suffix sites when their endpoints survive. Suppose the distance is \(\Omega(H)\). Fix a geodesic Z between the two sets, oriented from A. Its internal sites are off the rails. Without loss its origin is in \(P_{<i}\). Use just a short but linear initial portion of Z. In the two-apex graph the distance from any point of this portion to the union of the rails (excluding the deleted vertices) is its distance to A, by minimality between the two sets.

The first paid exit is v. From a site a on Z a path onward to v avoiding the rails, w, and the fixed preceding Z sites, gives a true P replacement after the Z prefix from A to a. Q stays intact. Thus v has the direct ordinary test. The second paid exit, w, requires more care.

If \(Q_{<j}\) is empty, w is at an end of e of logical degree three. Delete w and all of its incidences outright, marking its at most three neighbors. Use the component of Z, with v as the single permanent label if it remains. When v is absent, ordinary sparse detour already contradicts the retained distance. Otherwise the [one-apex clearance theorem](geodesic_exits.md) applies with the rail set as protection. No tests through w are used. This proves (2) in this case.

Otherwise take the chain from w to v. At the initial site of Z on P we can exit toward w as described in §2. The first part of Z may meet the chain, so the next argument finds a whole smaller linear segment with a legal, **fixed** exterior for that exit.

### The interference test

Fix a closed subinterval I strictly inside the chosen short linear portion of Z, still of linear length and a positive fraction of H away from A and B. Truncate the indicated chain at its first arrival of index at least i. Let C be the union of the open interiors of this chain of crossings and bypasses. Distances in this paragraph are in the graph without v,w.

If C stays at distance at least \(cH\) from I for some \(c>0\), use a middle subsegment of I. To approach it for the exit to w, leave the chain at the **last** site of C visited on Z up through the beginning of I, and use Z from there onward. If no site is visited, use the original exit at the initial P site of Z. In the former case it is immaterial in which order earlier chain interiors may have been encountered. The path used **after** leaving the chain misses the whole earlier chain support. Earlier used rail portions miss I by its distance to A and B. Thus the exterior is simple, and on the trimmed interior the clearance from all its occupied sites is linear.

Otherwise, on a subsequence there is a path of \(o(H)\) steps from C to I. Truncate the chain at its first arrival of index at least i. The only possible use of a deleted apex by the truncated chain is v at its last site, and that site is omitted when measuring approach to I. Parameterize this ordered chain including the reversed rail pieces by its cumulative number of logical steps divided by H. This is bounded, since the total of all reversed P portions is at most the length of P. Consider all pairs consisting of a chain parameter and an I parameter whose corresponding sites, in this subsequence, are at distance \(o(H)\) on some further subsequence. Use the compact set of all limit pairs of this kind. It is closed by diagonal choice, nonempty and bounded. Its first coordinates realize a minimum t. Pass to a subsequence for one such pair \((t,s)\), and choose a connecting path of \(o(H)\) steps. A site of this chain within \(o(H)\) steps of I cannot be on a surviving rail or within \(o(H)\) chain steps of a surviving rail site, by the distances from I to A and B. In particular the site is in one open crossing or bypass interior. The chain with that last site omitted, if needed, is a walk in the two-apex deletion. Thus no different limiting I coordinate can accompany t, by the isometry of Z and the short intervening walk.

There is therefore a closed **linear** subsegment of I on one side of s, at linear distance from s and the ends of I, staying at linear distance from the entire chain prefix through the chosen point near t. A failure of the distance statement would give a limit pair with first coordinate below t or a different I coordinate at t. Choose either available side. Trim the connector at its first chain-prefix hit when traced from I and at its last I hit before that. This changes the two coordinates by \(o(1)\) in normalized units by the same minimum and uniqueness. It now starts at a site of an open crossing or bypass. Apply the exit rule in §2 there. Continue to I and then along I toward the chosen subsegment. If that continuation visits an earlier used chain interior, splice instead at its **last** such visit before the subsegment. No chain segment after the new departure remains in the exterior. This proves simplicity and the required clearance. A connector of length zero uses the same rule at its single site.

The exit to w thus has an approach to one end of this subsegment, possibly in the reverse direction to the approach for v. The sets of sites to avoid for the two tests are allowed to differ. They include all rail sites outside the deleted pair and the used parts of their fixed exterior, except at the prescribed entry or exit. In taking a shorter subsegment of the chosen one, append the appropriate fixed Z portions to the approaches. The geodesic property gives linear clearance from these appended parts on each trimmed interior.

### Budget and end test

Choose \(\eta\) and the short tested Z length in this order. Any single logical path of \(o(H)\) steps has minimum \(o(H)\) uniformly. Consequently a path of at most \(3\eta H\) logical steps can be required to have minimum less than \(\min(1/1000,1/(100\rho))H\) by a sufficiently small fixed \(\eta\). This applies separately to the **two actual** paths of a linkage, holding all the fixed pieces at minima. The short tested portion of Z can then have at most \(\eta H/4\) steps and can be shortened further as needed. The closure uses exactly the original e and g template, with both g options. In particular the fixed exterior pieces and both g options, including the translation into the extremal X, cost in total less than \(H/100\) and \(H/(10\rho)\) for large H. These inequalities also suffice when the original tracks have small fixed fractional lengths instead of \(o(H)\).

The terminal path tests through \(0.95H\) in §1 are thus ordinary-sparse. With \(\alpha\le1/(4\rho)\), the **entire** lifted minimum in each test of a short slot is below \(H/(2\rho)\). The [extremal opening conclusion](extremal_sparse_root.md#4-range-of-the-conclusion) gives the required slot cap without exception, only on these cheap templates. The original graph for the geodesic test is the marker-free and g-free logical opening, with its actual slots and at most four missing stars. All exterior protections are just for testing actual prices. Apply §1 to get a contradiction. This proves (2).
