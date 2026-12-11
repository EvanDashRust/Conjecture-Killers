# Dyadic rungs on two paths require logarithmic mean length

**Written theorem.** Let two disjoint physical unit paths be indexed
from 1 to \(N\). At some of their positions \(i\) the two sites with
index \(i\) are joined by a path of length \(p_i\), equal to **one
or a power of two at least four**. These paths, called rungs, have
pairwise disjoint interiors outside the two paths. Let \(h\)
positions have no rung. If there is no simple dyadic cycle, then
for every power of two \(L\ge4\)
\[
           N\le 100 L^2+50L(h+\#\{i:p_i>L\}).
\]
In particular a full strip costs \(\Omega(N\log N)\) in total
rung length. This need for growing mean holds also across a
collection of \(o(N)\) full strips with \(N\) positions altogether.
The estimate extends the injectivity idea in
[DyadicArmParallelRails](../shore_push/DyadicArmParallelRails.md).
The exclusion of length two as a rung is used in the proof.

## Two integer placements

Discard the long rungs and count \(e=h+\#\{i:p_i>L\}\) blanks.
At each retained site put
\[
                 A_i=2i+p_i,\qquad B_i=2i-p_i+4L .
\]
All placements are different. An equality on the same side at
two indices gives \(2|j-i|=|p_i-p_j|\). The two rungs and rail
segments between them give a simple cycle of length
\(2\max(p_i,p_j)\), a forbidden power since the lengths differ.
An equality \(A_j=B_i\) forces \(2(j-i)=4L-p_i-p_j>0\), giving
a physical cycle of length \(4L\). Both arguments use entire
rungs and no other vertices off the rails.

Let \(u\) be the number of unit rungs retained. Each nonunit
rung places two distinct even integers in \([2,2N+4L]\), so
\[
                  u\ge N/2-e-L.
\]
Consecutive units are impossible by square exclusion. Hence
the binary string marking units, with blanks counted as nonunits,
has at most \(N+1-2u\le1+2e+2L\) consecutive nonunit pairs.
Indeed at least \(2u-2\) of the adjacent pairs touch a unit.

Delete the blanks and split also at consecutive nonunits, keeping
the original coordinates. There are at most \(2+3e+2L\) remaining
intervals, each alternating. On one of length \(t\), all nonunit
rungs lie at sites of the same parity. Each such rung gives two
placements in a **single common residue class modulo four**,
because every nonunit length is divisible by four. There are at
least \(t-1\) such placements, all in an interval of span at most
\(2(t-1)+4L\). Thus \(t-1\le t/2+L+1\), so \(t\le2L+4\).
It follows that
\[
           N\le e+(2L+4)(2+3e+2L)\le100L^2+50Le .
\]

## Mean length

For a collection of \(b\) full strips with total of \(N\)
positions, the estimate summed within each strip gives
\[
         N\le100bL^2+50L\,\#\{i:p_i>L\},
\]
where the count now ranges over all strips. At each dyadic scale
\(4\le L\le\sqrt{N/(200b)}\) the second term is at least \(N/2\).
Summing and using \(\sum_{L<p_i}L\le2p_i\) over these scales
proves
\[
  \sum_i p_i\ge\frac N{200}
     \#\{L\text{ dyadic}:4\le L\le\sqrt{N/(200b)}\}.
\]
So when \(N/b\to\infty\) the mean tends to infinity. The
disjointness needed to count the cost against a host graph
across different strips must be checked separately.

## Allowing two-edge rungs

**Qualitative extension.** Even if length two is allowed, a
collection of \(o(N)\) full strips with \(N\) positions cannot
have bounded mean rung length. Here it suffices to assume directly
that for any two columns \(i<j\) in a strip,
\[
                         2(j-i)+p_i+p_j
\]
is never a power of two. This avoids asserting any physical
contraction of the graph in the following argument.

Suppose instead a sequence has total cost \(O(N)\). For fixed
dyadic \(L\), the two placements above still have no collisions
among rungs of length at most \(L\). Even with length two
available, a same-side collision produces a power of at least
four. Counting even integers as before and summing gives at least
\(N/2-O(N/L)-o(N)\) units. Let \(L\) tend to infinity after
taking limits in the sequence. No consecutive units are possible
so the number is \(N/2+o(N)\). Splitting at consecutive nonunits
therefore leaves only \(o(N)\) alternating runs, just as in the
binary string calculation above, now with no blanks.

In each run keep the nonunits in order and divide their lengths
by two. This gives a new full list on consecutive indices. Every
displayed sum in the new list is half a sum in the old one, as
the original indices were two apart. Hence the same avoidance
condition holds. The number of sites is \(N/2+o(N)\), the
number of lists is \(o(N)\) and the mean stays bounded. Apply
the argument again. For each fixed \(j\ge0\) the original
number of rungs of length \(2^j\) must therefore be
\(N/2^{j+1}+o(N)\). Each fixed level costs \(N/2+o(N)\)
and the levels are disjoint. Summing over arbitrarily many
fixed levels contradicts bounded mean.
