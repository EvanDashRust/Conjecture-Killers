# The immediate predecessor at the two-edge margin

Let \(N\) be the least order of a finite nonempty simple
undirected graph with no simple cycle of length \(2^k\)
for any integer \(k\ge2\), minimum degree at least two and
at most one bivalent vertex. Allow \(N=\infty\).

**Computer-assisted theorem.** Suppose \(X\) is connected,
finite, simple, has no such cycle and has order at most \(N\).
Let \(s,t\) be distinct vertices of degree two and require
degree at least three elsewhere. Let \(d,b\) be the minimum
and maximum edge counts of simple \(s,t\) paths. Then
\[
         b=2d+2\quad\Longrightarrow\quad
         \text{there is a simple }s,t\text{ path of length }2d+1.
\]

## Proof

Suppose the implication fails. Take a violation of least
order with the indicated hypotheses, before requiring any
connectivity beyond connectedness. Follow the
[parallel-branch argument](parallel_closure.md#the-graph-reduction)
with the single forbidden deficit one throughout. We detail
which comparisons change.

For any nonempty path length family use
\[
    \widehat L=\max L+{\bf1}_{\max L-1\in L}.
\]
Indeed the least integer \(h\ge\max L\) with \(1\notin h-L\)
is \(\max L\) or \(\max L+2\), giving this average.
The [transport proof](gap_transport.md#verification)
is unchanged. In particular for any two families that
concatenate freely the adjusted maxima sum to at most \(b\).

The same block count using the [detour margin](detour_margin.md)
gives 2-connectivity and \(d\ge7\) by spread nine. A
nonbare private arm or moving rail with minimum \(a\)
has maximum \(B=2a-1+\sigma\), with \(\sigma\ge1\).
If \(\sigma=1\), it is a single smaller block between
two leaf edges, with bivalent block ends and block lengths
at the two-edge margin. Thus by minimality of the violation
its length family contains \(B-1\) after restoring the leaf
edges. Consequently every nonbare arm or moving rail has
adjusted maximum at least \(2a+1\), and one of surplus
one cannot occur as a whole transit in a longest path.

The [graph reduction](parallel_closure.md#the-graph-reduction)
therefore still excludes disconnected terminal deletion.
For nondyadic \(d\) it uses only unadjusted constraints.
For dyadic \(d\) it uses the longer-minimum piece as a
longest transit of surplus one. One common mark gives
the predecessor directly. With two common marks a bare
side gives the predecessor, and otherwise a crossed
surplus sum of two gives the predecessor while a sum of
three uses a surplus-one transit in a longest path.
The [cutvertex or no-interior-pair argument](two_predecessors.md#getting-to-two-disjoint-pairs)
likewise gives an immediate predecessor. This leaves a
2-connected core with two disjoint pairs of marks and an
interior separating pair.

Use any maximal separator chain. The [first-step estimates](parallel_closure.md#at-the-ends)
with at least one nonbare arm still apply. They need only
the adjusted lower bound just proved, or ordinary estimates
on arm lengths. In particular the mixed disjoint estimate
uses the ordinary arm surplus in (2) of
[the mixed proof](gap_disjoint.md#one-nonbare-arm-and-a-small-clean-maximum).
Thus \(O>2\) at these steps. With two bare arms and no
rung, an active step has [ordinary output at least five](fork_active.md).
For a disjoint step the new [three-segment argument](tight_chart.md)
gives \(O>2\) with the single forbidden deficit. The two
local assumptions in the [bare triangle exclusion](rung_predecessor.md)
are now proved, so that argument excludes all remaining
rungs, accounting also for a possible shared step.

The two ends consequently have distinct first listed steps,
each with \(O>2\). This contradicts the budget \(2(b-2d)=4\).
The only new finite calculation is the one in the
[three-segment proof](tight_chart.md#finite-verification).
The earlier calculations and graph reductions remain dependencies.

## Scope

At an order-\(N\) graph with sole bivalent vertex \(z\),
if the shortest cycle through \(z\) has length \(g\) and
the longest has length \(2g\), there is also one of length
\(2g-1\). Delete \(z\) as in the [application of the margin](detour_margin.md#application-at-order-n),
and restore its two edges. At a cubic order-\(N\) graph
apply the theorem after deleting any edge. If the shortest
and longest cycles using the edge have lengths \(g,2g+1\),
there is also one of length \(2g\). These are physical
cycles. Neither consequence forces a power of two.
No assumption on larger values of \(b-2d\) has been discharged.
