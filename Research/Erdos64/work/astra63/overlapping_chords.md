# Arbitrary overlaps of chorded hexagons

**Finite theorem, no order minimum.** In a finite simple dyadic-free subcubic graph G take the induced subgraph F on the union of any collection of six-cycles with a chord. No disjointness assumption is needed. Put \(b(X)=3|X|-2|E(F[X])|\) for \(X\subseteq V(F)\). Then every nonempty X has deficit at least three. At deficit three X lies in **one piece of at most seven vertices** in the decomposition below. In particular every two-defect candidate requires a vertex outside this coverage even if the six-cycles are allowed to overlap or cross the boundary of the candidate. The arbitrary overlap result is qualitative for the linear loss constant. A separate explicit estimate for disjoint sites is given at the end.

## Pieces

The only possible chord on a hexagon has distance two. Two chords would produce a square. Thus a chorded hexagon is the union of a triangle and a pentagon sharing an edge. Form the edge union of the specified hexagons and chords, without yet adding other edges. Every connected piece belongs to the [short-cycle classification](six_clusters.md#pieces-and-their-turns). Only R2, R4 and R5 can occur. Each piece contains a triangle and a pentagon. In R6 the only pentagon meeting the unique triangle uses none of 6,7. Thus that piece cannot be the union of the specified cycles. The [local checker](check_overlapping_chords.py) also verifies the coverage test on the seven listed graphs. Any further edge inside one of the three surviving pieces would give a square or duplicate an edge. The remaining edges in F go between different pieces, using each available socket at most once.

Call an R2 piece R and an R4 or R5 piece L. Number R around its hexagon with chord 02. The four sockets are \(1,4,3,5\). In R4 call the socket 5 in the classification the central socket, and in R5 choose any central socket. Count an internal simple path plus one seam. The exact menus are

| Site | Turn | Prices | Slack |
|---|---|---|---:|
| R | r from 1 to 3 or 5 | 3,4,5,6 | 0 |
| R | a from 4 to 3 or 5 | 2,5,6 | 2 |
| R | s between 1 and 4 | 4,5 | −3 |
| R | w between 3 and 5 | 3,4,5 | −1 |
| L | central to either side | 3,4,5,6,7 | 1 |
| L | the two side sockets | at least 4,5,6,7 | at least −1 |

Slack is maximum minus twice minimum. Normal turns are r and a at R, and turns using the central socket at L. Use the smaller listed side menu uniformly for L. A real simple circuit of distinct sites, including a parallel pair between two, gives all sums of its menus. Its passages are physically independent.

## Return rules

A filled interval of minimum at least four and slack at least minus two contains a power of two. A miss with slack minus three or minus four would need the minimum minus one to be a power. Every circuit using L has a full interval, since either L menu has width at least three and all menu gaps are at most three.

We use three facts.

1. A circuit with only normal turns apart from one arbitrary pivot must hit, with the sole possible exception of a parallel pair with turns a,s. With an L present use slack, since the negative pivot has slack at least minus three and a normal L contributes one, or the pivot is itself an L. The pure R case is the [normal-return calculation](hexagon_defects.md#notation-and-the-local-input).
2. A circuit with two exceptional turns, one of them a side turn at L, can miss only if the other is s or if an earlier one-pivot case applies. With a side turn at L and s, a single additional a suffices to hit by slack.
3. A circuit with w at one pivot and any turn at another, all others normal, always hits. The only difficult combination is w,s. The interval is full, an a suffices, and otherwise the minimum is \(7+3j\), with j the number of remaining r and central L turns. Its predecessor is divisible by three.

At each R choose a pairing of \(\{1,4\}\) to \(\{3,5\}\) avoiding a pairing of two seams to the same site. This is possible by [the normal pairing argument](normal_tracks.md#pairing-all-r-sockets). Indeed only a,s can miss on parallel seams. At most one normal pair can be prohibited at a site, since both candidates involve 4 and the other end must use its unique s partner. Pair holes as well, where a hole is a socket with no seam.

Follow the paired R turns, stopping at L sockets and at R holes. Call the resulting paths tracks, including a direct seam and an isolated paired pair of holes. There is no closed track or return to the same L. More generally a walk with paired R turns and normal L turns, without immediate reversal, cannot repeat a site. A first repetition would give a simple circuit with just one pivot. A parallel exception would require the forbidden paired turn at its intermediate R. The same argument applies to each track separately.

## Two normal arms from a common start

Consider different arms starting at one L, with all internal turns paired at R and normal at L. Suppose their only common internal sites are R sites. Each such common R is used by the two different pairs. In the applications this follows from using different tracks. Order both arms outwards from their start.

They have at most one common R. To see this take the first common R on the first arm, U. The two prefixes to U have disjoint interiors. Their circuit forces the side turn at the starting L and s at U by the return rules. If V is the next common R along the first arm, its intervening segment and the segment between U and V on the other arm form a simple circuit. If V is also later on the second arm, the turn at U is w since the two arriving sockets were 1 and 4. This is impossible by rule 3.

If V comes earlier on the second arm, the joint turn at U is normal. By rule 1 this circuit must consist of parallel seams between U and V, with a at U and s at V. In the first prefix circuit replace the seam going from V to U on the second arm by the other of the parallel seams. At V this still gives a normal turn, since the seams there use 1 and 4 and the arrival uses 3 or 5. At U it gives a normal turn from the first arm's arriving socket to its continuing socket. The site sequence has not changed. Only the starting L turn can be exceptional now, impossible. This proves the assertion.

## Compressed graph and its holes

Use one trivalent vertex for each L. A track between two L sockets is an edge of this graph. A missing L socket or a track from L to a hole gives an open end. Each track joining two holes uses two further holes. Keep all three sockets at L even when some are open.

**Every simple circuit of this graph requires at least three side turns at L.** A loop is already excluded. With zero or one side turn, start at that pivot if present and expand the whole circuit. A repetition of an R would close a subcircuit with at most one pivot by taking the segment not passing through the exceptional L. Thus the expansion is simple and hits. With exactly two side turns at A and B, expand the arcs between them as two arms starting at A. Each is simple, and they share at most one R by the preceding argument. If disjoint internally the total slack is at least minus two and we have a hit. At a single common R the prefix circuit from A and the corresponding circuit from B would both require s there. They use disjoint pairs of sockets, so this too is impossible.

From any L, starting on any of its sockets and proceeding normally at later L vertices, one eventually reaches a hole. A first repetition would give a forbidden circuit with at most one side turn. Different starting sockets cannot reach the same hole. A first meeting would give a simple circuit with at most two side turns, using two internally disjoint prefixes. This applies also to two continuations which first split at a later site, by starting the argument there. Consequently the presence of any L requires at least three holes.

Suppose the whole assembly has at most three holes. If there is no L, the pure R theorem applies since the number of holes is even. Otherwise there are precisely three holes, all reached from each L. No track joins holes. A central socket cannot connect to another L. Starting at that other L toward the central socket would give two possible normal continuations there, reaching two distinct holes in addition to the holes reached by the other two initial directions. Therefore every central socket ends in a hole. The number of L vertices is odd by parity and at most three. With three, the side connections form a triangle since loops and doubles are impossible.

## Finishing the three-hole case

For a single L there are just its three paths to the holes. The central path cannot meet either other path at an R, by the normal return rule applied to a first meeting. The two side paths share at most one R. Every R must occur on two tracks. Hence at most one R is present. If there were one, both of its contacts to L would be direct, which would already give a dyadic on that parallel pair. The one L alone remains.

Suppose now there are three L vertices. Two central tracks cannot meet at R. Concatenating them through their joining edge of the triangle gives a walk normal at both L sites and paired at R, which cannot repeat a site. Likewise a central track cannot meet a side track incident to its L.

Nor can it meet the opposite side track. If the two tracks share an R, there is a shared R at which the pairing can be switched to the other normal pairing without pairing a double connection. Indeed the only obstruction to switching is a parallel pair using a at the present site and s at a neighboring R. The same two tracks use the two seams to that neighbor and hence also meet there. At that neighbor a prohibited turn would have to use socket 4, already going to the first site. It would require a third seam between the two sites. This is impossible since every pair of three seams would have to involve 4 at each endpoint.

At such a switch the two tracks exchange partners among their four ends. The former central L socket therefore becomes connected to an L of the opposite side. To check this, cutting both tracks at the shared site gives four segments. The new pairing joins the two segments of the first track separately to those of the second. The new pairing obeys the no-parallel-return rule everywhere, so all the preceding three-hole deductions apply anew. In particular the new tracks are simple and the central socket must lead to a hole. This contradiction excludes the meeting.

It follows that every R occurs on two of the three side tracks. Each pair has a common L endpoint and has at most one common R. Hence at most three R sites occur. If two tracks from one L meet at U, their prefix circuit needs the side turn and s, and all other turns r since one a would suffice. There are at most two other sites. With j equal to zero, one or two r turns, the price interval is \([8+3j,12+6j]\), hitting 8 or 16 each time. Thus no R is possible. The triangle of direct L connections also hits 16 from its three side turns. This proves the classification of whole-site unions.

## Partial sites and the host

In a nonempty union of entire sites the deficit is at least four except for a single L. Each proper nonempty part of a site has at least two incident rim or other internal cut edges by bridgelessness of the piece. A set X of deficit at most three therefore splits at most one site P. If X also contains a nonempty union W of whole sites, write a for the contribution of those vertices to the deficit of X, and k for the number of seams from them to the part of P in X. Then \(a\le1\) and \(a+k=b(W)\ge3\). Adding the rest of P gives a union with at least two sites and deficit at most \(a+4-k\le 1+2a\le3\), impossible. Within a single site the small table check gives no nonempty subset of deficit below three. Thus the claimed restriction on X holds.

As in [the host argument](hexagon_loss.md#from-a-missing-incidence-site-to-a-3-connected-host), mark the bivalents of F. There are at least three if F is nonempty. Every nonempty subset avoiding those marks has at least three outside neighbors, since otherwise adjoining all outside sites with two or more contacts would give deficit at most two. Complete the marks to a clique. Apply [bounded-degree linear loss](linear_loss.md) to F inside that host. Thus \(|F|\le C b(F)\) with an absolute unevaluated C. In particular the uncovered vertices in any cubic dyadic-free graph have positive linear density even for **overlapping chorded** hexagons.

## Qualifying subsets in the disjoint case

For disjoint chorded sites [Vivian 273](https://github.com/EvanDashRust/Conjecture-Killers/blob/9a0404e0232d19790636baa14fefb88dae3061e1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-273.md) strengthens the [first sampling argument](linear_tracks.md). It counts unmarked positive positions deep inside the two end segments and the bridge intervals. Each deep event with eight such positions on either side requires at least nine distinct partner tracks to be absent, since a pair of tracks meets at most twice. Its sharp charge on selected socket pairs gives the estimate \(n_R\le74B\) in their notation. I checked the interval and expectation argument and replayed the 32 top-level Lean theorems under 4.38.0-rc1 with a fresh kernel, 1,667 declarations using only the standard axioms. The track geometry remains written.

This improved estimate excludes even **partially intersected** qualifying subsets. Take any nonempty X in the induced union of disjoint chorded sites, write \(b=b(X)\), and let j,p count whole and partially retained sites. The p partials cost at least \(2p\), leaving at most \(b-2p\) units charged on the whole sites. On deleting the partials we lose at most \(4p\) additional incidences there. The whole-site subfamily therefore has deficit at most \(b+2p\le2b\), and
\[
            |X|\le6j+5p\le 6\cdot74\cdot2b+5b/2
                            =890.5 b .
\]
Qualification would give \(100\log_2(2|X|)\le890.5\), so \(|X|<256\). But at these orders the qualification allowance is less than one, whereas \(b\ge3\). This last inequality follows directly for orders below four and otherwise from \(\log_2(2|X|)\ge3\). Thus such an X cannot qualify. This last numerical conclusion uses **disjoint** sites. It need not hold with the same constant in the overlap argument.

## Verification boundary

The [control](check_overlapping_chords.py) checks the seven-piece coverage step, the small local menus, the repeated-contact switches and the final three-hole arithmetic. It is a local control, with the route argument above written for all orders. See [receipt](check_overlapping_chords.txt) and the finite closure dependency in [the classification](six_clusters.md). No numerical order cutoff for unrestricted graphs follows.
