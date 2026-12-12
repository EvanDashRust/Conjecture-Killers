# Switching on a packing of long cycles

This is a quantitative version of the switching argument in
@soyo174's informal high-girth notes B/3 and C/3 (12 December
2026). The residue-class argument below uses up to four returns.
No estimate depending on the order or maximum degree is needed.

**Theorem.** Let \(t\ge 2^{48}\) be an integer, \(1\le R\le t/100\).
In a finite simple graph of girth at least \(t\), take a nonempty
family of vertex-disjoint cycles of the same parity, each of
length \(h\in[t,2t)\). A vertex on one of the cycles is eligible
if it starts a simple path of length \(1\) to \(2R\) to a vertex
of the family, with its first edge off the starting cycle and
its interior off the whole family. The destination can be on
the starting cycle. If on each cycle at least \(0.46h\) vertices
are eligible, the graph contains a simple cycle of length
\(2^k\) for some integer \(k\ge2\).

Use the parameters
\[
 n=\lceil\log_2 t\rceil,\qquad m=2^{18}(n+1),\qquad
 P=24m,\qquad D=13(3P+1).
\]
We call the cycles blocks. A traversal of a block between
distinct entry and exit vertices has a short arc of length
\(a\) and a long arc of length \(h-a\), with gain \(h-2a\)
on switching. All choices of arcs on distinct blocks along
a chain are independent.

## Routing and returns

Grow a chain of distinct blocks, with simple connectors of
length at most \(2R\) between successive blocks. Connector
interiors are disjoint from all blocks and from one another.
The entry on the last block is the arrival vertex, arbitrary
for the initial block. A usable exit is a vertex other than
the entry with an eligible path to a fresh block avoiding
the whole chain after departure. With at least \(0.45h\)
usable exits choose one by the rule below and extend.
Finiteness ensures a stop.

When fewer are usable, take one witness from each eligible,
unusable vertex other than the entry. Truncate at the first
subsequent contact with the family or an existing connector.
The destination is on the current block or an old **bucket**,
meaning an earlier block together with the interior of its
outgoing connector. Indeed a fresh block as destination
would make the exit usable. The truncated paths have
interiors off the chain.

Partition each block into at most six successive sectors,
each with at most \(\lceil t/3\rceil\) vertices. The path
within a sector between two of its vertices has length less
than \(t/3\). Fix one sector of the last block.

* No truncated path starting in the sector returns to it,
  by girth. Two paths starting there cannot meet. Otherwise
  their initial portions to a first intersection and the
  sector arc give a simple cycle of length below
  \(4R+t/3<t\). One can minimize the sum of the two
  initial lengths to ensure disjoint interiors.
* At most one ends in any specified different sector of
  the last block, or in any specified sector of an old block.
  Two would close with the two sector arcs in length below
  \(4R+2t/3<t\). At most one ends in a given connector
  interior by the same argument with the connector segment
  costing at most \(2R\). Thus there are at most five
  self-returns and at most seven paths to each old bucket.

There are more than \(0.01t-1\) truncated paths in total.
Since \(D<2^{28}(n+1)\) and
\(100\cdot2^{34}(n+1)<2^{n-1}\) for \(n\ge48\), we have
\(42D<0.01t\).
Consequently one sector has returns to at least \(D\)
distinct old buckets, since \(6(5+7(D-1))=42D-12\).
Keep one path per such bucket. All are disjoint.

## Selecting switches online

Among successive traversed blocks, take the first \(m\)
in each period of \(P\) as a **seed**. The others are
fillers. We specify each exit and a reference arc to it
using just the available exits and the preceding history.
A complete seed, with connectors fixed, realizes every
length in a progression
\[
                A_0,\ A_0+4,\ \ldots,\ A_0+4t-4 .       \tag{1}
\]
Choose a realization of its least length as the reference.
References can be finalized at the end of a seed since
the chain avoids whole blocks independently of the arcs.
For an incomplete final seed take any of its realizations.

