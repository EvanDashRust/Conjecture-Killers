# Removing the degree bound for pentagon sites

Use the [pentagon quotient](pentagon_girth.md). The finite
physical graph consists of disjoint singletons, triangles
and pentagons, with at most one edge between each pair of
sites. Sockets can repeat at a site. Put \(u\) equal to
the number of sites and \(b\) equal to the number of
**physical vertices** of degree less than three.

**Theorem.** There are absolute \(T,C\) such that if the
quotient has girth at least \(T\) and the physical graph
is dyadic-cycle-free then \(u\le Cb\). There is no degree or
order bound. The girth condition is on the whole quotient.
In particular in a graph of minimum physical degree three
with this partition and no dyadic cycle, deleting links
to raise quotient girth to \(T\) requires at least
\(u/(2C)\) deletions. A maximal edge-disjoint packing of
shorter quotient cycles has at least \(u/(2CT)\) members.
Use only deletion of joining edges here.

This recovers the corresponding special case of the
[bounded-region packing alternative](../shore_push/ContractedPhysicalRegions.md)
without upper degree bounds or a hypothesis on the existence
of small obstructions. The proof uses
[Liu and Montgomery, Theorem 1.1](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf)
and a nonbacktracking walk supported on pentagon turns which
are diagonal or have coincident sockets.

## Short quotient paths between hubs

Put \(K=2^{42}\). A quotient path of length from two to
\(K\) has a physical length set between its two prescribed
endpoint sockets, including all turns at internal sites but
no turns at the ends. Its lengths are at most \(5K\).
Call a path admissible if its set contains at least one
of the following.

1. A power of two, allowing two.
2. A pair \(a,a+1\).
3. A pair \(a,a+3\) with \(3\nmid a\).

Suppose quotient girth exceeds \(2K\). Given any set of
\(y\) quotient sites called hubs, consider a family of
admissible paths with distinct hub ends, disjoint interiors
avoiding the hubs, and endpoints allowed to repeat across
paths. If the physical graph has no dyadic cycle, the family
has at most \(My\) members for some absolute \(M\ge1\).

Indeed the graph on the hubs with an edge per path is simple.
Two parallel paths would violate quotient girth. Independently
choose a uniformly random vertex of each hub site. Keep only
paths whose two endpoint sockets are the chosen vertices.
Some choice keeps at least \(1/25\) of the paths. Classify
these paths by a chosen witness of admissibility, with at
most \(15K\) classes. Within a class any simple cycle of \(m\)
edges in the graph on hubs realizes every member of the
\(m\)-fold sum of the witness set as a physical simple cycle
length. Each hub is visited once and its two sockets coincide.
All internal sites of the \(m\) paths are mutually disjoint.

For completeness each class has bounded average degree.
By the cited theorem, sufficiently large average degree \(d\)
gives every even cycle length in
\([(\log \ell)^8,\ell]\) for some
\(\ell\ge d/(10(\log d)^{12})\). With a constant dyadic
witness take \(m\) a power of two in this interval. For
a pair \(a,a+g\), \(g=1\) or \(3\), take a dyadic \(D\)
in \([a\ell/4,a\ell/2]\). Choose an even integer \(m\) with
\[
          D/(a+g)\le m\le D/a,\qquad am\equiv D\pmod g .
\]
This is possible for large \(\ell\), since the interval
length grows linearly in \(\ell\) and the simultaneous
congruences have step at most six by the condition on \(a\).
The interval lies inside the one from the theorem for large
\(\ell\). The \(m\)-fold sum then contains \(D\). This proves
the claimed bound by finiteness of the witness types.

In particular we do not need to charge paths having only
the options \(3,6\). They can arise at adjacent pentagon
sockets and are the reason for restricting the walk.

## Removing the hubs

Take \(p=\lceil 2^{100}M\rceil\), \(C=2^{2p}\), and take
\(T\) a power of two at least \(\max(2^{104},4096(p+1))\).
Suppose \(u>Cb\). Retain an inclusion-minimal set of
joining edges preserving physical degree at least three at
the required vertices, keeping all internal cycle edges.
There are at most \(5u\) joining edges since each can be
charged to a required endpoint with no slack. The total
external requirement per site is at most five.

Choose \(D\) among \(2^2,\ldots,2^{p+1}\) so that the sites
\(Y\) of quotient degree above \(D\) satisfy
\(D|Y|\le20u/p\), by summing the thresholds below each
degree. Let \(F\) be the remaining quotient. Call edges
to \(Y\) lost. Take a maximal family of admissible paths
as above with hubs \(Y\). Put into \(B\) all their interior
sites and all sites of \(F\) containing a deficient physical
vertex of the original graph. Then
\[
           |B|\le KM|Y|+b,\qquad D|B|<2^{-53}u .
\]
Any further admissible path through \(F-B\) between hubs
is impossible by maximality. When attaching one lost edge
at each end of a positive-length path in \(F-B\) of length
at most \(K-2\), the two resulting hubs must be distinct
by quotient girth. From one site two lost edges likewise
have distinct ends by simplicity.

A singleton or triangle off \(B\) has at most one lost
edge. Two give a two-link path of physical length two or
a pair of lengths differing by one. At a pentagon the
same is true for two lost edges at the same socket or
at diagonal sockets. Hence at most two edges are lost,
and if two, their sockets are adjacent. Before removing
\(Y\) every socket of a triangle or pentagon off \(B\)
was occupied, by the physical degree requirement.

