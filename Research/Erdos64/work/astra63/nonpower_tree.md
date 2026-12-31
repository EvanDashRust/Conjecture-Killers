# The strands need no common prime

31 December 2026 UTC. Independent certificate for [the marked-tree argument](apex_strand_tree.md). It gives a slightly stronger form of its binary-tree conclusion useful for the [weighted reduction](marked_girth_density.md).

In that lemma take **arbitrary individual positive lengths other than powers of two**, with 1 and 2 both excluded. Keep the three forbidden mark distances 2, 6, 14 and every interval condition \(F\ge-1\). Even with this larger palette there is no such tree of height five.

The [second implementation](check_nonpower_tree.py) uses ordinary sets. It takes the displayed eleven pendants and their weight ceilings as a proposed certificate. After the nonpositive subtrees are removed, induction on height suffices to check that list. Each of its eleven distance sets contains 1, 3 or 7. Two copies at one site would thus give a forbidden pair. Test each subset of the list at a parent and each possible marking of the parent. The program verifies that every resulting value is at most two, and that every positive value is covered by the listed ceiling at its new distance set after shifting by one. This also proves the forest estimate. If some ceiling were unattainable, using it could only help the lower bounds on interval weights.

Enumerate all words on the nineteen resulting symbols, keeping the largest weight at identical distance sets. At each new symbol check **every** new pair of positions and sum the weights of **every** newly completed interval directly. No sequence of twenty internal symbols survives. For each individual nonpower length group all surviving words with that length by their two terminal distance sets, or simply keep all of them.

As in the original branch gluing test, compute every possible pair of arriving branch views including a repeated choice, retaining all permitted unions. There is **no** containment pruning in this replay. The numbers of distinct views from a single branch and then the joined pair are

| height | single | joined |
|---|---:|---:|
| 1 | 207 | 255 |
| 2 | 815 | 599 |
| 3 | 632 | 239 |
| 4 | 171 | 42 |
| 5 | 18 | 0 |

The [receipt](check_nonpower_tree.txt) includes the numbers of uncompressed strand words. It can be replayed with Python 3.10 or later, with assertions enabled. This finite argument leaves the separate expander and link inputs to be checked on the graph in which the marked tree is obtained. No formal verification is claimed.
