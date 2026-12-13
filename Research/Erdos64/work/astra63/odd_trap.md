# The exact obstruction to the odd-perimeter extension

All graphs are finite simple undirected unless explicitly
taking a limit. A dyadic cycle is a simple cycle of length
\(2^j\) with \(j\ge2\).

Call a graph with a specified spanning path from \(s\) to
\(t\) a **bipartite trap** if it is bipartite, dyadic-free,
has at least one internal site on the path, and every
internal site has degree at least three. The ends may
have degree one. Requiring degree at least two there
gives the same existence question. Delete a leaf end,
leaving the rest of the spanning path. Only its new end
can lose degree. A three-site path cannot satisfy the
internal degree condition, so this process stops with
a nontrivial trap.

**Equivalence.** The following statements are equivalent.

1. There exist \(c>0\) and \(n_0\) such that every odd
   perimeter of order \(n\ge n_0\) with at least
   \((1-c)n\) sites incident to chords has a dyadic cycle
   in the perimeter and its chords.
2. Every sufficiently large Hamiltonian graph of odd
   order and minimum degree at least three has a dyadic
   cycle.
3. There is no bipartite trap.

In fact a single trap would give counterexamples of **all
sufficiently large odd orders** in statement 2, of uniformly
bounded maximum degree and with uniformly bounded circular
chord spans. In the other direction, hypothetical failures
of statement 1 with vanishing chordless fraction must
contain linearly many disjoint bounded bipartite traps,
each with its two ends as the only possible exterior
contacts.

## From one trap to odd cycles

Prune leaf ends as above. Use \(r\ge3\) disjoint copies
in cyclic order, joining the last end of each to the first
end of the next by an edge or identifying these two ends.
The joins are disjoint and arbitrary. The spanning paths
give a Hamilton cycle. Every site now has degree at least
three, and the maximum degree is at most twice the original
maximum. If the trap has order \(k\) and \(j\) identifications
are used, the order is \(rk-j\). The integer intervals
\([r(k-1),rk]\) cover all sufficiently large orders since
consecutive intervals eventually touch. Every chord has
circular span at most \(k-1\).

A simple cycle using more than one copy must make one
complete passage between the two ends of each copy.
Indeed entry and exit at the same end would repeat a site,
and the only remaining connections follow the cyclic order.
Equivalently the junctions and pieces form a cycle of
two-terminal graphs, allowing single edges as pieces.
By bipartiteness every passage in a given copy has the
parity of its spanning path. Thus all such cycles have the
parity of the order \(rk-j\). At an odd order they cannot
be dyadic, and an internal cycle was already excluded.
This proves \(2\Rightarrow3\). Clearly \(1\Rightarrow2\).

## From odd cycles to bounded traps

