# Multiplicity at an ordinary destination away from the chosen interval

2 January 2027 UTC. A consequence of [the all-rail assignment](radial_ap_start.md) and [the true price bound](radial_ap_owner.md). A center receiving many choices need not have a light branch. Use either three different rails at that center, or a light **horizontal** edge between two different starts in a bin. When the three tips are on just two neighboring sets of positions an insertion of large price is available instead.

## 1. Statement

Use the I intervals of the first whole-interval comparison of the classification, with their further intervals J' from the second comparison. Keep the price parameters, in particular the fixed allowance \(B_0=\lfloor D^{1-\delta}\rfloor\), \(U=\lfloor D^{1-2\delta}\rfloor\). Use the original maximum q paths of length \(\ell\) and \(m_*=q(\ell+1)\). All these paths are in the original T, and open assigned parts miss the entire original paths, including the old cut sites. Their retained pieces have total order \(m=(1-o(1))m_*\). In particular \(m=qD^{1+o(1)}\).

Consider ordinary assignments to poles b **off A**. Use at most one assignment at each start. The open owners are disjoint, avoid the other poles and have the properties of [the ordinary tests](radial_ap_owner.md#4-a-common-power-saving-on-the-entire-through-maximum). In particular any of their chosen through traversals is a bare real path in \(T-B\) with price below U, and the other pole b misses the entire original paths. Then, apart from
\[
                       O(m/\sqrt g)+o(m)                         \tag{1}
\]
starts, each b is a destination from at most two I intervals and from at most two distinct starts of each such interval. Thus the possible interference through b is a matching on any one I, and the total number of appearances across intervals is at most four. No power is required on a route from the assigned x to b for this result. All leading constants are absolute.

For b on a rail but outside the source I, the bound on the number of different I's still holds for those assignments, as does the local alternative of §4. In the latter case there is a qualification on using b for the final path-order charge.

## 2. A large number of starts at different intervals

Divide all I into bins using their runs off B, with at most \(r=\lfloor\sqrt g\rfloor\) sites per bin. Use g sufficiently large. For each different pair \((b,I)\) with assignments choose one such start and an actual passage to b. For now consider b receiving choices from at least three different I's. Let \(d_b\) count the different I's.

Independently color each I red, blue or gray with equal probabilities. At each red I sample one J', padding all I to the same \(K=n^{o(1)}\) choices, as in [the near-tip count](radial_ap_start.md#4-the-short-leg-and-the-one-near-tip-calculation). Take all surviving runs on these selected J', dividing into bins through r sites. Their expected number \(n_A\) satisfies
\[
                 \mathbb E n_A=O(m/(Kr))+o(m/K).
\]
Indeed the summed bin cost over all J' is \(O(m/r+|B|+qD^{o(1)})\). Use as donors the blue I runs off B split further into intervals of \(R=\lfloor D^{\delta/10}\rfloor\) consecutive sites at most. Their number \(n_D\) is \(O(|B|+qD^{o(1)}+m/R)=o(m/K)\).

At b consider the event that at least one representative start is sampled active and at least two others are on different blue I's. If b itself belongs to an original I, require that I to be gray. The starts at this b are all outside its home I. At b off all the rails there is no gray requirement. On this event use one such red passage and the two chosen blue ones. They form a genuine tripod with center b outside every tested bin and donor. For the case of b on the rails, ensure that no chosen start of another record can coincide with a chosen b, by the gray rule. A single owner selected from both of its ends would have needed a gray start for one use, so cannot occur. The three records at b have their own disjoint interiors. Across different b the whole tripod interiors are disjoint.

There are \(O(n_A+n_D)\) such b. Here is the modification of [the three-name calculation](radial_ap_donors.md#3-keeping-a-light-crossing-in-a-small-test) needed since the initial legs need not be light. Each triple of names consists of one active bin and two different donor portions. The robust triple selection, splitting and extra marker at the two extreme hits of one represented active reference are unchanged. Use an edge **between consecutive surviving junctions in one active bin** as the preserved light edge. It is priced through r and disjoint from the marker. Such an edge exists since each used bin has more than ten different starts. The pre-marker graph is 3-connected, so the same two bypasses and compact support exclude this edge by the four-path identity. The largest number of used junctions in a bin or donor is R for sufficiently large D. Thus the off-reference price needed is at most
\[
                      O_g(R^5\ln^{12}(2n)(U+R))=o(B_0).
\]
On the tested reference J' the other active and passive bins are off its original I by sampling and coloring. Its own unaltered flanks are restored as in [the single-replacement test](radial_ap_many.md#5-when-only-the-replacement-not-the-fixed-flanks-has-a-small-cap). This is a valid use of the second unbroken comparison.

The probability of the event at b is at least \(c\min(d_b/K,1)\) for an absolute \(c>0\). For example reserve two fixed I's as blue. Each remaining representative has independent probability \(1/(3K)\) of being selected active. A fixed gray condition costs at most a further factor three. Thus
\[
                  \sum_{b:d_b\ge3}\min(d_b,K)
                               \le O(m/r)+o(m).                \tag{2}
\]

## 3. Removing the multiplicity truncation

For \(d_b>C K\) at a sufficiently large fixed absolute C, sample as above requiring only an active representative and, when needed, a gray b. Use **all** active representatives at such b. Here one term of the expectation counts each representative separately. The [singleton-label calculation](radial_signed_labels.md#1-result) on the selected active references bounds the number by \(C_1(n_A+\#\{b:d_b>CK\})\) with an absolute \(C_1\). It uses the number of r-bins rather than the whole lengths over g: at one bin and label four starts are impossible by the same subtraction, and the compact comparison uses only a short horizontal edge in an active bin. All additional connection costs are \(O_g((1+U)\ln^{12}(2n))\). As before use just one selected J' for the extreme hits of each compact test. Thus writing N for the sum of the \(d_b\) on this list,
\[
                      N/(9K)\le C_1\mathbb E n_A+C_1 N/(CK).
\]
Take \(C>18C_1\) and combine with (2). This gives
\[
                     \sum_{d_b\ge3}d_b=O(m/r)+o(m).             \tag{3}
\]

To restore all starts use the singleton-label bound **within each I separately**, with these b as its labels and using the unbroken test on I. If b is a different I site on the same underlying original rail, use the following variant to avoid testing through an old flank. Apply the second unbroken test on each J' of the source I. A fixed b can then occur on many J' of that I. The off-I version of the bound needs a separate argument for that repetition. For the principal claim with b off A there is no such issue: the first comparison on I itself works. The summed charge there is \(O(m/r)+O(\sum_{d_b\ge3} d_b)+o(m)\), proving the desired omission at all these labels.

For b on the rails the same statement follows by an extra application of the whole-interval test if one counts multiplicity as follows. Within any one old I and b, the appearances in different J' can be regarded as different interval incidences in a new application of (3) **with J' in place of I**. Use a further unbroken comparison on the J', with the same price margin \(\delta\). This extra test has to be prepared in advance, with its cost included in B before all owner selections, as in [the two-level cuts](radial_ap_start.md#2-two-levels-of-unbroken-intervals). Its cut lists have subpower size and all earlier arguments persist. If b had three or more representatives at distinct I's, it still has at least three J' names except for the loss of the new cuts. With these projections one can now sum the singleton-label charge per J' in the **already available second comparison**, since b is outside the corresponding I. If this additional preparation is not made we assert only (3) in this on-rail case.

## 4. A repeated pair in two small bins

For this paragraph require b to be outside the whole original rail of I. In particular it applies to all b off A. At each remaining pair \((b,I)\) with at least three assigned starts, use their genuine maximum-price passages to b. If the starts meet at least three r-bins, choose a triple with different bin names. In one I the three-name argument of §2 applies again, now with all three names ordinary active bins, and with one selected triple per b. The centers and the open parts are separate. The marker comes from that same rail. Hence the number of these b names at I is linear in its bin count. The singleton-label argument on their full list of starts then permits discarding all these assignments, at total \(O(m/r)+o(m)\). In both comparisons the outside route can move along an active bin only at its real cost on that rail.

Otherwise take a pair of starts from the same bin which includes a nonextreme start in the ordering at b. Such a pair always exists. Use the two passages through b as a single proper ear with tips in this bin. The maximum passage of the nonextreme assignment alone has length above \(g/2\): use it as the middle branch in the three-arm comparison at b with one earlier and one later start. The three individual replacements are on I, and the resulting signed sum is twice the middle price. Thus each selected ear has price above \(g/2\).

For b off A there are \(O(r m/g)\) remaining pairs \((b,I)\) of this kind. Indeed each b now occurs at most twice among the I's, and each bin accounts for at most r such pairs. Select at least a fraction \(1/(2r)\) of them with different b and different bins by keeping one per b and then one per bin. Install every chosen ear on the **original maximum family of q paths**. Their spans are disjoint, the used b are different and off that whole family, and the open parts avoid it. The two passages at each b form one path by their genuine disjointness off b. We have q vertex-disjoint true T paths. Every inserted passage is bare, so [the path-order budget](expander_ap_returns.md#1-path-budgets) bounds the summed inserted lengths by \(2m_*\). Since the individual length is above \(g/2\), the bound on the number of pairs follows. Reapply the singleton-label bound within each I to their full multiplicities to obtain the same charge \(O(rm/g+m/r)+o(m)\) in assigned starts. At \(r=\lfloor\sqrt g\rfloor\) this proves (1).

For b on another **original** path of the maximum q-family the same application works after a random two-coloring of these q paths. Retain only pairs from a red carrying path to a b on a blue path, at a factor-four loss in expectation. Install the ears on the red paths alone, leaving out the blue paths. There are at most q carriers. This does not handle a b in a different I on the **same original carrying path**, for which even a different bare portion after deletion can represent an occupied position. The earlier three-name count does not by itself pay for inserting a passage through that position.

These estimates do not assume that two different owner choices ending at b can be used with one another in an image test. They concern the multiplicity before such a choice. In particular, even for b off A, distinct assignments with the same b in two different I's must be checked if a later test needs disjoint supports across its rails.
