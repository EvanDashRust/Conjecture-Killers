# Pass 408 addendum — eliminate exterior rank with a full-graph packing

29 December 2026 UTC. This changes a specific choice in [Pass 408](Pass-408.md): take a maximum-cardinality disjoint cycle packing in the **whole logical atom**, not only its low induced graph. Its full complement is a forest. Therefore the remaining high-to-high paired paths have an acyclic projection and the exterior near-rank term disappears entirely. The price of the change is explicit: account for the excluded packed high vertices' genuine surplus incidences. This is a rank-free conditional forest bound, not an unrestricted upper ceiling.

## 1. Full complement and actual boundary

In the finite opened logical atom G take a maximum-cardinality collection of vertex-disjoint simple logical cycles. Among maximum packings minimize the sum of the phases using the globally fixed weak/bare interval choices. One may first minimize the number of high sites used and then the phase sum: the low-only smaller-phase ear comparison of Pass 407 is still valid because replacing a low parent by a low cycle changes neither cardinality nor high-site count. We do not use a replacement through an extra high site under that optional tie-break.

The full complement of the selected cycle vertices is a forest: any cycle in it would enlarge the packing. Retain q good **low-only** packed cycles with at most X marks and individual phase D>16KZ, where P>=4, Z=3X+1+2P and K satisfies the requirements of Pass 408 Section 5 for the free high labels and q cycles. All their P407 mixed-phase, low-return and P408 high-access comparisons are still licensed. For a low return, its open interior avoids the entire full packing and uses only low vertices, so a shorter-phase low cycle would contradict the same tie-break.

Let H_f be the high sites outside the full packing, h_f=|H_f|, and F_0 the low sites outside the full packing. The induced complement on H_f union F_0 is a forest. Put f=|F_0| and c=#components of its induced forest. The excluded packed vertices are all sites of cycles not among the q good low-only cycles. Define

    b_partial = #actual edges from F_0 to excluded packed vertices.

If b_low is the count of excluded packed low sites and H_p the high vertices on any packed cycle, then

    b_partial <= b_low + sum_{v in H_p} (deg_G(v)-2).

Every low packed vertex has at most one surplus incidence and every packed high vertex uses exactly two of its logical incidences on its cycle. The right hand side is an upper bound, not a count of distinct contacts or independent connectors. In contrast to a low-only packing, one must not charge each packed high vertex just one edge. Its potentially many actual surplus incidences are the new boundary term.

## 2. Improved pairing and acyclic high-high projection

Every edge from F_0 to H_f or any packed vertex is a token. After adjoining token leaves the trees have maximum degree three, exactly as before. The number of tokens is m=f+2c-d, with d<=6 the total original logical degree deficit at marker endpoints in F_0. Because the whole complement is a forest, no pair between two free high labels can make a loop (of any length); the forbidden triangle case of Pass 408 simply cannot occur.

Root each token tree. At a nonroot vertex collect direct tokens and at most one unfinished token per child. There are at most two, because the parent edge occupies an incidence. With two, join the incoming paths through the vertex and return no token; with one, pass it upward; with zero, do nothing. At the root there are at most three; pair two if possible and discard the remaining one if any. Token leaves are simply placeholders for actual incident edges. This gives at least (m-c)/2=(f+c-d)/2 pair paths with disjoint open F_0 supports; at most one token is unused per component. A used vertex never passes an unfinished token upward. Long paths of more than P logical edges consume at least P distinct F_0 sites per path and so number at most f/P.

In particular the short path bank has size at least (f-6)/2-f/P. Its classes are:

* paths meeting excluded packed vertices, at most b_partial (each one uses an actual boundary token);
* paths between and returning to good low cycles, at most A(q,Z) from Pass 408 Section 5;
* paths from free high labels to good low cycles, at most B(h_f,q,Z) from that section;
* paths between free high labels. Every one lies in the full complement forest, with genuine disjoint open F_0 support. Their projection on H_f is also a forest: a loop, pair of parallel edges or ordinary simple projected circuit would lift to an actual simple circuit in the full complement. Thus at most max(0,h_f-1) such paths can exist, without any price, signed-cost, or near-rank term.

Consequently

    (1/2-1/P) f
       <= b_partial + A(q,Z)+B(h_f,q,Z)+max(0,h_f-1)+3.

The coefficient is at least 1/4 for P>=4. Here A(q,Z)=625 max(0,2q-3)(4Z+5)+q(114Z+50) and B(h_f,q,Z)=300(4Z+1)(h_f+q), with classes involving q=0 set to zero if desired. In particular there is no exterior rank term whatsoever. Compare Pass 408 (6), which used a low-only packing, avoided triangle loops at a further pairing loss, but could not remove high-label circuits within its complement. The full packing has turned that repeated-label exterior obstruction into actual high vertices lying ON excluded packed cycles, paid for by b_partial.

This is a usable alternative depending on the genuine boundary. If no packed cycle uses high sites then b_partial is at most the number of excluded low sites, and the bound is rank-free with no additional high-cycle cost. In general the high-containing cycles are at most |H_p| in number, but neither their logical order nor their surplus incidences are bounded by their number. Bounding the latter or exploiting their actual locations is the next problem. The full arbitrary-degree order ceiling has not been established. No physical path price cap, fixed relative gap, or new Lean proof is claimed.

The attached independent control constructs full complement forests with designated free labels and low-site subtrees, tests the token pairing and acyclic free-high projection, and verifies the incidence ledger on finite fixtures.
