# Spanning trees and the order of the hub contacts

Use a sequence of graphs \(G\) of order \(n\to\infty\)
under the [two local tests](short_forests.md), with
\(o(n)\) bivalents, as in [the path packing theorem](no_lines.md).
They are finite, simple, 2-connected and dyadic-free.
All tree and graph paths are simple. Choose any rooted
spanning tree \(T\) and orient each edge towards the root.
Include a vertex among its own ancestors and descendants.

## Tight heights in every spanning tree

In any subforest with \(o(n)\) leaves there are only
\(o(n)\) vertices, counting isolated vertices as leaves.
Indeed the vertices of degree at least three number at
most the leaves by the tree degree sum. Their total
degree is at most three times the leaf count. Thus after
deleting the leaves and these vertices we have \(o(n)\)
disjoint paths. Their total order is sublinear by
[no linear packing](no_lines.md), taking any fixed
error fraction, using the corresponding fixed length
cutoff and counting shorter paths separately.

Consequently both assertions below hold **uniformly**
over choices of rooted spanning trees, even of rooted
forests on arbitrary subsets.

* The union of all ancestor paths of any \(o(n)\) specified
  sites has order \(o(n)\). Its leaves can only be specified
  sites or roots of trees meeting those sites.
* For every \(t_n\to\infty\), just \(o(n)\) sites have
  downward height at least \(t_n\). The downward height
  is the maximum distance in the tree from the site to
  a descendant. The retained sites above this threshold
  are ancestor-closed. Their terminal sites, with no
  retained children, have disjoint descendant trees with
  at least \(t_n+1\) sites each. This bounds their number,
  and adding the roots of the retained trees still gives
  only \(o(n)\) leaves. Apply the forest assertion.

In particular the downward height at a uniform vertex
is tight. For every fixed error fraction some fixed
height bound suffices eventually by diagonalization.

## A normal tree in every residual component

Choose \(T\) by ordinary depth-first search in \(G\).
It is **normal**, meaning that the ends of every edge
of \(G\) are comparable by ancestry. Indeed before closing
the search below a site, all its neighbors not already
visited have to be explored within that site’s descendant
tree. The following statements hold for every normal
spanning tree, irrespective of how it is chosen.

Take the enlarged hub set of the
[marked uniform limit](unique_block.md), including the
root of \(T\). Enlarge it once more to its ancestor
closure \(Y\). This still costs \(o(n)\) sites. This last
enlargement leaves all fixed-radius limiting probabilities
unchanged, since the retained original degrees are uniformly
integrable before the enlargement. Indeed the neighbors
of any sublinear set in that residual graph are sublinear
in number by uniform integrability, and we can iterate
for each fixed radius. This also controls the sites
at which a flag might change.

Each component of \(G-Y\) consists of **all** descendants
of a single vertex whose parent belongs to \(Y\).
These descendant trees are connected and no edge can
join two different ones by normality. Moreover all
exits of one such component go to sites of a **single
ancestor path** in \(Y\), from its lost parent to the
root of \(T\). This path is physical. No restriction
on distances between contacts along it is needed.

Keep the oriented surviving tree edges in a subsequential
marked uniform-root limit. Almost surely the component
carries a spanning tree \(T_\infty\) in which

1. every vertex has exactly one parent and finitely many
   descendants,
2. all parent rays eventually coincide, so the tree
   is one-ended,
3. every edge of the limiting graph has comparable ends
   in the tree.