To prove (1), use \(W=\{0,\ldots,4t-1\}\). Within the seed
maintain a set \(U\subseteq W\) of realizable offsets above
a common base length, initially \(\{0\}\). On one block
let \(S\) consist of all positive usable gains. Each gain
arises at most twice, and only the antipode can have gain
zero. Thus
\[
  0.225h-1\le |S|\le h/2,\qquad
  S\subseteq[1,h-2],\qquad d\equiv h\pmod2\quad(d\in S).
\]
For any \(d\in S\) we can update \(U\) to
\((U\cup(U\pm d))\cap W\) with either sign. Use the exit
giving \(d\), and add the short arc length to the base
for a positive shift, the long arc length for a negative
shift. A fixed connector adds its own length to the base.

Write
\[
 C_j=\sum_{0\le x<x+j<4t}
       |{\bf1}_U(x)-{\bf1}_U(x+j)|,\qquad E=\sum_{d\in S}C_d .
\]
The two signed shifts of magnitude \(d\) together would
add \(C_d\) points, counting the two prospective increases
separately. Some single choice adds at least
\(E/(2|S|)\ge E/h\).

For \(1\le u\le\lceil t/16\rceil\), the three sets
\(S,S+2u,S+4u\) have union of size at most \(h/2+2u\)
by parity. The sum of their three pairwise intersection
sizes is at least
\[
            3|S|-h/2-2u\ge0.05h-5\ge3h/64 .
\]
Consequently for \(\delta=2u\) or \(4u\) there are
at least \(h/64\) pairs \(d,d+\delta\) in \(S\).
For each such pair,
\[
                     C_\delta\le2(C_d+C_{d+\delta}).
\]
Indeed detour from \(x\) to \(x+\delta\) via \(x-d\)
if that belongs to \(W\), and via \(x+d+\delta\)
otherwise. In the latter case \(x<d\) and
\(d+\delta<2t\), so the detour stays in \(W\).
For either rule each edge of either given length is
counted at most once. Summing the inequality over the
pairs gives \(C_\delta\le256E/h\), since each member
of \(S\) appears in at most two pairs. By the triangle
inequality \(C_{j+k}\le C_j+C_k\), hence
\[
             C_{4u}\le512E/h,\qquad
             C_{4j}\le8192E/h\quad(1\le j<t),
\]
using at most sixteen summands for the second bound.

For residues \(i\bmod4\) let \(a_i\) count the occupied
points of that class, \(b_i=t-a_i\), and \(r_i=\min(a_i,b_i)\).
Counting all cut pairs in the same residue gives
\[
       \tfrac t2\sum_i r_i\le\sum_i a_i b_i
         =\sum_{j=1}^{t-1}C_{4j}\le8192t E/h .
\]
Until one class is full, \(\sum r_i>0\), so some shift
increases the total occupancy by at least
\(\sum r_i/16384\). At least one class with a positive
increase gets at least \(r_i/16384\). In particular
the potential
\[
     \sum_i\left(\log_2(a_i+1)
               +\log_2\frac{t+1}{b_i+1}\right)
\]
increases by at least \(1/32768\). For an empty class use
its first new point. Otherwise when \(a_i\le b_i\) the
first logarithm gains at least \(\log_2(1+1/32768)\),
and when \(a_i>b_i\) the second does at least as well.
Use \(\log_2(1+x)\ge x\) on \([0,1]\).
The potential starts positive and is at most
\(8\log_2(t+1)\le8(n+1)\). Thus within \(m\) traversals
one class fills. Any remaining seed turns can be fixed
arbitrarily, proving (1).

On a filler choose a usable exit minimizing \(a\) and use
its short arc for the reference. At most \(h-2a+1\)
vertices have short distance at least \(a\) from the entry.
It follows that
\[
         a\le0.275h+1,\qquad (h-a)-2a\ge0.17t .           \tag{2}
\]

## Joining distant returns

List the retained returns by the indices of their old buckets.
Keep thirteen whose indices differ by at least \(3P+1\),
by greedily taking the earliest and skipping the next
\(3P\) possible indices. A chain segment between two such
buckets has at least \(3P\) full interior traversals, each
one using its originally selected entry and exit.

