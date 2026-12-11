# Near-powers to arbitrary interior sites

**Written consequences, 2026-12-11.** Use the [minimum comparison](terminal_comparison.md#exact-reduction).
Thus \(H\) is chosen among finite nonempty simple dyadic-cycle-free
graphs of minimum degree at least two with at most one bivalent
vertex. Minimize order, then size. A dyadic \(D\) ranges over
\(4,8,16,\ldots\), independently at each occurrence. All lengths
are physical simple path or cycle lengths.

In the genuine defect case let \(q\) be the bivalent vertex,
\(s,t\) its two neighbors and \(B=H-q\). They need not be
nonadjacent. All other vertices of \(B\) are called interior sites.
Call a vertex high if its degree in \(H\) is at least four.
The results apply in particular to a single 3-connected completion.
They make no decomposition or bound on the order of a block.

## A simultaneous requirement at every site

For each nonneighbor \(v\ne s\) of \(s\) in \(B\), there is an
\(s\)–\(v\) path of length \(D-1\). Indeed \(B+sv\) is smaller
than \(H\) and only \(t\) can remain bivalent. Its forced dyadic
must use the new edge. The same holds from \(t\), and a \(D-1\)
path to an adjacent site would itself close a forbidden cycle.
This characterizes the set of attainable endpoints exactly in
each of the two rows of the path relation.

In particular at every interior site \(v\) adjacent to neither
terminal, both terminals have such a route. For a fixed dyadic
\(D\), **every** pair of routes of length \(D-1\), one from each
terminal to \(v\), must intersect somewhere other than \(v\).
Indeed joining them at \(v\) and using \(sqt\) otherwise gives
a simple cycle of length \(2D\). Conversely an \(s\)–\(t\) path
of length \(2D-2\) splits at its middle into exactly such a pair
disjoint except at the middle. The smaller target length two
is already excluded by square-freeness of \(H\).

Every dyadic path from \(s\) to an interior site \(v\) whose last
edge is \(uv\) yields an \(s\)–\(u\) path of length \(D-1\).
In particular \(u\) cannot be adjacent to \(s\). In the opposite
direction, every \(D-1\) path from \(s\) to a neighbor \(v\ne s\)
of \(t\) avoids \(t\). Otherwise it would enter and leave the
bivalent \(t\), and its last edge would necessarily be \(tv\),
giving the forbidden \(s\)–\(t\) length \(D-2\). Here \(v\) is
not adjacent to \(s\) by square exclusion in \(H\). Thus every
prescribed last edge at \(t\) other than \(st\) occurs on a dyadic \(s\)–\(t\)
path. The assertions are symmetric in the two terminals.

## Fusion and a second set of lengths

In **any** square-free dyadic-cycle-free graph of order \(|H|\)
and minimum degree at least three, every distinct pair admits a
dyadic path. Identify the pair, deleting the possible loop and
merging common incidences. There is at most one common neighbor
by square exclusion, so at most that vertex becomes bivalent.
The merged site has degree at least \(3+3-2-1=3\).
Any dyadic in this smaller graph uses the merged site and must
open between the two preimages. Otherwise it would already have
been a physical simple cycle. This applies to the cubic branch
of the original minimum.

Likewise, in the genuine defect case \(q\) has a dyadic path
to every other vertex except possibly the neighbors on a
triangle through \(q\). The same fusion consumes the defect.
Away from such a triangle the new site still has degree at
least three. In particular an interior site receives a length
\(D-1\) from one terminal in \(B\), also following from the
stronger two individual rows above.

For each terminal, say \(s\), and any interior \(v\) at distance
at least three from \(s\) in \(B\), there is also a dyadic path
from \(s\) to \(v\) **within \(B\)**. Fuse \(s,v\) in \(B\).
No incidence is lost at a common neighbor, and only \(t\) can
remain defective. The same applies to adjacent \(s,v\) sharing
no neighbor, since the degree at the merger is at least three.

## A high neighbor forces the other offset

Call an interior site \(u\) covered if **either** terminal has a
path to \(u\) of length \(D-2\) in \(B\). Equivalently there is
a length \(D-1\) from \(q\) to \(u\) in \(H\), by deleting the
first edge of such a path. Thus if \(u\) is uncovered, the simple
graph
\[
                       X=H+qu
\]
is dyadic-free, has minimum degree at least three, order \(|H|\)
and size \(|E(H)|+1\). We do not assert this contradicts minimality
on its own.

Two facts about any such \(X\) are immediate from the chosen
minimum.

1. No cubic vertex of \(X\) has two high neighbors in \(X\).
   Deleting that cubic vertex would leave at most one defect in
   a smaller graph.
2. If two high vertices of \(X\) are adjacent, they are its only
   high vertices, both of degree four. Otherwise deleting their
   edge leaves minimum degree at least three and a remaining high
   vertex. Deleting any edge at the latter produces a graph with
   at most one bivalent vertex of size below \(|E(H)|\).

These imply the following restrictions on \(H\).

* If some cubic vertex \(w\) has two high neighbors in \(H\),
  **every interior site \(u\) is covered**. For \(u\ne w\),
  fact 1 applies to \(w\) in \(X\). For \(u=w\), the new high
  vertex \(w\) meets two old ones, contradicting fact 2. In fact,
  for each such \(w\ne u\) a covering path can be chosen avoiding
  \(w\). Apply the comparison directly to \(X-w\). Every forced
  dyadic must use \(qu\) since \(H-w\) was dyadic-free.
* An interior site \(u\) with a common neighbor \(w\) with a
  distinct high vertex is covered, with a witness avoiding
  \(w\). Indeed high vertices are independent in \(H\), and
  \(q\) has only cubic neighbors, so \(w\) is cubic and the
  comparison \(X-w\) applies.
* An uncovered interior site adjacent to a high vertex forces
  the exceptional profile of a **single** high vertex of degree
  four in \(H\), with \(u\) cubic. This is fact 2 at the new
  high site \(u\).

There is a further pair restriction. Let \(u,v\) be distinct
uncovered interior sites. If either terminal is adjacent to a high
vertex of \(H\), or to one of \(u,v\), then \(B\) has a path
of length \(D-2\) from \(u\) to \(v\). Add both \(qu,qv\).
The indicated terminal now has two high neighbors, one being
\(q\). Delete that terminal. The resulting smaller graph has at
most one defect. A dyadic is forced, and must use both new edges
since either individual addition is safe. Deleting the two new
edges leaves the asserted path and also avoids the indicated
terminal.

## Scope

The first result forces near-power lengths from both terminals
to each common nonneighbor. The other offset may come from
either terminal and the exponent may change. None of these claims
supplies the two disjoint, equal-length routes in the first
section. That remains a possible route to the full target.