In fact only the top of each finite component lacks a
parent. There are \(o(n)\) such sites by the
[component count](short_forests.md#physical-counting).
A directed descending path of length \(t\) at the root
is a finite test whose probability tends to zero with
\(t\) by tightness of the downward heights. This gives
bounded height almost surely, hence finitely many
descendants by local finiteness. There is no cycle in
the surviving tree edges. All these properties hold at
every site by mass transport.

To check comparability, record also the upward orientation
of each nontree edge. An edge leaving an ancestor for
a descendant in the reverse of that orientation always
has a descending tree path between the two ends, in
the finite residual graph. At an ancestor of height
less than \(t\), this fact for all its incident edges
to descendants is tested in a fixed ball by following
the designated tree edges. The height test itself just
checks absence of descending paths of length \(t\).
Take the union over \(t\). Thus almost surely every edge
has comparable ends, also in this limit. Connectivity
of the ambient component gives connectivity of the
tree and coalescence of any two upward rays by applying
comparability along a finite path. This proves all
three assertions. The decoration is jointly unimodular
since it is taken in the same local limit.

## Exits before and after restoring an apex

In the limiting component each finite descendant set
\(D_x\) of a vertex \(x\) has all its exterior neighbors
on the strict ancestor ray of \(x\). Indeed an outside
neighbor of a descendant must itself be an ancestor,
and cannot lie below \(x\). The list of exterior neighbors
is finite for each \(x\), although there is no uniform
bound here on how far up the ray it can reach.
Restoring all flags to the common apex \(z\) adds only
that single possible neighbor to this list. The restored
graph is simple and dyadic-free by the
[hub packing tests](apex_limit.md#marks-and-path-packing).

By [the exclusion of double chains](no_chains.md)
the residual component has a one-ended infinite block
\(B\) with at most finite groups attached at single
sites. Restriction of the tree to \(B\) is still a normal
spanning tree of the stated kind. A simple path with
both ends in \(B\) cannot leave it through a finite
group, nor can an upward ray from \(B\). Every nonempty
descendant set in this restricted tree has at least
two distinct exterior neighbors on its ancestor ray,
by 2-connectivity of \(B\). All finite groups at its
sites lie inside the corresponding full descendant
set, since their upward rays must enter at their bases.

There is also a simultaneous way to remember the
physical ordering of the removed hubs. In each finite
component order the lost incidences by the position
of their deleted ends along its single ancestor path.
Allow equality when the ends coincide. For each pair
record the path distance between these ends, truncated
at every fixed positive integer. This is finite data
on bounded balls of bounded retained original degrees,
for each fixed truncation. Pass diagonally as for the
tree decoration. Thus one can retain a total preorder
of all flagged incidences of a limiting component,
with gaps taking values in the nonnegative integers
or infinity. All finite order comparisons and addition
of gaps in monotone triples persist, since they hold
at every truncation with sums capped there. The flags
really are single incidences almost surely by the
power-two packing. In this sense a lost neighbor lies
beyond every fixed segment of the upward ray. Indeed
the distance up the tree to a deleted ancestor tends
to infinity locally since the limiting parent path
continues forever in the surviving tree.

For example let two distinct flagged sites have a
simple path of length \(l\) between them in the component.
If their recorded gap is finite, say \(a\ge0\), neither
\(l+2\) nor \(l+2+a\) can be dyadic. The first assertion
uses the common apex. For the second, transfer the
finite path and gap data and use the corresponding
physical ancestor interval in \(Y\), trivial when the
two deleted ends coincide. Its interior is disjoint
from the residual graph. More generally one may close
disjoint residual paths using multiple disjoint
intervals of finite length on this common ancestor
path whenever their endpoint pairing forms one
cycle. These restrictions do not control contacts
separated by an infinite limiting gap.

## Power witnesses after restoring the apex

Work in the residual limit with the common apex restored.
Take a finite nonempty descendant set \(D\), counting
all exits from it including the flags to \(z\). The same
argument works for any finite nonempty vertex set
excluding \(z\). A power includes one and two. Form a
graph on the individual exit **incidences**, joining two
when there is a path of power length between their
distinct outside ends that uses those two edges, with
all internal sites in \(D\).

If there are at least four exits, **no one incidence
meets all pairs**. Forbid any one incidence. Retain the
induced graph on \(D\) and replace all other exits by
edges to one fresh apex. Two exits at the same internal
site already give a path of length two since the original
restored graph is simple. Otherwise the comparison is
simple, the new apex has degree at least three and at
most the site losing the forbidden incidence can be
bivalent. This is a valid bounded comparison since deleting
the apex leaves a physical subgraph. A forced dyadic must
use the apex. Upon opening it, the two true ends are
different, since otherwise the restored graph already
had that cycle. This proves the assertion. Thus there
are either two incidence-disjoint pairs or a triangle of
pairs. Indeed in a graph with all edges pairwise meeting
and no common site, two intersecting edges force an edge
between their other ends. This does not assert disjoint
interiors of the witnessing paths.

More generally partition the exits into two classes of
sizes at least two, one of size at least three. If no pair
lies within a class, there are two internally disjoint
passages across the classes of total length a dyadic.
Here the ends on each side are treated as one formal
site for the disjointness assertion. Replace each class
by its own fresh apex. A repeated edge would give a pair
within that class. The two-site comparison applies, since
deleting the two new vertices recovers a physical subgraph,
and at most one apex is bivalent. The dyadic has to use
both apices, giving the two passages. They need not close
to one cycle at the actual outside sites.

### Two ordinary exits

No pair in the incidence graph can have both ends at
flags. In particular suppose \(D\) has at least two
flags and exactly two ordinary exits, to distinct ancestors.
Then from **each** of these ancestors there is a power
arm to \(z\) with its entire nonempty interior in \(D\).
Indeed forbid the other ordinary exit. The two arms can
intersect each other.

Consider a finite ancestor path with \(s\) sites. Take
\(k\) pairwise disjoint such descendant sets, off the path
and having both ordinary exits on it. If each selected
arm has length at most \(K\) for a power \(K\), then
\[
                             3k\le s+4K.
\]
Use all \(2k\) entries, one at each end of each set.
Two entries at the same position from distinct sets cannot
have equal costs, since these are powers at least two and
the two arms would give a dyadic cycle. For two distinct
positions from different sets the arms and intervening
path close a simple cycle. The only possible conflicts
are the pairs belonging to a single set. Apply the
[matched two-image count](power_extras.md#tail-recursion)
at threshold \(2K\). Each entry gives two images, and
at most one image per matched pair can be lost. This
proves the bound, without any limit on the number of
exits from other descendant sets at a given ancestor.
