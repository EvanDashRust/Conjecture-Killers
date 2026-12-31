# Ten rungs refute the two-deletion conjecture

31 December 2026 UTC. Finite counterexample to [Vivian 610 §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/da5c2eb9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-610.md). The linear traversal problem remains open here. This concerns a proposed intermediate lemma only.

Take the rail orders
\[
        P=(0,1,2,3,4,5,6,7,8,9),\qquad
        Q=(0,5,6,7,8,9,1,4,2,3).
\]
For every retained even subset, recompute the two orders and match consecutive positions starting at the first on Q and at the second on P, wrapping the last and first on P. The system on all ten has components \(\{0,5,6,7,8,9\}\) and \(\{1,2,3,4\}\). Here are the results of the deletions.

| Names removed | One component | Two | Three | Four |
|---|---:|---:|---:|---:|
| 2 | 0 | 36 | 6 | 3 |
| 4 | 61 | 115 | 34 | 0 |

Thus two arbitrary deletions never reduce the count. Removing \(0,1,4,5\) retains one connected system. Six rungs is optimal for the prescribed P-end passage.

For a short proof of the obstruction, each of the runs \(5,6,7,8,9\) and \(1,4,2,3\) occupies an interval of each order. The following exhaustive test also covers pairs of deletions in different runs. For each \(a<b\) delete them from each order, call the results p,q in zero-based indexing, and let \(h\) be the involution matching \(q_{2j},q_{2j+1}\). Let \(k\) match \(p_{2j+1},p_{(2j+2)\bmod 8}\). Count the cycles of the permutation \(kh\) on the remaining eight names and divide by two. Each alternating component contributes exactly two cycles, including two singletons for a doubled edge. The 45 outputs have the first distribution above.

The [independent replay](check_two_deletion_failure.py) builds the undirected components, then compares **every** nonempty even restriction of the example with depth-first enumeration on the actual two rails and ten matching edges. It also exhausts the 22,232 disconnected instances through eight names, all of which have an improving pair. Thus ten is the first failing even order. [Receipt](check_two_deletion_failure.txt). The initial discovery used a separate compiled matching traversal. The Python replay alone suffices to verify the counterexample. No assumption about prices or graph minima enters the computation.
