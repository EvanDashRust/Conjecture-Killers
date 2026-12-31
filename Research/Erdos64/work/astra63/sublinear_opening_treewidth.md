# Sublinear treewidth of a qualified opening

31 December 2026 UTC. Proposed written consequence of the bounded terminal-path argument. No upper bound on the number of logical vertices is assumed.

## 1. Statement

For the logical graph G of a qualified rigid opening of an ordinary derivation strictly below the one-defect minimum N, with its incoming marker omitted, at maximum opened logical circumference \(M\to\infty\),
\[
                          \operatorname{tw}(G)=o(M).
\]
This is neither an absolute bound on M nor an assertion about pathwidth or a formal verification.

## 2. The three inputs

* All logical paths of G have length at most \(C M\), by the path bound in [compact exterior §1](compact_exterior.md#1-proposed-statement). The marker-free graph is 2-degenerate under the strict ordinary restoration, as in [the degree argument](high_target_extensions.md#2-reduction-to-sparse-receivers). In particular every subgraph inherits the same degree condition.
* For any \(O(M)\) actual logical sites, deleting \(o(M)\) sites suffices to localize all surviving paths between them of length up to a sufficiently slowly growing cutoff in parts of order \(o(M)\). This is [short terminal rank](short_terminal_rank.md), [the active roots](short_terminal_carrier.md) and [the linear return](short_terminal_extension.md). This is the physical input in the deduction below. It does not assume a bounded ambient degree or that the marked sites were on a rim.
* [The two-cluster lemma](two_linked_clusters.md) and [the exterior matching lemma](linked_matching_traversal.md) are finite graph arguments. The first uses bounded degeneracy and a linear maximum path relative to the treewidth, and the second uses node-well-linkedness in the graph **off the exterior path interiors**.

## 3. The contradiction

Suppose that \(\operatorname{tw}(G)\ge a M\) for a fixed \(a>0\) on a sequence. Use the two-cluster lemma at scale M. It gives disjoint X,Y with a matching of \(\Omega(M)\) edges between them, whose respective tip sets are node-well-linked within \(G[X]\) and \(G[Y]\). Trim to a common number \(m=\Theta(M)\) of pairs. Write \(T\subset X\) for the X tips.

Apply the terminal cut to T. Let D tend to infinity sufficiently slowly and let Z be the \(o(M)\)-site cut for length D. Partition T into two nearly equal parts by putting whole surviving classes on one side or the other, with lost names assigned arbitrarily. This is possible because each class has size \(o(M)\). In \(G[X]\) take a packing of at least \(m/3\) vertex-disjoint paths between the sides, by node-well-linkedness, and discard all paths meeting Z. Each surviving path has length greater than D. This uses the full terminal cut, which permits intermediate terminal visits.

Extend each surviving path by the two corresponding matching edges out to its assigned tips in Y. These are still mutually vertex-disjoint paths, with their entire open interiors outside \(G[Y]\). None of the traversal conditions require Z to be avoided by the new ends or by a later path inside \(G[Y]\). All their tips are a subset of the original node-well-linked set in \(G[Y]\), so that property persists there. By the exterior matching lemma one simple path traverses at least half of these whole extended paths. Its length is \(\Omega(MD)\), contrary to the logical bound \(CM\). This proves the assertion.

In particular every nonnegative weight assigned to sites of G has a balancing separator of order \(o(M)\), using a weighted centroid in a tree decomposition. This applies to demands on any rim or previously exposed labels all at once. No charge to the possibly much larger total order is needed.

[Traversal checks](check_linked_matching_traversal.py) with [output](check_linked_matching_traversal.txt), [separation checks](check_two_linked_clusters.py) with [output](check_two_linked_clusters.txt) and [activation checks](check_short_terminal_rank.py) with [output](check_short_terminal_rank.txt) cover separate finite ingredients. The conclusion and its earlier dependencies remain written arguments, without formal verification.
