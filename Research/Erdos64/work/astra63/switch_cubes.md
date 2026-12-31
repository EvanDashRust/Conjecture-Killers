# Independent pairs from a large connected switch set

31 December 2026 UTC. In the [two-pairing circuit calculation](turn_switches.md#circuit-count-from-a-binary-matrix), a connected selection of many switches implies a substantial family of **independent choices** in one genuine circuit. Neither costs nor matching differences need repeat.

## 1. The selection

Start with one circuit visiting each switch twice. Each has exactly two allowed pairings in this test, the original pairing and one other. Use the symmetric binary matrix A of the displayed reference, with diagonal one for incoming-to-incoming changes and off-diagonal one for alternating pairs in the initial circuit. A set of changes gives one circuit if and only if its principal matrix is nonsingular. Empty counts as nonsingular. If consecutive visits give a carrier loop, subdivide it with a formal degree-two marker when counting circuits. This does not change either the paired transitions or any physical price. In a physical application the paths realizing different states at different switches must be private as in the cited test.

Let r be the binary rank. There are disjoint groups of **one or two switches**, numbering at least
\[
                  \tfrac12\left((r/2)^{1/3}-1\right),
\]
and a disjoint fixed set of at most one switch, such that changing the fixed set and **any union of groups** leaves one circuit. All the other switches remain in their original states. If changing a switch always saves at least s, the resulting cycle lengths contain every subset sum of the group savings subtracted from one reference length, each group saving at least s. No distinctness or divisibility assertion about those sums is needed.

## 2. Finding a homogeneous subword

Take a nonsingular principal block of size r, for instance by choosing a coordinate basis modulo the radical and restricting to those coordinates. Only switches in this block will be used. Select at least half having the same diagonal. Cut the reference word between letters and represent each of these switches by the interval between its two visits. All endpoints are distinct.

Some subfamily H of size at least \((r/2)^{1/3}\) is pairwise disjoint, strictly nested or pairwise alternating. To see this let h be the largest size among these three kinds. Pierce the intervals greedily at the least remaining right endpoint, removing all intervals containing it. At most h points are needed since the selected intervals are disjoint. At one such point order the pierced intervals by first visit. Their second visits have neither increasing nor decreasing subsequence longer than h. Indeed those give alternating and nested families respectively. The two lengths of the longest such subsequences ending at a given term distinguish all terms, so there are at most \(h^2\) of them. This proves the claim.

If the principal matrix on H is the identity, all singleton choices work. If its diagonal is zero and all off-diagonal entries are one, group into pairs, discarding a possible leftover. Every even-sized principal matrix of this pattern is invertible over the binary field, as its square is the identity.

If the matrix on H consists entirely of ones, **hold one member on**. Its two visits now join incoming to incoming and outgoing to outgoing. In the new one-circuit word a section between these visits is reversed. The remaining members of H form a nested family after cutting there, since the two copies of their original common order now run oppositely. Each now has diagonal zero, as exactly one visit was reversed. Delete the held index from consideration. The remaining full block still has nonsingular matrix in the new word, since changing all remaining members of the original block gives one circuit. This is also the Schur complement on pivoting at the held one.

## 3. The zero block

We are left with a disjoint or nested family of k intervals on which the principal matrix vanishes. Its rows against the other members of the current nonsingular block are independent. Each such **column** has ones where the corresponding two visits alternate with a member of this family.

* For disjoint intervals a column hits at most two. Every row has a one, so is the first or last one of some column.
* For a chain of nested intervals order them from outside in. The ones of a column are consecutive, since the intervals containing each of its two visits form two prefixes, and alternation takes their symmetric difference. The first row is a first one of some column. Between every two successive rows there is either a new first one at the later row, or a last one at the earlier row, by distinctness.

Thus the number of distinct first rows plus the number of distinct last rows is at least k. Choose the larger class and for each row take one column witnessing it. Pair those switches. On **every** subset of these pairs the mixed square matrix T is triangular with diagonal ones in this order. The whole principal matrix
\[
                  \begin{pmatrix}0&T\\T^\top&*\end{pmatrix}
\]
is nonsingular, regardless of the other entries. This gives at least \(k/2\) groups and proves the claim.

[The checker](check_switch_cubes.py) counts circuits directly by joining edges at ports and separately by binary rank. It exhausts double-occurrence words up to five symbols up to renaming, with every diagonal, and tests larger sampled words. The [receipt](check_switch_cubes.txt) includes 389,495 checks of the selected states. The matrix proof is a written argument.
