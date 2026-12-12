# A two-edge detour margin and the order of the first obstruction

All graphs here are finite, nonempty, simple and undirected.
A dyadic cycle is a simple cycle of length \(2^k\) in edges,
\(k\ge2\). A terminal graph is connected with distinct \(s,t\)
of degree at least two, every other vertex of degree at least
three, and no dyadic cycle. Let \(d,b\) be the minimum and
maximum lengths of simple \(s,t\) paths.

**Computer-assisted theorem.** The following statements are equivalent.

1. Every graph of minimum degree at least three has a dyadic cycle
   (Erdős 64).
2. Every terminal graph satisfies \(b\ge 2d+2\).

More precisely, let \(N\) be the least order of a graph with
no dyadic cycle, minimum degree at least two and at most one
bivalent vertex. Set \(N=\infty\) if none exists. Then
\[
      \min\{|V(Y)|:Y\text{ is a terminal graph with } b\le 2d+1\}
                   = N+2 ,
\]
with the same convention. Every order minimizer that also
minimizes size is a triangle on \(s,t,x\) attached only at
\(x\) to a graph attaining \(N\).

In particular, **any** terminal graph of order \(n\) with
\(b=2d+1\) would imply a counterexample to Erdős 64 of order
at most \(2n-5\). No such graph is exhibited here. The
[published equivalence](../shore_push/detour_replay/README.md)
has a strict inequality \(b>2d\) for bivalent terminals.
The extra unit here uses written arguments and finite
calculations, with no new Lean verification.

## Minimization

Finiteness of \(N\) is equivalent to failure of Erdős 64.
Indeed any graph contradicting 64 qualifies. In the other
direction, with a single bivalent site identify those sites
in two disjoint copies. The merged site has degree four and
a simple cycle cannot switch copies, since it would have to
revisit that site. With no bivalent site use the graph itself.

A minimizer for \(N\) is connected by taking a component.
Attach a triangle there at the bivalent vertex, or at any
vertex if there is none, with the two new vertices as terminals.
Only the triangle is a new simple cycle, and the new terminal
lengths are one and two. This proves the upper bound \(N+2\)
when finite.

Conversely, if any terminal graph satisfies \(b\le2d+1\),
choose \(Y\) minimizing order \(n\) and then size among
**all** such graphs, with no other restrictions. In particular

* every terminal graph on fewer vertices satisfies \(b\ge2d+2\),
* no proper connected subgraph of \(Y\) with the required
  terminal degrees, even with changed terminals, can have
  \(b\le2d+1\).

If a component off the block chain from \(s\) to \(t\)
attaches at \(x\), keep its vertices and \(x\). Call the
result \(W\). Only \(x\) may now have degree below three.
If its degree is one, deleting it gives a nonempty graph
with at most one bivalent vertex and all other degrees at
least three. Otherwise \(W\) itself has those degrees.
At least two vertices of \(Y\) are outside \(W\), since
with just one that terminal would have degree at most one.
Thus \(N+2\le n\). Equality is necessary throughout by
the triangle construction. In particular \(W\) has order
\(N\) and its complement consists of two vertices. If
\(x\) were a terminal one of those vertices would be
a nonterminal with at most two neighbors. So the two
outside vertices are the terminals, forming the triangle
with \(x\) by degree.

Otherwise the graph consists of the block chain. If it
has \(k\) nonbridge blocks and is not a single block,
each such block with its two chain ends satisfies
\(b_i\ge2d_i+2\) by the first minimality property.
All its internal degrees are retained. There are at most
\(k-1\) bridges since terminal degrees are at least two
and consecutive bridges would create an internal bivalent.
Hence \(k\ge2\) and \(b-2d\ge2k-(k-1)>1\), since
the block paths can be chosen independently and joined
at successive cut vertices. Thus only 2-connectivity
remains to be excluded.

## Applying the critical analysis with this minimum

If \(b\le2d\), this \(Y\) is also globally least in
order and then size among the narrow graphs. By
[critical extraction](critical_general.md) it contains
a smaller terminal graph with \(b'=2d'+1\), impossible.

If \(b=2d+1\), apply the analysis of
[the smallest critical subgraph](smallest_critical.md)
directly to \(Y\). We detail why the original ambient
hypothesis of a larger least narrow graph can be dropped.
There is no need to assume such a graph exists.

* We already proved 2-connectivity. The nine-edge spread
  gives \(d\ge8\). The two-contact block comparisons,
  edge and arm deletions and truncations use just the two
  minimality properties above. The interior degrees and
  disjointness tests apply inside \(Y\) itself.
* In the argument on deleting both terminals, each separate
  component restored with both terminals has a path of
  length at least eight, so any other component omits at
  least seven vertices from that comparison. Identification
  followed by a triangle adds one vertex net. The resulting
  graph still has fewer than \(n\) vertices.
* In the [sibling comparisons](core_detour.md#two-arms-on-the-same-side),
  including their [weighted use](weighted_strict.md), one adds
  at most three vertices to an arm while even a mate of maximum
  six omits at least five interior vertices. The shifted tests on rails
  in [extraction](critical_general.md) and [the rung proof](critical_rungs.md)
  use the same caps with at least twelve omitted vertices
  on the other rail. For the
  [phase argument](../shore_push/FourStemPhases.md) a single
  trimmed child uses caps with at most five extra vertices,
  and an omitted mate has maximum at least eleven.
* The larger [Seven A comparison](critical_one_disjoint.md#two-private-pieces)
  adds seven vertices to a rail and omits a disjoint rail
  with a path of length at least eighteen. Thus here too a
  dyadic cycle is forced, since otherwise the comparison is
  a smaller terminal graph with lengths one and two.

The [classification and its replays](critical_diamond.md)
therefore give a diamond, and the [large arm replacement](diamond_closure.md)
produces a terminal graph with lengths one and two of order
strictly smaller than \(n\), the last contradiction. This
proves the formula and equivalence. The bound \(2n-5\)
follows from \(2N-1\le 2n-5\).

## Application at order N

For finite \(N\), every terminal graph on at most \(N+1\)
vertices now has \(b\ge2d+2\). In a graph attaining \(N\)
with a sole bivalent \(q\), deleting \(q\) leaves a terminal
graph at its two neighbors. Indeed, a disconnected deletion
would already give a smaller component with at most one
bivalent vertex. Thus if the shortest cycle through \(q\)
has length \(g\), the longest has length at least \(2g\).
When there is no bivalent vertex, remove any edge instead.
It cannot be a bridge by the same component argument, and
the longest cycle through that edge has length at least
\(2g+1\) for the corresponding shortest \(g\).

Spanning a dyadic value in this way does not imply hitting
it. The [one-defect problem](terminal_comparison.md) remains
open, including the case of no defect.