Write \(y_i\) for a retained landing in bucket \(i\),
\(u_i\) for the position of its departure in the selected
sector of the last block measured from one end, and \(r_i\)
for the return length.
If \(y_i\) is on its block choose the entry-to-exit arc
through \(y_i\), either arc when it is an endpoint.
Let \(\delta_i\) be its length minus the original reference
length on that block. For a connector landing leave the
block unchanged and set \(\delta_i=0\). Define \(v_i\)
as the reference distance from the beginning of the chain
to \(y_i\) with **only** this one bucket adjusted.
For \(i<j\) we can travel from \(y_i\) to \(y_j\) along
the chain with these endpoint adjustments and original
references strictly between, in length
\[
                           v_j-v_i+\delta_i .
\]
Indeed the initial adjustment changes the whole prefix
to \(y_j\) by \(\delta_i\), and the used suffix begins at
position \(v_i\). A landing in a connector simply cuts that
connector at the landing.

For odd blocks take any two such returns and join this
segment back through the returns and the sector arc.
Residues will be handled by fillers. Suppose now the
blocks are even, so every \(\delta_i\) is even.
Color returns by the two parities
\[
                     u_i\bmod 2,\qquad (v_i+r_i)\bmod 2 .
\]
Four have the same color. For any two of these returns
the reference closure using the sector arc has even length
\[
               v_j-v_i+\delta_i+r_i+r_j+|u_j-u_i|.
\]
If any such length is divisible by four, use it. Otherwise
all are two modulo four. When the terminal block has length
two modulo four, replacing one sector arc by the other arc
on that block adds two modulo four and suffices.

It remains that the terminal length is divisible by four.
Write \(i<j<k<l\) for the four equal-colored indices.
Use the two disjoint chain segments \(i,j\) and \(k,l\)
and their four returns. Of the two matchings of consecutive
departures in cyclic order around the terminal block, at
least one is different from the segment matching. Take
its two disjoint arcs between successive departures.
This makes one cycle. Its reference length is divisible
by four. In fact, after subtracting the common position
parity from all four coordinates \(u\), the new coordinates
are even. Either arc between any two has length congruent
to the **sum** of their new coordinates modulo four, since
difference and sum agree and the block length is divisible
by four. The total arc contribution thus agrees with that
of the two separate sector closures, each of total length
two modulo four.

All these cycles are simple. The adjusted chain segments
use distinct buckets, the returns have disjoint paths with
interiors off the chain, and the terminal arcs are disjoint
from the old buckets and do not pass through other selected
departures. No interior block of a segment was adjusted in
the construction. Hence we may now change those turns.

## Reaching a power of two

Let \(s\in\{1,2\}\) be the number of chain segments, \(q\)
their total number of traversals strictly between endpoint
buckets, and \(c\) the number of seed turns among these
traversals. Each segment contains at least two complete
periods strictly between its endpoints. Moreover
\[
     q\ge3Ps,\qquad c\le m(q/P+s)\le q/18
\]
by counting whole periods and a remainder on each segment.
Select two complete seeds and keep all remaining seed turns
fixed at reference. The chosen seeds give every increment
divisible by four from zero through \(8t-8\), above the
reference closure.

In the odd case take three interior fillers and fix their
switches to make the reference closure a multiple of four.
This is possible since three odd residues have subset sums
covering all four residues, as each is \(1\) or \(-1\)
modulo four. In either case partition the remaining fillers
into groups of at most four having gain sum zero modulo
four, leaving at most three unused. Repeatedly take a
nonempty such group among any four by comparing their five
partial sums including zero. Keep unused turns short.
Each group gives a positive multiple of four at most
\(4(2t-3)\le8t-8\). Adding the option to switch an entire
group extends the existing progression by that amount
without gaps, by overlap of the two translates. Thus all
multiples of four from a length \(A\) to a length \(B\)
are attained.

For clarity, we bound \(B-2A\) even if the fixed turns
are very expensive. Each grouped filler pays at least
\(0.17t\) by (2). All \(c\) seed turns and at most six
other fillers cost at worst \(2t\) each in the lower
bound, since each fixed turn costs less than \(2t\)
and positive increments only help. There are at most
\(q+2s\) full or partial connectors, \(2s\) endpoint
blocks, \(2s\) returns, and terminal arcs totaling less
than \(2t\). Consequently
\[
 \begin{aligned}
 (B-2A)/t
 &\ge0.17(q-c-6)-2(c+6)-0.02(q+2s)-4s-0.04s-2\\
 &\ge0.15q-2.17c-24\ \ge\ q/36-24>0 .
 \end{aligned}
\]
The first power of two at least \(A\) lies in this progression
since \(A\ge t\) by girth. This proves the theorem.
