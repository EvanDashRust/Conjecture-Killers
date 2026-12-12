# Excluding the parallel branch by two different missing lengths

Use \(N\) as in the [two-predecessor theorem](two_predecessors.md).
Let \(X\) be a finite connected simple graph of order at most
\(N\), with distinct terminals \(s,t\) of degree two, all other
degrees at least three and no dyadic cycle. Write \(d,b\) for
the minimum and maximum lengths of simple terminal paths.

**Computer-assisted theorem.** If \(b=2d+2\), then
\[
       b-1\ \text{or}\ b-4\quad\text{is a terminal length}.
\]
In conjunction with the earlier theorem, a missing immediate
predecessor forces **both** \(b-2\) and \(b-4\).

## The graph reduction

Suppose otherwise, and choose \(X\) of smallest order among
violations for this fixed \(N\). Use the same reduction to
a 2-connected graph with \(d\ge7\) and the same private-piece
bounds as in [the earlier argument](two_predecessors.md#getting-to-two-disjoint-pairs).
Use [gap transport](gap_transport.md) with half weights and
\[
 E=\mathbb Z_{\ge0}\setminus\{1,4\},\quad
 h(L)=\min\{j\in\mathbb Z:j-L\subset E\},\qquad
 \widehat L=(\max L+h(L))/2 .
\]
The same proof applies since the only input about deficits
is that all complete terminal lengths have deficit in \(E\).

A nonbare arm or private rail with minimum \(a\) has
maximum \(B=2a-1+\sigma\), with \(\sigma\ge1\).
Its adjusted maximum is at least \(2a+1\). Indeed if
\(\sigma=1\), it consists of a single nonbridge block
between two leaf edges, by the [block count](repeat_rung.md#two-nonbare-arms).
That block has both ports bivalent since it is smaller than
\(N\), and its longest length is twice its minimum plus
two. By the choice of \(X\) the block has a deficit one or
four, giving the same deficit for the whole piece. Thus the
adjustment is at least one, since the displacement to a
permitted bound is positive and cannot be one. In particular
a surplus-one arm **cannot participate in a longest path**
as a complete transit. Otherwise varying it realizes a
prohibited deficit in \(X\).

In the disconnected terminal deletion case, the same
nondyadic argument applies. At dyadic \(d\) the two pieces
must have minima \(d,d+1\), since two minima \(d\)
close a dyadic cycle. The longer-minimum one has maximum
at least \(2d+2\) by the private-piece bound, hence exactly
\(b\). Its surplus is one, a contradiction.

With connected terminal deletion, prune to the core.
The argument excluding one common mark in
[two predecessors](two_predecessors.md) uses only the
missing \(b-1\). With two common marks use the same
single-edge reduction. Again a bare side gives an
immediate predecessor. Otherwise both sides have equal
minima within the side and the crossed surplus sums are
at most three. Every such sum is at least two. A sum of
two gives \(2d+1\) via the core edge since the minima
on opposite sides sum to \(d\). A sum of three gives
a longest path using a surplus-one arm. Both are impossible.

The reduction for disjoint marks without an interior pair,
or with a cutvertex, also ends with an immediate predecessor.
Thus the core is 2-connected with two disjoint mark pairs
and an interior separating pair.

## At the ends

Take any maximal separator chain. All \(F,U,I,O,H_0\)
here use the indicated adjusted maxima.
With two nonbare arms the adjusted clean sum \(H_0\)
before any step is at least two. With one nonbare arm it
is at least zero. A long rung or a unit rung with just
one nonbare arm is impossible by the
[ordinary short and long joins](rung_two_gaps.md#long-rungs-and-mixed-arms).
These use no gap hypothesis. A unit rung with two nonbare
arms gives \(O\ge H_0+1\ge3\).

In the absence of a rung the first region gives \(O>2\)
as follows.

* For an active overlap with a nonbare arm use
  [strict active transport](strict_active.md) to get
  \(O\ge H_0+3\). The proof extends each incoming
  clean family by a fixed interval path, so applies
  with adjusted incoming maxima and ordinary interval
  lengths by translation and inclusion. With two bare
  arms the exterior two-edge path already gives
  [ordinary output at least five](fork_active.md).
* For a disjoint interval with both arms nonbare the
  ordinary step inequalities on the adjusted data give
  \(O\ge H_0+2\ge4\). With one nonbare arm use the
  [mixed proof](gap_disjoint.md), which gives \(O>4\)
  using only ordinary maxima as lower bounds. With both
  arms bare apply [the local two-deficit proof](bare_one_four.md).

These are precisely the hypotheses for excluding the
[remaining bare triangle](bare_rung_parallel.md),
including coincidences of regions used by the two ends.
Thus the first steps from the two ends are distinct,
each giving \(O>2\). This contradicts the total budget
of four and proves the theorem.

## At the defect

If a graph attaining \(N\) has a bivalent vertex \(z\),
and the longest cycle through \(z\) is twice the shortest,
then **the two neighbors of \(z\) do not separate
\(G-z\)**. Indeed otherwise use the
[parallel reduction](one_defect_fork.md#two-restrictions-in-the-other-cases).
In its notation the longer-minimum arm has minimum \(d+1\),
maximum \(2d+2\) and lacks both \(2d+1\) and \(2d-2\).
Deleting both leaf edges gives a connected graph with
minimum \(d-1\), maximum \(2d\) and missing deficits one
and four. Its new ports are bivalent since the graph is
smaller than \(N\) with all other degrees at least three.
This contradicts the theorem.

Together with [the fork exclusion](fork_closure.md), this
leaves only a 2-connected core with two disjoint pairs of
marks and an interior separating pair in the equality case.
The proof places no restriction on a larger ratio beyond
the previously known bounds.