Suppose statement 1 fails. Take a sequence of dyadic-free
odd cycles of growing order \(n\) with chords incident to
all but \(o(n)\) sites. Open the cycles at one perimeter
edge each. Use the [spanning-line limit](even_perimeter.md#why-chords-cannot-escape)
on the open paths with the chords. In particular the limit
is unmarked, has a single spanning double ray of path edges
in the component, and has minimum degree three. The component
is either a double chain of finite blocks and bridges or
a 2-connected graph with two ends.

All chords in the limit have **odd** span along the line.
Here is a direct justification needing only the
[even-perimeter theorem](even_perimeter.md). The maximum
degree in the finite graphs is \(o(n)\). Indeed for
each fixed span bound the short chords at any site are
bounded in number, and the number of chords of diverging
span is \(o(n)\) by the same path theorem. A chord of
bounded even span \(a\) on the opened path would give
an even perimeter of length \(n-a+1\) by taking the
complementary arc and the chord. Only \(o(n)\) sites
can lose all chords, since boundedly many omitted sites
have total degree \(o(n)\) and the two chord ends cost
at most two further exceptions. This is impossible for
large orders. Thus every fixed even span is excluded
in the limit. Since the line spans, its alternating
coloring gives bipartiteness of the whole component.

In a double chain the line passes from contact to contact
through each nonbridge block, spanning it. There is such
a block by minimum degree three. All its noncontacts
have full degree. In the two-ended 2-connected case
there must be a nonempty finite component after deleting
some two sites almost surely, by the
[case without finite traps](single_line.md#three-tracks-and-the-case-without-finite-traps).
Restore its incidences to these two sites. The line must
leave the finite component in both directions via distinct
sites, and cannot return through either. Thus one section
between them covers exactly that component internally.
Again all internal degrees are full. In either case this
is a finite bipartite trap.

For the packing assertion, take as a certificate a finite
interval along the line with at least one interior site,
all incidences of its interior sites within the interval,
their degrees at least three and the induced graph
bipartite. Such an interval occurs somewhere almost surely.
By countability and visibility, some fixed bound on its
order gives positive probability at its first site.
This is a finite-ball test, requiring no marks on the
interior sites. Therefore a linear number of starting
sites pass the test on the finite paths. The removed
closing edge cannot affect the interior of any such
interval. Greedy selection along the path gives a linear
number of disjoint intervals. The bounds can be taken
uniform for all sufficiently large orders and small
enough chordless fraction by the usual diagonal
contradiction, testing a bound of \(i\), required
fraction \(1/i\), order at least \(i\) and chordless
fraction at most \(1/i\). This proves \(3\Rightarrow1\).

## What a smallest trap requires

Suppose a trap exists, and minimize its order \(k\), then
its edge count. Write \(P\) for the spanning path.

* Its ends have degree at least two by pruning, and they
  are nonadjacent since the edge between them could be
  removed. Its chords form a star forest. Indeed every
  chord must have an internal endpoint incident with no
  other chord, since otherwise deleting that chord is
  permitted. In particular every chord at a terminal
  goes to an internal site of degree exactly three.
* Adding the edge \(st\) makes the graph **3-connected**.
  There is a Hamilton cycle \(P+st\), and the order is
  at least four. A separating pair would leave exactly
  two nonempty intervals of this cycle, with no edges
  between them. One interval with its two boundary sites
  gives a path avoiding \(st\), since the two arcs partition
  the cycle edges. Its internal sites have all their
  incidences in this smaller interval with its two ends.
  This gives a strictly smaller trap. In particular the
  original graph without \(st\) is 2-connected as well,
  since deleting any vertex from a 3-connected graph
  leaves a graph with no bridge.
* Consequently \(k\) is bounded above by an **absolute
  constant**, without any minimum-order comparison.
  In the completed graph one edge meets every dyadic
  cycle, and there is a Hamilton cycle. Apply the
  [unbounded-degree Hamiltonian transversal bound](one_hub.md#almost-spanning-paths-remove-every-degree-restriction).
  With its constants \(c,L\), necessarily
  \(k\le\max(L,1/c)\). This bound is ineffective.

### Even imposing 3-edge-connectivity

Statement 2 in the equivalence may be restricted to
**3-edge-connected** graphs. In fact take the smallest
trap just described. It is bridgeless, so separating
its two terminals costs at least two edges. Separating
any sites from both terminals with the terminals on the
same side costs at least three, by 3-connectivity of
the completion.

Use the cyclic construction with all joins identifications
except possibly one. Its order can be either \(r(k-1)\)
or \(r(k-1)+1\), so choose odd order. Any nontrivial
vertex partition splitting some pair of successive
junctions splits at least two pairs around the circle.
Each split across a trap costs at least two edges and
the possible single-edge piece costs one. If all
junctions are on the same side, one trap is split with
its terminals together. Thus every cut costs at least
three. This gives arbitrarily large 3-edge-connected
examples of bounded maximum degree from a single trap.
The equivalence with statement 3 follows.

## A smaller one-defect witness

Write \(N\) for the [one-defect minimum](terminal_comparison.md),
allowing infinity. For **every** bipartite trap of order
\(k\), not only a smallest one, we have
\[
                   3N-1\le 2\lfloor k/2\rfloor.               \tag{1}
\]
In particular a smallest trap would also force a bounded
counterexample to Erdős 64, since two copies of a
one-defect witness can be joined at the bivalent if needed.

Prune leaf ends first, continuing to write \(k\) for
the possibly smaller order. Set \(m=\lfloor k/2\rfloor\).
The two parts have sizes differing by at most one since
the path spans. At even order take either part as rows
and the other as columns. At odd order take the larger
part as rows and omit one end of the path from these
rows. In both cases there are now \(m\) rows and \(m\)
columns. Every row has degree at least three except
possibly one of degree two, since the two ends were in
opposite parts in the even case and in the larger part
in the odd case.

Apply the [binary capacity argument](terminal_comparison.md#a-capacity-bound-for-arbitrary-degrees)
directly, without assuming that the trap is below \(N\).
Trim every row of degree above three to three edges and
retain all other rows as they are. This gives at least \(3m-1\)
edges in total. Use one binary variable per retained edge
and impose even weight in each row. At every column but
one impose
\[
                  \sum_i x_i+\sum_{i<j} x_i x_j=0
                         \quad\text{over }\mathbb F_2,
\]
summing over the variables incident with that column.
This excludes column weights one and two. The sum of
equation degrees is at most \(m+2(m-1)<3m-1\).
The product of one plus the left sides therefore sums
to zero modulo two over all assignments, since every
monomial misses some variable. The zero assignment
is a solution, so a nonzero solution exists.

Each used row joins two selected columns. These edges
on the active columns form a simple graph since a repeated
pair would give a square. Every cycle lifts with twice
its length, so this graph is dyadic-free. Every degree
is at least three except possibly one. There are at
most \(m\) edges. If the exceptional column has degree
one, remove it, leaving at most one bivalent and a
nonempty graph. Thus a one-defect witness of order
\(b\) exists with \(3b-1\le2m\), proving (1).

Neither (1) nor the absolute upper bound on the smallest
trap excludes all remaining finite orders. The equivalence
does not presume the existence of a trap.

## Three edge connectivity near cubic degree

A consequence concerns odd as well as even Hamiltonian
graphs without assuming any order bound on possible traps.

**Corollary.** There are absolute \(c>0,L<\infty\) with
the following property. Let a simple 3-edge-connected
graph of order \(n\) have at most \(cn\) vertices of degree
greater than three. If vertex-disjoint paths and cycles
of lengths at least \(L\) cover at least \((1-c)n\)
vertices, then every edge set meeting all dyadic cycles
has at least \(cn\) edges. This includes every
sufficiently large Hamiltonian graph in this degree and
connectivity class. The exceptional degrees have no
individual upper bound.

For every fixed \(\alpha>0\) one can instead ask for
coverage at least \(\alpha n\), with constants depending
on \(\alpha\), if the *sum* of the degrees exceeding three
is at most \(cn\).

**Proof.** Negate either claim with \(c=1/i,L=i\).
Take the alleged edge transversal \(X\), delete it,
and take all sites of original degree above three as
the hub set \(Y\). Both sets have sublinear size.
Use the [one-hub uniform rooting argument](one_hub.md#uniform-rooting)
on the residual graph off \(Y\), retaining marks for
adjacency to \(Y\) after deleting \(X\). The residual
degrees are at most three, and every limit component is
locally finite of minimum degree three counting the
marks, with the same dyadic exclusion at a common apex.
The path and cycle coverage gives positive probability
of a site on a line, since path ends, breaks and
surviving neighbors along the packed objects of deleted
sites have vanishing intensity.

The unmarked finite test has a direct proof here.
In the limit a nonempty finite set without marks
cannot have at most two outside neighbors. Otherwise
transfer it with all its incidences to the approximants
away from the ends of \(X\), which disappear in every
bounded neighborhood. It then has the same outside
neighbors even in the original graph, and each neighbor
has original degree three. Move into the set each such
neighbor sending at least two edges into it. At most one
edge per original neighbor now leaves the enlarged set,
including at most one from any neighbor left outside.
This gives a cut of at most two edges enclosing a bounded
nonempty set, impossible.

In the first assertion every site is on a line in the
limit by the almost full coverage. This supplies also
the test forbidding a finite nonempty side behind a
single vertex even if there are marks. Indeed the line
must leave it in both directions by distinct sites. In
the second assertion there are almost surely no marks
anywhere since the total degree at \(Y\) is sublinear,
so the unmarked test already suffices. In the first
case [the marked exclusion](one_hub.md#marked-components)
therefore rules out lines on the marked event, using
only the single-vertex test.

For clarity, the [splitting argument](integrable_ends.md#splitting-and-counting-contacts-in-blocks)
in the unmarked case needs only one alteration. On the
unmarked event take the approximating regions away from
marks as in [the conditional proof](one_hub.md#unmarked-components).
They have sublinear inner boundary, including ends of
\(X\) as damage. If the nonempty side off a block at
a nonprivate corner contained no damage, all its exterior
edges even in the original graph would go to that corner.
The corner has original degree three and at least two
edges within the block. This would leave at most one
edge for the side, contrary to 3-edge-connectivity.
This gives the same contact count, hyperfiniteness
and at most two ends.

The rest of [the unmarked proof](one_hub.md#unmarked-components)
uses just these conclusions and the finite tests. There
is a single infinite 2-connected block with no attached
parts, since a double chain of finite blocks
would supply a finite side behind two sites. The two-ended case without finite
traps is excluded there, and in the one-ended case the
[invariant system exclusion](diffuse_unbounded.md)
forbids lines. This contradicts positive line probability.
