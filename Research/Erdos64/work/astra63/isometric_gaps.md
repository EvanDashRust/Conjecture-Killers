# Globally isometric substitutions do not control all return gaps

**Negative result for a proposed lemma.** The
[earlier rerouting proof](../shore_push/ReturnGapLens.md) uses cycles
that are isometric after the shared exterior is deleted. This
qualification is essential. Even in finite simple 2-connected graphs
without any power-of-two cycle, the largest gap between consecutive
terminal path lengths can exceed an arbitrarily large multiple of
the maximum length of a cycle isometric in the full graph.
Maximum degree four suffices. There are degree-two sites, so this
does not give a counterexample to Erdős 64. The
[short-return theorem](short_return_core.md) concerns a different
condition, a gap above an entire short range.

## A 13-site control

In \(K_4\) replace \(01,12,23\) by internally disjoint paths of
length \(L\), keeping \(02,03,13\) as single edges. Use terminals
\(0,3\). The terminal lengths with multiplicity are
\(1,L+1,L+1,L+2,3L\). For \(L=4\) the graph has order 13 and
the only isometric cycles have lengths 6, 6, 7. Each uses one
subdivided edge and its return on the tree of three short edges.
A cycle using two or more long edges is not isometric. The tips
of one such edge are distance \(L\) along that cycle but at most
three via the tree. In an exchange away from the longest path
one must use a cycle and change to a different terminal path.
The longest path visits every site, and each cycle containing one
long edge has an interior branch site on the other arc, preventing
that exchange. Equivalently the symmetric difference with any
other terminal path contains at least two long edges.

These examples for \(L=4,8,16,32\) are checked by
[physical enumeration](check_global_flips.py), including every
cycle, its ambient distances, and the symmetric differences.
Their cycles all have a nonzero number of unit edges less than
\(L\) and at least one long edge. For dyadic \(L\) none is dyadic.
The long edge interiors have degree two.

## No constant factor at maximum degree four

Fix any integer \(g\ge4\). Take an odd \(n\) sufficiently large
as specified below. On \(n\) sites take a cycle \(T\) and a
Hamiltonian path \(P\), with edge-disjoint union of girth at least
\(g\). Choose a power of two \(L\ge 2n\). Keep every edge of
\(T\) at unit length and replace each edge of \(P\) by its own
path of length \(L\). The two ends of \(P\) are the terminals.
The graph is 2-connected by starting with \(T\) and adding ears.

Every simple cycle is \(T\) itself, of odd length, or uses some
positive number \(a\) of full long paths and \(b\) short edges
with \(1\le b\le n<L\). The inequality \(b\ge1\) uses acyclicity
of \(P\). Thus its length \(aL+b>L\) is not divisible by \(L\)
and cannot be dyadic. Every globally isometric cycle uses at
most one long path. With two or more, the ends of one would
have distance \(L\) measured in the cycle, greater than their
distance via \(T\). So its length is at most \(L+n\).

The expanded \(P\) is the unique longest terminal path. Any other
one \(Q\) uses whole links and gives a simple terminal path on
the \(n\) sites. If it misses \(j\) edges of \(P\), it can use at
most \(j\) edges of \(T\) by the bound \(n-1\) on path lengths in
the unexpanded graph. On those sites the symmetric difference of
the two paths is nonempty and even at every vertex. **Only for
a lower bound** we use that it contains a simple cycle. Hence
\(2j\ge g\). The final gap in the actual length spectrum is at
least \(g(L-1)/2\), whose ratio to \(L+n\) is unbounded.
In particular no exchange on a single globally isometric cycle
can leave the longest path.

## Existence of the two orders

Start with a fixed cycle and a Hamiltonian path on the same sites,
allowing duplicated edges of different colors at first. Count a
parallel pair as a two-cycle. The maximum degree counting colors
is at most four. Take
\[
 n-1 > 8\left(1+4\sum_{i=0}^{g-1}3^i\right).
\]
If the current girth \(h\) is below \(g\), choose a path edge
\(ab\) on a shortest cycle. Such an edge exists since \(T\)
alone has length \(n\). Choose another path edge \(cd\)
whose endpoints are both more than \(g\) away from both \(a,b\).
The two radius-\(g\) balls together meet at most the displayed
number of edges, by the degree bound. Orient and relabel so
the path order is \(a,b,\ldots,c,d\). Replace the two path edges
by \(ac,bd\), reversing the segment from \(b\) to \(c\). This
is again Hamiltonian and the other color is unchanged.

A cycle with one new edge has length greater than \(g\) by the
old distances. A cycle with both either uses an old route between
the distant sets, or uses old routes between \(a,b\) and between
\(c,d\) avoiding both removed edges. Each of these latter routes
has at least \(h-1\) edges, by closing it with the corresponding
removed edge. Thus the new cycle has length at least \(2h>h\).
No cycle of length at most \(h\) was created, and a shortest one
was destroyed. Repeating decreases the finite vector of cycle
counts at lengths \(2,\ldots,g-1\) lexicographically, giving
the claimed orders without parallel edges.

The unbounded example tests global substitution arguments under
square and all higher dyadic exclusions. It deliberately leaves
the degree problem at the subdivision sites. Any further inference
using those degrees will need a different argument.
