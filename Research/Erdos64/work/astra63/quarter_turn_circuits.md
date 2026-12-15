# An exact dyadic criterion on a circuit of distinct perimeters

Use a family of disjoint physical cycles of lengths at least \(L\) with maximum possible total covered order, as in [maximal perimeter switches](maximal_perimeter_switches.md). A private return between two of their sites meets the whole family only at its two tips. Its physical menu consists of \(t+1\) attainable lengths of step two, with common \(t\ge1\) throughout. All interiors and all tips of the chosen returns are disjoint across returns.

Consider a circuit of \(r\ge2\) different perimeters, with one such return from each perimeter to the next in cyclic order. For \(r=2\) take two distinct returns between the same two perimeters. On each perimeter \(v\), write \(\ell_v\) for its length and \(a_v\) for the shorter distance between its two used sockets. Put

\[
  S=\sum_v\ell_v,\qquad A=\sum_v a_v,\qquad U=\max_v\ell_v,
  \qquad W=2tr .
\]

Let \(R\) be the sum of the minimum prices in the chosen menus. The following three conditions force a physical simple dyadic cycle:

1. \(R+A\) is even.
2. \(A\le S/4\).
3. \(W+2\ge 2U\).

Indeed, each combination of one of the two arcs on each of the *distinct* perimeters and one menu transit on each return makes a simple physical cycle. Using the longer arcs and maximum prices gives length \(R+W+S-A\), at least \(L\) since \(r\ge2\). This single cycle can replace all touched perimeters while preserving the others. Maximality therefore gives \(R+W\le A\).

Start with the shorter arcs. Switching the internal transits independently gives all even prices in \([R+A,R+A+W]\). Each possible arc change adds \(\ell_v-2a_v\in[0,U]\). Group odd increments in pairs, discarding at most one such increment of size at most \(U\); keep even increments separately. Successively turning on the resulting groups shifts the interval by an even number at most \(2U\). Consecutive step-two intervals have no missing even integer between them by condition 3. Hence all even integers from \(B=R+A\) through at least \(R+A+W+S-2A-U\) occur. The upper end minus \(2B\) is at least

\[
       S-3A-R+W-U \ \ge\ S-4A+2W-U \ \ge\ 0.
\]

Here \(U\ge3\) and condition 3 implies \(2W\ge U\). We have \(B\ge4\) since the two tips on each perimeter and each return have positive separation and \(r\ge2\). Thus the even interval contains a qualifying power of two. When every touched perimeter is even, each arc increment is even and no loss of \(U\) occurs; \(W+2\ge U\) then suffices.

## Obtaining the short turns and their parity

Partition the sites of each perimeter into four consecutive bins with sizes differing by at most one, allowing an empty bin on a triangle. Two sites in one bin are joined inside the bin by a unique spine interval of length at most \(\lceil\ell_v/4\rceil-1<\ell_v/4\). Pick one bin uniformly and independently on each perimeter. A return between distinct perimeters retains both sockets with probability \(1/16\).

Give each socket its index parity along its retained bin. Each surviving return \(e\) has a bit equal to its minimum price plus the two endpoint parities, reduced modulo two. Choose independent fair bits on the perimeters and keep a return if its bit equals the sum of the bits on its incident perimeters. Half survive in expectation. Every circuit in this retained quotient has even short-arc baseline: the bin coordinate parities compute the exact physical arc parity, and the vertex bits occur twice. This yields a deterministic choice keeping at least \(1/32\) of the distinct-rim returns. One can first keep only one return per unordered pair if a simple quotient graph is desired.

Consequently, if all involved perimeters have lengths at most \(U\), every simple circuit of \(r\ge (U-1)/t\) in that selected simple quotient forces a dyadic by the criterion. This explicitly uses a sufficiently long circuit and bounds on the largest touched perimeter. A high count of private switches alone does not assure such a circuit.

## Joining circuits at a shared perimeter

There is also a connectivity statement with no length or optimality assumption. Suppose a chosen connected Eulerian loop-allowing quotient multigraph of returns has maximum degree four. On every touched physical perimeter pair the distinct sockets by one of its two alternating families of consecutive arcs. These arcs and returns initially make a disjoint union of simple physical cycles. If there are multiple cycles, connectedness of the quotient guarantees a perimeter visited by two different ones. Its quotient degree is four. Switch to the other consecutive pairing at that perimeter. The new pairing joins the two visits crosswise and merges the two cycles, without affecting any others. Iteration produces one physical simple cycle containing every chosen return. At every degree-two quotient perimeter either of its arcs can still be chosen independently. This supplies a connected route even through a chain of quotient cycles that meet at single distinct joints. An arbitrary higher-degree quotient, or distinct remote sockets on the same physical perimeter used by multiple visits, requires a separate routing argument.

These results are written graph and integer arguments. There is no Lean replay of them.
