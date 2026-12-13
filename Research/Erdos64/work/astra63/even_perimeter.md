# Exact dyadic closure of long even perimeters

All graphs are finite simple undirected unless taking a limit.
Lengths count original edges of simple paths and cycles. A
dyadic means \(2^k,\ k\ge2\). A chord on a path joins two
nonconsecutive path vertices. For a cycle, consecutive includes
the closing edge.

**Theorem.** There exist absolute \(c>0\) and \(n_0\) such
that if a simple **even** cycle on \(n\ge n_0\) vertices
has chords incident to at least \((1-c)n\) of its vertices,
then the cycle and its chords contain a simple dyadic cycle.
The chords need not form a matching. In particular this
applies to every sufficiently large Hamiltonian graph of
even order with minimum degree at least three, irrespective
of connectivity beyond that implied by the Hamilton cycle.
The proof gives no effective threshold.

Here is the open-path version. Suppose \(P\) has length
\(m\to\infty\), all but \(o(m)\) vertices have at least
one chord, and \(P\) with its chords is dyadic-free.
Then the following hold.

1. Almost all chords have tight spans. More precisely, for
   every \(s_m\to\infty\) the number of chords of span at
   least \(s_m\) is \(o(m)\). Span is the number of path
   edges between endpoints.
2. There is an absolute \(\gamma>0\) such that for every
   fixed \(\epsilon>0\), all sufficiently large members
   realize between the two original ends **every** length
   congruent to \(m\) modulo two in
   \[
                 [(1/2-\gamma)m,(1-\epsilon)m].
   \]
   The same works preserving a prescribed \(o(m)\) sites
   or edges of the path.

There is no transversal hypothesis, bounded degree, finite
comparison or assumption about a least obstruction in either
statement. The proofs use the earlier written expander and
stationary limit arguments. In particular they are not
purely estimates for chord diagrams.

## Why chords cannot escape

