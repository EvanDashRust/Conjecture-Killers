# No bounded deletion rule even from two components

31 December 2026 UTC. This replaces [the first failing order](two_deletion_failure.md) by an infinite obstruction to every bounded-size version of [Vivian 610 §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/da5c2eb9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-610.md). The large traversal problem survives. In fact the best P-end path below uses almost all the rungs.

## Theorem

For every positive multiple r of four there are two linear orders on \(n=r(r+1)\) rungs with the following properties.

* On all n names the system \(B_P\cup A_Q\) has exactly **two** components, where \(A_Q\) pairs positions starting at the first on Q and \(B_P\) starts at the second on P, wrapping last to first.
* The minimum number of deletions giving a connected system on a nonempty even subset, recomputed in the induced orders, is **exactly r**.

Thus a repair at cost even \(o(\sqrt n)\) is impossible in general. This also rules out a bound on the full loss to achieve connectivity depending only on the original component count. All these systems are realized by ordinary disjoint rungs between two paths. The equivalence with a single P-end path is [the direct matching test](complementary_rungs.md#1-two-routes-separately).

## 1. The small orders

Begin with P in numerical order starting at 0 and Q equal to \(1,2,3,0\). From length m to length \(m+4\), append the new names to P. Replace the last entry t of Q by
\[
                      m+1,\ t,\ m+2,\ m+3,\ m .
\]
The penultimate entry of Q before this change was always \(m-1\). The system still has two components. Indeed the old section \(0,m-1,t\) is replaced by
\[
                  0,\ m+3,\ m,\ m-1,\ m+1,\ m+2,\ t
\]
with the same endpoint incidences and unchanged edges elsewhere. At the first operation \(t=0\), so this replaces one whole doubled edge by a cycle. Initially \(1,2\) and \(0,3\) give the two doubled edges.

The inversion graph T is a tree. Initially it is a star. At each extension the only new edges are
\[
      (m+1,t),\ (m+1,m),\ (m+2,m),\ (m+3,m).
\]
They add a tree at a single old site. Stop when there are r names.

## 2. Monotone blocks

Replace each name i by a block of \(r+1\) rungs, increasing within P. On Q put the same block in increasing order if its zero-based starting positions on the two rails have equal parity, and in decreasing order otherwise. Since all the block lengths are odd, it suffices to test the old positions.

Here is the local constraint for any even restriction in which all blocks have at least three surviving rungs. Write \(s_i,t_i\) for the new zero-based starts on P and Q and \(l_i\) for the surviving block size. On P the internal gap between the first two members is used just when \(s_i\) is odd. On Q the corresponding gap is used when \(t_i\) is even in an increasing block, and when \(t_i+l_i-2\) is even in a decreasing block. Gap usage alternates on both rails. If the two patterns coincide there is a doubled edge strictly within this block, a separate component since other blocks remain. Hence connectivity requires
\[
          s_i+t_i+e_i l_i=0\pmod2,\qquad
          e_i=\begin{cases}0&\text{increasing},\\1&\text{decreasing}.\end{cases}
\]
Here \(s_i+t_i\) modulo two equals \(\sum_{j\sim_T i} l_j\) by comparing the two predecessor lists. At full size the equality holds by construction. In particular \(e_i=\deg_T(i)\bmod2\).

Let \(x_i\) be the parity of the number omitted in block i. Subtract the full-size equations from the new ones. The condition becomes
\[
                       \sum_{j\sim_T i}(x_i+x_j)=0
                                              \quad\text{over }\mathbb F_2 .
\]
At a leaf this forces agreement with its neighbor. The edge then contributes zero at the neighbor too, so induction through the tree makes x constant.

## 3. Counting the loss

At full size the internal patterns are complementary, so all rungs of a block are joined in their linear order. An odd block has one exterior edge of each matching and contracts to its old name with its original incidences. This proves the two-component assertion and applies unchanged whenever every surviving size is odd.

Fewer than r deletions on an even selection leave at least three members in each block. The constant parity vector cannot be all ones. If it is all zero, contraction still gives two components. Thus fewer than r deletions cannot work.

Remove just one rung per block. Now each block has even length r and starts at an even position on both rails. Q pairs internally, and P uses the complementary internal gaps with both ends matched externally. Each block therefore makes a single path in the matching system. Its two P ends join the surrounding blocks in one cyclic order, including the formal wrap. The system is connected.

The obstruction comes from recomputing the orders. The full-price graph and all marker or dyadic comparisons play no role in this finite result. The [local replay](check_unbounded_deletions.py) and [receipt](check_unbounded_deletions.txt) check the base, inflated and shortened constructions through 10,100 names, as well as all even change patterns through 16 blocks.
