# Charging all the path sections of even cycles

Let \(G\) be a finite simple path \(P\) together with arbitrary
chords between its vertices. Assume there is no simple cycle
of length \(2^j\) for \(j\ge2\). Write \(u\) for the number
of sites with no chord, counting path ends if applicable.
All constants below are absolute and ineffective.

**Theorem.** For any family of edge-disjoint even simple cycles,
if the cycles together use \(k\) chords, their total length
is \(O(u+k)\). In particular this holds for vertex-disjoint
cycles and for a single even cycle with any number of chords.

There is also a single set \(W\) of \(O(u)\) sites with total
degree \(O(u)\) such that at **every** cut between a prefix
and a suffix of \(P\), only \(O(1)\) sites on either side
outside \(W\) are incident to crossing edges. This counts even
edges going to \(W\). Consequently deleting \(W\) leaves
absolutely bounded pathwidth and maximum degree.

## Simultaneous control of large components

Use the [interval family](perimeter_span.md#interval-family).
It consists of the spans of odd-span chords and both intervals
formed by the left and right ends, respectively, of any two
even-span chords crossing a common path cut. At a threshold
\(K\) retain intervals of length at least \(K\) edges. Components
are maximal contiguous runs of sites in their union. Size
counts sites.

There are fixed positive integers \(K,A\) such that for every
\(t\ge1\) the \(t\) largest components have total size at most
\(A(u+t)\), using all components if fewer exist.

Suppose otherwise, taking \(K=i, A=i^2\) and counterexamples
with \(i\to\infty\). Write \(M>i^2(u+t)\) for the total size
of those largest components. Use the
[degree-two graph on components](perimeter_span.md#a-bounded-number-of-directions),
joining two if even-span chords between them have endpoint
spread at least \(K\) in each. Its degree bound holds since
the hull of the opposite ends in each direction, if long
enough, itself belongs to the interval family.

Start from **all** the designated largest components. Let
\(T_j\) be the total size within distance \(j\) of this set.
There are at most \((2j+1)t\) components there. Each new
component has size at most \(M/t\), so
\[
                T_0=M,\qquad T_j\le (2j+1)M .
\]
Take \(R=\lfloor\sqrt i\rfloor\). For some \(1\le r\le R\)
we have \(T_r/T_{r-1}\le (2R+1)^{1/R}=1+o(1)\).
Select all components within this radius \(r\). For their
number \(q\) and total size \(T=T_r\) we have
\[
      qK\le(2R+1)ti=o(T),\qquad u=o(T),\qquad
      T-T_{r-1}=o(T).
\]
Every component strictly inside the radius has all its
neighbors selected.

These are all the selection properties used in
[recovering local chords](perimeter_span.md#recovering-local-chords)
and [charging the shorter side](perimeter_span.md#charging-the-shorter-side).
In detail, the small opposite hulls add at most \(2qK\) sites.
Outside the last layer, lost chord incidences can leave
only \(O(qK)+u\) sites without chords. The same limit argument
therefore leaves \(o(T)\) exceptional sites without a chord of
span at most \(\lfloor\sqrt K\rfloor\) inside their own
component. The charging proof covers the generating intervals
strictly inside radius \(r\) by \(o(T)\) sites. In that proof
the joint hull of intervals on one side of a charge still
belongs to a selected component since it contains one of
those intervals. No common starting component is needed.
But the generating intervals strictly inside the radius
cover \(T_{r-1}=T-o(T)\) sites. This proves the claim.

## A single exceptional set for every cut

Fix the constants of the claim. Let \(W\) be the union
of all components with more than \(2A\) sites. If there
are \(t>0\) such components, then
\[
                    2At<|W|\le A(u+t),
\]
so \(|W|\le 2Au\), also true if there are none. Set
\(L=\max(K,2A)\). Every generating interval of length
at least \(L\) lies entirely in \(W\).

Fix any cut. Odd-span chords of span at least \(L\) have
both ends in \(W\). The shorter odd-span chords crossing
the cut use at most \(L\) sites on each side. Among all
even-span chords crossing this cut, the hull of their
left ends either has fewer than \(L\) edges or is a
generating interval of length at least \(L\), by taking
chords to the two extremes. The right endpoints can
coincide. Thus at most \(L\) left ends lie outside \(W\).
The same holds for the right ends. Including the path
edge, at most \(b=2L+1\) sites on each side outside
\(W\) are incident to any crossing edge.

In particular every vertex has at most \(2b\) neighbors
outside \(W\), by using the two cuts immediately next
to it when present. The subgraph induced by \(W\) has
\(O(|W|)\) edges by the
[hereditary linear edge bound](apex_limit.md#choosing-the-thresholds).
Thus the total degree on \(W\) is \(O(u)\).
On the remaining sites take the original order. At most
\(b\) sites of each prefix have a neighbor later in the
order. These sites together with the next site as it
is introduced give bags of width at most \(b\). Every
edge is covered when its later endpoint is introduced,
and each vertex remains until its last later neighbor.

## Counting cycle sites

Breaking an even cycle at its chords gives one interval
of the path per chord, allowing singletons. Every cycle
uses at least one chord. There are \(k\) intervals in all,
and at most \(2k\) endpoint occurrences. At an interior
site the two path edges are both used by the cycle.
Hence any incident chord with its other end in the
same interval is a chord of the cycle. Outside \(W\)
at most \(2b\) sites per interval can have an incident
chord leaving it, by the cuts at its two boundaries.

Each site can occur as an interior site at most once
in the entire packing, by edge-disjointness. Thus the
total number of occurrences of sites with no chord of
their own cycle is at most
\[
                      (2+2b)k+u+|W|.
\]
By [even-perimeter closure](even_perimeter.md), every
sufficiently long even cycle in this dyadic-free graph
has a fixed positive fraction of such sites. The remaining
cycles have bounded length and there are at most \(k\)
of them. This proves the theorem.
