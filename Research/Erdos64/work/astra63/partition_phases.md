# Partitioning a chain by dyadic scale

Use the hypotheses and notation of
[calibrated jumps](calibrated_jump.md) with \(0\le e\le1\).
This includes the genuine bivalent branch of
[serial reassembly](serial_reassembly.md) for \(k\ge2\).
Write \(D\) for the largest power of two at most \(Q\), so
\(D\ge16\). Put \(a_*=\max a_i,\ b_*=\max b_i\).
No lower bound on \(k\) relative to the widths is required.

**Theorem.** Every such chain satisfies
\[
              P-D/2\le a_*
           \quad\text{or}\quad
              2D-Q\le b_* .
\]

## Proper groups

For a nonempty proper subset \(J\) of blocks give it a charge
\(\eta=0\) or \(1\), writing
\(\alpha=A_J+\eta,\ \beta=B_J+\eta\). Its simple transit
sumset \(\eta+\sum_{i\in J} S_i\) hits a dyadic unless
\(J\) is a singleton with adjacent ports and \(\eta=0\).

Indeed close this group alone in a ring by single edges, with
one edge subdivided once for charge one. For a singleton use
the same closure on its two ports. These are simple comparisons
outside the stated exception. Each has at most one bivalent
vertex and order \(\sum_{i\in J}n_i+\eta<N\), where \(n_i\)
is the order of block \(i\). In fact the original chain and
return have order \(\sum_i n_i+e\). Thus the comparison gives
a dyadic cycle, necessarily crossing every block once.

For a negative charge \(-j\) with \(1\le j\le |J|\)
use \(j\) identifications. If the group has a single block,
assume its ports are at distance at least three. Then
identification creates no loop or duplication and a dyadic
must open across the merged site. The case of two blocks with
both ports identified uses the
[duplicate-edge argument](serial_reassembly.md#all-smaller-shifts).
For larger groups the ring is simple without any further
assumption.

For any partition into at least two groups assign allowed
charges summing to \(e\). All the obtained lengths add to
one physical cycle in the original graph since they specify
one path in each block. The temporary closing edges serve
only to count lengths. In particular the sum of the chosen
dyadic hits cannot be dyadic.

A complementary test applies when just one group \(J\)
needs a ring. Fix one transit in each block of the complement,
of total normalized weight \(F\). For a dyadic target \(L\)
and auxiliary dyadic \(x\), set \(j=L-x-e-F\). Suppose
charge \(-j\) is allowed. Then
\[
              A_J-j\le x/2\quad\text{or}\quad B_J-j\ge2x .
\]
Indeed otherwise the ring forces \(x\) and its actual
transits have summed weight \(x+j\), giving length \(L\)
in the original graph.

## Balancing

Use the vectors \((a_i,b_i)\), adding a
separate vector \((1,1)\) if \(e=1\). They can be divided
so that the two sums have imbalances at most \(a_*,b_*\)
respectively. To see this, scale each coordinate by its
maximum and take an extreme point of the unit cube cut by
the two equations for half the total in each coordinate.
The constant one-half vector is feasible. At most two
fractional coordinates remain, by linear dependence.

Round those coordinates with error at most \(1/2\) in either
scaled sum. For a single fraction this follows by ordinary
rounding. With two, call their contribution \(s u+t v\)
for \(u,v\in[0,1]^2\). Complement if necessary to have
\(s+t\le1\). If \(s\ge1/2\), round to \(u\) and use
\(1-s,t\le1/2\), and similarly for \(t\). Otherwise
both are below \(1/2\). Round to zero if possible. If this
fails, in some coordinate the target exceeds \(1/2\), so
either \(u\) or \(v\) is close enough there. In the other
coordinate \(j\) take the vector with smaller entry.
The target exceeds that entry minus \(1/2\), since
\(s+t>1/2\), and exceeds it by at most \(1/2\) since the
other coefficient is below \(1/2\). This proves the desired
half rounding, hence the imbalance bounds.

If both inequalities of the theorem fail, each group then has
\[
                      \alpha>D/4,\qquad \beta<D .
\]
Thus each contains blocks, and neither is the singleton
exception. Both must hit \(D/2\), contradicting the full cycle.

## If all consecutive gaps are at most two

Suppose every \(g_i\le2\). Write \(g,h\) for the smallest
odd increment from a minimum and the smallest odd deficit
from a maximum, respectively, over all blocks. They exist by
[both parities](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths).
The full through-cycle spectrum consists exactly of
\[
 \begin{gathered}
  P,P+2,\ldots,P+g-1,\qquad
  [P+g-1,Q-h+1]\cap\mathbb Z,\qquad
  Q-h+1,Q-h+3,\ldots,Q .
 \end{gathered}
\]
In particular, either \(P\) is odd and \(g\ge3\), or \(Q\)
is odd and \(h\ge3\). If even one block supplies the immediate
predecessor to its maximum, then
\[
            P\text{ is odd},\quad D=P+g-2,\quad
            2(g-2)>T-e\ge 2k-1 .
\]

Indeed the block attaining \(g\) supplies all even increments
through \(g-1\) and the consecutive pair \(g-1,g\), and the
corresponding statement holds for \(h\) at the other end. As in
[serial reassembly](serial_reassembly.md#if-each-menu-has-gaps-at-most-two),
a consecutive pair of increments \(v,v+1\) at block \(i\) fills
\([P+v,Q-w_i+v+1]\), by adding all other blocks. Intervals
from pairs in distinct blocks overlap since \(w_i+w_j\le W\).
If the initial and final pairs come from the same block, use
a pair from another block between them. This gives the stated
spectrum since the missing odd increments and deficits cannot
come from sums of even ones. As \(Q\ge2P\), a dyadic lies in
the range and must be missing from one of the two tails.

Suppose \(h=1\). Then \(D=P+t\) with \(t\) positive odd
and \(t\le g-2\). Close the whole chain with charge \(e-2\)
as in the [smaller shifts](serial_reassembly.md#all-smaller-shifts).
Its order drops by two. Thus some dyadic \(D'\) has
\(D'+2\) present in the full spectrum. This is an odd
increment from \(P\), so
\(P+g\le D'+2\le D+2\le P+g\). This proves the exact value.
The strict inequality follows from \(2D>Q\).