Mark precisely the sites off \(B\) with positive current
potential \(\phi\) as in [the bounded case](pentagon_girth.md).
Each such site has \(\phi=1\) and a lost edge. Singletons
and triangles have degree at least two and are marked
at degree two. A pentagon has at least three live sockets
and is marked when it has just three. A marked pentagon
cannot be within positive path distance at most \(K-2\)
of **any** other mark in \(F-B\). In fact whatever the
first live socket of the path, some lost socket is diagonal
to it, since the lost sockets are adjacent. Extending the
path by that lost edge and any lost edge at the other mark
gives an admissible path by the unit difference.

## A reversible restriction on pentagonal turns

Take a walk on \(F\) with the uniform directed-edge law.
At ordinary sites use uniform nonbacktracking transitions,
reversing at degree one. Do this also at pentagons in \(B\)
and at marked pentagons. At each remaining pentagon arrange
the following symmetric transition matrix on its incident
edges, with diagonal zero.

On five live sockets put weight \(1/2\) on each edge of
their diagonal five-cycle. On four live sockets the available
diagonals form a four-vertex path. Put weight one on each
edge of its perfect matching. Write \(w_{ab}\) for this
symmetric array, zero elsewhere, and \(d_a\) for the number
of incident edges using socket \(a\). From an incoming edge
at \(a\), use the following probabilities per outgoing edge.

* Each other edge at \(a\) receives \(1/d_a\).
* Each edge at \(b\ne a\) receives \(w_{ab}/(d_a d_b)\).

The row sum is \((d_a-1)/d_a+1/d_a=1\). Symmetry gives
column sums one, hence stationarity of the uniform directed
edge law and reversal symmetry of vertex windows. The only
turns of positive probability at these pentagons have the
same socket or use a diagonal. Every transition probability
is at most \(1/2\) except for a deterministic turn between
two matched sockets of multiplicity one in the four-socket
case.

## Forced transitions

Set \(H=2^{41}-1\). Condition on the event \(E\) that
the window \([-H,H]\) avoids \(B\) and time zero is marked.
Assume this has positive probability. There are edges since
almost all sites lie off \(B\) and have degree at least two.
All nonbacktracking segments used below have length below
the girth and are simple. Use twenty radii
\[
                     r=2^i-1,\qquad i=3,5,\ldots,41 .
\]

At each such radius both positions \(-r,r\) cannot be marked.
Otherwise extend their segment by two lost edges. The
endpoints cannot be marked pentagons, and neither can any
interior site, by the isolation of those marks. Every turn
along the resulting path is therefore trivial or gives a
unit difference, since no adjacent pentagon turn occurs.
Its quotient length \(2r+2=2^{i+1}\le K\) is dyadic. Thus
the path is admissible whether all turns are trivial or at
least one is nontrivial. This is impossible. By reversal
symmetry the expected number of unmarked positions among
the twenty negative times is at least ten.

Include the incoming edge at the first time. At each
\(-r\) the prefix determines the next edge under \(E\).
Otherwise two continuations leaving by different edges
give a nonbacktracking segment between two marks through
the divergence. The marks are distinct since the length
is below girth. Extend by two lost edges as before. Again
no marked pentagon occurs anywhere on the segment. Every
nontrivial turn away from the divergence has a unit difference,
by the walk rule and its symmetry. The two departing edges at
the divergence, now used together, might give an **adjacent**
pentagon turn. This is the only new case. Unless a unit
difference already suffices, the menu then contains
\[
                         2^{i+1}+1,\quad 2^{i+1}+4 .
\]
Since \(i\) is odd, the first length is two modulo three,
so the path is still admissible. This proves the forcing.

Along each conditioned negative half-window there is at
most one deterministic pentagon transition of the exceptional
kind above. Indeed it occurs at a site with a missing socket,
hence a lost edge. If there were two, use the path from
the earlier site to the central mark and attach lost edges
at its ends. The later deterministic step is an internal
diagonal turn, so the path is admissible. Here we need
the admissible packing for **all** lengths up to \(K\).

Thus the expected number of forced transitions at the
negative times whose original probabilities were at most
one half is at least nine. All other unmarked vertices off
\(B\) have degree at least three and the stated transition
bound. The [conditional entropy argument](explicit_girth.md#removing-hubs-and-boundary-vertices)
applies to this transition law. In detail the expected
base-two log ratio of the conditioned to the original
path probability is \(\log_2(1/\Pr(E))\). Factoring into
successive conditional ratios gives nonnegative expected
contributions at each prefix by Jensen's inequality, and
at least one bit at each of the indicated forced steps.
Therefore \(\Pr(E)\le2^{-9}\).

## Applying the bounded case

At stationarity the probability of a marked time zero is
at most \(2^{-9}+(2H+1)D|B|/(2|E(F)|)\) by the union
bound. Each mark has at least two incident edges. Hence
\[
 \Phi(F)\le 5u\,2^{-9}+(2H+1)D|B|/2+3|B|<0.011u .
\]
Since \(|V(F)|>0.99u\) and \(D\le2^{T/4096}\), the
[bounded-degree theorem](pentagon_girth.md) forces a
physical dyadic in the remaining sites. This contradiction
proves the claim.
