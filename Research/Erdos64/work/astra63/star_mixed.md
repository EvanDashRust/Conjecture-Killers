# Cycle condition with arbitrarily many single links

**Written result, 2026-12-11.** Let \(G\) be finite and simple,
with any family of vertex-disjoint claws. Let \(R\) be a simple
graph on some of these claws with all degrees two or three. For
each edge choose either one or two physical links between the two
claws' leaf sets. Ignore all other links. For a cycle \(C\) in
\(R\) let \(s(C)\) count its single-link edges and \(t(C)\) its
vertices of degree two in \(R\). Write
\[
                   f(C)=|C|-6s(C)-4t(C).
\]

**Theorem.** If \(R\) is nonempty and \(f(C)\ge11\) for every
simple cycle in \(R\), then \(G\) contains a physical simple cycle
of length a power of two at least four.

There is no upper bound on either exception count. For instance,
it suffices that girth is at least 22 and every cycle has at most
one single link per twelve edges and no bivalent site. For few or
no single links, the [single-edge](star_single.md) and
[all-doubled](star_sparse.md) versions give additional cases at
smaller girth. These are conditions on a physical representation.
An arbitrary minimum-degree-three graph is not known to supply one.

## Interpolation on a cycle

Suppose \(G\) is dyadic-free. In particular it is square-free and
octagon-free. By the [two matching observations](star_lifts.md#the-available-physical-links),
any two links selected on an edge have disjoint ends, and two
doubled edges at one vertex use distinct leaf pairs meeting in
exactly one leaf. All three doubled edges at a cubic vertex use
the three different pairs.

On a simple \(n\)-cycle choose one link for each edge. A vertex
agrees if the selected incident links use the same leaf, and
disagrees otherwise. With \(m\) disagreements this gives a
simple physical cycle of length \(n+2m\), using two edges through
the center precisely at disagreements. This lift uses at most one
passage per claw and the claws are vertex-disjoint.

Fix an even cycle with \(s\) singles and minimum achievable
disagreement count \(m_0\). Every integer
\[
                         m_0+2\le m\le n-s
\]
is achievable. For \(s=0\) this follows from
[exact interpolation](star_lifts.md#exact-interpolation).
For \(s>0\), cut the cyclic edge order at the single links.
Each nonempty run of doubled edges has binary link choices with
fixed contacts at both ends. Different runs act on disjoint vertex
sets. Sites between two singles contribute fixed counts.

Here are the precise properties of a run on \(r\) vertices,
including both ends, hence with \(r-1\) variable edges. Each
internal vertex has one preferred choice on each incident variable
edge and agrees just when both are used. A run end has one
preferred choice, or is permanently in disagreement if its fixed
leaf does not meet its variable edge. The
[path interpolation proof](star_single.md#interpolation-with-one-fixed-link)
uses only these local data. It applies even if the two fixed
contacts come from different edges. Explicitly:

* If some end is permanently in disagreement, all counts from
  the minimum through \(r\) occur.
* If all preferences exist and there is a conflicting variable
  edge, the minimum is positive, and all counts from the minimum
  through \(r-1\) occur. The count \(r\) may also occur.
* Otherwise the counts are \(0,2,\ldots,r\), with every integer
  from 2 through \(r\) included.

Thus the maximum is always at least \(r-1\). Each run on at least
three vertices either contributes an interval of positive width
or has the third form. To check the interval width in the first
case, a chosen internal vertex can be made to agree. In the
second case at most \(\lfloor r/2\rfloor\) disagreements suffice,
by satisfying alternate vertices. This is strictly less than
\(r-1\) for \(r\ge3\).

There is a run with at least two doubled edges, since
\(n\ge6s+11\). If it supplies an interval of positive width,
start with this interval. Otherwise start with its interval
from 2 through \(r\), losing only the first two counts. Add
the other sets in any order. Each has consecutive gaps at most
two, so its translates of an integer interval of positive width
leave no missing integer. The resulting maximum is at least the
sum of the numbers of doubled edges, \(n-s\). This proves the
asserted interpolation.

Let \(P\) be the greatest power of two at most \(3n-2s\).
Then
\[
          (n-2s)/4 < (P-n)/2 \le n-s.
\]
The middle quantity is an integer and would lift \(P\) if
attainable. Consequently, for **every** physical assignment on
this even cycle with \(m\) disagreements,
\[
                        n-2s < 4(m+1).                 \tag{1}
\]

## Traversal and charges

Use the [odd-return construction with low runs](star_sparse.md#traversal-allowing-a-missed-agreement)
in one component. The following rules describe the changes needed
for singles.

Start at any vertex and follow an edge by a chosen physical link.
At a new bivalent site leave by the other edge, paying at most
one disagreement at that site. At a new cubic site, if an unused
outgoing choice can agree with the arrival, take it. If neither
of the other two edges can agree, at least one is a single.
Indeed two doubled edges use all three leaves. Take such a single
and charge the disagreement **to that outgoing edge**. Each
ordinary interior site therefore agrees or is charged once to
its low degree or to an actual single used on departure.

As before, stop a segment at its first repeat. For a repeat in
its own new portion let \(C_i\) be the simple cycle thereby formed.
The closing joint costs at most one besides these charges, so a
physical assignment has \(m\le1+s(C_i)+t(C_i)\). If the cycle were
even, (1) would give \(f(C_i)<8\). Hence \(C_i\) is odd.

On this odd cycle let \(a_i\) be its entry and let \(v_i\) be the
last cubic site before returning to \(a_i\), skipping a trailing
run of \(d_i\) bivalent vertices. The hypothesis on \(f\) ensures
there are cubic sites distinct from \(a_i\) and that the other arc
from \(a_i\) to \(v_i\) is longer than the skipped route of
\(d_i+1\) edges. Depart at \(v_i\) by its third edge.
If that edge and the edge at \(v_i\) of the skipped route are
both doubled, choose the departure to agree with the latter when
it is later used as a shortcut. This is possible by the unique
intersection property. Otherwise choose any departure. If a
shortcut later fails to agree at \(v_i\), charge it to the
single departure edge or to the single incident shortcut edge,
whichever is present.

The combinatorial construction is unchanged: each skipped run
has no other incidence, all exits have their three neighbors
accounted for by the first step beyond them, and a finite walk
must eventually reach a previously completed segment. The
[final return argument](star_sparse.md#the-final-return) gives
a simple cycle with \(k\ge1\) independent choices. Take each
of the \(k-1\) complete choices long, and use the first partial
choice to make the resulting cycle \(Z\) even. Its physical
assignment has
\[
                     m\le k+1+s(Z)+t(Z).
\]
In detail, the original links are kept on the retained parts,
including the possible backwards part of the first segment.
Each segment has at most one ordinary joint at its exit or
at its shortcut entry. A skipped low run used in reverse pays
only at its own internal bivalent sites. Any additional cost
at the shortcut exit is charged to the actual single just
specified. Such an edge is never charged again: the next
ordinary site charges only its outgoing edge, and the internal
sites of a shortcut charge their own low degrees. Reversal
of a retained portion preserves its earlier charges to distinct
edges within that portion. The final joint contributes one.
By (1),
\[
                             f(Z)<4(k+2).
\]

## Surplus of the long choices

Start instead with the same first partial choice and every
complete choice short. This gives a simple cycle of surplus at
least 11. Changing complete choice \(i\) to its long arc gains
\(|C_i|-2d_i-2\) edges. The number of singles increases by at
most \(s(C_i)\). The number of low sites increases by at most
\(t(C_i)-2d_i\) since the \(d_i\) skipped sites are removed.
The surplus therefore increases by at least
\[
                       f(C_i)+6d_i-2\ge9 .
\]
Thus \(f(Z)\ge11+9(k-1)=9k+2\). For \(k\ge2\) this is at least
\(4(k+2)\). For \(k=1\) the evenness of \(f(Z)\) gives at least
12. In both cases this contradicts (1) and proves the result.

## Uniform dyadic subdivisions

All four claw results also apply when the physical arms and links
are represented by paths of one common length \(2^j\), \(j\ge0\).
Their interiors must be mutually vertex-disjoint and avoid every
vertex of the represented graph. Apply the result to the simple
graph with one edge for each such path, including any preliminary
square or octagon case in that graph. A simple dyadic cycle there
expands to a physical simple cycle: the distinct paths meet only
at the prescribed cycle vertices. Its edge count is multiplied by
\(2^j\), hence is still dyadic. In particular, this application
does not require actual six-cycles in a high-girth host.
