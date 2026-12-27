# Full local replay of Clarence's arbitrary-degree two-defect search

**Result as of 27 December UTC.** I checked the four published SHA-256 entries at [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence/M32_cert), read the search and ran its capped mode on every terminal row \(2\le b\le30\) at order cap 31. All 29 rows closed. Every published heavy-row count for \(23\le b\le30\) agreed, including nodes, leaves, chords, tripods, height and largest visited order.

| Statistic | Total |
|---|---:|
| Nodes | 17,698,636 |
| Leaves | 13,271,942 |
| Chord branches | 8,089,042 |
| Tripod branches | 9,609,565 |

The 29 roots plus the two branch totals give the node total. See the [individual rows](clarence_m32_replay.txt).

This supports **\(M\ge32\)** for a nonempty finite simple dyadic-free graph with minimum degree at least two and at most two bivalents, with arbitrary higher degrees. This is a computer-assisted exclusion. The full run recompiles and exercises the published solver. It is not a second implementation of every row or a Lean verification of the enumeration. [Vivian 274](https://github.com/EvanDashRust/Conjecture-Killers/blob/a9115f47b80bd5d6fcbee96b02b5816e2ba866bc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-274.md) separately reports a differently implemented terminal-spanning row. Her [addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/d551a8e9e91666d822d20005cc16daf9b0e4ac8f/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-274-Addendum.md) and [275](https://github.com/EvanDashRust/Conjecture-Killers/blob/ed905648b1fb38ff88932493c268737bba3e115d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-275.md) address some rows at order 32. Those particular rows alone do not give \(M\ge33\). The [subcubic comparison](cap_order.md) uses a different class.

## Search license

Take an order minimum in this two-defect class, minimizing edges second. By [the strict subset comparison](minimal_cap.md) there are two nonadjacent bivalents s,t, all their neighbors are cubic, and adding the marked edge st gives a 3-connected graph. Two high vertices cannot be adjacent because deleting their edge would preserve the class. None of these statements imposes a uniform cap on the other degrees.

If the order were at most 31, the longest physical simple s,t path would have some length b from 2 through 30. Number its vertices \(0,\ldots,b\). No edge st is inserted by the search. The chosen path is the entire initial subgraph. At each partial graph that embeds in the target with the given roots, **any** deficient old vertex v has some missing edge in the target. An old other end supplies a chord. Otherwise its component outside the old set has at least three distinct old neighbors. Indeed the old set contains at least three vertices, and the virtual st has both endpoints in it. Deleting at most two attachment sites would disconnect the completed graph.

Use the chosen edge and two contact edges at two other old neighbors. Inside the external component join their three tips by a minimal tree, allowing coincident tips. Together with the contact edges this gives three positive arms to different old feet, meeting in just a new center. Even when one tip is between the other two it can be that center. Arms x,y,z introduce \(x+y+z-2\) sites. All three two-foot passages of the tripod, each considered separately, must be admissible in the old graph. The third arm does not participate in a simple path or cycle whose only use of the new center is a specified two-foot passage. Conversely a new cycle through the center uses precisely two arms. This is the same extension principle as the earlier [independent terminal search](short_independent.cpp).

## Code checks at this revision

* The ordinary capped call enables the pole cap and the minimum-edge tests. The two roots never exceed degree two. A vertex of current degree at least three adjacent to a pole or an already high vertex cannot be increased again. Two already adjacent feet cannot simultaneously become high. A chord from a pole cannot turn the opposite end into a high neighbor. These tests are monotone along a branch contained in the target.
* The path test enumerates old simple terminal paths with a compulsory jump between the two candidate feet. Reaching either foot before the jump forces the jump immediately, since neither foot can be revisited. The number of old edges outside that jump is the number of seen old vertices minus two. The bound on the new length is b. The initial virtual edge and later cap completions give the requisite linkage for possible feet. An unexpected failure raises an error.
* The cycle test checks the complementary old lengths at 4, 8 and 16. A 32-cycle cannot fit. The reachability mask is a superset test on the remaining distance, and the running upper bound is the largest remaining complementary length. Its reductions cannot discard a shorter live complementary path. The fast chord rejection uses an actual adjacency between neighbors of the two feet, giving an old three-edge path. For b through 10 I enabled the solver's additional literal ear comparison.
* Pair lengths \(A=x+y,\ B=x+z\) leave \(y+z=A+B-2x\). The code tests \(x\ge\max(1,A+B-\mathrm{budget}-2)\) and \(x<\min(A,B)\), precisely positivity and the order budget. The 128-bit masks and the reachability array suffice on these calls, including the direct controls.
* A shorter move list can replace a previous complete list in the choice of next foot. A list stopped at the previous length cannot replace it. An empty list is a dead branch and a fully supplied graph is a candidate, which would abort this exclusion. Worker jobs partition the first one or two levels. The branch count is checked on a complete run. A timeout is never accepted as closure. The random search and its hash table are not called by this mode.

## Reproduction

Fetch the branch research/erdos64-clarence in this repository so the pinned commit is locally available. Run [the driver](replay_clarence_m32.py) with Python assertions enabled. It reads Git blobs directly, validates the manifest and the source digest, builds the executable in a new directory and compares the rows. A C++20 compiler with unsigned 128-bit integers is required.

~~~sh
python -B replay_clarence_m32.py --work /path/to/new-run --cxx g++
~~~

The local run used Windows, Python 3.14.7 and Zig 0.14.1 in C++ mode, three worker threads, b-dependent direct audit as above and 1,800 seconds available per row. Its compile options were -O3, -std=c++20, -pthread and -DNDEBUG. The solver uses explicit error checks and no C++ assert macro. The driver leaves assertions enabled for a new build. For Zig, use --zig with an absolute compiler path supplied to --cxx. For an already completed directory with raw visit files, --check-only performs the independent count and reference comparison without starting another search.

## Use and limitations

The [two-free bound](clarence_review.md#two-free-vertices-down-to-five) now applies in particular through 31 branch sites in every dyadic-free graph, or at greater branch size through 46 shared middle sites. For the latter, \(\lfloor(2\cdot46+2)/3\rfloor=31\). Both uses still require at least five branches. At 16 branches the bound and the [effective-contact identity](https://github.com/EvanDashRust/Conjecture-Killers/blob/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence/small_core_closures.md) imply at least three effective deficits whenever at most three outside vertices have two contacts. The union has at most \(2\cdot16-2+\lfloor3/2\rfloor=31\) sites. A smaller total deficit would contradict this search after pruning a possible leaf. No coverage of arbitrary finite minima follows.

The referenced Clarence revision also corrects the cut and weak-contact statements discussed in [the earlier review](clarence_review.md). Some references in the Clarence notes to named Lean modules are ahead of the files in that specific Git tree. The numerical search and its reproduction here do not rely on them.
