# Excluding the common-mark fork at a genuine defect

Let \(N\) be the least order of a finite nonempty simple
graph with no dyadic cycle, minimum degree at least two
and at most one bivalent vertex, allowing \(N=\infty\).
All lengths are in edges, on simple paths or simple cycles.
A dyadic cycle has length \(2^k\), \(k\ge2\).

**Computer-assisted conclusion.** If a graph attaining \(N\)
has a bivalent \(z\), and the longest cycle through \(z\)
has exactly twice the length of the shortest through it,
then in \(Z=G-z\) with terminals \(s,t\) at its neighbors,
either

* \(Z-\{s,t\}\) has two components as in the
  [parallel reduction](one_defect_fork.md#two-restrictions-in-the-other-cases), or
* its [pruned core](core_detour.md#core-and-arms)
  is 2-connected with two disjoint mark pairs and has
  a separating pair between them other than the two
  whole pairs.

In particular the fork with a terminal triangle and two
common marks is impossible. This does not handle cycles
through \(z\) spanning a larger ratio or the case without
a bivalent vertex.

## First exclude an independent smaller case

Let \(X\) be 2-connected and dyadic-free, with two distinct
bivalent ports, all other degrees at least three, and
\(|X|+8\le N\). Let \(D,b\) be its shortest and longest
port lengths. We claim
\[
       b=2D+2 \quad\Longrightarrow\quad
       b-r\text{ occurs for some }r\in\{1,2,3,5,6\}.
\]

Suppose all five deficits are absent.
The [serial block proof](fork_blocks.md) applies
with a single normalized menu \(L+1\) of minimum
\(D+1\), excess one. For clarity about the use of the
ambient graph, the phase argument there for a singleton
requires just the four tests on \(X\) obtained by
identifying the ports, adjoining one edge, a two-edge
path, or linking them by an edge each to two distinct
corners of a new triangle. Each has order below \(N\)
and at most one bivalent, and the operations are simple
since spread nine gives \(D\ge7\).
Thus \(D+1\in[P+4,2P-2]\) for some dyadic \(P\),
so \(D\ge11\) and \(D\) is nondyadic.
All the [subsequent reductions](fork_blocks.md#inside-any-block-of-excess-one)
use only these local properties, the five gaps, the
margin on proper pieces and room for the smaller
comparisons. In particular they give a 2-connected core
with two disjoint mark pairs, an interior pair and no
rung at either extreme.

Take the [missing-length budget](gap_transport.md) with
half weight on both sides. The first steps from the two
ends are distinct. An [active first step](fork_active.md)
gives \(O\ge5\). A disjoint first step gives \(O>2\)
by the [unconditional nonbare estimates](gap_disjoint.md)
or by the [bare clean estimate](fork_disjoint.md) together
with the unrestricted bound there. Thus
\(4=2(b-2D)\ge O_L+O_R>4\), proving the claim.

Here is the consequence used in the second stage. A
nonbare arm inside such an order limit with surplus
one has maximum twice its minimum. With \(k\) nonbridge
blocks its maximum minus twice its minimum is at least
\(2k-(k+1)\) by the [two-edge margin](detour_margin.md)
on each block and at most one bridge per internal or end
interface. Thus there is exactly one block between
two leaf edges, and it attains the two-edge margin.
Both ports of this block are bivalent since otherwise
it already has at most one defect. The claim forces
one of the five deficits, inherited by the whole arm.
Hence its full charge exceeds its maximum by at least
four. In particular **every** nonbare arm has adjusted
surplus at least two at half weight. This inference
was not used to prove the preceding claim.

## Return to the fork

The [defect reduction](one_defect_fork.md) gives
\(b_Z=2d_Z+2\), with \(Z\) 2-connected. In the connected
terminal deletion case, a common mark forces the fork.
One arm has dyadic minimum \(m\), maximum \(2m+2\)
and lacks all five deficits. After removing both
compulsory edges and their leaves, the remaining graph
has distance \(m-2\), maximum \(2m\), and the same gaps.
It omits at least eight sites of \(G\) since the
other arm alone has at least thirteen internal sites
by the [ordinary bound](spare.md#replay-and-independent-checks).

If more than one nonbridge block remains, the
[serial calculation](fork_blocks.md) gives a block
attaining the two-edge margin, with both ports bivalent.
It inherits all five gaps by taking longest passages
everywhere else. This contradicts the first stage.

For one block, [the single-block reduction](repeat_gap.md)
gives a 2-connected core, disjoint marks and an interior
separating pair. The [rung exclusion](repeat_rung.md)
now applies using the proved first stage. Take half
weights as before. Each first step gives \(O>4\).
Indeed the active result is unchanged, the disjoint
case with two nonbare arms uses the **strengthened**
adjusted surplus above, and the bare and mixed cases
already give the required strict bound. But the
total budget is only \(2(2m-2(m-2))=8\). This excludes
the last fork case. For disjoint marks in \(Z\)
itself the [arm-distance reduction](arm_distance.md)
excludes the case without an interior pair.

## Evidence

This argument uses written graph reductions with
computer-assisted lemmas, including the
[margin dependencies](detour_margin.md),
[small matching](small_matching.md), the
[short three-terminal classification](spare.md)
and the [two-spare exclusions](repeat_gap.md).
The last two also passed full physical ear-insertion
checks on December 12, 2026. From this directory run

~~~sh
set -eo pipefail
bash spare_replay.sh 13 | diff -u spare_replay.txt -
bash repeat_gap_replay.sh 16 | diff -u repeat_gap_replay.txt -
~~~

The receipts must match without an aborted row. These
replays do not by themselves check the written reductions.