Form \(G\) from the path and its chords. Take the
[uniform-root limit off the high vertices](apex_limit.md#choosing-the-thresholds),
using a slowly growing cutoff. Along subsequences we can
assume convergence of the degree frequencies. The
hereditary edge bound applies by dyadic exclusion. Mark
adjacency to any deleted site and keep the path orientation
as extra labels. By the
[hub packing test](apex_limit.md#marks-and-path-packing)
the limit is dyadic-free even with all marks linked to
one fresh apex. It has minimum degree three counting one
edge at each mark. Indeed the original path ends and
chordless exceptions are invisible by uniform integrability
off the deletion. The same holds for path neighbors along
the path of deleted sites. Thus every site in the limit
component is on an oriented line, a double ray of path edges.

In particular no nonempty finite vertex set can have just
one or zero exterior neighbors. The
[marked component argument](one_hub.md#marked-components)
therefore excludes marks. Only its first finite test is used
in that argument. This implies also that the deleted sites
in the approximants have total degree \(o(m)\). Indeed the
number of residual sites touching them is \(o(m)\) by local
convergence, and the subgraph on these and the deleted set
has only \(o(m)\) edges by the hereditary bound.

Apply the [unmarked splitting argument](integrable_ends.md)
to the residual sequence. Here only \(o(m)\) residual
vertices have degree below three, since the contact set
is sublinear. We detail a modification since the input
need not be 2-connected. Add to the initially damaged
set all ends of surviving path segments (including isolated
sites) after deleting the high vertices. Also add ends of
subsequent edge cuts as in the splitting argument. At a
nonprivate corner of a large block in any final part,
the nonempty side off the block at that corner must
contain damage away from the corner. Otherwise all sites
on that side have both path incidences in the part and
neither path end occurs there. The original path would
have to leave the side twice at the same corner.
This
is impossible for a simple path. This gives exactly the
contact count in that argument. Thus the limit has at
most two ends and admits jointly unimodular edge deletions
of arbitrarily small intensity leaving finite components,
by taking the diagonal limit with cut indicators as in
[the packing proof](no_lines.md#passage-to-a-stationary-system-of-lines).

The [block argument](unique_block.md#proof) on this event
uses only the end bound and absence of finite sides
behind one site. A double chain of finite blocks has only
one line since its successive cut vertices separate its
ends. Otherwise the component is 2-connected. At one end
the [invariant system exclusion](diffuse_unbounded.md)
is a contradiction, and at two ends the
[spanning argument](single_line.md) leaves just one line.
Consequently almost surely **one double ray of path edges
spans the whole component**.

In particular all neighbors of a typical root are within
some finite path distance, allowing a random bound.
For a fixed distance this is a local test. Passing back to
the finite path and then letting the bound grow, the sites
incident with chords of diverging span have vanishing
fraction. Uniform integrability and the deleted degree
estimate give assertion 1 in edge count. The argument
works on a further subsequence of every proposed contrary
sequence.

## Bounded adjustments on the line

In **any** graph with a spanning double ray in which every
site has a chord, finite replacements of intervals by
paths on those intervals with the same ends give positive
savings with gcd dividing two. This elementary step is
useful because a collar outside the line is unavailable
when the entire graph is on it.

Index the ray by the integers. Suppose all the savings
are divisible by \(g>2\). A single chord of span \(s\)
saves \(s-1\), so \(s\equiv1\bmod g\). For interlacing
chords \(ac,bd\), with \(a<b<c<d\), use the first chord,
the path from \(c\) back to \(b\), and the second chord.
This saves \((b-a)+(d-c)-2\), possibly zero. Subtracting
from the sum of the two individual savings gives
\(g\mid2(c-b)\).

Take a shortest chord from 0 to \(s\), necessarily
\(s\ge4\). From 1, a chord must extend beyond \(s\),
since any extending to the left past 0 would interlace
with overlap one. From 2, a chord cannot extend beyond
\(s\), since the overlap \(s-2\equiv-1\bmod g\)
would again imply \(g\mid2\). Thus it extends to the
left of 0. But the chords from 1 and 2 then interlace
with each other with overlap one. This contradiction
proves the claim.

A finite collection of such savings has gcd one or two.
Thus for a subsequential limit above, one fixed finite
pattern has positive root probability giving a finite
list \(a_1,\ldots,a_k>0\) of available savings with
that property. Enclose the patterns in one finite
interval, using its whole length as the common reference,
and allow the unchanged choice. The claim applies since
minimum degree three holds and the line spans the graph.
Use countability to fix the interval length and the
pattern with positive probability. These bounded
intervals transfer to linearly many pairwise disjoint
intervals on the path, by greedy selection in path order.
Discard the intervals meeting any prescribed item,
still leaving a linear number. We may also assume a
gap of at least one edge between intervals.

## Bulk shortening

We use the [two-pole distance bound](diameter_surplus.md).
For an interval of \(k\ge2\) vertices of the original
path retain only its internal edges and chords. Write
\(u\) for the number of its **interior** vertices
that lack an internal chord. The distance \(d\)
between its ends satisfies, for some absolute
\(\theta>0,C<\infty\),
\[
                        d\le (1/2-\theta)k+C(u+1).             \tag{1}
\]

The blocks, bridges included, are a chain. Every
articulation separates the prefix and suffix of the path
there, with no other components. The spine between
successive articulations (including the original ends
as boundaries) spans its block. Write \(k_i,d_i,u_i\)
for the corresponding parameters in each nonbridge block
and let \(E_i=k_i-2d_i\). By 2-connectivity \(E_i\ge0\).
An interior site of a block has no outside incidence in
the interval, so \(\sum u_i\le u\). The distance bound
just cited gives \(E_i\ge3\) if \(u_i=0\).

For completeness the [width count](../shore_push/ChordMatchingPathShortening.md#the-layer-bound-with-defects)
works with arbitrary degrees here. In the layers by
distance from the first block port, the \(d_i-1\)
interior layers have size at least two by two internally
disjoint port paths. At most \(E_i\) layers through
distance \(d_i\) have size greater than two. Consecutive
interior layers of size two have a matching across them,
by those same two paths. In a run of such layers discard
each end layer adjacent to a wider layer. In the rest
each layer containing no exception has an internal edge.
Otherwise all six or more incidences leave the layer.
By square exclusion each interface carries at most
three edges, so both would carry three. A site of each
neighbor layer then sees both current sites, a square.
Consecutive layers with internal edges would themselves
give a square with the matching. There are at most
\(E_i+1\) runs, with at most \(2E_i\) discarded ends.
Thus
\[
 d_i-1\le 4E_i+2u_i+1,\qquad k_i\le9E_i+4u_i+4 .
\]
Together the estimates imply
\(E_i-2\ge k_i/40-3u_i\): for \(u_i=0\) use
\(9E_i+4\le40(E_i-2)\) at \(E_i\ge3\), and
for positive \(u_i\) use \(E_i\ge0\).

Each bridge contributes one to \(2d-(k-1)\), each
nonbridge block contributes \(1-E_i\). There are at most
one plus the number of nonbridge blocks plus \(u\)
bridges, since two successive bridges meet at an
exception. Consequently
\[
  2d-(k-1)\le 1+4u-\sum_i k_i/40,\qquad
  k-1\le \sum_i k_i+1+u.
\]
This proves (1), for instance with \(\theta=1/80\).

## Exact realization

Work on a subsequence with the bounded adjustments above.
Reserve a single contiguous segment of at most \(\theta m/10\)
edges containing at least \(\lambda m\) disjoint copies
of the chosen pattern, for some fixed \(\lambda>0\). This
is possible by partitioning into a bounded number of segments,
losing only boundedly many copies at cuts. Use only the chosen
copies in that segment. All prescribed items in this statement
are vertices or edges **of the path**. Preserve them there
by the disjointness already arranged.

Partition the remaining path edges into \(o(m)\) intervals
of length \(o(m)\) each, cutting at every prescribed vertex
and both ends of every prescribed edge. For example start
with intervals of length at most \(\lceil\sqrt m\rceil\)
and refine. For these intervals the sum of \(u\) in (1)
is \(o(m)\). Indeed choose a diverging span threshold
so slow that the number of cuts times the threshold is
\(o(m)\). Interior vertices losing their last chord are
within that threshold of a cut or incident to a longer
chord. Use assertion 1. The original exceptions also cost
only \(o(m)\). Choosing a shortest passage separately
in each interval now saves in total at least
\((1/2+\theta/2)m\) for all large \(m\), by summing
(1) and using the length bound on the reserve. These
choices are compatible since intervals share at most
their consecutive endpoints, and prescribed edges form
one-edge intervals.

Pair odd savings arbitrarily, discarding at most one.
The resulting nonnegative even increments are \(o(m)\)
each. Put \(\gamma=\theta/4\), and prescribe any even
saving \(S\) between \(\epsilon m\) and
\((1/2+\gamma)m\). Fix \(0<\mu<\min(\epsilon/2,\lambda/4)\).
Take a prefix of the increments just short of \(S-\mu m\).
The remainder to \(S\) is even, between \(\mu m\) and
\(\mu m+o(m)\). It is a sum of the bounded \(a_j\)'s:
after dividing by their gcd all sufficiently large
integers are obtainable, since the nonnegative sums
give every residue modulo the first generator and then
all larger members of that residue. The number of terms
is at most the remainder, hence below \(\lambda m\).
Use a separate reserved copy per term, leaving all other
intervals unchanged. This is a simple physical path
achieving the exact saving. If the asserted open-path
conclusion failed infinitely often we could have started
with a failing sequence, which proves it uniformly.

## Closing

If the even-perimeter theorem fails, take a dyadic-free
sequence with \(n\to\infty\) and \(o(n)\) chordless sites.
Delete one perimeter edge, obtaining a path with
\(m=n-1\). For fixed \(0<\epsilon<\gamma/2\), take
the largest power of two \(D\le (1-\epsilon)n\).
Then \(D-1\) is odd, has the parity of \(m\) and lies
between \((1/2-\gamma)m\) and \((1-\epsilon)m\) for
large \(n\). Use the open-path conclusion and restore
the deleted edge to obtain a simple cycle of length \(D\).
This contradiction gives the constants claimed.
