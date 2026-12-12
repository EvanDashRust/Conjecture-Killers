# The three-edge margin up to the first possible obstruction

Use the [one-defect minimum](detour_margin.md) \(N\), with
infinity allowed. A dyadic cycle is a simple cycle of edge
length \(2^j\), \(j\ge2\). Graphs are finite, nonempty,
undirected and simple.

**Computer-assisted theorem.** In a connected dyadic-free graph
with distinct terminals of degree at least two and all other
degrees at least three, let \(d,b\) be the shortest and longest
simple terminal lengths. The least order at which
\[
                              b\ge2d+3
\]
fails is exactly \(N+2\). No upper degree bound is required.
Thus Erdős 64 is equivalent to the universal inequality. The
proof does not determine whether this first order is finite.

The upper example at finite \(N\) is the old one. Attach a
triangle at the defect of a graph attaining \(N\), or at any
site if there is no defect. The graph attaining \(N\) is connected
by minimality. Use the two fresh sites as terminals. Only the
triangle is new among simple cycles, and \(d=1,b=2\).

## Minimization and order checks

Suppose there is a violation through order \(N+1\). Minimize
order, then size, then total terminal degree, in this unrestricted
terminal class. By [the two-edge theorem](detour_margin.md)
the resulting graph \(X\) has \(b=2d+2\). Every proper
connected subgraph with the degree conditions, even for new
terminals, obeys the three-edge inequality. In particular, for
every private nonbare two-contact piece with ordinary interior
degrees and 2-connected completion by the end edge,
\[
         B=2m-1+\sigma,\quad \sigma\ge2,\quad
                  m+\sigma\ge10,\quad B\ge14
\]
for minimum \(m\), maximum \(B\), by the
[block count](high_terminal.md#reversing-a-private-arm).
A bare edge has \(\sigma=0\).

Apply the [surplus-two reduction](surplus_two_core.md), with
the same direct comparisons as [before](third_margin.md#reduction-to-the-disjoint-case-or-a-fork)
if \(N=\infty\). Thus \(d\ge7\), the graph is 2-connected
and terminal deletion connected. Every terminal with two marks
is bivalent by [pole reversal and transport](high_terminal.md).
There are at least two marks on either side by 2-connectivity.
A fork has two marks on both sides, so is impossible by
[the bivalent theorem](third_margin.md) at order at most \(N\)
and the [alternative deficits](alternate_fork.md) at \(N+1\).

Take the remaining 2-connected core with disjoint mark sets and
an interior separating pair. Use the [listed steps](core_budget.md#the-steps-and-the-numbers)
on a maximal chain with that pair. Write
\(H=F_1+F_2-2Z\) for clean maxima \(F_i\) and summed clean minima
\(Z\), and use ordinary \(\Phi,\Psi,I,O\) as in
[the budget](gap_transport.md#verification). At a join
\[
            O_L+I_R\le4,\qquad \Psi_L+H_R\le4 .
\]
The latter uses unrestricted left paths and clean right paths
at each corresponding exit separately.

## Two marks on both sides

It remains to justify the [bivalent disjoint argument](third_margin.md#the-disjoint-case)
at order \(N+1\). Here are the order checks.

* No private piece has surplus one. This removes every use of
  a predecessor on such a piece. The local rung estimates use
  just the budget, spread, minimum nonbare maximum and physical
  returns. In [the all-rung exclusion](ordinary_rungs.md)
  the final identification of the two terminals would be too
  large. But the case never arises. In the last two-triangle
  test, \(2n+1\le2m+2\) already gives \(n=m\).
  The shifted tests omit a whole other nonbare interior.
* A terminal triangle needs a move before an interval by
  [size minimality](high_terminal.md#order-scope). In the
  [next-rung proof](ordinary_triangle.md) and
  [nonbare end proof](nonbare_rung.md), both nonbare
  inputs now cost at least four together. A second rung
  after the triangle or an initial nonbare rung would require
  opposite \(I\le1\). The same arguments giving opposite
  \(I\ge2\) suffice, without pursuing surplus sum three.
  When both ends have such a rung their total cost already
  exceeds the budget including private gaps.
* The [shared interval](shared_interval.md) uses a comparison
  omitting a nonbare interior of at least thirteen vertices
  when adding at most seven. The only comparison there using
  both rails first deletes the terminal and then identifies
  two vertices, saving **two** in order.
* With separate intervals use the same local charts and
  [short-prefix joins](ordinary_short_prefix.md). The only
  whole-graph identification in the latter is after forcing
  two nonbare rails both of surplus one, impossible. All
  earlier chart, active and matching arguments there are
  local, using the two-contact bounds and short physical
  cycles. A temporary two-edge path uses a physical return
  already present. This exhausts the same alternatives as
  in the bivalent theorem.

## At least one larger end

For a side with at least three marks, say at \(s\), write
\(P\) for the prefix up to its first pair, omitting pair
resources. It omits the opposite terminal \(t\) and at least
one opposite mark. Indeed the chain contains an interior pair,
distinct from either extreme pair. Thus \(|V(P)|<N\).
By the [disjoint](high_large_end.md) and [shared](high_shared_end.md)
larger-end estimates,
\[
               \Psi_L\ge5,\quad\Phi_L\ge3,\quad O_L\ge3 .
\]
Two such ends are impossible. Thus \(t\) has two marks.

Approach from \(t\). The opposite estimate coming from \(P\)
is always at least three before reaching any step outside \(P\).
Thus any outgoing estimate from \(t\) before \(P\) is at most
one. A rung at the extreme pair must give a bare triangle.
Indeed nonunit rungs cost at least fourteen over \(H\ge-2\),
mixed arms are [impossible](rung_two_gaps.md#long-rungs-and-mixed-arms)
and two nonbare arms give \(H\ge2\). A second rung before an
interval is impossible. For a unit second rung the
[first-gap comparison](ordinary_rungs.md#the-first-gap-after-a-bare-end)
forces two nonbare moves, again \(H\ge2\), and for a longer one
\(H\ge-2\) already suffices.

If an active or disjoint interval occurs from \(t\) before
\(P\), the [ordinary positive estimates](ordinary_triangle.md#ordinary-positive-estimates)
show that the resulting prefix is D or E in the
[short-prefix table](ordinary_short_prefix.md). Indeed these
local estimates use just the terminal side and the interval
itself, including the exterior two-edge test at an active step.
No further listed step before \(P\) is possible since it would
give at least three by [the next-step bounds](ordinary_short_prefix.md#every-further-listed-step-costs-at-least-three).

After the remaining private gap we need \(H_R\le-1\)
by \(\Psi_L\ge5\). If \(k\) rails move with total surplus
\(S\), then \(H_R=S\) for E and \(k-2+S\) for D.
Thus only D remains and \(k=0,1\), with \(S=0\).
The prefix on the right then realizes all inter-site lengths
from \(2+k\) to \(7+k\), including three and four.
But \(P\) has only its exits bivalent and misses at least
six vertices of \(X\) by the eight-site row D. Join its exits
by edges to distinct corners of a fresh triangle. The result
has one bivalent and order below \(N\), forcing a dyadic.
Any such cycle uses both joins and can be restored with the
same length by the available three- or four-edge path, a
contradiction.

## The terminal triangle directly opposite a larger end

In the remaining case there is no ordinary interval from
\(t\) before \(P\). The extreme pair requires a rung by
[the extreme-pair argument](core_budget.md#the-steps-and-the-numbers),
since the nearest pair from \(s\) is interior. Thus the
entire right side is a bare terminal triangle followed by
a nonempty private gap. Here \(H_R=S-2\) for the surplus
sum on the moving rails. As \(H_R\le-1\), all moves are
single edges. Let \(k=1,2\) be their number.

The [disjoint case](high_disjoint_triangle.md) rules out
the first pair missing all the marks at \(s\). Now take
a marked exit \(a\), and write \(w\) for the other.
At \(k=1\) the stationary exit is a mark at \(t\), so
\(a\) must be the moving one. In either case \(a\) has
a two-edge approach to \(t\). Its arm has minimum
\(m_a\ge d-2\ge5\), maximum \(B_a\ge2m_a+1\).

Let \(E\) be the left region before the arms as in the
[shared-end proof](high_shared_end.md). Every \(a,w\)
path in \(E\) of length \(h\) joins the long arm and a
clean right approach to \(w\) of length \(k+1\). Thus
\[
                h\le2d+2-B_a-(k+1)\le4-k.
\]
Each \(E\)-edge belongs to such a path since \(E+aw\)
is 2-connected and the edge \(aw\) itself is omitted.
Also \(a\) has a unique neighbor \(c\) in \(E\) since
it is bivalent within \(P\).

Suppose \(w\) is unmarked. It has two incidences in
\(E\). Thus \(k=2\) is impossible since the sole possible
route would be \(a,c,w\). At \(k=1\) the only possible
routes have the form \(a,c,w\) or \(a,c,v,w\) with
at most one choice of \(v\) by square exclusion.
Both must occur. Then \(c\) has core degree three,
so cannot be marked by arm deletion. Only \(v\)
could provide another mark, insufficient.

If \(w\) is marked then \(k=2\). Hence \(E\) is the
two-edge path \(a,c,w\). The bounds on \(h\) from
both ends force equality. Both arms have minimum
\(m=d-2\) and maximum \(2m+1\), and can close together
with any offset in \(\{2,3,4\}\) using this path or the
two paths on the opposite side. Let \(Q\) be the next
dyadic strictly above \(m\). At \(m=Q-1\) use both
minima and offset two. Otherwise \(m+1>Q/2\) and
\(2m+3<2Q\). Each arm supplies \(Q-1\) or \(Q-2\)
by the [shifted triangle comparison](ordinary_rungs.md#comparisons-with-two-nonbare-pieces),
which omits the other arm interior. The sum of the
shifts is an available offset, closing a simple cycle of
length \(2Q\). This proves the theorem.

## Evidence

This proof uses [the previous dependencies](third_margin.md#replays)
and two further computer-assisted exclusions. Run from this
directory with assertions, Python 3 and g++ supporting C++20.

~~~sh
set -eo pipefail
bash high_spine_replay.sh 10 | diff -u high_spine.txt -
bash alternate_gap_replay.sh 16 | diff -u alternate_gap_replay.txt -
~~~

Both comparisons passed with physical insertion checks through
the full indicated ranges on December 12, 2026. The
[width-four check](apex_width_four.md) also uses a separate
skeleton argument above ten. The [alternative fork](alternate_fork.md)
uses 270,525 states in the three new rows. Neither a degree cap
nor a search timeout is an acceptance rule. These are written
arguments with executable components, without a Lean translation.
