# A linear matching on one flank must have short spans

31 December 2026 UTC. This applies [exposed matchings](exposed_matching.md), [the two-rail exclusion](linkage_matching_exclusion.md) and [the maximum-score cut](long_marked_linkage.md). The central-slot argument uses a change of the specified independent slot. The rung prices here may be arbitrary.

## 1. Statement

Use the lowest macroscopic opening with marker e, a slot g of maximum tending to infinity and maximum-score tracks P,Q as in [long marked linkage §1](long_marked_linkage.md#1-results). For any fixed \(\delta>0\), there are \(o(M)\) pairwise vertex-disjoint proper returns to P with both tips on P and separated there by at least \(\delta M\) logical steps. A proper return has open interior off **both** tracks and is not a track step or either mark. The result includes direct edges. It holds also when Q is a singleton and with the two tracks interchanged.

In particular, after removing \(o(M)\) sites, every remaining component off the tracks has all surviving track contacts on just one flank and in an interval of \(o(M)\) steps there. No further incidences to removed sites are suppressed in actual degree tests.

## 2. Two portions of P

Assume a contrary linear list. Fix \(\epsilon>0\) smaller than one quarter its lower coefficient on scale M. Use [the finite cut on the two tracks](long_marked_linkage.md#1-results). As in [the matching proof §5](linkage_matching_exclusion.md#5-all-vertex-disjoint-rungs-on-maximum-score-tracks), discard returns meeting the bounded off-track set or the at most \(\epsilon M\) exceptional track sites. Keep a linear subfamily with one record per remaining component off the tracks and the bounded cut, retaining direct records. Thus any one auxiliary proper passage interferes with only boundedly many selected returns away from the rails.

Use a fixed partition into intervals of fewer than \(\delta M/4\) sites and choose two intervals containing the earlier and later tips of a linear sublist. Traverse the original terminal path so that P precedes g and Q follows. Cut P at one logical edge f in the gap, leaving two subrails X and Y oriented **toward f**. The terminal traversal reads
\[
                        X,\ f,\ \overleftarrow Y,\ g,\ Q .
\]
Denote the new list size by m. Rank the selected tips separately on X and Y from their outer ends, assigning to any site the number of selected tips up through it. The correspondence of the two lists is a permutation \(\pi\).

The two ranks of every matched pair differ by \(o(m)\), uniformly. Indeed shortcut by the corresponding proper passage in place of f and the two inner tails of X and Y. The two prefixes are kept, and g remains. A macroscopic rank difference leaves a linear list with exactly one tip retained: among the two prefixes the numbers of tips differ by the rank difference. Their other tips lie on an omitted interval. This contradicts the [exposure test](linkage_rank_alignment.md#1-setting), with g the independent reserve. We may discard the bounded number of returns meeting any auxiliary connector. All tests use actual prices, for instance the minima for the path bound.

In fact the X and Y ranks of **any** two P contacts of any original resource differ by \(o(m)\), allowing both on one subrail. For contacts on opposite subrails take their proper passage alone as above. For contacts on the same subrail replace just the indicated interval, keeping f and g. A long rank gap would expose all the other tips on the opposite subrail, again impossible.

Each original resource therefore has \(o(m)\) of the selected returns. Delete every return in an original resource meeting the bounded off-track cut. Their total is still \(o(m)\). Each remaining original resource has at most one selected return. Keep all the ranks just defined, even at removed records. In every interior rank interval of fixed positive relative size there are linearly many surviving records with both ranks inside it, by the uniform alignment.

## 3. A uniform price bound in the central part

Every slot on P strictly inside ranks \([m/3,2m/3]\), and **every slot touching or internal to any original resource with a P contact in this range**, has maximum at most some fixed J. To see this suppose a sequence of such slots h has diverging maximum.

In a component resource take a proper connection containing h with one end at the given P contact. First take any proper passage through h by [the auxiliary-vertex argument](linkage_rank_alignment.md#4-a-different-reserve-rules-out-reversal). If necessary connect the given contact to its open part by a path in the component up to a first hit, then use the half containing h. This is an argument in the logical graph, so the whole slot h remains available. A direct resource is immediate.

When both ends are on P, they have central ranks up to \(o(m)\). Install the passage as a shortcut between them. For h on P itself simply keep the old path. The new terminal path through h retains both tips of linearly many records at ranks between \(m/20\) and \(m/10\), with h strictly between their tips. These records remain proper rungs, **through different resources even relative to this new path**. In fact each of their original resources had all its P contacts outside the omitted P portion by rank localization. This also holds if the shortening skipped f and both inner tails, since those ranks are all at least \(m/3-o(m)\). No Q site was omitted. No such open component can therefore merge with any other through an omitted rail site. The new passage used only a different resource. The edges of direct station records remain unused. This contradicts [the arbitrary-rail matching exclusion](linkage_matching_exclusion.md) with h as reserve, which needs no maximality of the new linkage.

If the second end of the passage lies on Q, take the whole passage instead of the intervening part of the original terminal path, omitting g. Both when starting on X and when starting on Y, this keeps the early X starts and omits all their early Y partners. The rung supports miss the new connector and the skipped partners lie on a wholly unused rail interval. The [exposed matching test](linkage_rank_alignment.md#1-setting) now applies with h as reserve. In case Q is a singleton the same argument uses the last terminal as the endpoint. These contradictions establish the claimed J without an upper bound on the other slots.

## 4. The other track cannot carry the boundary

Take both subrail strips on a common rank interval well inside \([m/3,2m/3]\) of length at least \(m/20\). Choose its two ends by averaging over two separated ranges of linear size so that the rail sites within the boundary buffers number \(o(m)\). Use a buffer wider than every resource's P rank span plus three, still \(o(m)\). This is the same averaging as in [the rank proof](linkage_rank_alignment.md#4-a-different-reserve-rules-out-reversal), since the total logical rail length is \(O(M)=O(m)\).

Write D for the two strips. Keep D, their rail steps, and every original resource touching D whose P contacts are all in D. Keep also its actual Q contacts, with no Q steps. All retained slots have maximum at most J by §3. Outside Q the only logical degree losses are on the indicated D buffers, by the full contact rule.

Use the \(o(M)\)-site separator from [the full matching exclusion §5](linkage_matching_exclusion.md#5-all-vertex-disjoint-rungs-on-maximum-score-tracks) to cut D from Q, restricting the separator to this graph. A surviving connection would indeed yield a proper P,Q rung by trimming. Keep the components after the deletion meeting D and put back the removed sites with their incidences to the kept components. Mark them and the boundary buffers. Every remaining unmarked site has its full star. In particular no retained component before restoration could contain a Q contact. Consequently [marked slot loss](marked_slot_loss.md) bounds the order by \(o(M)\), since the logical three-neighbor property holds by the original 3-connected skeleton. This is impossible as the graph includes all of D. When Q is a singleton one may simply mark and remove that site as the separator. This proves §1.

## 5. One simultaneous cut

For fixed \(\delta>0\) partition each rail into boundedly many intervals of at most \(\delta M\) logical sites, allowing a final remainder and small rounding. For each pair of nonconsecutive intervals on the same rail, take a separator in the graph induced by the two intervals and the vertices outside both rails, omitting all rail edges and the two marks. A vertex-disjoint family connecting the intervals trims at successive visits to the two intervals to give that many disjoint proper returns. The two tips are separated by at least \(\delta M/2\) for large M using equal full bins followed by a final short one. Thus each separator costs \(o(M)\) by §1 and vertex Menger. Take their union with the \(o(M)\) separator between P and Q. One may also include all endpoints of both marks.

No component outside these sites and the two rails has fresh contacts on different rails, or on nonconsecutive intervals of one rail. The same conclusion applies to each surviving direct nonrail edge between rail sites. The cuts allow rail endpoints to be deleted. Send \(\delta\) to zero sufficiently slowly, taking the threshold for each fixed \(\delta\) after summing its bounded list of costs. This gives one simultaneous \(o(M)\)-site cut and the uniform \(o(M)\) span restriction. It can be enlarged further. In any later comparison, incidences to this cut are actual missing incidences unless restored separately.
