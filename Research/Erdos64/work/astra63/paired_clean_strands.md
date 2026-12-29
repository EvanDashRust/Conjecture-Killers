# A linear clean-strand bound using six-steps only at paired sites

29 December 2026 UTC. Written extension of [clean strands](clean_strands.md) and [the one-exception lemma](leaf_gcd.md). Work on a finite simple bare network \(F\) with poles \(x,y\), 2-connected after adding \(xy\), or just a single edge. Exclude squares and octagons. Mark all internal bivalents except \(d\) exceptional ones. Require no two marked sites joined by a two-edge path. Call a marked site paired if it has a marked bivalent neighbor. Exclude a six-edge path only when **both** endpoints are paired. The endpoints need not be partners of each other.

If all simple pole-to-pole lengths agree modulo an integer \(g>2\), then
\[
                      |V(F)|+|E(F)|\le 4000(d+1).
\]
This includes a constant pole-to-pole spectrum. The tests hold when the marked bivalents have direct bare or weak arms satisfying the inter-arm tests. Indeed two adjacent marked sites have both arms bare.

## Changes in the proof

Use the rooted decomposition, band estimates and charging in clean strands. The zero-exception argument uses just the two-step rule and short cycle exclusions. As checked in the one-exception lemma, the six-edge paths in the single-hole rigid calculation all end on genuine stretches of length three, whose two interior sites are marked and paired. Thus the single-hole rigid classification remains unchanged.

In a run of retained nodes with one exceptional child and no new exception, list the nonseries entries as in [the unary calculation](clean_strands.md#bounding-a-run-by-hand). A possible rigid entry must be first. In its predecessor test the only six-edge use has both ends on length-three stretches. For consecutive parallel entries \(P_p,P_q\), with bypass lengths \(p,q\in\{1,2,3\}\), write \(r\) for the sum of the two intervening flank lengths. Then \(p\equiv r+q\bmod g\), \(r>0\). The matching rule and the short-cycle tests in that argument still give the following restrictions.

* Two stretched bypasses cannot be consecutive. The sole numerical possibility is \(P_2,P_3\) with both flanks unit. The complementary six-edge arc of the adjacent marked sites in \(P_3\) is prohibited.
* \(P_2\) has no successor. After \(P_3\) the only possible successor is \(P_1\) with both flanks unit.
* Three consecutive \(P_1\)'s are impossible. The sum-five exclusion and the last sum-four exclusion in clean strands both use paired sites on length-three stretches. The other exclusions use squares, octagons or the matching rule.

Allow a third entry after \(P_3,P_1\) unless a valid paired test rules it out. In particular \(P_3,P_1,P_3\) is still impossible. The last flank pair has at least one unit flank. Go two steps out of the first stretch on the opposite side, along that first unit flank, across the middle bypass, along the chosen unit flank, and one step into the last stretch.

It remains to exclude \(P_3,P_1,P_1,P_3\). The flank sums are \(2,g,g-2\) with \(g=3\) or 4. Indeed the middle sum is a positive multiple of \(g\) at most six, with five and six excluded as above. The last sum is one or two by the matching restriction and its congruence. The two longitudinal flank lengths from the first to the last stretched bypass therefore sum to \(2g\). If the shorter is at least two, it is between two and four. If it is one, that side has only the initial unit flank and two subsequent zero flanks. Go instead along the opposite initial unit flank and cross the first \(P_1\), reaching the same final pole by a two-edge path. In each case a path of length two through four between ends of the two stretches extends to six by taking one or two interior steps in each stretch. The extensions have paired endpoints. The intermediate route is simple because the flanks and bypasses have private interiors, and zero flanks only identify the successive poles on one side.

There can therefore be at most one \(P_3\), at most two \(P_1\)'s on each side of it, and possibly a final \(P_2\). This gives at most six parallel entries and one initial rigid entry. With the series entries the run length is at most fifteen. For \(d>0\) the original retained-tree calculation now gives at most \(32d\) retained nodes. Its link and site accounting yields at most \(2+118\cdot32d+6d\), as required. For \(d=0\) the single clean path of at most three edges suffices.

In particular any 2-connected bare block of a marked tree of blocks whose chosen prices fail the all-pairs gcd condition has order at most \(4000(d+1)\), where \(d\) counts its bivalents lacking direct arm tests. This statement does not by itself bound those sites or their distance to actual terminal leaves.
