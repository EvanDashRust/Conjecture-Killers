# Reassembling a path with paired intervals and ordinary changes at its ends

29 December 2026 UTC. The following is a finite combinatorial consequence of [the parity lemma](gap_parity.md#1-permuting-endpoint-assignments). It permits **deleting a whole interval** when a paired interval can absorb the length. No simultaneous traversal of a cheap and a long route on the same support is used in this conclusion.

## A path with two sorts of segments

Use names \(0,1,\ldots,k\) in path order with \(k\ge1\). Partition its edges into single edges and pairs of edges. A single edge has one alternative name at each end, different from that end's original name. Both changes can be made independently, though a loop is useless.

For any pair write the four ends in path order as \(p<q<r<s\), with original edges \(pq,rs\). We allow either of the following replacements for this pair.

* Retain both original edges or use the two edges \(ps,qr\) together.
* Use just one edge of the list \(pq,rs,ps,qr,qs\).

Then some nontrivial choice yields **one simple path from 0 to k**. It uses every selected edge, and may omit internal names. No hypothesis is needed on the relative orders of different pairs. In particular one need not prove that the pairs form a noncrossing matching.

Give the two ends of the edge \(pq\) the same alternative r. Give both ends of \(rs\) the alternative p. These are only formal options at this stage. Now every end has exactly two options, so by the parity lemma choose a nonidentity assignment giving a spanning path between the original ends. The following are **all** possible assignments on a pair after excluding loops and parallel edges. The first two columns show the formal edges, preserving their endpoint order for display only.

| First | Second | Name removed | Actual use |
|---|---|---|---|
| \(pq\) | \(rs\) | none | both originals |
| \(pq\) | \(rp\) | p | \(qr\) |
| \(pq\) | \(ps\) | p | \(qs\) |
| \(pr\) | \(rs\) | r | \(ps\) |
| \(pr\) | \(ps\) | p | \(rs\) |
| \(rq\) | \(rs\) | r | \(qs\) |
| \(rq\) | \(rp\) | r | \(pq\) |
| \(rq\) | \(ps\) | none | both \(ps,qr\) |

In each row removing a name, the two formal edges are consecutive in the spanning path. The removed name has degree two there, is not a terminal, and has no other incident selected edge. Suppress it. All such suppressions can be made together since each name removed uses two edges of a single pair and the pairs are disjoint as sets of edges. The result is a simple path between the same terminals. The original row requires every formal option of the pair to have been left unchanged, so some operation was nontrivial. The two \(qs\) rows remove different names and both are included.

## Required physical passages

Here is one direct way to use the combinatorial result. The number of names may be any fixed finite number in an asymptotic sequence. They mark successive checkpoints on a real path P of length b, with a gap of at least g immediately below b. Take \(g\to\infty\). Treat each physical segment as bounded by its two checkpoints, with adjacent segments sharing just one site.

For a single segment allow the genuine two-end options of the parity lemma. In particular the departure at either end must keep the middle portion in the same segment intact, and it leads by a private route to the alternative checkpoint. For paired segments the required options use the following supports.

* The original two paths are the old segments themselves.
* For \(ps,qr\) together one needs two **disjoint** physical paths, one at each end of the paired strips when the second rail is oriented from s toward r. For instance use one joining rung toward the middle from each end, with a small interval omitted between the two turns.
* For any single edge in the list one needs just **one** path of nearly the combined length between the indicated sites. For \(ps\) or \(qr\) a turn near the opposite end suffices. The longitudinal choices \(pq,rs,qs\) require an actual traverse of nearly the combined length. The \(qs\) choice may be obtained by using a \(pq\) traverse on an interior trim and one extra rung at the first end to exchange its entry side, provided the trim and the end rung have the required disjointness.

Each passage uses its endpoints only once. It must avoid **all other checkpoints**, whether or not the formal assignment deleted their names. It must also be private from other selected operations off its own named endpoints. In particular, an earlier choice of alternatives is not a license to reuse a physical interior as part of another pair or a single change. It suffices to arrange these conditions after learning the formal assignment. No particular orientation through an operation is required.

Compare total costs within one operation, measuring a pair against **both** original segment lengths even when only a single new edge is used. It suffices that each changed operation saves strictly and the sum of all savings is below g. For example every changed operation may save between \(\delta_1 g\) and \(g/(3k)\) for some fixed \(\delta_1>0\). Then concatenate in the simple path order of the first part to get a forbidden length. If single-end arrivals are within \(o(g)\) of their stated checkpoints, allow correspondingly small disjoint joining neighborhoods with no other passage in use there, as in [the physical parity construction](gap_parity.md#2-a-simple-physical-rerouting). The positive lower bound on the savings then absorbs all endpoint errors. When an arrival shares a checkpoint with an unchanged end, the unchanged passage must approach along a clear ordinary terminal segment to allow this adjustment.

## One ordinary change can pay for its opposite

The single segments need not have ordinary private offers at **both** ends. In a paired region suppose two such ends are A and B, with segments X and Y running from A and B respectively in the corresponding directions. A linkage within this region joins \(x_2\) near A on X to \(y_2\) near B on Y. On X choose a point \(x_1\) **farther** from A than \(x_2\), with an ordinary change to some checkpoint H different from A. Formally give X the alternative H at this end and give Y the alternative A at its end. This rule applies to disjoint pairs of end occurrences, with all their small end portions disjoint, also from any chosen portion at the far end of either segment. As before assume the links are private, apart from the designated terminals.

Here is how to use any resulting spanning assignment. Distances in the following table are the old physical lengths of the respective end portions. Write \(a_i=d_X(A,x_i)\), \(b_2=d_Y(B,y_2)\).

| End changes | Physical use | Gross saving before paying for links |
|---|---|---|
| neither | unchanged | 0 |
| X only | change at \(x_1\) to H | \(a_1\) |
| Y only | join the two segment interiors at \(x_2,y_2\) | \(a_2+b_2\) |
| both | X changes at \(x_1\), Y goes from \(y_2\) through \(x_2\) back to A along X | \(a_1-a_2+b_2\) |

Indeed when Y alone changes, the segments meet at A in the formal path. There is no other selected occurrence of A. Suppress this join and use the linkage instead. When both change, the X portion back to A is free because \(a_2<a_1\). These modifications are at distinct physical end portions. A join suppressed this way uses two single-segment ends and therefore cannot be among the suppressed names of the paired-segment table. Even consecutive suppressions are valid since the intervening segment interior remains.

As one sufficient choice, take \(0<a_2<a_1/2\) and all three end lengths positive, small fixed fractions of g, with links and arrival errors of cost \(o(g)\). This makes every actual change strictly save on that scale. Both links in this end test are disjoint internally whenever they are short proper ears and the gap holds. Otherwise the two distinct X sites would connect off the original path at price \(o(g)\), giving a forbidden saving. Compatibility with the **other** end tests still needs checking in the ambient geometry.

In particular, if near one boundary of paired rails there are arbitrarily close original star options on X and arbitrarily close actual rung pairs with both displacements positive, no ordinary star option is needed on Y at that boundary. Choose the star first, then the rung closer to the boundary. This section need not be used at an end of a full paired segment of the first table.

The [finite controls](check_paired_strip_parity.py) with [receipt](check_paired_strip_parity.txt) test 77,034 endpoint systems and trace 237,356 nonidentity lifts. All pairings of disjoint nonadjacent edges and alternative names are included through four segments. Larger cases through eight use seeded alternatives, and the choice of mixed end pairings is seeded throughout. All eight paired rows and all four mixed cases occur. The paired prices are synthetic capacities. The controls do not verify the geometric assembly in [the interval partition](strip_partition.md) or the local longitudinal existence assertion.
