# Two alternative tips at a neutral crossing

31 December 2026 UTC. This extends [the exact-phase matching bound](exact_bad_matching.md) to records whose two options have a common tip. A list need not offer a single nonneutral crossing price. The input here is already thinned to disjoint hulls.

## 1. Statement

Use the hypotheses, final cycle C, parameters \(\beta,B,Q\) and bins of [the matching statement](exact_bad_matching.md#1-statement). Let g divide e. Each record has two different sites x,z in a bin I and a site y in another bin J. Its two available proper crossings \(x\to y,z\to y\) have lengths p and q with
\[
                      p\equiv q\equiv0\pmod g,\qquad
                          |x-z|\not\equiv0\pmod g .
\]
Coordinates on I are actual distances along the bin. The two crossings inside one record need not be disjoint or independently variable. Use only one of them in any particular physical traversal.

The records are vertex-disjoint including their three named sites and both open supports, and avoid all protected material. For any fixed ordered bin pair I,J require in addition that the different closed I hulls between the two tips of a record be disjoint. Then
\[
                         \#\text{records}\ll n^{1-\beta/150}.    \tag{1}
\]
The proof does not require disjointness of those full hulls across different ordered bin pairs.

One can also start with shorter consecutive bins of size \(o(B)\), first discarding those meeting protected arcs. Assemble unbroken adjacent bins into larger bins of size at most B without splitting any, using greedy packing. There are \(O(n/B+n^{\beta/8})\) resulting bins. The lone y cannot have joined the same new bin as x,z if it was outside their original bin. Indeed it would lie outside their old gap, and the two actual proper crossings would substitute for their respective spans within that new bin. These spans would both be zero modulo g, impossible. The disjoint-hull condition must be used on the resulting larger pairs.

## 2. Which paths can be used in the free interval

Drop records with either price exceeding Q, losing \(O(n/Q)\) records. Within each unordered bin pair retain the more frequent direction of the two-tip side. Use the hull between x,z as the footprint in I and the singleton y in J. Within this list the footprints on either side are disjoint.

In common cyclic senses on the bins the two lists of footprints are oppositely ordered. Otherwise select either tip of one record and a fixed tip of a second record in agreeing order. The two chosen crossings replace the two intervening rail gaps, giving one circuit by interlacing. Switching to the other tip still gives one circuit. In the two **whole bins** the pairing of their outside ends is the same, joining initial ends to one another and final ends to one another. Their total prices differ modulo g by the nonzero signed separation of the two possible tips. This contradicts exactness. The test includes both whole intervals between the priced endpoints, with all unaffected parts of both bins taken in their required directions.

Read the two bins so that their footprint lists are now in the same order, one direction reversed relative to C. Call this the spine. The rank of a site is the number of first footprint sites at or before it in this orientation. Each footprint has just one rank. For any open rail interval whose two ends differ by D ranks there are at least \(D-1\) whole footprints strictly inside. Cutting at a footprint itself can spoil only its own index. A crossing of a given record can be used at **either** of its own named tips in a rank test.

The five-path test of [the matching proof §2](exact_bad_matching.md#2-a-freed-interval-cannot-face-five-bad-paths) is now replaced by the following two-record test. Suppose an actual one-circuit activation has freed an open segment on one bin and kept a segment on the opposite bin intact. Two otherwise untouched records cannot have their entire footprints in these respective segments. Indeed take the detour between the two intact tips via the two selected crossings and the unused segment between their tips on the free side. These are separate tests, keeping one record fixed and varying x,z on the other. They maintain the activated pairing at all outside ends. The price change is \(\pm|x-z|\bmod g\), since one of the two intervening rail lengths changes by this much and the two crossings have the same residue. The statement holds whether the flexible side was freed or stayed intact. On the intact side both alternative gaps are in the same intact segment. On the freed side both alternatives miss the whole activated route until the two true connections. This is why the **whole** footprints were specified.

## 3. The rank bounds and the metric test

Apply [exact bad matching §§4–6](exact_bad_matching.md#4-short-paths-at-a-spine). We give the adjustments, including sites of a query that lie inside an old footprint but are not any selected tip.

* Use all retained indices of each spine instead of the monotone sublist selection in §3 there. Discard spines shorter than \(1000Q\). A site is central between ranks \(l/10\) and \(9l/10\) for spine size l. When avoiding a proper path of price t, exclude a record if **either** of its two physical crossings meets that path. There are at most \(t+1\) such records by the stipulated disjointness. In addition discard ranks at the query endpoint sites to avoid partially cut footprints.
* A proper same-bin path has rank displacement at most \(t+10\). Otherwise replace its gap. There are two untouched whole footprints on the free segment linked to the intact opposite side. Use the two-record test. A query longer than l needs no comparison.
* A proper crossing with at least one central end has rank displacement at most \(100(t+1)\). Suppose the ranks are a below b at the two sides with a larger difference. Use the first untouched index strictly between a and b as a second crossing. Since the two bins are oppositely oriented on the ring this restores one circuit. Two further untouched indices strictly between that index and b have whole footprints in the free gap of the high side and on the intact tail of the low side. The test applies. Here too we only make comparisons at \(t<l\).
* For each third bin K, consider proper paths of cost at most Q from central sites on one side. Two sources separated by more than \(10Q+40\) ranks have the same K site. Otherwise an intersection off the ring violates the same-bin test after joining and simplifying. For disjoint paths use the two gaps and paths as an activation. If two circuits result, two whole guard footprints lie in the exterior tail opposite the partner bin, avoiding both paths. Join the circuits by these guard crossings as in the original proof. The central margins allow the guards, and their opposite gap has no point in the interior footprint range of the untouched middle records. Two such middle records suffice for contradiction.

Consequently each third bin costs \(O(Q)\) consecutive excluded ranks or a single recorded target. Use the cuts and the singleton targets of the cited §§5–6. In particular remove **any** index having a named tip among the singletons, at cost once per marked site. In the interval construction take the first site of each footprint at each retained endpoint rank. If an interval intersects another on the same bin then one endpoint is in the other interval. From this **actual** endpoint its record has a short proper crossing to a site outside the singleton set, contradicting the exclusion on the other interval. This uses no disjointness of the full footprints as between different bin pairs.

The averaging and cut proof uses only these rank bounds, the disjoint rail intervals and the original physical metric. There are \(O(k^3)\) stretches. Drop those shorter than \(Q^3\) and choose endpoint ranks in the first and last quarters to pay the \(300(Q+1)\)-rank margins at total cost \(O(n/Q^2)\). The actual source balls through \(\lfloor Q/2\rfloor\) in the off-ring graph are disjoint for different stretches by the short departures just excluded. The common cut cover has size \(O(k^3+n/Q)\), in addition to the original damage and reservations. As in the cited §6 the sum of intrinsic end-to-end distances is \(O(n^{1-\beta/150})\). Each shortest path changes rank by at most 200 times its cost, by splitting at all ring visits. Thus the total spine sizes obey (1), with the \(O(n/Q+k^3Q^3)\) preliminary costs absorbed.

Neither proof calls for an identification of x with z, an extra edge at the shared y, or a simultaneous use of the two routes offered by a single record.
