# Components attached at a chosen separating pair

This extends the [protected-end theorem](protected_ends.md).
As there, write \(C=H+st\), where \(H\) is finite and simple
with no square or octagon and \(s,t\) are distinct nonadjacent
vertices. Suppose \(C\) is 2-connected with minimum degree
at least three and \(C-s,C-t\) are 2-connected.

**Theorem.** Choose one maximal chain \(X_1,\ldots,X_k\)
of pairs separating \(s,t\) in \(H\), ordered by inclusion
of the open side at \(s\). Suppose that every separating
pair **of \(C\)** containing any site of the chain is
itself a pair of this chain. Then the longest simple terminal
length \(b\) in \(H\) exceeds twice the distance \(d\).

Thus a pair of the chosen chain may have any number of
additional components away from the two terminals. Cuts of
\(C\) avoiding all the sites of this chain are unrestricted.
The theorem is still conditional on the existence of such a
chain and on protection of the terminals.

## Where the omitted components go

The proof of [2-connectivity of \(H\)](protected_ends.md#the-chain-in-the-theorem)
uses only the terminal assumptions. Also we can assume
\(d\ge7\) under \(b\le2d\), by the same argument as
[before](protected_ends.md#the-lower-distance-and-the-two-short-configurations).
Indeed if \(C\) is 3-connected the result is already known.
Otherwise any two-site cut of \(C\) misses both terminals,
and the [nested estimate](nested_spread.md) supplies a route
of at least eleven through an attached component, with at
least two more edges on the terminal path.
When the chain is empty, the
[single interval argument](overlap_inner.md#the-single-interval)
already gives \(b\ge3d-4>2d\). Hence take \(k\ge1\).

Write \(S_i,T_i\) for the components of \(H-X_i\) at
\(s,t\) respectively, and \(P_i\) for the union of any
other components there. Each component sees both members of
\(X_i\) by 2-connectivity of \(H\). For \(i<j\) the
[general ordering argument](overlap_inner.md#the-separating-pairs-in-a-2-connected-graph)
gives
\[
 X_i-X_j\subseteq S_j,\qquad
 X_j-X_i\subseteq T_i,\qquad T_j\subsetneq T_i .
\]
In particular \(P_i\) misses \(X_j\), and each component
there sees a survivor in \(X_i-X_j\). Thus \(P_i\subseteq S_j\).
Likewise \(P_j\subseteq T_i\). The sets \(P_i\) are
disjoint and avoid all sites of the chain. A site occurs in
a consecutive interval of pairs.

Use the open ends \(S_1,T_k\) and the interior
\(T_i\cap S_{i+1}\) between successive pairs, each with
its bounding pair or pairs. Apart from the \(P_i\), these
pieces cover the graph. Indeed an ordinary site outside all
pairs and all \(P_i\) belongs first to open right sides
and then to open left sides. Its place is determined by
this change, including the two extreme possibilities. Any
edge out of one of the open pieces leaves through a bounding
pair. Two sites on the chain whose intervals of occurrence
are disjoint can be adjacent only if their intervals are
consecutive, since otherwise an intervening pair separates
them. An edge inside a pair is assigned to that pair.
Each component of \(P_i\) touches the remaining graph
only at \(X_i\).

Whenever \(P_i\ne\varnothing\), select a physical path
between the sites of \(X_i\) internally in a single such
component, of length at least eleven. This follows from
[nested spread](nested_spread.md) on the component with
its two contacts and their incident edges into it. Adding
the edge between the contacts gives a 2-connected graph,
by the usual one-deletion test in \(H\). All interior
degrees are retained. The lower bound eleven holds in the
3-connected base case and is preserved by the substitutions
in that proof. We call the selected path a long rung. No
claim that it can be shortened to one physical edge is needed.

## The local caps retain protection

Discard the \(P_i\) and all edges inside the pairs when
constructing the local regions and their caps. As usual add
one edge on each bounding pair **in the cap**. Between two
consecutive pairs \(X,Y\) use the interior just specified.

A set of at most two sites separating the two surviving
interfaces in this region would refine the chain. Indeed a
physical terminal path would have to go from the last \(X\)
before the first \(Y\) to that first \(Y\) inside the
region. No omitted component contributes to this passage.
The left open side of the new cut includes the old left
side and a survivor of \(X\), but misses every surviving
member of \(Y\), which can reach \(t\) through the old
right side. A deleted member outside \(Y\) belongs to
the old left side at \(Y\), so inclusion there is strict.
This proves the crossing hypothesis for the four-port lemma.
For a three-site overlap it forces the moving edge by deleting
the stationary site.

Consider a cap of order at least four. After one deletion,
or after two of which one is a port, each remaining component
must meet some surviving interface. Otherwise a component
missing the interfaces would be stranded also in \(C\)
after those deletions. The only possible exceptions are the
deletion of a **whole** chosen pair by the theorem hypothesis.
The only chosen pairs contained in this region are \(X,Y\)
by the interval property. After deletion of \(X=X_i\),
each interior site reaches \(Y-X\) within the region.
Take a path in \(T_i\) to \(Y-X\), stopping at its first
such hit. Until that hit it lies in \(S_{i+1}\), since it
starts there and avoids all of \(Y\). The reverse argument
works after deleting \(Y\).

The survivors of each boundary pair form a clique in the
cap. Thus a disconnection would separate surviving interfaces,
already excluded. This verifies 2-connectivity of the cap
and protection of each port. The degree bound at a port
follows by deleting its adjacent mate, and all internal
degrees are retained. The end caps are checked just as
in [protected ends](protected_ends.md#ends-of-the-chosen-chain).
The only extra two-site deletion allowed in an end piece
is the whole extremal pair, leaving the connected open side.
For a high-degree terminal, its own protection is unchanged.
Hence the [interior estimates](protected_interior.md) and
all the ordinary end estimates hold in these pieces.

## Rungs and terminal pieces

Use the [two estimates at a cut](full_transport.md#two-estimates-at-the-same-cut).
In particular, for shortest and longest clean prefixes
\(f_i,F_i\), unrestricted longest prefixes \(U_i\), and
\(Z=f_1+f_2\), the two quantities are
\[
 I=\max(\max U,1+\max F)+\min F-2Z,\qquad
 O=\max U+\min(\min F,\min U-1)-2Z.
\]
The [overlap induction](mixed_overlap.md#three-bounds-at-a-pair)
uses a rung only to extend a clean prefix at one site into
an unrestricted prefix at the other, gaining at least one
edge. A long rung is good for the same purpose. The clean
routes remain available. In the grouping of elementary moves,
place a rung operation at each internal pair with either a
physical pair edge or a long rung. Use the long one if both
exist. A rail cannot move twice between operations, since
the site introduced and then removed would have only two
incident edges, by the coverage of the physical graph above.
Thus the estimates \(O'\ge I\) through a disjoint region
and \(I'\ge O+2m\) through an overlap string remain valid,
where \(m\) counts non-elementary overlaps. The lengths
used in the short sum never require a rung.

An exterior pair of a string need not supply a rung. When
using one in an end piece, do not use it again in an
adjacent transition. Each long rung has its interior outside
all other selected pieces and rungs. If the two end estimates
stop at the same pair and both use its rung, the joining
rule is still valid. In each separate joined path a clean
piece meets the opposite one only at its chosen site, since
no clean approach can use the rung.

At a bivalent terminal, stop the initial run of elementary
moves **at the first long rung** if this occurs before the
first other step, including a possible rung at the initial
pair. In that case the end is strong, meaning \(O\ge1\).
Here is the count.

* With zero moves both clean approaches have length one.
* If there is a first move before encountering a long rung,
  the disappearing site needs the physical edge across the
  initial pair. It forms a terminal triangle. With one move
  both new sites have clean approaches of length two, and
  the short sum is at most three.
* A physical rung just after the first move is excluded by
  a square through the terminal. In the absence of a long
  rung, a second move must therefore use the other rail.
  Now both sites have clean approaches of length three,
  with short sum at most four. There is no physical rung
  here either by the square through the initial pair edge.
  A third move without an intervening long rung is
  impossible by degree.

Thus after \(j=0,1,2\) such moves, at a long rung we have
\(\min F\ge1+j\) and \(Z\le2+j\). Crossing it from
the other clean approach gives \(\min U\ge12+j\).
Consequently
\[
                    O\ge(12+j)+(1+j)-2(2+j)=9.
\]
If the first other step is reached before a long rung, use
the original terminal piece through that step, omitting
any rung on its final pair for now.

These stopping rules retain the end-piece accounting.
If both bivalent ends stop at long rungs in a purely
elementary chain, the first such rung from the left cannot
occur after the first one from the right. More generally an
end stopping at a rung has used only elementary steps, and
an end traversing elementary steps cannot pass an earlier
long rung. Thus overlapping step sets of the two terminal
pieces would still require both to consume the same first
non-elementary overlap or the same disjoint cell. Those
cases are excluded as in the
[short configuration argument](protected_ends.md#the-lower-distance-and-the-two-short-configurations).
If there is no such step and no long rung, the old short
chain analysis applies directly.

## The possible weak ends

By [transport and joining](full_transport.md), narrowness
\(b\le2d\) would now force two weak ends, each a single
elementary move from a terminal triangle followed by a
disjoint cell. Between them there can be only disjoint
cells and elementary overlaps. As in the
[first-pair analysis](cap_detour.md#the-first-pair-after-the-disjoint-cell),
after either end cell the two short lengths equal three,
both unrestricted maxima are seven, and both clean maxima
are at least five. There is a physical two-edge path in
the cell between these output sites. These conclusions
are made with any long rung at that pair omitted.

A long rung just there gives \(O\ge16+5-12=9\), so it
is excluded. After one elementary move from the pair,
\(Z\le7\) and both clean maxima are at least six.
The stationary site now admits its previous unrestricted
approach cleanly, and the moving site has gained one edge.
Thus a long rung there gives \(O\ge17+6-14=9\), again
excluded. The physical pair edge there is impossible as
well since it would give a second two-edge path across
the preceding pair.

If there is another elementary move, it must therefore
use the other rail. After the two moves both clean maxima
are at least eight and \(Z\le8\), giving \(I\ge1\).
If a third move is needed there must be a rung at the
two-move pair by degree, possibly a long one. Using it gives
both unrestricted maxima at least nine, so \(O\ge1\).
Hence the same strict joining contradiction applies whether
the next disjoint step is interior or already part of
the opposite end piece. With exactly two disjoint cells,
zero intervening moves give a square by the two two-edge
paths on the common pair. One move gives distance at most
six via the stationary site. With more cells, the possible
zero or one moves up to the second cell have exactly the
input estimates of the
[second-cell argument](cap_detour.md#equality-at-the-second-cell).
That argument applies by the protected cell checks and
closes the proof.

The added components at selected pairs are only used as
separate physical routes. No suppression preserves arbitrary
path lengths here. In particular this does not cover a
separating pair of \(C\) consisting of one site on the
chain and one site strictly inside a region.
